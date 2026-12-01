#!/usr/bin/env python3
"""R1 deterministic arithmetic fixtures. No learner, training or benchmark run."""
import os
for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[key] = "1"

import json
import math
from pathlib import Path
import platform
import resource
import sys
import time
import traceback

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "R1"
OUT.mkdir(parents=True, exist_ok=True)
LEDGER = OUT / "runs.jsonl"
previous = [json.loads(s) for s in LEDGER.read_text().splitlines()] if LEDGER.exists() else []
used = sum(r["process_cpu_seconds"] for r in previous)
if used + 60 > 600:
    raise SystemExit("Insufficient remaining R1 allowance for a 60-second reservation")
resource.setrlimit(resource.RLIMIT_CPU, (60, 60))
wall0 = time.monotonic()
checks = []
status = "failed"
error = None
try:
    import numpy as np
    from threadpoolctl import threadpool_info, threadpool_limits
    threadpool_limits(limits=1)

    def close(name, actual, expected, tol=1e-11):
        actual, expected = np.asarray(actual), np.asarray(expected)
        err = float(np.max(np.abs(actual - expected)))
        if not np.isfinite(err) or err > tol:
            raise AssertionError(f"{name}: error {err} > {tol}")
        checks.append({"name": name, "max_abs_error": err, "tolerance": tol})

    # Batch ridge versus recursive Sherman-Morrison updates, with exact rational oracle.
    Z = np.array([[1., 0., 1.], [0., 1., 1.]])
    y = np.array([2., -1., 1.])
    V = np.eye(2) + Z @ Z.T
    batch = np.linalg.solve(V, Z @ y)
    P, beta = np.eye(2), np.zeros(2)
    for z, target in zip(Z.T, y):
        gain = P @ z / (1 + z @ P @ z)
        beta = beta + gain * (target - z @ beta)
        P = P - np.outer(gain, z @ P)
    close("ridge_exact_rational", batch, [9/8, -3/8])
    close("recursive_equals_batch", beta, batch)
    close("recursive_inverse_equals_batch", P, np.linalg.inv(V))
    close("unregularized_exact_identification", np.linalg.solve(Z @ Z.T, Z @ y), [2, -1])

    # Rank-deficient data can share a stable closed loop.
    Xm = np.array([[1., .5, .25]])
    Um, Xp = -Xm, .5 * Xm
    G = Xm.T / float((Xm @ Xm.T).item())
    close("data_rank_one", np.linalg.matrix_rank(np.vstack([Xm, Um])), 1)
    close("right_inverse", Xm @ G, [[1.]])
    close("common_feedback_gain", Um @ G, [[-1.]])
    for a, b in [(1.5, 1.), (-.5, -1.), (4.5, 4.)]:
        close(f"consistent_plant_{a}_{b}", a * Xm + b * Um, Xp)
        close(f"common_closed_loop_{a}_{b}", a + b * (Um @ G), [[.5]])

    # Acceptable-controller sets for b=+/-1 and the completed-square cost identity.
    for b in [-1., 1.]:
        for k in [-.6, -.4, -.2, 0., .2, .4, .6]:
            direct = 1 + k*k + (.8 + b*k)**2
            close(f"scalar_cost_identity_{b}_{k}", direct, 1.32 + 2*(k + .4*b)**2)
    close("epsilon_008_interval_radius", math.sqrt(.08/2), .2)
    close("shared_gain_zero_regret", 1 + .8**2 - 1.32, .32)

    # Static task-weighted allocation; exact differentiation gives ratio sqrt(9):sqrt(1).
    T = 20.
    task_value = 9/(.75*T) + 1/(.25*T)
    close("task_allocation_value", task_value, 16/T)
    close("isotropic_allocation_value", 9/(.5*T) + 1/(.5*T), 20/T)
    close("allocation_stationarity", -9/(.75*T)**2 + 1/(.25*T)**2, 0.)

    # Finite-horizon Riccati policy versus independently condensed open-loop quadratic.
    A = np.array([[.8, .2], [0., .6]])
    B = np.array([[.2], [1.]])
    Q, R, Qf = np.diag([1., 2.]), np.array([[.7]]), 1.3*np.eye(2)
    H, x0 = 3, np.array([1., -.4])
    Pnext, gains = Qf.copy(), []
    for t in reversed(range(H)):
        K = -np.linalg.solve(R + B.T @ Pnext @ B, B.T @ Pnext @ A)
        Pnext = Q + A.T @ Pnext @ A + A.T @ Pnext @ B @ K
        gains.insert(0, K)
    x, us, cost = x0.copy(), [], 0.
    for K in gains:
        u = K @ x
        us.append(u.item())
        cost += float(x @ Q @ x + u @ R @ u)
        x = A @ x + B @ u
    cost += float(x @ Qf @ x)
    M, g, constant = np.eye(H)*R.item(), np.zeros(H), 0.
    for t in range(H+1):
        F = np.linalg.matrix_power(A, t)
        C = np.zeros((2, H))
        for j in range(t):
            C[:, j:j+1] = np.linalg.matrix_power(A, t-1-j) @ B
        Qt = Q if t < H else Qf
        M += C.T @ Qt @ C
        g += C.T @ Qt @ F @ x0
        constant += float(x0 @ F.T @ Qt @ F @ x0)
    oracle_u = -np.linalg.solve(M, g)
    oracle_cost = constant - float(g @ np.linalg.solve(M, g))
    close("riccati_vs_condensed_inputs", us, oracle_u)
    close("riccati_vs_condensed_cost", cost, oracle_cost)
    close("riccati_value_identity", x0 @ Pnext @ x0, oracle_cost)
    h = 1e-6
    kfun = lambda a: -a/2
    pfun = lambda a: 1 + a*a/2
    close("scalar_gain_derivative", (kfun(.8+h)-kfun(.8-h))/(2*h), -.5, 1e-9)
    close("scalar_value_derivative", (pfun(.8+h)-pfun(.8-h))/(2*h), .8, 1e-9)

    # Robust tube and set-membership arithmetic; endpoint extrema are exact for intervals.
    radius = .1/(1-.5)
    close("robust_invariant_radius", radius, .2)
    close("tube_state_tightening", 1-radius, .8)
    close("tube_input_tightening", .5-abs(-.5)*radius, .4)
    close("membership_interval", [.35-.1, .35+.1], [.25, .45])
    for e in [-radius, radius]:
        for w in [-.1, .1]:
            if abs(.5*e+w) > radius+1e-12:
                raise AssertionError("Tube invariance failed")
    checks.append({"name": "tube_all_interval_extreme_points", "passed": True})

    # QMI substitution checked directly against a scalar residual-energy inequality.
    D = np.block([[np.ones((1, 1)), Xp], [np.zeros((1, 1)), -Xm],
                  [np.zeros((1, 1)), -Um]])
    Phi = np.diag([.1, -1., -1., -1.])
    N = D @ Phi @ D.T
    for a, b in [(1.5, 1.), (.7, .1), (1., -.5)]:
        v = np.array([1., a, b])
        residual = Xp - a*Xm - b*Um
        close(f"qmi_residual_identity_{a}_{b}", v @ N @ v, .1-float((residual @ residual.T).item()))

    # Exact probability/arithmetic examples, not Monte Carlo coverage experiments.
    close("shared_bernoulli_expected_information", .5*0 + .5*1, .5)
    close("shared_bernoulli_never_excited_probability", .5, .5)
    delta = .05
    kl = (1-delta)*math.log((1-delta)/delta) + delta*math.log(delta/(1-delta))
    if not kl > math.log(1/(2.4*delta)):
        raise AssertionError("Binary testing inequality failed")
    checks.append({"name": "binary_KL_testing_bound", "binary_kl": kl,
                   "weaker_log_bound": math.log(1/(2.4*delta))})
    # Sum t=1..100 plus an analytic integral bound on the remaining 1/t^2 series.
    tail_bound = sum(1/(t*t) for t in range(1, 101)) + 1/100
    if not 6*delta/math.pi**2*sum(1/(t*t) for t in range(1, 101)) < delta:
        raise AssertionError("Finite error allocation exceeds delta")
    checks.append({"name": "confidence_error_allocation", "partial_sum_below_delta": True,
                   "series_identity_used": "sum(1/t^2)=pi^2/6; analytic, not proved numerically"})
    pools = threadpool_info()
    if any(p.get("num_threads", 1) != 1 for p in pools):
        raise AssertionError("Numerical thread limit not respected")
    status = "passed"
except BaseException:
    error = traceback.format_exc()
finally:
    usage = resource.getrusage(resource.RUSAGE_SELF)
    record = {"run": len(previous)+1, "status": status, "checks": checks, "error": error,
              "process_cpu_seconds": usage.ru_utime + usage.ru_stime,
              "wall_seconds": time.monotonic()-wall0,
              "peak_rss_bytes": usage.ru_maxrss if sys.platform == "darwin" else usage.ru_maxrss*1024,
              "python": platform.python_version(), "platform": platform.platform(),
              "numpy": np.__version__ if "np" in globals() else None,
              "thread_pools": threadpool_info() if "threadpool_info" in globals() else [],
              "cpu_hard_limit_seconds": 60, "phase_ceiling_seconds": 600,
              "scientific_workers": 1, "scope": "deterministic mathematical fixtures only"}
    with LEDGER.open("a") as f:
        f.write(json.dumps(record, sort_keys=True)+"\n")
    print(json.dumps({"status": status, "checks": len(checks),
                      "cpu_seconds": record["process_cpu_seconds"],
                      "wall_seconds": record["wall_seconds"], "error": error}, indent=2))
if status != "passed":
    raise SystemExit(1)
