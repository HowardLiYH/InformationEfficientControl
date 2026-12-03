"""Bounded serial campaign runner; readiness is part of this campaign, old evidence immutable."""
import argparse,datetime,fcntl,hashlib,json,os,resource,shutil,signal,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'results/IntegratedStudyCampaign'
THREADS=('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS','RAYON_NUM_THREADS','POLARS_MAX_THREADS')
def append(row):
    with (OUT/'runs.jsonl').open('a') as f:f.write(json.dumps(row,sort_keys=True)+'\n');f.flush();os.fsync(f.fileno())
def bytes_under(path):return sum(p.stat().st_size for p in path.rglob('*') if p.is_file()) if path.exists() else 0
def main():
    before=resource.getrusage(resource.RUSAGE_CHILDREN);own=time.process_time();wall=time.monotonic()
    p=argparse.ArgumentParser();p.add_argument('--label',required=True);p.add_argument('--cpu',type=int,required=True);p.add_argument('--audit',action='store_true');p.add_argument('worker');p.add_argument('args',nargs=argparse.REMAINDER);a=p.parse_args()
    OUT.mkdir(exist_ok=True);ledger=OUT/'runs.jsonl'
    lockdir=ROOT/'cache/IntegratedStudyCampaign';lockdir.mkdir(parents=True,exist_ok=True)
    lock=(lockdir/'worker.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    assert not (OUT/'PAUSE_REQUEST.json').exists(),'user pause pending; explicit resume required'
    if not ledger.exists():append(dict(event='allowance',cpu_seconds=60,reason='conservative metadata/setup allowance before execution'))
    rows=[json.loads(s) for s in ledger.read_text().splitlines()]
    assert {r['run'] for r in rows if r['event']=='reserved'}=={r['run'] for r in rows if r['event']=='finished'},'unresolved worker'
    used=sum(r.get('cpu_seconds',0) for r in rows if r['event'] in ('finished','allowance'))
    assert used+a.cpu+2 <= (648000 if a.audit else 612000),(used,a.cpu)
    launch=ROOT/'governance/INTEGRATED_CAMPAIGN_LAUNCH.json'
    ready=ROOT/'results/IntegratedStudyCampaign/READINESS_READY.json'
    if not (launch.exists() and ready.exists() and json.loads(ready.read_text()).get('passed') is True):
        assert a.worker == 'readiness.py', 'evaluation launch requires explicit recorded authorization'
        assert used+a.cpu+2 <= 7200, 'campaign implementation-readiness allowance exhausted'
    else:
        for name,sha in json.loads(ready.read_text())['implementation_sha256'].items():
            assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==sha,('frozen implementation changed',name)
    assert shutil.disk_usage(ROOT).free>5.1*1024**3,'raw-free reserve; verify native available capacity before asking for cleanup'
    assert bytes_under(OUT)<4*1024**3
    label=f'{1+sum(r["event"]=="reserved" for r in rows):02d}-{a.label}';d=OUT/label;d.mkdir(exist_ok=False)
    paths=list((ROOT/'scripts/continuation_study').glob('*.py'))+list((ROOT/'research/IntegratedStudy/Campaign').glob('*.json'))+[ROOT/'research/IntegratedStudy/Campaign/CONTRACT.md']
    manifest={str(x.relative_to(ROOT)):hashlib.sha256(x.read_bytes()).hexdigest() for x in paths}
    mh=hashlib.sha256(json.dumps(manifest,sort_keys=True).encode()).hexdigest();snapshot=OUT/'source_freezes'/mh
    if not snapshot.exists():
        snapshot.mkdir(parents=True)
        for x in paths:
            dest=snapshot/x.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(x,dest)
        (snapshot/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    env=dict(os.environ);env.update({k:'1' for k in THREADS});env.update(IEC_PROFILE_RUN_DIR=str(d),CUDA_VISIBLE_DEVICES='',PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='0',TOKENIZERS_PARALLELISM='false',SDL_VIDEODRIVER='dummy',SDL_AUDIODRIVER='dummy',HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1')
    env['PYTHONPATH']=':'.join(str(ROOT/x) for x in ('cache/DAC1/deps','scripts/continuation_study','scripts/integrated','scripts/lgp2','scripts/lgp1','scripts/dac2','scripts/dac1','scripts/ab3','scripts/ab2','scripts/ab1','cache/AB1/deps','cache/AB1/swm'))
    cmd=[sys.executable,str(ROOT/'scripts/continuation_study'/a.worker)]+a.args
    row=dict(event='reserved',run=label,cpu_reserved=a.cpu+2,previous_cpu=used,source_freeze=mh,base_git_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),command=cmd,workers=1,numerical_threads=1,utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
    append(row);(d/'reservation.json').write_text(json.dumps(row,indent=2)+'\n')
    minimum=shutil.disk_usage(ROOT).free;reason=None
    def limit():resource.setrlimit(resource.RLIMIT_CPU,(a.cpu,a.cpu+1))
    with (d/'stdout.txt').open('w') as stdout,(d/'stderr.txt').open('w') as stderr:
        child=subprocess.Popen(cmd,cwd=ROOT,env=env,stdout=stdout,stderr=stderr,preexec_fn=limit,start_new_session=True)
        (d/'process.json').write_text(json.dumps(dict(supervisor_pid=os.getpid(),worker_pid=child.pid,command=cmd))+'\n')
        def ask_pause(signum,frame):
            with (OUT/'PAUSE_REQUEST.json').open('w') as f:
                json.dump(dict(reason='supervisor interrupt',signal=signum,utc=datetime.datetime.now(datetime.timezone.utc).isoformat()),f);f.flush();os.fsync(f.fileno())
        signal.signal(signal.SIGINT,ask_pause);signal.signal(signal.SIGTERM,ask_pause)
        polls=0;last_progress=''
        while child.poll() is None:
            free=shutil.disk_usage(ROOT).free;minimum=min(minimum,free);polls+=1
            if free<5*1024**3+64*1024**2:reason='raw-storage-reserve'
            if polls%10==0 and bytes_under(OUT)>4*1024**3:reason='new-results-cap'
            if polls%10==0 and bytes_under(ROOT/'cache/IntegratedStudyCampaign')>300*1024**2:reason='transport-cache-cap'
            if polls%10==0:
                lines=(d/'stdout.txt').read_text().splitlines()
                if lines and lines[-1]!=last_progress:
                    last_progress=lines[-1];print(last_progress[:1600],flush=True)
            if time.monotonic()-wall>max(900,a.cpu*5):reason='wall-time-limit'
            if reason:
                os.killpg(child.pid,signal.SIGTERM);break
            time.sleep(1)
        code=child.wait()
        if code==75 and (d/'paused.json').exists():reason='verified-checkpoint-pause'
    after=resource.getrusage(resource.RUSAGE_CHILDREN);cpu=(after.ru_utime+after.ru_stime-before.ru_utime-before.ru_stime)+(time.process_time()-own)
    row=dict(event='finished',run=label,cpu_seconds=cpu,cumulative_cpu_seconds=used+cpu,wall_seconds=time.monotonic()-wall,exit_code=code,stop_reason=reason,peak_rss_bytes_macos=after.ru_maxrss,minimum_raw_free_bytes=minimum,new_results_bytes=bytes_under(OUT))
    append(row);(d/'resources.json').write_text(json.dumps(row,indent=2)+'\n');print(json.dumps(row),flush=True)
    print((d/'stdout.txt').read_text()[-2000:]);print((d/'stderr.txt').read_text()[-2000:]);return code
if __name__=='__main__':raise SystemExit(main())
