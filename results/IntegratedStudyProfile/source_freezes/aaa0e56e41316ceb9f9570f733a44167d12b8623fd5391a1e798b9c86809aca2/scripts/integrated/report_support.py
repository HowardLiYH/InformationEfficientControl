"""Small final descriptive aggregation, charged to the profiling ledger."""
import json,os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'results/IntegratedStudyProfile';OUT=Path(os.environ['IEC_PROFILE_RUN_DIR'])
s=json.loads(next(BASE.glob('*/summary.json')).read_text())
d=json.loads(next(BASE.glob('*/diagnostics.json')).read_text())
groups={}
for r in d['physical_candidate_pools']:
    arm='E' if 'privileged-E/' in r['path'] else 'J'
    g=groups.setdefault(arm,dict(pools=0,candidate_views=0,native_hit_views=0,selected_native_hits=0,predicted_realized_discordant=0,predicted_realized_nontied=0,predicted_native_discordant=0,predicted_native_nontied=0))
    g['pools']+=1;g['candidate_views']+=r['candidate_count'];g['native_hit_views']+=r['available_native_hits'];g['selected_native_hits']+=r['selection'][arm]['native_hit']
    g['predicted_realized_discordant']+=r['predicted_vs_realized_ngc']['discordant'];g['predicted_realized_nontied']+=r['predicted_vs_realized_ngc']['nontied']
    g['predicted_native_discordant']+=r['predicted_ngc_vs_native_margin']['discordant'];g['predicted_native_nontied']+=r['predicted_ngc_vs_native_margin']['nontied']
initial=[r for r in d['physical_candidate_pools'] if '/q00/' in r['path']]
assert len(initial)==2
for key in ('selection','available_native_hits','predicted_vs_realized_ngc','predicted_ngc_vs_native_margin'):
    assert initial[0][key]==initial[1][key]
out=dict(groups=groups,initial_pool=initial[0],initial_pool_counts_twice_in_group_summaries=True,
    qualification='Recorded candidate views and pairwise ranks are dependent diagnostics, not independent source replications; inspected availability is not global search availability.',
    horizon_rates=[r for r in s['searches'] if 'horizon-profile' in r['path']],
    ordinary_episodes=[r for r in s['episodes'] if not r['fixed_prefix_actions']],
    all_39_native_successes=sum(r['native_success'] for r in s['episodes']),
    historical_files_preserved=json.loads(next(BASE.glob('*independent-audit/audit.json')).read_text())['historical_scientific_modifications']==[])
(OUT/'report-support.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(groups=groups,initial_pool=initial[0],all_39_native_successes=out['all_39_native_successes'])),flush=True)
