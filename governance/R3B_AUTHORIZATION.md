# R3B — Finite-Radius Minimax Regret: Proof, Counterexample and Structural Characterization

## Starting point

Repository:
https://github.com/HowardLiYH/InformationEfficientControl

Accepted R3A snapshot:
`9aee459ad54eeafb22d2b3be9719fa84fc1e3f86`

Accept R3A as a substantive exploratory mathematical investigation.

Preserve all previous scientific artifacts, invalid numerical attempts, counterexamples, derivations and historical research decisions.

Continue within the existing private repository. Do not create another independent research project.

## 1. Scientific objective

Deepen our mathematical investigation of data informativity for near-optimal control.

The principal objective is to understand the performance price of unidentified actuator dynamics, particularly the finite-radius underactuated conjecture C*.

We are now conducting exploratory mathematical research, not another general foundational study.

Neither a failed conjecture nor the existence of related literature should automatically terminate the investigation.

## 2. Independent proof audit

Independently reconstruct and challenge R3A results D9–D11 and D13–D14.

Pay particular attention to:

- Riccati monotonicity with respect to the actuator Gram matrix.
- The full-actuation coisometry alignment lemma.
- Singular and rank-deficient cases.
- The Lyapunov residual argument.
- Uniform strong convexity in the small-actuator-radius proof.
- The local-to-global minimax argument.
- Uniform Riccati expansion and the spectral leading coefficient.
- Exact two-dimensional robust-stability conditions.

Where possible, develop an independent alternative proof.

Do not merely repeat the original derivation and label it independently verified.

Preserve any discovered errors and repair them transparently.

## 3. Principal conjecture C*

Retain the exact R3A mathematical contract:

- Arbitrary Schur-stable two-dimensional drift A.
- One unknown actuator b in the entire Euclidean ball of radius β.
- Q = M₀ = I₂ and R = 1.
- Infinite-horizon deterministic quadratic cost.
- All common stabilizing static state-feedback gains.
- Each plant's own known-plant optimal LQR as comparator.

Determine whether zero feedback always minimizes worst-case additive regret.

Do not replace the complete actuator ball with a two-plant sign pair or an artificially restricted gain class.

## 4. Analytical investigation

Attempt to resolve C* using:

- Exact two-dimensional Lyapunov cost expressions.
- Rank-one perturbation identities.
- Riccati ordering and sensitivity.
- Exact Jury stability conditions from D14.
- Geometry of comparator-minimizing actuator directions.
- First- and second-order properties of the regret objective.
- Global bounds and matrix inequalities.
- Special structural cases when they illuminate the principal proof obstacle.

Investigate whether the increase in achieved cost at an adverse actuator can compensate for its departure from the comparator-minimizing direction.

Do not infer global optimality from evenness, stationarity or local optimization.

## 5. Certified counterexample investigation

Conduct a bounded numerical investigation designed to disprove C*.

Use audited Riccati references with residual, stability and direct policy-cost checks.

Distinguish exploratory optimization from rigorous verification.

A valid counterexample must establish:

1. A robustly stabilizing nonzero gain over the entire actuator ball.
2. A rigorous upper bound on that gain's worst-case regret.
3. A rigorous lower bound on zero feedback's worst-case regret.
4. A strictly positive separation between those bounds.

Consider finite-horizon Riccati lower bounds, analytically verified Lyapunov costs, interval subdivision and independently justified error bounds.

A finite plant grid alone is insufficient.

Do not assume the worst regret occurs on the boundary of the actuator ball without proof.

If no valid counterexample is found, report the search as inconclusive rather than claiming the conjecture is true.

## 6. Refinement after either outcome

If C* is proved:

- State the exact theorem and assumptions.
- Identify the essential mathematical mechanism.
- Assess whether the proof yields meaningful broader structural conditions.

If C* is disproved:

- Preserve the certified counterexample.
- Identify which structural properties make nonzero feedback beneficial.
- Investigate a refined sufficient or necessary condition within the same mathematical question.

If C* remains unresolved:

- Present the strongest partial results.
- Identify the precise missing inequality or proof step.
- Explain the most promising remaining proof strategy.

Do not abandon InformationEfficientControl merely because the first conjecture fails.

## 7. Maintain the broader scientific connection

Explain how the results quantify the price of missing control-relevant information.

Explicitly acknowledge that the current exact-data, known-drift, single-input model permits identification of the entire actuator from one nonzero-input transition.

Therefore, the current study concerns post-data deployment regret, not a demonstrated sample-complexity or operational information-acquisition bottleneck.

Identify which mathematical results might eventually transfer to partial actuator calibration, bounded observation noise or constrained excitation.

Do not implement these extensions in R3B.

## 8. Targeted novelty assessment

Conduct a focused primary-literature comparison for the strongest locally developed mathematical results, especially D9–D11 and any resolution of C*.

Compare exact assumptions, optimization objectives and theorem conclusions against established robust LQR, adaptive LQR, minimax regret and matrix-analysis literature.

Do not conduct another unrestricted literature survey.

Distinguish standard consequences, independently derived results, plausible original results and unresolved originality.

## 9. Latent world-model boundary

Preserve the existing linear-representation appendix.

Do not introduce neural encoders, decoders, representation training or a new architecture.

Any future representation-learning extension must follow from a meaningful control-information theorem.

## 10. Deliverables

- mathematics/R3B/INDEPENDENT_PROOF_AUDIT.md
- mathematics/R3B/FINITE_RADIUS_ANALYSIS.md
- mathematics/R3B/CONJECTURE_PROOFS.md
- mathematics/R3B/COUNTEREXAMPLES.md
- mathematics/R3B/STRUCTURAL_CHARACTERIZATION.md
- literature/R3B_NOVELTY_ASSESSMENT.md
- results/R3B/ complete numerical and certification evidence
- research/R3B_REVIEW.md
- research/R3B_RESEARCHER_GUIDE.md

Update the README, progress checklist, conjecture register and scientific decision log.

## 11. Resources and authorization

Authorize substantial but bounded analytical investigation and small numerical verification.

Maximum additional scientific CPU: 1,800 seconds.

One scientific worker and one configured numerical thread.

No GPU, paid services, neural training, broad benchmark campaigns or historical-project modifications.

Preserve all failed proof attempts and numerical failures.

Do not spend the computational allowance merely because it is available.

Commit the complete investigation and return for scientific review. Do not automatically initiate another research stage.

The objective is substantive mathematical progress, whether through a proof, counterexample, structural characterization or rigorous partial result—not a guaranteed positive novelty claim.