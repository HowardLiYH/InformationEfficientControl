"""Descriptive fitted-controller evaluation; source episodes are the comparison units."""
import hashlib,json,os,time
from pathlib import Path
import numpy as np
from calibration import scores_and_scales,select
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'results/DAC2';OUT=Path(os.environ['IEC_DAC2_RUN_DIR']);METHODS=('NGC-best','pointwise','pointwise-upper','relative-regret')
fr=json.loads((ROOT/'research/DAC2/FITTED_ARTIFACT_FREEZE.json').read_text());artifact=dict(np.load(ROOT/fr['artifact']));episodes=[];queries=[]
for path in sorted(BASE.glob('*/cell.json')):
    for r in json.loads(path.read_text()):
        row={k:v for k,v in r.items() if k!='solves'};row['path']=str((path.parent/r['method']).relative_to(ROOT));row['actual_new_planner_cpu']=sum(z['search']['cpu_seconds'] for z in r['solves'] if 'reused_from' not in z['search']);row['standalone_logical_planner_cpu']=sum(z['search']['cpu_seconds'] for z in r['solves']);episodes.append(row)
        if r['method']=='L2-best':continue
        for solve in r['solves']:
            d=path.parent/r['method']/f'solve-{solve["replan"]}';short_hash=hashlib.sha256((d/'shortlist.npz').read_bytes()).hexdigest();key=(r['pair'],solve['search']['input_sha256'],short_hash)
            arrays=np.load(d/'diagnostics.npz');chosen=solve['methods'][r['method']];ngc=solve['methods']['NGC-best'];oracle=solve['oracle']['realized-ngc'];native=solve['oracle']['native-minimum-margin']
            queries.append(dict(pair=r['pair'],controller=r['method'],replan=solve['replan'],key=key,path=str(d.relative_to(ROOT)),summary=solve,actual_selected=chosen,relative_nominal_index=int(np.argmin(arrays['relative'])),relative_regret_index=solve['methods']['relative-regret']['index'],selection_misses_available_hit=bool(solve['any_native_candidate'] and not chosen['any_native_hit']),oracle_ngc_misses_available_hit=bool(solve['any_native_candidate'] and not oracle['any_native_hit']),oracle_ngc_terminal_margin=oracle['terminal_margin'],oracle_native_terminal_margin=solve['oracle']['native-terminal-margin']['terminal_margin'],realized_cost_span=float(np.ptp(arrays['realized_ngc'])),selected_regret_bound_beats_realized_span=bool(chosen['regret_bound']<np.ptp(arrays['realized_ngc']))))
assert {(r['pair'],r['method']) for r in episodes if r['method'] in METHODS}=={(p,m) for p in (17,18) for m in METHODS}
unique={}
for q in queries:unique.setdefault(tuple(q['key']),q)
unique=list(unique.values());initial=[]
for p in sorted(BASE.glob('*/pair-*/context.json')):
    c=json.loads(p.read_text())
    if c['stage']=='evaluation':initial.append(dict(pair=c['pair'],**json.loads((p.parent/'diagnostics.json').read_text())))

def aggregate(qs):
    n=len(qs)
    if not n:return dict(contexts=0)
    reports=[q['summary'] for q in qs];cv=[r['coverage'] for r in reports]
    return dict(contexts=n,point_context_covered=sum(c['point_context'] for c in cv),relative_context_covered=sum(c['relative_context'] for c in cv),contexts_with_any_native_candidate=sum(r['any_native_candidate'] for r in reports),realized_ngc_misses_available_hit=sum(q['oracle_ngc_misses_available_hit'] for q in qs),mean_raw_point_rmse=float(np.mean([r['predicted_to_actual_rmse'] for r in reports])),mean_pointwise_rmse=float(np.mean([r['pointwise_to_actual_rmse'] for r in reports])),mean_raw_pair_rmse=float(np.mean([r['raw_pair_difference_rmse'] for r in reports])),mean_relative_pair_rmse=float(np.mean([r['relative_pair_difference_rmse'] for r in reports])),mean_pair_radius=float(np.mean([r['mean_pair_radius'] for r in reports])),mean_point_radius=float(np.mean([r['mean_point_radius'] for r in reports])),relative_robust_vs_nominal_changes=sum(q['relative_regret_index']!=q['relative_nominal_index'] for q in qs),mean_realized_cost_span=float(np.mean([q['realized_cost_span'] for q in qs])),realized_ngc_vs_native_terminal_choice_changes=sum(r['oracle']['realized-ngc']['index']!=r['oracle']['native-terminal-margin']['index'] for r in reports),mean_realized_ngc_terminal_margin=float(np.mean([q['oracle_ngc_terminal_margin'] for q in qs])),mean_native_oracle_terminal_margin=float(np.mean([q['oracle_native_terminal_margin'] for q in qs])))
