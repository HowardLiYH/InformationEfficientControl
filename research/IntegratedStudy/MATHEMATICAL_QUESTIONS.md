# Decision-level mathematics for the integrated study

The following elementary identities/bounds are **established mathematics or independently written specializations**, not proposed original theorems. Their purpose is to make the experiment's estimands precise. Novelty and applicability are separate questions; see the provenance register and primary-source comparison.

## 1. A prefix is evaluated by what happens after it

Let `h` be a full observable history with goal, time remaining and controller memory. An evaluator can additionally restore a physical state `x` compatible with it. Let `a` denote an executed action prefix of fixed length `r`, not the whole imagined plan. For a fixed continuation policy `π`, define two distinct quantities:

\[
Q^{\pi}_{t,\mathrm{fail}}(x,h,a)
=\Pr[\text{no native success by action }200\mid x,h,\text{execute }a,\text{then }\pi],
\]
\[
Q^{\pi}_{t,\mathrm{margin}}(x,h,a)
=\mathbb E[M_{\mathrm{terminal}}\mid x,h,\text{execute }a,\text{then }\pi].
\]

Here `M` is the existing native physical margin, `π` includes replanning randomness/history, and the remaining time is reduced by the actual prefix length. They are separate objectives. Do not blend them with an invented penalty or call either optimal-control regret. Deterministic simulation still has randomized planner continuations. Report U and G continuation estimates separately; taking their per-candidate minimum creates an additional privileged policy-choice oracle.

For a finite candidate-prefix set `C`, compare deployed score selection `a_q` with `min_C Q^π`. A positive gap measures lost *reference-policy recoverability in this pool*. The fixed policy, pool and available simulator information are part of the estimand. Local superiority under a reference continuation is not a proof that repeatedly deploying the resulting selector improves its own closed loop.

**Research question Q1:** Which short-horizon score errors change the ordering of prefixes by these continuation outcomes, and how much of actual episode failure is recoverable by correcting that ordering? A uniform offset of a score is irrelevant to ranking. Small terminal margin alone need not mean low failure probability. This is why the plan compares P/E/J/Q rather than only fitting another residual head.

## 2. Availability and selection remain different

For nested finite inspected sets `C⊆U` and a chosen candidate `a_q∈C`, with any common scalar physical objective `J`,

\[
J(a_q)-\min_{a\in U}J(a)
=\underbrace{J(a_q)-\min_{a\in C}J(a)}_{\text{selection loss within }C}
+\underbrace{\min_{a\in C}J(a)-\min_{a\in U}J(a)}_{\text{availability loss relative to }U}.
\]

Add and subtract `min_C J`; nesting makes both terms nonnegative. `U` is an explicitly inspected union, not the admissible action space. This reuses LGP5-M2. If a denser nested set changes the retained plan from `(q,J)=(1,0)` to `(0,1)`, predicted cost improves while physical cost deteriorates. The example is elementary surrogate mismatch, not a novel impossibility result.

**Q2:** Do U/G complementarity and greater search depth improve the continuation-aware available minimum, or only the immediate terminal minimum? Compare matched-context sets before interpreting policy-dependent visitation. Failure to find a good candidate in a small inspected subset gives only a lower bound on candidate availability, not an upper bound on the value of additional search.

## 3. A deterministic decision bound, and why empirical coverage is harder

Suppose `a_q` is a `δ`-approximate minimizer of a real-valued surrogate `q` over a finite set `C`. Suppose for **all ordered candidate pairs**,

\[
\left|[Q(a)-Q(b)]-[q(a)-q(b)]\right|\le\epsilon.
\]

Let `a_*∈argmin_C Q`. Substitute this pair into the assumed bound:

\[
Q(a_q)-Q(a_*)\le q(a_q)-q(a_*)+\epsilon
\le\delta+\epsilon.
\]

The second inequality is the approximate-minimizer definition. If only pointwise errors `|Q(a)-q(a)|≤η` are known, the triangle inequality gives `ε≤2η`. This is the standard finite-set perturbation argument underlying earlier decision-gap bounds, not a new certificate. It is unaffected by a common additive score offset. Raw NGC units and failure probabilities do **not** satisfy this assumption automatically; choosing an arbitrary scale to make a bound look small is invalid.

The deterministic statement applies to any realized set, including an adaptively generated one, **if** the uniform bound holds on that set. Obtaining a probability guarantee is the difficult part: offline marginal errors, dependent CEM candidates, repeated replans, and choosing among many candidates do not imply simultaneous selected-plan coverage. A maximum error measured on replayed candidates is descriptive and can be optimistic after selecting the best continuation estimate.

