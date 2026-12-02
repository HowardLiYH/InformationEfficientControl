"""Frozen PushT, source CEM/history/NGC, effective actions and retained shortlist."""
import ast, importlib.util, json, sys, time, types, hashlib
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import torch
from sklearn.preprocessing import StandardScaler
from pusht_model import ROOT, setup, load_model, transform
torch.set_num_threads(1);torch.set_num_interop_threads(1);torch.manual_seed(42)
setup()
sys.modules['stable_worldmodel.envs'].__path__.insert(0,str(ROOT/'references/DAC1/runtime/stable_worldmodel/envs'))
_pkg=types.ModuleType('stable_worldmodel.envs.pusht');_pkg.__path__=[str(ROOT/'references/DAC1/runtime/stable_worldmodel/envs/pusht')];sys.modules[_pkg.__name__]=_pkg
from stable_worldmodel.planning.evaluator import ShootingCostEvaluator
from stable_worldmodel.planning.objective import GoalMSE
from stable_worldmodel.planning.solver.cem import CEMSolver
from stable_worldmodel.planning.solver.solver import Solver
from gymnasium.spaces import Box
sys.modules['stable_worldmodel.planning.solver'].Solver=Solver

def module(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

ReplayPushT=module('dac1_author_pusht','references/DAC1/pusht_replay.py').ReplayPushT
HistoryCostEvaluator=module('dac1_author_history','references/AB4/ngc/history.py').HistoryCostEvaluator
NGCCost=module('dac1_author_ngc','references/ApplicationBridge/ngc/ngc/cost.py').NGCCost
INPUT=next((p.parent for p in (ROOT/'results/DAC1').glob('*/inputs.json')),ROOT/'results/DAC1/02-prospective-source-inputs')
meta=np.load(INPUT/'metadata.npz');MEAN,SCALE=meta['action_mean'],meta['action_scale']
SCALER=StandardScaler();SCALER.mean_=MEAN;SCALER.scale_=SCALE;SCALER.var_=SCALE**2;SCALER.n_features_in_=2

def inverse(a):
    a=np.asarray(a,dtype=np.float32);return SCALER.inverse_transform(a.reshape(-1,2).copy()).reshape(a.shape)
def normalize(a):
    a=np.asarray(a,dtype=np.float32);return SCALER.transform(a.reshape(-1,2).copy()).reshape(a.shape)
def effective(a):return normalize(np.clip(inverse(a),-1,1))
def commands(a):return np.clip(inverse(a),-1,1).reshape(-1,25,2)

def new_env(start,goal):
    e=ReplayPushT(reset_seed=0);e.reset();s=start.copy();s[-2:]=0;e._set_state(s);e._set_goal_state(goal.copy());return e

def info_for(frames,actions,goal):
    # Source HistoryPolicy records every completed five-step action block.
    t=len(actions);assert t%5==0 and len(frames)==t+1
    ids=list(range(max(0,t-10),t+1,5))
    d={'pixels':transform(np.asarray(frames)[ids])[None], 'goal':transform(goal[None])[:,None], 'action':torch.zeros(1,1,10)}
    if len(ids)>1:d['history_action']=torch.from_numpy(normalize(np.asarray(actions)[ids[0]:t]).reshape(1,len(ids)-1,10))
    return d

def expand(info,n):return {k:v[:,None].expand(1,n,*v.shape[1:]).clone() for k,v in info.items()}
def input_hash(info):return hashlib.sha256(b''.join(k.encode()+v.numpy().tobytes() for k,v in sorted(info.items()))).hexdigest()

class Cost(HistoryCostEvaluator):
    def __init__(self,model,objective):super().__init__(model,objective);self.records=[];self.recording=False
    def get_cost(self,info,actions):
        a=actions.detach().numpy().copy();score=super().get_cost(info,torch.from_numpy(effective(a)))
        self.last=info['predicted_emb'][0,:,-1].numpy().copy()
        if self.recording:self.records.append((a[0],score[0].numpy().copy(),self.last.copy()))
        return score

def solver_for(cost):
    s=CEMSolver(cost,batch_size=1,num_samples=300,var_scale=1,n_steps=30,topk=30,device='cpu',seed=42)
    s.configure(action_space=Box(-1,1,shape=(1,2),dtype=np.float32),n_envs=1,config=SimpleNamespace(horizon=5,action_block=5));return s

@torch.inference_mode()
def search(cost,solver,info,directory):
    directory=Path(directory);directory.mkdir(parents=True,exist_ok=False);began=time.process_time()
    cost.records=[];cost.recording=True;mean=solver(info)['actions'][0].numpy();cost.recording=False
    assert len(cost.records)==30
    ms=float(cost.get_cost(expand(info,1),torch.from_numpy(mean[None,None]))[0,0]);mp=cost.last[0].copy()
    a=np.stack([r[0] for r in cost.records]);s=np.stack([r[1] for r in cost.records]);z=np.concatenate([r[2] for r in cost.records])
    flat=a.reshape(-1,5,10);sc=s.ravel();order=np.argsort(sc,kind='stable')
    idx=[];seen=set()
    def add(j):
        plan=mean if j==-1 else flat[j];key=commands(plan).tobytes()
        if key not in seen:seen.add(key);idx.append(j)
    for j in order:
        add(int(j))
        if len(idx)==8:break
    add(-1)
    for j in range(9000):
        if len(idx)==16:break
        add(j)
    assert len(idx)==16
    plans=np.array([mean if j==-1 else flat[j] for j in idx]);pred=np.array([mp if j==-1 else z[j] for j in idx]);scores=np.array([ms if j==-1 else sc[j] for j in idx])
    winner=-1 if ms<=sc.min() else int(np.argmin(sc));winner_plan=mean if winner==-1 else flat[winner]
    best=idx.index(winner) if winner in idx else next(k for k,v in enumerate(plans) if np.array_equal(commands(v),commands(winner_plan)))
    assert np.isclose(scores[best],min(ms,sc.min()),rtol=1e-5,atol=1e-4)
    np.savez_compressed(directory/'search.npz',actions=a,scores=s,mean=mean,mean_score=ms,rng_state=solver.torch_gen.get_state().numpy())
    np.savez_compressed(directory/'shortlist.npz',plans=plans,predicted=pred,scores=scores,source_indices=idx,best=best)
    report=dict(cpu_seconds=time.process_time()-began,model_scoring_sequences=9001,ngc_or_l2_objective_scores=9001,mean_score=ms,best_score=float(scores[best]),best_index=best,optimization_residual=float(scores[best]-min(ms,sc.min())),source_indices=idx,history_frames=int(info['pixels'].shape[1]),input_sha256=input_hash(info))
    (directory/'search.json').write_text(json.dumps(report,indent=2)+'\n');cost.records=[]
    return plans,pred,scores,best,report

def reuse_search(source,solver,info,directory):
    import os
    source=Path(source);directory=Path(directory);directory.mkdir(parents=True,exist_ok=False)
    report=json.loads((source/'search.json').read_text());assert report['input_sha256']==input_hash(info)
    data=np.load(source/'shortlist.npz');state=np.load(source/'search.npz')['rng_state'];solver.torch_gen.set_state(torch.from_numpy(state))
    for name in ('search.npz','shortlist.npz'):os.link(source/name,directory/name)
    report.update(reused_from=str(source.relative_to(ROOT)),actual_new_model_scoring_sequences=0,logical_model_scoring_sequences=9001)
    (directory/'search.json').write_text(json.dumps(report,indent=2)+'\n')
    return data['plans'],data['predicted'],data['scores'],int(data['best']),report

# Execute only the author's pure geometric definitions, without dataset imports.
source=ROOT/'references/AB3/ngc/analysis/physical.py';tree=ast.parse(source.read_text())
keep=[]
for n in tree.body:
    if isinstance(n,ast.FunctionDef) and n.name in ('tee_geometry','tee_centroids','block_displacement','distance','wrap'):keep.append(n)
    elif isinstance(n,ast.Assign) and any(isinstance(x,ast.Name) and x.id.startswith('TEE_') for x in ast.walk(n.targets[0])):keep.append(n)
from scipy.spatial.distance import cdist
physical_ns={'np':np,'cdist':cdist};exec(compile(ast.Module(body=keep,type_ignores=[]),str(source),'exec'),physical_ns)
def physical(states,goal):return physical_ns['distance']('pusht',{'state':np.atleast_2d(states)},{'state':goal[None]})[:,0]

@torch.inference_mode()
def encode(model,images):return model.encode({'pixels':transform(np.asarray(images))[:,None]})['emb'][:,0].numpy()
def ngc_scores(ngc,z,g):
    with torch.inference_mode():return ngc({'predicted_emb':torch.as_tensor(z,dtype=torch.float32)[None,:,None], 'goal_emb':torch.as_tensor(g,dtype=torch.float32)[None,None]}).numpy()[0]

@torch.inference_mode()
def replay(model,env,plans,goal_image,directory):
    snap=env.replay_state();e=ReplayPushT(reset_seed=0);frames=[];states=[];flags=[]
    for actions in commands(plans):
        e.restore_replay(snap);trace=[e._get_obs()];success=[]
        for u in actions:
            _,_,done,_,_=e.step(u);trace.append(e._get_obs());success.append(bool(done))
        frames.append(e.render());states.append(trace);flags.append(success)
    states=np.asarray(states);flags=np.asarray(flags);z=encode(model,frames);goal_z=encode(model,[goal_image])[0]
    np.savez_compressed(Path(directory)/'replays.npz',states=states,success=flags,pixels=frames,actual=z,goal_z=goal_z,physical=physical(states[:,-1],env.goal_state),goal_state=env.goal_state,executed_commands=commands(plans))
    e.close();return z,goal_z,states,flags

def load_graph():
    g=np.load(ROOT/'cache/DAC1/ngc-graph.npz');n=len(g['nodes']);distance=np.zeros((n,n),np.float32);distance[np.tril_indices(n)]=g['lower'];distance+=np.tril(distance,-1).T;distance[g['upper_i'],g['upper_j']]=g['upper_values']
    return NGCCost(g['nodes'],distance,15,4)
