"""Bare-remote failure injection, no model, cloud account or production inputs."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from store import git, Store, QUANTUM


class RecoveryTest(unittest.TestCase):
    def test_disappearing_worker(self):
        with tempfile.TemporaryDirectory() as base:
            base=Path(base)
            remote=base/"remote.git"
            git(base,"init","-q","--bare","-b","main",str(remote))
            def clone(name):
                repo=base/name
                git(base,"clone","-q",str(remote),str(repo))
                git(repo,"config","user.name","Development Test")
                git(repo,"config","user.email","test@example.invalid")
                return repo
            first=clone("first")
            git(first,"commit","--allow-empty","-qm","fixture")
            git(first,"push","-qu","origin","main")
            platform={"compatibility":{"gpu":"test"}}
            def open_store(root):
                return Store(root,["test-job"],platform)
            stale=open_store(clone("stale"))
            worker=open_store(first)
            worker.acquire()
            with self.assertRaises(subprocess.CalledProcessError):
                stale.acquire()
            path=worker.dir/"query-fixture"
            path.write_bytes(b"verified contact replay and RNG fixture")
            worker.checkpoint("test-job",[path],dict(cpu_seconds=2.0))
            # Kill a child before its next transaction. Discard its scratch checkout.
            killed=subprocess.run([sys.executable,"-c",
                "import os,sys,signal; from pathlib import Path; "
                "Path(sys.argv[1]).write_bytes(b'unpublished replacement'); "
                "os.kill(os.getpid(),signal.SIGKILL)",str(path)])
            self.assertLess(killed.returncode,0)
            new=open_store(clone("cold"))
            with self.assertRaises(RuntimeError):
                new.acquire()
            different=Store(clone("different"),["test-job"],{"compatibility":{"gpu":"other"}})
            with self.assertRaisesRegex(RuntimeError,"Changed GPU"):
                different.acquire(worker.owner)
            new.acquire(worker.owner)
            self.assertEqual(new.state["billed_dev_cpu_seconds"],2+QUANTUM)
            self.assertEqual((new.dir/path.name).read_bytes(),b"verified contact replay and RNG fixture")
            new.checkpoint("test-job",[],dict(cpu_seconds=3.0),finished=True)
            done=open_store(clone("audit"))
            self.assertFalse(done.acquire())
            self.assertEqual(done.state["completed"],["test-job"])
            (done.dir/path.name).write_bytes(b"damage")
            with self.assertRaisesRegex(ValueError,"hash"):
                done.verify()


if __name__=="__main__":
    unittest.main()
