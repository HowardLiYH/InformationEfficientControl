"""Prepare one verified interrupted-owner reconciliation in a clean private-main checkout."""
import argparse
from datetime import datetime
import math
from ledger import AREA, ROOT, RATE, RELEASE_SECONDS, Ledger, digest, git, save, schedule


def prepare(root, expected_commit, expected_owner, verified_absent_by):
    if (git(root,"rev-parse","HEAD") != expected_commit
            or git(root,"branch","--show-current") != "main"
            or git(root,"status","--porcelain","--",str(AREA))):
        raise RuntimeError("Checkpoint or production namespace changed")
    remote=git(root,"ls-remote","origin","refs/heads/main").split()[0]
    if remote != expected_commit:
        raise RuntimeError("Private main advanced; reconcile its latest verified receipt")
    ledger=Ledger(root,schedule(root))
    ledger.verify()
    s=ledger.s
    if not expected_owner or s["owner"] != expected_owner:
        raise RuntimeError("Owner mismatch or reservation already settled")
    end=verified_absent_by.timestamp()
    now=datetime.now().timestamp()
    if not s["last_meter"]<=end<=now or verified_absent_by.utcoffset() is None:
        raise ValueError("Invalid UTC-offset or zero-session observation time")
    lost=s["reserved_cpu"]
    gap=end-s["last_meter"]
    if not math.isfinite(lost) or lost<0:
        raise ValueError("Invalid outstanding debit")
    record=dict(owner=expected_owner,vm=s["vm"],checkpoint=expected_commit,
                checkpoint_state_sha256=digest(ledger.file),job=s["reserved_job"],
                previous_job_cpu=s["job_cpu"],previous_cpu=s["cpu"],previous_units=s["units"],
                completed=s["completed"],active_files_verified=len(s["active_files"]),
                source="Operator verified zero active sessions in the Colab UI",
                previous_vm_absent_by=verified_absent_by.isoformat(),
                outstanding_cpu_charged=lost,release_cpu_allowance=RELEASE_SECONDS,
                elapsed_allocation_upper_seconds=gap,unit_upper_charge=gap*RATE/3600)
    s["cpu"]+=lost+RELEASE_SECONDS
    if s["reserved_job"]:s["job_cpu"]+=lost
    s["units"]+=record["unit_upper_charge"]
    s["unobserved_wall_upper_seconds"]=s.get("unobserved_wall_upper_seconds",0)+gap
    # Keep measured wall and CUDA time separate from this uncertain allowance.
    s.update(owner=None,reserved_job=None,reserved_cpu=0.,last_meter=end,
             stop="verified VM termination; interrupted reservation reconciled")
    dest=ledger.base/"sessions"/(expected_owner+"-retired.json")
    if dest.exists():raise RuntimeError("Duplicate retirement record")
    save(dest,record)
    save(ledger.file,s)
    return record


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--checkpoint",required=True)
    p.add_argument("--confirmed-ended-owner",required=True)
    p.add_argument("--absent-by",required=True,type=datetime.fromisoformat)
    a=p.parse_args()
    print(prepare(ROOT,a.checkpoint,a.confirmed_ended_owner,a.absent_by))
