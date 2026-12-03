"""Allocation-only ridge; episode grouping, calibration and immutable artifact."""
import hashlib,json,os,time
from pathlib import Path
import numpy as np
from core import FEATURES,choose
from pusht_runtime import ROOT
OUT=Path(os.environ['IEC_LGP5_RUN_DIR']);rows=[];sources=[]
for path in sorted((ROOT/'results/LGP5').glob('*/pair-*/context.json')):
 d=json.loads(path.read_text())
 if d['group'] not in ('development','calibration'):continue
 sources.append(dict(path=str(path.relative_to(ROOT)),sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
 for cell in d['cells']:
  outputs={k:d['outputs'][f'cell{cell["cell"]}/{k}']['selected_margin'] for k in ('AU','AG','UG','probe')};rows.append(dict(pair=d['pair'],group=d['group'],cell=cell['cell'],x=cell['features'],y=outputs['AU']-outputs['AG'],margins=outputs))
dev=[r for r in rows if r['group']=='development'];cal=[r for r in rows if r['group']=='calibration'];assert len(dev)==12 and len(cal)==4
X=np.asarray([r['x'] for r in dev]);y=np.asarray([r['y'] for r in dev]);groups=np.asarray([r['pair'] for r in dev])
def fit(x,y,lam):
 mean=x.mean(0);scale=x.std(0);scale[scale<1e-8]=1.;z=(x-mean)/scale;intercept=y.mean();coef=np.linalg.solve(z.T@z/len(x)+lam*np.eye(x.shape[1]),z.T@(y-intercept)/len(x));return dict(mean=mean.tolist(),scale=scale.tolist(),coef=coef.tolist(),intercept=float(intercept),threshold=0.)
validation=[]
for lam in (1.,10.,100.):
 predictions=[]
 for group in sorted(set(groups)):
  train=groups!=group;artifact=fit(X[train],y[train],lam)
  for i in np.flatnonzero(~train):predictions.append(dict(index=int(i),pair=int(group),prediction=choose(X[i],artifact)[1],target=float(y[i])))
 mse=float(np.mean([(r['prediction']-r['target'])**2 for r in predictions]));validation.append(dict(lam=lam,mse=mse,predictions=predictions))
best=min(validation,key=lambda r:(r['mse'],-r['lam']));artifact=fit(X,y,best['lam']);target_rms=float(np.sqrt(np.mean(y*y)));thresholds=[]
for multiple in (0.,.25,.5,1.):
 artifact['threshold']=multiple*target_rms;chosen=[]
 for row in cal:
  method,pred=choose(row['x'],artifact);chosen.append(dict(pair=row['pair'],cell=row['cell'],choice=method,prediction=pred,margin=row['margins'][method]))
 thresholds.append(dict(multiple=multiple,threshold=artifact['threshold'],mean_margin=float(np.mean([r['margin'] for r in chosen])),choices=chosen))
selected=min(thresholds,key=lambda r:(r['mean_margin'],-r['threshold']));artifact.update(threshold=selected['threshold'],features=FEATURES,lam=best['lam'],target='J(AU)-J(AG), positive favors further G search',calibration_is_uncertainty_certificate=False,fit_source_episodes=sorted(set(groups.tolist())),calibration_source_pairs=[32,33],target_rms=target_rms,static_choice=min(('AU','AG'),key=lambda k:np.mean([r['margins'][k] for r in dev])))
(OUT/'allocator.json').write_text(json.dumps(artifact,indent=2)+'\n');(OUT/'fit.json').write_text(json.dumps(dict(rows=rows,grouped_validation=validation,calibration=thresholds,sources=sources),indent=2)+'\n');print('FIT',json.dumps(artifact))
