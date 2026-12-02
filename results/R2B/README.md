# R2B certificate verification

**2026-12-01 · Small established-theory fixtures only.** Final run: **19 tests passed, 23 fixture records**. There was no learner training, candidate algorithm, physical benchmark run or full published numerical-experiment reproduction. The scalar/two-state examples are educational. Both runs remain intact.

- [Final raw fixtures](02-source-assumption-verification/fixtures.json), [stdout](02-source-assumption-verification/stdout.txt), [stderr](02-source-assumption-verification/stderr.txt), [runtime](02-source-assumption-verification/runtime.json), [source hashes](02-source-assumption-verification/source_manifest.json).
- [Initial run](01-initial-performance-verification/fixtures.json), including its solver outcomes. The later source audit added the original theorem's negative-definite noise-block guard and one regression test; data, costs and thresholds were unchanged.
- [Resource ledger](RESOURCE_LEDGER.md) and append-only [machine ledger](runs.jsonl).
- [R1/R2A fingerprints](preservation_start.json), [historical verification](historical_preservation.json) and [final package audit](package_audit.json).

## Implemented mathematics and numerical contract

The new [performance module](../../src/information_efficient_control/performance.py) implements book ed.1 Corollary7.15 and 2006.00870v2 Theorem17/Remark18. It reuses unchanged R2A data/QMI/solver helpers. [Tests](../../tests/test_r2b_performance.py) compare independently computed Lyapunov costs, DARE values, Schur reductions, exact rational inequalities and universal norm bounds. Published general-purpose numerical solvers and classic model-based references remain the relevant strong methods; these fixtures do not compare new algorithms.

Strict inequalities use a requested margin of `1e-6`; the feasibility problems maximize a common positive slack capped at1. There is no trace normalization of the exact cost LMI. Clarabel settings and iteration counts are retained per fixture, including two tolerances on the same matrix problem. SCS is also checked at 4000 iterations and deliberately at one iteration to test indeterminate-status handling. A positive output does not depend on rerunning until a favorable solver result appears.

Accepted candidates require raw `optimal` status, correct dimensions, positive inverse-storage and strict blocks, cost below the threshold, gain/right-inverse recovery and independent residual checks. Semidefinite residuals use declared scale-aware tolerances, so tiny negative eigenvalues may pass numerical checks; these are **not formal certificates**. A returned `infeasible` means infeasible at the implemented margin, not exact infeasibility. Analytic impossibility claims come separately from the closed-form costs or inclusion of a known nominal optimum.

All inaccurate statuses, solver errors and scope rejections remain indeterminate. In particular, a scalar exact-boundary Clarabel error and noisy-boundary `infeasible_inaccurate` are not reported as numerical proofs. The zero-radius noisy fixture fails the selected original Slater contract; exact-data theory still solves it.

## Representative diagnostics

| Fixed fixture | Independent reference | Final diagnostic |
|---|---|---|
| Rank-deficient exact scalar, threshold3 | $K=-1,F=1/2,J=8/3$ | Accepted; LMI minimum eigenvalue0.0127191; exact Lyapunov cost agrees |
| Exact scalar, thresholds2.5 and8/3 | Strict cost impossible | `infeasible` at2.5; solver error/indeterminate at boundary |
| Stable exact scalar, thresholds5 and6 | $K=0,F=0.9,J=100/19$ | Infeasible at5; accepted at6 |
| Exact two-state, thresholds9 and10 | $J(e_1)=100/11$ | Infeasible at9; accepted at10 |
| Identified scalar, thresholds1.4 and1.6 | DARE optimum approximately1.48390 | Infeasible at1.4; accepted at1.6 |
| Noisy scalar strip, squared budget2 | Worst cost100/51; rational common storage1.98 | Accepted numerical upper1.991955; multiplier eigenvalue approximately−1.15e−10 within tolerance; analytic witness separately verifies the whole strip |
| Noisy matrix, squared budget4 | Analytic storage trace3.6, uniform residual lower0.055 | Clarabel tolerances1e−8 and1e−10 accepted; returned storage trace≈3.891513 and independent uniform residual lower≈0.224162 |
| Same noisy matrix, SCS4000 iterations | Same analytically feasible problem | `optimal_inaccurate`, residual≈−9.28e−5; retained as indeterminate |
| Same noisy matrix, SCS one iteration | Status-handling diagnostic only | `optimal_inaccurate`, residual≈−0.637; indeterminate |
| Noisy matrix, squared budget2.9 | Compatible nominal optimum trace3 | Infeasible; independent nominal argument proves impossibility |
| Two-plant finite-horizon example | Absolute minimizer−1/2; regret minimizer−1/4 | Exact worst excess1/2 versus1/8; different threshold decisions |

