"""Compact scientific figures from completed development records only."""
import os,json
from pathlib import Path
os.environ['MPLCONFIGDIR']='/tmp/iec-profile-mpl'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'results/IntegratedStudyProfile';OUT=Path(os.environ['IEC_PROFILE_RUN_DIR'])
s=json.loads(next(BASE.glob('*/summary.json')).read_text());fig,axes=plt.subplots(1,3,figsize=(12,3.7))
for i,r in enumerate(s['continuations']):
    q=r['q_hat'];axes[0].errorbar(i,q,yerr=[[q-r['cp95'][0]],[r['cp95'][1]-q]],fmt='o',capsize=4,color=['#275DAD','#D36D27'][r['continuation']=='G'])
axes[0].set_xticks(range(4),[r['prefix']+' → '+r['continuation'] for r in s['continuations']]);axes[0].set_ylim(-.03,1.03);axes[0].set_ylabel('Native success probability');axes[0].set_title('Fixed D0 prefix → continuation\n8 seeds; marginal exact 95% intervals')
for stage,color in [('initial','#275DAD'),('later','#D36D27')]:
    rows=[r for r in s['searches'] if '/'+stage+'-H' in r['path']];rows=sorted(rows,key=lambda r:r['horizon_actions'])
    if rows:axes[1].plot([r['horizon_actions'] for r in rows],[r['cpu_seconds'] for r in rows],'o-',label=stage,color=color)
axes[1].set_xlabel('Prediction horizon (native actions)');axes[1].set_ylabel('CPU seconds / 9,001-score query');axes[1].set_title('D1 horizon profiling');axes[1].legend(frameon=False)
labels=[];costs=[]
for r in s['episodes']:
    if r['context']=='D0' and not r['fixed_prefix_actions']:
        labels.append(f'{r["mode"]} r={r["execution_prefix"]}\n'+('query budget' if r['budget_mode']=='query' else 'episode cap'));costs.append(r['cpu_seconds'])
axes[2].bar(range(len(costs)),costs,color='#275DAD');axes[2].set_xticks(range(len(costs)),labels,fontsize=8);axes[2].set_ylabel('Complete episode CPU seconds');axes[2].set_title('Execution cadence and total cost')
for ax in axes:ax.grid(axis='y',alpha=.2);ax.spines[['top','right']].set_visible(False)
fig.suptitle('Development-only profiling — no evaluation-cohort outcomes',fontsize=12);fig.tight_layout();fig.savefig(OUT/'profiling.png',dpi=170);fig.savefig(OUT/'profiling.pdf');plt.close(fig)
fig,axes=plt.subplots(1,2,figsize=(10,3.8))
for r in s['episodes']:
    if r['fixed_prefix_actions']:continue
    tr=np.load(ROOT/Path(r['path']).parent/'trajectory.npz');state=tr['states'];g=tr['goal_state'];p=np.linalg.norm(state[:,:4]-g[:4],axis=1);a=np.abs((state[:,4]-g[4]+np.pi)%(2*np.pi)-np.pi);m=np.maximum(p/20,a/(np.pi/9));ax=axes[0 if r['context']=='D0' else 1]
    label=f'{r["mode"]} r={r["execution_prefix"]} {r["budget_mode"]}' if r['context']=='D0' else r['selector']
    ax.plot(np.arange(len(m)),m,label=label)
for ax,title in zip(axes,['D0 cadence references','D2 privileged repeated-replanning selectors']):
    ax.axhline(1,color='black',linestyle='--',linewidth=.8);ax.set_xlabel('Executed native action');ax.set_ylabel('Native goal margin');ax.set_title(title);ax.legend(fontsize=8,frameon=False);ax.grid(alpha=.2)
fig.tight_layout();fig.savefig(OUT/'trajectories.png',dpi=170);fig.savefig(OUT/'trajectories.pdf');print('Saved profile and actual-trajectory figures',flush=True)
