"""One unchanged CEM solve plus prospective candidate replay; no learner changes."""
import hashlib,importlib.metadata,json,os,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np,torch
from model_runtime import setup,load_model,transform,ROOT
torch.set_num_threads(1);torch.set_num_interop_threads(1);torch.manual_seed(42)
setup()
from gymnasium.spaces import Box
from stable_worldmodel.envs.two_room.env import TwoRoomEnv
from stable_worldmodel.planning.solver.cem import CEMSolver
from stable_worldmodel.planning.evaluator import ShootingCostEvaluator
from stable_worldmodel.planning.objective import GoalMSE

OUT=Path(os.environ['IEC_AB1_RUN_DIR'])
data=np.load(ROOT/'results/AB1/05-mapped-source-input-extraction/inputs.npz')
start=data['pos_agent'][0];goal=data['pos_agent'][-1]
mean=data['action_mean'];scale=data['action_scale']
env=TwoRoomEnv();env.reset(seed=42);env._set_state(start);env._set_goal_state(goal)
initial_image=env.render();goal_image=data['pixels'][-1]
model=load_model();objective=GoalMSE()

class AuditedCost(ShootingCostEvaluator):
    def __init__(self):
        super().__init__(model,objective);self.records=[]
    def get_cost(self,info,actions):
        t=time.process_time();scores=super().get_cost(info,actions)
        self.records.append({'actions':actions.detach().cpu().numpy().copy(),'predicted':info['predicted_emb'][...,-1,:].detach().cpu().numpy().copy(),'scores':scores.detach().cpu().numpy().copy(),'cpu':time.process_time()-t})
        if len(self.records)<=30:
            i=len(self.records)-1
            np.savez_compressed(OUT/f'cem-{i:02d}.npz',**{k:v for k,v in self.records[-1].items() if k!='cpu'})
            print('CEM',i,'cpu',self.records[-1]['cpu'],'best',float(scores.min()),flush=True)
        return scores

cost=AuditedCost();solver=CEMSolver(cost,batch_size=1,num_samples=300,var_scale=1.,n_steps=30,topk=30,device='cpu',seed=42)
solver.configure(action_space=Box(-1.,1.,shape=(1,2),dtype=np.float32),n_envs=1,config=SimpleNamespace(horizon=5,action_block=5))
pixels=transform(initial_image[None]);goal_pixels=transform(goal_image[None])
def info():return {'pixels':pixels[:,None],'goal':goal_pixels[:,None],'action':torch.zeros(1,1,10)}
def expanded(n):return {k:v[:,None].expand(1,n,*v.shape[1:]).clone() for k,v in info().items()}
with torch.inference_mode():
    t=time.process_time();wall=time.monotonic();answer=solver(info());solve_cpu=time.process_time()-t;solve_wall=time.monotonic()-wall
    assert len(cost.records)==30
    returned=answer['actions'][:,None]
    returned_score=cost.get_cost(expanded(1),returned)
    return_record=cost.records[-1]
    plans=np.concatenate([cost.records[0]['actions'][0,:4],returned.numpy()[0]],axis=0)
    predicted=np.concatenate([cost.records[0]['predicted'][0,:4],return_record['predicted'][0]],axis=0)
    pred_scores=np.concatenate([cost.records[0]['scores'][0,:4],returned_score.numpy()[0]])
    labels=['iteration0-candidate0','iteration0-candidate1','iteration0-candidate2','iteration0-candidate3','returned-mean']
    raw_commands=plans.reshape(5,25,2)*scale+mean
    effective=np.clip(raw_commands,-1.,1.).astype(np.float32)
    all_states=[];all_frames=[];rows=[]
    for i,actions in enumerate(raw_commands):
        scratch=TwoRoomEnv();scratch.reset(seed=42);scratch._set_state(start);scratch._set_goal_state(goal)
        states=[scratch.agent_position.numpy().copy()];frames=[scratch.render()];success=[]
        for action in actions:
            obs,reward,done,truncated,inf=scratch.step(action)
            states.append(scratch.agent_position.numpy().copy());frames.append(scratch.render());success.append(bool(done))
        all_states.append(np.stack(states));all_frames.append(np.stack(frames))
        rows.append({'label':labels[i],'terminal_error_px':float(np.linalg.norm(states[-1]-goal)),'terminal_success':success[-1],'any_step_success':any(success),'first_success_step':next((j+1 for j,x in enumerate(success) if x),None),'clipped_action_entries':int(np.sum(raw_commands[i]!=effective[i])),'strictly_outside_action_bounds':int(np.sum(np.abs(raw_commands[i])>1))})
    all_frames=np.stack(all_frames);all_states=np.stack(all_states)
    actual=model.encode({'pixels':transform(all_frames[:,-1])[:,None]})['emb'][:,0]
    zg=model.encode({'pixels':goal_pixels[:,None]})['emb'][0,0]
    actual_score=torch.sum((actual-zg)**2,dim=-1).numpy()
    prediction_error=np.linalg.norm(predicted-actual.numpy(),axis=1)
    # Same physical effective actions, separately diagnosed; original planner unchanged.
    normalized_effective=((effective-mean)/scale).reshape(1,5,5,10).astype(np.float32)
    effective_score=cost.get_cost(expanded(5),torch.from_numpy(normalized_effective)).numpy()[0]
    effective_pred=cost.records[-1]['predicted'][0]
    # Re-evaluate the subset together and individually to expose batching roundoff.
    batch_score=cost.get_cost(expanded(5),torch.from_numpy(plans[None])).numpy()[0]
    single_scores=np.array([float(cost.get_cost(expanded(1),torch.from_numpy(plans[i:i+1][None]))[0,0]) for i in range(5)])
    batch_difference=float(np.max(np.abs(batch_score-single_scores)))
    assert np.allclose(batch_score,single_scores,rtol=1e-5,atol=1e-4)
    # Independent repeated physical replay of the returned mean.
    scratch=TwoRoomEnv();scratch.reset(seed=42);scratch._set_state(start);scratch._set_goal_state(goal)
    repeat=[scratch.agent_position.numpy().copy()]
    for a in raw_commands[-1]:scratch.step(a);repeat.append(scratch.agent_position.numpy().copy())
    assert np.array_equal(np.stack(repeat),all_states[-1])

