# R3A scientific review: data informativity for near-optimal control

**Recommendation:** retain the substantive proof package and take **one** finite-radius, underactuated conjecture to scientific review. R3A is complete; the sustained research program remains active in intent, with further execution awaiting the next authorization. Neither related literature nor a failed conjecture is a reason by itself to abandon this direction. No new algorithm, originality-certified theorem or published-experiment reproduction is claimed.

Starting snapshot: accepted R2B `ada7719325f573ee08e92eaab18d9aa08065e1dd`. R1/R2A/R2B scientific artifacts and the five earlier repositories remain preserved. The [authorization](../governance/R3A_AUTHORIZATION.md), [sustained-research amendment](../governance/R3A_AMENDMENT.md) and [conditional latent connection](../governance/R3A_LATENT_CONNECTION_AMENDMENT.md) define this bounded phase.

## What the investigation achieved

The principal object is $r(D)=\inf_{K\text{ common stable}}\sup_{\theta\in\Sigma(D)}[J_\theta(K)-J_\theta^*]$: infinite-horizon deterministic LQR after fixed exact full-state data, with a fixed static feedback gain and the true plant's own optimum as comparator. It measures the performance price of unresolved uncertainty; it is not online cumulative regret or a parameter-estimation error.

| Result | Mathematical progress | Evidence status |
|---|---|---|
| Exact unrestricted data | $r=v-c$; controller attainment; zero-radius criterion; certificate-slack decomposition | Consequences of established informativity plus written attainment/algebra arguments, D1–D3 |
| Incompatible optimal gains | Standard performance difference gives a quantitative two-plant lower bound | Established-theory consequence, D4 |
| Isotropic passive drift, arbitrary actuator dimension | Exact finite-ball and unrestricted-actuator regret radii; unique zero-gain minimizer; exact uncontrolled-subspace certificate slack | Solved analytical specialization, D5–D7 |
| Arbitrary stable drift with full actuation | Exact minimax radius and strict lower bound against every nonzero gain, using an adverse coisometry that also minimizes the comparator | Locally developed proof, D9; independent review and novelty unresolved |
| Any actuator dimension at small radius | Zero is uniquely minimax below a plant-dependent threshold; tight leading spectral coefficient | Locally developed proof using standard smoothness/convexity tools, D10–D11; no explicit threshold |
| Finite-radius local geometry | Active comparator gradients explain universal stationarity at zero and a sufficient strict-local condition | Standard maximum-rule consequence, D12 |
| One-actuator planar rotation/contraction | Exact zero-gain minimax result despite underactuation | Locally proved symmetry/alignment case, D13 |
| General two-state, one-actuator robust feasibility | Three strict norm inequalities characterize every common stabilizing gain over the whole actuator ball | Classical Jury criterion and support-function consequence, D14 |

These are not all “new theorems.” Their proof and novelty categories are separate in the [claim register](../mathematics/R3A/CONJECTURE_REGISTER.md) and [audit](../literature/R3A_NOVELTY_AUDIT.md). The full-actuation alignment argument is the main candidate for independent proof scrutiny. The exact special cases and weak-actuation result give nontrivial upper and lower bounds that meet; the general finite-radius underactuated value is unresolved.

## One precise continuation target

Let $A\in\mathbb R^{2\times2}$ be any Schur matrix, $b\in\mathbb R^2$ satisfy $\|b\|_2\le\beta$, $\beta>0$, and let $Q=M_0=I_2,R=1$. Exact passive records identify $A$ but give no actuator information. All common stabilizing static row gains are allowed. Write $P_0-A^TP_0A=I_2$ and let $P_b^*$ be the known-plant DARE solution.

> **C*: Is zero feedback always minimax for additive regret?**
> $$\inf_k\sup_{\|b\|\le\beta}[J_b(k)-\operatorname{tr}(P_b^*)]
> =\operatorname{tr}(P_0)-\min_{\|b\|\le\beta}\operatorname{tr}(P_b^*)?$$

The infimum is over the exact robust domain in D14. This formulation specifies the prior, gain class, weights, horizon, feasibility and comparator. We do not add uniqueness to the unproved target.

**Why it matters.** Zero feedback already minimizes worst absolute cost because the actuator ball includes $b=0$. It is not automatic that this same decision minimizes regret: an informative actuator can make its known-plant optimum much cheaper. The question isolates whether underactuation and anisotropic dynamics create a genuine difference between those decisions. It quantifies a missing-calibration limitation before designing an acquisition method.

