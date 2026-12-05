"""Run the frozen independent archive checks on the T4 namespace in bounded batches."""
import os
from pathlib import Path

from ledger import ROOT, digest, read, save

SOURCE = ROOT / "scripts/continuation_study"
RECORD_HASH = "9e2f01a7d7e237e6c99d8db4e3cb5ea11a112769bdb96c668641275860356f81"
STAT_HASH = "71c0ea4a46c649212dc7e11bf2715297e316e8256122ecbd87cb7fb59b5ac827"


def archive_program():
    path = SOURCE / "audit_records.py"
    if digest(path) != RECORD_HASH:
        raise RuntimeError("Archive auditor changed")
    s = path.read_text()
    for old, new in [
        (
            "BASE=ROOT/'results/IntegratedStudyCampaign';OUT=Path(os.environ['IEC_PROFILE_RUN_DIR'])",
            "",
        ),
        ("for job in manifest['jobs']:", "for job in batch:"),
        (
            "ledger=[json.loads(x) for x in (BASE/'runs.jsonl').read_text().splitlines()]",
            "",
        ),
        (
            "used=sum(x.get('cpu_seconds',0) for x in ledger if x['event'] in ('finished','allowance'))",
            "",
        ),
    ]:
        if s.count(old) != 1:
            raise ValueError("Changed audit binding")
        s = s.replace(old, new)
    return compile(s, str(path), "exec")


def run(ledger):
    if ledger.s["completed"] != len(ledger.jobs):
        raise RuntimeError("Incomplete T4 cohort")
    ledger.verify()
    if ledger.s["primary_completed"] != 1656:
        raise RuntimeError("Incomplete focused primary cohort")
    amendment = read(ledger.base / "focused-amendment.json")
    archive = archive_program()
    completed = ledger.s.setdefault("audited_batches", {})
    audit = ledger.base / "final-audit"
    audit.mkdir(exist_ok=True)
    for i in range(0, len(ledger.jobs), 12):
        batch = ledger.jobs[i : i + 12]
        out = audit / f"jobs-{i:04d}"
        report = out / "audit-records.json"
        if str(i) in completed:
            if digest(report) != completed[str(i)]:
                raise ValueError("Changed audit receipt")
            continue
        out.mkdir(exist_ok=True)
        exec(
            archive, dict(BASE=ledger.base, OUT=out, batch=batch, used=ledger.s["cpu"])
        )
        row = read(report)
        if row["completed_jobs"] != [j["id"] for j in batch] or row["pending_jobs"]:
            raise ValueError("Missing verified job")
        completed[str(i)] = digest(report)
        ledger.checkpoint(None, "archive audit", [out], [], {})
    path = SOURCE / "audit_statistics.py"
    if digest(path) != STAT_HASH:
        raise RuntimeError("Statistical auditor changed")
    os.environ["IEC_PROFILE_RUN_DIR"] = str(audit)
    exec(
        compile(path.read_text(), str(path), "exec"),
        dict(__name__="__main__", __file__=str(path)),
    )
    evidence = dict(
        jobs=len(ledger.jobs), primary_jobs=1656, original_jobs=1704,
        supplemental_jobs=len(amendment["supplemental"]),
        partial=list(amendment["partial"]), omitted_unstarted=amendment["unstarted"],
        amendment_sha256=ledger.s["focused"],
        batches=len(completed),
        statistics_sha256=digest(audit / "audit-statistics.json"),
        original_archive_auditor=RECORD_HASH,
        original_statistical_auditor=STAT_HASH,
    )
    save(audit / "verified.json", evidence)
    ledger.s["audit_complete"] = digest(audit / "verified.json")
    ledger.checkpoint(
        None,
        "independent verification complete",
        [audit / "verified.json", audit / "audit-statistics.json"],
        [],
        {},
    )
