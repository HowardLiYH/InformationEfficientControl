"""Compare the existing D0 U/442 trajectory after each real replan on Linux."""
import json
import os
from pathlib import Path
import numpy as np
from engine import Engine, js, source, margins
from pusht_runtime import ROOT, new_env

out = Path(os.environ["IEC_PROFILE_RUN_DIR"])
base = ROOT/"results/IntegratedStudyProfile/10-cadence-r25-U/episode"
start, goal, _, _ = source("D0")
env = new_env(start,goal)
for shift, angle, expected in [(0,0,True),(19.9,0,True),(20.1,0,False),(0,.4,False)]:
    state = goal.copy()
    state[0] += shift
    state[4] += angle
    assert bool(env.eval_state(goal,state)[0]) == expected
    assert bool(margins([state],goal)[0][0] < 1) == expected
env.close()
r = Engine().episode("D0","U",442,out/"episode")
a,b = np.load(base/"trajectory.npz"), np.load(out/"episode/trajectory.npz")
expected = json.loads((base/"queries.json").read_text())
got = json.loads((out/"episode/queries.json").read_text())
n = min(len(a["actions"]),len(b["actions"]))
rows=[]
for i,(old,new) in enumerate(zip(expected,got)):
    left=i*25;right=min(left+25,n)
    rows.append(dict(query=i,mac_winner=old["winner_source_index"],linux_winner=new["winner_source_index"],
                     same_input=old["input_sha256"]==new["input_sha256"],
                     max_action_diff=float(np.abs(a["actions"][left:right]-b["actions"][left:right]).max()),
                     max_state_diff=float(np.abs(a["states"][left+1:right+1]-b["states"][left+1:right+1]).max())))
mac=json.loads((base/"episode.json").read_text())
js(out/"closed-loop.json",dict(development="D0",mac_success=mac["native_success"],linux_success=r["native_success"],
    mac_terminal_margin=mac["terminal_margin"],linux_terminal_margin=r["terminal_margin"],native_boundary_cases_passed=4,
    query_comparisons=rows,mac_actions=len(a["actions"]),linux_actions=len(b["actions"])))
