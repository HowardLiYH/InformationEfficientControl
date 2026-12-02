"""Actual best-retention closed-loop episodes; simulator is evaluator only."""
import argparse
import hashlib
import json
import os
import time
from pathlib import Path
import numpy as np
import torch
from runtime import ROOT, AuditedCost, make_solver, load_model, new_env, diagnostic, inverse, solve
from retention import solve_best, check_initial_reference

p=argparse.ArgumentParser()
p.add_argument('--pair',type=int,required=True);p.add_argument('--seed',type=int,required=True)
p.add_argument('--additional',action='store_true')
a=p.parse_args()
assert a.seed in (42,43) and a.pair in (range(5,7) if a.additional else range(5))
OUT=Path(os.environ['IEC_AB3_RUN_DIR'])
input_path=(next((ROOT/'results/AB3').glob('*/additional-inputs.json')).parent/f'pair-{a.pair}.npz'
            if a.additional else ROOT/f'results/AB2/01-source-pairs/pair-{a.pair}.npz')
data=np.load(input_path);start,goal=data['pos_agent'][0],data['pos_agent'][-1];goal_image=data['pixels'][-1]
model=load_model();rows=[]
methods=['B1-mean','B1-best','B2-mean','B2-best'] if a.additional else ['B1-best','B2-best']
with torch.inference_mode():
    for method in methods:
        mode,rule=method.split('-');directory=OUT/method;directory.mkdir()
        env=new_env(start,goal);cost=AuditedCost(model,mode)
        solver=make_solver(cost,a.seed) if mode=='B1' else None;rng=np.random.RandomState(a.seed)
        states=[env.agent_position.numpy().copy()];frames=[env.render()]
        normal_actions=[];raw_actions=[];effective_actions=[];solves=[];episode_success=False
        start_cpu,start_wall=time.process_time(),time.monotonic()
        for replan in range(2):
            image,state=env.render(),env.agent_position.numpy().copy();sd=directory/f'solve-{replan}'
            if rule=='best':
                plan,mean,result,first=solve_best(model,mode,a.seed,image,goal_image,sd,solver,rng)
            else:
                plan,result,first=solve(model,mode,a.seed,image,goal_image,sd,solver,rng);mean=plan.copy()
                result.update(method=method,selection_scoring_sequences=9001,extra_audit_sequences=0)
            if replan==0 and not a.additional:
                check_initial_reference(sd,a.pair,a.seed,mode)
            solves.append(result)
            own=np.concatenate([first[0],mean[None],plan[None]])
            diagnostic(model,state,goal,image,goal_image,own,directory/f'own-{replan}',
                       ['iteration0-candidate0','iteration0-candidate1','iteration0-candidate2','fitted-mean','deployed'])
            raw=inverse(plan).reshape(25,2);before=len(states)-1
            for normalized,command in zip(plan.reshape(25,2),raw):
                _,_,done,_,_=env.step(command)
                normal_actions.append(normalized.copy());raw_actions.append(command.copy());effective_actions.append(np.clip(command,-1,1))
                states.append(env.agent_position.numpy().copy());frames.append(env.render())
                if done:episode_success=True;break
            replay=np.load(directory/f'own-{replan}/data.npz')['states'][-1]
            assert np.array_equal(np.asarray(states[before:]),replay[:len(states)-before])
            print('SOLVE',a.pair,a.seed,method,replan,'selection',result.get('selection'),'success',episode_success,flush=True)
            if episode_success:break
        row={'method':method,'pair':a.pair,'planner_seed':a.seed,'success':episode_success,
             'steps':len(states)-1,'physical_terminal_error_px':float(np.linalg.norm(states[-1]-goal)),
             'solves':solves,'execution_and_diagnostic_cpu_seconds':time.process_time()-start_cpu,
             'execution_and_diagnostic_wall_seconds':time.monotonic()-start_wall}
        np.savez_compressed(directory/'episode.npz',states=np.asarray(states),frames=np.asarray(frames),
                            normalized_actions=np.asarray(normal_actions),raw_actions=np.asarray(raw_actions),
                            effective_actions=np.asarray(effective_actions),goal=goal)
        rows.append(row);(OUT/'episodes.json').write_text(json.dumps(rows,indent=2)+'\n')
        print('EPISODE',json.dumps({k:v for k,v in row.items() if k!='solves'}),flush=True)
result={'pair':a.pair,'planner_seed':a.seed,'cohort':'new-source-cases' if a.additional else 'previously-observed-AB2-cases',
        'episodes':rows,'input_sha256':hashlib.sha256(input_path.read_bytes()).hexdigest(),
        'numerical_threads':torch.get_num_threads(),'interop_threads':torch.get_num_interop_threads(),
        'worker_count':1,'selection_uses_simulator':False,'all_executed_prefix_replays_exact':True,
        'diagnostic_forward_sequences_per_solve':10,'diagnostic_physical_sequences_per_solve':5}
(OUT/'cell.json').write_text(json.dumps(result,indent=2)+'\n')
