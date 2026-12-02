"""Finite-pool AB2 analysis; no model/planner/learner execution."""
import csv
import hashlib
import json
import os
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr

ROOT=Path(__file__).resolve().parents[2]
OUT=Path(os.environ['IEC_AB2_RUN_DIR'])
base=ROOT/'results/AB2'
calpath=next(base.glob('*/calibration.json'))
cal=json.loads(calpath.read_text());a,b=cal['slope'],cal['intercept']
cells=sorted([(p,json.loads(p.read_text())) for p in base.glob('*/cell.json')],key=lambda pc:(pc[1]['pair'],pc[1]['planner_seed']))
assert [(c['pair'],c['planner_seed']) for _,c in cells]==[(p,s) for p in range(5) for s in (42,43)]

def ranking(x,y):
    dx=np.subtract.outer(x,x);dy=np.subtract.outer(y,y)
    upper=np.triu(np.ones_like(dx,dtype=bool),1)
    eligible=upper & (dx!=0) & (dy!=0)
    concordant=int(np.sum((dx*dy>0)&eligible));n=int(eligible.sum())
    rho=float(spearmanr(x,y).statistic) if np.ptp(x)>0 and np.ptp(y)>0 else None
    return {'spearman':rho,'strict_concordant':concordant,'strict_pairs':n,
            'excluded_ties':int(upper.sum())-n,'strict_concordance':concordant/n if n else None}

def pool_metrics(data,returned,key,slope,intercept):
    j=data['distances'].astype(float)/224
    actual=slope*data['actual_scores'].astype(float)+intercept
    pred=slope*data[key+'_scores'].astype(float)+intercept
    alpha=float(np.max(np.abs(j-actual)));error=float(np.max(np.abs(actual-pred)))
    delta=max(0.,float(pred[returned]-pred.min()))
    regret=float(j[returned]-j.min());bound=2*(alpha+error)+delta
    assert regret<=bound+1e-10
    bestp=int(np.argmin(pred));besta=int(np.argmin(actual));bestj=int(np.argmin(j))
    return {'alpha':alpha,'prediction_cost_error':error,'optimization_delta':delta,'physical_regret':regret,
            'upper_bound':bound,'physical_pool_range':float(np.ptp(j)), 'nonvacuous_vs_pool_range':bool(bound<np.ptp(j)),
            'predicted_argmin':bestp,'actual_latent_argmin':besta,'physical_argmin':bestj,
            'physical_regret_predicted_argmin':float(j[bestp]-j.min()),
            'physical_regret_actual_latent_argmin':float(j[besta]-j.min()),
            'predicted_actual_ranking':ranking(pred,actual),'actual_physical_ranking':ranking(actual,j),
            'predicted_physical_ranking':ranking(pred,j)}

episodes=[];cell_metrics=[];all_checks=[];total_solves=0
for path,cell in cells:
    if cell['pair']>0:
        assert cell['frozen_calibration_sha256']==hashlib.sha256(calpath.read_bytes()).hexdigest()
    directory=path.parent;common=np.load(directory/'common/data.npz')
    assert len(common['plans'])==11
    fixed_rng=np.random.RandomState(20261202+100*cell['pair']+cell['planner_seed'])
    assert np.array_equal(common['plans'][0],np.zeros((5,10),dtype=np.float32))
    assert np.array_equal(common['plans'][1:8],fixed_rng.normal(size=(7,5,10)).astype(np.float32))
    # Independently reconstruct costs from saved latents in float64.
    for key,lat in [('raw','raw_predictions'),('effective','effective_predictions'),('actual','actual_latents')]:
        recomputed=((common[lat].astype(float)-common['goal_latent'].astype(float))**2).sum(axis=1)
        err=float(np.max(np.abs(recomputed-common[key+'_scores'])))
        assert np.allclose(recomputed,common[key+'_scores'],atol=1e-3,rtol=1e-5)
        all_checks.append(err)
    cm={'pair':cell['pair'],'planner_seed':cell['planner_seed'],'source':str(directory.relative_to(ROOT)),
        'common_rows':json.loads((directory/'common/rows.json').read_text()),'methods':{}}
    for mi,mode in enumerate(['B0','B1','B2']):
        episode=next(r for r in cell['episodes'] if r['mode']==mode)
        key='raw' if mode=='B0' else 'effective'
        metrics={'common_raw_units':pool_metrics(common,8+mi,key,1.,0.),
                 'common_calibrated':pool_metrics(common,8+mi,key,a,b),
                 'own_solve_subsets':[]}
        count=0;count_tol=0;entries=0;maxexcess=0.;sumexcess=0.;sat_sequences=0
        for i,sol in enumerate(episode['solves']):
            sd=directory/mode/f'solve-{i}'
            own=np.load(directory/mode/f'own-{i}/data.npz')
            metrics['own_solve_subsets'].append(pool_metrics(own,3,key,a,b))
            minimum=float('inf');candidates=0
            for npz in sorted(sd.glob('iteration-*.npz')):
                saved=np.load(npz);assert saved['actions'].shape==(300,5,10)
                candidates+=len(saved['scores']);minimum=min(minimum,float(saved['scores'].min()))
                count+=int(saved['count'].sum());count_tol+=int(saved['count_above_1e6_tolerance'].sum())
                entries+=saved['actions'].size;sumexcess+=float(saved['mean_excess'].astype(float).sum())*50
                maxexcess=max(maxexcess,float(saved['max_excess'].max()));sat_sequences+=int((saved['count']>0).sum())
            assert candidates==9000 and minimum==sol['sampled_minimum_score']
            total_solves+=1
        if mode=='B2':assert count_tol==0
        executed=np.load(directory/mode/'episode.npz')
        step=len(executed['raw_actions']);assert step==episode['steps']<=50
        distances=np.linalg.norm(executed['states'][1:]-executed['goal'],axis=1)
        assert bool(np.any(distances<16))==episode['success']
        if episode['success']:assert distances[-1]<16 and np.all(distances[:-1]>=16)
        sat=np.maximum(np.abs(executed['raw_actions'])-1,0)
        erow={'pair':cell['pair'],'planner_seed':cell['planner_seed'],'scope':'development' if cell['pair']==0 else 'prospective',
              'baseline':mode,'success':episode['success'],'steps':step,'terminal_error_px':episode['physical_terminal_error_px'],
              'initial_horizon_error_px':float(common['distances'][8+mi]),
              'initial_horizon_any_success':bool(common['success_flags'][8+mi].any()),
              'initial_prediction_error':float(np.linalg.norm(common[key+'_predictions'][8+mi]-common['actual_latents'][8+mi])),
              'executed_saturated_coordinates':int((sat>0).sum()),'executed_action_coordinates':int(sat.size),
              'sampled_saturated_coordinates':count,'sampled_saturation_above_tolerance':count_tol,'sampled_action_coordinates':entries,
              'sampled_saturated_sequences':sat_sequences,'sampled_saturation_rate':count/entries,
              'sampled_max_excess':maxexcess,'sampled_mean_excess':sumexcess/entries,
              'solve_count':len(episode['solves']),'solve_cpu_seconds':sum(s['solve_cpu_seconds'] for s in episode['solves']),
              'initial_optimization_residual':episode['solves'][0]['optimization_residual'],
              'common_physical_regret':metrics['common_calibrated']['physical_regret'],
              'calibrated_bound':metrics['common_calibrated']['upper_bound']}
        episodes.append(erow);cm['methods'][mode]=metrics
    cell_metrics.append(cm)
