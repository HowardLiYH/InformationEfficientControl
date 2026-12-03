"""Frozen-model campaign engine with atomic, restartable CEM/episode records.

Source recurrence/actions/history are imported unchanged. Physical continuations
are evaluator-only. No learner or adaptive allocation is introduced.
"""
import hashlib,json,os,pickle,time
from pathlib import Path
import numpy as np
import torch
from runtime import Harness as ProfileHarness, commands, margins, source
from pusht_runtime import ROOT, new_env, ReplayPushT, info_for, expand, input_hash, encode, ngc_scores


def atomic(path, data, binary=False):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True);tmp=path.with_suffix(path.suffix+'.tmp')
    with tmp.open('wb' if binary else 'w') as f:
        f.write(data);f.flush();os.fsync(f.fileno())
    os.replace(tmp,path)
    fd=os.open(path.parent,os.O_RDONLY)
    try:os.fsync(fd)
    finally:os.close(fd)


def js(path,obj):atomic(path,json.dumps(obj,indent=2,allow_nan=False)+'\n')
def dump(path,obj):atomic(path,pickle.dumps(obj,protocol=5),True)
def restore(path):return pickle.loads(Path(path).read_bytes())
def npz(path,**values):
    import io
    b=io.BytesIO();np.savez_compressed(b,**values);atomic(path,b.getvalue(),True)


class PlannedInterruption(RuntimeError):pass


