"""Actual matched NGC controllers; prior changes initialization only."""
import argparse,hashlib,json,os,shutil,time
from pathlib import Path
import numpy as np
import torch
from pusht_runtime import ROOT,load_model,load_graph,Cost,new_env,info_for,replay,ngc_scores,commands,expand
from prior import FrozenPrior
from portfolio import Portfolio,search,METHODS
from diagnostics import native
from methods import metrics
p=argparse.ArgumentParser();p.add_argument('--pair',type=int,choices=(96,97),required=True);args=p.parse_args();OUT=Path(os.environ['IEC_LGP4_RUN_DIR'])
freeze=json.loads((ROOT/'research/LGP4/DEPLOYMENT_FREEZE.json').read_text())
for name,h in freeze['files'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,name
input_dir=next(p.parent for p in (ROOT/'results/LGP4').glob('*/inputs.json'));data=np.load(input_dir/f'pair-{args.pair}.npz');goal_image=data['pixels'][1];model=load_model();ngc=load_graph();cell=[]
for method in METHODS:
    began=time.process_time();env=new_env(data['state'][0],data['state'][1]);frames=[env.render()];states=[env._get_obs()];actions=[];solves=[];prior=FrozenPrior(model);cost=Cost(model,ngc);solver=Portfolio(cost,method);base=OUT/method;base.mkdir();success=bool(native(states,env.goal_state)[2][0]<1)
    for replan in range(8):
        if success:break
        assert shutil.disk_usage(ROOT).free>=5*1024**3
        began_solve=time.process_time();d=base/f'solve-{replan}';info=info_for(frames,actions,goal_image)
        if method in ('G','UG'):
            mu,sigma,pr=prior.predict(frames[-1],goal_image);immutable_mu=mu.clone();immutable_sigma=sigma.clone();solver.set_prior(mu.clone(),sigma.clone())
        plans,pred,score,best,sr=search(cost,solver,info,d);selected=best
        if method in ('G','UG'):assert torch.equal(mu,immutable_mu) and torch.equal(sigma,immutable_sigma)
        (d/'deployed-index.json').write_text(json.dumps(dict(index=int(selected),method=method,information='images/executed history,frozen world model,NGC;released prior initialization only forG/UG'),indent=2)+'\n')
        if method in ('U','UU'):mu,sigma,pr=prior.predict(frames[-1],goal_image)
        np.savez_compressed(d/'prior.npz',mean=mu.numpy(),sigma=sigma.numpy(),initial_mean=solver.initial_mean.numpy(),initial_std=solver.initial_std.numpy(),current_latent=pr.pop('current_latent'),goal_latent=pr.pop('goal_latent'))
        # Extra score and physical replay are evaluator-only, after deployment index.
        with torch.inference_mode():ps=float(cost.get_cost(expand(info,1),mu[:,None])[0,0]);pz=cost.last[0].copy()
        augmented=np.concatenate([plans,mu.numpy()]);actual,g,traces,flags=replay(model,env,augmented,goal_image,d);pos,angle,M=native(traces,env.goal_state);assert np.array_equal(M[:,1:]<1,flags)
        real_ngc=ngc_scores(ngc,actual,g);truth=M[:16,-1];prediction_error=np.linalg.norm(np.concatenate([pred,pz[None]])-actual,axis=1)
        before=len(actions);trace=[env._get_obs()]
        for u in commands(plans[selected])[0]:
            _,_,done,_,_=env.step(u);actions.append(u.copy());frames.append(env.render());states.append(env._get_obs());trace.append(states[-1])
            if done:success=True;break
        assert np.array_equal(np.asarray(trace),traces[selected,:len(trace)])
        np.savez_compressed(d/'diagnostics.npz',native_margin=M,native_position=pos,native_angle=angle,realized_ngc=real_ngc,prediction_errors=prediction_error,prior_predicted=pz,prior_predicted_ngc=ps)
        row=dict(replan=replan,start_step=before,executed_steps=len(actions)-before,deployed_index=int(selected),search=sr,prior=pr,prior_deployed=method in ('G','UG'),prior_mean_terminal_margin=float(M[16,-1]),prior_mean_minimum_margin=float(M[16].min()),prior_mean_native_hit=bool((M[16]<1).any()),prior_mean_predicted_ngc=ps,prior_mean_realized_ngc=float(real_ngc[16]),prior_mean_prediction_error=float(prediction_error[16]),prior_mean_already_shortlisted=any(np.array_equal(commands(x),commands(mu.numpy()[0])) for x in plans),success=success,cpu_seconds=time.process_time()-began_solve,selected_physical_regret=float(truth[selected]-truth.min()),selected_terminal_margin=float(truth[selected]),selected_minimum_margin=float(M[selected].min()),selected_prediction_error=float(prediction_error[selected]),selected_predicted_ngc=float(score[selected]),selected_realized_ngc=float(real_ngc[selected]),candidate_native_hits=int((M[:16]<1).any(1).sum()),best_available_terminal_margin=float(truth.min()),best_available_trajectory_margin=float(M[:16].min()),initial_margin=float(M[0,0]),ngc_ranking=metrics(score,truth,absolute=False),augmented_best_terminal_margin=float(M[:,-1].min()),complete_contact_prefix_exact=True,deployed_model_scoring_sequences=9001,evaluator_extra_model_scoring_sequences=1,evaluator_forward_physical_steps=425)
        (d/'diagnostics.json').write_text(json.dumps(row,indent=2,allow_nan=False)+'\n');solves.append(row);print('REPLAN',args.pair,method,replan,'success',success,'steps',len(actions),'cpu',round(row['cpu_seconds'],3),flush=True)
    states=np.asarray(states);pos,ang,M=native(states,env.goal_state);hits=np.flatnonzero(M<1);assert bool(len(hits))==success
    result=dict(pair=args.pair,method=method,success=success,first_hit_time=int(hits[0]) if len(hits) else None,steps=len(actions),terminal_margin=float(M[-1]),minimum_margin=float(M.min()),position_error=float(pos[-1]),angle_error=float(ang[-1]),pusher_path_length=float(np.linalg.norm(np.diff(states[:,:2],axis=0),axis=1).sum()),cpu_seconds=time.process_time()-began,solves=solves,deployed_model_scoring_sequences=9001*len(solves),evaluator_extra_model_scoring_sequences=len(solves),prior_head_inferences=len(solves),deployed_prior_head_inferences=len(solves) if method in ('G','UG') else 0,deployed_selection_uses_simulator=False)
    np.savez_compressed(base/'episode.npz',states=states,pixels=frames,actions=actions,goal=env.goal_state,native_margin=M,native_position=pos,native_angle=ang)
    (base/'episode.json').write_text(json.dumps(result,indent=2)+'\n');cell.append(result);env.close();print('EPISODE',json.dumps({k:v for k,v in result.items() if k!='solves'}),flush=True);(OUT/'cell.json').write_text(json.dumps(cell,indent=2)+'\n')