summary={}
for scope in ['development','prospective','all']:
    summary[scope]={}
    for mode in ['B0','B1','B2']:
        rows=[r for r in episodes if r['baseline']==mode and (scope=='all' or r['scope']==scope)]
        summary[scope][mode]={'successes':sum(r['success'] for r in rows),'episodes':len(rows),
            'initial_horizon_successes':sum(r['initial_horizon_any_success'] for r in rows),
            'mean_full_episode_terminal_error_px':float(np.mean([r['terminal_error_px'] for r in rows])),
            'mean_initial_prediction_error':float(np.mean([r['initial_prediction_error'] for r in rows])),
            'sampled_saturation_rate':sum(r['sampled_saturated_coordinates'] for r in rows)/sum(r['sampled_action_coordinates'] for r in rows),
            'mean_initial_optimization_residual':float(np.mean([r['initial_optimization_residual'] for r in rows])),
            'solves':sum(r['solve_count'] for r in rows)}
result={'summary':summary,'episodes':episodes,'cell_metrics':cell_metrics,'total_solves':total_solves,
        'total_sampled_sequences':total_solves*9000,'calibration':cal,
        'cost_reconstruction_max_absolute_error':max(all_checks),'all_checks_passed':True,
        'nonvacuous_calibrated_bounds':sum(m['common_calibrated']['nonvacuous_vs_pool_range'] for c in cell_metrics for m in c['methods'].values()),
        'scope':'Descriptive five-pair/two-seed CPU-port study, four prospective pairs; not independent training holdout or population guarantee.'}
(OUT/'analysis.json').write_text(json.dumps(result,indent=2)+'\n')
with (OUT/'episodes.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(episodes[0]));writer.writeheader();writer.writerows(episodes)
print(json.dumps({'summary':summary,'total_solves':total_solves,'nonvacuous_calibrated_bounds':result['nonvacuous_calibrated_bounds'],'all_checks_passed':True},indent=2))

# Standalone scientific figure, based only on the saved evidence above.
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,axes=plt.subplots(1,2,figsize=(10,4),layout='constrained')
colors={'B0':'#3b5b92','B1':'#c16c25','B2':'#278274'}
for mode in ['B0','B1','B2']:
    rows=[r for r in episodes if r['baseline']==mode]
    x=np.arange(10)+{'B0':-.2,'B1':0.,'B2':.2}[mode]
    axes[0].scatter(x,[r['terminal_error_px'] for r in rows],label=mode,color=colors[mode],s=25)
    axes[1].scatter(x,[r['initial_prediction_error'] for r in rows],color=colors[mode],s=25)
for ax in axes:
    ax.set_xticks(np.arange(10),[f'{p}/{s}' for p in range(5) for s in (42,43)],rotation=55,ha='right')
    ax.set_xlabel('Pair / planner seed (pair 0: development)');ax.grid(alpha=.18)
axes[0].axhline(16,color='gray',linestyle='--',linewidth=1)
axes[0].set_ylabel('Full-episode final goal error (px)');axes[0].set_title('Closed-loop outcome, at most 50 steps');axes[0].legend()
axes[1].set_ylabel('Terminal latent prediction error norm');axes[1].set_title('Returned initial 25-step plan')
fig.savefig(OUT/'matched-results.png',dpi=180)
fig.savefig(OUT/'matched-results.pdf')
plt.close(fig)
