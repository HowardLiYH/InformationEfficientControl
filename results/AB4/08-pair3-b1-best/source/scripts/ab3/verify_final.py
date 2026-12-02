"""Independent checks of saved actions, costs and actual episode prefixes only."""
import hashlib
import json
import os
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_AB3_RUN_DIR'])
base=ROOT/'results/AB3';checks=[];calls=[];ngc_discrepancies=[]

def check_episode(directory,episode,method):
    trajectory=np.load(directory/'episode.npz');steps=episode['steps']
    assert len(trajectory['states'])==steps+1
    assert len(trajectory['raw_actions'])==steps
    distance=np.linalg.norm(trajectory['states']-trajectory['goal'],axis=1)
    assert np.isclose(distance[-1],episode['physical_terminal_error_px'])
    # The contract stops at the first post-action hit, never at initialization.
    assert bool((distance[1:]<16).any())==episode['success']
    if episode['success']:assert int(np.flatnonzero(distance[1:]<16)[0])+1==steps
    else:assert steps==50
    best=method.endswith('best');maximum_difference=0.
    for i,row in enumerate(episode['solves']):
        sd=directory/f'solve-{i}';ret=np.load(sd/'returned.npz')
        mean_score=float(ret['predicted_score']);pool=[mean_score];origins=[('mean',-1,-1)]
        blocks=[]
        for j in range(30):
            d=np.load(sd/f'iteration-{j:02d}.npz')
            assert d['actions'].shape==(300,5,10) and d['scores'].shape==(300,)
            assert np.isfinite(d['actions']).all() and np.isfinite(d['scores']).all()
            blocks.append(d['actions']);pool.extend(d['scores'].astype(float).tolist())
            origins.extend(('sample',j,k) for k in range(300))
        minimum_index=int(np.argmin(pool));minimum=pool[minimum_index]
        if best:
            chosen=np.load(sd/'selected.npz');selection=json.loads((sd/'selection.json').read_text())
            assert float(chosen['recorded_score'])==minimum==selection['selected_recorded_score']
            kind,iteration,index=origins[minimum_index]
            action=ret['actions'] if kind=='mean' else blocks[iteration][index]
            assert np.array_equal(action,chosen['actions'])
            assert selection['selection']['kind']==kind
            if kind=='sample':assert (selection['selection']['iteration'],selection['selection']['candidate'])==(iteration,index)
            assert selection['selected_optimization_residual']==0.
            maximum_difference=max(maximum_difference,abs(float(chosen['audit_score'])-minimum))
            if method.startswith('NGC'):
                ngc_discrepancies.append({'path':str(sd.relative_to(ROOT)),'recorded_score':minimum,
                    'audit_score':float(chosen['audit_score']),'within_tolerance':bool(np.isclose(chosen['audit_score'],minimum,atol=1e-4,rtol=1e-5))})
        else:action=ret['actions']
        diag=np.load(directory/f'own-{i}/data.npz')
        assert np.array_equal(action,diag['plans'][-1])
        low=25*i;high=min(25*(i+1),steps)
        assert np.array_equal(trajectory['states'][low:high+1],diag['states'][-1,:high-low+1])
        assert np.array_equal(trajectory['normalized_actions'][low:high],action.reshape(25,2)[:high-low])
        calls.append({'method':method,'pair':episode['pair'],'seed':episode['planner_seed'],'replan':i,
            'search_sequences':9000,'mean_sequences':1,'selected_audit_sequences':int(best),
            'diagnostic_prediction_sequences':10,'diagnostic_simulator_sequences':5,
            'ngc_stored_latent_objective_scores':10 if method.startswith('NGC') else 0,
            'source':str(sd.relative_to(ROOT))})
    checks.append({'method':method,'pair':episode['pair'],'seed':episode['planner_seed'],
        'all_search_records_checked':True,'selection_matches_independent_pool_argmin':best,
        'actual_state_and_action_prefixes_exact':True,'first_success_verified':True,
        'maximum_selected_requery_difference':maximum_difference})

for cp in sorted(base.glob('*/cell.json')):
    cell=json.loads(cp.read_text())
    for ep in cell['episodes']:check_episode(cp.parent/ep['method'],ep,ep['method'])
    if cell['pair']>=5:
        for mode in ['B1','B2']:
            for i in range(30):
                a=np.load(cp.parent/f'{mode}-mean/solve-0/iteration-{i:02d}.npz')
                b=np.load(cp.parent/f'{mode}-best/solve-0/iteration-{i:02d}.npz')
                assert np.array_equal(a['actions'],b['actions']) and np.array_equal(a['scores'],b['scores'])
for cp in sorted(base.glob('*/ngc-cell.json')):
    ep=json.loads(cp.read_text());check_episode(cp.parent,ep,ep['method'])
    reference=next(d/f'B1-best/solve-0/iteration-00.npz' for d in base.glob(f'*-pair{ep["pair"]}-seed{ep["planner_seed"]}') if (d/'B1-best/solve-0/iteration-00.npz').exists())
    assert np.array_equal(np.load(reference)['actions'],np.load(cp.parent/'solve-0/iteration-00.npz')['actions'])

classic_cells=[json.loads(p.read_text()) for p in base.glob('*/cell.json')]
ngc_cells=[json.loads(p.read_text()) for p in base.glob('*/ngc-cell.json')]
keys={(c['pair'],c['planner_seed']) for c in classic_cells}
assert len(keys)==len(classic_cells)==14
assert keys=={(p,s) for p in range(7) for s in (42,43)}
assert len(ngc_cells)==14 and {(c['pair'],c['planner_seed']) for c in ngc_cells}==keys
assert len(checks)==50

comparability=[json.loads(p.read_text()) for p in base.glob('*/B*-best/solve-0/AB2_comparability.json')]
assert len(comparability)==20 and all(r['all_9000_actions_bitwise_equal'] and r['all_costs_bitwise_equal'] and r['mean_actions_bitwise_equal'] for r in comparability)
graph=json.loads(next(base.glob('*/graph.json')).read_text());cache=ROOT/graph['graph_cache_path']
assert hashlib.sha256(cache.read_bytes()).hexdigest()==graph['graph_cache_sha256']
g=np.load(cache);assert g['nodes'].shape==(5000,192) and g['graph_distance'].shape==(5000,5000)
assert np.isfinite(g['graph_distance']).all() and np.allclose(g['graph_distance'],g['graph_distance'].T)
assert np.all(np.diag(g['graph_distance'])==0)
assert hashlib.sha256(g['nodes'].tobytes()).hexdigest()==graph['node_latents_sha256']
assert hashlib.sha256(g['graph_distance'].tobytes()).hexdigest()==graph['graph_distance_float32_sha256']
report={'checks_passed':True,'episode_checks':checks,'query_accounting':calls,
    'query_totals':{k:sum(r[k] for r in calls) for k in ['search_sequences','mean_sequences','selected_audit_sequences','diagnostic_prediction_sequences','diagnostic_simulator_sequences','ngc_stored_latent_objective_scores']},
    'AB2_initial_comparisons':comparability,'NGC_requery_comparisons':ngc_discrepancies,
    'graph_shape_symmetry_finiteness_hash_checks_passed':True,
    'no_new_model_simulator_or_controller_queries':True,
    'checks_are_implementation_integrity_not_independent_scientific_validation':True}
(OUT/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'checks_passed':True,'episodes':len(checks),'solves':len(calls),
    'NGC_requery_outside_tolerance':sum(not r['within_tolerance'] for r in ngc_discrepancies)},indent=2))
