"""Saved-query attribution: author physical proxy and existing local NGC lemma."""
import ast
import json
import os
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
from scipy.stats import spearmanr

ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_AB3_RUN_DIR'])
source=ROOT/'references/AB3/ngc/analysis/physical.py'
tree=ast.parse(source.read_text())
body=[n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ['WALL_X','DOOR_Y','DOOR_SAMPLES','QUERY_CHUNK'] for t in n.targets)]
body += [n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='door_path']
ns={'np':np,'cdist':cdist};exec(compile(ast.Module(body=body,type_ignores=[]),str(source),'exec'),ns)
door_path=ns['door_path']
analysis=json.loads(next((ROOT/'results/AB3').glob('*/analysis.json')).read_text())
physical=[]
for row in analysis['solves']:
    path=ROOT/row['source'];data=np.load(path/'data.npz');goal=np.load(path.parent/'episode.npz')['goal']
    distances=door_path(data['states'][:,-1].astype(float),goal[None].astype(float))[:,0]
    p,c=data['effective_scores'],data['actual_scores'];k=len(c)-1
    physical.append({'pair':row['pair'],'seed':row['seed'],'method':row['method'],'replan':row['replan'],'source':row['source'],
                     'doorway_distance_px':distances.tolist(),
                     'actual_cost_doorway_spearman':float(spearmanr(c,distances).statistic),
                     'deployed_doorway_regret_px':float(distances[k]-distances.min()),
                     'readout_reversal_indices':[i for i in range(k) if c[k]<c[i] and distances[k]>distances[i]],
                     'euclidean_readout_reversal_indices':[i for i in range(k) if c[k]<c[i] and data['distances'][k]>data['distances'][i]],
                     'failed_selection_successful_alternative_indices':[i for i in range(k) if not data['success_flags'][k].any() and data['success_flags'][i].any()],
                     'prediction_reversal_indices':[i for i in range(k) if p[k]<p[i] and c[k]>c[i]]})

ngc=[];geometry=[];ngc_cells=[]
graph_files=list((ROOT/'results/AB3').glob('*/graph.json'))
if graph_files:
    record=json.loads(graph_files[0].read_text());g=np.load(ROOT/record['graph_cache_path'])
    nodes=g['nodes'].astype(float);distance=g['graph_distance'].astype(float)
    def exact_geometry(q,goal):
        ds=np.linalg.norm(nodes-q,axis=1);order=np.argsort(ds,kind='stable');qs=ds[order]
        gs=np.linalg.norm(nodes-goal,axis=1);go=np.argsort(gs,kind='stable');gids=go[:4]
        direct=float(np.linalg.norm(q-goal));switch=direct-min(qs[14],gs[go[14]])
        anchors=order[:4]
        route=float(np.min(ds[anchors,None]+distance[anchors[:,None],gids[None,:]]+gs[gids][None,:]))
        return {'score':direct if switch<=0 else route,'branch':'direct' if switch<=0 else 'graph',
                'anchor_ids':anchors.tolist(),'switch_margin':float(abs(switch)),
                'anchor_gap':float(qs[4]-qs[3]),'radius':float(min(abs(switch),qs[4]-qs[3])/2)}
    for cp in sorted((ROOT/'results/AB3').glob('*/ngc-cell.json')):
        cell=json.loads(cp.read_text());goal=np.load(cp.parent/'episode.npz')['goal'];ngc_cells.append(cell)
        for i in range(len(cell['solves'])):
            data=np.load(cp.parent/f'own-{i}/data.npz');scores=np.load(cp.parent/f'own-{i}/ngc-scores.npz')
            d=door_path(data['states'][:,-1].astype(float),goal[None].astype(float))[:,0]
            k=4;pred,actual=scores['predicted'],scores['actual'];e=np.linalg.norm(data['effective_predictions']-data['actual_latents'],axis=1)
            ngc.append({'pair':cell['pair'],'seed':cell['planner_seed'],'replan':i,'episode_success':cell['success'],
                        'source':str((cp.parent/f'own-{i}').relative_to(ROOT)),'selected_latent_error':float(e[k]),
                        'predicted_scores':pred.tolist(),'actual_scores':actual.tolist(),'doorway_distances_px':d.tolist(),
                        'euclidean_distances_px':data['distances'].tolist(),
                        'prediction_reversal_indices':[j for j in range(k) if pred[k]<pred[j] and actual[k]>actual[j]],
                        'readout_doorway_reversal_indices':[j for j in range(k) if actual[k]<actual[j] and d[k]>d[j]],
                        'readout_euclidean_reversal_indices':[j for j in range(k) if actual[k]<actual[j] and data['distances'][k]>data['distances'][j]],
                        'failed_selection_successful_alternative_indices':[j for j in range(k) if not data['success_flags'][k].any() and data['success_flags'][j].any()]})
            for j in range(5):
                q=data['effective_predictions'][j].astype(float);z=data['actual_latents'][j].astype(float);goal_z=data['goal_latent'].astype(float)
                a,b=exact_geometry(q,goal_z),exact_geometry(z,goal_z);eta=float(np.linalg.norm(q-z))
                certified=eta<a['radius'];change=abs(a['score']-b['score'])
                if certified:assert change<=eta+1e-8
                geometry.append({'pair':cell['pair'],'seed':cell['planner_seed'],'replan':i,'candidate':j,
                                 'prediction_error':eta,'predicted_geometry':a,'actual_geometry':b,
                                 'same_branch':a['branch']==b['branch'],'same_anchor_set':set(a['anchor_ids'])==set(b['anchor_ids']),
                                 'local_sufficient_condition_passed':certified,'exact_geometry_cost_change':change,
                                 'cost_change_exceeds_latent_error':change>eta+1e-8,
                                 'float32_predicted_cost':float(pred[j]),'float32_actual_cost':float(actual[j]),
                                 'float32_vs_float64_predicted_difference':abs(float(pred[j])-a['score']),
                                 'float32_vs_float64_actual_difference':abs(float(actual[j])-b['score'])})