by_pair={str(p):aggregate([q for q in unique if q['pair']==p]) for p in (17,18)}
by_controller={m:dict(aggregate([q for q in queries if q['controller']==m]),selection_misses_available_hit=sum(q['selection_misses_available_hit'] for q in queries if q['controller']==m)) for m in METHODS}
matched=[]
for q in unique:
    r=q['summary'];base=r['methods']['NGC-best']
    for m in METHODS:
        z=r['methods'][m];matched.append(dict(pair=q['pair'],replan=q['replan'],controller_context=q['controller'],method=m,selected_index=z['index'],source_cem_index=r['search']['source_indices'][z['index']],changed_from_ngc=z['index']!=base['index'],**{k:z[k] for k in ('terminal_margin','minimum_margin','any_native_hit','latent_regret','candidate_mean_score_sign_accuracy','decision_score_sign_accuracy','elite_mean_top3_regret','best_top3_regret','point_selected_coverage','pair_selected_row_coverage','latent_regret_bound_covers','prediction_error','regret_bound')}))
matched_by_pair_method=[]
for p in (17,18):
    for m in METHODS:
        rs=[r for r in matched if r['pair']==p and r['method']==m]
        matched_by_pair_method.append(dict(pair=p,method=m,contexts=len(rs),changes=sum(r['changed_from_ngc'] for r in rs),first_iteration_choices=sum(0<=r['source_cem_index']<300 for r in rs),final_mean_choices=sum(r['source_cem_index']==-1 for r in rs),native_query_hits=sum(r['any_native_hit'] for r in rs),mean_terminal_margin=float(np.mean([r['terminal_margin'] for r in rs])),mean_latent_regret=float(np.mean([r['latent_regret'] for r in rs])),mean_pair_accuracy=float(np.mean([r['candidate_mean_score_sign_accuracy'] for r in rs if r['candidate_mean_score_sign_accuracy'] is not None])),mean_elite_regret=float(np.mean([r['elite_mean_top3_regret'] for r in rs])),selected_row_covered=sum(r['pair_selected_row_coverage'] for r in rs),latent_regret_bounds_cover=sum(r['latent_regret_bound_covers'] for r in rs),mean_selected_prediction_error=float(np.mean([r['prediction_error'] for r in rs])),mean_selected_regret_bound=float(np.mean([r['regret_bound'] for r in rs])),mean_decision_score_sign_accuracy=float(np.mean([r['decision_score_sign_accuracy'] for r in rs if r['decision_score_sign_accuracy'] is not None]))))
# Training-fit diagnostics are descriptive and never used to retune the frozen artifact.
fit_diagnostics=[]
for p in sorted((ROOT/'results/DAC1/11-development-headroom').glob('pair-*/labels.npz')):
    d=np.load(p);point,relative,_,_=scores_and_scales(artifact,d['features'],d['predicted_scores']);actual=d['actual_scores'];mask=~np.eye(16,dtype=bool)
    diff=actual[:,None]-actual[None,:];raw=d['predicted_scores'];fit_diagnostics.append(dict(pair=p.parent.name,raw_rmse=float(np.sqrt(np.mean((actual-raw)**2))),point_rmse=float(np.sqrt(np.mean((actual-point)**2))),raw_pair_rmse=float(np.sqrt(np.mean((diff-(raw[:,None]-raw[None,:]))[mask]**2))),relative_pair_rmse=float(np.sqrt(np.mean((diff-(relative[:,None]-relative[None,:]))[mask]**2)))))
