"""Established best-so-far return, without changing the AB2 CEM search.

Attributed to the best sampled trajectory / mean comparison discussed in
Pinneri et al., CoRL 2020, section 3.3, Algorithm 1 and Appendix E.3.
This implements only a return rule, not the complete iCEM algorithm.
"""
from pathlib import Path
import json
import time
import numpy as np
import torch
from runtime import ROOT, AuditedCost, expand, info_for, inverse, effective, saturation, solve


def select_record(directory, mean, mean_score):
    """Predicted scores only; exact ties prefer mean, then earliest sample."""
    best, score, origin = mean.copy(), float(mean_score), {'kind': 'mean'}
    for iteration in range(30):
        with np.load(Path(directory)/f'iteration-{iteration:02d}.npz') as data:
            index = int(np.argmin(data['scores']))
            candidate_score = float(data['scores'][index])
            assert np.isfinite(data['scores']).all()
            if candidate_score < score:
                best, score = data['actions'][index].copy(), candidate_score
                origin = {'kind': 'sample', 'iteration': iteration, 'candidate': index}
    return best, score, origin


@torch.inference_mode()
def solve_best(model, mode, seed, image, goal, directory, solver, rng):
    began_cpu, began_wall = time.process_time(), time.monotonic()
    mean, reference, first = solve(model, mode, seed, image, goal, directory, solver, rng)
    selected, selected_score, origin = select_record(directory, mean, reference['predicted_score'])
    # Audit query is downstream of selection and cannot change the winner.
    cost = AuditedCost(model, mode)
    context = expand(info_for(image, goal), 1)
    audit_score = float(cost.get_cost(context, torch.from_numpy(selected[None, None]))[0, 0])
    predicted = context['predicted_emb'][0, 0, -1].numpy().copy()
    assert np.isclose(audit_score, selected_score, atol=1e-4, rtol=1e-5)
    denominator = min(reference['sampled_minimum_score'], reference['predicted_score'])
    assert selected_score == denominator
    result = dict(reference, method=mode+'-best', selection=origin,
                  mean_predicted_score=reference['predicted_score'],
                  selected_recorded_score=selected_score, selected_audit_score=audit_score,
                  selected_minus_mean=selected_score-reference['predicted_score'],
                  selected_optimization_residual=selected_score-denominator,
                  planning_and_return_cpu_seconds=time.process_time()-began_cpu,
                  planning_and_return_wall_seconds=time.monotonic()-began_wall,
                  selection_scoring_sequences=9001, extra_audit_sequences=1,
                  selected_saturation={k:float(v[0]) for k,v in saturation(selected[None]).items()})
    np.savez_compressed(Path(directory)/'selected.npz', actions=selected, mean_actions=mean,
                        raw_commands=inverse(selected), effective_model_actions=effective(selected),
                        predicted_terminal=predicted, recorded_score=selected_score, audit_score=audit_score)
    (Path(directory)/'selection.json').write_text(json.dumps(result,indent=2)+'\n')
    return selected, mean, result, first


def check_initial_reference(directory, pair, seed, mode):
    old=next((ROOT/'results/AB2').glob(f'*-pair{pair}-seed{seed}'))/mode/'solve-0'
    max_cost=0.;exact_cost=True
    for i in range(30):
        with np.load(old/f'iteration-{i:02d}.npz') as a, np.load(Path(directory)/f'iteration-{i:02d}.npz') as b:
            assert np.array_equal(a['actions'],b['actions']),(pair,seed,mode,i,'actions')
            exact_cost &= np.array_equal(a['scores'],b['scores'])
            max_cost=max(max_cost,float(np.max(np.abs(a['scores']-b['scores']))))
            assert np.allclose(a['scores'],b['scores'],atol=1e-4,rtol=1e-5)
    with np.load(old/'returned.npz') as a,np.load(Path(directory)/'returned.npz') as b:
        assert np.array_equal(a['actions'],b['actions'])
    result={'reference':str(old.relative_to(ROOT)),'all_9000_actions_bitwise_equal':True,
            'all_costs_bitwise_equal':bool(exact_cost),'maximum_cost_difference':max_cost,
            'mean_actions_bitwise_equal':True}
    (Path(directory)/'AB2_comparability.json').write_text(json.dumps(result,indent=2)+'\n')
    return result
