"""Systemd entry point for an explicitly released Linux campaign checkout."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT/"results/IntegratedStudyCampaign"
SRC = ROOT/"scripts/continuation_study"
PORT = ROOT/"cache/ec2-control"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def linux_port():
    """Generate two operational adapters from the byte-verified original source."""
    PORT.mkdir(exist_ok=True,parents=True)
    seal=json.loads((BASE/"READINESS_READY.json").read_text())["implementation_sha256"]
    for name in ("run.py","campaign_queue.py"):
        path=SRC/name
        assert sha(path)==seal[str(path.relative_to(ROOT))]
        code=path.read_text()
        edits = [("peak_rss_bytes_macos=after.ru_maxrss","peak_rss_bytes_linux=1024*after.ru_maxrss"),
                 ("'cache/DAC1/deps',",""),("'cache/AB1/deps',","")] if name=="run.py" else [
                     ("'scripts/continuation_study/run.py'","'cache/ec2-control/run.py'")]
        for old,new in edits:
            assert code.count(old)==1,old
            code=code.replace(old,new)
        compile(code,str(path),"exec")
        (PORT/name).write_text(code)


def git(*args):
    return subprocess.check_output(["git",*args],cwd=ROOT,text=True).strip()


def publish():
    for marker in (BASE/"tasks").glob("*/DONE.json"):
        record=json.loads(marker.read_text())
        if record["job"] != jobs_by_id[marker.parent.name]:
            raise RuntimeError(f"job identity mismatch: {marker}")
        for name,digest in record["sha256"].items():
            if sha(marker.parent/name)!=digest:
                raise RuntimeError(f"artifact mismatch: {marker.parent/name}")
    git("add","--",str(BASE.relative_to(ROOT)))
    if subprocess.run(["git","diff","--cached","--quiet"],cwd=ROOT).returncode==1:
        git("commit","-qm","Preserve verified EC2 scientific checkpoint")
    git("push","origin","HEAD:main")
    if git("ls-remote","origin","refs/heads/main").split()[0]!=git("rev-parse","HEAD"):
        raise RuntimeError("remote main did not verify")


if __name__=="__main__":
    os.chdir(ROOT)
    approval=Path("/etc/iec-campaign/production-approved.json")
    gate=json.loads(approval.read_text())
    assert approval.stat().st_uid==0 and approval.stat().st_mode & 0o022==0
    assert gate["cross_platform_passed"] and gate["local_worker_fenced"] and gate["budget_reconciled"]
    for name,digest in gate["approved_files"].items():
        assert sha(ROOT/name)==digest,name
    assert git("branch","--show-current")=="main"
    assert git("remote","get-url","origin") in ("git@github.com:HowardLiYH/InformationEfficientControl.git","https://github.com/HowardLiYH/InformationEfficientControl.git")
    jobs_by_id={j["id"]:j for j in json.loads((ROOT/"research/IntegratedStudy/Campaign/JOB_MANIFEST.json").read_text())["jobs"]}
    linux_port()
    lease=(PORT/"host.lock").open("a")
    fcntl.flock(lease,fcntl.LOCK_EX|fcntl.LOCK_NB)
    def ask_stop(signum,frame):
        flag=BASE/"PAUSE_REQUEST.json"
        if not flag.exists():
            with flag.open("x") as f:
                json.dump(dict(reason="EC2 service stop",signal=signum),f)
                f.flush()
                os.fsync(f.fileno())
    signal.signal(signal.SIGTERM,ask_stop)
    while True:
        publish()
        if (BASE/"PAUSE_REQUEST.json").exists():break
        if all((BASE/"tasks"/key/"DONE.json").exists() for key in jobs_by_id):break
        if shutil.disk_usage(ROOT).free <= 5.1*1024**3:raise RuntimeError("storage reserve")
        # The sealed runner handles reservation, actual CPU, restore and worker locking.
        status=subprocess.call([sys.executable,str(PORT/"campaign_queue.py"),"--max-jobs","1"])
        if status:
            publish()
            raise SystemExit(status)
