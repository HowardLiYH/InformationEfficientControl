"""AB4 fixed offset75 matched strongest one-frame controllers; reuse AB3 components."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import time
import numpy as np
import torch
from runtime import ROOT, AuditedCost, make_solver, load_model, new_env, diagnostic, inverse, solve, expand, info_for, effective
from retention import select_record

p=argparse.ArgumentParser();p.add_argument('--pair',type=int,required=True);p.add_argument('--seed',type=int,required=True);p.add_argument('--method',choices=['B1-best','NGC-B1-best'],required=True);a=p.parse_args()
assert a.pair in (0,2,3,4) and a.seed==42
OUT=Path(os.environ['IEC_AB4_RUN_DIR'])
graph_record=next((ROOT/'results/AB3').glob('*/graph.json'));graph=json.loads(graph_record.read_text())
cache=ROOT/graph['graph_cache_path'];assert hashlib.sha256(cache.read_bytes()).hexdigest()==graph['graph_cache_sha256']
g=np.load(cache)
source=ROOT/'references/ApplicationBridge/ngc/ngc/cost.py'
spec=importlib.util.spec_from_file_location('author_ngc_cost',source);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
ngc=module.NGCCost(g['nodes'],g['graph_distance'],15,4)
objective=ngc if a.method=='NGC-B1-best' else None
input_path=ROOT/f'results/AB4/03-prospective-inputs/pair-{a.pair}.npz'
data=np.load(input_path);start,goal=data['pos_agent'][0],data['pos_agent'][-1];goal_image=data['pixels'][-1]
model=load_model();env=new_env(start,goal)
cost=AuditedCost(model,'B1')
if objective is not None:cost.objective=objective
solver=make_solver(cost,a.seed)
states=[env.agent_position.numpy().copy()];frames=[env.render()];normal=[];raw_commands=[];solves=[];success=False
began_cpu,began_wall=time.process_time(),time.monotonic()
with torch.inference_mode():
    for replan in range(6):
        image=env.render();state=env.agent_position.numpy().copy();sd=OUT/f'solve-{replan}'
        plan_cpu,plan_wall=time.process_time(),time.monotonic()
        mean,record,first=solve(model,a.method,a.seed,image,goal_image,sd,solver,None)
        plan,recorded_score,origin=select_record(sd,mean,record['predicted_score'])
        ctx=expand(info_for(image,goal_image),1)
        audit_score=float(cost.get_cost(ctx,torch.from_numpy(plan[None,None]))[0,0])
        audit_difference=abs(audit_score-recorded_score)
        # Preserve differences; the recorded minimizer remains the deployed plan.
        record.update(selection=origin,selected_recorded_score=recorded_score,selected_audit_score=audit_score,
                      audit_difference=audit_difference,audit_within_AB2_tolerance=bool(np.isclose(audit_score,recorded_score,atol=1e-4,rtol=1e-5)),
                      selected_optimization_residual=recorded_score-min(record['sampled_minimum_score'],record['predicted_score']),
                      planning_and_return_cpu_seconds=time.process_time()-plan_cpu,
                      planning_and_return_wall_seconds=time.monotonic()-plan_wall,
                      selection_scoring_sequences=9001,extra_audit_sequences=1)
        assert record['selected_optimization_residual']==0
        np.savez_compressed(sd/'selected.npz',actions=plan,mean_actions=mean,predicted_terminal=ctx['predicted_emb'][0,0,-1].numpy(),
                            recorded_score=recorded_score,audit_score=audit_score,effective_model_actions=effective(plan))
        (sd/'selection.json').write_text(json.dumps(record,indent=2)+'\n');solves.append(record)
        if replan==0 and a.method=='NGC-B1-best':
            reference=next(p.parent/'solve-0/iteration-00.npz' for p in (ROOT/'results/AB4').glob('*/cell.json') if json.loads(p.read_text())['method']=='B1-best' and json.loads(p.read_text())['pair']==a.pair)
            assert np.array_equal(np.load(reference)['actions'],np.load(sd/'iteration-00.npz')['actions'])
        plans=np.concatenate([first[0],mean[None],plan[None]])
        diagnostic(model,state,goal,image,goal_image,plans,OUT/f'own-{replan}',
                   ['iteration0-candidate0','iteration0-candidate1','iteration0-candidate2','fitted-mean','deployed'])
        diag=np.load(OUT/f'own-{replan}/data.npz');ngc_scores={}
        for key,latents in [('predicted',diag['effective_predictions']),('actual',diag['actual_latents'])]:
            ngc_scores[key]=ngc({'predicted_emb':torch.from_numpy(latents[None,:,None]),
                                      'goal_emb':torch.from_numpy(diag['goal_latent'][None,None])}).numpy()[0]
        np.savez_compressed(OUT/f'own-{replan}/ngc-scores.npz',**ngc_scores)
        raw=inverse(plan).reshape(25,2);before=len(states)-1
        for norm,command in zip(plan.reshape(25,2),raw):
            _,_,done,_,_=env.step(command);normal.append(norm.copy());raw_commands.append(command.copy())
            states.append(env.agent_position.numpy().copy());frames.append(env.render())
            if done:success=True;break
        assert np.array_equal(np.asarray(states[before:]),diag['states'][-1,:len(states)-before])
        print('NGC SOLVE',a.pair,a.seed,replan,origin,'success',success,'audit difference',audit_difference,flush=True)
        if success:break
row={'method':a.method,'offset':75,'episode_budget':150,'pair':a.pair,'planner_seed':a.seed,'success':success,'steps':len(states)-1,
     'physical_terminal_error_px':float(np.linalg.norm(states[-1]-goal)),'solves':solves,
     'execution_and_diagnostic_cpu_seconds':time.process_time()-began_cpu,'execution_and_diagnostic_wall_seconds':time.monotonic()-began_wall,
     'history_len':1,'effective_candidate_actions':True,'selection_uses_simulator':False,'all_executed_prefix_replays_exact':True,
     'same_initial_draws_as_L2':True,'graph_record':str(graph_record.relative_to(ROOT)),
     'source_cost_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
     'input_sha256':hashlib.sha256(input_path.read_bytes()).hexdigest(),
     'diagnostic_forward_sequences_per_solve':10,'additional_objective_only_scores_per_solve':10,
     'numerical_threads':torch.get_num_threads(),'interop_threads':torch.get_num_interop_threads(),'workers':1}
np.savez_compressed(OUT/'episode.npz',states=states,frames=frames,normalized_actions=normal,raw_actions=raw_commands,
                    effective_actions=np.clip(raw_commands,-1,1),goal=goal)
(OUT/'cell.json').write_text(json.dumps(row,indent=2)+'\n')
print('NGC EPISODE',json.dumps({k:v for k,v in row.items() if k!='solves'}),flush=True)
