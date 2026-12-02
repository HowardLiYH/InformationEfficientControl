"""Post-hoc metric-validity check on existing replays; never changes the gate."""
import json,os
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_DAC1_RUN_DIR']);base=next((ROOT/'results/DAC1').glob('*/headroom.json')).parent;rows=[]
# Native body centroid: area-weighted centers of the two source rectangles.
centroid=np.array([0.,(3600*15+2700*75)/6300])
for p in sorted(base.glob('pair-*/context.json')):
    ctx=json.loads(p.read_text());r=np.load(p.parent/'replays.npz');goal=r['goal_state'].astype(float);states=r['states'][:,-1];goal_centroid=goal[2:4]+np.array([[np.cos(goal[4]),-np.sin(goal[4])],[np.sin(goal[4]),np.cos(goal[4])]])@centroid
    indices={k:ctx['selections'][k] for k in ('ngc_predicted','ngc_center','ngc_response','ngc_realized')};indices['physical_proxy_oracle']=int(np.argmin(r['physical']));selections={}
    for k,i in indices.items():
        selections[k]=dict(index=i,native_joint_position_error=float(np.linalg.norm(states[i,:4]-goal[:4])),native_angular_error=float(abs((states[i,4]-goal[4]+np.pi)%(2*np.pi)-np.pi)),physical_proxy=float(r['physical'][i]),any_step_native_hit=bool(r['success'][i].any()))
    rows.append(dict(pair=ctx['pair'],physical_proxy_at_exact_goal=float(np.linalg.norm(goal[:2]-goal_centroid)),selections=selections))
summary={k:{m:float(np.mean([r['selections'][k][m] for r in rows])) for m in ('native_joint_position_error','native_angular_error','physical_proxy')} for k in rows[0]['selections']}
report=dict(post_hoc=True,new_rollouts=0,frozen_gate_unchanged=True,rows=rows,mean_metrics=summary,metric_limitation='Published workload proxy includes pusher-to-block distance, so it can be nonzero at the exact image goal. Lower proxy is not automatically closer to native joint position/angle success.')
(OUT/'native-goal-audit.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
