"""Saved-evidence verification and descriptive attribution; no new controller."""
import ast,csv,json,os
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
from scipy.stats import spearmanr
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_AB4_RUN_DIR'])
tree=ast.parse((ROOT/'references/AB3/ngc/analysis/physical.py').read_text())
body=[n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ('WALL_X','DOOR_Y','DOOR_SAMPLES','QUERY_CHUNK') for t in n.targets)]
body += [n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='door_path']
ns={'np':np,'cdist':cdist};exec(compile(ast.Module(body=body,type_ignores=[]),'author_physical','exec'),ns);door_path=ns['door_path']
graph=np.load(ROOT/'cache/AB3/ngc-graph.npz');nodes=graph['nodes'].astype(float);gd=graph['graph_distance']
scaler=np.load(ROOT/'results/AB1/05-mapped-source-input-extraction/inputs.npz');mean,scale=scaler['action_mean'],scaler['action_scale']
def effective(x):
    shape=x.shape;x=x.reshape(-1,2).copy();x=(x*scale).astype(np.float32);x=(x+mean).astype(np.float32);x=np.clip(x,-1,1);x=(x-mean).astype(np.float32);x=(x/scale).astype(np.float32);return x.reshape(shape)
def geom(q,g):
    ds=np.linalg.norm(nodes-q,axis=1);gs=np.linalg.norm(nodes-g,axis=1);ii=np.argsort(ds,kind='stable');jj=np.argsort(gs,kind='stable')
    direct=float(np.linalg.norm(q-g));switch=direct-min(ds[ii[14]],gs[jj[14]])
    route=min(ds[i]+float(gd[i,j])+gs[j] for i in ii[:4] for j in jj[:4])
    return dict(score=float(direct if switch<=0 else route),branch='direct' if switch<=0 else 'graph',anchors=ii[:4].tolist(),radius=float(min(abs(switch),ds[ii[4]]-ds[ii[3]])/2))
