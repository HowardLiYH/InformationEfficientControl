# Published numerical reproduction proposal — not executed

**R1 proposal, 2026-12-01. Status: faithful TOPLE reproduction is specification-blocked; no R2 authorization.** This plan does not convert the remaining R1 resource allowance into permission for a reproduction run.

## Selected target

Target the five-state/five-input near-instability LQR comparison in **Figure 2 of Wagenmaker–Simchowitz–Jamieson (ICML 2021)**, corresponding to the supplement's Figure 5 and Proposition 4.1 setup. Sources: [paper and supplement](https://proceedings.mlr.press/v139/wagenmaker21a.html), supplement §§L.3 and M. It is preferable to the random-matrix experiment because much of its plant family is analytical.

The question is whether the published contrast between task-aware and model-identification designs can be reproduced under the original contract. It is not a search for a new algorithm or a favorable benchmark variation.

## Recovered specification and unresolved fields

| Item | Recovered from the publication | Remaining requirement before a faithful run |
|---|---|---|
| Dynamics | Fully observed discrete LTI, iid isotropic Gaussian process noise, unknown A and B during exploration | Confirm numerical noise variance, initialization and any estimator stabilization handling |
| Dimension | n = m = 5 | None |
| Family | A = diag(rho,0,0,0,0); B = sqrt(1-rho) I; Q = (1/sqrt(1-rho)) I; R = (1/(1-rho)^2) I from §L.3 | Confirm exact rho grid, finite-instance conventions and all numerical scalings against original code/authors |
| Exploration length | 60,000 transitions per instance in this comparison | Confirm epoch-boundary handling and whether all methods use identical totals |
| Controller target | Infinite-horizon stochastic LQR cost in the paper | Match cost normalization, process-noise contribution and instability treatment exactly |
| Designs | Task-weighted design; Frobenius-norm and operator-norm identification designs; Gaussian/isotropic excitation comparator as specified in the figure/§M | Confirm all plotted variants, solver tolerances, signal periods, initialization and power splits |
| Input power | Theoretical budget gamma² and periodic/noise construction described in the algorithm | Numerical gamma, initial covariance/design, Fourier grid and design optimization stopping settings not fully recovered |
| Repeats/uncertainty | Supplement provides averaging and standard-error descriptions; the separate random-system experiment uses 15 systems × 15 trials | Exact trial count/seeds for the selected figure must be confirmed; do not substitute counts from another figure |
| Code | No authoritative TOPLE 2021 code package located in the bounded PMLR/author/GitHub search | Obtain implementation or a complete specification; no author contact was sent |

The setting is source-derived, not yet a complete executable specification. Supplying arbitrary seeds, a new rho grid, a new optimizer or changed budgets would produce an **independent demonstration**, not a faithful reproduction. A later task must explicitly choose that alternative if the source gap cannot be closed.

## Baselines and analytical gates

Preserve the published classical identification designs, equal exploration budgets, all instability/failure outcomes and the true-controller oracle for evaluation only. Isotropic input is a meaningful comparator, not a deliberately weak straw baseline. An oracle task-informed design should be labeled oracle rather than deployable.

Before an authorized run, verify:

1. Scalar and matrix Riccati solutions against an independent quadratic optimization or Lyapunov evaluation; distinguish finite-horizon checks from the infinite-horizon target.
2. Row-wise vectorization and the full joint state/input information matrix, including cross-covariance blocks.
3. The task-Hessian convention and its factor one-half in the Taylor approximation; check derivatives with symmetric finite differences in a well-conditioned case.
4. Fourier signal reconstruction, energy normalization and empirical/analytic covariance agreement on a fixed deterministic sequence.
5. Design objective reductions: identity task weight gives the classical trace-inverse objective; isotropic covariance is feasible under the same budget.
6. Explicit behavior for singular information matrices and unstable estimated controllers, without dropping failed trials.

Only elementary prerequisites 1–3 and basic LS/certificate arithmetic are checked by the R1 fixtures. Fourier synthesis, experiment-design optimization and full trajectories have not been implemented here.

## Future resource contract, subject to separate review

The state is small: one 60,000-step trajectory stores about 4.8 MB of double-precision state/input values, excluding overhead. Dense Riccati solves are inexpensive at n=5, but repeated spectral design and numerical task-Hessian calculations may dominate runtime. Small state dimension alone does not establish that the full comparison fits 600 CPU-seconds.

If R2 is later authorized, first agree the exact source specification. Then instrument a single fixed case, one numerical thread and one worker, measuring process CPU, wall time, peak RSS, solver iterations and simulation versus design time separately. Set a separately approved hard CPU cap before starting; use the pilot solely to estimate the cost of the **unchanged** published experiment. Do not reduce memory, weaken comparators or change noise to obtain a result. If the original experiment exceeds the approved cap, report infeasibility instead of silently shrinking it.

Expected outputs would be a source/version manifest, exact configuration, per-trial raw costs including failures, paired-seed comparisons when consistent with the publication, standard errors with the correct replication unit, resource logs and a discrepancy report. No statistical significance or numerical trend is predicted as an established result.

## Recommended mathematical exercise before any numerical reproduction

The most useful next exercise is to **reconstruct the proof of noisy quadratic informativity**, beginning with the exact-data right-inverse certificate, then the QMI representation, the matrix S-lemma and book Theorem 6.25. Follow it with book Theorem 7.14's cost certificate and a small hand-solvable example. This directly addresses the largest conceptual risk: confusing insufficient identification with insufficient control information.

The shortest-experiment paper's §8 fixed matrices offer a later exact-rank exercise if desired. This is a study recommendation, not permission to implement its online experiment now. High Effort's source is available, but source packaging issues and its different finite-hypothesis target make it an alternative to review, not a silent replacement for TOPLE.
