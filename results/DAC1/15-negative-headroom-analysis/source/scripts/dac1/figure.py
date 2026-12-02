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
ax.set(xlabel='Prespecified development source pair',ylabel='Selected terminal physical proxy (px; lower is better)',xticks=x,title='PushT offset100: same16 candidates, different scores');ax.grid(axis='y',alpha=.2);ax.legend(ncol=2,fontsize=9);fig.text(.12,.015,'Evaluator-only25-step replays;8 contexts, one seed. This is not closed-loop success.',fontsize=9);fig.tight_layout(rect=(0,.035,1,1));fig.savefig(OUT/'development-headroom.png',dpi=160);plt.close(fig)
print(OUT/'development-headroom.png')
