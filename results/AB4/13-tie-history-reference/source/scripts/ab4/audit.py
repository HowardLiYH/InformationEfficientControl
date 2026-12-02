"""Independent reference arithmetic on a prospectively fixed AB3 subset."""
import heapq,json,os
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
from runtime import ROOT,MEAN,SCALE,effective,new_env
OUT=Path(os.environ['IEC_AB4_RUN_DIR']);records=[]
g=np.load(ROOT/'cache/AB3/ngc-graph.npz');nodes=g['nodes'].astype(float);gd=g['graph_distance']

def geometry(q,goal):
    a=np.sqrt(np.sum((nodes-q)**2,axis=1));b=np.sqrt(np.sum((nodes-goal)**2,axis=1))
    ai=np.argsort(a,kind='stable');bi=np.argsort(b,kind='stable')
    direct=float(np.linalg.norm(q-goal));local=direct<=min(a[ai[14]],b[bi[14]])
    route=min(a[i]+float(gd[i,j])+b[j] for i in ai[:4] for j in bi[:4])
    return float(direct if local else route)

for pair in (0,5):
    for method in ('B1-best','NGC-B1-best'):
        pattern=f'*-pair{pair}-seed42' if method=='B1-best' else f'*-ngc-pair{pair}-seed42'
        if method=='B1-best':base=next(p/'B1-best' for p in (ROOT/'results/AB3').glob(pattern) if (p/'B1-best/episode.npz').exists())
        else:base=next(p.parent for p in (ROOT/'results/AB3').glob('*/ngc-cell.json') if json.loads(p.read_text())['pair']==pair and json.loads(p.read_text())['planner_seed']==42)
        episode=np.load(base/'episode.npz');env=new_env(episode['states'][0],episode['goal'])
        constants=dict(border=env.BORDER_SIZE,image_size=env.IMG_SIZE,radius=float(env.variation_space['agent']['radius'].value.item()),speed=float(env.variation_space['agent']['speed'].value.item()),axis=env.wall_axis,wall_center=env.WALL_CENTER,wall_thickness=env.wall_thickness,doors=env.door_positions[:env.num_doors].tolist(),half_sizes=env.door_sizes[:env.num_doors].tolist())
        assert constants['axis']==1
        state=episode['states'][0].copy();trace=[state.copy()]
        for raw in episode['raw_actions']:
            state=(state+np.clip(raw.astype(np.float32),-1,1)*np.float32(constants['speed'])).astype(np.float32)
            state=np.clip(state,constants['border']+constants['radius'],constants['image_size']-constants['border']-constants['radius'])
            old=trace[-1];left=constants['wall_center']-constants['wall_thickness']//2-constants['radius'];right=constants['wall_center']+constants['wall_thickness']//2+constants['radius']
            in_door=any(c-s-1.75<=float(state[1])<=c+s+1.75 for c,s in zip(constants['doors'],constants['half_sizes']))
            if not in_door:
                if old[0]<constants['wall_center'] and state[0]>left:state[0]=left-.5
                elif old[0]>=constants['wall_center'] and state[0]<right:state[0]=right+.5
            trace.append(state.copy())
        error=float(np.max(np.abs(np.asarray(trace)-episode['states'])))
        assert error==0
        flags=np.linalg.norm(np.asarray(trace)[1:]-episode['goal'],axis=1)<16
        assert flags[-1] and not flags[:-1].any()
        row=dict(pair=pair,method=method,source=str(base.relative_to(ROOT)),constants=constants,steps=len(trace)-1,reference_state_max_error=error,first_hit=len(trace)-1,solves=[])
        for sd in sorted(base.glob('solve-*')):
            returned=np.load(sd/'returned.npz');selected=np.load(sd/'selected.npz');score=float(returned['predicted_score']);pool=[score];actions=[returned['actions']]
            for it in range(30):
                a=np.load(sd/f'iteration-{it:02d}.npz');pool.extend(a['scores'].tolist());actions.extend(a['actions'])
            winner=int(np.argmin(pool));assert np.array_equal(actions[winner],selected['actions']) and pool[winner]==float(selected['recorded_score'])
            x=np.asarray(actions,dtype=np.float32).reshape(-1,2).copy();x=(x*SCALE).astype(np.float32);x=(x+MEAN).astype(np.float32);x=np.clip(x,-1,1);x=(x-MEAN).astype(np.float32);x=(x/SCALE).astype(np.float32)
            reference=x.reshape(9001,5,10);actual=effective(np.asarray(actions));delta=float(np.abs(reference-actual).max());assert delta==0
            own=base/f'own-{sd.name.split("-")[-1]}';diag=np.load(own/'data.npz')
            gr=[]
            if method=='NGC-B1-best':
                scores=np.load(own/'ngc-scores.npz')
                for key,latents in [('predicted',diag['effective_predictions']),('actual',diag['actual_latents'])]:
                    ref=np.array([geometry(q.astype(float),diag['goal_latent'].astype(float)) for q in latents]);gr.append(dict(kind=key,reference_scores=ref.tolist(),float32_scores=scores[key].tolist(),max_abs_difference=float(np.max(abs(ref-scores[key])))))
            row['solves'].append(dict(replan=sd.name,pool_size=len(pool),flat_argmin=winner,argmin_exact=True,all_effective_actions_exact=True,ngc=gr))
        records.append(row)

# Independent graph construction: explicit neighbor membership, own heap Dijkstra.
dist=cdist(nodes,nodes);np.fill_diagonal(dist,np.inf)
nearest=np.argsort(dist,axis=1,kind='stable')[:,:15];sets=[set(row) for row in nearest]
adj=[[(int(j),float(dist[i,j])) for j in nearest[i] if i in sets[j]] for i in range(len(nodes))]
graph_checks=[]
for src in (0,1):
    lengths=np.full(len(nodes),np.inf);lengths[src]=0.;queue=[(0.,src)]
    while queue:
        value,i=heapq.heappop(queue)
        if value!=lengths[i]:continue
        for j,w in adj[i]:
            new=value+w
            if new<lengths[j]:lengths[j]=new;heapq.heappush(queue,(new,j))
    assert np.isfinite(lengths).all()
    delta=float(np.max(np.abs(lengths-gd[src])))
    assert np.array_equal(lengths.astype(np.float32),gd[src])
    graph_checks.append(dict(source_node=src,all_5000_distances_float32_exact=True,max_float64_rounding_difference=delta))
result=dict(records=records,graph_checks=graph_checks,independence='Different reference arithmetic and graph traversal; shared source specification and standard NumPy/SciPy primitives, same agent, no independent human/laboratory replication.',checks_passed=True)
(OUT/'audit.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
