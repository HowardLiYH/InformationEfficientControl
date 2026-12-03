"""Independent finite arithmetic checks for analysis, no simulator/model access."""
import itertools
import json
import math
import os
from pathlib import Path
import numpy as np
import scipy
from analysis_statistics import (exact_binomial, independent_binomial_reference,
                                 regret_interval, finite_cohort_effect,
                                 fixed_seed_source_bootstrap)

checked = 0
max_error = 0.
minimum_coverage = 1.
for n in (1, 2, 4, 8, 16):
    for alpha in (.05, .05/48, .05/192):
        intervals = []
        for k in range(n+1):
            actual = exact_binomial(k, n, alpha)
            reference = independent_binomial_reference(k, n, alpha)
            error = max(abs(a-b) for a, b in zip(actual, reference))
            max_error = max(max_error, error)
            assert error < 1e-9, (n, k, alpha, actual, reference)
            intervals.append(actual)
            checked += 1
        assert intervals[0][0] == 0 and intervals[-1][1] == 1
        assert abs(intervals[0][1]-(1-(alpha/2)**(1/n))) < 1e-9
        # Explicit binomial summation, independent of SciPy distribution methods.
        for p in np.linspace(0, 1, 101):
            coverage = math.fsum(math.comb(n, k)*p**k*(1-p)**(n-k)
                                for k, (lo, hi) in enumerate(intervals)
                                if lo-1e-10 <= p <= hi+1e-10)
            assert coverage >= 1-alpha-1e-10, (n, alpha, p, coverage)
            minimum_coverage = min(minimum_coverage, coverage)

# Regret bounds are attained at corners of the probability rectangle. This
# checks singleton equality and avoids counting p_b-p_b as interval uncertainty.
regret_cases = 0
for intervals in ({'U': [.1, .9]},
                  {'U': [0., .4], 'G': [.2, .6]},
                  {'U': [.1, .2], 'G': [.5, .7], 'E': [.8, 1.]},
                  {'U': [0., 0.], 'G': [1., 1.]}):
    keys = list(intervals)
    corners = list(itertools.product(*(intervals[k] for k in keys)))
    for selected in keys:
        truth = [max(corner)-corner[keys.index(selected)] for corner in corners]
        observed = regret_interval(intervals, selected)
        assert np.allclose(observed, [min(truth), max(truth)], atol=1e-12)
        regret_cases += 1

same = finite_cohort_effect([
    dict(source=1, n=16, chosen_hits=0, reference_hits=0, identical_prefix=True),
    dict(source=2, n=16, chosen_hits=16, reference_hits=16, identical_prefix=True)])
assert same['estimate'] == 0 and same['interval'] == [0., 0.]
different = finite_cohort_effect([
    dict(source=1, n=16, chosen_hits=0, reference_hits=0, identical_prefix=False)])
assert different['interval'][0] < 0 < different['interval'][1]

# Two configurations share exactly the same stream randomness. Source outcomes
# are therefore dependent. Enumerate every count for paired complement outcomes
# at n=4; the finite-cohort interval still covers its stated target conservatively.
dependent_coverage = []
for p in (.01, .1, .3, .5, .7, .9, .99):
    mass = 0.
    for k in range(5):
        rows = [dict(source=i, n=4, chosen_hits=k, reference_hits=4-k,
                     identical_prefix=False) for i in (1, 2)]
        lo, hi = finite_cohort_effect(rows)['interval']
        if lo <= 2*p-1 <= hi:
            mass += math.comb(4, k)*p**k*(1-p)**(4-k)
    assert mass >= .95-1e-10, (p, mass)
    dependent_coverage.append(dict(p=p, coverage=mass))

degenerate = fixed_seed_source_bootstrap([0., 0., 0.])
assert degenerate['degenerate'] and degenerate['interval'] == [0., 0.]
nondegenerate = fixed_seed_source_bootstrap([-.5, 0., .5, 1.])
assert not nondegenerate['degenerate'] and nondegenerate['estimate'] == .25
assert nondegenerate == fixed_seed_source_bootstrap([-.5, 0., .5, 1.])
invalid_checks = 0
for fn, args in (
    (exact_binomial, (1, 0)),
    (exact_binomial, (3, 2)),
    (finite_cohort_effect, ([],)),
    (finite_cohort_effect, ([dict(source=1, n=4, chosen_hits=1,
                                reference_hits=2, identical_prefix=True)],)),
    (fixed_seed_source_bootstrap, ([0.],))):
    try:
        fn(*args)
    except ValueError:
        invalid_checks += 1
    else:
        raise AssertionError('invalid input accepted')

report = dict(passed=True, scipy_version=scipy.__version__,
              binomial_interval_comparisons=checked, max_interval_error=max_error,
              coverage_grid_minimum=minimum_coverage,
              coverage_grid_is_not_a_general_coverage_proof=True,
              regret_corner_cases=regret_cases,
              dependent_source_examples=dependent_coverage,
              invalid_input_checks=invalid_checks,
              experiment_outcomes_accessed=False, simulator_calls=0, model_calls=0,
              classification='verification of established statistical consequences')
out = Path(os.environ['IEC_PROFILE_RUN_DIR'])/'audit-statistics.json'
with out.open('w') as f:
    json.dump(report, f, indent=2)
    f.write('\n')
    f.flush()
    os.fsync(f.fileno())
print(json.dumps(report), flush=True)
