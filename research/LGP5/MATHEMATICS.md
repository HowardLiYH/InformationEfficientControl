# Mathematical scope and provenance

All statements below are definitions or standard consequences, not new theorems.

Fix a physical initial context x, observation/history o, search RNG ξ and frozen predicted NGC objective q_o(a). A computation allocation b generates a finite candidate set C_b(o,ξ). Deployment is constrained to a_b=argmin_{a∈C_b}q_o(a), with the recorded tie rule. Let J_x(a) be native terminal margin after25 physical actions. Smaller is better. M<1 success along the trajectory is measured separately; minimizing terminal margin does not guarantee first-hit optimality.

The allocation problem is to minimize E[J_x(a_{b(X)})] over a small allocation class using deployable probe statistics X. The unobserved target is a decision *after additional computation*, not present candidate utility. On the protected pool P, Δ_b=J_x(a_N(P))−J_x(a_b). For two directional allocations, Δ_G−Δ_U=J_x(a_U)−J_x(a_G), the fitted target. This algebra explains the label without changing candidate selection. Target noise includes stochastic initialization; two seeds cannot estimate conditional expectations reliably.

For a fixed realized counterfactual bank B, define b*=argmin_bJ_x(a_b). Allocation regret J_x(a_b)−J_x(a_b*) is nonnegative and computable only by the evaluator. It is an exact finite-bank comparison, not a global optimal-planning regret or a guarantee for fresh RNG. Let c*=argmin_{a∈union_b C_b}J_x(a); then

J_x(a_b)−J_x(c*) = [J_x(a_b)−min_{a∈C_b}J_x(a)] + [min_{a∈C_b}J_x(a)−J_x(c*)].

The first term is within-set selection error, the second availability loss relative to the union. Both are nonnegative. Our simulator inspects16 plans per output, so applying this identity to those inspected sets gives **restricted** quantities; uninspected plans may be better. Counterfactual allocation regret and within-set ranking regret are different, overlapping diagnostics, not additive terms to pool indiscriminately.

Predicted best retention ensures min q over a nested *sample pool* cannot increase. It does not ensure native improvement: P={a}, q(a)=1,J(a)=0; addb withq(b)=0,J(b)=1. The selected predicted cost improves while physical cost worsens. This is a standard misspecified-surrogate counterexample. The source inserts each current fitted mean as candidate0 of the next batch. Thus along the same full300-sample RNG stream, endpoint candidate *action* sets are nested too. Scalar endpoint evaluation and later batched evaluation can nevertheless differ slightly numerically; distinguish that from physical deterioration. A299-sample branch is a different continuation, so nesting across distinct branch schedules is not assumed.

Hay et al.'s metalevel decision framework(Definitions1/3/6, Theorem4) values computations by final decision utility. Its posterior-mean terminal selector and known probabilistic computation model are stronger than an uncalibrated frozen NGC selector. Nonnegative value of optional information does not imply that our mandatory surrogate-based re-selection improves physical outcomes. We do not import their Bernoulli sampling bounds or optimal stopping theorem as a guarantee.

Cicirello–Smith's maximum single-reward objective is closer than cumulative bandit reward, but their Gumbel sample assumptions/Theorem1 do not apply to dependent CEM iterates or hidden physical rewards. No UCB/regret guarantee is asserted for the protected-exploration reference. Ridge and calibration threshold selection are standard supervised regression/model selection. Physical labels are offline allocation supervision; checkpoint/prior supervision is separate and substantially larger.

The unresolved question is empirical predictability of marginal physical computation value with usable observations and budgets. A meaningful original contribution would require a stronger mechanism/characterization and independent evidence beyond this small pilot, plus full comparison with contemporary adaptive-search work. No novelty is claimed here.

The finite-bank allocation oracle observes the realized outcomes of alternative continuations. Its advantage need not be fully predictable from the protected probe statistics. Consequently, oracle headroom is an opportunity bound on this realized bank, not a guaranteed learnable gain. Two seed assignments characterize sensitivity but cannot reliably identify conditional expected marginal values or irreducible uncertainty. No posterior or coverage interpretation is attached to the ridge preference.
