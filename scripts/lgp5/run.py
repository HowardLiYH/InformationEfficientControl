"""Serial LGP5 CPU reservation, immutable per-run sources, resource evidence."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import resource
import shutil
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'results/LGP5'
LEDGER=OUT/'runs.jsonl'
THREADS=('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS','RAYON_NUM_THREADS','POLARS_MAX_THREADS')

def append(row):
    with LEDGER.open('a') as f:
        f.write(json.dumps(row,sort_keys=True)+'\n');f.flush();os.fsync(f.fileno())

def main():
    p=argparse.ArgumentParser();p.add_argument('--label',required=True);p.add_argument('--cpu',type=int,required=True);p.add_argument('--wall',type=int,default=3600);p.add_argument('worker');p.add_argument('args',nargs=argparse.REMAINDER);a=p.parse_args()
    assert a.label.replace('-','').isalnum() and a.cpu>0
    rows=[json.loads(s) for s in LEDGER.read_text().splitlines()] if LEDGER.exists() else []
    starts={r['run'] for r in rows if r['event']=='reserved'};ends={r['run'] for r in rows if r['event']=='finished'}
    assert starts==ends,'Unresolved run; investigate before execution'
    used=sum(r['cpu_seconds'] for r in rows if r['event']=='finished');assert used+a.cpu+2<=1800
    assert shutil.disk_usage(ROOT).free>=5*1024**3,'Storage reserve'
    run=f'{len(starts)+1:02d}-{a.label}';d=OUT/run;d.mkdir(exist_ok=False)
    paths=[ROOT/'scripts/lgp4/portfolio.py']+list((ROOT/'scripts/lgp5').glob('*.py'))+list((ROOT/'references/LGP2').rglob('*.py'))+[ROOT/'scripts/lgp2/prior.py',ROOT/'scripts/lgp1/methods.py']+[ROOT/'scripts/dac1'/name for name in ('calibration.py','pusht_runtime.py','pusht_model.py')]+[ROOT/'scripts/ab3/retention.py',ROOT/'scripts/ab3/fast_ranges.py',ROOT/'scripts/ab3/prefetch.py']+[ROOT/'scripts/ab2/runtime.py']+[ROOT/'scripts/dac2/diagnostics.py']+list((ROOT/'research/LGP5').glob('*.md'))+list((ROOT/'research/LGP5').glob('*.json'))+[ROOT/'scripts/ab1/model_runtime.py',ROOT/'scripts/ab1/remote_h5.py']
    manifest=[]
    for s in paths:
        target=d/'source'/s.relative_to(ROOT);target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(s,target)
        manifest.append({'path':str(s.relative_to(ROOT)),'sha256':hashlib.sha256(s.read_bytes()).hexdigest()})
    (d/'source_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    env=dict(os.environ);env.update({k:'1' for k in THREADS});env.update(IEC_LGP5_RUN_DIR=str(d),CUDA_VISIBLE_DEVICES='',PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='0',TOKENIZERS_PARALLELISM='false',SDL_VIDEODRIVER='dummy',SDL_AUDIODRIVER='dummy',HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1')
    env['PYTHONPATH']=str(ROOT/'cache/DAC1/deps')+':'+str(ROOT/'scripts/lgp5')+':'+str(ROOT/'scripts/lgp2')+':'+str(ROOT/'scripts/lgp1')+':'+str(ROOT/'scripts/dac2')+':'+str(ROOT/'scripts/dac1')+':'+str(ROOT/'scripts/ab3')+':'+str(ROOT/'scripts/ab2')+':'+str(ROOT/'scripts/ab1')+':'+str(ROOT/'cache/AB1/deps')+':'+str(ROOT/'cache/AB1/swm')+':'+str(ROOT/'cache/AB1/ngc')
    command=[sys.executable,str(ROOT/'scripts/lgp5'/a.worker)]+a.args
    append({'event':'reserved','run':run,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'cpu_reserved':a.cpu+2,'previous_cpu':used,'command':command,'workers':1,'numerical_threads':1,'free_bytes':shutil.disk_usage(ROOT).free})
    before=resource.getrusage(resource.RUSAGE_CHILDREN);wall=time.monotonic()
    def limits():resource.setrlimit(resource.RLIMIT_CPU,(a.cpu,a.cpu+1))
    with (d/'stdout.txt').open('w') as out,(d/'stderr.txt').open('w') as err:
        try:code=subprocess.run(command,cwd=ROOT,env=env,stdout=out,stderr=err,preexec_fn=limits,timeout=a.wall).returncode
        except subprocess.TimeoutExpired:code=124
    after=resource.getrusage(resource.RUSAGE_CHILDREN);cpu=after.ru_utime+after.ru_stime-before.ru_utime-before.ru_stime
    row={'event':'finished','run':run,'cpu_seconds':cpu,'cumulative_cpu_seconds':used+cpu,'wall_seconds':time.monotonic()-wall,'exit_code':code,'peak_rss_bytes_macos':after.ru_maxrss,'free_bytes':shutil.disk_usage(ROOT).free}
    append(row);print(json.dumps(row,indent=2));print((d/'stdout.txt').read_text()[-5000:]);print((d/'stderr.txt').read_text()[-3000:]);return code

if __name__=='__main__':raise SystemExit(main())
