"""Saved-evidence analysis only; no new model queries or controller runs."""
import csv
import json
import os
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_AB3_RUN_DIR'])
cal=json.loads((ROOT/'results/AB2/05-development-calibration/calibration.json').read_text())
slope,intercept=cal['slope'],cal['intercept']
episodes=[];solves=[];comparability=[];witnesses=[]
def correlation(x,y):
    if np.ptp(x)==0 or np.ptp(y)==0:return None
    return float(spearmanr(x,y).statistic)
for phase in ['AB2','AB3']:
    for cp in sorted((ROOT/f'results/{phase}').glob('*/cell.json')):
        cell=json.loads(cp.read_text());pair,seed=cell['pair'],cell['planner_seed']
        for ep in cell['episodes']:
            method=ep.get('method',ep.get('mode')+'-mean' if ep.get('mode') else '')
            if method.startswith('B0'):continue
            directory=cp.parent/(ep['mode'] if phase=='AB2' else method)
            row={k:ep[k] for k in ['pair','planner_seed','success','steps','physical_terminal_error_px','execution_and_diagnostic_cpu_seconds']}
            row.update(method=method,phase=phase,cohort='old' if pair<5 else 'new',
                       solve_count=len(ep['solves']),source=str(directory.relative_to(ROOT)))
            episodes.append(row)
            for i,record in enumerate(ep['solves']):
                own=directory/f'own-{i}';data=np.load(own/'data.npz');selected=len(data['plans'])-1
                p=data['effective_scores'].astype(float);c=data['actual_scores'].astype(float);j=data['distances'].astype(float)/224
                error=np.linalg.norm(data['effective_predictions']-data['actual_latents'],axis=1)
                alpha=float(np.max(np.abs(j-(slope*c+intercept))));e=float(np.max(np.abs(slope*(c-p))))
                delta=max(0.,float(slope*(p[selected]-p.min())));bound=2*(alpha+e)+delta
                regret=float(j[selected]-j.min());assert regret<=bound+1e-6
                r={'pair':pair,'seed':seed,'method':method,'replan':i,'phase':phase,
                   'source':str(own.relative_to(ROOT)),'selected_latent_error':float(error[selected]),
                   'selected_predicted_score':float(p[selected]),'selected_actual_score':float(c[selected]),
                   'selected_terminal_distance_px':float(data['distances'][selected]),
                   'selected_any_step_success':bool(data['success_flags'][selected].any()),
                   'spearman_predicted_actual':correlation(p,c),
                   'spearman_actual_physical':correlation(c,j),
                   'finite_subset_physical_regret':regret,'calibration_error':alpha,'prediction_score_error':e,
                   'subset_optimization_residual':delta,'bound':bound,'range':float(np.ptp(j)),
                   'bound_nonvacuous':bool(bound<float(np.ptp(j))),
                   'stored_optimization_residual':float(record.get('selected_optimization_residual',record['optimization_residual'])),
                   'search_cpu_seconds':record['solve_cpu_seconds'],
                   'planning_cpu_seconds':record.get('planning_and_return_cpu_seconds'),
                   'recorded_choice':record.get('selection',{'kind':'mean'})}
                if phase=='AB3' and method.endswith('-best'):
                    assert r['stored_optimization_residual']==0
                    for other in range(selected):
                        pred_reversal=p[selected]<p[other] and c[selected]>c[other]
                        readout_reversal=c[selected]<c[other] and j[selected]>j[other]
                        lost_success=not data['success_flags'][selected].any() and data['success_flags'][other].any()
                        if pred_reversal or readout_reversal or lost_success:
                            witnesses.append(dict(context=r,other_index=other,
                                prediction_ranking_reversal=bool(pred_reversal),readout_ranking_reversal=bool(readout_reversal),
                                successful_alternative_failed_selection=bool(lost_success),
                                other_predicted=float(p[other]),other_actual=float(c[other]),
                                other_distance_px=float(data['distances'][other]),
                                other_any_step_success=bool(data['success_flags'][other].any())))
                    selection=json.loads((directory/f'solve-{i}/selection.json').read_text())
                    assert selection['selected_recorded_score']<=selection['mean_predicted_score']
                    selected_file=np.load(directory/f'solve-{i}/selected.npz')
                    assert np.array_equal(selected_file['actions'],data['plans'][-1])
                solves.append(r)
        comparability += [json.loads(p.read_text()) for p in cp.parent.glob('*/solve-0/AB2_comparability.json')]
