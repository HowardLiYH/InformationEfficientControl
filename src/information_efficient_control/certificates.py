"""Data Informativity Thms 16–17 and book (edition 1) Thm 6.25.

Floating-point candidates, not formal certificates. See mathematics/R2A.
All feedback conventions are u = K x; P is the dual Lyapunov matrix.
"""
from __future__ import annotations

import warnings
import cvxpy as cp
import numpy as np
from scipy.linalg import solve_discrete_lyapunov


def matrix(value, shape=None):
    a = np.asarray(value, dtype=float)
    if a.ndim != 2 or not np.isfinite(a).all() or (shape and a.shape != shape):
        raise ValueError('Expected finite matrix with the specified dimensions.')
    return a


def symmetric(value):
    a = matrix(value)
    if a.shape[0] != a.shape[1] or not np.allclose(a, a.T, rtol=0, atol=1e-12):
        raise ValueError('Expected symmetric matrix.')
    return a


def mineig(a):
    return float(np.linalg.eigvalsh((a + a.T) / 2).min())


def data(xm, xp, u):
    xm, xp, u = matrix(xm), matrix(xp), matrix(u)
    n, t = xm.shape
    if n < 1 or t < 1 or xp.shape != (n, t) or u.shape[1] != t or u.shape[0] < 1:
        raise ValueError('Data dimensions must be n×T, n×T, m×T with n,m,T positive.')
    return xm, xp, u


def exact_consistency(xm, xp, u, tolerance=1e-10):
    xm, xp, u = data(xm, xp, u)
    d = np.vstack((xm, u))
    residual = float(np.linalg.norm(xp - xp @ np.linalg.pinv(d) @ d))
    if residual > tolerance * max(1.0, np.linalg.norm(xp)):
        raise ValueError('Exact-data compatible class is empty at the stated tolerance.')
    return residual


def right_inverse_audit(xm, xp, u, g, tolerance=1e-9):
    xm, xp, u = data(xm, xp, u)
    consistent = exact_consistency(xm, xp, u)
    n, t = xm.shape
    g = matrix(g, (t, n))
    residual = float(np.linalg.norm(xm @ g - np.eye(n)))
    f, k = xp @ g, u @ g
    radius = float(np.max(np.abs(np.linalg.eigvals(f))))
    stable = radius < 1 - tolerance and residual <= tolerance
    p = solve_discrete_lyapunov(f, np.eye(n)) if stable else None
    return {'G': g.tolist(), 'K': k.tolist(), 'F': f.tolist(),
            'right_inverse_residual': residual, 'consistency_residual': consistent,
            'spectral_radius': radius, 'numerically_stable_right_inverse': bool(stable),
            'P': None if p is None else p.tolist(),
            'lyapunov_min_eigenvalue': None if p is None else mineig(p-f@p@f.T)}


def pi_audit(value, q, tolerance=1e-10):
    """Numerical Pi-class check; estimated nullspaces are tolerance-dependent."""
    n = symmetric(value)
    if not isinstance(q, int) or not 0 < q < len(n):
        raise ValueError('Invalid QMI partition.')
    a, b, c = n[:q, :q], n[:q, q:], n[q:, q:]
    eig, v = np.linalg.eigh(c)
    scale = max(1.0, float(np.linalg.norm(n, 2)))
    cutoff = tolerance * scale
    null = v[:, np.abs(eig) <= cutoff]
    active = np.abs(eig) > cutoff
    inv = (v[:, active] / eig[active]) @ v[:, active].T if active.any() else np.zeros_like(c)
    s = a - b @ inv @ b.T
    kernel_residual = float(np.linalg.norm(b @ null))
    valid = eig.max() <= cutoff and kernel_residual <= cutoff and mineig(s) >= -cutoff
    return {'valid_at_tolerance': bool(valid), 'tolerance': tolerance, 'scaled_cutoff': cutoff,
            'lower_eigenvalues': eig.tolist(), 'estimated_kernel_dimension': int(null.shape[1]),
            'kernel_residual': kernel_residual, 'schur_eigenvalues': np.linalg.eigvalsh(s).tolist(),
            'generalized_slater_at_tolerance': bool(mineig(s) > cutoff),
            'ordinary_slater_at_tolerance': bool(np.linalg.eigvalsh(s).max() > cutoff)}


def noisy_data_matrix(xm, xp, u, phi):
    xm, xp, u = data(xm, xp, u)
    n, t = xm.shape
    m = u.shape[0]
    phi = symmetric(phi)
    if phi.shape != (n+t, n+t):
        raise ValueError('Phi must have dimension n+T.')
    lift = np.block([[np.eye(n), xp], [np.zeros((n, n)), -xm],
                     [np.zeros((m, n)), -u]])
    return lift @ phi @ lift.T