for i,row in enumerate(rows):
    row.update(predicted_score=float(pred_scores[i]),actual_latent_score=float(actual_score[i]),prediction_error_norm=float(prediction_error[i]),effective_action_predicted_score=float(effective_score[i]),effective_action_prediction_error_norm=float(np.linalg.norm(effective_pred[i]-actual.numpy()[i])),physical_normalized_cost=row['terminal_error_px']/224.)
j=np.array([r['physical_normalized_cost'] for r in rows]);c=actual_score.astype(float);chat=pred_scores.astype(float)
alpha=float(np.max(np.abs(j-c)));e=float(np.max(np.abs(chat-c)));delta=max(0.,float(chat[-1]-chat.min()))
regret=float(j[-1]-j.min());bound=2*(alpha+e)+delta
# Classical squared-norm perturbation bound on this finite subset.
normgoal=np.linalg.norm(actual.numpy()-zg.numpy(),axis=1)
square_bounds=prediction_error*(2*normgoal+prediction_error)
assert np.all(np.abs(chat-c)<=square_bounds+1e-3)
all_min=min(float(r['scores'].min()) for r in cost.records[:30])
result={'scope':'single prospective development pair, one initial solve; five fixed evaluator sequences','source_episode':26,'start_step':50,'goal_step':75,'pair_seed':0,'planner_seed':42,'cem':{'samples':300,'iterations':30,'elites':30,'horizon_blocks':5,'action_block':5},'solve_cpu_seconds':solve_cpu,'solve_wall_seconds':solve_wall,'candidate_records':9000,'replayed_candidates':5,'rows':rows,'returned_predicted_gap_vs_sampled_pool':max(0.,float(chat[-1]-all_min)),'best_sampled_predicted_score':all_min,'batch_single_score_max_difference':batch_difference,'repeated_simulator_states_identical':True,'ngc_margins':'not applicable: published LeWM squared-L2 fallback, no graph used','finite_subset_comparison':{'alpha':alpha,'e':e,'delta':delta,'actual_normalized_regret':regret,'upper_bound':bound,'bound_is_population_certificate':False},'squared_norm_bound':square_bounds.tolist(),'torch_threads':torch.get_num_threads(),'interop_threads':torch.get_num_interop_threads()}
np.savez_compressed(OUT/'diagnostics.npz',normalized_plans=plans,raw_commands=raw_commands,effective_actions=effective,predicted_terminal=predicted,effective_action_predicted_terminal=effective_pred,actual_terminal=actual.numpy(),goal_latent=zg.numpy(),predicted_scores=pred_scores,actual_scores=actual_score,states=all_states,frames=all_frames,initial_image=initial_image,goal_image=goal_image)
(OUT/'diagnostics.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