assert len(comparability)==20
summary=[]
for cohort in ['old','new']:
    for method in ['B1-mean','B1-best','B2-mean','B2-best']:
        cells=[r for r in episodes if r['cohort']==cohort and r['method']==method]
        if not cells:continue
        assert len(cells)==(10 if cohort=='old' else 4)
        ss=[s for s in solves if s['method']==method and (s['pair']<5)==(cohort=='old')]
        summary.append({'cohort':cohort,'method':method,'successes':sum(r['success'] for r in cells),'episodes':len(cells),
                        'mean_terminal_error_px':float(np.mean([r['physical_terminal_error_px'] for r in cells])),
                        'mean_steps_all_episodes':float(np.mean([r['steps'] for r in cells])),
                        'mean_steps_successful_episodes':float(np.mean([r['steps'] for r in cells if r['success']])) if any(r['success'] for r in cells) else None,
                        'solve_count':len(ss),'mean_initial_prediction_error':float(np.mean([s['selected_latent_error'] for s in ss if s['replan']==0])),
                        'mean_solve_prediction_error':float(np.mean([s['selected_latent_error'] for s in ss])),
                        'mean_search_cpu_seconds_per_solve':float(np.mean([s['search_cpu_seconds'] for s in ss])),
                        'search_cpu_seconds_total':float(sum(s['search_cpu_seconds'] for s in ss)),
                        'episode_and_diagnostic_cpu_seconds_total':float(sum(r['execution_and_diagnostic_cpu_seconds'] for r in cells)),
                        'mean_recorded_optimization_residual':float(np.mean([s['stored_optimization_residual'] for s in ss])),
                        'maximum_recorded_optimization_residual':float(max(s['stored_optimization_residual'] for s in ss)),
                        'nonvacuous_own_pool_bounds':sum(s['bound_nonvacuous'] for s in ss)})
report={'summary':summary,'episodes':episodes,'solves':solves,'comparability':comparability,
        'reversal_witnesses':witnesses,'calibration_reused_without_refit':cal,
        'caution':'Own subsets and replan contexts differ. Full sampled-pool physical regret is unmeasured. No population guarantee.'}
(OUT/'analysis.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
with (OUT/'episodes.csv').open('w') as f:
    writer=csv.DictWriter(f,fieldnames=list(episodes[0]));writer.writeheader();writer.writerows(episodes)
lines=['| Pair / seed | B1 mean | B1 best | B2 mean | B2 best |','|---|---|---|---|---|']
for pair in sorted({r['pair'] for r in episodes}):
    for seed in [42,43]:
        values=[]
        for method in ['B1-mean','B1-best','B2-mean','B2-best']:
            r=next(r for r in episodes if (r['pair'],r['planner_seed'],r['method'])==(pair,seed,method))
            values.append(f'{"S" if r["success"] else "F"}; {r["steps"]}; {r["physical_terminal_error_px"]:.2f}')
        lines.append('| '+f'{pair} / {seed}'+' | '+' | '.join(values)+' |')
(OUT/'episode-table.md').write_text('\n'.join(lines)+'\n')
pairs=sorted({r['pair'] for r in episodes});methods=['B1-mean','B1-best','B2-mean','B2-best']
plot_episodes=episodes+[json.loads(p.read_text()) for p in (ROOT/'results/AB3').glob('*/ngc-cell.json')]
if any(r['method']=='NGC-B1-best' for r in plot_episodes):methods.append('NGC-B1-best')
counts=np.array([[sum(r['success'] for r in plot_episodes if r['pair']==pair and r['method']==method) for method in methods] for pair in pairs])
fig,ax=plt.subplots(figsize=(8,4.6));ax.imshow(counts,vmin=0,vmax=2,cmap='YlGn')
for y in range(len(pairs)):
    for x in range(len(methods)):ax.text(x,y,f'{counts[y,x]}/2',ha='center',va='center',color='#17282e',fontsize=13)
ax.set_xticks(range(len(methods)),[m.replace('-',' ') for m in methods])
ax.set_yticks(range(len(pairs)),[f'Pair {p}'+(' (new)' if p>=5 else '') for p in pairs]);ax.set_title('Actual closed-loop successes by source pair')
if len(pairs)>5:ax.axhline(4.5,color='#26363f',linewidth=1.5)
fig.text(.5,.02,'Two planner seeds per pair; source-distribution diagnostics, not certified training holdouts.',ha='center',fontsize=8)
fig.tight_layout(rect=[0,.04,1,1]);fig.savefig(OUT/'matched-success.png',dpi=180);fig.savefig(OUT/'matched-success.pdf');plt.close(fig)
print(json.dumps(summary,indent=2))
