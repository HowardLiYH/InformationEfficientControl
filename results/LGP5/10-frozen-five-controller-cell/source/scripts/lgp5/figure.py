"""Descriptive figures: paired context evidence, not independent candidate replications."""
import json,os
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_LGP5_RUN_DIR']);base=next(p.parent for p in (ROOT/'results/LGP5').glob('*/summary.json'));rows=json.loads((base/'cells.json').read_text());trans=json.loads((base/'depth_transitions.json').read_text());ev=[r for r in rows if r['group']=='evaluation']
fig,axes=plt.subplots(1,2,figsize=(12,4.5),layout='constrained')
colors=dict(development='#64748b',calibration='#d97706',evaluation='#2563eb')
for group,color in colors.items():
 tt=[t for t in trans if t['group']==group];axes[0].scatter([t['predicted_gain'] for t in tt],[t['physical_gain'] for t in tt],s=15,alpha=.6,c=color,label=group)
axes[0].axhline(0,color='black',lw=.7);axes[0].axvline(0,color='black',lw=.7);axes[0].set(xlabel='Predicted NGC improvement with 5 more iterations',ylabel='Native terminal-margin improvement',title='More predicted progress can harm physical decisions');axes[0].legend(fontsize=8)
methods=['U','G','UU','UG','A','allocation_oracle'];x=np.arange(len(methods))
for r in ev:axes[1].plot(x,[r['margins'][m] for m in methods],alpha=.45,marker='o',ms=3,label=f'{r["pair"]}/s{r["cell"]}')
axes[1].set_xticks(x,['U','G','UU','UG','Adaptive','Allocation\noracle']);axes[1].set(ylabel='Selected native terminal margin (lower is better)',title='Four prospective episodes × two dependent seed cells');axes[1].axhline(1,color='black',ls=':',lw=.8);axes[1].legend(fontsize=7,ncol=2)
fig.savefig(OUT/'allocation-evidence.png',dpi=170);fig.savefig(OUT/'allocation-evidence.svg');plt.close(fig)
fig,ax=plt.subplots(figsize=(8,4),layout='constrained')
for p in sorted((ROOT/'results/LGP5').glob('*/[UGA]*/episode.npz')):
 d=np.load(p);ax.plot(np.arange(len(d['native_margin'])),d['native_margin'],label=p.parent.name)
ax.axhline(1,color='black',ls=':',label='native threshold');ax.set(xlabel='Executed physical actions',ylabel='Native goal margin',title='Pair98: actual closed-loop execution, frozen five-controller cell');ax.legend();fig.savefig(OUT/'closed-loop.png',dpi=170);fig.savefig(OUT/'closed-loop.svg');plt.close(fig)
print('Saved descriptive figures')
