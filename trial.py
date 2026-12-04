"""D0-only paired timing of one real CEM checkpoint interval and its first resumed step."""
from pathlib import Path
import hashlib
import json
import multiprocessing as mp
import os
import pickle
import resource
import subprocess
import sys
import time

ROOT = Path.cwd()
OUT = ROOT / "physics-throughput-dev"
sys.path[:0] = [str(ROOT/"scripts"/s) for s in ("colab","continuation_study","integrated","lgp2","dac1")]
os.environ["IEC_PROFILE_RUN_DIR"] = str(OUT)
import numpy as np

def work_chunk(arg):
    from pusht_runtime import ReplayPushT
    from runtime import margins
    index, snap, goal, commands, render = arg
    env = ReplayPushT(reset_seed=0)
    rows, images = [], []
    try:
        for us in commands:
            env.restore_replay(snap)
            trace, hits = [], []
            for u in us:
                _, _, hit, _, _ = env.step(u)
                trace.append(env._get_obs())
                hits.append(hit)
            margin = margins(np.asarray(trace),goal)[0]
            rows.append((margin[-1], margin.min(), any(hits)))
            if render:
                images.append(env.render())
        return index, rows, np.asarray(images)
    finally:
        env.close()

def initialize(cores):
    os.sched_setaffinity(0, set(cores))
    from cuda_engine import restore_reference_action_precision
    restore_reference_action_precision()

def aggregate_cpu():
    r = resource.getrusage(resource.RUSAGE_CHILDREN)
    return time.process_time()+r.ru_utime+r.ru_stime

def live_worker_cpu(workers):
    # Sample at quiescent map/checkpoint boundaries. These children have not
    # been waited for, so their utime+stime is absent from RUSAGE_CHILDREN.
    ticks = os.sysconf("SC_CLK_TCK")
    readings = {}
    for proc in workers:
        fields = Path(f"/proc/{proc.pid}/stat").read_text().rsplit(")",1)[1].split()
        if int(fields[1]) != os.getpid() or fields[0] == "Z":
            raise RuntimeError("Development pool no longer has its original workers")
        readings[f"{proc.pid}:{fields[19]}"] = (int(fields[11])+int(fields[12]))/ticks
    return readings

def git(*args):
    return subprocess.check_output(["git",*args], text=True, timeout=40).strip()

def publish(path, ref):
    assert ref.startswith("refs/heads/codex/d0-smt-") and path.resolve().is_relative_to(OUT.resolve())
    git("add","--sparse","-f","--",str(path.relative_to(ROOT)))
    git("commit","-qm","D0 development checkpoint "+path.parent.name)
    git("push","--quiet","origin","HEAD:"+ref)
    sha = git("rev-parse","HEAD")
    assert git("ls-remote","origin",ref).split()[0] == sha
    return sha

def content_hash(obj):
    h=hashlib.sha256()
    def visit(x):
        if isinstance(x,dict):
            for k in sorted(x):
                if k == "cpu_seconds":
                    continue
                visit(k)
                visit(x[k])
        elif isinstance(x,(tuple,list)):
            h.update(str(len(x)).encode())
            for v in x:
                visit(v)
        elif isinstance(x,np.ndarray):
            h.update(str((x.shape,x.dtype)).encode());h.update(x.tobytes())
        else:
            h.update(repr(x).encode()+b"\0")
    visit(obj)
    return h.hexdigest()

