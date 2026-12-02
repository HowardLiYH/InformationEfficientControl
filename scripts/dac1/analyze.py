"""Bounded evidence aggregation; queries/replans are never replication units."""
import hashlib,json,os
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
from calibration import select
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_DAC1_RUN_DIR'])
gatepath=next((ROOT/'results/DAC1').glob('*/headroom.json'));gate=json.loads(gatepath.read_text());dev=json.loads((gatepath.parent/'contexts.json').read_text());summary={'headroom':gate}
development=[]
for key in dev[0]['selections']:
    values=[r['selected_physical'][key] for r in dev]
    development.append(dict(selector=key,mean_physical=float(np.mean(values)),native_25step_hits=sum(r['selected_native_success'][key] for r in dev),physical_values=values))
summary['development']=development
evaluation=[];coverage=[]
freeze=ROOT/'research/DAC1/FITTED_ARTIFACT_FREEZE.json'
if freeze.exists():
    fr=json.loads(freeze.read_text());artifact=dict(np.load(ROOT/fr['artifact']))
    for path in sorted((ROOT/'results/DAC1').glob('*/pair-*/context.json')):
        ctx=json.loads(path.read_text())
        if ctx['stage']!='evaluation':continue
        d=np.load(path.parent/'labels.npz');actual=d['actual_scores'];chosen,s=select(artifact,d['features'],d['predicted_scores']);chosen['NGC-best']=ctx['selections']['ngc_predicted'];point_err=abs(actual-s['point']);pair_err=abs((actual[:,None]-actual[None,:])-(s['relative'][:,None]-s['relative'][None,:]));mask=~np.eye(16,dtype=bool)
        coverage.append(dict(pair=ctx['pair'],point_context=bool(np.all(point_err<=artifact['point_q']*s['point_scale']+1e-9)),relative_context=bool(np.all(pair_err[mask]<=artifact['relative_q']*s['pair_scale'][mask]+1e-9)),pairwise_marginal_fraction=float(np.mean(pair_err[mask]<=artifact['relative_q']*s['pair_scale'][mask]+1e-9))))
        for method,index in chosen.items():
            ranking=d['predicted_scores'] if method=='NGC-best' else s[{'pointwise':'point','pointwise-upper':'upper','relative-regret':'regret_bound'}[method]]
            ii,jj=np.triu_indices(16,1);valid=actual[ii]!=actual[jj];accuracy=np.mean(np.sign(ranking[ii]-ranking[jj])[valid]==np.sign(actual[ii]-actual[jj])[valid]);order=np.argsort(ranking,kind='stable');span=max(float(np.ptp(actual)),1e-8)
            evaluation.append(dict(pair=ctx['pair'],method=method,selected_index=index,candidate_pair_accuracy=float(accuracy),spearman=float(spearmanr(ranking,actual).statistic),selected_latent_regret=float(actual[index]-actual.min()),selected_physical=float(d['physical'][index]),physical_shortlist_regret=float(d['physical'][index]-d['physical'].min()),native_25step_hit=bool(d['success'][index]),best_top3_regret=float((actual[order[:3]].min()-actual.min())/span),elite_mean_top3_regret=float((actual[order[:3]].mean()-np.sort(actual)[:3].mean())/span),regret_bound=float(s['regret_bound'][index]),regret_bound_covers=bool(actual[index]-actual.min()<=s['regret_bound'][index]+1e-9)))
summary['evaluation_initial_contexts']=evaluation;summary['coverage_initial_contexts']=coverage
episodes=[]
for p in sorted((ROOT/'results/DAC1').glob('*/cell.json')):
    for r in json.loads(p.read_text()):
        episodes.append({k:v for k,v in r.items() if k!='solves'})
summary['closed_loop_episodes']=episodes
# Independent checks of the elementary comparator bound and uniform-radius degeneration.
rng=np.random.default_rng(0)
for _ in range(100):
    s=rng.normal(size=16);c=rng.normal(size=16);radius=abs((c[:,None]-c[None,:])-(s[:,None]-s[None,:]));upper=(s[:,None]-s[None,:]+radius).max(1);i=np.argmin(upper);assert c[i]-c.min()<=upper[i]+1e-12
    r=float(rng.random()*3);bound=s[:,None]-s[None,:]+r;np.fill_diagonal(bound,0);assert np.argmin(s)==np.argmin(bound.max(1))
summary['independent_bound_and_uniform_radius_checks']=100
summary['claim_unit']='source episode / matched pair; all candidate queries and replans are dependent diagnostics'
(OUT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
lines=['# DAC1 measured results','', 'These are bounded source-episode diagnostics, not a complete benchmark reproduction. Oracle25-step hits are not actual closed-loop controller successes.','', '## Frozen development headroom gate','', '```json',json.dumps(gate,indent=2),'```','', '| Score/repair on common NGC shortlist | Mean physical proxy (px) | Native hits within25 steps /8 |','|---|---:|---:|']
for r in development:lines.append(f'| {r["selector"]} | {r["mean_physical"]:.3f} | {r["native_25step_hits"]} |')
if evaluation:
    lines+=['','## Independent initial-context shortlist evaluation','','| Pair | Selector | Pair accuracy | Latent regret | Physical proxy | Native25-step hit | Elite-mean regret |','|---:|---|---:|---:|---:|---:|---:|']
    for r in evaluation:lines.append(f'| {r["pair"]} | {r["method"]} | {r["candidate_pair_accuracy"]:.3f} | {r["selected_latent_regret"]:.3f} | {r["selected_physical"]:.3f} | {int(r["native_25step_hit"])} | {r["elite_mean_top3_regret"]:.3f} |')
    lines+=['','Coverage is empirical over two initial contexts, not a validated90% population or closed-loop guarantee.','', '```json',json.dumps(coverage,indent=2),'```']
if episodes:
    lines+=['','## Actual closed-loop controllers','','| Pair | Controller | Success | First hit | Steps | Native position error | Angle (rad) | Physical proxy | CPU (s) |','|---:|---|---:|---:|---:|---:|---:|---:|---:|']
    for r in episodes:lines.append(f'| {r["pair"]} | {r["method"]} | {int(r["success"])} | {r["first_hit_time"]} | {r["steps"]} | {r["native_joint_position_error"]:.3f} | {r["angular_error_rad"]:.3f} | {r["physical_proxy"]:.3f} | {r["cpu_seconds"]:.3f} |')
else:lines+=['','No closed-loop prototype outcomes are reported. Consult the gate/resource decision; candidate replay success is not substituted.']
lines+=['','All physical metrics are evaluator-only. L2 and NGC searches have different objectives; learned selectors share NGC proposals at a matched context. Initial searches may be reused with identical input hashes and restored RNG state; report actual and standalone logical calls separately.','',f'Raw summary: `{OUT.relative_to(ROOT)}/summary.json`.']
(ROOT/'research/DAC1/RESULTS.md').write_text('\n'.join(lines)+'\n');print(json.dumps(summary,indent=2))
