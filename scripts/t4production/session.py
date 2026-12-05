"""Admit one foreground Colab worker, meter its setup, then execute the schedule."""
import os
from pathlib import Path
import subprocess
import sys
import time

from ledger import AREA, Ledger, ROOT, digest, git, read, schedule, vm_identity

# Scientific inputs only. Never materialize the old production task directory.
INPUTS = [
    "scripts/colab",
    "scripts/t4production",
    "scripts/continuation_study",
    "scripts/integrated",
    "scripts/dac1",
    "scripts/lgp2",
    "scripts/lgp4/portfolio.py",
    "scripts/ab3/fast_ranges.py",
    "references/AB4/ngc/history.py",
    "references/AB3/ngc/analysis/physical.py",
    "references/ApplicationBridge/ngc/ngc/cost.py",
    "references/ApplicationBridge/ngc/ngc/graph.py",
    "references/DAC1",
    "references/LGP2",
    "research/IntegratedStudy/Colab/assets.json",
    "research/IntegratedStudy/Colab/development-runtime.zip",
    "research/IntegratedStudy/Colab/T4_RECOVERY_AUDIT.json",
    "research/IntegratedStudy/Campaign/JOB_MANIFEST.json",
    "research/IntegratedStudy/Campaign/PREDECLARATION.json",
    "research/IntegratedStudy/Profiling/COHORT_LOCK.json",
    "governance/INTEGRATED_CAMPAIGN_LAUNCH.json",
    "results/AB1/access/nfwm-tree.txt",
    "results/DAC1/01-source-access/access.json",
    "results/DAC1/10-source-graph-storage-resumed/graph.json",
    "results/DAC1/06-indexed-prospective-inputs/lookup.json",
    "results/DAC1/06-indexed-prospective-inputs/inputs.json",
    "results/DAC1/06-indexed-prospective-inputs/metadata.npz",
    "results/IntegratedStudyProfile/01-development-source-inputs/inputs.json",
    *[
        f"results/IntegratedStudyProfile/01-development-source-inputs/D{i}.npz"
        for i in range(3)
    ],
    "results/IntegratedStudyCampaign/08-final-code-restoration/regression-U/shortlist.npz",
    "results/IntegratedStudyCampaign/08-final-code-restoration/fresh-episode/trajectory.npz",
    "results/IntegratedStudyCampaign/inputs",
    "results/IntegratedStudyCampaign/READINESS_READY.json",
    "results/IntegratedStudyCampaign/PAUSE_REQUEST.json",
]
FENCE = "ac74581c46d71e1664f5f3fbcd8abc8b6e1434fc075fd486bf7a7845215b0d4f"


def run():
    if (
        sys.prefix == sys.base_prefix
        or sys.flags.optimize
        or len(os.sched_getaffinity(0)) != 1
    ):
        raise RuntimeError("Requires the dedicated one-core Colab notebook")
    jobs = schedule(ROOT)
    ledger = Ledger(ROOT, jobs)
    if not ledger.s.get("focused"):
        raise RuntimeError("Focused schedule must be reconciled before admission")
    start = float(os.environ["IEC_ALLOCATION_START"])
    # Before this process, clone/setup used at most one logical CPU. Overcount
    # the whole observed startup wall interval, including pre-cell allocation.
    if not ledger.acquire(
        vm_identity(), os.environ.get("IEC_RETIRED"), start, time.time() - start
    ):
        print("The frozen schedule was already completed.")
        return
    subprocess.run(
        ["git", "sparse-checkout", "set", "--no-cone", "--stdin"],
        cwd=ROOT,
        input="".join("/" + x + "\n" for x in [*INPUTS, str(AREA)]),
        text=True,
        check=True,
    )
    git(ROOT, "diff", "--quiet", os.environ["IEC_DISPATCH_CODE"], "HEAD", "--", *INPUTS)
    if digest(ROOT / "results/IntegratedStudyCampaign/PAUSE_REQUEST.json") != FENCE:
        raise RuntimeError("Historical platform fence changed")
    # Check the preceding receipt before any new receipt can replace its hashes.
    ledger.verify()
    reference = read(ROOT / "research/IntegratedStudy/Colab/T4_RECOVERY_AUDIT.json")[
        "platform"
    ]
    versions = reference["versions"]
    # Torch and torchvision come from the assigned Colab image. Their exact
    # builds are checked by signature(), with GPU and CPU identity, before use.
    packages = [
        f"{name}=={v}"
        for name, v in versions.items()
        if name not in ("torch", "torchvision")
    ]
    packages += [
        "loguru==0.7.3",
        "hydra-core==1.3.2",
        "h5py==3.15.1",
        "hdf5plugin==6.0.0",
    ]
    public = {
        k: v
        for k, v in os.environ.items()
        if k not in ("IEC_PRIVATE_GIT", "GIT_ASKPASS")
    }
    subprocess.run(
        [
            sys.executable,
            "-m",
            "pip",
            "install",
            "--disable-pip-version-check",
            "-q",
            *packages,
        ],
        cwd=ROOT,
        env=public,
        check=True,
    )
    subprocess.run(
        [sys.executable, "scripts/colab/prepare.py"], cwd=ROOT, env=public, check=True
    )
    # Enter the installed environment in a fresh interpreter. Keep all prior
    # setup CPU and Git child charges in the same durable ledger generation.
    ledger.checkpoint(
        None,
        "setup installed",
        [],
        [ROOT / AREA / k for k in ledger.s["active_files"]],
        {},
    )
    env = dict(
        os.environ,
        IEC_OWNER=ledger.owner,
        IEC_BASE_CPU=str(ledger.start_cpu),
        IEC_BASE_WALL=str(ledger.start_wall),
        HF_HUB_OFFLINE="1",
        TRANSFORMERS_OFFLINE="1",
        USE_TF="0",
        USE_FLAX="0",
    )
    os.execve(sys.executable, [sys.executable, "-u", __file__, "worker"], env)


def resume_claim():
    ledger = Ledger(ROOT, schedule(ROOT))
    ledger.owner = os.environ["IEC_OWNER"]
    if ledger.owner != ledger.s["owner"] or vm_identity() != ledger.s["vm"]:
        raise RuntimeError("Lost the exclusive worker claim")
    ledger.start_cpu = float(os.environ["IEC_BASE_CPU"])
    ledger.start_wall = float(os.environ["IEC_BASE_WALL"])
    # POSIX exec preserves the real-time alarm, process CPU and child usage.
    import torch
    from dispatch import worker

    with torch.inference_mode():
        worker(ledger)


if __name__ == "__main__":
    if sys.argv[1:] == ["worker"]:
        resume_claim()
    elif not sys.argv[1:]:
        run()
    else:
        raise SystemExit("Unknown session mode")
