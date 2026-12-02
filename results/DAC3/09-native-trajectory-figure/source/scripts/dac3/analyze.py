"""Descriptive matched native-goal outcomes; source episodes remain the units."""
import hashlib,json,os,time
from pathlib import Path
import numpy as np
from native_calibration import METHODS,select
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'results/DAC3';OUT=Path(os.environ['IEC_DAC3_RUN_DIR'])
episodes=[];visits=[];unique={}
for p in sorted(BASE.glob('*/cell.json')):
    for e in json.loads(p.read_text()):
        episodes.append(dict(**{k:v for k,v in e.items() if k!='solves'},path=str((p.parent/e['method']).relative_to(ROOT)),actual_new_planner_cpu=sum(s['search']['cpu_seconds'] for s in e['solves'] if 'reused_from' not in s['search']),standalone_logical_planner_cpu=sum(s['search']['cpu_seconds'] for s in e['solves'])))
        for s in e['solves']:
            d=p.parent/e['method']/f'solve-{s["replan"]}';short=np.load(d/'shortlist.npz');arr=np.load(d/'diagnostics.npz')
            key=(e['pair'],s['search']['input_sha256'],hashlib.sha256(short['plans'].tobytes()+arr['features'].tobytes()).hexdigest())
            q=dict(pair=e['pair'],controller=e['method'],replan=s['replan'],path=str(d.relative_to(ROOT)),summary=s,relative_nominal=int(np.argmin(arr['relative'])),relative_robust=int(np.argmin(arr['regret_bound'])))
            visits.append(q);unique.setdefault(key,q)
assert {(e['pair'],e['method']) for e in episodes}=={(p,m) for p in (19,20) for m in METHODS}
pools=list(unique.values())
def avg(values):
    good=[float(v) for v in values if v is not None and np.isfinite(v)]
    return float(np.mean(good)) if good else None
def aggregate(qs):
    return dict(pools=len(qs),constant_native_pools=sum(q['summary']['native_cost_span']<=1e-12 for q in qs),point_covered=sum(q['summary']['coverage']['point_context'] for q in qs),relative_covered=sum(q['summary']['coverage']['relative_context'] for q in qs),native_candidate_pools=sum(q['summary']['any_native_candidate'] for q in qs),mean_point_native_rmse=avg([q['summary']['point_native_rmse'] for q in qs]),mean_relative_pair_rmse=avg([q['summary']['relative_pair_rmse'] for q in qs]),mean_pair_radius=avg([q['summary']['mean_pair_radius'] for q in qs]),mean_native_cost_span=avg([q['summary']['native_cost_span'] for q in qs]),robust_vs_nominal_changes=sum(q['relative_nominal']!=q['relative_robust'] for q in qs),oracle_ngc_vs_native_changes=sum(q['summary']['oracle']['realized-ngc']['index']!=q['summary']['oracle']['native-terminal-margin']['index'] for q in qs),mean_ngc_oracle_terminal_margin=avg([q['summary']['oracle']['realized-ngc']['terminal_margin'] for q in qs]),mean_native_oracle_terminal_margin=avg([q['summary']['oracle']['native-terminal-margin']['terminal_margin'] for q in qs]))
matched=[]
for pair in (19,20):
    qs=[q for q in pools if q['pair']==pair]
    for method in METHODS:
        r=[q['summary']['methods'][method] for q in qs]
        matched.append(dict(pair=pair,method=method,pools=len(r),physical_regret=avg([x['physical_candidate_regret'] for x in r]),terminal_margin=avg([x['terminal_margin'] for x in r]),mean_sign_accuracy=avg([x['mean_score_sign_accuracy'] for x in r]),decision_sign_accuracy=avg([x['decision_score_sign_accuracy'] for x in r]),spearman=avg([x['spearman'] for x in r]),elite_mean_regret=avg([x['elite_mean_top3_regret'] for x in r]),best_elite_regret=avg([x['best_top3_regret'] for x in r]),prediction_error=avg([x['prediction_error'] for x in r]),mean_bound=avg([x['regret_bound'] for x in r]),bound_covered=sum(x['bound_covers'] for x in r),bound_sharper_than_observed_span=sum(x['bound_less_than_observed_span'] for x in r),selected_row_covered=sum(x['relative_selected_row_covered'] for x in r),point_selected_covered=sum(x['point_selected_covered'] for x in r),query_hits=sum(x['any_native_hit'] for x in r),changes_from_ngc=sum(q['summary']['methods'][method]['index']!=q['summary']['methods']['NGC-best']['index'] for q in qs),early_sample_choices=sum(0<=q['summary']['search']['source_indices'][q['summary']['methods'][method]['index']]<300 for q in qs)))
