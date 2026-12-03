"""Drive isolated Linux development checks and persist resource usage per attempt."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import resource
import shutil
import subprocess
import sys
import time

root = Path(__file__).resolve().parents[2]
base = root / "results/IntegratedStudyCampaign"
target = root / "results/EC2Migration" / sys.argv[1]
target.mkdir(parents=True, exist_ok=False)
hold = (root / "cache/IntegratedStudyCampaign/worker.lock")
hold.parent.mkdir(exist_ok=True, parents=True)
lock = hold.open("a")
fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
assert shutil.disk_usage(root).free > 6*1024**3
seal = json.loads((base/"READINESS_READY.json").read_text())["implementation_sha256"]
for name, expected in seal.items():
    assert hashlib.sha256((root/name).read_bytes()).hexdigest() == expected, name
env = os.environ.copy()
for name in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","VECLIB_MAXIMUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS","RAYON_NUM_THREADS","POLARS_MAX_THREADS"):
    env[name] = "1"
env.update(HF_HUB_OFFLINE="1",TRANSFORMERS_OFFLINE="1",SDL_VIDEODRIVER="dummy",SDL_AUDIODRIVER="dummy",PYTHONHASHSEED="0",PYTHONDONTWRITEBYTECODE="1",CUDA_VISIBLE_DEVICES="",TOKENIZERS_PARALLELISM="false")
env["PYTHONPATH"] = os.pathsep.join(str(root/"scripts"/name) for name in ("continuation_study","integrated","lgp2","lgp1","dac2","dac1","ab3","ab2","ab1"))
# Native libraries come from the versioned Linux venv, selected upstream source from cache.
def run(label, args, expected=0):
    path = target/label
    path.mkdir()
    start = time.monotonic()
    with (path/"output.log").open("w") as log:
        code = subprocess.call([sys.executable,*args],env=dict(env,IEC_PROFILE_RUN_DIR=str(path)),stdout=log,stderr=subprocess.STDOUT)
    usage = resource.getrusage(resource.RUSAGE_CHILDREN)
    (path/"exit.json").write_text(json.dumps(dict(exit=code,wall_seconds=time.monotonic()-start,
        cumulative_child_cpu_seconds=usage.ru_utime+usage.ru_stime,peak_child_rss_bytes=usage.ru_maxrss*1024)))
    if code != expected:
        raise RuntimeError(f"{label} returned {code}, expected {expected}")
run("comparison",["scripts/ec2/platform_comparison.py"])
run("interruption",["scripts/continuation_study/readiness.py","interrupt"],-15)
run("restart",["scripts/ec2/verify_restart.py",str(target/"interruption")])
