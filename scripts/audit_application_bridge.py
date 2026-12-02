#!/usr/bin/env python3
"""Released-outcome reanalysis and existing-NGC cost conformance; no training."""
import csv
import hashlib
import importlib.metadata
import importlib.util
import json
import os
from pathlib import Path
import platform
import time

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(os.environ['IEC_AB_RUN_DIR'])
SRC = ROOT / 'references/ApplicationBridge/ngc'


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def write(name, obj):
    (OUT / name).write_text(json.dumps(obj, indent=2, allow_nan=False) + '\n')


manifest = json.loads((SRC / 'SOURCE_MANIFEST.json').read_text())
for row in manifest['records']:
    assert hashlib.sha256((SRC / row['path']).read_bytes()).hexdigest() == row['sha256']

import numpy as np
import torch
torch.set_num_threads(1)
torch.set_num_interop_threads(1)
assert not torch.cuda.is_initialized()
environment = {'python': platform.python_version(), 'platform': platform.platform(),
               'torch_threads': torch.get_num_threads(), 'torch_interop_threads': torch.get_num_interop_threads(),
               'device': 'cpu', 'packages': {n: importlib.metadata.version(n) for n in ['numpy', 'scipy', 'torch']}}
write('environment.json', environment)
author_success = load('author_success', SRC / 'analysis/success.py')
graph = load('author_graph', SRC / 'ngc/graph.py')
cost_module = load('author_cost', SRC / 'ngc/cost.py')

# Validate the entire selected source contract, retaining every success/failure.
raw = {}
timings = []
for path in sorted((SRC / 'results/ladder/reacher').glob('*.json')):
    result = json.loads(path.read_text())
    assert result['task'] == 'reacher' and result['protocol'] == 'main'
    assert result['dynamics'] == 'learned'
    assert result['num_samples'] == 300 and result['topk'] == 30
    assert result['goal_offset'] in [25, 50, 100]
    assert result['eval_budget'] == 2 * result['goal_offset']
    assert result['planner_seed'] in [42, 43, 44]
    assert len(result['pairs']) == 100
    if result['cost'] == 'ngc':
        assert result['neighbors'] == 15 and result['anchors'] == 4 and result['rule'] == 'mutual'
        assert result['graph']['nodes'] == 5000
    else:
        assert result['cost'] == 'l2'
    pairs = json.loads((SRC / result['pair_set']).read_text())
    assert pairs['goal_offset'] == result['goal_offset']
    assert len({p['episode_id'] for p in pairs['pairs']}) == 100
    expected = {p['pair_id']: p for p in pairs['pairs']}
    assert {p['pair_id'] for p in result['pairs']} == set(expected)
    for p in result['pairs']:
        assert type(p['success']) is bool
        assert p['episode_id'] == expected[p['pair_id']]['episode_id']
        assert p['start_step'] == expected[p['pair_id']]['start_step']
        key = (result['goal_offset'], result['pair_set'], p['pair_id'], result['planner_seed'], result['cost'])
        assert key not in raw
        raw[key] = (int(p['success']), p['episode_id'], p['start_step'])
    assert abs(sum(int(p['success']) for p in result['pairs']) / 100 - result['success_rate']) < 1e-12
    timings.append({'file': path.name, 'upstream_device': result['device'],
                    'upstream_evaluation_seconds': result['evaluation_seconds'],
                    'upstream_solve_count': len(result['solve_seconds']),
                    'upstream_solve_seconds_sum': sum(result['solve_seconds'])})
assert len(raw) == 5400
write('upstream_timings.json', timings)

summary, paired_rows = [], []
for offset in [25, 50, 100]:
    paths = {method: sorted((SRC / 'results/ladder/reacher').glob(f'{method}-offset{offset}-seed*-planner*.json')) for method in ['l2', 'ngc']}
    arms = {method: author_success.pair_success(p) for method, p in paths.items()}
    keys, a, b = author_success.paired(arms['l2'], arms['ngc'])
    assert len(keys) == 300
    for method in ['l2', 'ngc']:
        for key, row in arms[method].items():
            assert sorted(row['planner_seeds']) == [42, 43, 44]
            total = sum(raw[(offset, *key, seed, method)][0] for seed in [42, 43, 44])
            assert abs(total / 3 - row['success']) < 1e-14
    # A new bootstrap seed stream per offset, unlike the upstream all-task draw order.
    rng = np.random.default_rng(20260920)
    record = author_success.difference(a, b, np.arange(300), rng)
    record.update(goal_offset=offset, pairs_tied=int((a == b).sum()),
                  l2_failed_planner_outcomes=int(round((1-a).sum()*3)),
                  ngc_failed_planner_outcomes=int(round((1-b).sum()*3)),
                  l2_pairs_with_any_failure=int((a < 1).sum()),
                  ngc_pairs_with_any_failure=int((b < 1).sum()),
                  source_contract_checks=True)
    episode_units = np.array([arms['l2'][key]['episode_id'] for key in keys])
    record['distinct_episodes'] = int(len(set(episode_units.tolist())))
    record['distinct_episode_start_pairs'] = len({(arms['l2'][key]['episode_id'], arms['l2'][key]['start_step']) for key in keys})
    # Preserve the prespecified pair bootstrap. If pair seeds reuse episodes,
    # additionally expose that dependence via an episode-cluster sensitivity.
    record['episode_cluster_ci95_sensitivity'] = author_success.interval(b-a, episode_units, np.random.default_rng(20260920)) if len(set(episode_units.tolist())) < 300 else None
    # Independent integer reconstruction, separate from author aggregation.
    for method, field in [('l2', 'first'), ('ngc', 'second')]:
        total = sum(v[0] for k, v in raw.items() if k[0] == offset and k[-1] == method)
        assert abs(record[field] - 100*total/900) < 1e-12
    for i, (pair_set, pair_id) in enumerate(keys):
        r = arms['l2'][(pair_set, pair_id)]
        paired_rows.append(dict(goal_offset=offset, pair_set=pair_set, pair_id=pair_id,
                                episode_id=r['episode_id'], start_step=r['start_step'],
                                l2_success=float(a[i]), ngc_success=float(b[i]),
                                delta=float(b[i]-a[i])))
    summary.append(record)
