"""Read-only independent audit of development receipts and same-T4 restart equality."""
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
DATA = Path("results/ColabDevelopment")
COLD = "ec5f0678d1c878bd59a76d9760ae2dbb0fc0d15e"


def read(path):
    return json.loads((ROOT/path).read_text())


def audit():
    state = read(DATA/"state.json")
    assert state["completed"] == state["schedule"][:len(state["completed"])]
    assert state["owner"] is None and state["reserved"] == 0
    files = {p.relative_to(ROOT/DATA).as_posix() for p in (ROOT/DATA/"jobs").rglob("*") if p.is_file()}
    assert files == set(state["files"])
    for path, expected in state["files"].items():
        assert hashlib.sha256((ROOT/DATA/path).read_bytes()).hexdigest() == expected, path
    original = json.loads(subprocess.check_output(["git","show",f"{COLD}:{DATA}/state.json"],cwd=ROOT))
    assert original["owner"] is None and original["completed"] == ["fixed-input"]
    for name, digest in original["files"].items():
        if "/q00/" in name:
            assert state["files"][name] == digest, name
    before = original["environments"][-1]
    fresh_owner = next(row["owner"] for row in state["costs"] if row.get("job")=="U-fresh")
    after = next(row for row in state["environments"] if row["owner"]==fresh_owner)
    assert before["runtime"] != after["runtime"] and before["compatibility"] == after["compatibility"]
    by_job = {}
    candidates = arrays = 0
    for job in state["completed"]:
        costs = [r for r in state["costs"] if r.get("job")==job]
        directory = ROOT/DATA/"jobs"/job
        metrics = {k:round(sum(r[k] for r in costs),6) for k in ("cpu_seconds","wall_seconds","gpu_stream_seconds")}
        metrics.update({k:max(r[k] for r in costs) for k in ("peak_rss_bytes","peak_vram_bytes")})
        if (directory/"episode.json").exists():
            episode = read(directory/"episode.json")
            metrics.update({k:episode[k] for k in ("actions","first_hit","native_success","terminal_margin","queries","sequence_scores","future_latent_transitions")})
        if (directory/"query/search.json").exists():
            search = read(directory/"query/search.json")
            metrics.update({k:search[k] for k in ("sequence_scores","future_latent_transitions","physics_candidate_actions")})
        if job=="U-fresh":
            old = ROOT/DATA/"jobs/U-interrupted"
            names = {p.relative_to(old) for p in old.rglob("*.npz")}
            assert names == {p.relative_to(directory) for p in directory.rglob("*.npz")}
            for name in sorted(names):
                with np.load(old/name,allow_pickle=False) as a, np.load(directory/name,allow_pickle=False) as b:
                    assert set(a.files)==set(b.files)
                    for key in a.files:
                        assert a[key].dtype==b[key].dtype and a[key].shape==b[key].shape
                        assert a[key].tobytes()==b[key].tobytes(), (name,key)
                        arrays += 1
                    if name.name=="search.npz":
                        candidates += a["scores"].size+1
        by_job[job] = metrics
    known = sum(r.get("cpu_seconds",r.get("billed_cpu",0)) for r in state["costs"])
    assert abs(known-state["billed_dev_cpu_seconds"]) < 1e-5
    return dict(completed=state["completed"],pending=state["schedule"][len(state["completed"]):],verified_job_files=len(files), identical_arrays=arrays, matched_candidate_scores=candidates,
                cold_commit=COLD,first_vm=before["runtime"],replacement_vm=after["runtime"],
                platform=after["compatibility"], billed_dev_cpu_seconds=known,
                cumulative_cpu_hours=(known+state["prior_cpu_seconds"])/3600, jobs=by_job)


if __name__ == "__main__":
    print(json.dumps(audit(),indent=2))
