"""Analysis-only uncertainty helpers; no planner, simulator or selection changes.

See Campaign/SEED_AND_SOURCE_UNCERTAINTY.md. Call only inside the serial charged
analysis worker. Fixed-stream source bootstrap and fresh-stream uncertainty are
different targets. These functions do not infer missing outcomes or denominators.
"""
import math
import numpy as np
from scipy.stats import binomtest


def exact_binomial(k, n, alpha=.05):
    """Marginal two-sided Clopper-Pearson interval, not family coverage."""
    if not (isinstance(k, (int, np.integer)) and isinstance(n, (int, np.integer))
            and 0 <= k <= n and n > 0 and 0 < alpha < 1):
        raise ValueError((k, n, alpha))
    ci = binomtest(int(k), int(n)).proportion_ci(1-alpha, method='exact')
    return [float(ci.low), float(ci.high)]


def independent_binomial_reference(k, n, alpha=.05):
    """Small-n reference using explicit finite sums/bisection, not SciPy tails.

    Only an audit reference. Outward padding avoids overstating floating-point
    precision. The campaign's n<=16 is far below the explicit supported limit.
    """
    if not (isinstance(k, int) and isinstance(n, int) and 0 <= k <= n <= 512
            and n > 0 and 0 < alpha < 1):
        raise ValueError((k, n, alpha))
    target = alpha/2

    def probability(p, indices):
        return math.fsum(math.comb(n, j)*p**j*(1-p)**(n-j) for j in indices)

    lower = 0.
    if k:
        lo, hi = 0., 1.
        for _ in range(70):
            mid = (lo+hi)/2
            if probability(mid, range(k, n+1)) < target:
                lo = mid
            else:
                hi = mid
        lower = max(0., lo-1e-12)
    upper = 1.
    if k != n:
        lo, hi = 0., 1.
        for _ in range(70):
            mid = (lo+hi)/2
            if probability(mid, range(k+1)) > target:
                lo = mid
            else:
                hi = mid
        upper = min(1., hi+1e-12)
    return [lower, upper]


def regret_interval(intervals, selected):
    """Requires simultaneously valid intervals keyed by unique physical prefix."""
    if selected not in intervals:
        raise ValueError('selected prefix absent')
    for lo, hi in intervals.values():
        if not 0 <= lo <= hi <= 1:
            raise ValueError('invalid interval')
    lo_b, hi_b = intervals[selected]
    others = [value for key, value in intervals.items() if key != selected]
    return [max([0.] + [lo-hi_b for lo, hi in others]),
            max([0.] + [hi-lo_b for lo, hi in others])]


def finite_cohort_effect(rows, alpha=.05):
    """Rows: source, n, chosen_hits, reference_hits, identical_prefix.

    All rows must be complete fresh-assessment cells. Caller handles absorption
    and structural exclusions separately. Source dependence is allowed, while
    binomial iid-stream assumptions must hold within each source/prefix.
    """
    if not rows or not 0 < alpha < 1:
        raise ValueError('nonempty complete cohort and valid alpha required')
    if len({r['source'] for r in rows}) != len(rows):
        raise ValueError('one row per source/configuration required')
    intervals, differences = [], []
    marginal_alpha = alpha/(2*len(rows))
    for r in rows:
        k, b, n = r['chosen_hits'], r['reference_hits'], r['n']
        chosen = exact_binomial(k, n, marginal_alpha)
        baseline = exact_binomial(b, n, marginal_alpha)
        if r['identical_prefix']:
            if k != b:
                raise ValueError('identical prefix has contradictory outcomes')
            interval = [0., 0.]
        else:
            interval = [chosen[0]-baseline[1], chosen[1]-baseline[0]]
        intervals.append(interval)
        differences.append((k-b)/n)
    return dict(estimate=float(np.mean(differences)),
                interval=np.mean(intervals, axis=0).tolist(),
                source_count=len(rows), family_alpha=alpha,
                interval_alpha=marginal_alpha, per_source_intervals=intervals,
                target='finite observed cohort, conditional on estimation selection',
                assumptions='iid continuation streams within each source/prefix; no source independence required')


def fixed_seed_source_bootstrap(source_differences, seed=20261203, draws=10000,
                                alpha=.05):
    """Approximate source variation conditional on the fixed seed bank.

    Pass one stratum at a time, one pre-averaged paired effect per complete source.
    This is not a confidence interval over arbitrary future seed banks.
    """
    values = np.asarray(source_differences, dtype=float)
    if (values.ndim != 1 or len(values) < 2 or not np.isfinite(values).all()
            or not 0 < alpha < 1 or draws < 2):
        raise ValueError('need at least two complete source effects')
    rng = np.random.default_rng(seed)
    means = values[rng.integers(0, len(values), size=(draws, len(values)))].mean(1)
    return dict(estimate=float(values.mean()), source_count=len(values),
                interval=np.quantile(means, [alpha/2, 1-alpha/2]).tolist(),
                degenerate=bool(np.ptp(means) == 0), seed=seed, draws=draws,
                target='source variation conditional on the frozen seed bank',
                assumptions='exchangeable sources within this stratum; approximate percentile bootstrap')
