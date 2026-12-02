"""Final saved-data checks and compact scientific summary, no new episodes."""
import json,os
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_AB4_RUN_DIR'])
a=json.loads((ROOT/'results/AB4/12-saved-evidence-attribution/analysis.json').read_text())
checked=0
for e in a['episodes']:
    base=(ROOT/e['source']).parent
    for sd in sorted(base.glob('solve-*')):
        m=np.load(sd/'returned.npz');sel=np.load(sd/'selected.npz');scores=[float(m['predicted_score'])];plans=[m['actions']]
        for it in range(30):
            d=np.load(sd/f'iteration-{it:02d}.npz');scores.extend(d['scores'].tolist());plans.extend(d['actions'])
        i=int(np.argmin(scores));assert np.array_equal(plans[i],sel['actions']) and scores[i]==float(sel['recorded_score']);checked+=1
assert checked==23
initial=[]
for pair in (0,2,3,4):
    paths=[(ROOT/next(e['source'] for e in a['episodes'] if e['pair']==pair and e['method']==m)).parent/'solve-0/iteration-00.npz' for m in ('B1-best','NGC-B1-best')]
    assert np.array_equal(np.load(paths[0])['actions'],np.load(paths[1])['actions']);initial.append(pair)
assert all(r['audit_within_tolerance'] for r in a['solves'])
ab3=json.loads((ROOT/'results/AB4/02-independent-ab3-audit/audit.json').read_text())
hist=json.loads((ROOT/'results/AB4/14-tie-history-reference-fixed/checks.json').read_text())
assert all(t['passed'] for t in hist['ties'])
fidelity=json.loads((ROOT/'results/AB4/03-prospective-inputs/fidelity.json').read_text());assert fidelity['checks_passed']
result=dict(all_checks_passed=True,all_23_flat_argmins_exact=True,four_initial_population_matches=initial,native_first_hit_and_deployed_prefix_checks='8 episodes /23 solves verified in analysis',source_fidelity=fidelity,maximum_selected_requery_score_difference=max(r['audit_difference'] for r in a['solves']),all_selected_requeries_within_existing_absolute_plus_relative_tolerance=True,unique_proposed_range=[min(r['unique_proposed_sequences'] for r in a['solves']),max(r['unique_proposed_sequences'] for r in a['solves'])],unique_effective_range=[min(r['unique_effective_sequences'] for r in a['solves']),max(r['unique_effective_sequences'] for r in a['solves'])],ab3_audited_primitive_steps=sum(r['steps'] for r in ab3['records']),ab3_audited_solves=sum(len(r['solves']) for r in ab3['records']),ab3_ngc_float64_max_difference=max(v['max_abs_difference'] for r in ab3['records'] for s in r['solves'] for v in s['ngc']),ngc_selected_geometry=[r for r in a['geometry'] if r['method']=='NGC-B1-best' and r['candidate']==4],counts=a['counts'],history_gate_failed_ngc_pairs=a['history_gate_failed_ngc_pairs'])
assert result['history_gate_failed_ngc_pairs']==[]
(OUT/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='ngc_selected_geometry'},indent=2))
