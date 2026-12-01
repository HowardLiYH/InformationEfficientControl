# R2B scientific review memorandum

**2026-12-01 · Complete for scientific review · Private repository.** Accepted R2A: `26ed94a42c3fb012acc00baefc7c62cac9055e92`. R2B is an established-theory reproduction and boundary assessment. **No original question, algorithm, theorem or verified new contribution is promoted. Stop the automatic extension of the foundational study and hold a focused supervisor discussion.**

## 1. Which guarantees are already established?

Exact-data satisfactory LQR has a necessary-and-sufficient certificate under the textbook's full-state, deterministic, unrestricted compatible-system contract: book edition1 Theorem7.14 and Corollary7.15. Rank-deficient data can suffice, because a common stabilizer fixes the same closed-loop matrix on all compatible plants. Exact all-initial-state optimality is more restrictive: Data Informativity Theorem26 usually requires identification, with its stated zero-gain exception. These statements concern different tasks.

For noisy data, 2006.00870v2 Theorem17 and Remark18 characterize common-quadratic-storage $H_2$ performance under the original noise and generalized-Slater assumptions. R2B reconstructs this certificate and its gain recovery. Its $H_\infty$ counterpart, known-delay suboptimal-LQ certificates and Active Informativity's absolute-performance formulation are relevant established tools, surveyed with explicit reading limits. Stability alone supplies neither a cost threshold nor constraints.

Relative performance is also established in important settings: robust SLS bounds against true-plant LQR (Dean et al.), robust regret against a nominal clairvoyant oracle (Liu–Seiler), and scenario guarantees against a plant-specific clairvoyant oracle with disturbance constraints (Martin et al.). Their different comparators and quantifiers are consequential; they cannot be dismissed because their terminology differs from S1. See the [targeted register](../literature/R2B_TARGETED_REVIEW.md).

## 2. Which limitations are mathematical, computational or application-specific?

**Mathematical:** common storage is exact in the selected exact-data theorem but can restrict a noisy-family performance task. Absolute and relative objectives need different comparisons. Uniform plant-wise regret needs a valid lower bound on each optimum; a feasible baseline gives the opposite inequality. The source theorem's infinite deterministic or $H_2$ objective is not S1's finite-horizon expected constrained objective. Original Slater assumptions, strict inequalities and squared-norm conventions matter.

**Computational:** the selected certificate SDPs are small and tractable on these fixtures. This does not establish tractability for a large uncertain constrained comparator, parameter-dependent storage, robust regret synthesis or acquisition planning. A matched-plant supremum of upper-minus-lower costs can be nonconvex. Robust regret synthesis may use nonconvex iteration; scenario formulations exchange uniform coverage for probabilistic guarantees. Floating-point infeasibility is not an exact impossibility proof.

**Application-specific:** no selected physical system yet establishes that a plant-wise near-optimality tolerance is necessary, what controller class/horizon is operationally appropriate, or that strong structured identification, robust SLS/MPC and existing experiment design are inadequate. The earlier benchmark review remains intact; it is not evidence that its defaults implement S1's exact sensing/noise/reset/safety assumptions.

## 3. Is a precise unresolved relative-performance question established?

No. The retained S1 contract is precise as a study formulation, but no reviewed theorem has been verified to cover its entire fixed-plant, reset-free, constrained, finite-horizon expected-cost and stopping/acquisition specification. That scoped observation does **not** establish an open problem or a useful contribution. The elementary matched-plant upper-cost/lower-optimal-cost certificate already supplies a sufficient route once valid bounds and robust feasibility are available.

The missing evidence is whether this route or stronger existing methods fails a justified requirement, and whether any residual obstruction calls for new mathematics rather than routine optimization or a less restrictive representation. Merely combining uncertainty, constraints, limited excitation and regret is not a novelty argument. No new conjecture is asserted.

## 4. What physical requirement would make the distinction consequential?

A real requirement would specify an allowed performance loss relative to a known-plant feasible controller, alongside independently justified operating constraints and a limited diagnostic budget. Examples might involve energy or tracking loss during restricted commissioning, but no such application has been validated here. The supervisor must decide whether an **absolute** energy/tracking/safety specification is sufficient; if so, forcing a relative-optimality problem adds unnecessary complexity.

Any later study must specify sensing, delay/model structure, disturbance support and distribution, deployment horizon/initial support, admissible policy class and true operational constraint sets. These must come from the application, not a proposed certificate or algorithm. No benchmark was modified to create need.

## 5. What is the strongest comparator?

For exact satisfactory control: book Theorem7.14/Corollary7.15. For noisy common-storage performance: original Theorem17 plus the correct later QMI variants when their assumptions apply. For true-plant relative performance: robust SLS with structured identification-error bounds and Dean et al.'s Theorem4.1, with its norm-to-quadratic-cost conversion. For uncertain constrained regret: Martin et al.'s Proposition1/Theorem1, with scenario versus uniform coverage and feedback information matched explicitly. Standard constrained LQR/MPC relaxations supply lower-optimum bounds; established robust feasibility analysis supplies the safety component.

These are task-specific comparators, not a ranking of incomparable methods by pooled metrics. The scalar and matrix examples are educational calculations, not an empirical competition among research fields.

## 6. Is an original contribution justified?

**Not by the present evidence.** Recommend the focused discussion in the [two-page brief](SUPERVISOR_DISCUSSION_BRIEF.md), then a concrete go/no-go decision on one application requirement. A proposed bounded analytical comparison appears there for review only. If existing absolute certificates meet the actual requirement, or standard relative bounds are adequate, stop pursuing a new certification method. Do not automatically begin R2C, further reading programs, Active Informativity, TOPLE, learner training or a physical benchmark campaign.

## Verification, limitations and preservation

The final run passed **19 tests across 23 fixed fixtures**. Checks include strict-boundary cases, rank-deficient satisfactory control, stable-but-too-costly systems, independent Lyapunov/DARE references, scalar and two-state noisy certificates, and an exact finite-horizon example whose absolute-minimax and regret-minimax gains differ. Rational/norm arguments cover their complete uncertainty sets; finite plant sampling is not used as universal evidence.

Both runs, all solver failures, inaccurate/infeasible statuses and scope rejections are retained. Scientific CPU totaled **1.686574 seconds** under the separate 600-second cap, one worker and configured single-thread numerical limits. Apple Accelerate exposed no inspectable pool, so an independent thread count was not observed. The final run adds an explicit original-source negative-definite noise-block guard and its test; the fixture contract is unchanged. [Diagnostics](../results/R2B/README.md) and [ledger](../results/R2B/RESOURCE_LEDGER.md) record details.

The known-delay final publisher PDF was inaccessible; preprint sufficiency was read, but journal proof equivalence and the noted necessity dependency are unresolved. Selected robust-regret/scenario dependencies are imported, not fully reconstructed. These limits are stated rather than used to manufacture novelty.

R1/R2A scientific artifacts, the Joint Problem Discovery Report and all historical stopping decisions are preserved. [Historical verification](../results/R2B/historical_preservation.json) and [package audit](../results/R2B/package_audit.json) provide the checks. Keep the committed repository private and stop for scientific review.
