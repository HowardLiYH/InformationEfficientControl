"""Plot actual native margins; no simulated or interpolated observations."""
import json,os
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_LGP3_RUN_DIR'])
methods=('P0','P1','P2');colors=['#222222','#0072B2','#D55E00']
fig,axes=plt.subplots(1,3,figsize=(12,3.7),sharex=True,sharey=True,constrained_layout=True)
for ax,pair in zip(axes,(93,94,95)):
    for p in sorted((ROOT/'results/LGP3').glob('*/cell.json')):
        for ep in json.loads(p.read_text()):
            if ep['pair']!=pair:continue
            a=np.load(p.parent/ep['method']/'episode.npz');j=methods.index(ep['method']);ax.plot(np.arange(len(a['native_margin'])),a['native_margin'],label=ep['method'],color=colors[j],linewidth=1.6,linestyle='--' if ep['method'].endswith('-search') else '-')
    ax.axhline(1,color='#228833',linestyle=':',linewidth=1.2);ax.set_title(f'Source pair {pair}');ax.set_xlabel('Executed physical actions');ax.set_xlim(0,200);ax.set_yscale('log');ax.grid(alpha=.18,which='both')
axes[0].set_ylabel('Native goal margin M (log scale; lower is better)');axes[2].legend(fontsize=8,frameon=False)
fig.suptitle('LGP3: recipe-disjoint cases, actual NGC control with PRISM proposals; native success requires M < 1',fontsize=11)
fig.savefig(OUT/'native-trajectories.png',dpi=180);fig.savefig(OUT/'native-trajectories.svg');plt.close(fig)
print('Saved actual-trajectory figure')
