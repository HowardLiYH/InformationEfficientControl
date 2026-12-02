"""One fixed pair/seed cell; three serial matched episodes and common-pool audit."""
import argparse
import hashlib
import json
import os
import time
from pathlib import Path
import numpy as np
import torch
from runtime import ROOT, AuditedCost, make_solver, load_model, new_env, solve, diagnostic, inverse, effective

p=argparse.ArgumentParser()
p.add_argument('--pair',type=int,required=True);p.add_argument('--seed',type=int,required=True)
a=p.parse_args()
assert a.pair in range(5) and a.seed in (42,43)
OUT=Path(os.environ['IEC_AB2_RUN_DIR'])
assert any(json.loads(p.read_text()).get('all_checks_passed') for p in (ROOT/'results/AB2').glob('*/checks.json'))
calibrations=list((ROOT/'results/AB2').glob('*/calibration.json'))
if a.pair>0:
    assert len(calibrations)==1,'Development calibration must be frozen before evaluation'
data=np.load(ROOT/f'results/AB2/01-source-pairs/pair-{a.pair}.npz')
start,goal=data['pos_agent'][0],data['pos_agent'][-1]
goal_image=data['pixels'][-1]
model=load_model()
rows=[];initial_plans=[]
with torch.inference_mode():
    for mode in ['B0','B1','B2']:
        directory=OUT/mode;directory.mkdir()
        env=new_env(start,goal)
        cost=AuditedCost(model,mode)
        solver=make_solver(cost,a.seed) if mode!='B2' else None
        rng=np.random.RandomState(a.seed)
        states=[env.agent_position.numpy().copy()];frames=[env.render()]
        normal_actions=[];raw_actions=[];effective_actions=[]
        episode_success=False;solves=[]
        start_cpu=time.process_time();start_wall=time.monotonic()
        for replan in range(2):
            replan_image=env.render()
            replan_state=env.agent_position.numpy().copy()
            plan,result,first=solve(model,mode,a.seed,replan_image,goal_image,directory/f'solve-{replan}',solver,rng)
            solves.append(result)
            print('SOLVE',a.pair,a.seed,mode,replan,json.dumps(result),flush=True)
            if replan==0:
                initial_plans.append(plan.copy())
            if a.pair==0 and a.seed==42 and mode=='B0' and replan==0:
                maximum=0.
                for i in range(30):
                    old=np.load(ROOT/f'results/AB1/08-actual-planning-query-pilot/cem-{i:02d}.npz')
                    new=np.load(directory/f'solve-0/iteration-{i:02d}.npz')
                    assert np.array_equal(old['actions'][0],new['actions']),f'B0 candidate mismatch iteration{i}'
                    maximum=max(maximum,float(np.max(np.abs(old['scores'][0]-new['scores']))))
                    assert np.allclose(old['scores'][0],new['scores'],atol=1e-4,rtol=1e-5)
                (OUT/'ab1-reproduction.json').write_text(json.dumps({'all_9000_actions_bitwise_equal':True,'maximum_cost_difference':maximum},indent=2)+'\n')
            own_plans=np.concatenate([first[0],plan[None]])
            diagnostic(model,replan_state,goal,replan_image,goal_image,own_plans,directory/f'own-{replan}',
                       ['iteration0-candidate0','iteration0-candidate1','iteration0-candidate2','returned-mean'])
            raw=inverse(plan).reshape(25,2)
            before=len(states)-1
            for normalized,command in zip(plan.reshape(25,2),raw):
                _,_,done,_,_=env.step(command)
                normal_actions.append(normalized.copy());raw_actions.append(command.copy());effective_actions.append(np.clip(command,-1,1))
                states.append(env.agent_position.numpy().copy());frames.append(env.render())
                if done:
                    episode_success=True
                    break
            # Independent diagnostic replay agrees with actually executed prefix.
            replay=np.load(directory/f'own-{replan}/data.npz')['states'][-1]
            assert np.array_equal(np.asarray(states[before:]),replay[:len(states)-before])
            if episode_success:break
        assert len(states)-1<=50
        row={'mode':mode,'pair':a.pair,'planner_seed':a.seed,'success':episode_success,'steps':len(states)-1,
             'physical_terminal_error_px':float(np.linalg.norm(states[-1]-goal)),
             'solves':solves,'execution_and_diagnostic_cpu_seconds':time.process_time()-start_cpu,
             'execution_and_diagnostic_wall_seconds':time.monotonic()-start_wall}
        np.savez_compressed(directory/'episode.npz',states=np.asarray(states),frames=np.asarray(frames),
                            normalized_actions=np.asarray(normal_actions),raw_actions=np.asarray(raw_actions),
                            effective_actions=np.asarray(effective_actions),goal=goal)
        rows.append(row)
        (OUT/'episodes.json').write_text(json.dumps(rows,indent=2)+'\n')
        print('EPISODE',json.dumps({k:v for k,v in row.items() if k!='solves'}),flush=True)
    # B0 and B1 use the identical initial sampling mechanism at a shared state.
    b0=np.load(OUT/'B0/solve-0/iteration-00.npz')['actions']
    b1=np.load(OUT/'B1/solve-0/iteration-00.npz')['actions']
    assert np.array_equal(b0,b1)
    rng=np.random.RandomState(20261202+100*a.pair+a.seed)
    pool=np.concatenate([np.zeros((1,5,10),dtype=np.float32),rng.normal(size=(7,5,10)).astype(np.float32),np.asarray(initial_plans)])
    initial_image=new_env(start,goal).render()
    diagnostic(model,start,goal,initial_image,goal_image,pool,OUT/'common',
               ['fixed-zero']+[f'fixed-gaussian-{i}' for i in range(7)]+['B0-returned','B1-returned','B2-returned'])
    # Returned own-pool and common-pool physical states must agree exactly.
    common=np.load(OUT/'common/data.npz')
    for i,mode in enumerate(['B0','B1','B2']):
        own=np.load(OUT/mode/'own-0/data.npz')
        assert np.array_equal(common['states'][8+i],own['states'][-1])
cell={'pair':a.pair,'planner_seed':a.seed,'episodes':rows,'first_sample_draws_B0_B1_identical':True,
      'independent_physical_replays_identical':True,'numerical_threads':torch.get_num_threads(),
      'interop_threads':torch.get_num_interop_threads(),'worker_count':1,
      'input_sha256':hashlib.sha256((ROOT/f'results/AB2/01-source-pairs/pair-{a.pair}.npz').read_bytes()).hexdigest(),
      'frozen_calibration_sha256':hashlib.sha256(calibrations[0].read_bytes()).hexdigest() if calibrations else None}
(OUT/'cell.json').write_text(json.dumps(cell,indent=2)+'\n')
print('CELL COMPLETE',a.pair,a.seed,flush=True)
