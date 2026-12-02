"""Layout-only revision of the saved trajectory figure, retaining the first render."""
import json,os
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_AB4_RUN_DIR'])
os.environ['MPLCONFIGDIR']='/private/tmp/iec-ab4-mplconfig'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
a=json.loads((ROOT/'results/AB4/12-saved-evidence-attribution/analysis.json').read_text())
fig,axes=plt.subplots(1,4,figsize=(13,4.6),sharex=True,sharey=True)
for ax,pair in zip(axes,(0,2,3,4)):
    ax.fill_betweenx([14,35],107,117,color='0.8');ax.fill_betweenx([63,210],107,117,color='0.8')
    for method,color in [('B1-best','#275dad'),('NGC-B1-best','#cc5a1c')]:
        row=next(r for r in a['episodes'] if r['pair']==pair and r['method']==method);e=np.load((ROOT/row['source']).parent/'episode.npz');s,g=e['states'],e['goal']
        ax.plot(s[:,0],s[:,1],color=color,lw=1.5,label=method);ax.scatter(*s[0],s=18,color='black');ax.scatter(*s[-1],s=20,color=color)
    ax.add_patch(plt.Circle(g,16,fill=False,color='#238443',ls='--'));ax.scatter(*g,marker='*',color='#238443',s=70)
    ax.set(title=f'Offset 75 · pair {pair}',xlim=(14,210),ylim=(210,14));ax.set_aspect('equal')
axes[0].set_ylabel('y (px)');axes[0].legend(loc='lower left',fontsize=7)
fig.suptitle('Actual closed-loop trajectories · four prospective physical pairs · seed 42',y=.97,fontsize=13)
fig.supxlabel('x (px)',y=.12)
fig.text(.5,.035,'Native goal threshold: 16 px. Gray wall is visual context; collisions also use agent radius and pushback.',ha='center',fontsize=9)
fig.subplots_adjust(left=.045,right=.99,bottom=.21,top=.85,wspace=.16)
fig.savefig(OUT/'trajectories.png',dpi=180);fig.savefig(OUT/'trajectories.svg');plt.close(fig)
print('Layout revision only; all trajectories and outcome data unchanged.')
