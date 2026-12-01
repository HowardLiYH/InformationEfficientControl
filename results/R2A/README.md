# R2A numerical verification record

**Established mathematics only.** Twenty small fixed fixtures, checked by 21 tests in the final run. These are certificate/arithmetic checks, including the published Data Informativity Example 19; they are not a full published experiment, a benchmark campaign or evidence for a novel algorithm.

Read the [scientific review](../../research/R2A_REVIEW.md), [mathematical notes](../../mathematics/R2A/PROOF_DEPENDENCY_MATRIX.md) and [CPU ledger](RESOURCE_LEDGER.md) alongside the raw output.

## What was run

- Exact-data right-inverse and Theorem 17 LMI checks: scalar nonidentification, published two-state example, failing Moore–Penrose choice, alternate stabilizing inverse, unstable/boundary/zero-data cases.
- Book edition 1 Theorem 6.25: scalar interval uncertainty at four radii, two-state full and singular noise radii, independently provable infeasibility, two Clarabel tolerances and SCS.
- Deliberately one-iteration SCS as a solver-status handling test, plus a known invertible change of state units and restoration of the original units. These diagnose numerical behavior without changing the physical problem.
- Analytic checks of QMI construction, Schur complements, kernel/Slater conditions, gain recovery, strictness, full scalar intervals and a universal operator-norm bound. No finite-plant sampling was used as a proof substitute.

## Reproduce the fixed verification package

Use Python 3.12 (recorded host: 3.12.14). From the repository root:

```sh
python3.12 -m venv .venv-r2a
.venv-r2a/bin/pip install -r requirements-r2a.lock
python3 scripts/run_r2a.py --label authorized-verification
```

This is a reproducibility recipe, not an instruction to continue after the R2A stopping point without authorization. The wrapper accounts all scientific imports and runs, enforces the remaining 600-second ceiling and writes a new run directory. Do not directly invoke the numerical worker or bypass its resource accounting. Package installation is administrative. `CLARABEL==0.11.1` is the primary SDP solver, with `SCS==3.2.9` as a small sensitivity check; NumPy 2.3.5, SciPy 1.16.3 and CVXPY 1.7.5 are pinned with their dependencies.

## Interpretation rules

`optimal` plus independent residual checks yields **numerically_accepted_candidate**, not a formal universal certificate. No interval/rational validation of arbitrary solver output was performed. A non-strict augmented LMI may have legitimate zero eigenvalues and small numerical negative residuals. Analytic examples and the independently derived bounds supply separate mathematical evidence.

`infeasible_at_requested_margin` concerns the implemented SDP with the declared positive margin ($10^{-6}$). It alone does not establish impossibility at every positive margin. The stated impossible fixtures also have explicit adverse compatible plants. Inaccurate statuses remain **indeterminate**, regardless of whether a different independent test happens to justify a returned gain.

The numerical Pi audit estimates nullspaces with a scale-dependent tolerance of $10^{-10}$. It is not an exact symbolic class-membership oracle. The change-of-units case has data condition number about $1.618\times10^5$ and a true small negative lower-block eigenvalue near $-10^{-10}$. At the stated relative cutoff, this is treated as a kernel direction and fails the kernel check. The worker records **indeterminate, solver not invoked**. Known inverse coordinate scaling recovers the original well-conditioned problem. No assertion that the physical uncertainty class is invalid is made.

## Key diagnostics

- Published Example 19: spectral radius $\sqrt3/2$ analytically; the LMI reconstruction has a positive minimum eigenvalue about $0.05912$ after trace normalization.
- Noisy scalar $\eta=0.2$ and zero-noise cases: `optimal`; exact $K=0$ interval/witness proofs are separate from floating-point feasibility. The gain-zero equality is explicitly declared for these fixtures because unrestricted $b$ makes every nonzero gain invalid.
- Exact and noisy marginal cases: `infeasible_inaccurate`; retained as indeterminate numerically. Explicit compatible $(a,b)=(1,0)$ proves failure of strict stabilization analytically.
- Two-state noisy case: Clarabel tolerances $10^{-8}$ and $10^{-10}$ and SCS $10^{-6}$ agree with the analytic feasible reference. The independent uniform-contraction upper bound for the tighter Clarabel candidate is about $0.650395<1$.
- Singular noise radius: `optimal`, despite failure of generalized Slater; consistent with the later no-Slater theorem.
- One-iteration SCS: `optimal_inaccurate`, large LMI violation (minimum eigenvalue about $-2.70$), retained as indeterminate. Its gain happens to pass the independent norm bound; that does not repair the returned LMI certificate.
- Large noise radius: `infeasible`; the uncertainty set explicitly contains $A=I_2,B=0$, an analytic obstruction.

Both run directories retain raw solver settings/statuses, warnings, matrices, residuals, runtime metadata, source hashes and test output. The first run failed a metadata assertion; [the correction patch](01-initial-verification/capture_fix.patch) and both outcomes are retained. The second run is the final verification. Additional numeric digits are in the JSON, not scientific claims of greater certainty.

## Final fixture index

| Fixture | Raw status | Interpretation |
|---|---|---|
| `exact_scalar_right_inverse` | direct arithmetic | stable right inverse |
| `published_example19_right_inverse` | direct arithmetic | stable right inverse |
| `published_example19_lmi` | optimal | numerically_accepted_candidate |
| `moore_penrose_unstable` | direct arithmetic | unstable Moore–Penrose choice retained |
| `alternative_right_inverse_stable` | direct arithmetic | stable right inverse |
| `exact_unstable` | infeasible | infeasible_at_requested_margin |
| `exact_boundary` | infeasible_inaccurate | indeterminate |
| `exact_zero_data` | infeasible | infeasible_at_requested_margin |
| `noisy_scalar_stable` | optimal | numerically_accepted_candidate |
| `noisy_scalar_zero_noise` | optimal | numerically_accepted_candidate |
| `noisy_scalar_boundary` | infeasible_inaccurate | indeterminate |
| `noisy_scalar_unstable` | infeasible | infeasible_at_requested_margin |
| `matrix_clarabel_1e8` | optimal | numerically_accepted_candidate |
| `matrix_clarabel_1e10` | optimal | numerically_accepted_candidate |
| `matrix_scs_1e6` | optimal | numerically_accepted_candidate |
| `matrix_scs_one_iteration` | optimal_inaccurate | indeterminate |
| `matrix_singular_radius` | optimal | numerically_accepted_candidate |
| `matrix_infeasible_large_radius` | infeasible | infeasible_at_requested_margin |
| `matrix_ill_conditioned_units` | not invoked | indeterminate |
| `matrix_restored_units` | optimal | numerically_accepted_candidate |
