"""Reference tie checks and source-history mechanics on fixed AB3 actions.

No world-model prediction, planner search or controller episode is performed.
The author HistoryPolicy methods are exercised with a recording solver stub.
"""
import importlib.util,json,os,sys
from collections import deque
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import torch
from runtime import ROOT,SCALER,normalize
from retention import select_record
OUT=Path(os.environ['IEC_AB4_RUN_DIR'])
fixture=ROOT/'results/AB3/01-selection-and-input-gates/selection-fixture'
ties=[]
for mean_score in (2.,3.,4.):
    mean=np.zeros((5,10),dtype=np.float32);scores=[mean_score];plans=[mean]
    for i in range(30):
        d=np.load(fixture/f'iteration-{i:02d}.npz');scores.extend(d['scores'].tolist());plans.extend(d['actions'])
    winner=int(np.argmin(scores));actual,score,origin=select_record(fixture,mean,mean_score)
    assert np.array_equal(actual,plans[winner]) and score==scores[winner]
    ties.append(dict(mean_score=mean_score,reference_flat_index=winner,source_origin=origin,passed=True))

# AB1's selective import bootstrap omits this package-level type export.
# Restore the exact upstream Protocol, without importing unrelated solvers.
from stable_worldmodel.planning.solver.solver import Solver
sys.modules['stable_worldmodel.planning.solver'].Solver=Solver
path=ROOT/'references/AB4/ngc/history.py';spec=importlib.util.spec_from_file_location('author_history',path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
e=np.load(ROOT/'results/AB3/28-additional-pair5-seed42/B1-best/episode.npz')
# At t=15 the expected real-history indices are 5,10,15 and actions5:15.
# Construct the source deques as get_action's flush does; _replan must consume them.
p=object.__new__(m.HistoryPolicy)
p.cfg=SimpleNamespace(action_block=5,history_len=3,receding_horizon=5,warm_start=True)
p._pixel_history=[deque(maxlen=3)];p._action_history=[deque(maxlen=2)];p._action_buffer=[deque()];p._next_init=None;p.solve_seconds=[];p.process={'action':SCALER}
for t in (0,5,10,15):
    p._pixel_history[0].append(e['frames'][t].copy())
    if t:p._action_history[0].append(np.clip(e['raw_actions'][t-5:t],-1,1))
expected_pixels=e['frames'][[5,10,15]][None]
expected_actions=normalize(np.clip(e['raw_actions'][5:15],-1,1)).reshape(1,2,10)
actual_actions=p._history_action(0).numpy();assert np.array_equal(actual_actions,expected_actions)
captured={}
class RecordingSolver:
    def __call__(self,info,init_action=None):
        captured.update(info)
        return {'actions':torch.zeros(1,5,10)}
p.solver=RecordingSolver();p._prepare_info=lambda d:d
# Base property flatten_receding_horizon uses cfg; no env state affects the stub.
p._replan({'pixels':e['frames'][15][None,None]},0)
assert np.array_equal(captured['pixels'],expected_pixels)
assert np.array_equal(captured['history_action'].numpy(),expected_actions)
assert len(p._action_buffer[0])==25
class RecordingModel:
    def rollout(self,info,actions):
        info['recorded_actions']=actions.clone();return info
cost=SimpleNamespace(encode_goal=None,model=RecordingModel())
candidates=torch.ones(1,2,5,10)*3
history=torch.from_numpy(expected_actions[:,None]).expand(1,2,2,10)
info=m.HistoryCostEvaluator._rollout(cost,{'history_action':history},candidates)
assert torch.equal(info['recorded_actions'][...,:2,:],history)
assert torch.equal(info['recorded_actions'][...,2:,:],candidates)
assert torch.equal(info['action_candidates'],candidates)
result=dict(ties=ties,history_reference_indices=[5,10,15],history_action_interval=[5,15],source_history_actions_exact=True,source_replan_frames_exact=True,source_cost_prepends_history_preserving_raw_candidates=True,returned_primitive_action_count=25,scope='source _history_action/_replan/_rollout mechanics with recording solver/model and identity preprocessing; not a frozen-model prediction or full published controller reproduction')
(OUT/'checks.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
