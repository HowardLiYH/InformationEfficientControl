"""Attributed PRISM initialization only; keep inherited NGC/CEM recurrence."""
import ast,importlib.util,time
import numpy as np
import torch
from types import SimpleNamespace
from gymnasium.spaces import Box
from pusht_runtime import ROOT,CEMSolver,MEAN,SCALE
SRC=ROOT/'references/LGP2/prism'
tree=ast.parse((SRC/'prism_mppi.py').read_text());fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='pog_fusion')
ns={'torch':torch};exec(compile(ast.Module(body=[fn],type_ignores=[]),'pinned_prism_pog','exec'),ns);pog_fusion=ns['pog_fusion']
spec=importlib.util.spec_from_file_location('lgp2_source_head',SRC/'prior_head.py');source=importlib.util.module_from_spec(spec);spec.loader.exec_module(source)
METHODS=('P0','P1','P2')

class FrozenPrior:
    def __init__(self,model):
        ckpt=torch.load(ROOT/'references/LGP2/prior_head_pusht.pt',map_location='cpu',weights_only=True)
        assert np.array_equal(ckpt['scaler_mean'],MEAN) and np.array_equal(ckpt['scaler_scale'],SCALE)
        self.model=model;self.head=source.PriorHead(**ckpt['config']).eval().requires_grad_(False);self.head.load_state_dict(ckpt['state_dict'],strict=True);self.goal=None
    @torch.inference_mode()
    def encode(self,image):
        assert image.dtype==np.uint8 and image.shape==(224,224,3)
        t=torch.from_numpy(image).permute(2,0,1)[None].float().div_(255.)
        t=(t-torch.tensor([.485,.456,.406])[None,:,None,None])/torch.tensor([.229,.224,.225])[None,:,None,None]
        return self.model.projector(self.model.encoder(t,interpolate_pos_encoding=True).last_hidden_state[:,0])
    @torch.inference_mode()
    def predict(self,current,goal):
        began=time.process_time();encodings=1 if self.goal is not None else 2
        if self.goal is None:self.goal=self.encode(goal)
        z=self.encode(current);mu,sigma=self.head(z,self.goal);mu=mu.reshape(1,5,10);sigma=sigma.reshape(1,5,10)
        assert torch.isfinite(mu).all() and torch.isfinite(sigma).all() and (sigma>=.05).all()
        return mu,sigma,dict(cpu_seconds=time.process_time()-began,image_encodings=encodings,head_inferences=1,current_latent=z.numpy(),goal_latent=self.goal.numpy())

class GuidedCEM(CEMSolver):
    def __init__(self,*args,mode,**kwargs):
        super().__init__(*args,**kwargs);assert mode in METHODS;self.mode=mode;self.prior_mean=None;self.prior_sigma=None
    def set_prior(self,mu,sigma):self.prior_mean=mu;self.prior_sigma=sigma
    def init_action_distrib(self,n_envs,actions=None):
        mean,std=super().init_action_distrib(n_envs,actions)
        if self.mode!='P0':
            assert self.prior_mean is not None and self.prior_sigma is not None
            mu=self.prior_mean.to(mean).expand_as(mean);sg=self.prior_sigma.to(std).expand_as(std)
            if self.mode=='P1':mean=mu
            else:mean,std=pog_fusion(mean,std,mu,sg,.05)
        self.initial_mean=mean.detach().clone();self.initial_std=std.detach().clone()
        return mean,std

def solver_for(cost,mode):
    s=GuidedCEM(cost,mode=mode,batch_size=1,num_samples=300,var_scale=1,n_steps=30,topk=30,device='cpu',seed=42)
    s.configure(action_space=Box(-1,1,shape=(1,2),dtype=np.float32),n_envs=1,config=SimpleNamespace(horizon=5,action_block=5));return s
