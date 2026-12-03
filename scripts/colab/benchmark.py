"""Serial D0 development benchmark. No production, calibration or prospective inputs."""
import hashlib
import json
import os
from pathlib import Path
import pickle
import platform
import random
import resource
import shutil
import socket
import subprocess
import sys
import time
from importlib import metadata

from store import Store, PREFIX, QUANTUM, git, sha

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/PREFIX
OUT.mkdir(exist_ok=True, parents=True)
os.environ["IEC_PROFILE_RUN_DIR"] = str(OUT)
sys.path[:0] = [str(ROOT/"scripts"/x) for x in ("continuation_study","integrated","lgp2","lgp1","dac2","dac1","ab3","ab2","ab1")]
import numpy as np
import torch
import engine
from cuda_engine import GPUEngine
from pusht_runtime import new_env, info_for, expand, ReplayPushT
from engine import source, js, margins

SCHEDULE = ["fixed-input", "U-interrupted", "U-fresh", "G", "H50", "H75", "suffix-U", "FN", "FE"]
PROFILE = ROOT/"results/IntegratedStudyProfile"
REF = ROOT/"results/IntegratedStudyCampaign/08-final-code-restoration"
BOOT = Path("/proc/sys/kernel/random/boot_id").read_text().strip()
# Both a different guest boot and a new VM identity are useful evidence on Colab.
VM = hashlib.sha256((BOOT+" "+socket.gethostname()).encode()).hexdigest()
START = time.monotonic()


def cpu():
    who = resource.getrusage(resource.RUSAGE_CHILDREN)
    return time.process_time()+who.ru_utime+who.ru_stime


