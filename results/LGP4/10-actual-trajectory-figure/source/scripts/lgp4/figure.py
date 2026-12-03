"""Plot actual native margins; no simulated or interpolated observations."""
import json,os
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_LGP4_RUN_DIR'])
methods=('U','G','UU','UG');colors=['#222222','#0072B2','#CC79A7','#D55E00']
fig,axes=plt.subplots(1,2,figsize=(10,4),sharex=True,sharey=True,constrained_layout=True)
for ax,pair in zip(axes,(96,97)):
    for p in sorted((ROOT/'results/LGP4').glob('*/cell.json')):
        for ep in json.loads(p.read_text()):
            if ep['pair']!=pair:continue
            a=np.load(p.parent/ep['method']/'episode.npz');j=methods.index(ep['method']);ax.plot(np.arange(len(a['native_margin'])),a['native_margin'],label=ep['method'],color=colors[j],linewidth=1.6,linestyle='--' if ep['method'].endswith('-search') else '-')
    ax.axhline(1,color='#228833',linestyle=':',linewidth=1.2);ax.set_title(f'Source pair {pair}');ax.set_xlabel('Executed physical actions');ax.set_xlim(0,200);ax.set_yscale('log');ax.grid(alpha=.18,which='both')
axes[0].set_ylabel('Native goal margin M (log scale; lower is better)');axes[1].legend(fontsize=8,frameon=False)
fig.suptitle('LGP4: fixed-budget NGC control; independent unguided and guided starts; native success requires M < 1',fontsize=11)
fig.savefig(OUT/'native-trajectories.png',dpi=180);fig.savefig(OUT/'native-trajectories.svg');plt.close(fig)
print('Saved actual-trajectory figure')
