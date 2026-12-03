# Policy-conditioned continuation value: definitions and preparation

The distinction to resolve is simple: a candidate can look closer to the goal after25 actions yet leave the remaining controller less likely to finish. Conversely, a temporary increase in goal distance may be useful. Neither observation establishes that the state is intrinsically unrecoverable. We must specify *who continues, with what observations, time and computation*.

## Objects and information

LetT=200 native actions. At timet, x_t denotes the complete physical simulator configuration, including contact/integrator history needed for reproducible restoration. h_t denotes permitted observations, goal image and executed actions; it contains no privileged physical goal coordinates. The continuation policyπ includes frozen LeWM/NGC, U or G proposals, CEM recurrence, action transformation, horizonH, executed prefixr, history convention and budget schedule. The augmented evaluator statey_t also records remaining action/computation budgets and controller state. History alone is not assumed Markov; the augmented physical/controller state can be used for analysis.

For a fixed candidate prefixa=(u_t,…,u_{t+r−1}), define the native first-hit timeτ_G, with∞ when the task never succeeds. The evaluator quantity is

\[
Q_t^\pi(y_t,a)=\Pr(\tau_G\le T\mid y_t,\text{execute }a\text{ then }\pi).
\]

Success during the prefix is absorbing for this event. The suffix stops on native success or whenTactions are exhausted. Randomness here is the declared continuation search stream (and environment randomness if present). Our fixed simulator uses an exact restored physical state; eight distinct PRNG seeds are a Monte Carlo approximation, not additional source episodes. They are treated as independent randomized streams for statistical calculations, not a proof of independence of a pseudorandom generator. Prefix and search-generation seeds are separate.

The prefix is the part actually executed, not the entire imagined horizon. If two plans have the same first r actions and use the same continuation rule afterward, they have the same Q even if their unexecuted tails have very different predicted terminal costs. At shorter execution prefixes, deduplicate continuation candidates by executed commands, and keep H-step terminal diagnostics separate from r-step continuation diagnostics.

The deployed information counterpart is a conditional average
\[
\bar Q_t^\pi(h_t,a)=\mathbb E[Q_t^\pi(Y_t,a)\mid h_t].
\]
This additionally requires a specified distribution over hidden physical configurations. A value at one privileged simulator snapshot does not identify this conditional average or certify generalization to observations that look similar. No belief estimator is fitted in this cycle.

For a fixed poolCcontaining the deployed prefixa_sel, define
\[
R_C^\pi(y_t,a_{sel})=\max_{a\in C}Q_t^\pi(y_t,a)-Q_t^\pi(y_t,a_{sel})\in[0,1].
\]
This is finite-pool **continuation-value regret**. It is different from: immediate native marginM; predicted/realized latent costP/E; finite-pool terminal physical-cost regretJ(a_sel)−min_CJ; and optimal-control valueV*, which optimizes over all admissible policies. Even a physical-model search optimum is restricted by its search budget, horizon and objective. U and G induce differentQfunctions and must not be pooled.

## C1 — terminal continuation identity (established dynamic programming)

