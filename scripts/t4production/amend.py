"""Apply once, after documented retirement, in a clean private-main evidence checkout."""
from pathlib import Path
import os

from focused import primary, primary_digest
from ledger import AREA, ROOT, Ledger, digest, git, read, save, schedule


def apply(root):
    jobs = schedule(root)
    base = root / AREA
    ledger = Ledger(root, jobs)
    s = ledger.s
    head = git(root, "rev-parse", "HEAD")
    if (s.get("focused") or s["owner"] or s["reserved_cpu"] or s.get("reserved_job")
            or s.get("audited_batches") or s.get("audit_complete")
            or s.get("stop") != "verified VM termination; interrupted reservation reconciled"):
        raise RuntimeError("Requires the original schedule and a verified, settled retirement")
    ledger.verify()
    excluded = [j["id"] for j in jobs if not primary(j)]
    supplemental = {k: s["receipts"][k] for k in excluded if k in s["receipts"]}
    current = jobs[s["completed"]]["id"]
    partial = {}
    if current in excluded and s["active_files"]:
        active = base / "active.pkl"
        if s["active_files"].get("active.pkl") != digest(active):
            raise ValueError("Missing verified active journal for partial physical repetition")
        dst = base / "supplemental" / current / "active.pkl"
        if dst.exists():
            raise ValueError("Existing supplemental archive")
        dst.parent.mkdir(parents=True, exist_ok=True)
        os.rename(active, dst)
        files = dict(s["active_files"])
        files[str(dst.relative_to(base))] = files.pop("active.pkl")
        partial[current] = dict(files=files, job_cpu=s["job_cpu"], active_bytes=s["active_bytes"])
        s["retained_bytes"] += s["active_bytes"]
        for name in files:
            if name.startswith("inputs/"):
                s["retained_inputs"][name] = (base / name).stat().st_size
        s.update(active_files={}, active_bytes=0, job_cpu=0.)
    record = dict(original_manifest=s["manifest"], primary_sha256=primary_digest(jobs),
                  original_count=1704, primary_count=1656, excluded=excluded,
                  supplemental=supplemental, partial=partial,
                  unstarted=[j for j in excluded if j not in supplemental and j not in partial],
                  retirement_parent=head, settled_state_sha256=digest(ledger.file),
                  completed_at_amendment=s["completed"],
                  resources_at_amendment={k:s[k] for k in ("cpu","units","wall","gpu")})
    file = base / "focused-amendment.json"
    save(file, record)
    s.update(focused=digest(file),primary_completed=s["completed"]-len(supplemental),
             stop="focused amendment ready")
    save(ledger.file,s)
    Ledger(root,schedule(root)).verify()
    return record


if __name__ == "__main__":
    import json
    print(json.dumps(apply(ROOT), default=str))
