"""New initial contexts; evaluator-only physical replay after plans are fixed."""
import argparse,json,os,time,hashlib
from pathlib import Path
import numpy as np
import torch
from pusht_runtime import ROOT,load_model,load_graph,Cost,new_env,info_for,replay,ngc_scores,commands,expand
from prior import FrozenPrior
from diagnostics import native
from core import Stream,combine,features,FEATURES
p=argparse.ArgumentParser();p.add_argument('--pairs',type=int,nargs='+',required=True);args=p.parse_args();OUT=Path(os.environ['IEC_LGP5_RUN_DIR'])
split=json.loads((ROOT/'research/LGP5/SPLIT.json').read_text());inp=next(p.parent for p in (ROOT/'results/LGP5').glob('*/inputs.json'));model=load_model();graph=load_graph();results=[]
for pair in args.pairs:
    began=time.process_time();d=OUT/f'pair-{pair}';d.mkdir();data=np.load(inp/f'pair-{pair}.npz');env=new_env(data['state'][0],data['state'][1]);frame=env.render();info=info_for([frame],[],data['pixels'][1]);prior=FrozenPrior(model);mu,sg,pr=prior.predict(frame,data['pixels'][1]);cost=Cost(model,graph);streams={}
    assert pair==35
    original=ROOT/'results/LGP5/06-prospective-contexts/pair-35'
    for mode in ('U','G'):
        for seed in split['stream_seeds']:
            f=dict(np.load(original/f'{mode}{seed}.npz'));s=Stream(cost,info,mu if mode=='G' else torch.zeros_like(mu),seed=seed)
            s.records=[(f['actions'][300*i:300*(i+1)],f['scores'][300*i:300*(i+1)],np.zeros((300,192),np.float32)) for i in range(30)]
            s.means=[torch.from_numpy(m[None].copy()) for m in f['means']];s.stds=[torch.from_numpy(v[None].copy()) for v in f['stds']];s.rng=[torch.from_numpy(v.copy()) for v in f['rng']];s.mean=s.means[-1];s.std=s.stds[-1];s.gen.set_state(s.rng[-1])
            for depth in (5,10,15,20,25,30):s.ends[depth]=(f[f'mean{depth}'],float(f[f'mean_score{depth}']),np.zeros(192,np.float32))
            for depth in (15,25):
                br=Stream(cost,info,torch.from_numpy(f[f'branch{depth}_mean'][None]),seed=seed);br.records=[(f[f'branch{depth}_actions'],f[f'branch{depth}_scores'],np.zeros((299,192),np.float32))];br.ends[1]=(f[f'branch{depth}_mean'],float(f[f'branch{depth}_mean_score']),np.zeros(192,np.float32));s.branches[depth]=br
            s.calls=9606  # Previously executed and charged in the interrupted run; no re-scoring here.
            os.link(original/f'{mode}{seed}.npz',d/f'{mode}{seed}.npz');streams[mode,seed]=s
    outputs={};cells=[]
    for cell,assignment in enumerate(split['seed_cells']):
        u=streams['U',assignment['U']];g=streams['G',assignment['G']];u2=streams['U',assignment['second_U']]
        pools={'U':[u.pool(30)],'G':[g.pool(30)],'UU':[u.pool(15),u2.pool(15,True)],'UG':[u.pool(15),g.pool(15,True)],'AU':[u.pool(25,True),g.pool(5)],'AG':[u.pool(5),g.pool(25,True)],'probe':[u.pool(5,with_mean=False),g.pool(5,with_mean=False)]}
        for method,pp in pools.items():
            out=combine(pp);assert out['budget']==(3000 if method=='probe' else 9001);outputs[f'cell{cell}/{method}']=out
        x=features(u,g,mu);cells.append(dict(cell=cell,seeds=assignment,features=x.tolist()))
    for (mode,seed),s in streams.items():
        for depth in (5,10,15,20,25,30):
            out=combine([s.pool(depth)]);ix=out['best'];out.update(plans=out['plans'][ix:ix+1],scores=out['scores'][ix:ix+1],predicted=out['predicted'][ix:ix+1],best=0);outputs[f'depth/{mode}{seed}/{depth}']=out
    unique=[];keys={};mapping={}
    for name,out in outputs.items():
        ix=[]
        for a in out['plans']:
            key=commands(a).tobytes()
            if key not in keys:keys[key]=len(unique);unique.append(a)
            ix.append(keys[key])
        mapping[name]=ix
    # Restore only missing latent diagnostics; original cached scores still choose all candidates.
    restored=[];restored_scores=[]
    with torch.inference_mode():
        for start in range(0,len(unique),16):
            chunk=np.asarray(unique[start:start+16]);score=cost.get_cost(expand(info,len(chunk)),torch.from_numpy(chunk)[None]);restored.append(cost.last.copy());restored_scores.extend(score[0].tolist())
    restored=np.concatenate(restored)
    for name,out in outputs.items():out['predicted']=restored[mapping[name]]
    max_score_difference=max(abs(float(score)-restored_scores[j]) for name,out in outputs.items() for score,j in zip(out['scores'],mapping[name]))
    # Bounded encoder batches; physical simulator outputs never returned to search.
    zs=[];states=[];flags=[];goalz=None
    for start in range(0,len(unique),16):
        sub=d/f'replay-{start//16:02d}';sub.mkdir();z,goalz,st,fl=replay(model,env,np.asarray(unique[start:start+16]),data['pixels'][1],sub);zs.append(z);states.append(st);flags.append(fl)
    z=np.concatenate(zs);tr=np.concatenate(states);flags=np.concatenate(flags);pos,ang,M=native(tr,env.goal_state);assert np.array_equal(M[:,1:]<1,flags);actualngc=ngc_scores(graph,z,goalz)
    summaries={}
    for name,out in outputs.items():
        ix=np.asarray(mapping[name]);best=out['best'];m=M[ix];truth=m[:,-1];error=np.linalg.norm(out['predicted']-z[ix],axis=1)
        summaries[name]=dict(best=int(best),unique_indices=ix.tolist(),budget=out['budget'],predicted_scores=out['scores'].tolist(),terminal_margins=truth.tolist(),minimum_margins=m.min(1).tolist(),native_hits=(m<1).any(1).tolist(),selected_margin=float(truth[best]),selected_hit=bool((m[best]<1).any()),best_available_margin=float(truth.min()),candidate_hits=int((m<1).any(1).sum()),selection_regret=float(truth[best]-truth.min()),selected_prediction_error=float(error[best]),selected_realized_ngc=float(actualngc[ix[best]]),selected_predicted_ngc=float(out['scores'][best]))
    np.savez_compressed(d/'plans.npz',plans=unique,prior_mean=mu.numpy(),prior_sigma=sg.numpy());pr.pop('current_latent');pr.pop('goal_latent');group=next(x['group'] for x in split['all_new_sources'] if x['pair_id']==pair)
    row=dict(pair=pair,group=group,feature_names=FEATURES,cells=cells,outputs=summaries,streams_model_scoring_sequences=sum(s.calls for s in streams.values()),physical_replay_candidates=len(unique),physical_replay_steps=25*len(unique),prior=pr,cpu_seconds=time.process_time()-began,observable_residual_available=False,recovery_from=str(original.relative_to(ROOT)),reused_model_scoring_sequences=38424,additional_recovery_diagnostic_sequences=len(unique),new_search_sequences=0,recovery_max_score_difference=max_score_difference,interrupted_unrecorded_replay_steps_upper_bound=400)
    (d/'context.json').write_text(json.dumps(row,indent=2,allow_nan=False)+'\n');results.append(row);env.close();print('CONTEXT',pair,group,'CPU',round(row['cpu_seconds'],3),'candidates',len(unique),flush=True)
(OUT/'contexts.json').write_text(json.dumps([dict(pair=x['pair'],group=x['group'],cpu_seconds=x['cpu_seconds']) for x in results],indent=2)+'\n')
