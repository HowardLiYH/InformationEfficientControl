"""Single-writer, non-forced Git transactions for the private development journal."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time
import uuid

PREFIX = Path("results/ColabDevelopment")
HISTORICAL_CPU = 35959.558318
DEV_LIMIT = 5400  # conservative billed CPU seconds, including unresolved reservations
QUANTUM = 450


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


class Store:
    def __init__(self, root, schedule, platform):
        self.root = Path(root)
        self.dir = self.root / PREFIX
        self.dir.mkdir(parents=True, exist_ok=True)
        self.path = self.dir / "state.json"
        self.owner = str(uuid.uuid4())
        self.state = json.loads(self.path.read_text()) if self.path.exists() else dict(
            version=1, schedule=schedule, completed=[], owner=None, files={}, costs=[],
            prior_cpu_seconds=HISTORICAL_CPU, billed_dev_cpu_seconds=0., environments=[])
        if self.state["schedule"] != schedule or self.state["prior_cpu_seconds"] != HISTORICAL_CPU:
            raise ValueError("Schedule or inherited ledger changed")
        self.platform = platform
        self.verify()

    def verify(self):
        for name, expected in self.state["files"].items():
            path = self.dir / name
            if not path.resolve().is_relative_to(self.dir.resolve()) or sha(path) != expected:
                raise ValueError(f"Checkpoint hash mismatch: {name}")
        if self.state["completed"] != self.state["schedule"][:len(self.state["completed"])]:
            raise ValueError("Completion order no longer matches schedule")

    def publish(self, event):
        # A fresh checkout starts at remote main. Every generation is its child.
        # A concurrent writer or unrelated main update rejects this push.
        self.path.write_text(json.dumps(self.state, indent=2, sort_keys=True, allow_nan=False)+"\n")
        git(self.root, "add", "--", str(PREFIX))
        git(self.root, "commit", "--quiet", "-m", "Colab development: "+event, "--", str(PREFIX))
        git(self.root, "push", "--quiet", "origin", "HEAD:refs/heads/main")
        if git(self.root, "ls-remote", "origin", "refs/heads/main").split()[0] != git(self.root, "rev-parse", "HEAD"):
            raise RuntimeError("Remote receipt ambiguous. Reload private main before further work.")

    def acquire(self, retired=None):
        s = self.state
        if s["completed"] == s["schedule"]:
            return False
        if s["owner"]:
            # Replacement only after the operator has confirmed the listed VM ended.
            if retired != s["owner"]:
                raise RuntimeError("Outstanding owner "+s["owner"]+"; confirm its VM ended in Manage sessions")
            s["costs"].append(dict(event="lost-runtime", owner=retired, billed_cpu=s["reserved"]))
            s["billed_dev_cpu_seconds"] += s["reserved"]
        if s["billed_dev_cpu_seconds"] + QUANTUM > DEV_LIMIT:
            raise RuntimeError("Development CPU limit")
        if (s["completed"] or s["files"]) and s["environments"][-1]["compatibility"] != self.platform["compatibility"]:
            raise RuntimeError("Changed GPU/runtime signature. Hold the matched group for compatibility review.")
        s.update(owner=self.owner, reserved=QUANTUM)
        s["environments"].append(dict(**self.platform, owner=self.owner))
        self.publish("claim development worker")
        return True

    def checkpoint(self, job, files, cost, finished=False, release=False):
        s = self.state
        if s["owner"] != self.owner or job != s["schedule"][len(s["completed"])]:
            raise ValueError("Ownership or job mismatch")
        if cost["cpu_seconds"] > s["reserved"]:
            raise RuntimeError("CPU reservation exceeded")
        for path in files:
            s["files"][str(path.relative_to(self.dir))] = sha(path)
        self.verify()
        s["costs"].append(dict(job=job, owner=self.owner, epoch=time.time(), **cost))
        s["billed_dev_cpu_seconds"] += cost["cpu_seconds"]
        if finished:
            s["completed"].append(job)
        release |= s["completed"] == s["schedule"] or s["billed_dev_cpu_seconds"]+QUANTUM > DEV_LIMIT
        s.update(owner=None if release else self.owner, reserved=0 if release else QUANTUM)
        self.publish("verified "+job+(" complete" if finished else " checkpoint"))
        return release