profile_input=next(p.parent/'labels.npz' for p in BASE.glob('*/pair-17/context.json'));profile_data=np.load(profile_input);began=time.process_time()
for _ in range(100):select(artifact,profile_data['features'],profile_data['predicted_scores'])
selection_cpu_per_call=(time.process_time()-began)/100
result=dict(episodes=episodes,initial_contexts=initial,visited_query_count=len(queries),unique_query_count=len(unique),initial_unique=aggregate([q for q in unique if q['replan']==0]),later_unique=aggregate([q for q in unique if q['replan']>0]),by_source_episode=by_pair,own_policy_diagnostics=by_controller,matched_pool_comparisons=matched_by_pair_method,development_fit_diagnostics=fit_diagnostics,selection_all_four_rules_cpu_seconds_per_call=selection_cpu_per_call,units='Two fixed source episodes, one planner seed. Queries/replans/candidate pairs are dependent. Unique pools deduplicate source pair, planner input hash and saved shortlist hash.')
(OUT/'summary.json').write_text(json.dumps(result,indent=2)+'\n');(OUT/'query-attribution.json').write_text(json.dumps(queries,indent=2)+'\n')
lines=['# DAC2 measured outcomes','','Primary endpoint: actual native success by200 actions. M=max(position/20,wrapped angle/(π/9)); native success iff M<1. Terminal/minimum M differ. Two source episodes, one seed; no population significance or checkpoint-holdout claim.','','## Actual closed-loop episodes','','| Pair | Method | Success | First hit | Steps | Terminal M | Minimum M | Position px | Angle rad | CPU s |','|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|']
for r in episodes:lines.append(f'| {r["pair"]} | {r["method"]} | {int(r["success"])} | {r["first_hit_time"]} | {r["steps"]} | {r["terminal_margin"]:.3f} | {r["minimum_margin"]:.3f} | {r["native_joint_position_error"]:.3f} | {r["angular_error_rad"]:.3f} | {r["cpu_seconds"]:.3f} |')
lines+=['','Initial NGC searches were shared with exact input/RNG checks; displayed controller CPU excludes that shared search. Scientific resource accounting includes it once. Standalone logical/model-scoring counts and actual new calls are in each episode record. L2, if present, uses its own proposal objective.','', '## Coverage and prediction diagnostics on unique visited NGC pools','','| Source pair | Unique pools | Point coverage | Relative coverage | Raw/point RMSE | Raw/relative pair RMSE | Mean pair radius |','|---:|---:|---:|---:|---:|---:|---:|']
for p,r in by_pair.items():lines.append(f'| {p} | {r["contexts"]} | {r["point_context_covered"]}/{r["contexts"]} | {r["relative_context_covered"]}/{r["contexts"]} | {r["mean_raw_point_rmse"]:.3f}/{r["mean_pointwise_rmse"]:.3f} | {r["mean_raw_pair_rmse"]:.3f}/{r["mean_relative_pair_rmse"]:.3f} | {r["mean_pair_radius"]:.3f} |')
lines+=['','These are empirical descriptive fractions, not certified90% closed-loop coverage. Deduplication avoids counting identical initial pools four times, but does not make later pools independent. Calibration used9 contexts only.','','## Matched counterfactual choices on common pools','','| Pair | Selector | Pools | Changes from NGC | Query hits | Mean terminal M | Mean latent regret | Mean sign accuracy | Mean elite regret |','|---:|---|---:|---:|---:|---:|---:|---:|---:|']
for r in matched_by_pair_method:lines.append(f'| {r["pair"]} | {r["method"]} | {r["contexts"]} | {r["changes"]} | {r["native_query_hits"]} | {r["mean_terminal_margin"]:.3f} | {r["mean_latent_regret"]:.3f} | {r["mean_pair_accuracy"]:.3f} | {r["mean_elite_regret"]:.3f} |')
lines+=['','Query hits mean a25-step replay encounters native success. They are not actual full-episode controller successes. Counterfactual choices and all oracles are evaluator-only. The pool distribution is the union of the actual controllers’ visited contexts; no causal population effect is estimated.','',f'Raw summary: `{OUT.relative_to(ROOT)}/summary.json`. Full per-query oracles, bounds, coverage, candidate arrays and physical traces remain in the raw evidence.']
(ROOT/'research/DAC2/RESULTS.md').write_text('\n'.join(lines)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ['initial_contexts','development_fit_diagnostics']},indent=2))
