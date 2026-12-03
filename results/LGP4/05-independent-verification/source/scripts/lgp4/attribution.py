"""Post-evaluation finite-pool attribution; no new planning or tuning."""
import json,os
from pathlib import Path
import numpy as np
from methods import metrics
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'results/LGP4';OUT=Path(os.environ['IEC_LGP4_RUN_DIR'])
rows=[]
for f in sorted(BASE.glob('*/cell.json')):
 for ep in json.loads(f.read_text()):
  for q in ep['solves']:
   d=f.parent/ep['method']/f'solve-{q["replan"]}';b=np.load(d/'search.npz');short=np.load(d/'shortlist.npz');diag=np.load(d/'diagnostics.npz');truth=diag['native_margin'][:16,-1];chosen=int(short['best']);realized=diag['realized_ngc'][:16];pred=short['scores'];oracle=int(np.argmin(realized));best_physical=int(np.argmin(truth))
   split=ep['method'] in ('UU','UG')
   row=dict(pair=ep['pair'],method=ep['method'],replan=q['replan'],start_step=q['start_step'],selected_index=chosen,physical_best_index=best_physical,selected_terminal=float(truth[chosen]),best_terminal=float(truth.min()),available_hits=q['candidate_native_hits'],selected_hits=q['selected_minimum_margin']<1,realized_ngc_choice_index=oracle,realized_ngc_choice_terminal=float(truth[oracle]),realized_ngc_choice_hit=bool((diag['native_margin'][oracle]<1).any()),selected_regret=float(truth[chosen]-truth.min()),realized_ngc_regret=float(truth[oracle]-truth.min()),selected_predicted_ngc=float(pred[chosen]),selected_realized_ngc=float(realized[chosen]),physical_best_predicted_ngc=float(pred[best_physical]),physical_best_realized_ngc=float(realized[best_physical]),realized_ngc_native_spearman=metrics(realized,truth,False)['spearman'])
   if split:
    start_min=[min(float(b['scores'][:4500].min()),float(b['mean_scores'][0])),min(float(b['scores'][4500:].min()),float(b['mean_scores'][1]))]
    ids=short['source_indices'];origins=np.array([(-1-int(j)) if j<0 else (0 if j<4500 else 1) for j in ids]);win=q['search']['winning_start'];assert np.isclose(pred[chosen],min(start_min),rtol=1e-5,atol=1e-4)
    row.update(winning_start=win,winning_proposal=q['search']['winning_proposal'],start_min_predicted_ngc=start_min,shortlist_origin_counts=[int(sum(origins==i)) for i in (0,1)],shortlist_hit_origin_counts=[int(sum((origins==i)&(diag['native_margin'][:16]<1).any(1))) for i in (0,1)],final_mean_predicted_ngc=b['mean_scores'].tolist())
   rows.append(row)
summary=dict(queries=rows,matched_initial=[x for x in rows if x['replan']==0],UG_winning_starts={str(i):sum(x.get('winning_start')==i for x in rows if x['method']=='UG') for i in (0,1)},UU_winning_starts={str(i):sum(x.get('winning_start')==i for x in rows if x['method']=='UU') for i in (0,1)},claim='Readout and proposal diagnostics conditional on16 inspected plans; realized NGC oracle is not a physical oracle or actual controller. Winning starts at later visits are policy-dependent; no allocation tuning.')
(OUT/'attribution.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n');print(json.dumps({k:v for k,v in summary.items() if k!='queries'},indent=2))
