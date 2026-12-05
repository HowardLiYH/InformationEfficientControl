"""One verified Git generation per safe boundary. Financial units are conservative bounds."""
from pathlib import Path
import hashlib
import json
import os
import resource
import shutil
import signal
import subprocess
import time
import uuid

from focused import primary, primary_digest

ROOT = Path(__file__).resolve().parents[2]
AREA = Path("results/ColabProduction")
MANIFEST = Path("research/IntegratedStudy/Campaign/JOB_MANIFEST.json")
MANIFEST_HASH = "f94bfbe65728bf61264a433c1565731fa8c31ec08bdbf1656d3f774889e07d8a"
CPU_LIMIT = 612000  # preserve separate 10-hour audit reserve within 648000
UNIT_LIMIT = 170.0
RATE = 1.50  # conservative bound for the verified 1.32-unit/h T4 allocation
RELEASE_SECONDS = 120
MAX_SLICE = 480
HISTORICAL_CPU = 35959.558318 + 1523.749950714
HISTORICAL_BYTES = (
    160 * 1024**2
)  # conservative fixed footprint of Mac + development results


def read(path):
    return json.loads(path.read_text())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    with tmp.open("w") as f:
        json.dump(obj, f, sort_keys=True, separators=(",", ":"), allow_nan=False)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def git(root, *args):
    return subprocess.check_output(
        ["git", *args], cwd=root, text=True, timeout=90
    ).strip()


def vm_identity():
    import socket

    boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip()
    return hashlib.sha256((boot + " " + socket.gethostname()).encode()).hexdigest()


def cpu():
    children = resource.getrusage(resource.RUSAGE_CHILDREN)
    return time.process_time() + children.ru_utime + children.ru_stime


def schedule(root):
    if digest(root / MANIFEST) != MANIFEST_HASH:
        raise ValueError("Frozen schedule digest differs")
    jobs = read(root / MANIFEST)["jobs"]
    if len({j["id"] for j in jobs}) != len(jobs) or len(jobs) != 1704:
        raise ValueError("Invalid frozen schedule")
    state = root / AREA / "state.json"
    anchor = read(state).get("focused") if state.is_file() else None
    if not anchor:
        return jobs
    path = root / AREA / "focused-amendment.json"
    if digest(path) != anchor:
        raise ValueError("Amendment record changed")
    record = read(path)
    excluded = [j["id"] for j in jobs if not primary(j)]
    if (record["primary_sha256"] != primary_digest(jobs) or record["excluded"] != excluded
            or record["original_manifest"] != MANIFEST_HASH
            or set(record["supplemental"]) != set(excluded).intersection(
                j["id"] for j in jobs[:record["completed_at_amendment"]])):
        raise ValueError("Amended design or supplemental provenance mismatch")
    return [j for j in jobs if primary(j) or j["id"] in record["supplemental"]]


def verify_complete(folder, job):
    record = read(folder / "DONE.json")
    if record["job"] != job or record["status"] != "complete":
        raise ValueError(f"Invalid completion marker for {job['id']}")
    for name, expected in record["sha256"].items():
        path = folder / name
        if (
            not path.resolve().is_relative_to(folder.resolve())
            or digest(path) != expected
        ):
            raise ValueError(f"Corrupt job artifact {name}")
    return digest(folder / "DONE.json")


