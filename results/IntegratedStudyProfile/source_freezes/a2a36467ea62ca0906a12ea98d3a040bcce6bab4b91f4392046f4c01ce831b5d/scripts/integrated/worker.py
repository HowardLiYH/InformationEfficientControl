"""One serial scientific worker; all entry points bounded by run.py."""
import argparse,json,time
import numpy as np
import torch
from runtime import *
p=argparse.ArgumentParser();p.add_argument('task',choices=['regression','prefixes','continuations','episode','horizons','physics']);p.add_argument('--context',default='D0');p.add_argument('--mode',default='U');p.add_argument('--prefix-name',default='U');p.add_argument('--prefix',type=int,default=25);p.add_argument('--budget-mode',default='query');p.add_argument('--selector',default='P');p.add_argument('--seeds',default='7442,7443,7444,7445,7446,7447,7448,7449');a=p.parse_args()
h=Harness();start,goal,_,goal_image=source(a.context)
def initial():
    e=new_env(start,goal);frames=[e.render()];actions=[];return e,frames,actions,info_for(frames,actions,goal_image)
if a.task=='regression':
    import pusht_runtime as old
    e,frames,actions,info=initial();s=old.solver_for(h.cost);s.torch_gen.manual_seed(442)
    op,oz,oc,ob,oreport=old.search(h.cost,s,info,OUT/'original')
    np_,nz,nc,nreport=h.search(info,torch.Generator().manual_seed(442),OUT/'generalized')
    old_data=np.load(OUT/'original/search.npz');new_data=np.load(OUT/'generalized/search.npz')
    assert np.array_equal(old_data['scores'].ravel(),new_data['scores'])
    assert np.array_equal(old.commands(op[ob])[0],commands(np_[0]))
    assert float(old_data['mean_score'])==float(new_data['mean_score'])
    # Complete simulator replay, with both already executed and future actions.
    us=commands(np_[0]);before=e.replay_state()
    for u in us[:5]:e.step(u)
    snap=e.replay_state();reference=[]
    for u in us[5:]:e.step(u);reference.append(e._get_obs())
    r=ReplayPushT(reset_seed=0);r.restore_replay(snap);repeated=[]
    for u in us[5:]:r.step(u);repeated.append(r._get_obs())
    assert np.array_equal(reference,repeated)
    write(OUT/'audit.json',dict(exact_original_scores=True,exact_retained_commands=True,exact_mean_score=True,complete_restore_exact=True,native_threshold_source='references/DAC1/runtime/stable_worldmodel/envs/pusht/pusht.py'))
    e.close();r.close()
elif a.task=='prefixes':
    e,frames,actions,info=initial();selected={};reports={}
    for mode in ('U','G'):
        plans,pred,scores,r=h.search(info,torch.Generator().manual_seed(442),OUT/mode,mode=mode,current=frames[-1],goal=goal_image)
        selected[mode]=commands(plans[0]);reports[mode]=r
    fallback=None
    if np.array_equal(selected['U'],selected['G']):
        mu=np.load(OUT/'G/prior.npz')['mu'][0];selected['G']=commands(mu);fallback='prior-mean'
        if np.array_equal(selected['U'],selected['G']):
            candidates=np.load(OUT/'U/shortlist.npz')['plans']
            selected['G']=next(commands(x) for x in candidates if not np.array_equal(commands(x),selected['U']));fallback='first-distinct-fixed-shortlist'
    np.savez_compressed(OUT/'prefixes.npz',**selected)
    write(OUT/'prefixes.json',dict(context=a.context,planner_seed=442,selection_uses_physical_outcomes=False,fallback=fallback,input_sha256=input_hash(info),prefix_hashes={k:hashlib.sha256(v.tobytes()).hexdigest() for k,v in selected.items()}));e.close()
elif a.task=='continuations':
    path=next((ROOT/'results/IntegratedStudyProfile').glob('*/prefixes.npz'));fixed=np.load(path)[a.prefix_name]
    for seed in map(int,a.seeds.split(',')):
        h.episode('D0',a.mode,seed,OUT/f'{a.prefix_name}-then-{a.mode}-{seed}',fixed_prefix=fixed)
elif a.task=='episode':
    h.episode(a.context,a.mode,442,OUT/'episode',prefix=a.prefix,budget_mode=a.budget_mode,selector=a.selector)
elif a.task=='horizons':
    e,frames,actions,info=initial();base=None
    for later in (False,True):
        if later:
            hit=None
            for u in commands(base):
                _,_,done,_,_=e.step(u);actions.append(u.copy());frames.append(e.render())
                if done:hit=len(actions);break
            if hit is not None:
                write(OUT/'later-history-unavailable.json',dict(native_first_hit=hit,reason='prospective prefix already solves the task; no post-success native replan'))
                break
            info=info_for(frames,actions,goal_image)
        for H in (25,50,75):
            plans,_,_,r=h.search(info,torch.Generator().manual_seed(442),OUT/f'{"later" if later else "initial"}-H{H}',horizon=H)
            if not later and H==25:base=plans[0].copy()
    e.close()
elif a.task=='physics':
    e,frames,actions,info=initial();rows=[]
    for H in (25,50,75):
        gen=torch.Generator().manual_seed(442);mean=torch.zeros(1,H//5,10);std=torch.ones_like(mean);best=float('inf');d=OUT/f'H{H}';d.mkdir()
        for i,n in enumerate((30,30,1)):
            if n==1:plans=mean[0].numpy()[None]
            else:
                x=torch.randn(1,n,H//5,10,generator=gen)*std[:,None]+mean[:,None];x[:,0]=mean;plans=x[0].numpy()
            E,J,record=h.physical_pool(e,plans,goal_image,d/f'iteration{i}')
            np.savez_compressed(d/f'iteration{i}'/'proposals.npz',plans=plans,mean=mean.numpy(),std=std.numpy())
            rows.append(dict(horizon=H,iteration=i,**record));best=min(best,float(J.min()))
            if n>1:
                ix=torch.topk(torch.from_numpy(J),k=3,largest=False).indices;elite=torch.from_numpy(plans)[ix];mean=elite.mean(0,keepdim=True);std=elite.std(0,keepdim=True)
        write(d/'summary.json',dict(horizon=H,plans=61,best_native_terminal_margin=best,privileged=True,profile_only=True))
    write(OUT/'physics.json',rows);e.close()
