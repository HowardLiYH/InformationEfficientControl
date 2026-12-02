# DAC3 mathematics and interpretation

This is an application of established weighted regression, fixed-effects projection, split calibration and finite-action minimax regret. No new theorem is proposed. The [contract](../research/DAC3/EXPERIMENTAL_CONTRACT.md) fixes every empirical choice.

## Native physical target

For a goal g and candidate terminal state x, let p be the source joint pusher/block position error and a the wrapped T-angle error. M(x,g)=max(p/20,a/(π/9)) is nonnegative, and M<1 is equivalent to both strict source success inequalities. This inherited DAC2 identity is established. Terminal M is neither the minimum along a candidate trajectory nor an optimal remaining-horizon value function.

In a fixed K=16 candidate pool, write m_i=M(x_i,g), and let f_i in R^28 denote the deployable feature vector. Only offline m labels use physical simulator state. At deployment f contains images encoded/predicted by the frozen model, goal-latent quantities and candidate-action summaries; no m, p, a or state is available.

## Episode-balanced regressions

Let e index a source episode, c one of its C_e saved distinct pools, and i a candidate. Give each candidate weight w_ec=1/C_e. Each source episode therefore has total weight K. Let μ and σ be the weighted development mean and standard deviation of f, with a unit replacement only for numerically constant coordinates; set x_eci=(f_eci−μ)/σ componentwise.

Pointwise ridge minimizes

    Σ_e,c,i w_ec (m_eci − b − x_eciᵀ β_p)² + ||β_p||².

Since the standardized features have weighted mean zero, b is the weighted target mean. Relative ridge minimizes

    Σ_e,c,i w_ec [(m_eci−mean_i m_eci) − (x_eci−mean_i x_eci)ᵀ β_r]² + ||β_r||².

Equivalently, introduce one unpenalized intercept per pool, minimize weighted squared error jointly, and eliminate those intercepts. The positive weight is constant within each pool, so each optimizing intercept is that pool's mean residual. Substitution yields the centered expression. This is the usual weighted Frisch–Waugh–Lovell/fixed-effects calculation, obtained by applying ordinary projection algebra to rows multiplied by sqrt(w).

For residuals r_i within any pool, expanding both squared differences gives Σ_ij(r_i−r_j)²=2KΣ_i(r_i−mean r)². Multiplying the entire pool by w/(2K) preserves the centered objective and the same coefficient penalty. Thus explicit pairwise least squares does not provide K² independent data points. Both identities have independent numerical references in DAC3; they are standard consequences of the established DAC-M1 ingredients.

The pointwise score is b+x_iᵀβ_p; the relative score is s_i=x_iᵀβ_r. Unlike DAC2, neither score adds the predicted NGC cost back. A pool-dependent additive constant cannot affect relative rankings. An absolute RMSE of s against M is therefore not a meaningful relative-model diagnostic; use difference errors and selected physical-margin regret. Raw NGC costs have different units from M and are compared through ranking/regret, not unscaled M-RMSE.

## Regret selection and uncertainty

Let V_r=I+Σw(x_eci−mean_i x_eci)(x_eci−mean_i x_eci)ᵀ. For i≠j define r_ij=q_r sqrt(1+(x_i−x_j)ᵀV_r⁻¹(x_i−x_j)), with r_ii=0. These deterministic feature-distance scales are not posterior standard deviations. The robust score is U_i=max_j(s_i−s_j+r_ij), and the controller chooses an index minimizing U. The relative-mean comparator minimizes s directly.

If all differences satisfy |(m_i−m_j)−(s_i−s_j)|≤r_ij on this pool, then, for any selected index i,

    m_i − min_j m_j = max_j(m_i−m_j)
                      ≤ max_j(s_i−s_j+r_ij) = U_i.

The first equality is the definition of finite-pool regret; the inequality applies every simultaneous bound before taking the maximum. Minimizing U yields the smallest such upper estimate among the same candidates. This is the existing DAC-M2 argument with the physical terminal target substituted. It is now terminal-M regret, without the unverified affine latent-to-physical conversion required by DAC2. It still says nothing about the optimal full-episode controller, the search outside this pool, future visited states, or binary success.

The metric-band attainability argument from DAC-M5 remains applicable because V_r is positive definite. Its uncertainty set is an abstract cost-difference set, not a certified set of physically realizable futures. Large valid U values may be useless for choosing a good action. Empirical coverage, bound width, comparison with the observed pool range and actual selected regret are therefore separate measurements.

For calibration, each episode contributes one maximum normalized error across all its available pools and candidate differences. With nine exchangeable calibration episode objects and a fresh exchangeable object, independent of the fitted full scoring map, the largest calibration score gives at least90% marginal inclusion by the standard rank argument. The objects must include the same policy/proposer/observation and pool-generation protocol. Historical initial-only calibration pools and new feedback-generated trajectories do not satisfy that requirement merely because their episode IDs differ. No finite-sample closed-loop guarantee is asserted here. The saved empirical episode/pool/selected-row coverages are descriptive.

The regret-aware policy itself uses the calibration multiplier. Its later visited states therefore depend on calibration data in addition to differing from the historical initial-pool distribution. Grouping alone does not restore the fixed-map/exchangeability premise. Adaptive CEM candidates are treated as one generated pool object, not as independent draws; the proof would require exchangeability of those complete objects under a matching fixed generation rule.

## Provenance and limitations

Weighted projection and the all-pair identity are standard consequences of the classical regression references already audited for DAC-M1. The max-comparator bound and metric uncertainty set are inherited standard results, not new contributions. [Conformal Regret Sets](https://arxiv.org/html/2611.11973v1), §3/Theorem1 and AppendixA.1, supplies related regret refinement and the independence/exchangeability rank argument. The geometry of its SPO+ set differs; application terminology does not establish novelty.

[Value-aware model learning](https://proceedings.mlr.press/v54/farahmand17a/farahmand17a.pdf), §2 Eq.7 and §3 Theorem2, concerns errors relevant to a value-function class and transition-model estimation. Native M has no established Bellman-value status. [Cost-driven LQG representation learning](https://arxiv.org/html/2603.07437v1), Assumption1/Theorem1, has structural and excitation assumptions absent from this frozen nonlinear PushT pipeline. Neither result supplies a missing control guarantee here. The [targeted register](../literature/DAC3_TARGETED_VERIFICATION.md) records reading depth and close modern methods.
