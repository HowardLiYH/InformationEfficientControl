"""Five actual closed-loop controllers; physical futures are evaluator-only."""
import argparse,hashlib,json,os,shutil,time
from pathlib import Path
import numpy as np
from pusht_runtime import ROOT,load_model,load_graph,new_env,encode,solver_for,info_for,replay,ngc_scores,commands
from planning import PlanningCost,search,reuse
from methods import METHODS,unpack,score,metrics
from diagnostics import native
p=argparse.ArgumentParser();p.add_argument('--pair',type=int,choices=(21,22),required=True);args=p.parse_args()
OUT=Path(os.environ['IEC_LGP1_RUN_DIR']);freeze=json.loads((ROOT/'research/LGP1/FITTED_FREEZE.json').read_text())
for name,digest in freeze['frozen_files'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
with np.load(ROOT/freeze['artifact']) as q:heads={m:unpack(dict(q),m) for m in ('SE','SPO')}
input_dir=next(p.parent for p in (ROOT/'results/LGP1').glob('*/inputs.json'));data=np.load(input_dir/f'pair-{args.pair}.npz')
goal_image=data['pixels'][1];model=load_model();ngc=load_graph();goal_z=encode(model,[goal_image])[0];cell=[]
for method in METHODS:
    began=time.process_time();env=new_env(data['state'][0],data['state'][1]);frames=[env.render()];states=[env._get_obs()];actions=[];solves=[]
    success=bool(native(states,env.goal_state)[2][0]<1);mode=method.split('-')[0] if method.endswith('-search') else 'NGC'
    cost=PlanningCost(model,ngc,heads,mode);solver=solver_for(cost);base=OUT/method;base.mkdir()
    for replan in range(8):
        if success:break
        assert shutil.disk_usage(ROOT).free>=5*1024**3
        began_solve=time.process_time();directory=base/f'solve-{replan}';info=info_for(frames,actions,goal_image);cost.prepare(goal_z,encode(model,[frames[-1]])[0])
        if replan==0 and method in ('SE-rerank','SPO-rerank'):
            plans,pred,pngc,features,best,sr=reuse(OUT/'NGC-best/solve-0',solver,info,directory)
        else:plans,pred,pngc,features,best,sr=search(cost,solver,info,directory)
        scored={m:score(heads[m],features) for m in ('SE','SPO')};selected=best if method in ('NGC-best','SE-search','SPO-search') else int(np.argmin(scored[method.split('-')[0]]))
        (directory/'deployed-index.json').write_text(json.dumps(dict(method=method,index=int(selected),information='images, executed history, candidate actions, frozen model/NGC and frozen head only'),indent=2)+'\n')
        # No future observation is available to the selector above this point.
        actual,g,traces,flags=replay(model,env,plans,goal_image,directory);real_ngc=ngc_scores(ngc,actual,g)
        pos,angle,M=native(traces,env.goal_state);assert np.array_equal(M[:,1:]<1,flags);truth=M[:,-1];candidate={}
        for name,s in [('NGC',pngc),('SE',scored['SE']),('SPO',scored['SPO'])]:candidate[name]=metrics(s,truth,name!='NGC')
        drift={}
        for name in ('SE','SPO'):
            h=heads[name];x=(features-h['mean'])/h['scale'];outside=(x<h['train_min'])|(x>h['train_max'])
            drift[name]=dict(candidate_outside_fraction=float(outside.any(1).mean()),selected_outside_coordinates=int(outside[selected].sum()),max_standardized_feature=float(abs(x).max()),selected_max_standardized_feature=float(abs(x[selected]).max()),selected_score=float(scored[name][selected]),selected_error=float(scored[name][selected]-truth[selected]),negative_score_candidates=int((scored[name]<0).sum()))
        before=len(actions);trace=[env._get_obs()]
        for u in commands(plans[selected])[0]:
            _,_,done,_,_=env.step(u);actions.append(u.copy());frames.append(env.render());states.append(env._get_obs());trace.append(states[-1])
            if done:success=True;break
        assert np.array_equal(np.asarray(trace),traces[selected,:len(trace)])
        np.savez_compressed(directory/'diagnostics.npz',features=features,SE=scored['SE'],SPO=scored['SPO'],native_margin=M,native_position=pos,native_angle=angle,realized_ngc=real_ngc,prediction_errors=np.linalg.norm(pred-actual,axis=1))
        row=dict(replan=replan,start_step=before,executed_steps=len(actions)-before,deployed_index=selected,search=sr,success=success,cpu_seconds=time.process_time()-began_solve,selected_physical_regret=float(truth[selected]-truth.min()),selected_terminal_margin=float(truth[selected]),selected_minimum_margin=float(M[selected].min()),selected_prediction_error=float(np.linalg.norm(pred[selected]-actual[selected])),selected_predicted_ngc=float(pngc[selected]),selected_realized_ngc=float(real_ngc[selected]),candidate_native_hits=int((M<1).any(1).sum()),best_available_terminal_margin=float(truth.min()),best_available_trajectory_margin=float(M.min()),best_available_terminal_improvement=float(M[0,0]-truth.min()),selected_raw_action_clip_fraction=float(features[selected,11]),scores_on_common_pool=candidate,feature_shift=drift,complete_contact_prefix_exact=True,deployed_head_shortlist_scores=16 if method.endswith('-rerank') else 0,diagnostic_head_shortlist_scores=16 if method.endswith('-rerank') else 32,simulator_diagnostic_steps=400)
        (directory/'diagnostics.json').write_text(json.dumps(row,indent=2,allow_nan=False)+'\n');solves.append(row);print('REPLAN',args.pair,method,replan,'success',success,'steps',len(actions),'cpu',round(row['cpu_seconds'],3),flush=True)
    states=np.asarray(states);pos,ang,M=native(states,env.goal_state);hits=np.flatnonzero(M<1);assert bool(len(hits))==success
    result=dict(pair=args.pair,method=method,success=success,first_hit_time=int(hits[0]) if len(hits) else None,steps=len(actions),terminal_margin=float(M[-1]),minimum_margin=float(M.min()),position_error=float(pos[-1]),angle_error=float(ang[-1]),pusher_path_length=float(np.linalg.norm(np.diff(states[:,:2],axis=0),axis=1).sum()),cpu_seconds=time.process_time()-began,solves=solves,logical_model_scoring_sequences=9001*len(solves),actual_new_model_scoring_sequences=sum(s['search']['actual_new_model_scoring_sequences'] for s in solves),deployed_head_scores=sum(s['search']['head_search_scores']+s['deployed_head_shortlist_scores'] for s in solves),diagnostic_head_shortlist_scores=sum(s['diagnostic_head_shortlist_scores'] for s in solves),deployed_selection_uses_simulator=False)
    np.savez_compressed(base/'episode.npz',states=states,pixels=frames,actions=actions,goal=env.goal_state,native_margin=M,native_position=pos,native_angle=ang)
    (base/'episode.json').write_text(json.dumps(result,indent=2)+'\n');cell.append(result);env.close();print('EPISODE',json.dumps({k:v for k,v in result.items() if k!='solves'}),flush=True)
    (OUT/'cell.json').write_text(json.dumps(cell,indent=2)+'\n')
