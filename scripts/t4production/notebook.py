"""Called by the single Colab cell after its pinned source hash is checked."""
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
import time

REPO = "HowardLiYH/InformationEfficientControl"
SCIENCE = "103cb321a117d39186341e9571046e411bf18b0a"


def allocation_start():
    # The container init process predates the notebook kernel. Never substitute
    # the cell start for many minutes spent holding a paid accelerator.
    boot = int(
        next(
            x.split()[1]
            for x in Path("/proc/stat").read_text().splitlines()
            if x.startswith("btime ")
        )
    )
    ticks = int(Path("/proc/1/stat").read_text().rsplit(")", 1)[1].split()[19])
    return boot + ticks / os.sysconf("SC_CLK_TCK") - 1


def run(token, pin, startup_guard):
    import requests

    os.sched_setaffinity(0, {min(os.sched_getaffinity(0))})
    start = allocation_start()
    if not 0 <= time.time() - start < 900:
        raise RuntimeError(
            "Dedicated runtime start time could not be bounded; reconcile the allocation before resuming."
        )
    gpu = subprocess.check_output(
        ["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"], text=True
    ).strip()
    if gpu != "Tesla T4":
        raise RuntimeError("Assigned accelerator is " + gpu)
    if shutil.disk_usage("/content").free < 6 * 1024**3:
        raise RuntimeError("Insufficient free scratch space")
    r = requests.get(
        "https://api.github.com/repos/" + REPO,
        headers={"Authorization": "Bearer " + token},
        timeout=15,
    )
    r.raise_for_status()
    repo = r.json()
    if (
        repo["full_name"] != REPO
        or not repo["private"]
        or not repo["permissions"]["push"]
    ):
        raise RuntimeError("Private Contents read/write access missing")
    clean = os.environ.copy()
    threads = (
        "OMP_NUM_THREADS",
        "OPENBLAS_NUM_THREADS",
        "MKL_NUM_THREADS",
        "NUMEXPR_NUM_THREADS",
        "VECLIB_MAXIMUM_THREADS",
        "RAYON_NUM_THREADS",
        "POLARS_MAX_THREADS",
        "BLIS_NUM_THREADS",
    )
    clean.update({k: "1" for k in threads})
    clean.update(
        CUBLAS_WORKSPACE_CONFIG=":4096:8",
        TOKENIZERS_PARALLELISM="false",
        SDL_VIDEODRIVER="dummy",
        SDL_AUDIODRIVER="dummy",
        PYTHONHASHSEED="0",
        PYTHONDONTWRITEBYTECODE="1",
        IEC_CODE=SCIENCE,
        IEC_DISPATCH_CODE=pin,
        IEC_ALLOCATION_START=str(start),
    )
    with tempfile.TemporaryDirectory(prefix="iec-production-", dir="/content") as tmp:
        temp = Path(tmp)
        work = temp / "repo"
        ask = temp / "git-askpass"
        ask.write_text(
            '#!/bin/sh\ncase "$1" in *Username*) echo x-access-token;; *) printf "%s\\n" "$IEC_PRIVATE_GIT";; esac\n'
        )
        ask.chmod(0o700)
        secure = dict(
            clean,
            GIT_TERMINAL_PROMPT="0",
            GIT_ASKPASS=str(ask),
            IEC_PRIVATE_GIT=token,
            GIT_CONFIG_COUNT="1",
            GIT_CONFIG_KEY_0="credential.helper",
            GIT_CONFIG_VALUE_0="",
        )

        def git(*args, cwd=None, **kwargs):
            subprocess.run(
                ["git", *args],
                cwd=cwd or temp,
                env=secure,
                check=True,
                timeout=90,
                **kwargs,
            )

        git(
            "clone",
            "-q",
            "--depth=1",
            "--filter=blob:none",
            "--no-checkout",
            "-b",
            "main",
            "https://github.com/" + REPO + ".git",
            str(work),
        )
        essential = [
            "scripts/t4production",
            "research/IntegratedStudy/Campaign/JOB_MANIFEST.json",
            "results/ColabProduction/state.json",
            "results/ColabProduction/focused-amendment.json",
        ]
        git(
            "sparse-checkout",
            "set",
            "--no-cone",
            "--stdin",
            cwd=work,
            text=True,
            input="".join("/" + x + "\n" for x in essential),
        )
        git("checkout", "-q", "main", cwd=work)
        git("fetch", "-q", "--depth=1", "origin", pin, cwd=work)
        git("diff", "--quiet", pin, "HEAD", "--", *essential[:2], cwd=work)
        git("config", "user.name", "IEC Colab T4", cwd=work)
        git(
            "config",
            "user.email",
            "colab-production@users.noreply.github.com",
            cwd=work,
        )
        # The claim creates a session receipt under this directory.
        git(
            "sparse-checkout",
            "add",
            "--no-cone",
            "/results/ColabProduction/sessions/",
            cwd=work,
        )
        state = work / "results/ColabProduction/state.json"
        ledger = json.loads(state.read_text()) if state.exists() else {}
        if not ledger.get("focused"):
            raise RuntimeError("Focused schedule has not been reconciled")
        if ledger.get("stop") == "resource limit at verified boundary":
            raise RuntimeError("Prior worker reached a recorded resource limit")
        if ledger.get("owner"):
            print("Last private-main worker:", ledger["owner"], flush=True)
            retired = input(
                "Only after verifying its VM ended in Manage sessions, enter that worker ID: "
            ).strip()
            if retired != ledger["owner"]:
                raise RuntimeError("Old VM termination unverified")
            secure["IEC_RETIRED"] = retired
        if ledger.get("audit_complete") and not ledger.get("owner"):
            print("All 1,656 primary jobs have audited receipts.")
            return
        rate = 1.5
        previous = ledger["last_meter"] if ledger.get("owner") else start
        seconds = (
            (170 - ledger.get("units", 0)) * 3600 / rate
            - max(0, time.time() - previous)
            - 120
        )
        if seconds < 60:
            raise RuntimeError("Remaining allocation cannot support another session")
        deadline = time.monotonic() + seconds
        envdir = temp / "venv"
        subprocess.run(
            [
                sys.executable,
                "-m",
                "venv",
                "--without-pip",
                "--system-site-packages",
                str(envdir),
            ],
            env=clean,
            check=True,
            timeout=30,
        )
        child = subprocess.Popen(
            [str(envdir / "bin/python"), "-u", "scripts/t4production/session.py"],
            cwd=work,
            env=secure,
            start_new_session=True,
        )
        startup_guard.cancel()
        try:
            status = child.wait(timeout=max(0, deadline - time.monotonic()))
            if status:
                raise RuntimeError(
                    f"Worker exited {status}. Resume from verified private main after reconciling the stop."
                )
        finally:
            # Includes any Git or installer child left behind by a worker alarm.
            try:
                os.killpg(child.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
