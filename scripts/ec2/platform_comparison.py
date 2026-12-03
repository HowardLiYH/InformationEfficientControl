"""One development fixture. Launch inside a serial, time-limited migration service."""
import json
import os
from pathlib import Path

import numpy as np
import torch
from engine import Engine, source, commands, margins, js
from pusht_runtime import ROOT, new_env, info_for, expand, ReplayPushT

out = Path(os.environ["IEC_PROFILE_RUN_DIR"])
reference = ROOT / "results/IntegratedStudyCampaign/08-final-code-restoration"
start, goal, _, goal_image = source("D0")
model = Engine()
checks = {}


def compare(label, actual, expected, atol=0., rtol=0.):
    actual, expected = np.asarray(actual), np.asarray(expected)
    diff = np.abs(actual.astype(float) - expected.astype(float))
    checks[label] = dict(passed=bool(np.allclose(actual, expected, atol=atol, rtol=rtol)),
                         max_abs=float(diff.max()), elements=int(diff.size))


with torch.inference_mode():
    env = new_env(start, goal)
    info = info_for([env.render()], [], goal_image)
    traj = np.load(reference / "fresh-episode/trajectory.npz")
    states, hits, frames = [env._get_obs()], [], [env.render()]
    restored = ReplayPushT(reset_seed=0)
    for i, action in enumerate(traj["actions"]):
        if i == 50:
            restored.restore_replay(env.replay_state())
        _, _, hit, _, _ = env.step(action)
        if i >= 50:
            restored.step(action)
            compare(f"restoration_{i+1}", restored._get_obs(), env._get_obs())
        states.append(env._get_obs())
        hits.append(hit)
        if (i+1) % 5 == 0:
            frames.append(env.render())
    compare("native_states", states, traj["states"], 1e-5)
    compare("history_pixels", frames, traj["history_frames"])
    compare("native_flags", hits, traj["success"])
    compare("independent_native_predicate", margins(states[1:], goal)[0] < 1, hits)
    restored.close()
    env.close()
    for name, horizon, budget, seed, mode in [
            ("fresh-search", 10, 601, 712, "U"),
            ("regression-U", 25, 9001, 442, "U"),
            ("regression-G", 25, 9001, 442, "G")]:
        ref = reference / name
        pool = np.load(ref / "shortlist.npz")
        # Hold commands fixed to isolate numerical inference from search feedback.
        scores = model.cost.get_cost(expand(info, len(pool["plans"])),
                                     torch.from_numpy(pool["plans"])[None]).reshape(-1)
        compare(name+"_fixed_costs", scores.numpy(), pool["scores"], 2e-4, 1e-5)
        compare(name+"_fixed_latents", model.cost.last, pool["predicted"], 2e-4, 1e-5)
        initial = new_env(start, goal)
        model.search(info, torch.Generator().manual_seed(seed), out/name, horizon=horizon,
                     budget=budget, mode=mode, current=initial.render(), goal=goal_image)
        initial.close()
        old = np.load(ref/"search.npz")
        new = np.load(out/name/"search.npz")
        for key in ("rng_start","rng_end"):
            compare(name+"_"+key, new[key], old[key])
        compare(name+"_winning_commands", commands(new["selected"]), commands(old["selected"]), 1e-5)
        compare(name+"_winning_index", json.loads((out/name/"search.json").read_text())["winner_source_index"],
                json.loads((ref/"search.json").read_text())["winner_source_index"])
        n = old["populations"][0]
        compare(name+"_first_population_scores", new["scores"][:n], old["scores"][:n], 2e-4, 1e-5)
        js(out/"comparison.json",dict(checks=checks,complete=False))
js(out/"comparison.json",dict(checks=checks,complete=True,passed=all(r["passed"] for r in checks.values())))