episodes=[];solves=[];geometry=[];traces={}
for cp in sorted((ROOT/'results/AB4').glob('*/cell.json')):
    c=json.loads(cp.read_text());base=cp.parent;e=np.load(base/'episode.npz');states=e['states'];goal=e['goal'];path=float(np.linalg.norm(np.diff(states,axis=0),axis=1).sum());errors=np.linalg.norm(states-goal,axis=1)
    first=np.flatnonzero(errors[1:]<16);first=int(first[0])+1 if len(first) else None
    assert bool(first is not None)==c['success'] and (not c['success'] or first==c['steps'])
    assert len(states)==c['steps']+1 and c['steps']<=150
    inp=np.load(ROOT/f'results/AB4/03-prospective-inputs/pair-{c["pair"]}.npz');expert=inp['pos_agent'];expert_hit=int(np.flatnonzero(np.linalg.norm(expert-goal,axis=1)<16)[0]);expert_path=float(np.linalg.norm(np.diff(expert[:expert_hit+1],axis=0),axis=1).sum())
    r=dict(pair=c['pair'],seed=c['planner_seed'],method=c['method'],success=c['success'],first_hit=first,steps=c['steps'],solves=len(c['solves']),terminal_error_px=float(errors[-1]),minimum_error_px=float(errors.min()),traveled_path_px=path,net_euclidean_progress_per_path=float((errors[0]-errors[-1])/path) if path else None,expert_first_hit=expert_hit,expert_first_hit_path_px=expert_path,path_over_expert_prefix=path/expert_path,stall_steps=int(np.sum(np.linalg.norm(np.diff(states,axis=0),axis=1)==0)),source=str(cp.relative_to(ROOT)))
    episodes.append(r);traces[(r['pair'],r['method'])]=(states,goal)
    executed=0
    for sd in sorted(base.glob('solve-*')):
        k=int(sd.name.split('-')[-1]);data=np.load(base/f'own-{k}/data.npz');scores=np.load(base/f'own-{k}/ngc-scores.npz');sel=json.loads((sd/'selection.json').read_text());selected=np.load(sd/'selected.npz');ret=np.load(sd/'returned.npz')
        actions=[];pool=[]
        for it in range(30):
            d=np.load(sd/f'iteration-{it:02d}.npz');actions.append(d['actions']);pool.append(d['scores'])
        actions=np.concatenate(actions+[ret['actions'][None]]);pool=np.concatenate(pool+[np.array([ret['predicted_score']])]);assert len(pool)==9001
        assert sel['selected_recorded_score']==float(pool.min()) and sel['selected_optimization_residual']==0
        assert np.array_equal(data['plans'][-1],selected['actions'])
        count=min(25,c['steps']-executed);assert np.array_equal(states[executed:executed+count+1],data['states'][-1,:count+1]);executed+=count
        pred,actual=(scores['predicted'],scores['actual']) if c['method'].startswith('NGC') else (data['effective_scores'],data['actual_scores'])
        distances=door_path(data['states'][:,-1].astype(float),goal[None].astype(float))[:,0];latent_error=np.linalg.norm(data['effective_predictions']-data['actual_latents'],axis=1);eff=effective(actions)
        rr=dict(pair=c['pair'],method=c['method'],replan=k,source=str((base/f'own-{k}').relative_to(ROOT)),predicted_scores=pred.tolist(),realized_scores=actual.tolist(),latent_errors=latent_error.tolist(),euclidean_error_px=data['distances'].tolist(),doorway_proxy_px=distances.tolist(),any_step_success=data['success_flags'].any(axis=1).tolist(),selected_prediction_score_error=float(abs(pred[-1]-actual[-1])),selected_latent_error=float(latent_error[-1]),prediction_reversals=[i for i in range(4) if pred[-1]<pred[i] and actual[-1]>actual[i]],readout_euclidean_reversals=[i for i in range(4) if actual[-1]<actual[i] and data['distances'][-1]>data['distances'][i]],readout_doorway_reversals=[i for i in range(4) if actual[-1]<actual[i] and distances[-1]>distances[i]],unsuccessful_deployed_with_successful_alternative=[i for i in range(4) if not data['success_flags'][-1].any() and data['success_flags'][i].any()],deployed_terminal_doorway_suboptimality_in_five_px=float(distances[-1]-distances.min()),predicted_to_actual_spearman=float(spearmanr(pred,actual).statistic),realized_to_doorway_spearman=float(spearmanr(actual,distances).statistic),predicted_to_euclidean_spearman=float(spearmanr(pred,data['distances']).statistic),unique_proposed_sequences=len(np.unique(actions.reshape(9001,50),axis=0)),unique_effective_sequences=len(np.unique(eff.reshape(9001,50),axis=0)),physical_replay_coverage='fixed five queries, including possible duplicates; no global coverage claim',search_cpu_seconds=sel['solve_cpu_seconds'],return_cpu_seconds=sel['planning_and_return_cpu_seconds'],audit_difference=sel['audit_difference'],audit_within_tolerance=sel['audit_within_AB2_tolerance'],pool_optimization_residual=0,selected_origin=sel['selection'])
        solves.append(rr)
        for j in range(5):
            a,b=geom(data['effective_predictions'][j].astype(float),data['goal_latent'].astype(float)),geom(data['actual_latents'][j].astype(float),data['goal_latent'].astype(float));eta=float(latent_error[j]);condition=eta<a['radius'];difference=abs(a['score']-b['score'])
            if condition:assert difference<=eta+1e-5
            geometry.append(dict(pair=c['pair'],method=c['method'],replan=k,candidate=j,predicted=a,realized=b,latent_error=eta,branch_changed=a['branch']!=b['branch'],anchor_set_changed=set(a['anchors'])!=set(b['anchors']),local_sufficient_condition=condition,cost_change_exceeds_latent_error=difference>eta+1e-5,delta_cost=difference))
    assert executed==c['steps']
