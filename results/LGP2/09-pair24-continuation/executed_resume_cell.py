"""Actual matched NGC controllers; prior changes initialization only."""
import argparse,hashlib,json,os,shutil,time
from pathlib import Path
import numpy as np
import torch
from pusht_runtime import ROOT,load_model,load_graph,Cost,new_env,info_for,search,replay,ngc_scores,commands,expand
from prior import FrozenPrior,solver_for,METHODS
from diagnostics import native
from methods import metrics
p=argparse.ArgumentParser();p.add_argument('--pair',type=int,choices=(23,24,25),required=True);args=p.parse_args();OUT=Path(os.environ['IEC_LGP2_RUN_DIR'])
freeze=json.loads((ROOT/'research/LGP2/DEPLOYMENT_FREEZE.json').read_text())
for name,h in freeze['files'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,name
input_dir=next(p.parent for p in (ROOT/'results/LGP2').glob('*/inputs.json'));data=np.load(input_dir/f'pair-{args.pair}.npz');goal_image=data['pixels'][1];model=load_model();ngc=load_graph();cell=[]
assert args.pair==24
for method in ('P1','P2'):
    began=time.process_time();env=new_env(data['state'][0],data['state'][1]);frames=[env.render()];states=[env._get_obs()];actions=[];solves=[];prior=FrozenPrior(model);cost=Cost(model,ngc);solver=solver_for(cost,method);base=OUT/method;base.mkdir();success=bool(native(states,env.goal_state)[2][0]<1)

    if method=='P1':
        from pusht_runtime import input_hash
        old=ROOT/'results/LGP2/08-pair24-three-controller-cell/P1/solve-0'
        q=json.loads((old/'diagnostics.json').read_text())
        assert args.pair==24 and q['replan']==0 and q['executed_steps']==25 and not q['success']
        assert input_hash(info_for(frames,actions,goal_image))==q['search']['input_sha256']
        saved=np.load(old/'replays.npz');short=np.load(old/'shortlist.npz');saved_prior=np.load(old/'prior.npz')
        index=json.loads((old/'deployed-index.json').read_text())['index'];assert index==q['deployed_index']==int(short['best'])
        assert np.array_equal(states[0],saved['states'][index,0])
        assert np.array_equal(prior.encode(frames[0]).numpy(),saved_prior['current_latent'])
        assert np.array_equal(prior.encode(goal_image).numpy(),saved_prior['goal_latent'])
        for step,u in enumerate(commands(short['plans'][index])[0]):
            _,_,done,_,_=env.step(u);assert not done
            actions.append(u.copy());frames.append(env.render());states.append(env._get_obs())
            assert np.array_equal(states[-1],saved['states'][index,step+1])
        assert np.array_equal(frames[-1],saved['pixels'][index])
        assert len(actions)==25 and len(frames)==len(states)==26
        prior.goal=torch.from_numpy(saved_prior['goal_latent']).clone()
        rng=np.load(old/'search.npz')['rng_state'];solver.torch_gen.set_state(torch.from_numpy(rng))
        assert np.array_equal(solver.torch_gen.get_state().numpy(),rng)
        destination=base/'solve-0';destination.mkdir()
        hashes={}
        for f in sorted(old.iterdir()):
            assert f.is_file();os.link(f,destination/f.name)
            digest=hashlib.sha256(f.read_bytes()).hexdigest()
            assert hashlib.sha256((destination/f.name).read_bytes()).hexdigest()==digest
            hashes[f.name]=digest
        solves.append(q)
        # Episode-level timing includes the inherited complete query; all lost
        # interrupted computation and reconstruction remain in the phase ledger.
        began-=q['cpu_seconds']
        audit=dict(all_checks_passed=True,pair=24,method='P1',restored_actions=25,
            original_complete_query=str(old.relative_to(ROOT)),inherited_query_cpu_seconds=q['cpu_seconds'],
            initial_information_hash_exact=True,all_saved_physical_states_exact=True,
            terminal_pixels_exact=True,initial_and_goal_prior_encodings_exact=True,
            solver_rng_restored_exactly=True,prior_goal_cache_restored=True,
            source_files_sha256=hashes,history_frames=int(info_for(frames,actions,goal_image)['pixels'].shape[1]),
            next_replan=1,completed_P0_not_reexecuted=True,
            claim='Executed-action reconstruction from reset preserves contact history; frozen subsequent algorithm. Interrupted incomplete query CPU remains charged.')
        (OUT/'resume-verification.json').write_text(json.dumps(audit,indent=2)+'\n')
        print('RESUME VERIFIED pair24 P1 at25 actions',flush=True)
    for replan in range(len(solves),8):
        if success:break
        assert shutil.disk_usage(ROOT).free>=5*1024**3
        began_solve=time.process_time();d=base/f'solve-{replan}';info=info_for(frames,actions,goal_image)
        if method!='P0':mu,sigma,pr=prior.predict(frames[-1],goal_image);solver.set_prior(mu,sigma)
        plans,pred,score,best,sr=search(cost,solver,info,d);selected=best
        (d/'deployed-index.json').write_text(json.dumps(dict(index=int(selected),method=method,information='images/executed history,frozen world model,NGC;released prior initialization only forP1/P2'),indent=2)+'\n')
        if method=='P0':mu,sigma,pr=prior.predict(frames[-1],goal_image)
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
        row=dict(replan=replan,start_step=before,executed_steps=len(actions)-before,deployed_index=int(selected),search=sr,prior=pr,prior_deployed=method!='P0',prior_mean_terminal_margin=float(M[16,-1]),prior_mean_minimum_margin=float(M[16].min()),prior_mean_native_hit=bool((M[16]<1).any()),prior_mean_predicted_ngc=ps,prior_mean_realized_ngc=float(real_ngc[16]),prior_mean_prediction_error=float(prediction_error[16]),prior_mean_already_shortlisted=any(np.array_equal(commands(x),commands(mu.numpy()[0])) for x in plans),success=success,cpu_seconds=time.process_time()-began_solve,selected_physical_regret=float(truth[selected]-truth.min()),selected_terminal_margin=float(truth[selected]),selected_minimum_margin=float(M[selected].min()),selected_prediction_error=float(prediction_error[selected]),selected_predicted_ngc=float(score[selected]),selected_realized_ngc=float(real_ngc[selected]),candidate_native_hits=int((M[:16]<1).any(1).sum()),best_available_terminal_margin=float(truth.min()),best_available_trajectory_margin=float(M[:16].min()),initial_margin=float(M[0,0]),ngc_ranking=metrics(score,truth,absolute=False),augmented_best_terminal_margin=float(M[:,-1].min()),complete_contact_prefix_exact=True,deployed_model_scoring_sequences=9001,evaluator_extra_model_scoring_sequences=1,evaluator_forward_physical_steps=425)
        (d/'diagnostics.json').write_text(json.dumps(row,indent=2,allow_nan=False)+'\n');solves.append(row);print('REPLAN',args.pair,method,replan,'success',success,'steps',len(actions),'cpu',round(row['cpu_seconds'],3),flush=True)
    states=np.asarray(states);pos,ang,M=native(states,env.goal_state);hits=np.flatnonzero(M<1);assert bool(len(hits))==success
    result=dict(pair=args.pair,method=method,success=success,first_hit_time=int(hits[0]) if len(hits) else None,steps=len(actions),terminal_margin=float(M[-1]),minimum_margin=float(M.min()),position_error=float(pos[-1]),angle_error=float(ang[-1]),pusher_path_length=float(np.linalg.norm(np.diff(states[:,:2],axis=0),axis=1).sum()),cpu_seconds=time.process_time()-began,solves=solves,deployed_model_scoring_sequences=9001*len(solves),evaluator_extra_model_scoring_sequences=len(solves),prior_head_inferences=len(solves),deployed_prior_head_inferences=len(solves) if method!='P0' else 0,deployed_selection_uses_simulator=False)
    np.savez_compressed(base/'episode.npz',states=states,pixels=frames,actions=actions,goal=env.goal_state,native_margin=M,native_position=pos,native_angle=ang)
    (base/'episode.json').write_text(json.dumps(result,indent=2)+'\n');cell.append(result);env.close();print('EPISODE',json.dumps({k:v for k,v in result.items() if k!='solves'}),flush=True);(OUT/'cell.json').write_text(json.dumps(cell,indent=2)+'\n')
