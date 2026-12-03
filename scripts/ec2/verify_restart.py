"""Compare independent Linux restarts using only the D0 readiness fixture."""
import json
import os
from pathlib import Path
import shutil
import sys
import numpy as np
import torch
from engine import Engine, source, js
from pusht_runtime import new_env, info_for
out = Path(os.environ["IEC_PROFILE_RUN_DIR"])
old = Path(sys.argv[1])
start, goal, _, image = source("D0")
env = new_env(start, goal)
info = info_for([env.render()], [], image)
model = Engine()
shutil.copytree(old/"interrupted-search",out/"resumed-search")
shutil.copytree(old/"interrupted-episode",out/"resumed-episode")
for label, seed in (("resumed",999),("fresh",712)):
    model.search(info,torch.Generator().manual_seed(seed),out/f"{label}-search",horizon=10,budget=601)
    model.episode("D0","U",712,out/f"{label}-episode",objective="FN",budget_override=61)
for suffix, artifact in [("search","search.npz"),("search","shortlist.npz"),("episode","trajectory.npz")]:
    with np.load(out/f"resumed-{suffix}"/artifact) as a, np.load(out/f"fresh-{suffix}"/artifact) as b:
        assert a.files == b.files and all(np.array_equal(a[k],b[k]) for k in a.files),artifact
env.close()
js(out/"verified.json",dict(development_source="D0",fresh_equals_restored=True,terminated_process_signal=15))
