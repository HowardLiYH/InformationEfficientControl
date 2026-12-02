"""Actual frozen-model score bridge; independent fitted-head arithmetic."""
import hashlib,json,os
from pathlib import Path
import numpy as np
import torch
from pusht_runtime import ROOT,load_model,load_graph,new_env,encode,info_for,expand
from planning import PlanningCost
from methods import unpack
OUT=Path(os.environ['IEC_LGP1_RUN_DIR']);fit_dir=ROOT/'results/LGP1/02-grouped-head-fitting'
with np.load(fit_dir/'heads.npz') as q:heads={m:unpack(dict(q),m) for m in ('SE','SPO')}
d=np.load(ROOT/'results/DAC3/02-prospective-source-inputs/pair-19.npz');model=load_model();ngc=load_graph();env=new_env(d['state'][0],d['state'][1]);frame=env.render();goal=d['pixels'][1]
with np.load(ROOT/'results/LGP1/03-old-context-runtime-audit/old-pair19/shortlist.npz') as q:plans=q['plans'];features=q['features'];pred=q['predicted']
checks={}
with torch.inference_mode():
    for name,h in heads.items():
        cost=PlanningCost(model,ngc,heads,name);cost.prepare(encode(model,[goal])[0],encode(model,[frame])[0])
        returned=cost.get_cost(expand(info_for([frame],[],goal),16),torch.from_numpy(plans[None])).numpy()[0]
        ref=np.array([float(h['target_mean'])+float(h['target_scale'])*(sum((row-h['mean'])/h['scale']*h['theta'])+float(h['intercept'])) for row in cost.last_record[4]])
        # Batch-size arithmetic may vary slightly; independently calculate the returned head value.
        delta=float(abs(returned-ref).max());assert delta<1e-10
        checks[name]=dict(max_reference_score_error=delta,max_batch_feature_difference=float(abs(features-cost.last_record[4]).max()),model_candidates=16,finite=bool(np.isfinite(returned).all()))
        assert checks[name]['finite']
        # Fixed affine map is invariant to partitioning a candidate bank.
        from methods import score
        assert np.allclose(score(h,features),np.r_[score(h,features[:7]),score(h,features[7:])],atol=1e-12)
(OUT/'fitted-heads.json').write_text(json.dumps({m:{k:np.asarray(v).tolist() for k,v in h.items()} for m,h in heads.items()},indent=2)+'\n')
(OUT/'audit.json').write_text(json.dumps(dict(all_checks_passed=True,old_context_only=True,score_bridge_checks=checks,partition_invariant_scores=True,physical_outcomes_accessed=False),indent=2)+'\n');env.close();print(json.dumps(checks,indent=2))
