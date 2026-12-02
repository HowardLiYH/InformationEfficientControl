"""Reconstruct saved metrics, exact scaler arithmetic, and scientific figure."""
import hashlib,json,os
from pathlib import Path
import numpy as np,torch
from sklearn.preprocessing import StandardScaler
from model_runtime import setup,ROOT
torch.set_num_threads(1);torch.set_num_interop_threads(1);setup()
from stable_worldmodel.envs.two_room.env import TwoRoomEnv
out=Path(os.environ['IEC_AB1_RUN_DIR']);pilot=ROOT/'results/AB1/08-actual-planning-query-pilot'
d=np.load(pilot/'diagnostics.npz');inputs=np.load(ROOT/'results/AB1/05-mapped-source-input-extraction/inputs.npz')
records=json.loads((pilot/'diagnostics.json').read_text());checks={};all_best=float('inf')
for i in range(30):
    p=np.load(pilot/f'cem-{i:02d}.npz');assert p['actions'].shape==(1,300,5,10);assert p['predicted'].shape==(1,300,192)
    reference=((p['predicted'].astype(float)-d['goal_latent'].astype(float))**2).sum(axis=-1)
    assert np.allclose(reference,p['scores'],rtol=1e-6,atol=1e-4)
    all_best=min(all_best,float(p['scores'].min()))
checks['all_9000_scores_recomputed_from_saved_terminal_latents']=True
physical=np.linalg.norm(d['states'][:,-1]-inputs['pos_agent'][-1],axis=1)
assert np.allclose(physical,[r['terminal_error_px'] for r in records['rows']],rtol=1e-6)
checks['physical_terminal_errors_recomputed']=True
scaler=StandardScaler();scaler.mean_=inputs['action_mean'];scaler.scale_=inputs['action_scale'];scaler.var_=scaler.scale_**2;scaler.n_features_in_=2
source_commands=scaler.inverse_transform(d['normalized_plans'].reshape(-1,2).copy()).reshape(5,25,2)
checks['manual_inverse_vs_source_sklearn_max_difference']=float(np.max(np.abs(source_commands-d['raw_commands'])))
source_states=[]
for commands in source_commands:
    env=TwoRoomEnv();env.reset(seed=42);env._set_state(inputs['pos_agent'][0]);env._set_goal_state(inputs['pos_agent'][-1]);states=[env.agent_position.numpy().copy()]
    for action in commands:env.step(action);states.append(env.agent_position.numpy().copy())
    source_states.append(np.stack(states))
source_states=np.stack(source_states)
checks['source_scaler_replay_vs_pilot_max_state_difference']=float(np.max(np.abs(source_states-d['states'])))
checks['source_scaler_terminal_errors_px']=np.linalg.norm(source_states[:,-1]-inputs['pos_agent'][-1],axis=1).tolist()
checks['source_scaler_terminal_success']=(np.linalg.norm(source_states[:,-1]-inputs['pos_agent'][-1],axis=1)<16).tolist()
checks['strict_saturation_counts']=(np.abs(source_commands)>1).sum(axis=(1,2)).tolist()
checks['misnamed_raw_field']='pilot clipped_action_entries includes float32 conversion differences; use strictly_outside_action_bounds / strict_saturation_counts for clipping'
checks['returned_sampled_pool_gap']=float(d['predicted_scores'][-1]-all_best)
checks['original_score_minimizer_in_evaluated_subset']=int(np.argmin(d['predicted_scores']))
checks['actual_score_minimizer_in_evaluated_subset']=int(np.argmin(d['actual_scores']))
checks['physical_error_minimizer_in_evaluated_subset']=int(np.argmin(physical))
checks['effective_action_score_minimizer_in_evaluated_subset']=int(np.argmin([r['effective_action_predicted_score'] for r in records['rows']]))
checks['returned_latent_error_reduction_fraction']=1-records['rows'][-1]['effective_action_prediction_error_norm']/records['rows'][-1]['prediction_error_norm']
np.savez_compressed(out/'source_scaler_reference.npz',source_commands=source_commands,source_states=source_states)
(out/'audit.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps(checks,indent=2),flush=True)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
plt.rcParams.update({'font.size': 9, 'axes.titlesize': 10, 'axes.labelsize': 9})
fig,ax=plt.subplots(1,3,figsize=(14.4,5.2),layout='constrained')
colors=['#64748b','#d97706','#16a34a','#0ea5e9','#7c3aed'];labels=['C0','C1','C2','C3','Returned']
ax[0].imshow(d['initial_image'])
for i in range(5):
    ax[0].plot(d['states'][i,:,0],d['states'][i,:,1],color=colors[i],lw=2,label=labels[i]);ax[0].scatter(*d['states'][i,-1],color=colors[i],s=22)
goal=inputs['pos_agent'][-1];ax[0].add_patch(Circle(goal,16,fill=False,color='black',ls='--'));ax[0].scatter(*goal,c='black',marker='*',s=80)
ax[0].set(xlim=(55,175),ylim=(135,25),title='Same candidate commands, physical replay',xlabel='x (px)',ylabel='y (px)');ax[0].legend(fontsize=8,loc='upper left')
x=np.arange(5);w=.26
ax[1].bar(x-w,d['predicted_scores'],w,label='Predicted commands',color='#93c5fd');ax[1].bar(x,d['actual_scores'],w,label='Actual terminal encoding',color='#334155');ax[1].bar(x+w,[r['effective_action_predicted_score'] for r in records['rows']],w,label='Predict effective actions',color='#fbbf24')
ax[1].set(xticks=x,xticklabels=labels,ylabel='Squared latent goal distance',title='Predicted score versus realized score');ax[1].legend(fontsize=8)
ax[2].bar(x-.17,[r['prediction_error_norm'] for r in records['rows']],.34,label='Original commands',color='#93c5fd');ax[2].bar(x+.17,[r['effective_action_prediction_error_norm'] for r in records['rows']],.34,label='Effective clipped actions',color='#fbbf24')
ax[2].set(xticks=x,xticklabels=labels,ylabel='Terminal latent error norm',title='Interface diagnostic; planner unchanged');ax[2].legend(fontsize=8)
fig.suptitle('AB1 development pilot: one TwoRoom pair, fixed candidate subset\nNot a benchmark success rate; frozen model and original planner',fontsize=11)
fig.savefig(out/'planning_diagnostics.png',dpi=180);plt.close(fig)
