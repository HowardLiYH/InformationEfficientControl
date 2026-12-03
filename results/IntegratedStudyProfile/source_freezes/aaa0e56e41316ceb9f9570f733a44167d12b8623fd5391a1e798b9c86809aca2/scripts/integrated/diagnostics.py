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
    valid=[q for q in qs if q['executed'] in (5,25)]
    if not valid:continue
    imgs=[tr['history_frames'][(q['at_action']+q['executed'])//5] for q in valid];z=encode(h.model,imgs);E=ngc_scores(h.ngc,z,gz)
    for j,q in enumerate(valid):
        sh=np.load(path.parent/f'q{q["query"]:02d}'/'shortlist.npz');k=q['chosen_shortlist_index'];field=f'predicted_prefix{q["executed"]}'
        if field in sh.files:pred=sh[field][k]
        else:
            assert q['executed']==q['horizon_actions'];pred=sh['predicted'][k]
        M,_,_=margins(tr['states'][q['at_action']+q['executed']],goal);P_r=float(ngc_scores(h.ngc,pred[None],gz)[0])
        ids,_,_=h.ngc.attach(torch.from_numpy(np.stack([pred,z[j]])));rows.append(dict(episode=str(path.relative_to(ROOT)),query=q['query'],executed_prefix=q['executed'],prediction_horizon=q['horizon_actions'],P_terminal_H=float(sh['scores'][k]),P_prefix_r=P_r,E_prefix_r=float(E[j]),J_prefix_r=float(M),latent_mse_at_r=float(np.mean((pred-z[j])**2)),predicted_anchors=ids[0].tolist(),realized_anchors=ids[1].tolist(),same_executed_prefix=True))
pool_rows=[]
for path in base.glob('*privileged-*/episode/q*/physical/pool.npz'):
    p=np.load(path);sh=np.load(path.parent.parent/'shortlist.npz')
    P=sh['scores'];E=p['E'];J=p['J'];hit=p['success'].any(axis=1)
    indices={'P':0,'E':int(E.argmin()),'J':int(J.argmin())}
    pairs=[(i,j) for i in range(len(P)) for j in range(i+1,len(P))]
    def discordance(x,y):
        signs=[np.sign(x[i]-x[j])*np.sign(y[i]-y[j]) for i,j in pairs]
        return dict(discordant=int(sum(v<0 for v in signs)),nontied=int(sum(v!=0 for v in signs)),total=len(signs))
    pool_rows.append(dict(path=str(path.relative_to(ROOT)),candidate_count=len(P),available_native_hits=int(hit.sum()),
        selection={k:dict(index=i,native_hit=bool(hit[i]),terminal_margin=float(J[i]),terminal_margin_regret=float(J[i]-J.min()),realized_ngc_regret=float(E[i]-E.min())) for k,i in indices.items()},
        predicted_vs_realized_ngc=discordance(P,E),predicted_ngc_vs_native_margin=discordance(P,J),realized_ngc_vs_native_margin=discordance(E,J)))
write(OUT/'diagnostics.json',dict(prefixes=prefixes,executed_prefix_queries=rows,physical_candidate_pools=pool_rows,interpretation='Compare prediction error at the actually executed prefix r. P_terminal_H and E_prefix_r refer to different times when r<H and are not an error pair. Physical pools are dependent diagnostic queries; E/J pools coincide initially and diverge with their later policies.',evaluation_only=True));print(json.dumps(dict(prefixes=prefixes,executed_prefix_queries=len(rows),physical_pools=len(pool_rows))),flush=True)