assert len(episodes)==8
aggregate=[]
for method in ('B1-best','NGC-B1-best'):
    es=[r for r in episodes if r['method']==method];ss=[r for r in solves if r['method']==method];gg=[r for r in geometry if r['method']==method]
    aggregate.append(dict(method=method,episodes=len(es),successes=sum(r['success'] for r in es),mean_steps=float(np.mean([r['steps'] for r in es])),mean_path_px=float(np.mean([r['traveled_path_px'] for r in es])),mean_terminal_error_px=float(np.mean([r['terminal_error_px'] for r in es])),solves=len(ss),mean_search_cpu_seconds=float(np.mean([r['search_cpu_seconds'] for r in ss])),selected_prediction_reversal_solves=sum(bool(r['prediction_reversals']) for r in ss),selected_readout_euclidean_reversal_solves=sum(bool(r['readout_euclidean_reversals']) for r in ss),selected_readout_doorway_reversal_solves=sum(bool(r['readout_doorway_reversals']) for r in ss),unsuccessful_deployed_with_successful_alternative_solves=sum(bool(r['unsuccessful_deployed_with_successful_alternative']) for r in ss),ngc_diagnostic_queries=len(gg),branch_changes=sum(r['branch_changed'] for r in gg),anchor_changes=sum(r['anchor_set_changed'] for r in gg),local_condition_passes=sum(r['local_sufficient_condition'] for r in gg),cost_change_over_latent_error=sum(r['cost_change_exceeds_latent_error'] for r in gg)))
result=dict(episodes=episodes,solves=solves,geometry=geometry,summary=aggregate,scientific_unit='four physical pairs, one planner seed; queries are dependent diagnostics',counts=dict(episodes=len(episodes),solves=len(solves),sampled_prediction_sequences=9000*len(solves),mean_prediction_sequences=len(solves),selected_audit_sequences=len(solves),diagnostic_prediction_sequences=10*len(solves),physical_replayed_sequences=5*len(solves),additional_ngc_objective_scores=10*len(solves)),history_gate_failed_ngc_pairs=[r['pair'] for r in episodes if r['method']=='NGC-B1-best' and not r['success']])
(OUT/'analysis.json').write_text(json.dumps(result,indent=2)+'\n')
with (OUT/'episodes.csv').open('w') as f:w=csv.DictWriter(f,fieldnames=list(episodes[0]));w.writeheader();w.writerows(episodes)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,axes=plt.subplots(1,4,figsize=(13,3.8),sharex=True,sharey=True)
for ax,pair in zip(axes,(0,2,3,4)):
    ax.fill_betweenx([14,35],107,117,color='0.75');ax.fill_betweenx([63,210],107,117,color='0.75')
    for method,color in [('B1-best','#275dad'),('NGC-B1-best','#cc5a1c')]:
        s,g=traces[(pair,method)];ax.plot(s[:,0],s[:,1],color=color,lw=1.5,label=method);ax.scatter(*s[0],s=18,color='black');ax.scatter(*s[-1],s=20,color=color)
    ax.add_patch(plt.Circle(g,16,fill=False,color='#238443',ls='--'));ax.scatter(*g,marker='*',color='#238443',s=70)
    ax.set(title=f'Offset75 · pair {pair}',xlim=(14,210),ylim=(210,14),xlabel='x (px)');ax.set_aspect('equal')
axes[0].set_ylabel('y (px)');axes[0].legend(loc='lower left',fontsize=7)
fig.suptitle('Actual closed-loop trajectories · four prospective physical pairs · seed42',fontsize=12)
fig.text(.5,.01,'Goal circle: native 16px threshold. Gray wall is visual context; collision rules include radius and pushback.',ha='center',fontsize=9)
fig.tight_layout(rect=(0,.045,1,.94));fig.savefig(OUT/'trajectories.png',dpi=180);fig.savefig(OUT/'trajectories.svg');plt.close(fig)
print(json.dumps({k:result[k] for k in ('summary','counts','history_gate_failed_ngc_pairs')},indent=2))
