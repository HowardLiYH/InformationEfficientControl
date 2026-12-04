"""One-time turnover debit. Run in a reconciled, verified, idle campaign checkout."""
import json
from pathlib import Path
import subprocess
import sys

HERE = Path.cwd()
AREA = Path("results/ColabProduction")
KEY = "d0_smt_turnover_v1"
def git(*args):
    return subprocess.check_output(["git",*args],text=True).strip()

def reserve():
    sys.path.insert(0,str(HERE/"scripts/t4production"))
    from ledger import Ledger, schedule, save
    state = AREA/"state.json"
    sha = git("rev-parse","HEAD")
    if git("status","--porcelain") or git("branch","--show-current")!="main" or git("ls-remote","origin","refs/heads/main").split()[0]!=sha:
        raise RuntimeError("Clean, current, dedicated private-main checkout required")
    ledger = Ledger(HERE,schedule(HERE))
    ledger.verify()
    s=ledger.s
    if s.get("owner") or s.get("reserved_cpu") or s.get("audit_complete") or s["completed"]==1704:
        raise RuntimeError("Turnover must be verified and the previous reservation reconciled")
    if KEY in s:
        raise RuntimeError("This development trial has already been reserved")
    # Upper accounting for 20 allocated minutes plus a 4-minute release allowance.
    if s["cpu"]+2880>170*3600 or s["units"]+.60>170:
        raise RuntimeError("Insufficient pre-audit CPU or unit allowance")
    s[KEY]=dict(parent=sha,job_count=s["completed"],cpu_seconds=2880,units=.60,
                purpose="one D0 serial/two-worker development allocation; conservative debit")
    s["cpu"]+=2880
    s["units"]+=.60
    save(state,s)
    git("add","--",str(state))
    git("commit","-qm","Reserve bounded D0 turnover benchmark before allocation")
    git("push","origin","HEAD:refs/heads/main")
    if git("ls-remote","origin","refs/heads/main").split()[0]!=git("rev-parse","HEAD"):
        raise RuntimeError("Verify remote receipt before allocating")
    print("Verified reservation",git("rev-parse","HEAD"))

if __name__=="__main__":
    reserve()