LetI_a indicate success during the prefix, andY' the augmented state after it, including the observed history. LetV^π_{t+r}(Y') be the remaining success probability underπ. Condition first on the prefix outcome:
\[
Q_t^\pi(y,a)=\mathbb E[I_a+(1-I_a)V^\pi_{t+r}(Y')\mid y,a].
\]
The first term is1on paths already successful. On every other path, the conditional probability of later success isV^π; the law of total expectation gives the identity. No distance-to-goal monotonicity is assumed. For deterministic prefix physics this reduces to either1or the value of the reached configuration.

ReplacingV^π by an arbitrary terminal distance does not preserve the identity. Replacing it by an estimated value also needs a decision-relevant error assessment. This is the classical rollout/terminal-value idea, not a new theorem. Exact rollout improvement additionally requires admissibility, an appropriate base action in the feasible choice set and consistent continuation values; a finite CEM pool, noisy estimates and repeated policy changes do not automatically inherit it.

## C2 — finite-pool estimation and regret (standard consequence)

For independently indexed continuation streamsξ_k, defineY_{a,k}=1{success aftera,π,ξ_k} andq̂_a=n⁻¹Σ_kY_{a,k}. Streams may be shared across candidates to create paired differences. Independence is required acrosskfor each candidate, not across candidates for the union bound.

If allM=|C|candidate estimates obey|q̂_a−Q_a|≤ε andâmaximizesq̂, takea*maximizingQ. Insert the two estimates:
\[
Q_{a^*}-Q_{\hat a}
=(Q_{a^*}-\hat q_{a^*})+(\hat q_{a^*}-\hat q_{\hat a})+(\hat q_{\hat a}-Q_{\hat a})
\le\epsilon+0+\epsilon.
\]
The middle term is nonpositive by empirical selection. This is an established2εperturbation argument. For a pool frozen before these continuation streams, Hoeffding plus a union bound gives
\[
\Pr(\max_a|\hat q_a-Q_a|>\epsilon)\le2M e^{-2n\epsilon^2}.
\]
Adaptive CEM used to *generate* a pool does not invalidate conditioning on that frozen pool if the subsequent continuation streams are fresh. Reusing continuation outcomes to change candidates, policies or stopping times invalidates this fixed-pool statement. Shared seeds do not remove selection bias inmaxq̂. Use simultaneous candidate intervals or independent selection/assessment streams.

Given simultaneous intervals[L_a,U_a], the regret of a prespecified selected candidate lies in
\[
[\max(0,\max_a L_a-U_{sel}),\;\max(0,\max_a U_a-L_{sel})].
\]
The selected candidate itself has exact zero pairwise difference; exclude its loose interval from the maximization when tightening the bound. An empirical regret without these qualifications is descriptive, not a certificate.

With0/8successes, the one-sided95% exact binomial upper limit solves(1−p)^8=.05, hencep=1−.05^(1/8)≈.312. Thus0/8does not establish systematic unreachability. Conversely8/8does not establish certain recovery. Eight seeds provide cost/variance information only. To boundpbelow.1after zero successes requires at least29independent seeds at a fixed single configuration; multiple comparisons require a stricter level. No observed zero-success case is declared physically impossible.

## C3 — repeated decision consequences (established telescoping identity)

Fix a referenceπand a common decision schedule, or augment time/state so variable-duration action prefixes are explicit. Let decision times beτ_0,…,τ_K=T, padding successful trajectories with an absorbing success state. LetV^π_τ be the reference's success probability and letQ^π_τ(y,a)=E[V^π_{τ'}(Y')|y,a] for the next decision time, with the success flag included inY'. For another controllerμ,
\[
V^\mu_0(y_0)-V^\pi_0(y_0)
=\mathbb E_\mu\sum_{k=0}^{K-1}[Q^\pi_{\tau_k}(Y_k,A_k)-V^\pi_{\tau_k}(Y_k)].
\]
To see this, telescopeΣ[V^π_{τ_{k+1}}(Y_{k+1})−V^π_{τ_k}(Y_k)]. Its endpoints are the final success indicator minusV^π_0. Conditional expectation of each next-state value isQ^π, yielding the displayed equality. FiniteTand bounded values justify the expectations. A policy's internal randomness must either be augmented into the state or modelled as a consistent stochastic kernel; resetting/reusing seeds ad hoc is not this assumption.

This identity explains why an initial-query counterfactual cannot establish an episode rescue: the intervention changes later states/actions and hence later terms. It also shows why regret relative to a candidate-wise maximum is not automatically additive episode loss. The referenceV^πand occupancy underμmatter. We do not estimate this whole identity from the32initial-context continuations.

## C4 — representation relevance without overclaiming

Value equivalence asks for equality of Bellman operators on specified policies/value functions, not exact image prediction. For this study, a relevant question is whether permitted histories compressed into a latent representation preserve the continuation ordering for the relevantπand budget. That is an empirical/theoretical question beyond a scatter plot of latent distances. Exact fibres, hidden-state uncertainty, action dependence and reachability must be specified. Two approximate latent neighbours with different outcomes do not prove irreducible representation ambiguity. P/E/Jinterventions separate some prediction/readout effects but do not uniquely identify representation loss or causal necessity of a new encoder.

## Provenance and contribution boundary

C1–C3are independently written specializations of established dynamic programming, rollout, concentration and performance-difference arguments; C4uses established value-equivalence/state-abstraction distinctions. None is promoted as original. The exact implementation and statistical contract are the current deliverables. A possible substantial contribution is a validated account of **when terminal rankings lose policy-conditioned remaining-task value across repeated replanning, and which legitimate terminal continuation reference corrects that loss at an explicit cost**. It remains a hypothesis until broader matched evidence and the unresolved close-source originality audit are complete.

References and exact inspected locators are in literature/INTEGRATED_CONTINUATION_VERIFICATION.md and the additive entries in literature/MATHEMATICAL_PROVENANCE.md.
