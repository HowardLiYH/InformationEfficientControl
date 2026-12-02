"""Old-input source-CEM equivalence and retained-score reference audit."""
import json,os
from pathlib import Path
import numpy as np
from pusht_runtime import ROOT,load_model,load_graph,new_env,encode,solver_for,info_for,commands
from planning import PlanningCost,search
from methods import unpack,score
OUT=Path(os.environ['IEC_LGP1_RUN_DIR'])
with np.load(ROOT/'results/LGP1/02-grouped-head-fitting/heads.npz') as q:heads={m:unpack(dict(q),m) for m in ('SE','SPO')}
d=np.load(ROOT/'results/DAC3/02-prospective-source-inputs/pair-19.npz');model=load_model();ngc=load_graph();env=new_env(d['state'][0],d['state'][1]);frame=env.render();goal=d['pixels'][1]
cost=PlanningCost(model,ngc,heads,'NGC');cost.prepare(encode(model,[goal])[0],encode(model,[frame])[0]);solver=solver_for(cost)
plans,pred,ngcs,f,best,report=search(cost,solver,info_for([frame],[],goal),OUT/'old-pair19')
old=ROOT/'results/DAC3/04-new-initial-evaluation-pools/pair-19'
with np.load(old/'search.npz') as a,np.load(OUT/'old-pair19/search.npz') as b:
    equal={key:bool(np.array_equal(a[key],b[key])) for key in ('actions','scores','mean','mean_score','rng_state')};assert all(equal.values()),equal
with np.load(old/'shortlist.npz') as a:assert np.array_equal(plans,a['plans']) and np.array_equal(pred,a['predicted']) and best==int(a['best'])
diffs={}
for name,h in heads.items():
    ref=np.array([float(h['target_mean'])+float(h['target_scale'])*(sum((row-h['mean'])/h['scale']*h['theta'])+float(h['intercept'])) for row in f])
    diffs[name]=float(abs(ref-score(h,f)).max());assert diffs[name]<1e-10
record=dict(all_checks_passed=True,old_context_only=True,source_cem_exact=equal,shortlist_predictions_and_best_exact=True,head_reference_max_errors=diffs,model_scoring_sequences=9001,new_evaluation_accessed=False)
(OUT/'audit.json').write_text(json.dumps(record,indent=2)+'\n');env.close();print(json.dumps(record,indent=2))
