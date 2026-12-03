"""Independent archive arithmetic and execution-prefix audit; no new experiment.

Run serially through the guarded runner with --audit after scientific execution.
Reconstructs random draws and CEM statistics from saved RNG/distributions and
scores. It does not assert that stored model scores equal physical value.
"""
import hashlib,json,os,time
from pathlib import Path
import numpy as np
import torch
from engine import js
from pusht_runtime import ROOT,MEAN,SCALE
torch.set_num_threads(1)
BASE=ROOT/'results/IntegratedStudyCampaign';OUT=Path(os.environ['IEC_PROFILE_RUN_DIR'])

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def close(a,b):assert np.allclose(a,b,rtol=1e-5,atol=1e-5),(np.max(np.abs(np.asarray(a)-np.asarray(b))))
def commands(a):
    # Independent scaler arithmetic, including the two float32 assignment
    # roundings in sklearn's in-place inverse transform; then native bounds.
    a=np.asarray(a,dtype=np.float32)
    out=(a.reshape(-1,2).astype(np.float64)*SCALE).astype(np.float32)
    out=(out.astype(np.float64)+MEAN).astype(np.float32)
    return np.clip(out,-1,1).reshape(*a.shape[:-2],a.shape[-2]*5,2)

manifest=json.loads((ROOT/'research/IntegratedStudy/Campaign/JOB_MANIFEST.json').read_text())
completed=[];pending=[];episodes=0;queries=0;updates=0;hashes=0
for job in manifest['jobs']:
    task=BASE/'tasks'/job['id'];mark=task/'DONE.json'
    if not mark.exists():pending.append(job['id']);continue
    row=json.loads(mark.read_text());assert row['job']==job
    for name,digest in row['sha256'].items():assert sha(task/name)==digest;hashes+=1
    completed.append(job['id'])
    if job['kind']=='pool' and (task/'pool.json').exists():
        pool=json.loads((task/'pool.json').read_text())
        if pool['status']=='active':
            cp=np.load(task/'candidate-pool.npz');pr=np.load(task/'prefixes.npz');physical=np.load(task/'physical/pool.npz')
            assert pool['choices']['E']==int(np.argmin(cp['realized_ngc']))
            assert pool['choices']['J']==int(np.argmin(cp['native_terminal_margin']))
            last=physical['states'][:,-1];goal=physical['goal_state']
            native=np.maximum(np.sqrt(np.sum((last[:,:4]-goal[:4])**2,axis=1))/20,np.abs((last[:,4]-goal[4]+np.pi)%(2*np.pi)-np.pi)/(np.pi/9))
            close(native,cp['native_terminal_margin'])
            for label in ('U','G','E','J'):
                assert np.array_equal(pr[label],commands(cp['plans'][pool['choices'][label]]))
                assert hashlib.sha256(pr[label].tobytes()).hexdigest()==pool['prefix_hashes'][label]
                assert pool['canonical'][label]==next(k for k in ('U','G','E','J') if np.array_equal(pr[k],pr[label]))
            udir=task/'U-search' if job['role']=='development' else BASE/'tasks'/f"e{job['episode']}-U-442/episode/q02"
            assert np.array_equal(np.load(udir/'search.npz')['rng_start'],np.load(task/'G-search/search.npz')['rng_start'])
            for label,directory in [('U',udir),('G',task/'G-search')]:assert np.array_equal(pr[label],commands(np.load(directory/'shortlist.npz')['plans'][0]))
    for episode in sorted(task.rglob('episode.json')):
        d=episode.parent;rec=json.loads(episode.read_text());tr=np.load(d/'trajectory.npz');qs=json.loads((d/'queries.json').read_text())
        actions=tr['actions'];states=tr['states'];hits=tr['success'].astype(bool)
        assert len(actions)==rec['actions'] and len(states)==len(actions)+1 and len(hits)==len(actions)
        pos=np.sqrt(np.sum((states[:,:4]-tr['goal_state'][:4])**2,axis=1))
        angle=np.abs((states[:,4]-tr['goal_state'][4]+np.pi)%(2*np.pi)-np.pi)
        margin=np.maximum(pos/20,angle/(np.pi/9))
        assert np.array_equal(margin[1:]<1,hits)
        assert bool(hits.any())==rec['native_success']
        first=int(np.flatnonzero(hits)[0]+1) if hits.any() else None
        assert first==rec['first_hit']
        if first is not None:assert len(actions)==first
        else:assert len(actions)==200
        close(margin[-1],rec['terminal_margin']);close(margin.min(),rec['minimum_margin'])
        assert len(qs)==rec['queries']
        assert sum(q['sequence_scores'] for q in qs)==rec['sequence_scores']
        assert rec['context']==f"e{job['episode']}" and rec['seed']==job['seed']
        generators=[torch.Generator().manual_seed(rec['seed']+i) for i in range(2)]
        for q in qs:
            query=d/f"q{q['query']:02d}";portfolio=(query/'portfolio-complete.json').exists()
            sh=np.load(query/('source/shortlist.npz' if portfolio else 'shortlist.npz'))
            selected=int(q['original_source_best_index']) if portfolio else q['chosen_shortlist_index']
            assert np.array_equal(actions[q['at_action']:q['at_action']+q['executed']],commands(sh['plans'][selected])[:q['executed']])
            search=np.load(query/('source/search.npz' if portfolio else 'search.npz'))
            if not portfolio:
                assert torch.equal(generators[0].get_state(),torch.from_numpy(search['rng_start'].copy()))
                generators[0].set_state(torch.from_numpy(search['rng_end'].copy()))
            else:
                assert q['sequence_scores']==9001 and np.array_equal(search['iteration_start'],[0]*15+[1]*15)
                at=0
                for start in range(2):
                    if rec['mode']=='UG' and start==1:mean=torch.from_numpy(np.load(query/'prior.npz')['mu'].copy())
                    else:mean=torch.zeros(1,5,10)
                    std=torch.ones_like(mean)
                    for iteration in range(15):
                        n=299 if start==1 and iteration==14 else 300
                        draw=torch.randn(1,n,5,10,generator=generators[start])*std[:,None]+mean[:,None];draw[:,0]=mean
                        assert np.array_equal(draw[0].numpy(),search['actions'][at:at+n])
                        cost=search['scores'][at:at+n];elite=torch.topk(torch.from_numpy(cost.copy()),30,largest=False).indices
                        values=draw[:,elite];mean=values.mean(1);std=values.std(1)
                        reference=values[0].numpy().astype(np.float64)
                        close(reference.mean(0),mean[0].numpy());close(reference.std(0,ddof=1),std[0].numpy())
                        at+=n;updates+=1
                    assert np.array_equal(mean[0].numpy(),search['means'][start])
                    assert np.array_equal(std[0].numpy(),search['final_stds'][start])
                    assert torch.equal(generators[start].get_state(),torch.from_numpy(search['rng_states'][start].copy()))
                assert at==8999
                scores=np.r_[search['mean_scores'],search['scores']];winner=int(np.argmin(scores));source_index=winner-2 if winner>=2 else -1-winner
                assert int(search['winner_source'])==source_index
                close(sh['scores'][selected],scores[winner])
            queries+=1
        episodes+=1
    for mark in sorted(task.rglob('COMPLETE.json')):
        record=json.loads(mark.read_text())
        if 'identity' not in record or 'budget' not in record['identity']:continue
        d=mark.parent;ident=record['identity'];s=np.load(d/'search.npz');sh=np.load(d/'shortlist.npz')
        gen=torch.Generator();gen.set_state(torch.from_numpy(s['rng_start'].copy()));offset=0;selected_plan=None;best=float('inf');best_index=None
        for i,(n,k) in enumerate(zip(s['populations'],s['elite_counts'])):
            n,k=int(n),int(k);m=s['means'][i];sd=s['stds'][i]
            assert k==max(2,round(.1*n))
            draw=torch.randn(1,n,*m.shape,generator=gen)*torch.from_numpy(sd)[None,None]+torch.from_numpy(m)[None,None]
            draw[:,0]=torch.from_numpy(m)
            costs=s['scores'][offset:offset+n];elite=torch.topk(torch.from_numpy(costs.copy()),k,largest=False).indices.numpy()
            values=draw[0].numpy()[elite].astype(np.float64)
            mean=values.sum(0)/k
            variance=((values-mean)**2).sum(0)/(k-1)
            next_mean=s['means'][i+1] if i+1<len(s['means']) else s['mean']
            close(mean,next_mean)
            if i+1<len(s['stds']):close(np.sqrt(variance),s['stds'][i+1])
            j=int(np.argmin(costs))
            if float(costs[j])<best:best=float(costs[j]);selected_plan=draw[0,j].numpy().copy();best_index=offset+j
            offset+=n;updates+=1
        assert offset+1==ident['budget'] and torch.equal(gen.get_state(),torch.from_numpy(s['rng_end'].copy()))
        if float(s['mean_score'])<=best:best=float(s['mean_score']);selected_plan=s['mean'];best_index=-1
        assert np.array_equal(s['selected'],selected_plan)
        assert np.array_equal(commands(sh['plans'][0]),commands(selected_plan))
        close(sh['scores'][0],best)
        assert int(sh['source_indices'][0])==best_index
    print('AUDITED',job['id'],flush=True)

ledger=[json.loads(x) for x in (BASE/'runs.jsonl').read_text().splitlines()]
used=sum(x.get('cpu_seconds',0) for x in ledger if x['event'] in ('finished','allowance'))
assert used<=648000
report=dict(completed_jobs=completed,pending_jobs=pending,episodes=episodes,queries=queries,cem_updates_reconstructed=updates,artifact_hashes_checked=hashes,charged_cpu_before_current_audit=used,
    qualifications=['Archive arithmetic and actual execution-prefix audit, not a new outcome experiment.','Unchanged native hit rule verified independently from stored physical states.','The global ledger includes previous attempts; current audit CPU is appended by its supervisor.','Source portfolios are reconstructed from episode seeds, independent-start recurrence, all saved actions/scores and final RNG states.'])
js(OUT/'audit-records.json',report)
