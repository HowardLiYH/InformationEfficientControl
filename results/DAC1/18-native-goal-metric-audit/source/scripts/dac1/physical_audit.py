"""Independent area quadrature for the published PushT physical-distance proxy."""
import json,os
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_DAC1_RUN_DIR']);gate=next((ROOT/'results/DAC1').glob('*/headroom.json'));points=[];weights=[]
# Two-point Gauss integration in each coordinate is exact for these quadratic integrands.
for x0,x1,y0,y1 in [(-60.,60.,0.,30.),(-15.,15.,30.,120.)]:
    for a in (-1.,1.):
        for b in (-1.,1.):
            points.append([(x0+x1)/2+a*(x1-x0)/(2*np.sqrt(3)),(y0+y1)/2+b*(y1-y0)/(2*np.sqrt(3))]);weights.append((x1-x0)*(y1-y0)/4)
points=np.asarray(points);weights=np.asarray(weights);weights/=weights.sum()
def world(s):
    c,t=np.cos(s[4]),np.sin(s[4]);R=np.array([[c,-t],[t,c]]);return points@R.T+s[2:4]
rows=[]
for p in sorted(gate.parent.glob('pair-*/replays.npz')):
    d=np.load(p);g=world(d['goal_state']);ref=[]
    for s in d['states'][:,-1]:
        q=world(s);centroid=weights@q;ref.append(np.linalg.norm(s[:2]-centroid)+np.sqrt(weights@((q-g)**2).sum(1)))
    error=float(abs(np.asarray(ref)-d['physical']).max());print(p.parent.name,error,'state dtype',d['states'].dtype,'goal dtype',d['goal_state'].dtype,flush=True);assert error<1e-3;rows.append(dict(pair=p.parent.name,max_abs_difference=error))
report=dict(all_checks_passed=True,absolute_tolerance_pixels=.001,tolerance_reason='Author goal centroid uses float32 trigonometry/products; independent quadrature changes arithmetic order. Sub-millipixel tolerance is below physical proxy changes and native20px tolerance.',checked_candidate_endpoints=128,reference='Area-weighted2x2 Gauss quadrature on each native T rectangle; no reuse of author centroid/moment functions.',results=rows)
(OUT/'physical-audit.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
