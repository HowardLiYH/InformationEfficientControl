"""Independent arithmetic on saved evidence; no world-model inference or training."""
import hashlib,json,os
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_DAC1_RUN_DIR']);report={}
inputs=next(p.parent for p in (ROOT/'results/DAC1').glob('*/inputs.json'));meta=np.load(inputs/'metadata.npz');mean=meta['action_mean'];scale=meta['action_scale'];records=[];native_checks=0;max_ngc=0.
graph=np.load(ROOT/'cache/DAC1/ngc-graph.npz');nodes=graph['nodes'].astype(np.float64);n=len(nodes);distance=np.zeros((n,n),np.float32);distance[np.tril_indices(n)]=graph['lower'];distance+=np.tril(distance,-1).T;distance[graph['upper_i'],graph['upper_j']]=graph['upper_values']
graphreport=json.loads(next((ROOT/'results/DAC1').glob('*/graph.json')).read_text());assert hashlib.sha256(distance.tobytes()).hexdigest()==graphreport['full_distance_float32_sha256']
def independent_ngc(q,g):
    dg=np.sqrt(((nodes-g)**2).sum(1));gi=np.argsort(dg,kind='stable')[:15];out=[]
    for z in q:
        dz=np.sqrt(((nodes-z)**2).sum(1));zi=np.argsort(dz,kind='stable')[:15];direct=np.linalg.norm(z-g)
        out.append(direct if direct<=min(dz[zi[14]],dg[gi[14]]) else min(dz[i]+float(distance[i,j])+dg[j] for i in zi[:4] for j in gi[:4]))
    return np.array(out)
for p in sorted((ROOT/'results/DAC1').glob('*/pair-*/labels.npz')):
    context=json.loads((p.parent/'context.json').read_text());s=np.load(p.parent/'search.npz');short=np.load(p.parent/'shortlist.npz');r=np.load(p.parent/'replays.npz');labels=np.load(p)
    # Match sklearn's float32 in-place affine operations independently.
    u=short['plans'].reshape(-1,2).copy();u*=scale;u+=mean;u=np.clip(u,-1,1).reshape(16,25,2);assert np.array_equal(u,r['executed_commands'])
    idx=short['source_indices'];flat=s['actions'].reshape(-1,5,10);assert len(set(u[i].tobytes() for i in range(16)))==16
    for k,j in enumerate(idx):assert np.array_equal(short['plans'][k],s['mean'] if j==-1 else flat[j])
    best=int(short['best']);assert np.isclose(short['scores'][best],min(s['scores'].min(),s['mean_score']),rtol=1e-5,atol=1e-4)
    state=r['states'][:,1:];goal=r['goal_state'];pos=np.linalg.norm(state[...,:4]-goal[:4],axis=-1);angle=abs((state[...,4]-goal[4]+np.pi)%(2*np.pi)-np.pi);assert np.array_equal((pos<20)&(angle<np.pi/9),r['success']);native_checks+=pos.size
    ref=independent_ngc(r['actual'].astype(float),r['goal_z'].astype(float));error=float(abs(ref-labels['actual_scores']).max());max_ngc=max(error,max_ngc);assert error<2e-3,(p,error)
    records.append(dict(pair=context['pair'],stage=context['stage'],effective_actions_exact=True,retention_matches_full_search=True,native_success_exact=True,ngc_float64_reference_max_difference=error))
report.update(context_checks=records,native_transition_checks=native_checks,ngc_max_reference_difference=max_ngc,graph_packed_roundtrip_exact=True)
# Metric-band attainability independently checks the closed-form robust criterion.
rng=np.random.default_rng(23);max_violation=0.
for _ in range(100):
    k=5;f=rng.normal(size=(k,4));A=rng.normal(size=(4,4));V=np.eye(4)+A.T@A;L=np.linalg.cholesky(V);v=np.linalg.solve(L,f.T).T;t=np.c_[v,np.eye(k)/np.sqrt(2)];radius=np.linalg.norm(t[:,None]-t[None,:],axis=-1)*rng.random();s=rng.normal(size=k)
    for j in range(k):
        e=radius[:,j];violation=float((abs(e[:,None]-e[None,:])-radius).max());max_violation=max(max_violation,violation);assert violation<1e-12
        assert np.allclose(e-e[j],radius[:,j])
    U=(s[:,None]-s[None,:]+radius).max(1)
    for i in range(k):
        j=int(np.argmax(s[i]-s+radius[i]));e=radius[:,j];assert np.isclose(s[i]+e[i]-(s+e).min(),U[i])
report.update(metric_band_fixtures=100,metric_max_roundoff_violation=max_violation,all_checks_passed=True,claim='Independent arithmetic/source checks, not independent population replication or originality certification.')
(OUT/'verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
