"""One complete five-controller matched closed-loop cell; no privileged selection."""
import argparse,hashlib,json,os,time
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
from pusht_runtime import *
from calibration import feature_map,select
p=argparse.ArgumentParser();p.add_argument('--pair',type=int,choices=[17,18],required=True);a=p.parse_args()
OUT=Path(os.environ['IEC_DAC1_RUN_DIR']);freeze=json.loads((ROOT/'research/DAC1/FITTED_ARTIFACT_FREEZE.json').read_text());path=ROOT/freeze['artifact'];assert hashlib.sha256(path.read_bytes()).hexdigest()==freeze['sha256'];artifact=dict(np.load(path))
model=load_model();ngc=load_graph();d=np.load(INPUT/f'pair-{a.pair}.npz');goal_image=d['pixels'][1];g=encode(model,[goal_image])[0];cell=[]
for method in ('L2-best','NGC-best','pointwise','pointwise-upper','relative-regret'):
    began=time.process_time();env=new_env(d['state'][0],d['state'][1]);frames=[env.render()];states=[env._get_obs()];actions=[];solves=[];success=False
    cost=Cost(model,GoalMSE() if method=='L2-best' else ngc);solver=solver_for(cost);base=OUT/method;base.mkdir()
    for replan in range(8):
        directory=base/f'solve-{replan}';info=info_for(frames,actions,goal_image)
        if replan==0 and method!='L2-best':
            source=next(p.parent for p in (ROOT/'results/DAC1').glob(f'*/pair-{a.pair}/context.json') if json.loads(p.read_text())['stage']=='evaluation')
            plans,pred,scores,best,search_report=reuse_search(source,solver,info,directory)
        else:plans,pred,scores,best,search_report=search(cost,solver,info,directory)
        point_prediction=encode(model,[frames[-1]])[0];ngc_pred=ngc_scores(ngc,pred,g) if method=='L2-best' else scores
        features=feature_map(pred,g,point_prediction,plans,ngc_pred)
        chosen,selection_scores=select(artifact,features,ngc_pred);chosen['NGC-best']=best
        selected=best if method=='L2-best' else chosen[method]
        # Freeze the deployed index before evaluator-only future replay is accessed.
        (directory/'deployed-index.json').write_text(json.dumps(dict(method=method,index=selected,selection_information='images, executed actions, frozen model/graph and fitted artifact only'))+'\n')
        actual,goal_z,traces,flags=replay(model,env,plans,goal_image,directory);real=ngc_scores(ngc,actual,goal_z);phys=physical(traces[:,-1],env.goal_state)
        point=selection_scores['point'];rel=selection_scores['relative'];scale=selection_scores['point_scale'];pairscale=selection_scores['pair_scale'];mask=~np.eye(16,dtype=bool)
        perr=abs(real-point);rerr=abs((real[:,None]-real[None,:])-(rel[:,None]-rel[None,:]));rp=float(artifact['relative_q'])*pairscale
        primary=scores if method in ('L2-best','NGC-best') else selection_scores[{'pointwise':'point','pointwise-upper':'upper','relative-regret':'regret_bound'}[method]]
        order=np.argsort(primary,kind='stable');actual_primary=((actual-goal_z)**2).sum(1) if method=='L2-best' else real
        span=max(float(np.ptp(actual_primary)),1e-8);ii,jj=np.triu_indices(16,1);nonzero=actual_primary[ii]!=actual_primary[jj]
        correct=(np.sign(primary[ii]-primary[jj])==np.sign(actual_primary[ii]-actual_primary[jj]))
        before=len(actions);trace_actual=[env._get_obs()]
        for u in commands(plans[selected])[0]:
            _,_,done,_,_=env.step(u);actions.append(u.copy());frames.append(env.render());states.append(env._get_obs());trace_actual.append(states[-1])
            if done:success=True;break
        assert np.array_equal(np.asarray(trace_actual),traces[selected,:len(trace_actual)])
        row=dict(replan=replan,start_step=before,executed_steps=len(actions)-before,index=selected,search=search_report,
            predicted_ngc=float(ngc_pred[selected]),realized_ngc=float(real[selected]),selected_latent_regret=float(real[selected]-real.min()),selected_physical_regret=float(phys[selected]-phys.min()),
            terminal_prediction_error=float(np.linalg.norm(pred[selected]-actual[selected])),candidate_ranking_accuracy=float(correct[nonzero].mean()) if nonzero.any() else None,
            best_in_top3_regret=float((actual_primary[order[:3]].min()-actual_primary.min())/span),elite_mean_top3_regret=float((actual_primary[order[:3]].mean()-np.sort(actual_primary)[:3].mean())/span),
            point_context_coverage=bool(np.all(perr<=float(artifact['point_q'])*scale+1e-9)),pair_context_coverage=bool(np.all(rerr[mask]<=rp[mask]+1e-9)),point_selected_coverage=bool(perr[selected]<=float(artifact['point_q'])*scale[selected]+1e-9),pair_selected_row_coverage=bool(np.all(rerr[selected]<=rp[selected]+1e-9)),
            regret_bound=float(selection_scores['regret_bound'][selected]),regret_bound_covers=bool(real[selected]-real.min()<=selection_scores['regret_bound'][selected]+1e-9),physical_success=success,contact_replay_exact=True)
        np.savez_compressed(directory/'selection-scores.npz',features=features,realized_ngc=real,physical=phys,**selection_scores)
        (directory/'diagnostic.json').write_text(json.dumps(row,indent=2)+'\n');solves.append(row);print('REPLAN',a.pair,method,replan,'success',success,'steps',len(actions),flush=True)
        if success:break
    states=np.asarray(states);native_pos=float(np.linalg.norm(states[-1,:4]-env.goal_state[:4]));angle=float(abs((states[-1,4]-env.goal_state[4]+np.pi)%(2*np.pi)-np.pi))
    result=dict(pair=a.pair,method=method,success=success,first_hit_time=len(actions) if success else None,steps=len(actions),native_joint_position_error=native_pos,angular_error_rad=angle,physical_proxy=float(physical(states[-1],env.goal_state)[0]),pusher_path_length=float(np.linalg.norm(np.diff(states[:,:2],axis=0),axis=1).sum()),cpu_seconds=time.process_time()-began,solves=solves,history_len=3,logical_model_scoring_sequences=9001*len(solves),actual_new_model_scoring_sequences=sum(s['search'].get('actual_new_model_scoring_sequences',9001) for s in solves),simulator_diagnostic_steps=400*len(solves),deployed_selection_uses_simulator=False)
    np.savez_compressed(base/'episode.npz',states=states,pixels=frames,actions=actions,goal=env.goal_state);(base/'episode.json').write_text(json.dumps(result,indent=2)+'\n');cell.append(result);print('EPISODE',json.dumps({k:v for k,v in result.items() if k!='solves'}),flush=True);env.close()
(OUT/'cell.json').write_text(json.dumps(cell,indent=2)+'\n')
