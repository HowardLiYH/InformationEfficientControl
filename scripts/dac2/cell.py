"""Actual controllers at their own visited states; four principal methods first."""
import argparse,hashlib,json,os,shutil,time
from pathlib import Path
import numpy as np
from pusht_runtime import *
from calibration import feature_map,select
from diagnostics import METHODS,native,pool
p=argparse.ArgumentParser();p.add_argument('--pair',type=int,choices=[17,18],required=True);p.add_argument('--reference-only',action='store_true');a=p.parse_args()
OUT=Path(os.environ['IEC_DAC2_RUN_DIR']);fr=json.loads((ROOT/'research/DAC2/FITTED_ARTIFACT_FREEZE.json').read_text());path=ROOT/fr['artifact'];assert hashlib.sha256(path.read_bytes()).hexdigest()==fr['sha256'];artifact=dict(np.load(path))
model=load_model();ngc=load_graph();d=np.load(INPUT/f'pair-{a.pair}.npz');goal_image=d['pixels'][1];g=encode(model,[goal_image])[0];cell=[]
for method in (('L2-best',) if a.reference_only else METHODS):
    began=time.process_time();env=new_env(d['state'][0],d['state'][1]);frames=[env.render()];states=[env._get_obs()];actions=[];solves=[];success=bool(native(states,env.goal_state)[2][0]<1)
    cost=Cost(model,GoalMSE() if method=='L2-best' else ngc);solver=solver_for(cost);base=OUT/method;base.mkdir()
    for replan in range(8):
        if success:break
        assert shutil.disk_usage(ROOT).free>=5*1024**3
        solve_start=time.process_time();directory=base/f'solve-{replan}';info=info_for(frames,actions,goal_image)
        if replan==0 and method!='L2-best':
            source=next(q.parent for q in (ROOT/'results/DAC2').glob(f'*/pair-{a.pair}/context.json') if json.loads(q.read_text())['stage']=='evaluation')
            plans,pred,scores,best,search_report=reuse_search(source,solver,info,directory)
        else:plans,pred,scores,best,search_report=search(cost,solver,info,directory)
        ngc_pred=ngc_scores(ngc,pred,g) if method=='L2-best' else scores
        features=feature_map(pred,g,encode(model,[frames[-1]])[0],plans,ngc_pred)
        chosen,selection_scores=select(artifact,features,ngc_pred)
        if method!='L2-best':chosen['NGC-best']=best
        selected=best if method=='L2-best' else chosen[method]
        # Written before any future physical outcomes; this is the only deployed choice.
        (directory/'deployed-index.json').write_text(json.dumps(dict(method=method,index=int(selected),information='images, executed actions, frozen world model/graph and frozen calibration artifact only'),indent=2)+'\n')
        actual,goal_z,traces,flags=replay(model,env,plans,goal_image,directory);real=ngc_scores(ngc,actual,goal_z);phys=physical(traces[:,-1],env.goal_state)
        report,arrays=pool(artifact,features,ngc_pred,best if method!='L2-best' else int(np.argmin(ngc_pred)),real,pred,actual,traces,flags,env.goal_state,phys)
        if method!='L2-best':assert report['methods'][method]['index']==selected
        before=len(actions);executed_trace=[env._get_obs()]
        for u in commands(plans[selected])[0]:
            _,_,done,_,_=env.step(u);actions.append(u.copy());frames.append(env.render());states.append(env._get_obs());executed_trace.append(states[-1])
            if done:success=True;break
        assert np.array_equal(np.asarray(executed_trace),traces[selected,:len(executed_trace)])
        np.savez_compressed(directory/'diagnostics.npz',**arrays)
        row=dict(replan=replan,start_step=before,executed_steps=len(actions)-before,deployed_index=int(selected),deployed_method=method,search=search_report,complete_contact_replay_exact=True,success=success,cpu_seconds=time.process_time()-solve_start,**report)
        (directory/'diagnostics.json').write_text(json.dumps(row,indent=2)+'\n');solves.append(row);print('REPLAN',a.pair,method,replan,'success',success,'steps',len(actions),'cpu',round(row['cpu_seconds'],3),flush=True)
    states=np.asarray(states);pos,angle,M=native(states,env.goal_state);hits=np.flatnonzero(M<1);assert bool(len(hits))==success
    result=dict(pair=a.pair,method=method,success=success,first_hit_time=int(hits[0]) if len(hits) else None,steps=len(actions),terminal_margin=float(M[-1]),minimum_margin=float(M.min()),native_joint_position_error=float(pos[-1]),angular_error_rad=float(angle[-1]),physical_proxy=float(physical(states[-1],env.goal_state)[0]),pusher_path_length=float(np.linalg.norm(np.diff(states[:,:2],axis=0),axis=1).sum()),cpu_seconds=time.process_time()-began,solves=solves,logical_model_scoring_sequences=9001*len(solves),actual_new_model_scoring_sequences=sum(s['search'].get('actual_new_model_scoring_sequences',9001) for s in solves),simulator_diagnostic_steps=400*len(solves),deployed_selection_uses_simulator=False)
    np.savez_compressed(base/'episode.npz',states=states,pixels=frames,actions=actions,goal=env.goal_state,native_margin=M,native_position=pos,native_angle=angle)
    (base/'episode.json').write_text(json.dumps(result,indent=2)+'\n');cell.append(result);env.close();print('EPISODE',json.dumps({k:v for k,v in result.items() if k!='solves'}),flush=True)
(OUT/'cell.json').write_text(json.dumps(cell,indent=2)+'\n')
