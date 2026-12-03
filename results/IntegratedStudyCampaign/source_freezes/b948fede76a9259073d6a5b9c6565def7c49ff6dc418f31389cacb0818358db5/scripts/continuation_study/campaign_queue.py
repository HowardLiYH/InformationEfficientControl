"""Serial frozen schedule; never starts a second worker or skips a failed job.

The user may request a checkpoint pause via PAUSE_REQUEST.json. Restarting this
driver skips DONE jobs, resumes partial query/episode journals, and charges the
new attempt. All sampling settings come only from the prospective manifest.
"""
import argparse,datetime,fcntl,hashlib,json,os,signal,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'results/IntegratedStudyCampaign'

def main():
    p=argparse.ArgumentParser();p.add_argument('--max-jobs',type=int);a=p.parse_args()
    assert json.loads((BASE/'READINESS_READY.json').read_text())['passed']
    cache=ROOT/'cache/IntegratedStudyCampaign';cache.mkdir(parents=True,exist_ok=True)
    lock=(cache/'queue.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    def ask_pause(signum,frame):
        with (BASE/'PAUSE_REQUEST.json').open('w') as f:
            json.dump(dict(reason='queue interrupt',signal=signum,utc=datetime.datetime.now(datetime.timezone.utc).isoformat()),f);f.flush();os.fsync(f.fileno())
    signal.signal(signal.SIGINT,ask_pause);signal.signal(signal.SIGTERM,ask_pause)
    plan=json.loads((ROOT/'research/IntegratedStudy/Campaign/JOB_MANIFEST.json').read_text())
    completed=0
    for j in plan['jobs']:
        done=BASE/'tasks'/j['id']/'DONE.json'
        if done.exists():
            saved=json.loads(done.read_text());assert saved['job']==j
            for name,sha in saved['sha256'].items():assert hashlib.sha256((done.parent/name).read_bytes()).hexdigest()==sha
            continue
        if (BASE/'PAUSE_REQUEST.json').exists():print('PAUSED before',j['id'],flush=True);return 75
        rows=[json.loads(x) for x in (BASE/'runs.jsonl').read_text().splitlines()]
        used=sum(x.get('cpu_seconds',0) for x in rows if x['event'] in ('allowance','finished'))
        if used+j['cpu_reservation']+2>612000:
            print('RESERVED FINAL AUDIT BUDGET; next',j['id'],'used',used,flush=True);return 76
        print('START',j['id'],'used_cpu',round(used,3),flush=True)
        cmd=[sys.executable,'scripts/continuation_study/run.py','--label',j['id'],'--cpu',str(j['cpu_reservation']),'study.py',j['id']]
        status=subprocess.call(cmd,cwd=ROOT)
        if status or not done.exists():print('STOP',j['id'],'status',status,flush=True);return status or 1
        completed+=1
        print('COMPLETE',j['id'],flush=True)
        if a.max_jobs is not None and completed>=a.max_jobs:return 0
    print('ALL PREDECLARED JOBS COMPLETE',flush=True);return 0

if __name__=='__main__':raise SystemExit(main())