def signature():
    versions = {k:metadata.version(k) for k in ("torch","torchvision","numpy","scipy","scikit-learn","transformers","pymunk","pygame","opencv-python-headless","shapely","gymnasium","einops","pillow")}
    driver = subprocess.check_output(["nvidia-smi","--query-gpu=driver_version","--format=csv,noheader"],text=True).strip()
    props = torch.cuda.get_device_properties(0)
    cpu_name = next(x.split(":",1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name"))
    return dict(gpu=props.name, capability=list(torch.cuda.get_device_capability()), vram=props.total_memory,
                cpu=cpu_name, machine=platform.machine(), python=sys.version.split()[0], cuda=torch.version.cuda,
                cudnn=torch.backends.cudnn.version(), driver=driver, versions=versions,
                code=os.environ["IEC_CODE"], assets=sha(ROOT/"research/IntegratedStudy/Colab/assets.json"))


def rng_snapshot():
    return dict(python=random.getstate(), numpy=np.random.get_state(), torch=torch.get_rng_state(),
                cuda=torch.cuda.get_rng_state_all())


def load_rng(p):
    r=pickle.loads(p.read_bytes())
    random.setstate(r["python"])
    np.random.set_state(r["numpy"])
    torch.set_rng_state(r["torch"])
    torch.cuda.set_rng_state_all(r["cuda"])


def fixed(h,d):
    start,goal,_,image=source("D0")
    env=new_env(start,goal)
    info=info_for([env.render()],[],image)
    ref=np.load(REF/"regression-U/shortlist.npz")
    got=h.cost.get_cost(expand(info,len(ref["plans"])),torch.from_numpy(ref["plans"])[None]).numpy()[0]
    np.testing.assert_allclose(got,ref["scores"],atol=2e-4,rtol=1e-5)
    np.testing.assert_allclose(h.cost.last,ref["predicted"],atol=2e-4,rtol=1e-5)
    t=np.load(REF/"fresh-episode/trajectory.npz")
    other=ReplayPushT(reset_seed=0)
    max_state_error=0.
    for i,a in enumerate(t["actions"]):
        if i==50:
            other.restore_replay(env.replay_state())
        _,_,hit,_,_=env.step(a)
        max_state_error=max(max_state_error,float(np.max(np.abs(env._get_obs()-t["states"][i+1]))))
        np.testing.assert_allclose(env._get_obs(),t["states"][i+1],atol=1e-5,rtol=0)
        assert bool(hit)==bool(t["success"][i])==bool(margins([env._get_obs()],goal)[0][0]<1)
        if i>=50:
            other.step(a)
            np.testing.assert_array_equal(other._get_obs(),env._get_obs())
        if (i+1)%5==0:
            np.testing.assert_array_equal(env.render(),t["history_frames"][(i+1)//5])
    env.close()
    other.close()
    js(d/"check.json",dict(fixed_max_score_error=float(np.max(np.abs(got-ref["scores"]))),
        fixed_max_latent_error=float(np.max(np.abs(h.cost.last-ref["predicted"]))),
        native_max_state_error=max_state_error,candidates=len(got),native_actions=len(t["actions"]),matched_flags=True))


def identical(directory, original):
    for name in ("trajectory.npz",*[str(p.relative_to(original)) for p in sorted(original.glob("q*/*.npz"))]):
        with np.load(directory/name) as a,np.load(original/name) as b:
            assert a.files==b.files and all(np.array_equal(a[k],b[k]) for k in a.files),name


def run():
    assert sys.flags.optimize==0 and torch.cuda.is_available() and torch.cuda.device_count()==1
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    torch.backends.cudnn.benchmark=False
    torch.use_deterministic_algorithms(True)
    if os.environ.get("CUBLAS_WORKSPACE_CONFIG")!=":4096:8":
        raise RuntimeError("Launch through the notebook")
    random.seed(42)
    np.random.seed(42)
    env=dict(compatibility=signature(),runtime=VM,utc=time.time(),kernel=platform.release())
    store=Store(ROOT,SCHEDULE,env)
    cold=OUT/"jobs/U-interrupted/cold-restart.json"
    if cold.exists() and "U-interrupted" not in store.state["completed"] and json.loads(cold.read_text())["runtime"]==VM:
        raise RuntimeError("The cold recovery fixture requires a replacement VM")
    if not store.acquire(os.environ.get("IEC_RETIRED")):
        print("All development jobs verified.");return 0
    soft,hard=resource.getrlimit(resource.RLIMIT_CPU)
    def guard():
        resource.setrlimit(resource.RLIMIT_CPU,(int(time.process_time())+QUANTUM-4,hard))
        if shutil.disk_usage(ROOT).free<5*1024**3+64*1024**2:
            raise RuntimeError("Storage reserve")
    guard()
    h=GPUEngine()
    current={}
    def capture_env(*args,**kwargs):
        current["env"]=new_env(*args,**kwargs)
        return current["env"]
    engine.new_env=capture_env
    start_cpu=0.
    start_wall=START
    gpu=0.
    for job in SCHEDULE[len(store.state["completed"]):]:
        d=OUT/"jobs"/job
        d.mkdir(parents=True,exist_ok=True)
        rng=d/"global-rng.pkl"
        if rng.exists():
            load_rng(rng)
        replay=d/"contact-replay.pkl"
        if replay.exists():
            saved=engine.restore(replay)
            check=ReplayPushT(reset_seed=0)
            check.restore_replay(saved["replay"])
            np.testing.assert_array_equal(check._get_obs(),saved["state"])
            np.testing.assert_array_equal(check.render(),saved["render"])
            check.close()
        def checkpoint(finished=False, release=False):
            nonlocal start_cpu,start_wall,gpu
            torch.cuda.synchronize()
            engine.dump(rng,rng_snapshot())
            files=[p for p in d.rglob("*") if p.is_file() and not p.name.endswith(".tmp")]
            for k in list(store.state["files"]):
                p=OUT/k
                if not p.exists() and p.name=="journal.pkl" and (p.parent/"COMPLETE.json").is_file():
                    del store.state["files"][k]
            if sum(p.stat().st_size for p in OUT.rglob("*") if p.is_file())>300*1024**2:
                raise RuntimeError("Development evidence exceeds 300 MiB transport allowance")
            for marker in d.rglob("*COMPLETE.json"):
                for name,digest in json.loads(marker.read_text())["sha256"].items():
                    assert sha(marker.parent/name)==digest
            now,wall=cpu(),time.monotonic()
            costs=dict(cpu_seconds=now-start_cpu,wall_seconds=wall-start_wall,gpu_stream_seconds=h.gpu_seconds-gpu,
                peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024,
                peak_vram_bytes=torch.cuda.max_memory_allocated(),free_bytes=shutil.disk_usage(ROOT).free)
            stop=store.checkpoint(job,files,costs,finished,release)
            start_cpu,start_wall,gpu=now,wall,h.gpu_seconds
            if stop and not release and not finished:
                raise RuntimeError("Bounded development reserve reached")
            guard()
        # This hook replaces the Mac-specific pause marker only in this D0 process.
        def boundary(p):
            p=Path(p)
            if p.name=="episode-journal.pkl":
                live=current["env"]
                engine.dump(replay,dict(replay=live.replay_state(),state=live._get_obs(),
                                         render=live.render(),prior_goal=h.prior.goal))
                if job=="U-interrupted" and not (d/"cold-restart.json").exists():
                    js(d/"cold-restart.json",dict(runtime=VM))
                    checkpoint(release=True)
                    raise SystemExit(75)
                checkpoint()
            elif job in ("FN","FE") and p.name=="journal.pkl":
                if engine.restore(p)["next_iteration"]%5==0:
                    checkpoint()
        engine.pause_at_checkpoint=boundary
        if job=="fixed-input":
            fixed(h,d)
        elif job in ("U-interrupted","U-fresh","G","suffix-U"):
            if job=="U-interrupted" and (d/"cold-restart.json").exists():
                if json.loads((d/"cold-restart.json").read_text())["runtime"]==VM:
                    raise RuntimeError("Delete development runtime and reconnect before the cold restart")
            prefix=np.load(PROFILE/"03-fixed-prefixes/prefixes.npz")["U"] if job=="suffix-U" else None
            report=h.episode("D0","G" if job=="G" else "U",7442 if prefix is not None else 442,d,
                             fixed_prefix=prefix)
            if job=="U-fresh":
                identical(d,OUT/"jobs/U-interrupted")
            assert report["sequence_scores"]==report["queries"]*9001
        else:
            start,goal,_,image=source("D0")
            sim=new_env(start,goal)
            frames,actions=[sim.render()],[]
            if job in ("FE","FN"):
                for a in np.load(REF/"fresh-episode/trajectory.npz")["actions"][:50]:
                    sim.step(a);actions.append(a);frames.append(sim.render())
            H={"H50":50,"H75":75}.get(job,25)
            _,_,_,report=h.search(info_for(frames,actions,image),torch.Generator().manual_seed(442),d/"query",
                H,9001,"U",frames[-1],image,sim,job if job in ("FN","FE") else "P")
            assert report["sequence_scores"]==9001
            sim.close()
        checkpoint(finished=True)
        print("Verified",job,flush=True)
        if not store.state["owner"]:
            break
    return 0


if __name__=="__main__":
    with torch.inference_mode():
        sys.exit(run())
