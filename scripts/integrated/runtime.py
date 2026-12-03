"""Development-only continuation harness; unchanged frozen model/NGC/action map.

Generalized CEM uses the source recurrence, with all means scored and best
retention. Privileged selection is explicit and never used by U/G.
"""
import json,os,time,hashlib
from pathlib import Path
import numpy as np
import torch
from pusht_runtime import (ROOT,load_model,load_graph,Cost,new_env,ReplayPushT,
    info_for,expand,input_hash,inverse,effective,encode,ngc_scores,normalize)
from prior import FrozenPrior
OUT=Path(os.environ['IEC_PROFILE_RUN_DIR'])
def write(path,data):
    Path(path).write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
def source(context):
    p=next((ROOT/'results/IntegratedStudyProfile').glob('*/'+context+'.npz'))
    x=np.load(p);return x['state'][0],x['state'][1],x['pixels'][0],x['pixels'][1]
def commands(a):
    a=np.asarray(a);return np.clip(inverse(a),-1,1).reshape(*a.shape[:-2],a.shape[-2]*5,2)
def margins(states,goal):
    s=np.asarray(states);pos=np.linalg.norm(s[...,:4]-goal[:4],axis=-1)
    ang=np.abs((s[...,4]-goal[4]+np.pi)%(2*np.pi)-np.pi)
    return np.maximum(pos/20,ang/(np.pi/9)),pos,ang
