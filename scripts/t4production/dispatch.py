"""Continuous, single-process T4 dispatcher around the sealed study job body."""
import collections
import json
import os
from pathlib import Path
import random
import shutil
import sys
import time

from ledger import AREA, ROOT, digest, read, save

BASE = ROOT / AREA
HIST = ROOT / "results/IntegratedStudyCampaign"
SRC = ROOT / "scripts/continuation_study"
FROZEN_BODY = "697f8e5a376c5e9520d9bc7daea9b049c1c98c03ab5ffce2cd6a327b0025ca47"


def job_program():
    """Retain the historical executable job logic; inject only storage and engine bindings."""
    p = SRC / "study.py"
    if digest(p) != FROZEN_BODY:
        raise ValueError("Scientific job source changed")
    code = p.read_text()
    for old, new in [
        (
            "from engine import Engine,source,commands,js,npz",
            "from engine import source,commands,js,npz",
        ),
        ("from inputs import extract", ""),
        (
            "BASE=ROOT/'results/IntegratedStudyCampaign';TASKS=BASE/'tasks'",
            "TASKS=BASE/'tasks'",
        ),
    ]:
        if code.count(old) != 1:
            raise ValueError("Frozen adapter anchor changed")
        code = code.replace(old, new)
    return compile(code, str(p), "exec")


def dependency_ids(job):
    ep = job["episode"]
    kind = job["kind"]
    if kind == "pool":
        return [f"e{ep}-U-442"] if job["role"] == "evaluation" else []
    if kind == "episode":
        return []
    deps = [f"e{ep}-pool"]
    if kind == "assessment":
        deps.append(f"e{ep}-selection")
    if kind == "selection":
        deps.extend(f"e{ep}-Q-U-{seed}" for seed in job["estimation_seeds"])
    return deps


