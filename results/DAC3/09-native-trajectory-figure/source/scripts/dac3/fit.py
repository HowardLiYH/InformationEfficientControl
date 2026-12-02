"""Historical development assembly, grouped validation, fixed fit and calibration."""
import hashlib,json,os,time
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
from native_calibration import fit,scores
from diagnostics import native
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_DAC3_RUN_DIR']);split=json.loads((ROOT/'research/DAC3/SPLIT.json').read_text())
paths=[]
for phase in ('DAC1','DAC2'):
    for p in sorted((ROOT/f'results/{phase}').glob('*/pair-*/context.json')):
        c=json.loads(p.read_text());paths.append((c['pair'],p.parent,'initial',c['search']))
for p in sorted((ROOT/'results/DAC2').glob('*/cell.json')):
    for e in json.loads(p.read_text()):
        for s in e['solves']:paths.append((e['pair'],p.parent/e['method']/f'solve-{s["replan"]}',e['method'],s['search']))
records=[];seen={};features=[];targets=[];groups=[];old_attribution=[]
for pair,d,origin,search in paths:
    label=d/('labels.npz' if (d/'labels.npz').exists() else 'diagnostics.npz')
    with np.load(label) as z:features_i=z['features'].copy()
    with np.load(d/'shortlist.npz') as z:plans=z['plans'].copy();ngc=z['scores'].copy();source=z['source_indices'].copy()
    key=(pair,search['input_sha256'],hashlib.sha256(plans.tobytes()+features_i.tobytes()).hexdigest())
    if key in seen:
        records[seen[key]]['duplicate_paths'].append(str(d.relative_to(ROOT)));continue
    with np.load(d/'replays.npz') as z:pos,ang,M=native(z['states'],z['goal_state'])
    seen[key]=len(records);features.append(features_i);targets.append(M[:,-1]);groups.append(pair)
    records.append(dict(pair=pair,path=str(d.relative_to(ROOT)),origin=origin,input_sha256=search['input_sha256'],pool_sha256=key[2],labels_sha256=hashlib.sha256(label.read_bytes()).hexdigest(),replay_sha256=hashlib.sha256((d/'replays.npz').read_bytes()).hexdigest(),duplicate_paths=[]))
    if (d/'diagnostics.npz').exists() and pair in (17,18) and origin!='L2-best':
        with np.load(d/'diagnostics.npz') as z:
            nominal=int(np.argmin(z['relative']));robust=int(np.argmin(z['regret_bound']));radius_only=int(np.argmin(z['pair_scale'].max(1)))
        early=np.flatnonzero((source>=0)&(source<300));first=int(early[np.argmin(source[early])])
        choices={'DAC2-relative-regret':robust,'DAC2-relative-mean':nominal,'radius-only':radius_only,'first-iteration-first':first}
        old_attribution.append(dict(pair=pair,path=str(d.relative_to(ROOT)),choices=choices,robust_early=bool(0<=source[robust]<300),robust_equals_radius=robust==radius_only,robust_equals_first=robust==first,robust_equals_nominal=robust==nominal,terminal_margin={k:float(M[v,-1]) for k,v in choices.items()}))
f=np.array(features);y=np.array(targets);g=np.array(groups);assert f.shape[1:]==(16,28);assert set(g)==set(range(19))
np.savez_compressed(OUT/'development.npz',features=f,terminal_margin=y,pair=g)
(OUT/'development-manifest.json').write_text(json.dumps(records,indent=2)+'\n')
train=np.isin(g,split['fit_pairs']);cal=np.isin(g,split['calibration_pairs']);assert not (train&cal).any() and (train|cal).all()
validation=[]
for held in split['fit_pairs']:
    use=train&(g!=held);a=fit(f[use],y[use],g[use]);rows=[]
    for index in np.flatnonzero(g==held):
        point,rel,_,_=scores(a,f[index]);truth=y[index];mask=~np.eye(16,dtype=bool);ii,jj=np.triu_indices(16,1);different=truth[ii]!=truth[jj]
        row={}
        for name,pred in [('pointwise',point),('relative',rel),('NGC',f[index,:,0])]:
            row[name]=dict(selected_regret=float(truth[np.argmin(pred)]-truth.min()),pair_rmse=float(np.sqrt(np.mean(((truth[:,None]-truth[None,:])-(pred[:,None]-pred[None,:]))[mask]**2))),sign_accuracy=float(np.mean(np.sign(pred[ii]-pred[jj])[different]==np.sign(truth[ii]-truth[jj])[different])) if different.any() else None,spearman=float(spearmanr(pred,truth).statistic))
        row['pointwise_rmse']=float(np.sqrt(np.mean((truth-point)**2)));rows.append(row)
    validation.append(dict(held_pair=held,pools=len(rows),pointwise_rmse=float(np.mean([r['pointwise_rmse'] for r in rows])),methods={m:{k:float(np.mean([r[m][k] for r in rows if r[m][k] is not None])) for k in ('selected_regret','pair_rmse','sign_accuracy','spearman')} for m in ('NGC','pointwise','relative')}))