class Ledger:
    def __init__(self, root, jobs):
        self.root, self.jobs = root, jobs
        self.base = root / AREA
        self.file = self.base / "state.json"
        self.owner = str(uuid.uuid4())
        self.s = (
            read(self.file)
            if self.file.exists()
            else dict(
                version=1,
                manifest=MANIFEST_HASH,
                completed=0,
                cpu=HISTORICAL_CPU,
                units=0.0,
                wall=0.0,
                gpu=0.0,
                owner=None,
                reserved_cpu=0.0,
                last_meter=None,
                job_cpu=0.0,
                retained_bytes=0,
                active_bytes=0,
                receipts={},
                active_files={},
                ready=None,
            )
        )
        if self.s["manifest"] != MANIFEST_HASH or self.s["cpu"] < HISTORICAL_CPU:
            raise ValueError("Ledger provenance mismatch")
        self.start_cpu, self.start_wall = cpu(), time.monotonic()
        self.hit_limit = False
        self.next_deadline = None

    def verify(self):
        s = self.s
        expected = [j["id"] for j in self.jobs[: s["completed"]]]
        if not 0 <= s["completed"] <= len(self.jobs) or set(s["receipts"]) != set(
            expected
        ):
            raise ValueError("Completion index is not a contiguous frozen prefix")
        for job in self.jobs[: s["completed"]]:
            if (
                verify_complete(self.base / "tasks" / job["id"], job)
                != s["receipts"][job["id"]]
            ):
                raise ValueError("Unexpected historical receipt")
        if s.get("focused"):
            record = read(self.base / "focused-amendment.json")
            supplements = record["supplemental"]
            if (s["primary_completed"] != s["completed"] - len(supplements)
                    or any(s["receipts"].get(k) != v for k, v in supplements.items())):
                raise ValueError("Incorrect primary or supplemental receipt count")
            for partial in record["partial"].values():
                for name, sha in partial["files"].items():
                    if digest(self.base / name) != sha:
                        raise ValueError("Archived partial recovery evidence changed")
        for name, sha in s["active_files"].items():
            if digest(self.base / name) != sha:
                raise ValueError("Active recovery checkpoint is corrupt")

    def publish(self, paths, event):
        save(self.file, self.s)
        rel = [str(p.relative_to(self.root)) for p in (*paths, self.file)]
        if git(self.root, "diff", "--cached", "--name-only"):
            raise RuntimeError("Unexpected staged changes in dedicated checkout")
        git(self.root, "add", "-A", "--", *rel)
        git(self.root, "commit", "-qm", "T4 production: " + event)
        git(self.root, "push", "--quiet", "origin", "HEAD:refs/heads/main")
        if git(self.root, "ls-remote", "origin", "refs/heads/main").split()[0] != git(
            self.root, "rev-parse", "HEAD"
        ):
            raise RuntimeError("Remote receipt unconfirmed; reload private main")
        # The old lease guards publication. Extend only after the new generation
        # is acknowledged, counting Git time inside the newly committed slice.
        if self.next_deadline is not None and self.s["owner"] == self.owner:
            delay = self.next_deadline - time.monotonic()
            if delay <= 0:
                raise RuntimeError("Checkpoint publication exceeded its watchdog")
            signal.setitimer(signal.ITIMER_REAL, delay)

    def acquire(self, vm, retired, session_start, setup_cpu):
        s = self.s
        if s.get("audit_complete") and not s["owner"]:
            return False
        now = time.time()
        if not 0 <= now - session_start < 1800:
            raise RuntimeError("A newly allocated dedicated VM is required")
        if s["owner"]:
            if retired != s["owner"] or s.get("vm") == vm:
                raise RuntimeError("Previous worker requires verified VM termination")
            # Conservatively include the interval since the last receipt until this
            # connection. Offline time can be reconciled against actual billing later.
            lost = s["reserved_cpu"]
            # An interrupted receipt may have spent part of the release tail.
            s["cpu"] += lost + RELEASE_SECONDS
            if s.get("reserved_job"):
                s["job_cpu"] += s["reserved_cpu"]
            s["units"] += (
                (max(0.0, session_start - s["last_meter"]) + now - session_start)
                * RATE
                / 3600
            )
        else:
            s["units"] += (now - session_start) * RATE / 3600
        s["cpu"] += setup_cpu
        s.update(owner=self.owner, vm=vm, last_meter=now)
        s["wall"] += now - session_start
        self.start_cpu, self.start_wall = cpu(), time.monotonic()
        self.arm()
        if self.hit_limit:
            raise RuntimeError("Insufficient remaining budget for session admission")
        path = self.base / "sessions" / (self.owner + ".json")
        save(
            path,
            dict(
                vm=vm,
                owner=self.owner,
                previous_retired=retired,
                code=os.environ.get("IEC_DISPATCH_CODE"),
                setup_cpu_seconds=setup_cpu,
                allocation_start=session_start,
                claimed=now,
                rate_bound=RATE,
            ),
        )
        self.publish([path], "claim exclusive T4 worker")
        return True

    def arm(self, job=None):
        s = self.s
        # Reserve the next slice *before* publishing its parent generation. All
        # child processes inherit the single-core affinity. Keep a separate tail
        # for the last Git receipt and accelerator release.
        remaining = min(
            (648000 if s["completed"] == len(self.jobs) else CPU_LIMIT)
            - s["cpu"]
            - RELEASE_SECONDS,
            (UNIT_LIMIT - s["units"]) * 3600 / RATE - RELEASE_SECONDS,
            MAX_SLICE,
        )
        if job:
            # The frozen estimate still limits the size of an individual grant.
            # Actual job CPU is cumulative and may span many verified grants.
            remaining = min(remaining, job["cpu_reservation"])
        s["reservation_policy"] = "renewable-checkpoint-v2"
        s["reserved_job"] = job["id"] if job else None
        if remaining < 5:
            self.next_deadline = None
            self.hit_limit = True
            s["reserved_cpu"] = 0.0
            signal.setitimer(signal.ITIMER_REAL, RELEASE_SECONDS)
            return
        s["reserved_cpu"] = remaining
        self.next_deadline = self.start_wall + remaining - 1
        delay = self.next_deadline - time.monotonic()
        if delay <= 0:
            raise RuntimeError("Checkpoint preparation exceeded the segment watchdog")
        old_timer = signal.getitimer(signal.ITIMER_REAL)[0]
        signal.setitimer(signal.ITIMER_REAL, min(delay, old_timer) if old_timer else delay)

    def checkpoint(self, job, event, paths, active, metrics, done=False):
        s = self.s
        if s["owner"] != self.owner:
            raise RuntimeError("Unowned checkpoint")
        if job and job != self.jobs[s["completed"]]:
            raise ValueError("Out-of-order job")
        now, wall, seconds = time.time(), time.monotonic(), cpu()
        dc = seconds - self.start_cpu
        if dc < 0:
            raise RuntimeError("Nonmonotonic CPU accounting")
        if dc > s["reserved_cpu"] + 1:
            raise RuntimeError("Segment exceeded its durable reservation")
        s["cpu"] += dc
        if job:
            s["job_cpu"] += dc
        s["units"] += max(0.0, now - s["last_meter"]) * RATE / 3600
        s["wall"] += wall - self.start_wall
        s["last_meter"] = now
        s["gpu"] += metrics.get("gpu_stream_seconds", 0.0)
        s["active_files"] = {str(p.relative_to(self.base)): digest(p) for p in active}
        # Shared source inputs are counted once. Each task has a disjoint directory.
        already = s.setdefault("retained_inputs", {})
        new_inputs = {
            str(p.relative_to(self.base)): p.stat().st_size
            for p in active
            if p.parent == self.base / "inputs"
            and str(p.relative_to(self.base)) not in already
        }
        size = sum(
            p.stat().st_size for p in active if p.parent != self.base / "inputs"
        ) + sum(new_inputs.values())
        s["active_bytes"] = size
        cache = self.root / "cache/IntegratedStudyCampaign"
        if (
            sum(p.stat().st_size for p in cache.glob("ranges-*/*.bin"))
            > 300 * 1024**2
        ):
            raise RuntimeError("Selective transport cache ceiling")
        overhead = (
            sum(
                p.stat().st_size
                for sub in ("readiness", "accounting", "sessions", "final-audit")
                for p in (self.base / sub).rglob("*")
                if p.is_file()
            )
            if not job or done
            else s.get("overhead_bytes", 0)
        )
        s["overhead_bytes"] = overhead
        if (
            size + s["retained_bytes"] + overhead + HISTORICAL_BYTES >= 4 * 1024**3
            or shutil.disk_usage(self.root).free < 5 * 1024**3 + 64 * 1024**2
        ):
            raise RuntimeError("Campaign storage reserve")
        label = job["id"] if job else "readiness"
        receipt = self.base / "accounting" / (label + ".jsonl")
        receipt.parent.mkdir(parents=True, exist_ok=True)
        with receipt.open("a") as f:
            f.write(
                json.dumps(
                    dict(
                        event=event,
                        owner=self.owner,
                        epoch=now,
                        cpu_seconds=dc,
                        wall_seconds=wall - self.start_wall,
                        **metrics,
                    ),
                    allow_nan=False,
                )
                + "\n"
            )
        if done:
            s["receipts"][label] = verify_complete(self.base / "tasks" / label, job)
            if not primary(job) or not s.get("focused"):
                raise ValueError("Only focused primary jobs may be admitted")
            s["completed"] += 1
            s["primary_completed"] += 1
            s["retained_bytes"] += size
            already.update(new_inputs)
            s.update(active_files={}, active_bytes=0, job_cpu=0.0)
        self.start_cpu, self.start_wall = seconds, wall
        # The last acknowledged generation retains its reservation until this push succeeds.
        next_job = (
            self.jobs[s["completed"]] if s["completed"] < len(self.jobs) else None
        )
        self.arm(next_job if s["ready"] and not event.startswith("setup") else None)
        self.publish([*paths, receipt], event + " " + label)
        if self.hit_limit:
            self.close("resource limit at verified boundary")
            raise RuntimeError("Resource limit at verified boundary")

    def close(self, reason):
        s = self.s
        now = time.time()
        last_cpu = cpu() - self.start_cpu
        s["cpu"] += last_cpu + RELEASE_SECONDS
        s["units"] += (max(0.0, now - s["last_meter"]) + RELEASE_SECONDS) * RATE / 3600
        s["wall"] += time.monotonic() - self.start_wall
        s.update(owner=None, reserved_cpu=0.0, last_meter=now, stop=reason)
        path = self.base / "sessions" / (self.owner + "-end.json")
        save(
            path,
            dict(
                reason=reason,
                epoch=now,
                publishing_release_allowance_seconds=RELEASE_SECONDS,
                tail_cpu_upper_bound=RELEASE_SECONDS,
            ),
        )
        self.publish([path], reason)
        signal.setitimer(signal.ITIMER_REAL, 0)
