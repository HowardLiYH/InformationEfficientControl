# R2B Authorization — Satisfactory-Control Informativity and Performance Certification

## Starting point

Repository: https://github.com/HowardLiYH/InformationEfficientControl

Accepted R2A snapshot:
`26ed94a42c3fb012acc00baefc7c62cac9055e92`

Accept R2A as a completed foundational mathematical reproduction package. Preserve R1, R2A, the joint problem-discovery report and all five historical research repositories.

Continue in the existing private repository.

## 1. Central scientific objective

Determine how existing data-informativity theory certifies satisfactory control performance rather than merely stabilization.

The principal conceptual distinction is between:

1. Existence of a common stabilizing controller.
2. An absolute control-cost guarantee.
3. A relative excess-cost or control-regret guarantee.
4. State/input constraint satisfaction.

These are distinct mathematical tasks.

R2B is an established-theory reproduction and research-boundary investigation, not authorization for a novel algorithm.

## 2. Required literature

Study the relevant proofs and assumptions in:

- Data-Based Linear Systems and Control Theory, edition 1, particularly Theorem 7.14 and Corollary 7.15.
- Data-driven parameterizations of suboptimal LQR and H2 controllers: https://arxiv.org/abs/1912.07671
- From Noisy Data to Feedback Controllers: https://arxiv.org/abs/2006.00870
- Data Informativity: A New Perspective on Data-Driven Analysis and Control, particularly exact LQR optimality.
- Active Informativity: relevant performance-certificate formulations only.
- Data-driven sub-optimal LQ regulator for linear systems with known input-delays based on informativity: https://doi.org/10.1080/18824889.2026.2722719

Conduct a limited additional literature search specifically for robust relative-regret certificates and data-driven suboptimal control. Do not repeat the entire R1 literature audit.

Record exact versions, theorem numbers, assumptions, reading depth and unresolved dependencies.

## 3. Reconstruct satisfactory-control theory

Derive the exact-data suboptimal LQR certificate and its LMI formulation.

Explain in detail:

- Infinite-horizon quadratic cost.
- The discrete Lyapunov cost equation.
- Quadratic storage functions.
- Telescoping cost inequalities.
- Common versus plant-dependent storage functions.
- Necessity and sufficiency of the published certificate.
- The role of the initial-state condition.
- Controller recovery from the LMI.
- The relationship between sufficient information for stabilization, satisfactory performance and exact optimality.

Distinguish the finite-horizon stochastic deployment objective of S1 from the textbook's deterministic infinite-horizon objective.

Do not silently transfer theorems between these settings.

## 4. Investigate noisy-data performance certificates

Starting from the R2A compatible-system QMI representation, study the applicable established performance certificates.

Identify precisely which additional assumptions are needed for noisy-data satisfactory control, H2 control and H-infinity control.

Distinguish:

- Historical transition uncertainty.
- Future deployment disturbances.
- Process-noise covariance.
- Worst-case disturbance energy.
- Initial-state uncertainty.
- State/input constraints.

Reconstruct one directly applicable noisy-data performance certificate. Survey the remaining performance formulations without expanding into a full reproduction of every control objective.

Do not claim that a stability LMI automatically guarantees control performance or safety.

## 5. Absolute performance versus relative regret

Formulate and compare:

- Worst-case absolute control cost.
- Worst-case excess cost relative to the known-plant optimal controller.
- Minimax robust control.
- Common satisfactory controllers.

Derive the elementary upper-cost/lower-optimal-cost certificate for relative regret.

Explain why an upper bound on the proposed controller alone is insufficient to establish near-optimality.

Investigate whether existing literature already supplies exact or sufficient relative-performance certificates under the relevant information contract.

Compare the mathematical guarantees, not merely terminology.

Construct small analytic examples separating stabilization, satisfactory absolute performance and relative optimality.

Where a compact physical prior is used, distinguish it explicitly from the unrestricted consistent-system class in the existing informativity theorems.

Treat all new examples as educational or exploratory unless a separate novelty investigation establishes otherwise.

## 6. Numerical verification

Reuse the verified R2A implementation where appropriate.

Implement only the selected established performance certificates and small analytical fixtures.

Include:

- Stable systems that fail a specified performance threshold.
- Rank-deficient data sufficient for satisfactory control.
- Data sufficient for stabilization but insufficient for satisfactory control.
- Analytically tractable noisy scalar examples.
- A small matrix-valued example.
- Comparison with exact Lyapunov cost evaluation.
- A known-plant LQR reference.
- At least one example distinguishing an absolute cost certificate from a relative-regret certificate.

Check strictness, dimensions, solver status, numerical residuals and controller recovery.

Retain all inaccurate, infeasible and indeterminate outcomes. Do not treat finite sampling of compatible plants as universal certification.

## 7. Final research-boundary assessment

At the conclusion of R2B, prepare one concise scientific memorandum answering:

1. Which performance guarantees are already established?
2. What limitations are mathematical, computational or application-specific?
3. Is there any precise unresolved question about relative control performance under the current information contract?
4. What physical requirement would make that question consequential?
5. Which existing theorem or strong classical method would be the most important comparator?
6. Is an original contribution justified, or should we stop extending the foundational study?

Propose at most one potential research question, and only if supported by the evidence. Otherwise, recommend a focused supervisor discussion without inventing a new method.

Prepare a two-page supervisor discussion brief containing the exact problem, closest theorem, remaining limitation and a tractable proposed mathematical investigation.

## 8. Deliverables

- mathematics/R2B/SATISFACTORY_CONTROL.md
- mathematics/R2B/PERFORMANCE_CERTIFICATES.md
- mathematics/R2B/ABSOLUTE_VS_RELATIVE_REGRET.md
- mathematics/R2B/PROOF_DEPENDENCY_MATRIX.md
- mathematics/R2B/EXERCISES.md
- mathematics/R2B/SOLUTIONS.md
- Verified implementations and tests
- results/R2B/ numerical diagnostics and resource ledger
- research/R2B_REVIEW.md
- research/SUPERVISOR_DISCUSSION_BRIEF.md

Update README, progress checklist, decision log and targeted literature register.

## 9. Resource and authorization boundary

Authorize R2B mathematical reproduction, targeted reading and small certificate-verification fixtures only.

Hard ceiling: 600 additional scientific CPU-seconds, one numerical thread and one scientific worker.

No GPU or paid resources.

No new candidate algorithm, active-informativity implementation, full TOPLE reproduction, physical benchmark campaign, neural training or historical project continuation is authorized.

Do not initiate R2C automatically.

Keep the repository private. Commit the authorized deliverables, provide the exact commit and stop for scientific review.

The purpose of this phase is to reach a defensible decision about a focused research opportunity, not to establish another indefinitely expanding study program.