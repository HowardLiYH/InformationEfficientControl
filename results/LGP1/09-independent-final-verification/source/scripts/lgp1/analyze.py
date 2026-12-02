"""Prespecified five-arm outcomes and descriptive search/score attribution."""
import hashlib,json,os
from pathlib import Path
import numpy as np
from methods import METHODS,unpack
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'results/LGP1';OUT=Path(os.environ['IEC_LGP1_RUN_DIR'])
def avg(values):
    x=[float(v) for v in values if v is not None and np.isfinite(v)]
    return float(np.mean(x)) if x else None
freeze=json.loads((ROOT/'research/LGP1/FITTED_FREEZE.json').read_text())
with np.load(ROOT/freeze['artifact']) as q:heads={m:unpack(dict(q),m) for m in ('SE','SPO')}
episodes=[];queries=[];unique={};initial=[]
for path in sorted(BASE.glob('*/cell.json')):
    for e in json.loads(path.read_text()):
        qs=[]
        for r in e['solves']:
            d=path.parent/e['method']/f'solve-{r["replan"]}';a=np.load(d/'shortlist.npz');key=(e['pair'],r['search']['input_sha256'],hashlib.sha256(a['plans'].tobytes()+a['features'].tobytes()).hexdigest());bank=np.load(d/'search.npz');f=bank['features'].reshape(-1,28);mode=r['search']['mode'];drift={}
            for m,h in heads.items():
                x=(f-h['mean'])/h['scale'];outside=(x<h['train_min'])|(x>h['train_max']);drift[m]=dict(search_candidates_outside_fraction=float(outside.any(1).mean()),search_max_standardized_feature=float(abs(x).max()))
            q=dict(pair=e['pair'],controller=e['method'],replan=r['replan'],path=str(d.relative_to(ROOT)),summary=r,search_feature_shift=drift);queries.append(q);qs.append(q);unique.setdefault(key,q)
            if r['replan']==0:initial.append(dict(pair=e['pair'],method=e['method'],generator=mode,best_terminal=r['best_available_terminal_margin'],best_trajectory=r['best_available_trajectory_margin'],native_hits=r['candidate_native_hits'],selected_terminal=r['selected_terminal_margin'],selected_regret=r['selected_physical_regret']))
        episodes.append(dict(**{k:v for k,v in e.items() if k!='solves'},path=str((path.parent/e['method']).relative_to(ROOT)),actual_new_search_cpu= sum(q['summary']['search']['cpu_seconds'] for q in qs if 'reused_from' not in q['summary']['search']),logical_search_cpu=sum(q['summary']['search']['cpu_seconds'] for q in qs),logical_feature_cpu=sum(q['summary']['search']['feature_cpu_seconds'] for q in qs),logical_search_head_cpu=sum(q['summary']['search']['head_search_cpu_seconds'] for q in qs),mean_own_selected_regret=avg([q['summary']['selected_physical_regret'] for q in qs]),mean_own_prediction_error=avg([q['summary']['selected_prediction_error'] for q in qs]),shortlists_with_native_hits=sum(q['summary']['candidate_native_hits']>0 for q in qs),mean_own_best_available_terminal=avg([q['summary']['best_available_terminal_margin'] for q in qs]),mean_own_selected_score_error={m:avg([q['summary']['feature_shift'][m]['selected_error'] for q in qs]) for m in heads},selected_outside_fraction={m:avg([q['summary']['feature_shift'][m]['selected_outside_coordinates']>0 for q in qs]) for m in heads}))
assert {(e['pair'],e['method']) for e in episodes}=={(p,m) for p in (21,22) for m in METHODS}
pools=list(unique.values());matched=[];attribution=[]
for e in episodes:
    own=[q for q in queries if q['pair']==e['pair'] and q['controller']==e['method']]
    head=e['method'].split('-')[0]
    row=dict(pair=e['pair'],method=e['method'],all_retention_residuals_zero=all(abs(q['summary']['search']['optimization_residual'])<1e-8 for q in own),maximum_selected_latent_prediction_error=max(q['summary']['selected_prediction_error'] for q in own),search_candidates_per_solve=9001,physically_replayed_candidates_per_solve=16)
    if head in heads:
        diagnostics=[q['summary']['feature_shift'][head] for q in own]
        worst=max(own,key=lambda q:abs(q['summary']['feature_shift'][head]['selected_error']))
        row.update(mean_absolute_native_prediction_error=avg([abs(d['selected_error']) for d in diagnostics]),maximum_selected_standardized_feature=max(d['selected_max_standardized_feature'] for d in diagnostics),selected_candidates_outside_training_range=sum(d['selected_outside_coordinates']>0 for d in diagnostics),selected_queries=len(own),negative_selected_predictions=sum(d['selected_score']<0 for d in diagnostics),worst_native_prediction_error=dict(path=worst['path'],replan=worst['replan'],predicted=worst['summary']['feature_shift'][head]['selected_score'],realized=worst['summary']['selected_terminal_margin'],error=worst['summary']['feature_shift'][head]['selected_error']),mean_first_to_last_iteration_minimum_reduction=avg([q['summary']['search']['per_iteration_minimum'][0]-q['summary']['search']['per_iteration_minimum'][-1] for q in own]) if e['method'].endswith('-search') else None)
    attribution.append(row)