def noisy_block(p, l, beta, ndata):
    """Independent NumPy assembly of book (6.29), alpha=1."""
    p = symmetric(p)
    n = len(p)
    l = matrix(l)
    m = l.shape[0]
    if l.shape[1] != n or ndata.shape != (2*n+m, 2*n+m):
        raise ValueError('L/N dimensions disagree.')
    f = np.zeros((3*n+m, 3*n+m))
    i, j, k, h = slice(0,n), slice(n,2*n), slice(2*n,2*n+m), slice(2*n+m,3*n+m)
    f[i,i], f[j,j], f[h,h] = p-beta*np.eye(n), -p, p
    f[j,k], f[k,j], f[k,h], f[h,k] = -l.T, -l, l, l.T
    f[:2*n+m,:2*n+m] -= ndata
    return f


def _solve(problem, solver, tolerance, max_iterations):
    options = ({'tol_gap_abs': tolerance, 'tol_gap_rel': tolerance,
                'tol_feas': tolerance, 'max_iter': max_iterations, 'max_threads': 1}
               if solver == 'CLARABEL' else {'eps': tolerance, 'max_iters': max_iterations})
    if solver not in ('CLARABEL', 'SCS'):
        raise ValueError('Only the pinned Clarabel and SCS backends are used in R2A.')
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        try:
            problem.solve(solver=solver, verbose=False, **options)
            error = None
        except cp.error.SolverError as exc:
            error = str(exc)
    stats = problem.solver_stats
    return {'solver': solver, 'options': options, 'raw_status': problem.status,
            'error': error, 'warnings': [str(w.message) for w in caught],
            'iterations': None if stats is None else stats.num_iters,
            'solve_seconds': None if stats is None else stats.solve_time}


def solve_exact_lmi(xm, xp, u, solver='CLARABEL', tolerance=1e-9,
                    margin=1e-6, max_iterations=200):
    xm, xp, u = data(xm, xp, u)
    consistency = exact_consistency(xm, xp, u)
    n, t = xm.shape
    y, p, tau = cp.Variable((t,n)), cp.Variable((n,n), symmetric=True), cp.Variable()
    block = cp.bmat([[p, xp@y], [y.T@xp.T, p]])
    constraints = [p == xm@y, cp.trace(p) == 1, p >> tau*np.eye(n),
                   block >> tau*np.eye(2*n), tau >= margin]
    problem = cp.Problem(cp.Maximize(tau), constraints)
    result = _solve(problem, solver, tolerance, max_iterations)
    result.update({'requested_margin': margin, 'consistency_residual': consistency,
                   'state_singular_values': np.linalg.svd(xm, compute_uv=False).tolist(),
                   'stacked_rank': int(np.linalg.matrix_rank(np.vstack((xm,u)))),
                   'rank_tolerance_rule': 'NumPy default: max(shape)*eps*largest_singular_value',
                   'classification': 'indeterminate'})
    if result['raw_status'] == 'infeasible':
        result['classification'] = 'infeasible_at_requested_margin'
    if p.value is None or y.value is None:
        return result
    pv, yv = p.value, y.value
    result.update({'P': pv.tolist(), 'Y': yv.tolist(), 'tau': float(tau.value),
                   'P_min_eigenvalue': mineig(pv), 'P_condition': float(np.linalg.cond(pv)),
                   'P_equality_residual': float(np.linalg.norm(pv-xm@yv)),
                   'LMI_min_eigenvalue': mineig(np.block([[pv,xp@yv],[yv.T@xp.T,pv]]))})
    if mineig(pv) <= 0:
        return result
    g = np.linalg.solve(pv.T, yv.T).T
    audit = right_inverse_audit(xm, xp, u, g, tolerance=max(1e-8, 20*tolerance))
    result['recovered'] = audit
    if (result['raw_status'] == 'optimal' and audit['numerically_stable_right_inverse']
            and result['LMI_min_eigenvalue'] > margin/2 and mineig(pv) > margin/2
            and result['P_equality_residual'] <= max(1e-8, 20*tolerance)):
        result['classification'] = 'numerically_accepted_candidate'
    return result