a=fit(f[train],y[train],g[train]);x=(f[train]-a['mean'])/a['scale'];gf=g[train];w=np.array([1/(gf==e).sum() for e in gf]);wf=np.repeat(w,16);xf=x.reshape(-1,28);yf=y[train].ravel()
# Independent weighted augmented context-fixed-effects reference.
D=np.repeat(np.eye(len(x)),16,axis=0);design=np.c_[xf,D];pen=np.diag(np.r_[np.ones(28),np.zeros(len(x))])
ref=np.linalg.solve(design.T@(wf[:,None]*design)+pen,design.T@(wf*yf))[:28];diff=float(abs(ref-a['relative']).max());assert diff<1e-8
pair_x=(x[:,:,None]-x[:,None,:]).reshape(-1,28);pair_y=(y[train,:,None]-y[train,None,:]).ravel();pair_w=np.repeat(w/32,256)
pair_ref=np.linalg.solve(np.eye(28)+pair_x.T@(pair_w[:,None]*pair_x),pair_x.T@(pair_w*pair_y));assert np.allclose(pair_ref,a['relative'],rtol=1e-8,atol=1e-8)
calibration=[]
for ep in split['calibration_pairs']:
    pmax=rmax=0.
    for index in np.flatnonzero(g==ep):
        point,rel,ps,rs=scores(a,f[index]);truth=y[index];mask=~np.eye(16,dtype=bool)
        pmax=max(pmax,float(np.max(abs(truth-point)/ps)))
        err=abs((truth[:,None]-truth[None,:])-(rel[:,None]-rel[None,:]));rmax=max(rmax,float(np.max(err[mask]/rs[mask])))
    calibration.append(dict(pair=ep,pools=int((g==ep).sum()),point_score=pmax,relative_score=rmax))
a.update(point_q=max(r['point_score'] for r in calibration),relative_q=max(r['relative_score'] for r in calibration));np.savez_compressed(OUT/'calibrators.npz',**a)
report=dict(fit_episode_count=10,calibration_episode_count=9,total_distinct_pools=len(g),fit_pools=int(train.sum()),calibration_pools=int(cal.sum()),pools_per_pair={str(ep):int((g==ep).sum()) for ep in sorted(set(g))},features=28,ridge_penalty=1,point_q=a['point_q'],relative_q=a['relative_q'],validation=validation,calibration=calibration,weighted_fixed_effects_max_difference=diff,weighted_all_pair_reference_agrees=True,physical_supervision='Offline terminal native margin only; no physical feature at deployment.',evaluation_accessed=False)
(OUT/'fit.json').write_text(json.dumps(report,indent=2)+'\n')
attribution=dict(rows=old_attribution,by_pair={str(p):dict(pools=len(q:=[r for r in old_attribution if r['pair']==p]),robust_early=sum(r['robust_early'] for r in q),matches_radius_only=sum(r['robust_equals_radius'] for r in q),matches_fixed_first=sum(r['robust_equals_first'] for r in q),matches_nominal=sum(r['robust_equals_nominal'] for r in q),mean_terminal_margin={m:float(np.mean([r['terminal_margin'][m] for r in q])) for m in q[0]['choices']}) for p in (17,18)},claim='Historical development attribution only; fixed-first and radius-only were not deployed controllers.')
(OUT/'dac2-selection-attribution.json').write_text(json.dumps(attribution,indent=2)+'\n');print(json.dumps(report,indent=2));print(json.dumps(attribution['by_pair'],indent=2))
