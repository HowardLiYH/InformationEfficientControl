"""Frozen new initial evaluation pools; never a fitting/headroom gate."""
import hashlib,json,os,time
from pathlib import Path
import numpy as np
from pusht_runtime import *
from calibration import feature_map
from native_calibration import select
from native_diagnostics import pool
OUT=Path(os.environ['IEC_DAC3_RUN_DIR']);model=load_model();ngc=load_graph();rows=[]
freeze=json.loads((ROOT/'research/DAC3/FITTED_ARTIFACT_FREEZE.json').read_text());path=ROOT/freeze['artifact'];assert hashlib.sha256(path.read_bytes()).hexdigest()==freeze['sha256'];artifact=dict(np.load(path))
input_dir=next(p.parent for p in (ROOT/'results/DAC3').glob('*/inputs.json'))
for ctx in json.loads((ROOT/'research/DAC3/SPLIT.json').read_text())['new_evaluation']:
    began=time.process_time();data=np.load(input_dir/f'pair-{ctx["pair_id"]}.npz');env=new_env(data['state'][0],data['state'][1]);current=env.render();goal=data['pixels'][1]
    cost=Cost(model,ngc);solver=solver_for(cost);directory=OUT/f'pair-{ctx["pair_id"]}'
    plans,pred,ngc_pred,best,search_report=search(cost,solver,info_for([current],[],goal),directory)
    features=feature_map(pred,encode(model,[goal])[0],encode(model,[current])[0],plans,ngc_pred)
    chosen,_=select(artifact,features,ngc_pred,best);(directory/'selection-before-replay.json').write_text(json.dumps(chosen,indent=2)+'\n')
    real,g,states,flags=replay(model,env,plans,goal,directory);actual=ngc_scores(ngc,real,g);phys=physical(states[:,-1],env.goal_state)
    report,arrays=pool(artifact,features,ngc_pred,best,actual,pred,real,states,flags,env.goal_state,phys)
    np.savez_compressed(directory/'diagnostics.npz',**arrays)
    (directory/'diagnostics.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    row=dict(pair=ctx['pair_id'],source_episode=ctx['episode_id'],stage='evaluation',search=search_report,cpu_seconds=time.process_time()-began)
    (directory/'context.json').write_text(json.dumps(row,indent=2)+'\n');rows.append(row);env.close();print('CONTEXT',json.dumps(row),flush=True)
(OUT/'contexts.json').write_text(json.dumps(rows,indent=2)+'\n')