def solve_noisy_lmi(xm, xp, u, phi, solver='CLARABEL', tolerance=1e-9,
                    margin=1e-6, max_iterations=200, fixed_zero_gain=False):
    xm, xp, u = data(xm, xp, u)
    n, _ = xm.shape
    m = u.shape[0]
    ndata = noisy_data_matrix(xm, xp, u, phi)
    checks = {'Phi': pi_audit(phi,n), 'N': pi_audit(ndata,n)}
    if not all(c['valid_at_tolerance'] for c in checks.values()):
        raise ValueError('Noise class or data consistency fails the numerical Pi check.')
    p, l = cp.Variable((n,n), symmetric=True), cp.Variable((m,n))
    beta, tau = cp.Variable(), cp.Variable()
    znn, znm, zmn, zmm = np.zeros((n,n)), np.zeros((n,m)), np.zeros((m,n)), np.zeros((m,m))
    block = cp.bmat([[p-beta*np.eye(n), znn, znm, znn],
                     [znn, -p, -l.T, znn], [zmn, -l, zmm, l],
                     [znn, znn, l.T, p]])
    embedded = np.zeros((3*n+m,3*n+m))
    embedded[:2*n+m,:2*n+m] = ndata
    constraints = [p >> tau*np.eye(n), beta >= tau, block-embedded >> 0,
                   tau >= margin, tau <= 1]
    if fixed_zero_gain:
        constraints.append(l == 0)  # Explicit fixture-specific analytic restriction; never silently inferred.
    problem = cp.Problem(cp.Maximize(tau), constraints)
    result = _solve(problem, solver, tolerance, max_iterations)
    result.update({'requested_margin': margin, 'Pi_checks': checks,
                   'fixed_zero_gain': fixed_zero_gain, 'N': ndata.tolist(),
                   'classification': 'indeterminate'})
    if result['raw_status'] == 'infeasible':
        result['classification'] = 'infeasible_at_requested_margin'
    if p.value is None or l.value is None:
        return result
    pv, lv, bv = p.value, l.value, float(beta.value)
    f = noisy_block(pv, lv, bv, ndata)
    scale = max(1.0, float(np.linalg.norm(f,2)))
    result.update({'P': pv.tolist(), 'L': lv.tolist(), 'beta': bv, 'tau': float(tau.value),
                   'P_min_eigenvalue': mineig(pv), 'P_condition': float(np.linalg.cond(pv)),
                   'LMI_min_eigenvalue': mineig(f), 'LMI_scale': scale,
                   'relative_negative_residual': max(0.0,-mineig(f))/scale})
    if mineig(pv) <= 0:
        return result
    k = np.linalg.solve(pv, lv.T).T
    h = np.vstack((np.eye(n),k))
    bigm = np.zeros_like(ndata)
    bigm[:n,:n], bigm[n:,n:] = pv, -h@pv@h.T
    schur = bigm-ndata
    schur[:n,:n] -= bv*np.eye(n)
    e, v = np.linalg.eigh(ndata[n:,n:])
    null = v[:,np.abs(e) <= 1e-10*max(1,np.linalg.norm(ndata,2))]
    result.update({'K': k.tolist(), 'gain_recovery_residual': float(np.linalg.norm(k@pv-lv)),
                   'schur_min_eigenvalue': mineig(schur),
                   'unbounded_direction_residual': float(np.linalg.norm(bigm[:,n:]@null)),
                   'formal_certificate': False,
                   'interpretation': 'Floating-point candidate only; analytic witnesses or validated arithmetic needed for formal universality.'})
    residual_limit = max(1e-8,20*tolerance)
    if (result['raw_status'] == 'optimal' and mineig(pv) > margin/2 and bv > margin/2
            and result['relative_negative_residual'] <= residual_limit
            and mineig(schur) >= -residual_limit*max(1,np.linalg.norm(schur,2))
            and result['gain_recovery_residual'] <= residual_limit):
        result['classification'] = 'numerically_accepted_candidate'
    return result


def norm_bound(xm, xp, u, radius, p, k):
    """Independent sufficient bound over all ||W||_2 <= radius; square invertible data."""
    xm, xp, u = data(xm,xp,u)
    p = symmetric(p)
    eig, v = np.linalg.eigh(p)
    if eig.min() <= 0 or radius < 0:
        raise ValueError('P must be positive definite and radius nonnegative.')
    root = (v*np.sqrt(eig))@v.T
    invroot = (v/np.sqrt(eig))@v.T
    e = np.vstack((xm,u))
    h = np.vstack((np.eye(len(xm)),matrix(k)))
    eh = np.linalg.solve(e,h)
    nominal = float(np.linalg.norm(invroot@xp@eh@root,2))
    uncertainty = float(radius*np.linalg.norm(invroot,2)*np.linalg.norm(eh@root,2))
    return {'nominal': nominal, 'uncertainty': uncertainty, 'upper_bound': nominal+uncertainty,
            'strictly_below_one': bool(nominal+uncertainty < 1)}
