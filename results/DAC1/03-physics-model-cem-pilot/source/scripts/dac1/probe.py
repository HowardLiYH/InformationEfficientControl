"""Source-faithfulness and CPU pilot on development pair0; no evaluation outcomes."""
import json,os,time,hashlib
from pathlib import Path
import numpy as np
import torch,pymunk,pygame,shapely
from pusht_runtime import *
OUT=Path(os.environ['IEC_DAC1_RUN_DIR']);d=np.load(INPUT/'pair-0.npz');goal=d['state'][1];e=new_env(d['state'][0],goal)
report={'pymunk':pymunk.version,'pygame':pygame.version.ver,'shapely':shapely.__version__,'numerical_threads':torch.get_num_threads(),'interop_threads':torch.get_num_interop_threads()}
report['rest_start_state_difference']=(e._get_obs()-np.r_[d['state'][0,:5],0,0]).tolist()
delta=np.abs(e.render().astype(int)-d['pixels'][0].astype(int));report['initial_source_render_pixel_max_difference']=int(delta.max());report['initial_source_render_mean_abs_difference']=float(delta.mean())
assert e.shapes[int(e.variation_space['block']['shape'].value)]=='T'
commands0=np.random.default_rng(0).uniform(-1,1,(25,2)).astype(np.float32)
snap=e.replay_state();trace=[]
for u in commands0:e.step(u);trace.append(e._get_obs())
e.restore_replay(snap);trace2=[]
for u in commands0:e.step(u);trace2.append(e._get_obs())
assert np.array_equal(trace,trace2);report['complete_contact_replay_bitwise_exact']=True
for s in trace:
    native,_=e.eval_state(goal,s);pos=np.linalg.norm(s[:4]-goal[:4]);ang=abs((s[4]-goal[4]+np.pi)%(2*np.pi)-np.pi);assert bool(native)==bool(pos<20 and ang<np.pi/9)
a=np.random.default_rng(1).normal(size=(16,5,10)).astype(np.float32)*3
assert np.max(np.abs(inverse(effective(a))-np.clip(inverse(a),-1,1)))<2e-7
report['effective_action_and_native_threshold_checks']=True
model=load_model();e.restore_replay(snap);image=e.render();began=time.process_time()
with torch.inference_mode():
    z=encode(model,[image,d['pixels'][1]]);single=encode(model,[image])[0]
assert np.allclose(single,z[0],atol=1e-4,rtol=1e-5)
report['two_frame_encode_cpu_seconds']=time.process_time()-began;report['batch_single_max_difference']=float(np.max(abs(single-z[0])))
# One complete unchanged source CEM budget to estimate deployed cost.
cost=Cost(model,GoalMSE());solver=solver_for(cost)
plans,pred,scores,best,s=search(cost,solver,info_for([image],[],d['pixels'][1]),OUT/'l2-pilot')
report['full_l2_search']=s
# Probe history mode with executed blocks; no planner search or physical outcomes selected.
frames=[image];acts=[]
for u in commands0:e.step(u);frames.append(e.render());acts.append(u)
ctx=info_for(frames,acts,d['pixels'][1]);assert ctx['pixels'].shape[1]==3
expected=normalize(commands0[15:25]).reshape(1,2,10);assert np.array_equal(ctx['history_action'].numpy(),expected)
with torch.inference_mode():cost.get_cost(expand(ctx,1),torch.from_numpy(plans[best:best+1][None]))
report['history_three_frames_two_real_action_blocks']=True
np.savez_compressed(OUT/'audit.npz',source_pixels=d['pixels'],initial_render=image,replay1=trace,replay2=trace2,goal=goal,predicted=pred,scores=scores)
(OUT/'probe.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