write('reacher_reanalysis.json', summary)
with (OUT / 'paired_outcomes.csv').open('w') as f:
    writer = csv.DictWriter(f, fieldnames=list(paired_rows[0])); writer.writeheader(); writer.writerows(paired_rows)
print(json.dumps({'reacher_reanalysis': summary}, indent=2), flush=True)

# Analytical fixture: complete 15-NN graph on 16 points, published four anchors.
# Four closest goal anchors on the positive axis; 12 unit-circle nodes.
# This is not a learned latent cloud, physical rollout or modified benchmark.
theta = np.arange(12)*2*np.pi/12
nodes = np.vstack([np.column_stack([np.array([.80,.82,.84,.86]), np.zeros(4)]),
                   np.column_stack([np.cos(theta), np.sin(theta)])])
nodes, dist, bridges = graph.build_graph(nodes, neighbors=15, rule='mutual')
assert not bridges
assert np.allclose(dist, np.linalg.norm(nodes[:, None]-nodes[None, :], axis=-1), atol=1e-12)
ngc = cost_module.NGCCost(nodes, dist, neighbors=15, anchors=4).cpu().eval()
goal = np.zeros(2)


def exact_cost(q):
    d_q = np.linalg.norm(nodes-q, axis=1); d_g = np.linalg.norm(nodes-goal, axis=1)
    iq = np.argsort(d_q, kind='stable'); ig = np.argsort(d_g, kind='stable')
    radius = min(d_q[iq[14]], d_g[ig[14]])
    direct = np.linalg.norm(q-goal)
    route = min(d_q[i]+dist[i,j]+d_g[j] for i in iq[:4] for j in ig[:4])
    return float(direct if direct <= radius else route), {'branch_margin': float(abs(direct-radius)),
        'anchor_margin': float((d_q[iq[4]]-d_q[iq[3]])/2), 'direct':float(direct), 'route':float(route)}


def published_cost(q):
    with torch.inference_mode():
        return float(ngc({'predicted_emb': torch.tensor(q, dtype=torch.float32).reshape(1,1,1,2),
                          'goal_emb': torch.zeros(1,1,2)}).item())


witness=[]
for eps in [1e-2, 1e-3, 1e-4]:
    q_left=np.array([-1+eps,0.]); q_right=np.array([-1-eps,0.])
    cl=published_cost(q_left); cr=published_cost(q_right)
    el,ml=exact_cost(q_left); er,mr=exact_cost(q_right)
    assert abs(el-(1-eps)) < 1e-12 and abs(er-(2.6+eps)) < 1e-12
    witness.append(dict(epsilon=eps, query_distance=2*eps, source_cost_left=cl, source_cost_right=cr,
                        exact_cost_left=el, exact_cost_right=er, amplification=(cr-cl)/(2*eps),
                        source_vs_exact_max_error=max(abs(cl-el),abs(cr-er))))
    write('cost_progress.json', witness)
    # The released float32 matrix-product cdist explicitly warns of cancellation
    # near a graph node. Preserve discrepancies; do not treat it as exact arithmetic.
    # The mathematical claim tested here is the finite jump, not 1e-4 precision.
    assert cr-cl > 1.59

# Check sufficient local branch/anchor margin on deterministic, nonboundary queries.
# A fixture corroborates the separate proof; it does not establish global validity.
local=[]
for q in [np.array([.32,.21]), np.array([-1.21,.13]), np.array([.51,-.29])]:
    c,m=exact_cost(q); radius=min(m['branch_margin']/2,m['anchor_margin'])
    assert radius>0
    eps=min(radius/3,1e-3)
    checks=[]
    for direction in [np.array([1.,0.]),np.array([0.,1.]),np.array([.6,.8]),np.array([-.6,-.8])]:
        new,_=exact_cost(q+eps*direction)
        assert abs(new-c)<=eps+1e-12
        checks.append(float(abs(new-c)/eps))
    local.append(dict(query=q.tolist(), certified_radius=radius, tested_error=eps, ratios=checks))
write('ngc_cost_diagnostic.json', {'classification':'synthetic conformance fixture; no physical-control inference',
       'nodes':nodes.tolist(), 'neighbors':15, 'anchors':4, 'bridge_edges':bridges,
       'global_1_lipschitz_conjecture':'disproved for this published readout',
       'witness':witness, 'local_margin_checks':local,
       'count':{'paired_source_records':5400,'source_files':54,'pair_summary_rows':900,
                'jump_pairs':3,'local_perturbations':12}})
print(json.dumps({'cost_witness':witness,'local_checks':len(local)*4,'status':'passed'},indent=2),flush=True)
