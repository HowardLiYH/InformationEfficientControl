"""Independent augmented-least-squares reproduction of grouped ridge and threshold."""
import json,os
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_LGP5_RUN_DIR']);base=ROOT/'results/LGP5/05-grouped-allocation-fit';f=json.loads((base/'fit.json').read_text());a=json.loads((base/'allocator.json').read_text());dev=[r for r in f['rows'] if r['group']=='development'];cal=[r for r in f['rows'] if r['group']=='calibration'];assert {r['pair'] for r in dev}==set(range(26,32));assert {r['pair'] for r in cal}=={32,33}
def reference(rows,lam):
 x=np.array([r['x'] for r in rows]);y=np.array([r['y'] for r in rows]);mean=x.mean(0);scale=x.std(0);scale[scale<1e-8]=1.;z=(x-mean)/scale;n=len(rows);design=np.vstack([z/np.sqrt(n),np.sqrt(lam)*np.eye(5)]);target=np.r_[(y-y.mean())/np.sqrt(n),np.zeros(5)];coef=np.linalg.lstsq(design,target,rcond=None)[0];return mean,scale,coef,y.mean()
mean,scale,coef,inter=reference(dev,a['lam']);assert np.allclose(coef,a['coef'],atol=1e-12);assert np.allclose(mean,a['mean']);assert np.allclose(scale,a['scale']);assert np.isclose(inter,a['intercept']);checks=0
for row in f['grouped_validation']:
 for pred in row['predictions']:
  tr=[r for r in dev if r['pair']!=pred['pair']];mean,scale,coef,inter=reference(tr,row['lam']);x=np.array(dev[pred['index']]['x']);ref=inter+(x-mean)/scale@coef;assert np.isclose(ref,pred['prediction'],atol=1e-12);checks+=1
 lam=min(f['grouped_validation'],key=lambda r:(r['mse'],-r['lam']))['lam'];assert a['lam']==lam
threshold=min(f['calibration'],key=lambda r:(r['mean_margin'],-r['threshold']));assert a['threshold']==threshold['threshold']
for row in f['calibration']:
 values=[]
 for r,reported in zip(cal,row['choices']):
  p=a['intercept']+(np.array(r['x'])-a['mean'])/a['scale']@a['coef'];choice='UG' if abs(p)<=row['threshold'] else 'AG' if p>0 else 'AU';assert choice==reported['choice'];values.append(r['margins'][choice])
 assert np.isclose(np.mean(values),row['mean_margin'])
report=dict(passed=True,independent_augmented_lstsq=True,fold_predictions_checked=checks,development_episode_groups=6,calibration_episode_groups=2,evaluation_used_in_fitting=False,threshold_choices_verified=True)
(OUT/'fit-audit.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