The two accepted matrix solver runs also pass a separate sufficient norm bound over the entire continuous compatible set. The scalar rational multiplier uses a legitimate zero row in its semidefinite block. No finite sampling of plants is offered as universal verification. A passing independent norm check does not relabel an inaccurate solver status as accurate.

## Every final fixture outcome

| Fixture | Raw solver outcome | Interpretation |
|---|---|---|
| `known_plant_stable_but_not_near_optimal` | not a solver fixture | direct analytic/numerical reference |
| `exact_rank_def_satisfactory` | optimal | numerically_accepted_candidate |
| `exact_rank_def_insufficient` | infeasible | infeasible_at_requested_margin |
| `exact_rank_def_boundary` | solver error | indeterminate |
| `exact_zero_initial` | optimal | numerically_accepted_candidate |
| `exact_stable_too_costly` | infeasible | infeasible_at_requested_margin |
| `exact_stable_satisfactory` | optimal | numerically_accepted_candidate |
| `exact_matrix_satisfactory` | optimal | numerically_accepted_candidate |
| `exact_matrix_insufficient` | infeasible | infeasible_at_requested_margin |
| `exact_identified_satisfactory` | optimal | numerically_accepted_candidate |
| `exact_identified_below_optimum` | infeasible | infeasible_at_requested_margin |
| `noisy_scalar_satisfactory` | optimal | numerically_accepted_candidate |
| `noisy_scalar_insufficient` | infeasible | infeasible_at_requested_margin |
| `noisy_scalar_boundary` | infeasible_inaccurate | indeterminate |
| `noisy_scalar_no_slater_scope` | ValueError: Slater scope | indeterminate |
| `noisy_matrix_clarabel_1e8` | optimal | numerically_accepted_candidate |
| `noisy_matrix_clarabel_1e10` | optimal | numerically_accepted_candidate |
| `noisy_matrix_scs_1e6` | optimal_inaccurate | indeterminate |
| `noisy_matrix_scs_one_iteration` | optimal_inaccurate | indeterminate |
| `noisy_matrix_below_nominal_optimum` | infeasible | infeasible_at_requested_margin |
| `analytic_noisy_scalar_witness` | not a solver fixture | direct analytic/numerical reference |
| `analytic_noisy_matrix_witness` | not a solver fixture | direct analytic/numerical reference |
| `absolute_vs_relative_finite_horizon` | not a solver fixture | direct analytic/numerical reference |

## Reproduction instructions, subject to future authorization

The environment is Python3.12.14 with dependencies pinned in unchanged [requirements-r2a.lock](../../requirements-r2a.lock). The final runtime records NumPy2.3.5, SciPy1.16.3, CVXPY1.7.5; the lock also pins Clarabel0.11.1, SCS3.2.9, pytest8.4.2 and threadpoolctl3.6.0. A later authorized rerun uses:

```sh
python3 scripts/run_r2b.py --label authorized-verification
```

The wrapper invokes the existing `.venv-r2a/bin/python`, reserves 92 CPU seconds before scientific imports, imposes child CPU limits 90/91 seconds, and refuses unresolved reservations or insufficient remaining allowance. It sets all six numerical thread environment variables to1, disables pytest plugin auto-loading and runs one worker serially. Clarabel additionally receives `max_threads=1`. Apple Accelerate was not enumerated by the thread inspector; no independent pool thread count was observed. Do not run pytest or scientific fixture scripts outside the accounting wrapper. This documentation is not permission for another run after R2B closes.
