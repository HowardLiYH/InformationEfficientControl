"""Production transport regressions against a real, disposable local Git remote."""
import json
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch
from types import SimpleNamespace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/t4production"))
import final_audit
import dispatch
import ledger
import session


def git(repo, *args):
    return subprocess.check_output(
        ["git", *args], cwd=repo, text=True, stderr=subprocess.PIPE
    ).strip()


class Contract(unittest.TestCase):
    def test_frozen_manifest_and_routes(self):
        jobs = ledger.schedule(ROOT)
        self.assertEqual(len(jobs), 1704)
        ordered = set()
        for j in jobs:
            self.assertTrue(set(dispatch.dependency_ids(j)) <= ordered)
            ordered.add(j["id"])
        self.assertEqual(len(set(j["episode"] for j in jobs)), 124)
        self.assertEqual(
            ledger.digest(ROOT / "results/IntegratedStudyCampaign/PAUSE_REQUEST.json"),
            session.FENCE,
        )
        self.assertTrue(all((ROOT / p).exists() for p in session.INPUTS))
        self.assertFalse(
            any(
                p.startswith("results/IntegratedStudyCampaign/tasks")
                for p in session.INPUTS
            )
        )
        self.assertIsNotNone(dispatch.job_program())
        self.assertIsNotNone(final_audit.archive_program())


class Transport(unittest.TestCase):
    def setUp(self):
        # Synthetic transport fixture; the actual Colab worker checks its own disk.
        disk = patch.object(ledger.shutil, "disk_usage", return_value=SimpleNamespace(free=12*1024**3))
        disk.start()
        self.addCleanup(disk.stop)
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(signal.setitimer, signal.ITIMER_REAL, 0)
        root = Path(temp.name)
        self.remote = root / "remote.git"
        git(root, "init", "--bare", "-b", "main", str(self.remote))
        self.first = root / "worker1"
        self.clone(self.first)
        (self.first / "manifest").write_text("fixture")
        git(self.first, "add", "manifest")
        git(self.first, "commit", "-qm", "test fixture")
        git(self.first, "push", "-q", "origin", "main")
        self.other = root / "worker2"
        self.clone(self.other)
        self.jobs = [dict(id=k, cpu_reservation=100) for k in ("first", "second")]

    def clone(self, path):
        git(path.parent, "clone", "-q", str(self.remote), str(path))
        git(path, "config", "user.name", "transport test")
        git(path, "config", "user.email", "test@localhost")

    def claim(self, root, vm, retired=None):
        store = ledger.Ledger(root, self.jobs)
        self.assertTrue(store.acquire(vm, retired, time.time() - 0.1, 0.01))
        return store

    def test_concurrent_claim_remote_receipt(self):
        owner = self.claim(self.first, "A").owner
        with self.assertRaises(subprocess.CalledProcessError):
            self.claim(self.other, "B")
        remote = json.loads(
            git(self.remote, "show", "main:results/ColabProduction/state.json")
        )
        self.assertEqual(remote["owner"], owner)

    def test_restart_and_integrity(self):
        first = self.claim(self.first, "A")
        first.s["ready"] = "fixture"
        d = first.base / "tasks" / "first"
        d.mkdir(parents=True)
        journal = d / "journal.pkl"
        journal.write_bytes(b"fixture: RNG and cursor at fifth iteration")
        first.checkpoint(
            self.jobs[0],
            "physical iteration",
            [d],
            [journal],
            {"physics_scored_sequences": 1500},
        )
        git(self.other, "pull", "--ff-only", "-q")
        with self.assertRaises(RuntimeError):
            self.claim(self.other, "B")
        with self.assertRaises(RuntimeError):
            self.claim(self.other, "A", first.owner)
        recovered = self.claim(self.other, "B", first.owner)
        recovered.verify()
        self.assertGreaterEqual(
            recovered.s["cpu"], first.s["cpu"] + first.s["reserved_cpu"]
        )
        artifact = recovered.base / "tasks/first/journal.pkl"
        artifact.write_bytes(b"wrong")
        with self.assertRaises(ValueError):
            recovered.verify()
        git(self.other, "restore", "--", str(artifact.relative_to(self.other)))
        for j in self.jobs:
            folder = recovered.base / "tasks" / j["id"]
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "result").write_text("synthetic result")
            ledger.save(
                folder / "DONE.json",
                dict(
                    job=j,
                    status="complete",
                    sha256={"result": ledger.digest(folder / "result")},
                ),
            )
            recovered.checkpoint(
                j, "complete", [folder], list(folder.iterdir()), {}, True
            )
        recovered.s["audit_complete"] = "fixture"
        recovered.close("fixture complete")
        git(self.first, "pull", "--ff-only", "-q")
        final = ledger.Ledger(self.first, self.jobs)
        final.verify()
        self.assertEqual(final.s["completed"], 2)
        self.assertIsNone(final.s["owner"])
        self.assertFalse(final.acquire("C", None, time.time(), 0))
        (final.base / "tasks/first/result").write_text("tampered")
        with self.assertRaises(ValueError):
            final.verify()

    def test_checkpoint_renewal_after_lifetime_forecast(self):
        store=self.claim(self.first,"replacement")
        job=self.jobs[0]
        store.s["ready"]="fixture"
        store.s["job_cpu"]=2400.
        store.checkpoint(None,"admit next job",[],[],{})
        self.assertEqual(store.s["reserved_cpu"],job["cpu_reservation"])
        self.assertEqual(store.s["job_cpu"],2400.)
        for _ in range(2):
            store.checkpoint(job,"physical iteration",[],[],{})
        self.assertGreater(store.s["job_cpu"],2400.)
        self.assertEqual(store.s["reservation_policy"],"renewable-checkpoint-v2")
        self.assertGreater(signal.getitimer(signal.ITIMER_REAL)[0],90)
        self.assertLessEqual(signal.getitimer(signal.ITIMER_REAL)[0],job["cpu_reservation"])
        # An unverified generation cannot extend the previous watchdog.
        signal.setitimer(signal.ITIMER_REAL,11)
        store.arm(job)
        self.assertLessEqual(signal.getitimer(signal.ITIMER_REAL)[0],11)
        store.s["units"]=ledger.UNIT_LIMIT
        store.arm(job)
        self.assertTrue(store.hit_limit)

    def test_production_storage_floor(self):
        store=self.claim(self.first,"A")
        with patch.object(ledger.shutil,"disk_usage",return_value=SimpleNamespace(free=5*1024**3)):
            with self.assertRaisesRegex(RuntimeError,"storage reserve"):
                store.checkpoint(None,"fixture",[],[],{})

    def test_budget_stops_before_claim(self):
        for key, value in (("cpu", ledger.CPU_LIMIT - 1), ("units", ledger.UNIT_LIMIT)):
            store = ledger.Ledger(self.first, self.jobs)
            store.s[key] = value
            with self.assertRaises(RuntimeError):
                store.acquire("A", None, time.time(), 0)
            self.assertFalse(store.file.exists())
