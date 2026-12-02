"""Final saved-evidence checks and mechanistic summary; no model execution."""
import json
import os
from pathlib import Path
import numpy as np
import torch

ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_AB2_RUN_DIR']);base=ROOT/'results/AB2'
torch.set_num_threads(1);torch.set_num_interop_threads(1)
a=json.loads((base/'15-matched-evidence-analysis/analysis.json').read_text())
w=json.loads((base/'16-saved-candidate-witnesses/witnesses.json').read_text())['records']
assert len(w)==a['total_solves']==45
checked=0;maximum=0.
for row in w:
    if row['mode']=='B2':continue
    d=ROOT/row['source_solve'];last=np.load(d/'iteration-29.npz');ret=np.load(d/'returned.npz')
    ids=torch.topk(torch.from_numpy(last['scores']),k=30,largest=False).indices
    expected=torch.from_numpy(last['actions'])[ids].mean(dim=0).numpy()
    difference=float(np.abs(expected-ret['actions']).max());maximum=max(maximum,difference)
    assert np.array_equal(expected,ret['actions'])
    checked+=1
summaries={}
for mode in ['B0','B1','B2']:
    rows=[r for r in w if r['mode']==mode]
    summaries[mode]={'solves':len(rows),
        'saved_best_has_smaller_terminal_distance':sum(r['physical_error_reduction_px']>1e-5 for r in rows),
        'saved_best_has_larger_terminal_distance':sum(r['physical_error_reduction_px'] < -1e-5 for r in rows),
        'saved_best_succeeds_returned_never_does':sum(r['rows'][0]['any_step_success'] and not r['rows'][1]['any_step_success'] for r in rows),
        'saved_best_never_succeeds_returned_does':sum(not r['rows'][0]['any_step_success'] and r['rows'][1]['any_step_success'] for r in rows),
        'note':'Per-solve diagnostic replays at different visited states; not independent replications or counterfactual closed-loop success rates.'}
    summaries[mode]['initial_only']={'cells':10,'best_any_success':sum(r['rows'][0]['any_step_success'] for r in rows if r['replan']==0),
                                     'returned_any_success':sum(r['rows'][1]['any_step_success'] for r in rows if r['replan']==0)}
matched=[]
for c in a['cell_metrics']:
    r=c['common_rows'][8]
    matched.append({'pair':c['pair'],'seed':c['planner_seed'],'B0_same_plan_raw_error':r['raw_latent_error'],
                    'B0_same_plan_effective_error':r['effective_latent_error']})
nonvacuous=[]
for c in a['cell_metrics']:
    for mode,m in c['methods'].items():
        if m['common_calibrated']['nonvacuous_vs_pool_range']:
            nonvacuous.append({'pair':c['pair'],'seed':c['planner_seed'],'method':mode,**m['common_calibrated']})
result={'all_checks_passed':True,'unchanged_CEM_returned_means_checked':checked,'mean_reconstruction_max_error':maximum,
        'witness_summary':summaries,'same_action_correction':matched,
        'mean_same_B0_plan_raw_error':float(np.mean([r['B0_same_plan_raw_error'] for r in matched])),
        'mean_same_B0_plan_effective_error':float(np.mean([r['B0_same_plan_effective_error'] for r in matched])),
        'calibrated_nonvacuous_cases':nonvacuous,
        'selected_witnesses':[r for r in w if (r['pair'],r['planner_seed'],r['mode'],r['replan']) in [(0,42,'B1',0),(3,42,'B2',1),(3,43,'B2',1),(0,43,'B2',1)]],
        'development_common_rows':a['cell_metrics'][0]['common_rows'],
        'all_candidate_actions_and_costs_preserved':45*9000}
(OUT/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['same_action_correction','development_common_rows','selected_witnesses','calibrated_nonvacuous_cases']},indent=2))