def worker(ledger):
    os.environ["IEC_PROFILE_RUN_DIR"] = str(BASE / "readiness")
    sys.path[:0] = [
        str(ROOT / "scripts" / s)
        for s in (
            "colab",
            "continuation_study",
            "integrated",
            "lgp2",
            "lgp1",
            "dac2",
            "dac1",
            "ab3",
            "ab2",
            "ab1",
        )
    ]
    import numpy as np
    import torch
    import engine
    import inputs
    import pusht_runtime as pt
    import waypoint
    import benchmark as dev
    from cuda_engine import GPUEngine

    os.environ["IEC_PROFILE_RUN_DIR"] = str(BASE / "readiness")
    jobs = ledger.jobs
    known = set()
    for job in jobs:
        if not set(dependency_ids(job)).issubset(known):
            raise ValueError("Forward dependency in manifest")
        known.add(job["id"])
    if (
        not (HIST / "PAUSE_REQUEST.json").exists()
        or not read(HIST / "READINESS_READY.json")["passed"]
    ):
        raise RuntimeError("Historical platform fence or readiness missing")
    if (
        torch.get_num_threads() != 1
        or len(os.sched_getaffinity(0)) != 1
        or sys.flags.optimize
    ):
        raise RuntimeError("Single-thread assertions required")
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    torch.backends.cudnn.benchmark = False
    torch.use_deterministic_algorithms(True)
    assert (
        torch.cuda.device_count() == 1
        and os.environ["CUBLAS_WORKSPACE_CONFIG"] == ":4096:8"
    )
    sig = dev.signature()
    reference = read(ROOT / "research/IntegratedStudy/Colab/T4_RECOVERY_AUDIT.json")[
        "platform"
    ]
    if sig != reference:
        raise RuntimeError(
            f"Incompatible T4 signature: {[k for k in sig if sig[k]!=reference.get(k)]}"
        )
    from importlib.metadata import version
    from platform import release

    envfile = BASE / "sessions" / (ledger.owner + "-environment.json")
    save(
        envfile,
        dict(
            platform=sig,
            kernel=release(),
            h5py=version("h5py"),
            hdf5plugin=version("hdf5plugin"),
            science_commit=os.environ["IEC_CODE"],
            dispatcher_commit=os.environ["IEC_DISPATCH_CODE"],
        ),
    )
    ledger.checkpoint(
        None,
        "setup environment",
        [envfile],
        [BASE / k for k in ledger.s["active_files"]],
        {},
    )
    program = job_program()
    if ledger.s["vm"] != dev.VM or ledger.s["owner"] != ledger.owner:
        raise RuntimeError("Worker admission mismatch")
    ledger.verify()
    torch.manual_seed(42)
    random.seed(42)
    np.random.seed(42)
    inputs.OUT = BASE / "inputs"
    inputs.OUT.mkdir(exist_ok=True, parents=True)
    graphs = read(ROOT / "results/DAC1/10-source-graph-storage-resumed/graph.json")
    excluded = set(graphs["excluded_source_episodes"])
    original_source = engine.source

    def extract(ep):
        role, record = inputs.get_record(ep)
        if ep not in excluded:
            raise ValueError("Graph/source overlap")
        # Historical raw inputs may be reused. Historical controller outputs are
        # absent from the sparse checkout and cannot satisfy any T4 dependency.
        for suffix in (".npz", ".json", "-ineligible.json"):
            name = f"e{ep}{suffix}"
            if (HIST / "inputs" / name).is_file() and not (inputs.OUT / name).exists():
                shutil.copyfile(HIST / "inputs" / name, inputs.OUT / name)
        meta = inputs.extract(ep)
        if meta["episode_id"] != ep or meta["role"] != role:
            raise ValueError("Input role or identity mismatch")
        if (
            meta.get("eligible", True)
            and record["start_step"] is not None
            and meta["start_step"] != record["start_step"]
        ):
            raise ValueError("Frozen start changed")
        return meta

    def source(ctx):
        if ctx in ("D0", "D1", "D2"):
            return original_source(ctx)
        inputs.get_record(int(ctx[1:]))
        with np.load(inputs.OUT / (ctx + ".npz")) as x:
            return x["state"][0], x["state"][1], x["pixels"][0], x["pixels"][1]

    engine.source = source
    h = GPUEngine()
    # Original path construction is NumPy/SciPy on CPU. The final target must
    # share the GPU with predicted embeddings when computing the NGC objective.
    orig_wp, orig_target = waypoint.Waypoints, waypoint.TargetNGC
    waypoint.Waypoints = lambda unused_gpu_graph: orig_wp(pt.load_graph())
    waypoint.TargetNGC = lambda graph, target: orig_target(graph, target).to(
        graph.nodes.device
    )
    current = {}
    counters = collections.Counter()
    make_env = pt.new_env

    def capture(*args, **kwargs):
        current["env"] = make_env(*args, **kwargs)
        return current["env"]

    engine.new_env = pt.new_env = capture
    orig_step = pt.ReplayPushT.step

    def count_step(env, *args, **kwargs):
        counters["physics_actions_including_restoration"] += 1
        if env.replaying:
            counters["restoration_actions"] += 1
        return orig_step(env, *args, **kwargs)

    pt.ReplayPushT.step = count_step
    pool_method = h.physical_pool

    def counted_pool(env, plans, goal, directory):
        existed = (Path(directory) / "COMPLETE.json").exists()
        out = pool_method(env, plans, goal, directory)
        if not existed:
            counters["physics_shortlist_sequences"] += len(plans)
            counters["physics_shortlist_actions"] += out[2]["physics_actions"]
        return out

    h.physical_pool = counted_pool
    get_cost = h.cost.get_cost

    def counted(info, actions):
        n, blocks = actions.shape[1:3]
        val = get_cost(info, actions)
        counters["model_scored_sequences"] += n
        counters["future_latent_transitions"] += n * blocks
        return val

    h.cost.get_cost = counted
    physical = h.physical_values

    def counted_physical(env, plans, image, objective):
        values, detail = physical(env, plans, image, objective)
        counters["physics_scored_sequences"] += len(plans)
        counters["candidate_physics_actions"] += detail["physics_actions"]
        return values, detail

    h.physical_values = counted_physical
    prior = h.prior.predict

    def counted_prior(*args):
        out = prior(*args)
        counters["prior_inferences"] += 1
        return out

    h.prior.predict = counted_prior
    gpu = 0.0

    def metrics():
        nonlocal gpu
        torch.cuda.synchronize()
        data = dict(
            counters,
            gpu_stream_seconds=h.gpu_seconds - gpu,
            peak_vram_bytes=torch.cuda.max_memory_allocated(),
            max_rss_bytes=__import__("resource").getrusage(0).ru_maxrss * 1024,
        )
        gpu = h.gpu_seconds
        counters.clear()
        return data

    engine.pause_at_checkpoint = lambda path: None
    ready = BASE / "readiness"
    ready.mkdir(exist_ok=True)
    if not ledger.s["ready"]:
        dev.fixed(h, ready)
        # Exercise previously untested CUDA surfaces on D0 before any evaluation.
        import portfolio_reference

        start, goal, _, im = source("D0")
        env = capture(start, goal)
        frame = env.render()
        info = pt.info_for([frame], [], im)
        for mode in ("UU", "UG"):
            gs = [torch.Generator().manual_seed(i) for i in (442, 443)]
            _, _, scores, rec = portfolio_reference.search(
                h, info, gs, ready / mode, mode, frame, im
            )
            assert rec["sequence_scores"] == 9001 and np.isclose(
                scores[0], rec["best_score"]
            )
        plans, _, _, _ = h.search(
            info,
            torch.Generator().manual_seed(442),
            ready / "waypoint",
            10,
            601,
            "U",
            frame,
            im,
            env,
            "GW",
        )
        E, J, _ = h.physical_pool(env, plans, im, ready / "physical-pool")
        pool = np.load(ready / "physical-pool/pool.npz")
        np.testing.assert_array_equal(E, pool["E"])
        np.testing.assert_allclose(
            J, engine.margins(pool["states"][:, -1], goal)[0], rtol=0, atol=0
        )
        env.close()
        evidence = {
            str(p.relative_to(ready)): digest(p)
            for p in ready.rglob("*")
            if p.is_file()
        }
        save(
            ready / "verified.json",
            dict(
                sha256=evidence,
                signature=sig,
                manifest_size=len(jobs),
                source="archived D0",
                parallel_cpu_workers=1,
                logical_cpu_affinity=list(os.sched_getaffinity(0)),
            ),
        )
        ledger.s["ready"] = digest(ready / "verified.json")
        ledger.checkpoint(None, "readiness", [ready], [], metrics())
    else:
        if digest(ready / "verified.json") != ledger.s["ready"]:
            raise ValueError("Readiness receipt changed")
        for name, sha in read(ready / "verified.json")["sha256"].items():
            if digest(ready / name) != sha:
                raise ValueError("Readiness file mismatch")

    active = BASE / "active.pkl"
    for job in jobs[ledger.s["completed"] :]:
        if any(dep not in ledger.s["receipts"] for dep in dependency_ids(job)):
            raise ValueError("T4 dependency unavailable")
        job_id = job["id"]
        folder = BASE / "tasks" / job_id
        folder.mkdir(parents=True, exist_ok=True)
        # Commit the first job reservation on a fresh or recovered session.
        if ledger.s.get("reserved_job") != job_id:
            ledger.checkpoint(
                None,
                "admit next job",
                [],
                [BASE / k for k in ledger.s["active_files"]],
                metrics(),
            )
        current.clear()
        h.prior.goal = None
        if active.exists():
            old = engine.restore(active)
            if old["job"] != job_id:
                raise ValueError("Foreign active journal")
            random.setstate(old["rng"]["python"])
            np.random.set_state(old["rng"]["numpy"])
            torch.set_rng_state(old["rng"]["torch"])
            torch.cuda.set_rng_state_all(old["rng"]["cuda"])
            if old["contact"] is not None:
                sim = pt.ReplayPushT(reset_seed=0)
                sim.restore_replay(old["contact"])
                np.testing.assert_array_equal(sim._get_obs(), old["state"])
                np.testing.assert_array_equal(sim.render(), old["render"])
                sim.close()
            h.prior.goal = old["prior_goal"]
        input_files = lambda: list(inputs.OUT.glob(f"e{job['episode']}.*")) + list(
            inputs.OUT.glob(f"e{job['episode']}-*.json")
        )

        def sync(event, done=False, cursor=None):
            fs = [
                p
                for p in folder.rglob("*")
                if p.is_file() and not p.name.endswith(".tmp")
            ]
            src = input_files()
            if done:
                if active.exists():
                    active.unlink()
            else:
                live = current.get("env")
                engine.dump(
                    active,
                    dict(
                        job=job_id,
                        rng=dev.rng_snapshot(),
                        prior_goal=h.prior.goal,
                        contact=None if live is None else live.replay_state(),
                        state=None if live is None else live._get_obs(),
                        render=None if live is None else live.render(),
                    ),
                )
            paths = [folder, *src]
            if active.exists() or active.name in ledger.s["active_files"]:
                paths.append(active)
            measured = metrics()
            if cursor:
                measured["physical_cursor"] = cursor
            ledger.checkpoint(
                job,
                event,
                paths,
                fs + src + ([active] if active.exists() else []),
                measured,
                done,
            )

        def boundary(path):
            path = Path(path)
            if path.name == "journal.pkl":
                if job.get("policy") in ("FN", "FE"):
                    iteration = engine.restore(path)["next_iteration"]
                    if iteration % 5 == 0:
                        sync("physical iteration", cursor=dict(
                            query=str(path.parent.relative_to(folder)), next_iteration=iteration
                        ))
            elif path.name == "episode-journal.pkl":
                sync("query")

        engine.pause_at_checkpoint = boundary
        # Restore pool-only learned searches at completed-query boundaries as well.
        old_search = h.search

        def search(*args, **kwargs):
            complete = (Path(args[2]) / "COMPLETE.json").exists()
            out = old_search(*args, **kwargs)
            if job["kind"] == "pool" and not complete:
                sync("pool search")
            return out

        h.search = search
        sys.argv = [str(SRC / "study.py"), job_id]
        try:
            exec(
                program,
                dict(
                    __name__="__main__",
                    __file__=str(SRC / "study.py"),
                    Engine=lambda: h,
                    BASE=BASE,
                    extract=extract,
                ),
            )
        except SystemExit as exc:
            if exc.code not in (0, None):
                raise
        finally:
            h.search = old_search
        sync("complete", True)
        print("Durable primary T4 jobs", ledger.s["primary_completed"], "/ 1656", flush=True)
    from final_audit import run as audit_archives

    audit_archives(ledger)
    ledger.close("frozen schedule complete")


if __name__ == "__main__":
    raise SystemExit("Launch through the metered production notebook")
