# Satisfactory control and the need for relative guarantees

**Supervisor discussion brief | R2B | 1 December 2026 | Private research draft**

This document has two explicit page sections. The [companion PDF](SUPERVISOR_DISCUSSION_BRIEF.pdf) is the verified two-page reading copy. No original theorem, algorithm or research question is promoted.

## Page 1 - Exact problem and what existing theory provides

**Decision sought.** Does one physical application need a plant-wise near-optimality guarantee that established satisfactory-control and robust-control methods cannot already supply? R2B does not yet establish that need. The recommendation is to stop automatic foundational expansion and make this application decision with the supervisor.

**Exact retained study contract.** A fixed unknown plant θ = (A, B) belongs to a specified compact physical prior Θ₀. Full state measurements obey xₜ₊₁ = Axₜ + Buₜ + wₜ, with iid disturbances of known bounded-support density on W. A known safe baseline, robustly invariant initial set, physical constraints X and U, and a compact gain class 𝒦 are supplied. There are no resets. These assumptions describe S1, not an already validated benchmark or application.

For a deployment horizon H, initial distribution ν₀ and fixed quadratic weights, define

`Jθ(K) = E[Σ(t=0,…,H−1) (xₜᵀQxₜ + uₜᵀRuₜ) + xHᵀQf xH]`.

Let 𝓕θ be the gains in 𝒦 satisfying deployment constraints for every initial state in the specified support and every disturbance sequence in W. Set

`Jθ* = inf(K′ ∈ 𝓕θ) Jθ(K′)`.

For a nonempty compatible set ΘD, the certification target for a returned gain K is

`K ∈ ∩(θ ∈ ΘD) 𝓕θ` and `sup(θ ∈ ΘD) [Jθ(K) − Jθ*] ≤ ε`.

This is a uniform additive excess-cost target against each plant's own feasible controller. The full S1 acquisition question additionally requires safe learning trajectories and a stopping rule τ with Pθ(τ < ∞, K̂ unacceptable for θ) ≤ δ, plus a nonvacuous termination/acquisition-cost condition. R2B does not construct that rule or prove termination.

**Closest exact theorem.** Book edition 1, Theorem 7.14 and Corollary 7.15, characterize satisfactory LQR from exact state data over the unrestricted affine compatible class. A common stabilizer fixes the closed loop; the cost-storage LMI then certifies one prescribed initial state's deterministic infinite-horizon cost below an absolute threshold. Rank-deficient data can suffice. Its horizon, uncertainty set, comparator and lack of constraints differ from S1.

**Closest noisy certificate.** Van Waarde, Camlibel and Mesbahi, 2006.00870v2, Theorem 17/Remark 18, characterize a common quadratic storage certificate for robust H2 performance under the original noise and generalized-Slater assumptions. This is an established absolute performance guarantee, with a known future disturbance channel. It does not certify a relative gap or hard constraints by itself.

**What the fixtures establish.** Final verification passed 19 tests across 23 fixed fixtures, using 1.686574 total scientific CPU seconds across two retained runs. Analytic examples separate stabilization, absolute cost, excess cost and safety. They establish neither a physical limitation nor superiority of a new method.

<!-- PAGEBREAK -->

## Page 2 - Remaining limitation and bounded investigation for review

**Relative-performance prior art is substantial.** Dean et al., Theorem 4.1, provide robust SLS performance bounds against the true-plant optimal LQR using model-error and closed-loop-sensitivity bounds. Their inspected v3 proof uses an unsquared H2 norm: a norm ratio bound 1 + 5ζ becomes a quadratic-cost ratio bound (1 + 5ζ)². Liu and Seiler reduce regret relative to a nominal clairvoyant controller to robust H-infinity analysis. Martin et al., Proposition 1/Theorem 1, provide a finite-horizon scenario SDP with a plant-specific clairvoyant benchmark and disturbance constraints. The latter is probabilistic over parameter scenarios, rather than uniform over a trajectory-derived compatible set. Different guarantees must be matched before transfer.

**Remaining limitation.** No reviewed theorem was verified to supply every S1 clause. That is a bounded review conclusion, not evidence that the conjunction is novel or important. Common-storage conservatism, nonconvex matched-plant optimization and uncertain stopping/learnability can matter, but R2B has no application evidence that any is the decisive obstacle. Known-delay journal proof equivalence and some imported proof dependencies also remain unresolved; those reading limits are not research gaps.

**A tractable mathematical investigation proposed for discussion only.** First select one physical requirement and decide whether an absolute specification is sufficient. If a relative tolerance is independently required, fix its horizon, initial support, controller class and comparator. For a fixed candidate gain and a justified low-dimensional compatible set, compare existing bounds using the elementary certificate

`Jθ(K) ≤ Uθ(K), ℓθ ≤ Jθ*  ⇒  supθ [Jθ(K) − Jθ*] ≤ supθ [Uθ(K) − ℓθ]`.

Use a same-task unconstrained finite-horizon LQR optimum as a possible lower bound, and established robust performance/feasibility methods for the upper cost and constraints. Determine analytically whether keeping the plant index removes the looseness of `supθ Uθ − infθ ℓθ`. Start with a scalar interval or two-state structural slice only if it represents the chosen physical uncertainty. This is an adequacy check of known mathematics; it is not a new algorithm, novelty claim or authorized experiment.

**Go/no-go criterion.** If an absolute certificate meets the operational requirement, or existing relative bounds meet its tolerance at acceptable cost, a new certification contribution is unnecessary. If a valid upper/lower certificate is too loose, identify the exact source of looseness and compare stronger existing storage, robust SLS and regret formulations before proposing a new question. Computational inconvenience alone does not establish a scientific gap. If no application supplies the requirement, stop this branch of problem discovery.

**Scope and computational feasibility.** A small fixed-gain analytical comparison is CPU plausible; the present fixtures are not a runtime estimate for full constrained regret or safe acquisition. No GPU, training, Active Informativity implementation, TOPLE reproduction, benchmark modification or historical-project continuation was performed. R2C and any further calculation require separate authorization. The repository remains private.

**Reading anchors.** Book ed.1 §7.2, Thm7.14/Cor.7.15; arXiv 2006.00870v2, Thm17/Remark18; 1710.01688v3, Thm4.1; 2307.14297v5, Thms3–4; 2304.14835v3, Prop.1/Thm1. Exact source links, hashes, assumptions, reading depth and access limits are in the [R2B literature register](../literature/R2B_TARGETED_REVIEW.md).

**Recommendation.** Focus the supervisor discussion on the physical need and comparator. Promote zero new research questions now; stop for scientific review.
