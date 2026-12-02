# R3A: data informativity for near-optimal control

**2026-12-01 · One bounded exploratory investigation.** Starting point: accepted R2B `ada7719325f573ee08e92eaab18d9aa08065e1dd`. The previous foundations remain unchanged. This phase investigates a mathematical object; it does not assert a novel method or theorem.

## The exact question selected after initial analysis

**When do exact passive data identifying a stable drift, but leaving a bounded actuator unknown, make zero feedback minimax for plant-specific additive LQR regret?**

This is one quantitative question. We solve isotropic and fully actuated special cases, develop a weak-actuation result and then isolate the two-state, one-actuator finite-radius conjecture (C*) below. We distinguish no actuator prior from a known actuator bound. The general exact-data reduction below explains why this is an informative first case. It is not a continuation of the full constrained, noisy, reset-free S1 acquisition problem.

## General object and notation

The plant is fixed, real, discrete-time and fully observed:

$$x_{t+1}=Ax_t+Bu_t,\qquad A\in\mathbb R^{n\times n},\ B\in\mathbb R^{n\times m}.$$

Historical data $D=(X_-,U_-,X_+)$ comprise exact, correctly paired transitions, possibly from multiple initial conditions or experimental intervals. Let $Z_D=[X_-;U_-]\in\mathbb R^{(n+m)\times T}$ and

$$\Sigma_D=\{(A,B):[A\ B]Z_D=X_+\}\ne\varnothing.$$

There is no historical or deployment process noise, no output estimation, no statistical confidence set and no acquisition rule. Uncertainty is lack of identification, not a random prior over plants. When independently supplied structural information is used, write $\Sigma_D^{\rm prior}=\Sigma_D\cap\Theta_0$ explicitly; the unrestricted-class theorems need not transfer.

A controller is a deterministic, fixed, linear state-feedback gain $K\in\mathbb R^{m\times n}$, with **sign convention $u=Kx$**. Robust feasibility means $A+BK$ is Schur for every plant in the selected compatible class. There are no additional state/input constraints in this first contract. This does not establish safety for a constrained application.

Take fixed $Q\succ0$, $R\succ0$ and initial second moment $M_0=\mathbb E[x_0x_0^T]\succ0$. Only the initial state is random; all plants are fixed. It need not have zero mean. Define

$$J_\theta(K)=\mathbb E\sum_{t=0}^{\infty}x_t^T(Q+K^TRK)x_t
=\operatorname{tr}(P_{\theta,K}M_0),$$

where $P_{\theta,K}-F_{\theta,K}^TP_{\theta,K}F_{\theta,K}=Q+K^TRK$ for Schur $F_{\theta,K}=A+BK$. Positive-definite weights and initial second moment ensure that no state direction is ignored. The comparator is

$$J_\theta^*=\min_{K:\rho(A+BK)<1}J_\theta(K)=\operatorname{tr}(P_\theta^*M_0),$$

the same-task **true-plant** infinite-horizon LQR optimum. Classical LQR makes this static gain also optimal among admissible causal controls for the known plant. It is not a nominal-plant or future-disturbance-clairvoyant comparator.

For $\mathcal K_D=\{K:\rho(A+BK)<1\ \forall\theta\in\Sigma(D)\}$, define

$$r(D)=\inf_{K\in\mathcal K_D}\sup_{\theta\in\Sigma(D)}
[J_\theta(K)-J_\theta^*].\tag{R}$$

We study nonempty $\mathcal K_D$. Then every compatible plant is stabilizable, its DARE optimum exists and every excess is nonnegative. If $\mathcal K_D=\varnothing$, define the robust decision problem's value as $+\infty$, without manipulating undefined differences of infinite plant costs.

This is a **post-data deployment regret radius**. It is neither cumulative online regret during learning, nor worst absolute cost, nor a norm of parameter uncertainty. No number of future samples, stopping time or experiment-design optimum is claimed.

## Why this first specialization is meaningful

Exact data isolate the consequences of missing excitation from statistical error. Stable passive dynamics describe what can be learned while actuators are idle. An independently known actuator norm bound can encode a calibration or hardware specification; omitting such a bound deliberately reproduces the unrestricted informativity contract. Comparing those two contracts reveals how much a worst-case conclusion depends on allowing arbitrarily strong actuators.

The specialization $A=aI_n$, $|a|<1$, $Q=qI_n$, $R=\rho_u I_m$, $M_0=I_n$, with $q,\rho_u>0$, treats state directions symmetrically so the actuator-rank effect can be solved analytically. It is an idealized theoretical case, not a validated industrial model or a benchmark altered to benefit a method. The positive constants are held fixed in each problem.

Use exact passive transitions

$$X_-=I_n,\quad U_-=0_{m\times n},\quad X_+=aI_n.$$

For $n>1$, these columns are **separate one-step records starting from the coordinate states**, not a fictitious single passive trajectory spanning all directions. They identify $A=aI_n$ and leave $B$ entirely unknown. A single passive trajectory of an isotropic system generally cannot supply this state rank.

