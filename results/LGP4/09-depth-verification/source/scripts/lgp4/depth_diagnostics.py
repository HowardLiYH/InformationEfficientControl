"""Fixed evaluator-only depth/proposal diagnostics; no new search or deployment."""
import json,os
from pathlib import Path
import numpy as np
from pusht_runtime import ROOT,load_model,load_graph,new_env,replay,ngc_scores,commands
from diagnostics import native
OUT=Path(os.environ['IEC_LGP4_RUN_DIR']);model=load_model();ngc=load_graph();rows=[];contexts=[]
for pair in (96,97,94,95):
 phase='LGP4' if pair in (96,97) else 'LGP3'
 cell=next(p.parent for p in (ROOT/f'results/{phase}').glob('*/cell.json') if json.loads(p.read_text())[0]['pair']==pair)
 inputs=next(p.parent for p in (ROOT/f'results/{phase}').glob('*/inputs.json'));data=np.load(inputs/f'pair-{pair}.npz');env=new_env(data['state'][0],data['state'][1]);plans=[];labels=[];sc=[];features=[]
 for method,old in [('U','P0'),('G','P1')]:
  mode=method if phase=='LGP4' else old;d=cell/mode/'solve-0';b=np.load(d/'search.npz');pr=np.load(d/'prior.npz')
  flat=b['actions'].reshape(-1,5,10);scores=b['scores'].ravel()
  for depth in (15,30):
   mean=b['actions'][15,0] if depth==15 else b['mean'];ms=float(b['scores'][15,0]) if depth==15 else float(b['mean_score']);n=depth*300;j=int(np.argmin(scores[:n]));plan=mean if ms<=scores[j] else flat[j];pred=min(ms,float(scores[j]));plans.append(plan);labels.append(f'{method}-depth{depth}');sc.append(pred);features.append(dict(prior_command_rms=float(np.sqrt(np.mean((commands(plan)-commands(pr['mean']))**2))),predicted_ngc=pred,previous5_best_ngc=float(min(scores[:max(1,depth-5)*300].min(),b['scores'][max(1,depth-5),0])),predicted_gain_last5=float(min(scores[:max(1,depth-5)*300].min(),b['scores'][max(1,depth-5),0])-pred),depth=depth,proposal=method,seed=42,source=str(d.relative_to(ROOT))))
 if phase=='LGP4':
  for mode in ('UU','UG'):
   d=cell/mode/'solve-0';b=np.load(d/'search.npz');pr=np.load(d/'prior.npz')
   for start in (0,1):
    lo,hi=(0,4500) if start==0 else (4500,8999);j=int(np.argmin(b['scores'][lo:hi]))+lo;ms=float(b['mean_scores'][start]);plan=b['means'][start] if ms<=b['scores'][j] else b['actions'][j];pred=min(ms,float(b['scores'][j]));plans.append(plan);labels.append(f'{mode}-start{start}');sc.append(pred);features.append(dict(prior_command_rms=float(np.sqrt(np.mean((commands(plan)-commands(pr['mean']))**2))),predicted_ngc=pred,depth=15,proposal='G' if mode=='UG' and start==1 else 'U',seed=42+start,source=str(d.relative_to(ROOT))))
 d=OUT/f'pair-{pair}';d.mkdir();(d/'selected-records-before-replay.json').write_text(json.dumps(dict(labels=labels,predicted=sc,deployable_features=features),indent=2)+'\n')
 actual,g,traces,flags=replay(model,env,np.asarray(plans),data['pixels'][1],d);pos,ang,M=native(traces,env.goal_state);assert np.array_equal(M[:,1:]<1,flags);real=ngc_scores(ngc,actual,g)
 np.savez_compressed(d/'diagnostics.npz',native_margin=M,position=pos,angle=ang,realized_ngc=real,predicted_ngc=sc,plans=plans)
 own=[]
 for i,label in enumerate(labels):
  row=dict(pair=pair,evidence='newly inspected prospective-case diagnostic' if phase=='LGP4' else 'previously inspected development',label=label,terminal=float(M[i,-1]),minimum=float(M[i].min()),native_hit=bool((M[i]<1).any()),realized_ngc=float(real[i]),**features[i]);rows.append(row);own.append(row)
 contexts.append(dict(pair=pair,rows=own));env.close()
 for row in own:print(json.dumps(row),flush=True)
report=dict(rows=rows,contexts=contexts,total_physical_replays=len(rows),total_forward_physical_steps=25*len(rows),new_predicted_model_scoring_sequences=0,actual_outcome_encodings=len(rows),goal_encodings=4,new_controller_episodes=0,new_searches=0,claim='Fixed diagnostic after selection;15-depth candidate includes already scored next-iteration mean. Individual candidates, not executed policies or complete coverage. No outcome-guided tuning or signal fitting.')
(OUT/'depth-diagnostics.json').write_text(json.dumps(report,indent=2)+'\n')