class Engine(ProfileHarness):
    @torch.inference_mode()
    def physical_values(self,env,plans,goal_image,objective):
        assert objective in ('FN','FE');started=time.process_time();snap=env.replay_state();e=ReplayPushT(reset_seed=0)
        terminal=[];minimum=[];hits=[];images=[]
        for us in commands(plans):
            e.restore_replay(snap);trace=[];flags=[]
            for u in us:
                _,_,done,_,_=e.step(u);trace.append(e._get_obs());flags.append(done)
            m,_,_=margins(np.asarray(trace),env.goal_state)
            terminal.append(m[-1]);minimum.append(m.min());hits.append(any(flags))
            if objective=='FE':images.append(e.render())
        e.close()
        if objective=='FE':values=ngc_scores(self.ngc,encode(self.model,images),encode(self.model,[goal_image])[0])
        else:values=np.asarray(minimum,dtype=np.float64)
        return values,dict(cpu_seconds=time.process_time()-started,terminal_margin=terminal,minimum_margin=minimum,native_hit=hits,physics_actions=len(plans)*plans.shape[1]*5)

    @torch.inference_mode()
    def search(self,info,generator,directory,horizon=25,budget=9001,mode='U',current=None,goal=None,
               env=None,objective='P',iterations=30,interrupt_after=None):
        assert horizon in range(5,76,5) and mode in ('U','G') and objective in ('P','FN','FE','GW')
        assert budget-1>=2*iterations
        self.cost.objective=self.ngc
        target_record=None
        if objective=='GW':
            from waypoint import Waypoints,TargetNGC
            if not hasattr(self,'waypoints'):self.waypoints=Waypoints(self.ngc)
            target,target_record=self.waypoints.choose(encode(self.model,[current])[0],encode(self.model,[goal])[0])
            self.cost.objective=TargetNGC(self.ngc,target)
        d=Path(directory);d.mkdir(parents=True,exist_ok=True);began=time.process_time();blocks=horizon//5
        identity=dict(input_sha256=input_hash(info),horizon=horizon,budget=budget,mode=mode,objective=objective,iterations=iterations)
        path=d/'journal.pkl'
        if path.exists():
            s=restore(path);assert s['identity']==identity
            generator.set_state(torch.from_numpy(s['rng'].copy()))
            if s['complete']:return self._finish(d,s,0.)
        else:
            mean=torch.zeros(1,blocks,10);std=torch.ones_like(mean);prior=None
            if mode=='G':
                assert horizon<=25
                mu,sg,rec=self.prior.predict(current,goal);mean=mu[:,:blocks].detach().clone()
                npz(d/'prior.npz',mu=mu.numpy().copy(),sigma=sg[:,:blocks].numpy().copy())
                prior={k:v for k,v in rec.items() if not isinstance(v,np.ndarray)}
            s=dict(target_record=target_record,identity=identity,mean=mean.numpy(),std=std.numpy(),next_iteration=0,
                   rng=generator.get_state().numpy().copy(),rng_start=generator.get_state().numpy().copy(),
                   means=[],stds=[],scores=[],populations=[],elite_counts=[],top=[],early=[],offset=0,
                   complete=False,cpu_seconds=0.,prior=prior)
            dump(path,s)
        infos={};real_history=int(info['pixels'].shape[1])
        def scored(a,n):
            if objective in ('P','GW'):
                if n not in infos:infos[n]=expand(info,n)
                c=self.cost.get_cost(infos[n],a).reshape(-1)
                z=infos[n]['predicted_emb'][0]
                # Aligned predictions: min(5,H) and min(25,H), never index past H.
                return c,self.cost.last.copy(),z[:,real_history].numpy().copy(),z[:,real_history+min(5,blocks)-1].numpy().copy()
            values,detail=self.physical_values(env,a[0].numpy(),goal,objective)
            return torch.from_numpy(values),np.empty((n,0)),np.empty((n,0)),np.empty((n,0))
        def entry(i,a,c,z,p5,p25):return dict(index=i,plan=a.copy(),score=float(c),z=z.copy(),p5=p5.copy(),p25=p25.copy())
        def unique(items,maximum):
            out=[];seen=set()
            for x in items:
                key=commands(x['plan']).tobytes()
                if key not in seen:out.append(x);seen.add(key)
                if len(out)==maximum:break
            return out
        for i in range(s['next_iteration'],iterations):
            n=(budget-1)//iterations+(i<(budget-1)%iterations)
            mean=torch.from_numpy(s['mean']);std=torch.from_numpy(s['std'])
            a=torch.randn(1,n,blocks,10,generator=generator)*std[:,None]+mean[:,None];a[:,0]=mean
            c,z,p5,p25=scored(a,n);assert torch.isfinite(c).all()
            k=max(2,round(.1*n));idx=torch.topk(c,k=k,largest=False).indices
            elite=a[:,idx];next_mean=elite.mean(1);next_std=elite.std(1)
            av=a[0].numpy();cv=c.numpy();order=np.argsort(cv,kind='stable')
            # Eight top distinct candidates suffice for the final fixed eight-plan pool.
            batch_top=unique([entry(s['offset']+int(j),av[j],cv[j],z[j],p5[j],p25[j]) for j in order],8)
            s['top']=unique(sorted(s['top']+batch_top,key=lambda x:(x['score'],x['index'])),8)
            if len(s['early'])<8:
                s['early']=unique(s['early']+[entry(s['offset']+j,av[j],cv[j],z[j],p5[j],p25[j]) for j in range(n)],8)
            s['means'].append(s['mean'][0].copy());s['stds'].append(s['std'][0].copy());s['scores'].append(cv.copy())
            s['populations'].append(n);s['elite_counts'].append(k);s['offset']+=n
            s['mean']=next_mean.numpy();s['std']=next_std.numpy();s['next_iteration']=i+1;s['rng']=generator.get_state().numpy().copy()
            s['cpu_seconds']+=time.process_time()-began;dump(path,s);began=time.process_time()
            if interrupt_after==i+1:raise PlannedInterruption(f'completed iteration {i+1}; resume from atomic journal')
        a=torch.from_numpy(s['mean'])[:,None];c,z,p5,p25=scored(a,1)
        s['final']=entry(-1,a[0,0].numpy(),c[0],z[0],p5[0],p25[0])
        winner=s['final'] if s['final']['score']<=s['top'][0]['score'] else s['top'][0]
        top=unique([winner]+s['top'],4);pool=unique(top+[s['final']]+s['early'],8)
        assert len(pool)==8
        s['pool']=pool;s['winner']=winner;s['complete']=True;s['rng']=generator.get_state().numpy().copy()
        s['cpu_seconds']+=time.process_time()-began;dump(path,s)
        return self._finish(d,s,time.process_time()-began)

    def _finish(self,d,s,new_cpu):
        pool=s['pool'];ident=s['identity'];plans=np.asarray([x['plan'] for x in pool]);pred=np.asarray([x['z'] for x in pool]);scores=np.asarray([x['score'] for x in pool])
        npz(d/'search.npz',scores=np.concatenate(s['scores']),means=s['means'],stds=s['stds'],populations=s['populations'],elite_counts=s['elite_counts'],mean=s['final']['plan'],mean_score=s['final']['score'],rng_start=s['rng_start'],rng_end=s['rng'],selected=s['winner']['plan'])
        npz(d/'shortlist.npz',plans=plans,predicted=pred,predicted_prefix5=[x['p5'] for x in pool],predicted_prefix25=[x['p25'] for x in pool],scores=scores,source_indices=[x['index'] for x in pool],best=0)
        report=dict(**ident,sequence_scores=ident['budget'],future_latent_transitions=ident['budget']*(ident['horizon']//5) if ident['objective'] in ('P','GW') else 0,
                    physics_candidate_actions=ident['budget']*ident['horizon'] if ident['objective'] not in ('P','GW') else 0,
                    target=s.get('target_record'),best_score=s['winner']['score'],mean_score=s['final']['score'],winner_source_index=s['winner']['index'],cpu_seconds=s['cpu_seconds'],prior=s['prior'],new_cpu_seconds=new_cpu)
        js(d/'search.json',report);return plans,pred,scores,report

    def episode(self,context,mode,seed,directory,horizon=25,prefix=25,budget_mode='query',objective='P',fixed_prefix=None,history_actions=None,budget_override=None,interrupt_query=None):
        d=Path(directory);d.mkdir(parents=True,exist_ok=True);began=time.process_time();start,goal,_,goal_image=source(context)
        env=new_env(start,goal);frames=[env.render()];states=[env._get_obs()];actions=[];hits=[];queries=[];self.prior.goal=None;gen=torch.Generator().manual_seed(seed)
        first_hit=None;starting_action=0;prefix_steps=0;charged_episode_cpu=0.;cpu_mark=began
        def execute(us):
            nonlocal first_hit
            for u in us:
                if len(actions)>=200 or first_hit is not None:break
                _,_,done,_,_=env.step(u);actions.append(u.copy());states.append(env._get_obs());frames.append(env.render());hits.append(bool(done))
                if done:first_hit=len(actions)
        identity=dict(context=context,mode=mode,seed=seed,horizon=horizon,prefix=prefix,budget_mode=budget_mode,objective=objective,budget_override=budget_override,
                      history_sha=hashlib.sha256(np.asarray(history_actions if history_actions is not None else []).tobytes()).hexdigest(),
                      prefix_sha=hashlib.sha256(np.asarray(fixed_prefix if fixed_prefix is not None else []).tobytes()).hexdigest())
        checkpoint=d/'episode-journal.pkl'
        if checkpoint.exists():
            saved=restore(checkpoint);assert saved['identity']==identity
            execute(saved['actions']);assert np.array_equal(states,saved['states']) and np.array_equal(hits,saved['hits'])
            assert input_hash(info_for(frames,actions,goal_image))==saved['input_sha256']
            charged_episode_cpu=saved.get('charged_episode_cpu',0.);queries=saved['queries'];gen.set_state(torch.from_numpy(saved['rng'].copy()));starting_action=saved['starting_action'];prefix_steps=saved['prefix_steps']
        else:
            if history_actions is not None:execute(np.asarray(history_actions))
            starting_action=len(actions)
            if fixed_prefix is not None:execute(np.asarray(fixed_prefix))
            prefix_steps=len(actions)-starting_action
        while len(actions)<200 and first_hit is None:
            t=len(actions);q=len(queries);info=info_for(frames,actions,goal_image);H=min(horizon,200-t)
            budget=budget_override or (9001 if budget_mode=='query' else (1801 if t//5<8 else 1800))
            plans,pred,scores,record=self.search(info,gen,d/f'q{q:02d}',H,budget,mode,frames[-1],goal_image,env,objective)
            execute(commands(plans[0])[:min(prefix,200-t)])
            record.update(query=q,at_action=t,executed=len(actions)-t);queries.append(record)
            charged_episode_cpu+=time.process_time()-cpu_mark;cpu_mark=time.process_time()
            dump(checkpoint,dict(charged_episode_cpu=charged_episode_cpu,identity=identity,actions=np.asarray(actions),states=np.asarray(states),hits=hits,queries=queries,rng=gen.get_state().numpy().copy(),starting_action=starting_action,prefix_steps=prefix_steps,input_sha256=input_hash(info_for(frames,actions,goal_image))))
            print('QUERY',d.name,q,'action',len(actions),'success',first_hit,'cpu',round(charged_episode_cpu,3),flush=True)
            if interrupt_query==len(queries):env.close();raise PlannedInterruption(f'completed episode query {q}; atomic recovery ready')
        M,pos,ang=margins(states,goal)
        npz(d/'trajectory.npz',states=states,actions=np.asarray(actions),success=hits,goal_state=goal,frame_indices=np.arange(0,len(frames),5),history_frames=np.asarray(frames)[::5])
        report=dict(**identity,starting_action=starting_action,fixed_prefix_actions=prefix_steps,native_success=first_hit is not None,first_hit=first_hit,actions=len(actions),queries=len(queries),terminal_margin=float(M[-1]),minimum_margin=float(M.min()),sequence_scores=sum(q['sequence_scores'] for q in queries),future_latent_transitions=sum(q['future_latent_transitions'] for q in queries),physics_candidate_actions=sum(q['physics_candidate_actions'] for q in queries),cpu_seconds=charged_episode_cpu+time.process_time()-cpu_mark,attempt_cpu_seconds=time.process_time()-began)
        js(d/'queries.json',queries);js(d/'episode.json',report);env.close();return report