own=[]
for e in episodes:
    qs=[q for q in visits if q['pair']==e['pair'] and q['controller']==e['method']]
    own.append(dict(pair=e['pair'],method=e['method'],**aggregate(qs),entire_episode_point_covered=all(q['summary']['coverage']['point_context'] for q in qs),entire_episode_relative_covered=all(q['summary']['coverage']['relative_context'] for q in qs),missed_available_query_hits=sum(q['summary']['any_native_candidate'] and not q['summary']['methods'][e['method']]['any_native_hit'] for q in qs),mean_selected_physical_regret=avg([q['summary']['methods'][e['method']]['physical_candidate_regret'] for q in qs])))
fit=json.loads((BASE/'01-grouped-native-fit/fit.json').read_text());dev={m:{metric:avg([v['methods'][m][metric] for v in fit['validation']]) for metric in ('selected_regret','sign_accuracy','spearman')} for m in ('NGC','pointwise','relative')}
a=dict(np.load(BASE/'01-grouped-native-fit/calibrators.npz'));d=np.load(ROOT/pools[0]['path']/'diagnostics.npz');began=time.process_time()
for _ in range(100):select(a,d['features'],d['features'][:,0])
profile=(time.process_time()-began)/100
summary=dict(episodes=episodes,visits=len(visits),distinct_pools=len(pools),by_source_episode={str(p):aggregate([q for q in pools if q['pair']==p]) for p in (19,20)},initial=aggregate([q for q in pools if q['replan']==0]),later=aggregate([q for q in pools if q['replan']>0]),matched_pools=matched,own_policy_diagnostics=own,episode_equal_validation_means=dev,all_four_selectors_cpu_per_call=profile,claim='Two new local source episodes; dependent pool/candidate diagnostics; not checkpoint-training holdouts or population guarantees.')
(OUT/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n');(OUT/'queries.json').write_text(json.dumps(pools,indent=2,allow_nan=False)+'\n')
def fmt(value):return 'n/a' if value is None else f'{value:.3f}'
lines=['# DAC3 measured outcomes','','Native success by200 actions is primary. M=max(p/20,a/(π/9)); terminal/minimum M and candidate/episode outcomes remain distinct. Two source episodes, one planner seed; queries are dependent.','','## Actual closed-loop controllers','','| Pair | Method | Success | First hit | Steps | Terminal M | Minimum M | Position px | Angle rad | CPU s |','|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|']
for e in episodes:lines.append(f'| {e["pair"]} | {e["method"]} | {int(e["success"])} | {e["first_hit_time"]} | {e["steps"]} | {e["terminal_margin"]:.3f} | {e["minimum_margin"]:.3f} | {e["native_joint_position_error"]:.3f} | {e["angular_error_rad"]:.3f} | {e["cpu_seconds"]:.3f} |')
lines+=['','The episode clocks include diagnostic replay/recording and exclude the shared initial search. The ledger charges initial searches once and includes model imports; standalone logical/new scoring counts remain in every episode.','','## Matched physical decisions on distinct common pools','','| Pair | Method | Pools | Mean physical regret | Mean terminal M | Mean-score sign accuracy | Decision-score sign accuracy | Elite mean regret | Query hits |','|---:|---|---:|---:|---:|---:|---:|---:|---:|']
for r in matched:lines.append(f'| {r["pair"]} | {r["method"]} | {r["pools"]} | {r["physical_regret"]:.3f} | {r["terminal_margin"]:.3f} | {fmt(r["mean_sign_accuracy"])} | {fmt(r["decision_sign_accuracy"])} | {r["elite_mean_regret"]:.3f} | {r["query_hits"]} |')
lines+=['','Physical candidate regret is terminal M minus the minimum terminal M in that exact shortlist. Elite-mean regret is normalized by its native cost range. Query hits concern25-step candidate traces, not independently deployed episodes. NGC is compared by rank and physical outcomes, never by unscaled NGC-versus-M RMSE.','','## Empirical coverage and sharpness','','| Pair | Pools | Point coverage | Pair coverage | Point M RMSE | Relative difference RMSE | Mean radius | Mean physical cost span |','|---:|---:|---:|---:|---:|---:|---:|---:|']
for p,r in summary['by_source_episode'].items():lines.append(f'| {p} | {r["pools"]} | {r["point_covered"]}/{r["pools"]} | {r["relative_covered"]}/{r["pools"]} | {r["mean_point_native_rmse"]:.3f} | {r["mean_relative_pair_rmse"]:.3f} | {r["mean_pair_radius"]:.3f} | {r["mean_native_cost_span"]:.3f} |')
lines+=['','These are descriptive pool fractions; whole-episode and selected-row indicators are separately preserved in summary.json. No certified90% closed-loop coverage. Full native trajectories, latent errors, physical proxy/path diagnostics, bounds, oracles and source indices remain in raw records.','',f'Full summary: `{OUT.relative_to(ROOT)}/summary.json`.']
(ROOT/'research/DAC3/RESULTS.md').write_text('\n'.join(lines)+'\n');print(json.dumps(summary,indent=2,allow_nan=False))