comparisons=[]
for cp in sorted((ROOT/'results/AB3').glob('*/cell.json')):
    cell=json.loads(cp.read_text())
    if cell['pair']>=5 and not all((cp.parent/m/'own-0/data.npz').exists() for m in ['B1-best','B2-best']):continue
    if not (cp.parent/'B1-best/own-0/data.npz').exists():continue
    a=np.load(cp.parent/'B1-best/own-0/data.npz');b=np.load(cp.parent/'B2-best/own-0/data.npz')
    comparisons.append({'pair':cell['pair'],'seed':cell['planner_seed'],
                        'B1_best_initial_predicted':float(a['effective_scores'][-1]),'B2_best_initial_predicted':float(b['effective_scores'][-1]),
                        'B1_best_initial_actual':float(a['actual_scores'][-1]),'B2_best_initial_actual':float(b['actual_scores'][-1]),
                        'B1_best_initial_success':bool(a['success_flags'][-1].any()),'B2_best_initial_success':bool(b['success_flags'][-1].any()),
                        'B1_best_effective_physical_action_max':float(np.abs(a['effective_actions'][-1]).max()),
                        'B1_best_initial_distance':float(a['distances'][-1]),'B2_best_initial_distance':float(b['distances'][-1])})
summaries=[]
for cohort in ['old','new']:
    cells=[c for c in ngc_cells if (c['pair']<5)==(cohort=='old')]
    if cells:summaries.append({'cohort':cohort,'episodes':len(cells),'successes':sum(c['success'] for c in cells),
                               'solve_count':sum(len(c['solves']) for c in cells),
                               'mean_steps':float(np.mean([c['steps'] for c in cells])),
                               'mean_steps_successful_episodes':float(np.mean([c['steps'] for c in cells if c['success']])) if any(c['success'] for c in cells) else None,
                               'mean_initial_prediction_error':float(np.mean([r['selected_latent_error'] for r in ngc if (r['pair']<5)==(cohort=='old') and r['replan']==0])),
                               'mean_solve_prediction_error':float(np.mean([r['selected_latent_error'] for r in ngc if (r['pair']<5)==(cohort=='old')])),
                               'mean_search_cpu_seconds_per_solve':float(np.mean([r['solve_cpu_seconds'] for c in cells for r in c['solves']])),
                               'episode_and_diagnostic_cpu_seconds_total':float(sum(c['execution_and_diagnostic_cpu_seconds'] for c in cells)),
                               'maximum_recorded_optimization_residual':max(r['selected_optimization_residual'] for c in cells for r in c['solves']),
                               'mean_terminal_error_px':float(np.mean([c['physical_terminal_error_px'] for c in cells]))})
diagnostic_summary=[]
for cohort in ['old','new']:
    for method in ['B1-mean','B1-best','B2-mean','B2-best','NGC-B1-best']:
        selected=[r for r in (ngc if method.startswith('NGC') else physical) if (r['pair']<5)==(cohort=='old') and (method.startswith('NGC') or r['method']==method)]
        if not selected:continue
        diagnostic_summary.append({'cohort':cohort,'method':method,'solves':len(selected),
            'with_prediction_reversal':sum(bool(r['prediction_reversal_indices']) for r in selected),
            'with_euclidean_readout_reversal':sum(bool(r['readout_euclidean_reversal_indices' if method.startswith('NGC') else 'euclidean_readout_reversal_indices']) for r in selected),
            'with_doorway_readout_reversal':sum(bool(r['readout_doorway_reversal_indices' if method.startswith('NGC') else 'readout_reversal_indices']) for r in selected),
            'failed_selected_replay_with_successful_alternative':sum(bool(r['failed_selection_successful_alternative_indices']) for r in selected)})
report={'physical_proxy':'Unchanged author door_path; discretized center-line proxy, not exact finite-thickness control value',
        'diagnostic_summary':diagnostic_summary,
        'classical_proxy_diagnostics':physical,'NGC_summary':summaries,'NGC_cells':ngc_cells,'NGC_query_diagnostics':ngc,
        'NGC_local_geometry':geometry,'initial_B1_B2_cross_search_comparisons':comparisons,
        'geometry_summary':{'query_count':len(geometry),'sufficient_condition_passes':sum(r['local_sufficient_condition_passed'] for r in geometry),
                            'branch_changes':sum(not r['same_branch'] for r in geometry),'anchor_set_changes':sum(not r['same_anchor_set'] for r in geometry),
                            'maximum_float32_float64_predicted_cost_difference':max((r['float32_vs_float64_predicted_difference'] for r in geometry),default=0.),
                            'maximum_float32_float64_actual_cost_difference':max((r['float32_vs_float64_actual_difference'] for r in geometry),default=0.),
                            'cost_change_exceeds_latent_error':sum(r['cost_change_exceeds_latent_error'] for r in geometry)},
        'guarantee_limit':'Retrospective actual latent error; no online coverage, global physical guarantee or originality claim.'}
# Undefined correlations (all ties) are explicit nulls.
def clean(x):
    if isinstance(x,dict):return {k:clean(v) for k,v in x.items()}
    if isinstance(x,list):return [clean(v) for v in x]
    if isinstance(x,float) and not np.isfinite(x):return None
    return x
(OUT/'attribution.json').write_text(json.dumps(clean(report),indent=2,allow_nan=False)+'\n')
print(json.dumps({'NGC':summaries,'geometry':report['geometry_summary'],'cross_search':comparisons},indent=2))