**Q3:** Can meaningful decision bounds be obtained under an explicit query-distribution/coverage model, while separating uncertainty about physical continuation from surrogate error? Investigate existing adaptive-data, approximate-value-equivalence and robust-control results first. No conformal or population certificate is claimed by this plan; no new calibration model is authorized.

## 4. From individual decisions to the closed loop

Treat complete histories, time and controller memory as the state of a finite-horizon decision process. Let the episode have `K` prefix decisions, padding early success with absorbing zero-cost steps. Let `c_k` be a specified stage cost and let both policies share terminal cost `g`. For a reference policy `π`,

\[
Q_k^\pi(h,a)=\mathbb E[c_k+V_{k+1}^\pi(H_{k+1})\mid h,a],\qquad
V_k^\pi(h)=\mathbb E_{a\sim\pi}[Q_k^\pi(h,a)],\quad V_K^\pi=g.
\]

For another policy `ρ`, expand the expected sum of reference advantages along **ρ's** visited histories:

\[
\mathbb E_\rho\sum_{k=0}^{K-1}[Q_k^\pi(H_k,A_k)-V_k^\pi(H_k)]
=\mathbb E_\rho\sum_{k=0}^{K-1}[c_k+V_{k+1}^\pi(H_{k+1})-V_k^\pi(H_k)].
\]

This is conditional expectation and its tower property. The value terms telescope, leaving

\[
J(\rho)-J(\pi)
=\mathbb E_\rho\sum_{k=0}^{K-1}[Q_k^\pi(H_k,A_k)-V_k^\pi(H_k)],
\]

for the same initial distribution. One can set stage costs to zero and terminal cost to the native failure indicator, with an absorbing success flag. A separate identity uses terminal margin; do not swap their meanings. Full histories avoid an unjustified Markov assumption on the learned latent state. If a physical-state-conditioned reference is used, include that state in the evaluator process and preserve the deployment information restriction separately.

This is the established finite-horizon performance-difference identity. It explains why initial-context tables alone do not establish closed-loop improvement: the expectation is over the new policy's visitation. Differences can have either sign. A worst-case sum of per-decision bounds requires bounds valid on all relevant visited histories, which our pilots do not supply.

## 5. Horizon, terminal values and representation

Classical dynamic programming substitutes a correct continuation value for a long rollout; classical MPC adds terminal conditions to support stability. Neither implies that a longer horizon with a fixed sample budget improves native PushT success. Longer action vectors reduce search concentration, predictions can compound error, and a graph metric may misrepresent contact-dependent cost-to-go. Source offset100 does not imply an optimal trajectory takes100 actions.

**Q4 (principal mathematical question):** Under explicitly stated model, continuation-value and candidate-support errors, when does a short-horizon selector preserve the ordering relevant to remaining-task success, and when can longer lookahead change that ordering beneficially at a fixed computational cost? Begin with finite deterministic systems or linear projected dynamics and a specified terminal cost. Compare existing Bellman-error/performance-loss theorems before deriving extensions. A bound that merely sums worst-case Lipschitz errors and is vacuous on measured gaps is not a useful contribution.

**Q5 (conditional representation question):** For a representation `φ(h,g,t)`, do histories with the same representation admit a common near-optimal action for the continuation objective and constraints? For a finite history family, a deterministic representation-based policy can choose an `ε`-acceptable action at every history exactly when the acceptable-action sets have a nonempty intersection within each representation fibre. Necessity follows because the policy chooses the same action on a fibre; sufficiency follows by choosing one element of each intersection. This is a standard set-theoretic specialization of policy-preserving abstraction, not new latent-learning theory. Measurable selection in continuous spaces requires additional assumptions.

The condition does not imply a Markov latent dynamics model, uncertainty preservation or constraint preservation. Those need separate transition/observation/feasibility conditions. Approximate aliases, reference-policy values and finite probes cannot establish the exact condition for optimal physical control. Existing linear invariance/sufficiency results remain special cases; no nonlinear encoder guarantee follows.

## Originality/correctness decision

All displayed results above are established or standard consequences with independent elementary proofs. Q1–Q5 are unresolved investigations. The potentially substantial contribution would be a useful characterization or validated intervention for continuation-relevant decision reliability under adaptive, repeated planning queries, after excluding equivalent prior results. Merely naming this problem, applying a performance-difference lemma, or showing a local ordering reversal is not novel.