class Harness:
    def __init__(self):
        self.model=load_model();self.ngc=load_graph();self.cost=Cost(self.model,self.ngc)
        self.prior=FrozenPrior(self.model)
    @torch.inference_mode()
    def search(self,info,generator,directory,horizon=25,budget=9001,mode='U',current=None,goal=None):
        assert horizon in (25,50,75) and budget>=61 and mode in ('U','G')
        directory=Path(directory);directory.mkdir(parents=True,exist_ok=False);started=time.process_time()
        blocks=horizon//5;mean=torch.zeros(1,blocks,10);std=torch.ones_like(mean);prior_info=None
        if mode=='G':
            assert horizon==25
            mu,sg,pr=self.prior.predict(current,goal);mean=mu.detach().clone()
            np.savez_compressed(directory/'prior.npz',mu=mu.numpy().copy(),sigma=sg.numpy().copy())
            prior_info={k:v for k,v in pr.items() if not isinstance(v,np.ndarray)}
        start_rng=generator.get_state().numpy().copy();populations=[(budget-1)//30+(i<(budget-1)%30) for i in range(30)]
        means=[];stds=[];actions=[];scores=[];pred=[];pred5=[];pred25=[];elite_counts=[];infos={}
        for n in populations:
            if n not in infos:infos[n]=expand(info,n)
            means.append(mean[0].numpy().copy());stds.append(std[0].numpy().copy())
            a=torch.randn(1,n,blocks,10,generator=generator)*std[:,None]+mean[:,None];a[:,0]=mean
            c=self.cost.get_cost(infos[n],a);assert torch.isfinite(c).all()
            assert infos[n]['predicted_emb'].shape[2]==info['pixels'].shape[1]+blocks
            real_history=int(info['pixels'].shape[1]);rollout=infos[n]['predicted_emb'][0]
            pred5.append(rollout[:,real_history].numpy().copy());pred25.append(rollout[:,real_history+4].numpy().copy())
            k=max(2,round(.1*n));idx=torch.topk(c,k=k,dim=1,largest=False).indices
            elite=a[torch.arange(1)[:,None].expand(-1,k),idx]
            actions.append(a[0].numpy().copy());scores.append(c[0].numpy().copy());pred.append(self.cost.last.copy());elite_counts.append(k)
            mean=elite.mean(dim=1);std=elite.std(dim=1)
        mean_info=expand(info,1);ms=float(self.cost.get_cost(mean_info,mean[:,None])[0,0]);mp=self.cost.last[0].copy()
        mp5=mean_info['predicted_emb'][0,0,real_history].numpy().copy();mp25=mean_info['predicted_emb'][0,0,real_history+4].numpy().copy()
        flat=np.concatenate(actions);sc=np.concatenate(scores);z=np.concatenate(pred);final=mean[0].numpy().copy()
        winner=-1 if ms<=sc.min() else int(np.argmin(sc));winner_plan=final if winner==-1 else flat[winner]
        # Fixed pool: retained best, next distinct predicted elites (four total),
        # final mean, then earliest distinct source-order candidates to eight.
        ids=[];seen=set()
        def add(j):
            p=final if j==-1 else flat[j];key=commands(p).tobytes()
            if key not in seen:seen.add(key);ids.append(int(j))
        add(winner)
        for j in np.argsort(sc,kind='stable'):
            add(int(j))
            if len(ids)>=4:break
        add(-1)
        for j in range(len(flat)):
            if len(ids)>=8:break
            add(j)
        assert len(ids)==8
        plans=np.asarray([final if j==-1 else flat[j] for j in ids]);predicted=np.asarray([mp if j==-1 else z[j] for j in ids]);costs=np.asarray([ms if j==-1 else sc[j] for j in ids])
        all5=np.concatenate(pred5);all25=np.concatenate(pred25)
        prefix5=np.asarray([mp5 if j==-1 else all5[j] for j in ids]);prefix25=np.asarray([mp25 if j==-1 else all25[j] for j in ids])
        assert np.array_equal(commands(plans[0]),commands(winner_plan))
        np.savez_compressed(directory/'search.npz',scores=sc,means=means,stds=stds,populations=populations,elite_counts=elite_counts,mean=final,mean_score=ms,rng_start=start_rng,rng_end=generator.get_state().numpy(),selected=winner_plan)
        np.savez_compressed(directory/'shortlist.npz',plans=plans,predicted=predicted,predicted_prefix5=prefix5,predicted_prefix25=prefix25,scores=costs,source_indices=ids,best=0)
        history=int(info['pixels'].shape[1]);encode_batches=len(infos)+1
        report=dict(cpu_seconds=time.process_time()-started,horizon_actions=horizon,sequence_scores=budget,future_latent_transitions=budget*blocks,history_frames=history,world_model_image_encodings=encode_batches*(history+1),world_model_encoder_calls=2*encode_batches,predictor_forward_batches=31*blocks,input_sha256=input_hash(info),best_score=float(min(ms,sc.min())),mean_score=ms,winner_source_index=winner,prior=prior_info,mode=mode)
        write(directory/'search.json',report)
        return plans,predicted,costs,report
    @torch.inference_mode()
    def physical_pool(self,env,plans,goal_image,directory):
        began=time.process_time();snap=env.replay_state();e=ReplayPushT(reset_seed=0)
        traces=[];hits=[];images=[];restoration=0.;simulation=0.;rendering=0.
        for u in commands(plans):
            t=time.process_time();e.restore_replay(snap);restoration+=time.process_time()-t
            trace=[e._get_obs()];flags=[];t=time.process_time()
            for action in u:
                _,_,done,_,_=e.step(action);trace.append(e._get_obs());flags.append(bool(done))
            simulation+=time.process_time()-t;traces.append(trace);hits.append(flags)
            t=time.process_time();images.append(e.render());rendering+=time.process_time()-t
        e.close();t=time.process_time();z=encode(self.model,images);gz=encode(self.model,[goal_image])[0];encoding=time.process_time()-t
        t=time.process_time();E=ngc_scores(self.ngc,z,gz);ngc_time=time.process_time()-t
        states=np.asarray(traces);J,_,_=margins(states[:,-1],env.goal_state)
        directory=Path(directory);directory.mkdir(parents=True,exist_ok=False)
        np.savez_compressed(directory/'pool.npz',states=states,success=hits,actual=z,goal_z=gz,E=E,J=J,goal_state=env.goal_state,executed_commands=commands(plans))
        report=dict(cpu_seconds=time.process_time()-began,plans=len(plans),physics_actions=int(len(plans)*plans.shape[-2]*5),restoration_cpu=restoration,simulation_cpu=simulation,render_cpu=rendering,encoding_cpu=encoding,ngc_cpu=ngc_time,privileged=True,continues_after_candidate_first_hit=True)
        write(directory/'pool.json',report);return E,J,report
    def episode(self,context,mode,seed,directory,horizon=25,prefix=25,budget_mode='query',selector='P',fixed_prefix=None,history_actions=None):
        directory=Path(directory);directory.mkdir(parents=True,exist_ok=False);began=time.process_time();start,goal,_,goal_image=source(context)
        env=new_env(start,goal);frames=[env.render()];states=[env._get_obs()];actions=[];hits=[];queries=[];self.prior.goal=None
        gen=torch.Generator().manual_seed(seed);first_hit=None
        def execute(us):
            nonlocal first_hit
            for u in us:
                if len(actions)>=200 or first_hit is not None:break
                _,_,done,_,_=env.step(u);actions.append(u.copy());states.append(env._get_obs());frames.append(env.render());hits.append(bool(done))
                if done:first_hit=len(actions)
        if history_actions is not None:
            assert len(history_actions)%5==0 and len(history_actions)<200
            execute(np.asarray(history_actions))
        starting_action=len(actions)
        if fixed_prefix is not None:execute(np.asarray(fixed_prefix))
        prefix_steps=len(actions)-starting_action
        while len(actions)<200 and first_hit is None:
            t=len(actions);q=len(queries);info=info_for(frames,actions,goal_image)
            budget=9001 if budget_mode=='query' else (1801 if q<8 else 1800)
            plans,pred,scores,record=self.search(info,gen,directory/f'q{q:02d}',horizon,budget,mode,frames[-1],goal_image)
            chosen=0;pool=None
            if selector!='P':
                assert selector in ('E','J')
                E,J,pool=self.physical_pool(env,plans,goal_image,directory/f'q{q:02d}'/'physical')
                chosen=int(np.argmin(E if selector=='E' else J))
            execute(commands(plans[chosen])[:prefix])
            record.update(query=q,at_action=t,executed=len(actions)-t,chosen_shortlist_index=chosen,selector=selector,privileged_pool=pool)
            queries.append(record);write(directory/'queries.json',queries)
            # Save incrementally, preserving complete evidence after any resource stop.
            np.savez_compressed(directory/'trajectory.npz',states=states,actions=np.asarray(actions),success=hits,goal_state=goal,frame_indices=np.arange(0,len(frames),5),history_frames=np.asarray(frames)[::5])
            print('QUERY',directory.name,q,'actions',len(actions),'hit',first_hit,flush=True)
        M,pos,ang=margins(states,goal)
        np.savez_compressed(directory/'trajectory.npz',states=states,actions=np.asarray(actions),success=hits,goal_state=goal,frame_indices=np.arange(0,len(frames),5),history_frames=np.asarray(frames)[::5])
        result=dict(context=context,mode=mode,seed=seed,horizon=horizon,execution_prefix=prefix,budget_mode=budget_mode,selector=selector,privileged=selector!='P',starting_action=starting_action,fixed_prefix_actions=prefix_steps,native_success=first_hit is not None,first_hit=first_hit,actions=len(actions),queries=len(queries),terminal_margin=float(M[-1]),minimum_margin=float(M.min()),terminal_position_error=float(pos[-1]),terminal_angle_error=float(ang[-1]),sequence_scores=sum(q['sequence_scores'] for q in queries),future_latent_transitions=sum(q['future_latent_transitions'] for q in queries),cpu_seconds=time.process_time()-began)
        write(directory/'episode.json',result);env.close();print('EPISODE',json.dumps(result),flush=True);return result
