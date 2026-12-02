"""All historical groups; fixed three-fold validation; no new evaluation access."""
import hashlib,json,os,time
from pathlib import Path
import numpy as np
from methods import fit,score,metrics,LAMBDAS,weights
from diagnostics import native
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_LGP1_RUN_DIR'])
paths=[]
for phase in ('DAC1','DAC2','DAC3'):
    for p in sorted((ROOT/f'results/{phase}').glob('*/pair-*/context.json')):
        c=json.loads(p.read_text());paths.append((c['pair'],p.parent,'initial',c['search']))
    if phase=='DAC1':continue
    for p in sorted((ROOT/f'results/{phase}').glob('*/cell.json')):
        for e in json.loads(p.read_text()):
            for s in e['solves']:paths.append((e['pair'],p.parent/e['method']/f'solve-{s["replan"]}',e['method'],s['search']))
records=[];seen={};F=[];Y=[];G=[]
for pair,d,origin,search in paths:
    assert pair<=20
    label=d/('labels.npz' if (d/'labels.npz').exists() else 'diagnostics.npz')
    with np.load(label) as z:f=z['features'].copy()
    with np.load(d/'shortlist.npz') as z:plans=z['plans'].copy()
    key=(pair,search['input_sha256'],hashlib.sha256(plans.tobytes()+f.tobytes()).hexdigest())
    if key in seen:records[seen[key]]['duplicates'].append(str(d.relative_to(ROOT)));continue
    with np.load(d/'replays.npz') as z:_,_,m=native(z['states'],z['goal_state'])
    seen[key]=len(records);F.append(f);Y.append(m[:,-1]);G.append(pair)
    records.append(dict(pair=pair,path=str(d.relative_to(ROOT)),origin=origin,input_sha256=key[1],pool_sha256=key[2],replay_sha256=hashlib.sha256((d/'replays.npz').read_bytes()).hexdigest(),duplicates=[]))
f=np.array(F);y=np.array(Y);g=np.array(G);assert f.shape[1:]==(16,28) and set(g)==set(range(21))
np.savez_compressed(OUT/'development.npz',features=f,terminal_margin=y,pair=g)
(OUT/'development-manifest.json').write_text(json.dumps(records,indent=2)+'\n')
validation=[];fits=[]
for loss in ('SE','SPO'):
    for lam in LAMBDAS:
        for fold in range(3):
            train=g%3!=fold;a,rec=fit(f[train],y[train],g[train],loss,lam);fits.append(dict(fold=fold,**rec));rows=[]
            for i in np.flatnonzero(~train):rows.append(dict(pair=int(g[i]),pool=int(i),**metrics(score(a,f[i]),y[i])))
            per_group=[]
            for ep in sorted(set(g[~train])):
                selected=[r for r in rows if r['pair']==ep]
                per_group.append(dict(pair=int(ep),**{key:float(np.mean([r[key] for r in selected if r[key] is not None])) if any(r[key] is not None for r in selected) else None for key in ('regret','sign_accuracy','spearman','elite_top3_mean_regret','elite_top3_best_regret','rmse','pair_rmse')}))
            validation.append(dict(loss=loss,lambda_=lam,fold=fold,groups=per_group,pools=rows));print('VALIDATED',loss,lam,fold,flush=True)
selection={};artifact={};aggregate=[]
for loss in ('SE','SPO'):
    choices=[]
    for lam in LAMBDAS:
        rows=[p for v in validation if v['loss']==loss and v['lambda_']==lam for p in v['groups']]
        row=dict(loss=loss,lambda_=lam,**{key:float(np.mean([r[key] for r in rows if r[key] is not None])) for key in ('regret','sign_accuracy','spearman','elite_top3_mean_regret','elite_top3_best_regret','rmse','pair_rmse')});aggregate.append(row);choices.append((row['regret'],-lam,lam))
    lam=min(choices)[2];selection[loss]=lam;a,rec=fit(f,y,g,loss,lam);fits.append(dict(fold='final',**rec));artifact.update({loss+'_'+k:v for k,v in a.items()})
    x=(f-a['mean'])/a['scale'];artifact[loss+'_train_min']=x.min((0,1));artifact[loss+'_train_max']=x.max((0,1))
np.savez_compressed(OUT/'heads.npz',**artifact)
baseline=[]
for ep in sorted(set(g)):
    rows=[metrics(f[i,:,0],y[i],False) for i in np.flatnonzero(g==ep)]
    baseline.append(dict(pair=int(ep),regret=float(np.mean([r['regret'] for r in rows]))))
report=dict(groups=21,pools=len(g),labels=int(y.size),pools_per_group={str(ep):int((g==ep).sum()) for ep in sorted(set(g))},features=28,fold_rule='pair modulo3',lambda_grid=list(LAMBDAS),selected_lambdas=selection,validation_aggregates=aggregate,validation=validation,solver_records=fits,ngc_development_group_regret=baseline,evaluation_accessed=False)
(OUT/'fit.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');print(json.dumps({k:v for k,v in report.items() if k not in ('validation','solver_records')},indent=2))
