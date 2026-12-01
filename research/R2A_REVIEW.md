# R2A scientific review and stopping decision

**2026-12-01 · private repository · mathematical reproduction phase complete for review.** Starting point: accepted R1 commit [`adccb3c8962847cced188996b493b25aa73e540b`](https://github.com/HowardLiYH/InformationEfficientControl/tree/adccb3c8962847cced188996b493b25aa73e540b). Governing scope: [R2A authorization](../governance/R2A_AUTHORIZATION.md).

R2A reconstructed the central exact-data and noisy-data informativity proof chains and verified small implementations against analytic references. It establishes no new theorem, algorithm, application limitation or novel contribution. The appropriate next step is scientific review of this study package.

## 1. Proofs reconstructed and remaining dependencies

| Requested result | Delivered reconstruction | Important qualification |
|---|---|---|
| Data Informativity 2020 Thms 16–17 | Data-consistent affine class, identification rank/nullspace test, common-gain necessity and sufficiency, right-inverse characterization, Lyapunov and equivalent LMI, worked examples | Necessity uses the unrestricted compatible class; physical priors may invalidate that necessity argument |
| Matrix S-lemma | PSD/Schur identities, generalized Schur kernel condition, QMI geometry, scalar-to-matrix reductions, strictness variants, lifting, compact quotient and degenerate Finsler step | Scalar S-lemma/Dines/separation and standard finite-dimensional foundations are explicitly imported |
| Book edition 1 Thm 6.25 | Full transition-residual → compatible-set → QMI → common quadratic Lyapunov → multiplier → finite LMI chain; gain recovery and normalization | Necessary and sufficient within the specified common quadratic static-feedback class, with nonempty compatible data and the stated noise model |
| 2026 generalized-Frobenius update | Targeted model comparison, structural assumptions, rank-one action argument, strict/non-strict theorem distinction and control specialization | Preprint; no implementation of its new model and no full experimental reproduction |

The most important resolved dependency is that **the original matrix S-lemma paper's generalized-Slater theorem is not the full justification for the textbook certificate**. The 2023 QMI paper supplies the stronger result. The notes reconstruct the corresponding book A.21/A.22 → A.23 route, including the no-Slater case. This is an understanding/reproduction result, not an original extension.

The [proof matrix](../mathematics/R2A/PROOF_DEPENDENCY_MATRIX.md) records exact theorem numbers, versions, reading depth and imported foundations. No silent claim is made that every source proof or foundational theorem was reconstructed. Dines convexity, convex separation, spectral decomposition, Cayley–Hamilton, basic compactness/continuity and standard decay of Schur matrix powers remain accepted dependencies. Formal proof-assistant verification was not performed.

## 2. Numerical implementation assessment

The final run passed **21 tests across 20 fixed fixtures**. Source implementations use NumPy/SciPy and the pinned CVXPY/Clarabel SDP stack, with SCS only for a small tolerance/status comparison. No new candidate algorithm was implemented.

The independent references are substantive: the published Example 19 has an explicit right inverse and Lyapunov matrix; scalar noise fixtures have complete interval characterizations; matrix fixtures have a separately derived universal norm bound; impossible cases contain explicit uncontrollable unstable or marginal plants. Sampling compatible plants is unnecessary and was not used.

The results support **correctness of the implemented algebra and gain recovery on these covered small cases**, not a proof that the software is correct for every input. The implementation does not offer validated interval arithmetic, automatic uncertainty-model justification or a numerically invariant rank oracle.

All unfavorable outcomes remain in [the diagnostics](../results/R2A/README.md):

- The first run had 20 passing tests and one reporting failure: the poorly conditioned case raised before metadata was retained. The capture fix changed no data, solver tolerance or theorem assumption; the second run passed all 21 tests.
- Exact and noisy marginal-stability fixtures returned `infeasible_inaccurate`, so their numerical verdict remains indeterminate. Their mathematical impossibility has a separate analytic witness.
- Deliberately one-iteration SCS returned `optimal_inaccurate` and a substantially violated LMI. Its gain passes a different sufficient bound, illustrating why solver-output quality and controller quality must be distinguished.
- An invertible change of state units triggered tolerance-dependent rejection in the numerical Pi audit before solver invocation. This is recorded as indeterminate. Restoring the original known units recovered the original feasible case; the physical data-generating problem was not changed.
- Small tolerated negative LMI eigenvalues are recorded exactly as numerical residuals. They are not called formal PSD proofs. In the scalar unbounded-parameter example, the exact zero-gain witness is kept separate from approximate solver output.

## 3. Mathematical limitations that genuinely matter

1. **Identification and control sufficiency differ, but this distinction is established.** In the unrestricted exact-data class, a common gain annihilates every unidentified direction, making all compatible closed loops identical. That mechanism explains the rank-deficient examples without requiring a new learner.
2. **A certificate depends on the uncertainty contract.** Nonempty compatible data, kernel conditions, transition-noise structure and any physical prior are substantive assumptions. Arbitrary sensor noise or partial observation is not automatically represented by this theorem.
3. **Common quadratic feasibility is a specific target.** Its exact LMI does not characterize all dynamic, nonlinear, prior-informed or nonquadratic controllers. Infeasibility of that class is not a universal impossibility claim.
4. **Strict stability is weaker than satisfactory operation.** It alone supplies neither task cost nor state/input constraint guarantees, information-acquisition cost or safety during data collection. A historical disturbance bound also does not bound future disturbances.
5. **Numerical representation can obstruct computation without revealing a new scientific gap.** Tolerances, scaling and unbounded uncertainty directions matter. The observed small-fixture conditioning issue is not evidence that existing control theory needs a new algorithm.
6. **Contemporary prior art already addresses richer noise descriptions.** The 2026 preprint's structured vectorized/Frobenius result must be accounted for in any future uncertainty-representation proposal. Its precise structure and scope prevent a blanket novelty claim.

These limitations identify what an eventual application contract must specify. They do not establish an unresolved, consequential application problem by themselves.

## 4. Resource and preservation audit

R2A used **1.879902 scientific CPU-seconds** of the additional 600-second ceiling, including both runs and all scientific imports. Execution used one worker and configured one-thread numerical limits; the runtime pool-observation limitation is disclosed in the [ledger](../results/R2A/RESOURCE_LEDGER.md). There was no neural training, full TOPLE/Active Informativity reproduction, benchmark campaign, new-model implementation, paid compute or GPU use.

The [historical audit](../results/R2A/historical_preservation.json) confirms all seven pinned snapshot trees across five previous projects, 54 present scientific-document hashes, three expected absences, and the prior local HEAD/worktree states. R1 evidence and the joint PDF/HTML remain byte-identical. The accepted R1 Git snapshot remains available unchanged; current progress/README/literature/decision documents were updated to describe R2A.

## 5. Recommendation and stop

**Proceeding to satisfactory-control certification is justified as a further foundational study, subject to separate authorization.** The reason is educational and task-driven: understanding when data certify stable behavior is now in place, while the intended doctoral application will require a defensible quality or constraint threshold. The next study should examine the already established satisfactory-control and H2/H-infinity results, specify their quantifiers and assumptions, and determine whether a real application falls outside them.

This is **not** a recommendation to create a new algorithm or a claim that satisfactory control is an open field-level gap. Before any experiment or extension, scientific/supervisor review should select the physical task, available observations, credible uncertainty model and operational performance requirement. The relevant existing solution must be identified first. If those choices do not reveal a meaningful limitation, further study or consultation remains the correct outcome.

R2A stops here. Satisfactory-control proofs beyond this package, new numerical campaigns, new algorithms, full published reproductions, A3/B3/C3/D3, further Learning Allocation development and public release are **unapproved**. No unused numerical allowance changes that boundary.