for pair in (21,22):
    for generator in ('all','NGC','SE','SPO'):
        subset=[q for q in pools if q['pair']==pair and (generator=='all' or q['summary']['search']['mode']==generator)]
        for m in ('NGC','SE','SPO'):
            rows=[q['summary']['scores_on_common_pool'][m] for q in subset]
            matched.append(dict(pair=pair,generator=generator,score=m,pools=len(rows),**{key:avg([r[key] for r in rows]) for key in ('regret','sign_accuracy','spearman','elite_top3_mean_regret','elite_top3_best_regret','rmse','pair_rmse')}))
fit=json.loads((BASE/'02-grouped-head-fitting/fit.json').read_text())
contrasts=[]
for pair in (21,22):
    e={r['method']:r for r in episodes if r['pair']==pair}
    for name,alternative,reference in [('training-loss-at-rerank','SPO-rerank','SE-rerank'),('training-loss-at-search','SPO-search','SE-search'),('integration-SE','SE-search','SE-rerank'),('integration-SPO','SPO-search','SPO-rerank')]:
        contrasts.append(dict(pair=pair,contrast=name,alternative=alternative,reference=reference,success_difference=int(e[alternative]['success'])-int(e[reference]['success']),terminal_margin_difference=e[alternative]['terminal_margin']-e[reference]['terminal_margin'],minimum_margin_difference=e[alternative]['minimum_margin']-e[reference]['minimum_margin'],logical_search_cpu_difference=e[alternative]['logical_search_cpu']-e[reference]['logical_search_cpu']))
summary=dict(episodes=episodes,paired_contrasts=contrasts,attribution=attribution,visits=len(queries),distinct_pools=len(pools),distinct_shortlists_with_native_hit=sum(q['summary']['candidate_native_hits']>0 for q in pools),candidate_hits_by_pair={str(p):sum(q['summary']['candidate_native_hits']>0 for q in pools if q['pair']==p) for p in (21,22)},common_pool_scores=matched,initial_common_state_comparison=initial,development_aggregates=fit['validation_aggregates'],ngc_development_regret=avg([r['regret'] for r in fit['ngc_development_group_regret']]),claim='Two prospective local source episodes, one seed; dependent queries. No population, full9001-candidate coverage, training-holdout or long-horizon guarantee.')
(OUT/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n');(OUT/'queries.json').write_text(json.dumps(pools,indent=2,allow_nan=False)+'\n')
def fmt(v):return 'n/a' if v is None else f'{v:.3f}'
lines=['# LGP1 actual matched results','','Two prospective source episodes; native success by200 actions is primary. M<1 is native success; lower M is better. Every prespecified arm is included.','','| Pair | Controller | Success | First hit | Steps | Terminal M | Minimum M | CPU s | Own-pool regret |','|---:|---|---:|---:|---:|---:|---:|---:|---:|']
for e in episodes:lines.append(f'| {e["pair"]} | {e["method"]} | {int(e["success"])} | {e["first_hit_time"]} | {e["steps"]} | {e["terminal_margin"]:.3f} | {e["minimum_margin"]:.3f} | {e["cpu_seconds"]:.2f} | {fmt(e["mean_own_selected_regret"])} |')
lines+=['','Episode CPU includes diagnostics; reused initial searches are charged once in the ledger. Logical standalone search CPU and additional feature/head scoring are in summary.json. Own-policy pool regret is not a matched-state causal comparison.','','## Scores on identical saved pools','','| Pair | Score | Distinct pools | Physical regret | Sign accuracy | Spearman | Top3 mean regret | Native M RMSE |','|---:|---|---:|---:|---:|---:|---:|---:|']
for r in matched:
    if r['generator']=='all':lines.append(f'| {r["pair"]} | {r["score"]} | {r["pools"]} | {fmt(r["regret"])} | {fmt(r["sign_accuracy"])} | {fmt(r["spearman"])} | {fmt(r["elite_top3_mean_regret"])} | {fmt(r["rmse"])} |')
lines+=['','NGC is evaluated by physical choice/ranking, not unscaled NGC-versus-native RMSE. Native-M prediction errors are separate from latent transition error. Pools/candidates are dependent diagnostics.','','## Common initial states: available candidates','','| Pair | Controller | Generator | Best terminal M | Best trajectory M | Native-hit candidates | Selected terminal M |','|---:|---|---|---:|---:|---:|---:|']
for r in initial:lines.append(f'| {r["pair"]} | {r["method"]} | {r["generator"]} | {r["best_terminal"]:.3f} | {r["best_trajectory"]:.3f} | {r["native_hits"]} | {r["selected_terminal"]:.3f} |')
lines+=['',f'{len(pools)} distinct replayed shortlists, {len(queries)} visited solves. Available physical outcomes refer only to16 shortlisted candidates, not every9001 model-scored plan. The three NGC-proposer initial pools are identical and are not three independent replicates.',f'Full record: `{OUT.relative_to(ROOT)}/summary.json`.']
(ROOT/'research/LGP1/RESULTS.md').write_text('\n'.join(lines)+'\n');print(json.dumps({'episodes':[{k:e[k] for k in ('pair','method','success','terminal_margin','minimum_margin','cpu_seconds')} for e in episodes],'distinct_pools':len(pools),'common_pool_scores':[r for r in matched if r['generator']=='all'],'initial':initial},indent=2))
