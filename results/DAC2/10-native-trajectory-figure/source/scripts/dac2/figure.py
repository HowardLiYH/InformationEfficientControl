"""Export observed native-margin trajectories and frozen coefficient table."""
import json,os
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_DAC2_RUN_DIR']);BASE=ROOT/'results/DAC2';episodes=[]
for p in BASE.glob('*/cell.json'):
    for row in json.loads(p.read_text()):episodes.append((row,p.parent/row['method']))
colors={'NGC-best':'#596574','pointwise':'#3878b6','pointwise-upper':'#d18c2c','relative-regret':'#8b4e9b','L2-best':'#389872'}
fig,axes=plt.subplots(1,2,figsize=(11,4.5),sharex=True)
for ax,pair in zip(axes,(17,18)):
    for row,path in episodes:
        if row['pair']!=pair:continue
        y=np.load(path/'episode.npz')['native_margin'];x=np.arange(len(y));ax.plot(x,y,label=row['method'],color=colors[row['method']],lw=1.5,alpha=.9);ax.scatter([x[-1]],[y[-1]],s=24,color=colors[row['method']])
    ax.axhline(1,color='black',ls='--',lw=1);ax.set(xlim=(0,200),xlabel='Actually executed primitive actions',ylabel='Native goal margin M (log scale)',title=f'Reserved source pair {pair}');ax.set_yscale('log');ax.grid(alpha=.2)
handles,labels=axes[0].get_legend_handles_labels();fig.legend(handles,labels,loc='upper center',bbox_to_anchor=(.5,.93),ncol=5,fontsize=9);fig.suptitle('DAC2: actual closed-loop goal attainment',fontsize=14);fig.text(.08,.02,'Success requires M < 1. Curves stop at native first hit or the original 200-step limit; two episodes, one seed.',fontsize=9);fig.tight_layout(rect=(0,.05,1,.85));fig.savefig(OUT/'native-margin-trajectories.png',dpi=170);plt.close(fig)
fr=json.loads((ROOT/'research/DAC2/FITTED_ARTIFACT_FREEZE.json').read_text());a=dict(np.load(ROOT/fr['artifact']));names=['predicted NGC','predicted squared L2','initial-to-predicted latent distance','action mean x','action mean y','action std x','action std y','action min x','action min y','action max x','action max y','proposal saturation fraction']+[f'fixed projection {i:02d}' for i in range(16)]
lines=['# Fitted DAC2 algorithm','','The code and target are unchanged from accepted DAC1. These coefficients were frozen before evaluation at commit5cc929e733dbea9beb0d666dd0afe060158ad64d. World-model parameters were never fitted.','',f'Pointwise intercept: `{float(a["intercept"]):.12g}`. Pointwise q: `{float(a["point_q"]):.12g}`. Relative q: `{float(a["relative_q"]):.12g}`.','', '| Feature | Development mean | Development scale | Point coefficient | Relative coefficient |','|---|---:|---:|---:|---:|']
for i,name in enumerate(names):lines.append(f'| {name} | {a["mean"][i]:.9g} | {a["scale"][i]:.9g} | {a["point"][i]:.9g} | {a["relative"][i]:.9g} |')
lines+=['','The artifact also preserves both28×28 inverse-Gram normalizers. They are deterministic feature-distance scales, not posterior covariance estimates. Pointwise regression has29 fitted parameters including the intercept; centered-relative regression has28. Both use the same8 development contexts/128 candidate labels and ridge penalty1. All-pair differences are equivalent to within-context centering and do not multiply the number of independent observations.','', 'Nine additional calibration contexts each supply one maximum standardized score. The q values are maxima of those9 scores, the fixed nominal90% split-calibration choice. No evaluation data tune any coefficient, scale, radius or choice.','',f'Machine-readable artifact: `{fr["artifact"]}`; SHA256 `{fr["sha256"]}`. See [native-goal and coverage assumptions](../../mathematics/DAC2_NATIVE_GOAL_AND_COVERAGE.md).']
(ROOT/'research/DAC2/FITTED_ALGORITHM.md').write_text('\n'.join(lines)+'\n');print(OUT/'native-margin-trajectories.png')
