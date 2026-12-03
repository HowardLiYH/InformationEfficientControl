"""Administrative supervisor: pause only its owned process group on low storage."""
import datetime,json,os,signal,shutil,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];LOG=ROOT/'results/LGP5/STORAGE_GUARD.jsonl'
reserve=5*1024**3;pause_at=reserve+64*1024**2;resume_at=reserve+256*1024**2
assert shutil.disk_usage(ROOT).free>=resume_at
p=subprocess.Popen([sys.executable,str(ROOT/'scripts/lgp5/run.py')]+sys.argv[1:],cwd=ROOT,start_new_session=True)
paused=False
minimum_free=shutil.disk_usage(ROOT).free
while p.poll() is None:
 free=shutil.disk_usage(ROOT).free
 minimum_free=min(minimum_free,free)
 if (not paused and free<pause_at) or (paused and free>=resume_at):
  event='resume' if paused else 'pause'
  try:os.killpg(p.pid,signal.SIGCONT if paused else signal.SIGSTOP)
  except ProcessLookupError:break
  paused=not paused
  row=dict(event=event,utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),free_bytes=free,owned_process_group=p.pid,scientific_settings_changed=False)
  with LOG.open('a') as f:f.write(json.dumps(row)+'\n')
  print(json.dumps(row),flush=True)
 time.sleep(1)
row=dict(event='guard_finished',exit_code=p.wait(),free_bytes=shutil.disk_usage(ROOT).free,minimum_observed_free_bytes=minimum_free,poll_seconds=1)
with LOG.open('a') as f:f.write(json.dumps(row)+'\n')
print(json.dumps(row),flush=True)
raise SystemExit(p.returncode)
