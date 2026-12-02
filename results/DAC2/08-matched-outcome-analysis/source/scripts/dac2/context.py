"""Reserved initial calibration/evaluation contexts; no new headroom gate."""
import argparse,hashlib,json,os,time
from pathlib import Path
import numpy as np
from pusht_runtime import *
from calibration import feature_map
from diagnostics import native,pool
p=argparse.ArgumentParser();p.add_argument('--stage',choices=['calibration','evaluation'],required=True);a=p.parse_args()
OUT=Path(os.environ['IEC_DAC2_RUN_DIR']);model=load_model();ngc=load_graph();rows=[]
artifact=None
if a.stage=='evaluation':
    fr=json.loads((ROOT/'research/DAC2/FITTED_ARTIFACT_FREEZE.json').read_text());path=ROOT/fr['artifact'];assert hashlib.sha256(path.read_bytes()).hexdigest()==fr['sha256'];artifact=dict(np.load(path))
for ctx in json.loads((ROOT/'research/DAC1/SPLIT.json').read_text()):
    if ctx['split']!=a.stage:continue
    began=time.process_time();d=np.load(INPUT/f'pair-{ctx["pair_id"]}.npz');env=new_env(d['state'][0],d['state'][1]);image=env.render();goal_image=d['pixels'][1]
    cost=Cost(model,ngc);solver=solver_for(cost);directory=OUT/f'pair-{ctx["pair_id"]}'
    plans,pred,scores,best,search_report=search(cost,solver,info_for([image],[],goal_image),directory)
    features=feature_map(pred,encode(model,[goal_image])[0],encode(model,[image])[0],plans,scores)
    # Deployment choices are fixed before any evaluator-only replay.
    if artifact is not None:
        from calibration import select
        chosen,_=select(artifact,features,scores);chosen['NGC-best']=best
        (directory/'selection-before-replay.json').write_text(json.dumps(chosen,indent=2)+'\n')
    real,g,states,flags=replay(model,env,plans,goal_image,directory);actual=ngc_scores(ngc,real,g);phys=physical(states[:,-1],env.goal_state);pos,angle,M=native(states,env.goal_state);assert np.array_equal(M[:,1:]<1,flags)
    np.savez_compressed(directory/'labels.npz',features=features,predicted_scores=scores,actual_scores=actual,physical=phys,native_margin=M)
    row=dict(pair=ctx['pair_id'],source_episode=ctx['episode_id'],stage=a.stage,best_index=best,search=search_report,cpu_seconds=time.process_time()-began)
    if artifact is not None:
        report,arrays=pool(artifact,features,scores,best,actual,pred,real,states,flags,env.goal_state,phys)
        np.savez_compressed(directory/'diagnostics.npz',**arrays);(directory/'diagnostics.json').write_text(json.dumps(report,indent=2)+'\n')
    (directory/'context.json').write_text(json.dumps(row,indent=2)+'\n');rows.append(row);env.close();print('CONTEXT',json.dumps(row),flush=True)
(OUT/'contexts.json').write_text(json.dumps(rows,indent=2)+'\n')