**Closest prior result and precise distinction.** I20 settles exact optimality in an unrestricted compatible class. CI26 characterizes local controller-relevant invisible directions around optimal feedback. M19 controls local certainty-equivalence error. Robust SLS and robust-regret results in R2B provide substantial performance methods under their own contracts. Here the remaining issue is a finite, full actuator ball after passive exact data, with a single fixed gain and a true-plant optimum. The bounded audit did not settle this exact statement; that is uncertainty about the literature, not proof of novelty.

**Existing solution and mathematical gap.** Ordinary robust LQR resolves absolute performance here, and D5/D9/D10/D13 resolve important regret special cases. For a general underactuated drift, the actuator direction best for the comparator may differ from the direction worst for a fixed controller. The full-actuation proof can no longer choose both at once. This specific mismatch is the missing mathematical step.

**Proof/disproof strategy.** Start with D14's exact convex stability domain. Use the two-state Lyapunov equations to express fixed-gain cost rationally, while retaining the plant-wise Riccati comparator. Investigate whether the gain-dependent adverse direction's cost increase can dominate the loss from departing from a comparator-minimizing actuator. Alternatively construct a nonzero gain with a certified full-ball regret bound below zero's regret. The sign-pair counterexample warns that symmetry alone is inadequate; D12 explains why local optimization may be inconclusive.

**Falsification and refinement.** A single rigorous full-ball counterexample refutes C*. It would identify the finite-radius mechanism to characterize, within the same question. A proof may reveal a stronger class; one must first complete and audit the stated case. If prior art already proves the statement, document the equivalence and retain the study rather than claiming originality. Further narrowing or generalization requires a scientific reason, not favorable results.

**Physical connection and limitations.** Stable two-mode processes with uncalibrated actuator direction motivate the missing-excitation setting. The present norm ball is an idealized calibration prior, not a validated industrial uncertainty model. Partial observation, disturbances, hard constraints and online acquisition are absent. No application performance claim follows without an independently justified physical contract.

**Tractability and review gate.** The unknown gain and actuator each have two real coordinates, and stability is now exact. Symbolic inequalities or small certified numerical witnesses are plausible CPU-feasible tools; global optimization complexity is not guaranteed. A next feasibility task would verify one candidate inequality or counterexample, not train a learner. This is a recommendation for later authorization, not an already launched stage. Resolve the target, document an existing equivalence, or return a concrete unresolved obstruction at the next bounded review; do not manufacture a method or terminate the broader program from one failure.

## Failed attempts and numerical findings

The [failure record](../mathematics/R3A/COUNTEREXAMPLES.md) preserves four failed universal intuitions, an exact two-plant sign-symmetry counterexample and unsuccessful proof extensions. An apparent numerical counterexample turned out to be a Riccati reference failure, detected through inconsistent residuals and direct policy costs. Both affected runs remain archived and invalid for inference. The corrected 18-case search found no improvement above $2.8\times10^{-13}$; finite plant grids and local gain searches cannot establish C*.

Final verification: **13 tests passed**, covering analytical identities, exact counterexample arithmetic, adversarial matrix witnesses, robust-domain boundary witnesses and the numerical-reference regression. **16.648416 scientific CPU seconds** across seven retained runs, including invalid work; one worker, six numerical thread-limit variables set to one. The runtime's threadpool inventory was empty, so internal Apple Accelerate thread counts were not independently observable. The [ledger](../results/R3A/RESOURCE_LEDGER.md) states this limitation rather than claiming measured thread enforcement. No training or benchmark campaign ran.

## Conditional latent-world-model connection

The [linear appendix](../mathematics/R3A/LINEAR_REPRESENTATIONS.md) derives a necessary shared state-direction condition from performance difference, exact reduced-dynamics conditions, and a structured example where autonomous hidden-state cost cancels from regret. It separately treats uncertainty images, positive-definite cost obstruction, observations and constraints. The three named latent-control papers are accounted for, including the distinction between a proxy cost and the original physical cost, and between memoryless projection and history-based state estimation.

This is not a second conjecture or a latent-model proposal. Preserving the zero minimax decision can be trivial while preserving near-optimal plant-wise performance remains difficult. No encoder, decoder or latent training was introduced.

## Delivery and stop

Keep the repository private. Deliver on `codex/r3a-near-optimal`, preserving accepted branches and previous scientific artifacts. The [discussion guide](R3A_DISCUSSION_GUIDE.md) identifies the proof steps to challenge. Stop execution at this review package; no R2C, algorithm stage, public release or historical-project continuation follows automatically.
