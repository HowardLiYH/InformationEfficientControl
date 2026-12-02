"""Export a descriptive development-gate plot; no inferential error bars."""
import json,os
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_DAC1_RUN_DIR']);p=next((ROOT/'results/DAC1').glob('*/headroom.json'));rows=json.loads((p.parent/'contexts.json').read_text());x=np.arange(len(rows));fig,ax=plt.subplots(figsize=(8,4.5))
for name,label,color in [('ngc_predicted','Predicted NGC','#596574'),('ngc_center','Oracle center repair','#c08b31'),('ngc_response','Oracle response repair','#327c81'),('ngc_realized','Oracle realized NGC','#7c4d90')]:
 ax.plot(x,[r['selected_physical'][name] for r in rows],marker='o',label=label,color=color,linewidth=1.3)
ax.set(xlabel='Prespecified development source pair',ylabel='Selected terminal physical proxy (px; lower is better)',xticks=x,title='PushT offset 100: same 16 candidates, different scores');ax.grid(axis='y',alpha=.2);ax.legend(ncol=2,fontsize=9,loc='upper left',bbox_to_anchor=(0,1.17));ax.set_title('PushT offset 100: same 16 candidates, different scores',pad=52);fig.text(.12,.015,'Evaluator-only 25-step replays; 8 contexts, one seed. This is not closed-loop success.',fontsize=9);fig.tight_layout(rect=(0,.035,1,1));fig.savefig(OUT/'development-headroom.png',dpi=160);plt.close(fig)
print(OUT/'development-headroom.png')

# Post-hoc explanatory case, explicitly not an additional replication.
pair=5;directory=p.parent/f'pair-{pair}';labels=np.load(directory/'labels.npz');replays=np.load(directory/'replays.npz');ctx=json.loads((directory/'context.json').read_text());inputs=next(f.parent for f in (ROOT/'results/DAC1').glob('*/inputs.json'));goal=np.load(inputs/f'pair-{pair}.npz')['pixels'][1]
choices=[('Predicted NGC choice',ctx['selections']['ngc_predicted']),('Realized NGC choice',ctx['selections']['ngc_realized']),('Physical-proxy oracle',int(np.argmin(labels['physical'])))];fig,axes=plt.subplots(1,4,figsize=(11,3.6));axes[0].imshow(goal);axes[0].set_title('Source goal image');axes[0].axis('off')
for ax,(name,i) in zip(axes[1:],choices):
 ax.imshow(replays['pixels'][i]);ax.set_title(name);ax.set_xlabel(f"Realized NGC: {labels['actual_scores'][i]:.2f}\nPhysical proxy: {labels['physical'][i]:.2f} px");ax.set_xticks([]);ax.set_yticks([])
fig.suptitle('Pair 5: the workload proxy differs from native image-goal matching',fontsize=12);fig.text(.08,.02,'Same frozen 16-plan shortlist; no native hit within 25 steps. Physical-proxy minimum is not a goal-distance oracle.',fontsize=9);fig.tight_layout(rect=(0,.16,1,.91));fig.savefig(OUT/'pair5-readout-example.png',dpi=160);plt.close(fig)
