"""One frozen actual five-controller cell. Evaluator outcomes never choose allocation."""
import json,os,shutil,time,hashlib
from pathlib import Path
import numpy as np
import torch
from pusht_runtime import ROOT,load_model,load_graph,Cost,new_env,info_for,replay,ngc_scores,commands
from prior import FrozenPrior
from diagnostics import native
from core import search_online
OUT=Path(os.environ['IEC_LGP5_RUN_DIR']);freeze=json.loads((ROOT/'research/LGP5/ALLOCATOR_FREEZE.json').read_text())
for path,h in freeze['files'].items():assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==h,path
artifact=json.loads((ROOT/freeze['artifact']).read_text());inp=next(p.parent for p in (ROOT/'results/LGP5').glob('*/inputs.json'));data=np.load(inp/'pair-98.npz');goal=data['pixels'][1];model=load_model();graph=load_graph();results=[]
for method in ('U','G','UU','UG','A'):
 began=time.process_time();env=new_env(data['state'][0],data['state'][1]);frames=[env.render()];states=[env._get_obs()];actions=[];solves=[];prior=FrozenPrior(model);cost=Cost(model,graph);generators=[torch.Generator().manual_seed(s) for s in (142,143)];base=OUT/method;base.mkdir();success=bool(native(states,env.goal_state)[2][0]<1)
 for replan in range(8):
  if success:break
  assert shutil.disk_usage(ROOT).free>=5*1024**3
  t=time.process_time();info=info_for(frames,actions,goal)
  if method in ('G','UG','A'):mu,sg,pr=prior.predict(frames[-1],goal)
  else:mu=torch.zeros(1,5,10);pr=None
  immutable=mu.clone();d=base/f'solve-{replan}';out,sr=search_online(cost,info,mu,generators,method,artifact,d);assert torch.equal(immutable,mu);selected=out['best'];(d/'deployed-index.json').write_text(json.dumps(dict(index=selected,method=method,allocation=sr['allocation'],privileged_information=False),indent=2)+'\n')
  if pr is not None:
   np.savez_compressed(d/'prior.npz',mean=mu.numpy(),sigma=sg.numpy());pr.pop('current_latent');pr.pop('goal_latent')
  actual,g,tr,fl=replay(model,env,out['plans'],goal,d);pos,ang,M=native(tr,env.goal_state);assert np.array_equal(M[:,1:]<1,fl);realngc=ngc_scores(graph,actual,g);err=np.linalg.norm(out['predicted']-actual,axis=1);before=len(actions);trace=[env._get_obs()]
  for u in commands(out['plans'][selected])[0]:
   _,_,done,_,_=env.step(u);actions.append(u.copy());frames.append(env.render());states.append(env._get_obs());trace.append(states[-1])
   if done:success=True;break
  assert np.array_equal(np.asarray(trace),tr[selected,:len(trace)])
  # Full-block residual becomes observable only after execution; no allocation use.
  row=dict(replan=replan,start_step=before,executed_steps=len(actions)-before,search=sr,prior=pr,selected_terminal_margin=float(M[selected,-1]),selected_minimum_margin=float(M[selected].min()),selected_hit=bool((M[selected]<1).any()),candidate_hits=int((M<1).any(1).sum()),best_available_margin=float(M[:,-1].min()),selection_regret=float(M[selected,-1]-M[:,-1].min()),selected_prediction_error=float(err[selected]),observable_full_block_residual=float(err[selected]) if len(trace)==26 else None,predicted_ngc=float(out['scores'][selected]),realized_ngc=float(realngc[selected]),success=success,cpu_seconds=time.process_time()-t)
  (d/'diagnostics.json').write_text(json.dumps(row,indent=2)+'\n');solves.append(row);print('REPLAN',method,replan,'steps',len(actions),'success',success,'cpu',round(row['cpu_seconds'],2),flush=True)
 states=np.asarray(states);pos,ang,M=native(states,env.goal_state);hits=np.flatnonzero(M<1);assert success==bool(len(hits));row=dict(pair=98,method=method,success=success,steps=len(actions),first_hit_time=int(hits[0]) if len(hits) else None,minimum_margin=float(M.min()),terminal_margin=float(M[-1]),position_error=float(pos[-1]),angle_error=float(ang[-1]),pusher_path_length=float(np.linalg.norm(np.diff(states[:,:2],axis=0),axis=1).sum()),cpu_seconds=time.process_time()-began,solves=solves,deployed_model_scoring_sequences=9001*len(solves),prior_head_inferences=len(solves) if method in ('G','UG','A') else 0,evaluator_candidates=16*len(solves),evaluator_steps=400*len(solves))
 np.savez_compressed(base/'episode.npz',states=states,pixels=frames,actions=actions,goal=env.goal_state,native_margin=M);(base/'episode.json').write_text(json.dumps(row,indent=2)+'\n');results.append(row);(OUT/'cell.json').write_text(json.dumps(results,indent=2)+'\n');env.close();print('EPISODE',method,success,'cpu',round(row['cpu_seconds'],2),flush=True)
