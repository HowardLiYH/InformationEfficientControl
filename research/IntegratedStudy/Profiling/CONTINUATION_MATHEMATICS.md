# Policy-conditioned continuation value: definitions and preparation

The distinction to resolve is simple: a candidate can look closer to the goal after 25 actions yet leave the remaining controller less likely to finish. Conversely, a temporary increase in goal distance may be useful. Neither observation establishes that the state is intrinsically unrecoverable. We must specify *who continues, with what observations, time and computation*.

## Objects and information

Let T = 200 native actions. At time t, x_t denotes the complete physical simulator configuration, including contact/integrator history needed for reproducible restoration. h_t denotes permitted observations, goal image and executed actions; it contains no privileged physical goal coordinates. The continuation policy π includes frozen LeWM/NGC, U or G proposals, CEM recurrence, action transformation, horizon H, executed prefix r, history convention and budget schedule. The augmented evaluator state y_t also records remaining action/computation budgets and controller state. History alone is not assumed Markov; the augmented physical/controller state can be used for analysis.

In this implementation a native command u lies in [-1,1]². An H-action physical plan is an H×2 array; the learned predictor consumes five-action blocks of dimension 10. Latent endpoints are vectors z in R^d for the frozen checkpoint's dimension d. The logged five-coordinate pose observation is not the complete physical state x: velocities and contact history matter for continuation restoration. The reference model receives the established three-frame executed-action history (fewer frames at the episode start); no longer-history value learner is fitted here.

For a fixed candidate prefix a = (u_t,…,u_{t+r−1}), define the native first-hit time τ_G, with ∞ when the task never succeeds. The evaluator quantity is

\[
Q_t^\pi(y_t,a)=\Pr(\tau_G\le T\mid y_t,\text{execute }a\text{ then }\pi).
\]

Success during the prefix is absorbing for this event. The suffix stops on native success or when T actions are exhausted. Randomness here is the declared continuation search stream (and environment randomness if present). Our fixed simulator uses an exact restored physical state; eight distinct PRNG seeds are a Monte Carlo approximation, not additional source episodes. They are treated as independent randomized streams for statistical calculations, not a proof of independence of a pseudorandom generator. Prefix and search-generation seeds are separate.

The future random stream is **not fixed as part of y** when defining this probability. Deterministic controller memory and the complete past are fixed; a fresh future search stream is drawn at the continuation boundary. If a complete deterministic PRNG state were conditioned on instead, these deterministic-simulator outcomes would be zero or one and there would be no seed uncertainty left. Our implementation reinitializes the future generator once after the fixed prefix and then carries it through all remaining queries. It estimates this explicitly randomized continuation policy, not the pathwise outcome of retaining the baseline's original PRNG state. CEM has no carried search distribution between queries here, so no optimizer warm start is silently discarded. The mathematical stochastic-kernel interpretation idealizes the PRNG draws as independent innovations.

The prefix is the part actually executed, not the entire imagined horizon. If two plans have the same first r actions and use the same continuation rule afterward, they have the same Q even if their unexecuted tails have very different predicted terminal costs. At shorter execution prefixes, deduplicate continuation candidates by executed commands, and keep H-step terminal diagnostics separate from r-step continuation diagnostics.

The deployed information counterpart is a conditional average
\[
\bar Q_t^\pi(h_t,a)=\mathbb E[Q_t^\pi(Y_t,a)\mid h_t].
\]
This additionally requires a specified distribution over hidden physical configurations. A value at one privileged simulator snapshot does not identify this conditional average or certify generalization to observations that look similar. No belief estimator is fitted in this cycle.

For a fixed pool C containing the deployed prefix a_sel, define
\[
R_C^\pi(y_t,a_{sel})=\max_{a\in C}Q_t^\pi(y_t,a)-Q_t^\pi(y_t,a_{sel})\in[0,1].
\]
This is finite-pool **continuation-value regret**. It is different from: immediate native marginM; predicted/realized latent costP/E; finite-pool terminal physical-cost regretJ(a_sel)−min_CJ; and optimal-control valueV*, which optimizes over all admissible policies. Even a physical-model search optimum is restricted by its search budget, horizon and objective. U and G induce different Q functions and must not be pooled.