The two classes are

$$\Sigma_\infty(D)=\{(aI_n,B):B\in\mathbb R^{n\times m}\},\qquad
\Sigma_\beta(D)=\{(aI_n,B):\|B\|_2\le\beta\},\quad\beta\ge0.$$

The bound $\beta$ is side information, not something inferred from zero-input data. Both classes admit $K=0$. For finite positive $\beta$, the complete robust gain set is $|a|+\beta\|K\|_2<1$; for the unrestricted class it is just $\{0\}$. The derivations prove these statements rather than assume an artificially small controller class.

## Existence and attainment

For the general unrestricted exact-data class, common stabilization fixes each gain's closed-loop matrix. Positive-definite $Q,R,M_0$ then imply coercive cost and divergence at a stability boundary, so the controller infimum in (R) is attained; the proof is in [DERIVATIONS](../mathematics/R3A/DERIVATIONS.md). The most favorable compatible plant's optimum may have only an infimum. We distinguish this from attainment of the controller decision.

For the solved finite-$\beta$ isotropic family, compactness of the plant ball and the explicit formula give an attained worst plant and unique minimax gain $K=0$. In the unrestricted family with $a\ne0$, the worst regret is a supremum approached by increasing actuator strength; no finite plant achieves it. No artificial compactification is used to hide this distinction.

## Generalization and the one precise unresolved target

For the general stable-drift specialization use $X_-=I_n,U_-=0,X_+=A$, again separate one-step records, and $\Sigma_\beta=\{(A,B):\|B\|_2\le\beta\}$. Hold $A,Q,M_0,\rho_u,\beta$ fixed within each problem. Zero feedback is always robustly feasible. We prove its global minimax optimality for $m\ge n$, for sufficiently small $\beta$ at any actuator dimension, and for a planar rotation/contraction with one actuator. These are mathematical study results with locally developed proofs, not novelty-certified contributions.

The sole recommended unresolved statement is:

> **C*.** Let $A\in\mathbb R^{2\times2}$ be any Schur matrix, $Q=M_0=I_2$, $R=1$ and $\beta>0$. With the entire actuator ball $b\in\mathbb R^2,\|b\|_2\le\beta$ and all common stabilizing static row gains $k$, is
> $r_\beta=\operatorname{tr}(P_0)-\min_{\|b\|\le\beta}\operatorname{tr}(P_b^*)$,
> attained by $k=0$?

This is a conjecture, not a result inferred from a grid. A single rigorously certified counterexample refutes it. We do not conjecture uniqueness in the unresolved case. The two-state single-actuator setting is the smallest underactuated system and isolates a genuine proof obstacle: the best actuator direction for the known-plant comparator need not align with the adverse direction for a chosen controller. It does not impose a smaller-than-standard gain class or tune an experimental benchmark.

For a fixed compact actuator ball, robustly stable gains have a uniform stability margin and finite continuous plant-wise cost. A minimizing sequence with bounded worst regret has bounded gains by the $B=0$ lower bound. For each fixed plant its achieved cost is bounded by the regret bound plus the bounded oracle cost. The D2 finite-sum argument makes the limiting gain stable for each plant; compactness then gives a uniform margin. Lower semicontinuity of the supremum proves controller attainment. Known-plant Riccati continuity on the compact ball gives attainment of the optimistic comparator and of the worst plant for each feasible gain. These facts do not solve (C*).

## Scientific significance and boundaries

Passive records can identify free evolution while leaving actuator direction unknown, for example before actuator calibration in an otherwise stable two-mode physical process. The present result would quantify the performance price of that missing information. No particular industrial system or deployed constraint guarantee has been validated here. A norm bound is a physical prior that must be justified externally; it is not learned from passive data.

The analysis distinguishes absolute robust performance (zero feedback already minimizes it because $B=0$ is allowed) from regret against each plant's own optimum. Establishing whether these two design decisions coincide at finite uncertainty is the scientific issue. It remains meaningful even if a new algorithm is never required.

The [derivations](../mathematics/R3A/DERIVATIONS.md), [failed attempts](../mathematics/R3A/COUNTEREXAMPLES.md) and [novelty audit](../literature/R3A_NOVELTY_AUDIT.md) delimit what has been proved locally, what follows from prior theory, and what remains open. The [linear representation connection](../mathematics/R3A/LINEAR_REPRESENTATIONS.md) is a conditional future interpretation, not a second research target or an architecture proposal.

## Review decision

Recommend scientific review of the proof package and (C*) as one continuation target within data informativity for near-optimal control. A failed conjecture calls for understanding its mechanism and refining the condition within this question. Immediate novelty, a new algorithm and industrial deployment are not prerequisites for mathematical exploration. This bounded R3A phase nevertheless ends at delivery: further execution requires a subsequent authorization. See the [review](R3A_REVIEW.md) and [discussion guide](R3A_DISCUSSION_GUIDE.md).
