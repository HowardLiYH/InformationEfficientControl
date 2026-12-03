"""Evaluator-only encodings from saved executed frames; no candidate execution."""
import json
import numpy as np
from runtime import *
h=Harness();base=ROOT/'results/IntegratedStudyProfile';rows=[];prefixes=[]
for path in base.glob('**/episode.json'):
    if 'source_freezes' in path.parts:continue
    r=json.loads(path.read_text());tr=np.load(path.parent/'trajectory.npz');_,goal,_,goal_image=source(r['context']);gz=encode(h.model,[goal_image])[0]
    if r['fixed_prefix_actions']==25 and r['seed']==7442:
        image=tr['history_frames'][5];z=encode(h.model,[image])[0];E=float(ngc_scores(h.ngc,z[None],gz)[0]);M,_,_=margins(tr['states'][25],goal)
        name=path.parent.name.split('-then-')[0];prefix_root=next(base.glob('*/prefixes.npz')).parent
        assert json.loads((prefix_root/'prefixes.json').read_text())['fallback'] is None
        initial=prefix_root/name
        sh=np.load(initial/'shortlist.npz');prefixes.append(dict(prefix=name,continuation=r['mode'],P=float(sh['scores'][0]),E=E,J=float(M),latent_mse=float(np.mean((sh['predicted'][0]-z)**2))))
    qp=path.parent/'queries.json';qs=json.loads(qp.read_text()) if qp.exists() else []
    valid=[q for q in qs if q['executed']==q['horizon_actions'] and q['horizon_actions']==25]
    if not valid:continue
    imgs=[tr['history_frames'][(q['at_action']+q['executed'])//5] for q in valid];z=encode(h.model,imgs);E=ngc_scores(h.ngc,z,gz)
    for j,q in enumerate(valid):
        sh=np.load(path.parent/f'q{q["query"]:02d}'/'shortlist.npz');k=q['chosen_shortlist_index'];pred=sh['predicted'][k];M,_,_=margins(tr['states'][q['at_action']+q['executed']],goal)
        ids,_,_=h.ngc.attach(torch.from_numpy(np.stack([pred,z[j]])));rows.append(dict(episode=str(path.relative_to(ROOT)),query=q['query'],P=float(sh['scores'][k]),E=float(E[j]),J=float(M),latent_mse=float(np.mean((pred-z[j])**2)),predicted_anchors=ids[0].tolist(),realized_anchors=ids[1].tolist(),same_executed_plan=True))
write(OUT/'diagnostics.json',dict(prefixes=prefixes,complete_executed_horizon_queries=rows,excluded_short_prefix_reason='H25 prediction cannot be compared with the result of only five actions or with a trajectory changed by subsequent replans',evaluation_only=True));print(json.dumps(dict(prefixes=prefixes,complete_horizon_queries=len(rows))),flush=True)
