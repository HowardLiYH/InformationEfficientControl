"""Authorized lightweight fitting, independent algebra checks, calibration freeze."""
import hashlib,json,os,time
from pathlib import Path
import numpy as np
from calibration import fit,scores_and_scales
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_DAC2_RUN_DIR'])
# DAC2 explicitly authorizes fitting; the historical DAC1 gate remains failed.
def contexts(stage):
    paths=[]
    for p in (ROOT/('results/DAC1' if stage=='development' else 'results/DAC2')).glob('*/pair-*/context.json'):
        r=json.loads(p.read_text())
        if r['stage']==stage:paths.append((r['pair'],p.parent))
    paths.sort();return paths
dev=contexts('development');cal=contexts('calibration');assert [x[0] for x in dev]==list(range(8)) and [x[0] for x in cal]==list(range(8,17))
d=[np.load(p/'labels.npz') for _,p in dev];f=np.array([x['features'] for x in d]);y=np.array([x['actual_scores']-x['predicted_scores'] for x in d]);t=time.process_time();artifact=fit(f,y)
assert f.shape==(8,16,28)
# Independent augmented fixed-effects solve: eight unpenalized context dummies.
x=(f-artifact['mean'])/artifact['scale'];xf=x.reshape(128,28);D=np.repeat(np.eye(8),16,axis=0);design=np.c_[xf,D];pen=np.diag(np.r_[np.ones(28),np.zeros(8)])
reference=np.linalg.solve(design.T@design+pen,design.T@y.ravel())[:28];difference=float(abs(reference-artifact['relative']).max());assert difference<1e-8
# Explicit all-pair design, with the exactly corresponding 1/(2K) scaling.
dx=(x[:,:,None]-x[:,None,:]).reshape(-1,28)/np.sqrt(32);dy=(y[:,:,None]-y[:,None,:]).ravel()/np.sqrt(32)
pair_reference=np.linalg.solve(np.eye(28)+dx.T@dx,dx.T@dy);assert np.allclose(pair_reference,artifact['relative'],rtol=1e-8,atol=1e-8)
qpoint=[];qrelative=[];calrows=[]
for pair,p in cal:
    d=np.load(p/'labels.npz');true=d['actual_scores'];point,relative,scale,pairscale=scores_and_scales(artifact,d['features'],d['predicted_scores'])
    pe=np.abs(true-point)/scale;err=true[:,None]-true[None,:]-(relative[:,None]-relative[None,:]);mask=~np.eye(16,dtype=bool)
    qe=float(np.max(np.abs(err[mask])/pairscale[mask]));qp=float(pe.max());qpoint.append(qp);qrelative.append(qe);calrows.append(dict(pair=pair,point_score=qp,pair_score=qe))
artifact.update(point_q=max(qpoint),relative_q=max(qrelative));np.savez_compressed(OUT/'calibrators.npz',**artifact)
report=dict(fitted_development_source_episodes=8,calibration_source_episodes=9,features=28,pointwise_coefficients=29,relative_coefficients=28,ridge_penalty=1,nominal_context_coverage=.9,calibration_order=9,point_q=max(qpoint),relative_q=max(qrelative),calibration_scores=calrows,fit_and_calibration_cpu_seconds=time.process_time()-t,independent_fixed_effects_max_difference=difference,explicit_all_pair_fit_agrees=True,world_model_frozen=True,physical_labels_used_for_fitting=False,certified_empirical_coverage=False,
    sources=[dict(stage=stage,pair=i,path=str(p.relative_to(ROOT)),labels_sha256=hashlib.sha256((p/'labels.npz').read_bytes()).hexdigest()) for stage,rows in [('development',dev),('calibration',cal)] for i,p in rows])
(OUT/'fit.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