def run():
    import torch
    import engine
    from cuda_engine import GPUEngine
    from pusht_runtime import new_env,info_for
    from runtime import commands
    import pickle
    import uuid
    cores=sorted(os.sched_getaffinity(0))
    assert len(cores)==2 and torch.cuda.get_device_name()=="Tesla T4"
    siblings=[Path(f"/sys/devices/system/cpu/cpu{i}/topology/thread_siblings_list").read_text().strip() for i in cores]
    assert siblings[0]==siblings[1]
    quota=Path("/sys/fs/cgroup/cpu.max").read_text().split()
    assert quota[0]=="max" or int(quota[0])/int(quota[1])>=2
    ref="refs/heads/codex/d0-smt-"+uuid.uuid4().hex[:12]
    OUT.mkdir(exist_ok=False)
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    torch.backends.cudnn.benchmark=False
    torch.use_deterministic_algorithms(True)
    h=GPUEngine()
    original=h.physical_values
    start,goal,_,image=engine.source("D0")
    sim=new_env(start,goal)
    frames,actions=[sim.render()],[]
    for a in np.load(ROOT/"results/IntegratedStudyCampaign/08-final-code-restoration/fresh-episode/trajectory.npz")["actions"][:50]:
        sim.step(a); actions.append(a); frames.append(sim.render())
    info=info_for(frames,actions,image)
    snapshot=pickle.dumps(sim.replay_state(),protocol=5)
    saved_global=(torch.get_rng_state(),torch.cuda.get_rng_state_all())
    by_mode={}
    ref_signatures={}
    # Interleave the two methods in opposite order for FN and FE.
    for obj,workers in [("FN",1),("FE",2),("FE",1),("FN",2)]:
        d=OUT/f"{obj}-{workers}"
        os.sched_setaffinity(0,{cores[0]} if workers==1 else set(cores))
        torch.set_rng_state(saved_global[0]);torch.cuda.set_rng_state_all(saved_global[1])
        generator=torch.Generator().manual_seed(442)
        elapsed_cpu=aggregate_cpu();t=time.monotonic()
        pool=None
        evaluation=[];checkpoints=[];digests=[]
        if workers==2:
            pool=mp.get_context("spawn").Pool(2,initializer=initialize,initargs=(cores,))
        workers_at_start = tuple(pool._pool) if pool else ()
        worker_ids = set(live_worker_cpu(workers_at_start))
        cpu_samples = []
        def meter(boundary_name):
            live = live_worker_cpu(workers_at_start)
            if set(live) != worker_ids:
                raise RuntimeError("Worker identity changed during the timed comparison")
            accounted = aggregate_cpu()-elapsed_cpu+sum(live.values())
            if cpu_samples and accounted < cpu_samples[-1]["aggregate_seconds"]:
                raise RuntimeError("Aggregate CPU regressed")
            cpu_samples.append(dict(boundary=boundary_name,aggregate_seconds=accounted,live_child_seconds=live))
        def scored(env,plans,goal_image,objective):
            if pool is None:
                values,details=original(env,plans,goal_image,objective)
            else:
                batch=commands(plans)
                chunks=np.array_split(batch,2)
                result=pool.map(work_chunk,[(i,env.replay_state(),env.goal_state,part,objective=="FE") for i,part in enumerate(chunks)])
                assert [r[0] for r in result]==[0,1]
                rows=np.asarray([x for _,part,_ in result for x in part])
                values=rows[:,1].copy()
                if objective=="FE":
                    frames_out=np.concatenate([r[2] for r in result])
                    values=engine.ngc_scores(h.ngc,engine.encode(h.model,frames_out),engine.encode(h.model,[goal_image])[0])
                details=dict(terminal_margin=rows[:,0],minimum_margin=rows[:,1],native_hit=rows[:,2].astype(bool))
            elite=torch.topk(torch.from_numpy(values),k=30,largest=False).indices.numpy()
            evaluation.append(content_hash([plans,values,elite]+[np.asarray(details[key]) for key in ("terminal_margin","minimum_margin","native_hit")]))
            return values,details
        h.physical_values=scored
        def boundary(path):
            state=engine.restore(path)
            meter(state["next_iteration"])
            reference = ROOT/"timing-oracle"/obj/"search.npz"
            with np.load(reference) as oracle:
                for key, values in (("scores", np.concatenate(state["scores"])), ("means",state["means"]), ("stds",state["stds"])):
                    actual = np.asarray(values)
                    np.testing.assert_array_equal(actual, oracle[key][:len(actual)])
            if state["next_iteration"]==5:
                t0=time.monotonic()
                engine.dump(d/"recovery.pkl",dict(cpu_samples=list(cpu_samples),journal=state,contact=sim.replay_state(),rng=generator.get_state().numpy(),torch=torch.get_rng_state().numpy(),cuda=[x.numpy() for x in torch.cuda.get_rng_state_all()]))
                sha=publish(d/"recovery.pkl",ref)
                checkpoints.append((sha,time.monotonic()-t0))
            digests.append(content_hash(state))
        engine.pause_at_checkpoint=boundary
        try:
            for end in (5,6):
                if end==6:
                    saved=engine.restore(d/"recovery.pkl");sim.restore_replay(saved["contact"])
                    assert snapshot==pickle.dumps(sim.replay_state(),protocol=5)
                    engine.dump(d/"journal.pkl",saved["journal"])
                    torch.set_rng_state(torch.from_numpy(saved["torch"]))
                    torch.cuda.set_rng_state_all([torch.from_numpy(x) for x in saved["cuda"]])
                    generator=torch.Generator().manual_seed(0)
                try:
                    h.search(info,generator,d,25,9001,"U",frames[-1],image,sim,obj,interrupt_after=end)
                except engine.PlannedInterruption:
                    pass
                else:
                    raise RuntimeError("Development sampling window did not stop")
        finally:
            if pool:
                pool.close();pool.join()
        reaped_total = aggregate_cpu()-elapsed_cpu
        if reaped_total + 1/os.sysconf("SC_CLK_TCK") < cpu_samples[-1]["aggregate_seconds"]:
            raise RuntimeError("Final child CPU reconciliation failed")
        times=dict(wall_seconds=time.monotonic()-t,cpu_seconds=reaped_total,live_cpu_samples=cpu_samples,checkpoint=checkpoints,iterations=6,scientific_signatures=evaluation,journal_signatures=digests)
        sig=(evaluation,digests,content_hash([torch.get_rng_state().numpy(),*[x.numpy() for x in torch.cuda.get_rng_state_all()]]))
        if obj in ref_signatures: assert ref_signatures[obj]==sig, obj+" scientific difference"
        ref_signatures[obj]=sig
        by_mode[f"{obj}-{workers}"]=times
        print("D0_TIMING",obj,workers,times["wall_seconds"],times["cpu_seconds"],flush=True)
    sim.close()
    path=OUT/"metrics.json"
    path.write_text(json.dumps(dict(topology=siblings,quota=quota,reference=ref,tests=by_mode),indent=2))
    print("D0_VERIFIED",ref,publish(path,ref),flush=True)

if __name__=="__main__":
    import torch
    with torch.inference_mode():
        run()
