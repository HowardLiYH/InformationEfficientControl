"""Readable final figure of saved results; no controller or model execution."""
import json
import os
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_AB3_RUN_DIR'])
d=json.loads(next((ROOT/'results/AB3').glob('*/analysis.json')).read_text())
episodes=d['episodes']+[json.loads(p.read_text()) for p in (ROOT/'results/AB3').glob('*/ngc-cell.json')]
methods=['B1-mean','B1-best','B2-mean','B2-best','NGC-B1-best']
counts=np.array([[sum(r['success'] for r in episodes if r['pair']==p and r['method']==m) for m in methods] for p in range(7)])
fig,ax=plt.subplots(figsize=(8,5.2));ax.imshow(counts,vmin=0,vmax=2,cmap='YlGn',aspect='auto')
for y in range(7):
 for x in range(5):ax.text(x,y,f'{counts[y,x]}/2',ha='center',va='center',fontsize=13,color='white' if counts[y,x]==2 else '#17282e')
ax.set_xticks(range(5),['B1\nmean','B1\nbest','B2\nmean','B2\nbest','NGC\nB1 best'])
ax.set_yticks(range(7),[f'Pair {p}'+(' (new)' if p>=5 else '') for p in range(7)])
ax.axhline(4.5,color='#26363f',linewidth=2);ax.set_title('Actual closed-loop successes by source pair',pad=12)
fig.text(.5,.025,'Two planner seeds per pair; source-distribution cases, not certified training holdouts.',ha='center',fontsize=9)
fig.tight_layout(rect=[0,.055,1,1]);fig.savefig(OUT/'matched-success.png',dpi=180);fig.savefig(OUT/'matched-success.pdf');plt.close(fig)
(OUT/'figure-data.json').write_text(json.dumps({'methods':methods,'success_counts':counts.tolist(),'denominator_per_cell':2,'layout_only_change':True},indent=2)+'\n')
print('Final figure rendered from unchanged saved episode outcomes.')
