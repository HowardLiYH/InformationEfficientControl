#!/usr/bin/env python3
"""Read-only Git evidence verification. Writes only this repository's result file."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument("--source-manifest", type=Path, required=True,
                    help="Original joint-review manifest with local repository paths")
parser.add_argument("--output", type=Path, default=Path("references/preservation_after.json"),
                    help="Result path relative to this repository; use a phase-specific path to preserve prior evidence")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
before = json.loads((root / "references/preservation_before.json").read_text())
paths = {r["label"]: r["repo"] for r in json.loads(args.source_manifest.read_text())}
env = dict(os.environ, GIT_OPTIONAL_LOCKS="0")

def git(repo, *command, check=True):
    return subprocess.run(["git", "-C", repo, *command], capture_output=True,
                          check=check, env=env)

after, errors = [], []
for row in before:
    repo = paths[row["label"]]
    head = git(repo, "rev-parse", "HEAD").stdout.decode().strip()
    status = git(repo, "status", "--porcelain=v1").stdout.decode().strip()
    tree = git(repo, "rev-parse", row["commit"]+"^{tree}").stdout.decode().strip()
    checked = []
    for f in row["files"]:
        result = git(repo, "show", row["commit"]+":"+f["path"], check=False)
        if f.get("present") is False:
            ok = result.returncode != 0
            item = {"path": f["path"], "present": result.returncode == 0, "matches": ok}
        else:
            digest = hashlib.sha256(result.stdout).hexdigest()
            ok = result.returncode == 0 and digest == f["sha256"]
            item = {"path": f["path"], "sha256": digest, "matches": ok}
        if not ok:
            errors.append(row["label"]+":"+f["path"])
        checked.append(item)
    same = head == row["head"] and status == row["status"] and tree == row["pinned_tree"]
    if not same:
        errors.append(row["label"]+":HEAD/status/tree")
    after.append({"label": row["label"], "commit": row["commit"], "head": head,
                  "status": status, "pinned_tree": tree, "unchanged": same,
                  "files": checked})
out = {"date": "2026-12-01", "read_only": True, "errors": errors, "snapshots": after,
       "all_preserved": not errors}
destination = (root / args.output).resolve()
if not destination.is_relative_to(root):
    raise SystemExit("Output must remain inside this repository.")
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(json.dumps(out, indent=2)+"\n")
print(json.dumps({"all_preserved": not errors, "snapshots": len(after),
                  "present_file_checks": sum("sha256" in f for r in after for f in r["files"]),
                  "absent_file_checks": sum("present" in f for r in after for f in r["files"]),
                  "errors": errors}))
raise SystemExit(bool(errors))