| Quantity | What it measures | Preferred direction and limitation |
|---|---|---|
| $P_H(a)$ | NGC score of the predicted endpoint after the full imagined plan | Lower; a latent objective, not a probability |
| $E_H(a)$ | NGC score of the encoded physical endpoint after replaying that same full plan | Lower; evaluator information, still a latent readout |
| $J_r(a)$ | Native goal margin after the executed prefix | Lower; a short-term geometric criterion, not remaining success |
| $\|\hat z_r-z_r\|^2$ | Prediction error at the actually executed prefix length | Lower; a model error, not a decision loss |
| $Q_t^\pi(y,a)$ | Probability of native success by action 200 after the prefix and specified continuation | Higher; depends on policy, time, history and budget |
| $R_C^\pi$ | Lost continuation value relative to the best prefix in the fixed pool | Lower; probability points, not optimal-control regret |

When $r<H$, the physical state at action $H$ of a replanning episode is generally produced by a different sequence than the original imagined plan. It cannot be substituted for $E_H(a)$. The new recorder keeps predicted endpoints at both 5 and 25 actions from the already computed rollout, so feedback comparisons can use an aligned prediction residual without extra deployed scoring calls.

## C1 — terminal continuation identity (established dynamic programming)

Let I_a indicate success during the prefix, and Y' the augmented state after it, including the observed history. Let V^π_{t+r}(Y') be the remaining success probability under π. Condition first on the prefix outcome:
\[
Q_t^\pi(y,a)=\mathbb E[I_a+(1-I_a)V^\pi_{t+r}(Y')\mid y,a].
\]
The first term is 1 on paths already successful. On every other path, the conditional probability of later success isV^π; the law of total expectation gives the identity. No distance-to-goal monotonicity is assumed. For deterministic prefix physics this reduces to either1or the value of the reached configuration.

Replacing V^π by an arbitrary terminal distance does not preserve the identity. Replacing it by an estimated value also needs a decision-relevant error assessment. This is the classical rollout/terminal-value idea, not a new theorem. Exact rollout improvement additionally requires admissibility, an appropriate base action in the feasible choice set and consistent continuation values; a finite CEM pool, noisy estimates and repeated policy changes do not automatically inherit it.

## C2 — finite-pool estimation and regret (standard consequence)

For independently indexed continuation streams ξ_k, define Y_{a,k}=1{success aftera,π,ξ_k} and q̂_a = n⁻¹Σ_kY_{a,k}. Streams may be shared across candidates to create paired differences. Independence is required across k for each candidate, not across candidates for the union bound.

If all M = |C| candidate estimates obey |q̂_a−Q_a| ≤ ε and â maximizes q̂, take a* maximizing Q. Insert the two estimates:
\[
Q_{a^*}-Q_{\hat a}
=(Q_{a^*}-\hat q_{a^*})+(\hat q_{a^*}-\hat q_{\hat a})+(\hat q_{\hat a}-Q_{\hat a})
\le\epsilon+0+\epsilon.
\]
The middle term is nonpositive by empirical selection. This is an established 2ε perturbation argument. For a pool frozen before these continuation streams, Hoeffding plus a union bound gives
\[
\Pr(\max_a|\hat q_a-Q_a|>\epsilon)\le2M e^{-2n\epsilon^2}.
\]
Adaptive CEM used to *generate* a pool does not invalidate conditioning on that frozen pool if the subsequent continuation streams are fresh. Reusing continuation outcomes to change candidates, policies or stopping times invalidates this fixed-pool statement. Shared seeds do not remove selection bias in max q̂. Use simultaneous candidate intervals or independent selection/assessment streams.

Given simultaneous intervals [L_a,U_a], the regret of a prespecified selected candidate lies in
\[
[\max(0,\max_a L_a-U_{sel}),\;\max(0,\max_a U_a-L_{sel})].
\]
The selected candidate itself has exact zero pairwise difference; exclude its loose interval from the maximization when tightening the bound. An empirical regret without these qualifications is descriptive, not a certificate.

With 0/8 successes, the one-sided 95% exact binomial upper limit solves (1−p)^8 = .05, hence p = 1−.05^(1/8)≈.312. Thus 0/8does not establish systematic unreachability. Conversely 8/8does not establish certain recovery. Eight seeds provide cost/variance information only. To bound p below .1 after zero successes requires at least 29 independent seeds at a fixed single configuration; multiple comparisons require a stricter level. No observed zero-success case is declared physically impossible.

## C3 — repeated decision consequences (established telescoping identity)

Fix a reference π and a common decision schedule, or augment time/state so variable-duration action prefixes are explicit. Let decision times be τ_0,…,τ_K=T, padding successful trajectories with an absorbing success state. Let V^π_τ be the reference's success probability and let Q^π_τ(y,a)=E[V^π_{τ'}(Y')|y,a] for the next decision time, with the success flag included in Y'. For another controller μ,
\[
V^\mu_0(y_0)-V^\pi_0(y_0)
=\mathbb E_\mu\sum_{k=0}^{K-1}[Q^\pi_{\tau_k}(Y_k,A_k)-V^\pi_{\tau_k}(Y_k)].
\]
To see this, telescope Σ[V^π_{τ_{k+1}}(Y_{k+1})−V^π_{τ_k}(Y_k)]. Its endpoints are the final success indicator minus V^π_0. Conditional expectation of each next-state value is Q^π, yielding the displayed equality. Finite T and bounded values justify the expectations. A policy's internal randomness must either be augmented into the state or modelled as a consistent stochastic kernel; resetting/reusing seeds ad hoc is not this assumption.

This identity explains why an initial-query counterfactual cannot establish an episode rescue: the intervention changes later states/actions and hence later terms. It also shows why regret relative to a candidate-wise maximum is not automatically additive episode loss. The reference V^π and occupancy under μ matter. We do not estimate this whole identity from the 32 initial-context continuations.

## C4 — representation relevance without overclaiming

Value equivalence asks for equality of Bellman operators on specified policies/value functions, not exact image prediction. For this study, a relevant question is whether permitted histories compressed into a latent representation preserve the continuation ordering for the relevant π and budget. That is an empirical/theoretical question beyond a scatter plot of latent distances. Exact fibres, hidden-state uncertainty, action dependence and reachability must be specified. Two approximate latent neighbours with different outcomes do not prove irreducible representation ambiguity. P/E/J interventions separate some prediction/readout effects but do not uniquely identify representation loss or causal necessity of a new encoder.

## C5 — expected distance is not deadline success (standard counterexample)

A directed goal-reaching distance can be useful without being the same object as continuation success under a deadline. Let τ denote the remaining hitting time under a specified policy. Then Q with b actions left is P(τ ≤ b). Ordering E[τ] alone does not order this probability.

For example, configuration A has τ = 20 surely. Configuration B has τ = 5 with probability .9 and τ = 200 with probability .1. Their expected hitting times are 20 and .9 × 5 + .1 × 200 = 24.5. The smaller expected time favors A, but with b = 10 the success probabilities are 0 and .9, favoring B. This is a finite probability example, not a PushT outcome or a novel counterexample.

Ordering all deadline probabilities requires the usual stochastic order: τ_A ≤st τ_B means P(τ_A ≤ b) ≥ P(τ_B ≤ b) for every b. Shaked–Shanthikumar (2007), §1.A.1, printed pp3–4, Eqs(1.A.1)–(1.A.7), defines the order and derives its equivalence to ordering expectations of *all* increasing test functions. Taking only the identity test function supplies the mean order, a weaker condition. The publisher's two-page primary preview and the indicator-to-increasing-function argument were inspected: https://page-one.springer.com/pdf/preview/10.1007/978-0-387-34675-5_1.

This is not a claim that SoRB lacks outcome-distribution information. Its §2.2 connects values to hitting distances, while §3.1 already learns categorical distance probabilities with a final overflow bin. Such a distribution can support a deadline CDF within its represented range if calibrated for the relevant policy. Its remaining policy, goal definition, truncation and graph-induced policy changes still need to match our question. This strengthens the existing-reference requirement; it does not establish a new value-learning idea.

## Provenance and contribution boundary

C1–C3 are independently written specializations of established dynamic programming, rollout, concentration and performance-difference arguments; C4 uses established value-equivalence/state-abstraction distinctions. None is promoted as original. The exact implementation and statistical contract are the current deliverables. A possible substantial contribution is a validated account of **when terminal rankings lose policy-conditioned remaining-task value across repeated replanning, and which legitimate terminal continuation reference corrects that loss at an explicit cost**. It remains a hypothesis until broader matched evidence and the unresolved close-source originality audit are complete.

References and exact inspected locators are in literature/INTEGRATED_CONTINUATION_VERIFICATION.md and the additive entries in literature/MATHEMATICAL_PROVENANCE.md.
