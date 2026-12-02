# Absolute performance versus relative control regret

**R2B · established mathematics and educational examples · 2026-12-01.** No new theorem, algorithm or novelty claim. The information contract is inherited from [S1](../../research/REVISED_OPEN_QUESTIONS.md); the cited comparison results have their own contracts.

The conceptual gap is the reference point. An absolute certificate says a controller's cost is small enough for a specification. A relative certificate says how much worse it is than a specified comparator on the **same plant and task**. A satisfactory absolute bound can coexist with a large optimality gap.

## 1. Define the comparison before optimizing it

Let $\theta=(A,B)$ be a fixed unknown plant and $\Theta_D$ a nonempty compatible set. It might be $\Sigma_D$ from an unrestricted exact-data theorem, or $\Theta_0\cap\Sigma_D$ with a separately justified compact prior. These are different information contracts. Let $\mathcal K$ be a prescribed controller class, and let $\mathcal F_\theta\subseteq\mathcal K$ contain gains that satisfy the specified deployment constraints on plant $\theta$. Define $\mathcal F_D=\bigcap_{\theta\in\Theta_D}\mathcal F_\theta$ and assume it is nonempty for the formulas below.

Use one specified horizon, initial distribution, disturbance law and cost throughout. For S1,

$$J_\theta(K)=\mathbb E\left[\sum_{t=0}^{H-1}(x_t^TQx_t+u_t^TRu_t)+x_H^TQ_fx_H\right],\qquad
J_\theta^*=\inf_{K'\in\mathcal F_\theta}J_\theta(K').$$

The comparator is plant-specific, causal state feedback in the same class, and feasible for that plant. It need not be robustly feasible for every other compatible plant. Write

$$A_D(K)=\sup_{\theta\in\Theta_D}J_\theta(K),\qquad
R_D(K)=\sup_{\theta\in\Theta_D}\big[J_\theta(K)-J_\theta^*\big].$$

Here “relative regret” means **additive excess cost**, not a ratio and not online cumulative learning regret. Define a ratio separately if desired: $J_\theta(K)/J_\theta^*-1$, requiring a positive denominator. Do not transfer a multiplicative guarantee without accounting for its normalization.

- A common satisfactory controller is any $K\in\mathcal F_D$ with $A_D(K)<\gamma$.
- Minimax absolute control solves $\inf_{K\in\mathcal F_D}A_D(K)$.
- Minimax excess-cost control solves $\inf_{K\in\mathcal F_D}R_D(K)$.
- A common $\varepsilon$-acceptable controller satisfies $K\in\bigcap_\theta\{K\in\mathcal F_\theta:J_\theta(K)-J_\theta^*\le\varepsilon\}$.

The last intersection can be empty even when there is a robust stabilizer or satisfactory absolute controller. Existence, optimization and certification of a given gain are different questions. None of these expressions defines an acquisition policy or guarantees that more safe data can make the intersection nonempty.

## 2. Elementary upper-cost/lower-optimum certificate

Suppose that for each compatible plant we have valid bounds

$$J_\theta(K)\le U_\theta(K),\qquad \ell_\theta\le J_\theta^*.$$

The second inequality reverses under multiplication by $-1$: $-J_\theta^*\le-\ell_\theta$. Adding it to the first inequality gives

$$J_\theta(K)-J_\theta^*\le U_\theta(K)-\ell_\theta.$$

Taking suprema over the **same** plant index preserves the inequality:

$$R_D(K)\le\sup_{\theta\in\Theta_D}[U_\theta(K)-\ell_\theta]
\le\sup_{\theta\in\Theta_D}U_\theta(K)-\inf_{\theta\in\Theta_D}\ell_\theta.\tag{1}$$

The last step uses $U_\theta\le\sup U$ and $-\ell_\theta\le-\inf\ell$ pointwise. It can be very loose because the largest upper cost and smallest lower optimum may occur on different plants. A certified upper bound on the supremum in (1), at most $\varepsilon$, suffices; computing that supremum can itself be a nonconvex robust optimization problem.

If only nonnegativity of cost is known, $\ell_\theta=0$ is valid. Then an upper bound $\gamma$ implies excess cost at most $\gamma$, but usually says nothing about a much smaller target $\varepsilon$. Thus “upper cost alone is insufficient” means insufficient for the requested near-optimality tolerance; it does not deny this elementary coarse bound.

A feasible baseline controller gives $J_\theta^*\le J_\theta(K_b)$, an **upper** bound on the optimum. Subtracting its cost yields a lower bound on the optimality gap, not the upper bound required in (1). This is a common direction-of-inequality error.

One valid lower bound is the optimal value of a relaxation with the same plant, horizon, noise model and cost: unconstrained causal finite-horizon LQR allows more policies than constrained static state feedback, so its optimum is no larger. Computing it plant by plant does not automatically solve the uniform maximization over $\Theta_D$. An infinite-horizon $H_2$ value cannot replace a finite-horizon constrained optimum without a proved comparison. For ratio guarantees with $\ell_\theta>0$, one may separately use $J_\theta/J_\theta^*-1\le U_\theta/\ell_\theta-1$.

## 3. Stable and absolutely satisfactory can still be far from optimal

On the known scalar plant $a=0.9,b=1$, take $Q=R=x_0=1$ and infinite deterministic horizon. Gain $K=0$ is stable and costs $100/19\approx5.26316$, so it meets absolute threshold $6$. The positive Riccati solution is

$$S_* = \frac{0.81+\sqrt{0.81^2+4}}2\approx1.48390,\qquad
K_*=-\frac{0.9S_*}{1+S_*}.$$

Its optimum at $x_0=1$ is $S_*$. Hence the zero-gain excess is about $3.77926$, much larger than $\varepsilon=0.1$. The issue persists with perfect identification; it is not created by a poor estimator. The [exact-data examples](SATISFACTORY_CONTROL.md) separately show rank-deficient satisfactory control and stabilization that fails a tighter absolute threshold.

## 4. A complete finite-horizon example with different minimizers

This compact prior is **educational**, not a claimed physical application or the unrestricted affine $\Sigma_D$ of Theorem 7.14. It isolates S1's finite-horizon, expected-cost comparison without implementing acquisition.

Let $a\in\{0,1\}$, $b=1$, $H=1$, $x_0=1$, $Q=R=Q_f=1$. Future $w$ is uniform on $[-0.1,0.1]$, so $\mathbb E[w]=0$ and $v=\mathbb E[w^2]=1/300$. Choose the gain class $k\in[-1,0]$, state constraint $X=[-2,2]$ and input constraint $U=[-1,0]$. For the entire prior and gain class, $u_0=k\in U$ and $x_1=a+k+w\in[-1.1,1.1]\subset X$. Thus all gains are feasible for both plants through this horizon. The gain $-1/2$ is also a common Schur stabilizer, with closed-loop multipliers $\pm1/2$.

Expand the cost using the zero mean of $w$:

$$J_a(k)=1+k^2+\mathbb E[(a+k+w)^2]=1+k^2+(a+k)^2+v.$$

Completing the square,

$$k^2+(a+k)^2=2(k+a/2)^2+a^2/2.$$

The plant-specific optimum is $k_a^*=-a/2\in[-1,0]$, with $J_a^*=1+a^2/2+v$. Therefore

$$J_a(k)-J_a^*=2(k+a/2)^2.$$

For absolute cost, compare $2k^2$ with $k^2+(1+k)^2$. They cross at $k=-1/2$. On $[-1,-1/2]$ the first dominates and decreases toward that point; on $[-1/2,0]$ the second dominates and is minimized at that point. Thus $k_{\rm abs}=-1/2$ minimizes the worst absolute cost.

For excess cost, the two terms are $2k^2$ and $2(k+1/2)^2$. Their crossing at $k=-1/4$ equalizes the two extremes and minimizes their maximum. Thus $k_{\rm reg}=-1/4$ is different.

| Gain | Worst absolute cost | Worst additive excess | Absolute $\gamma=1.55$ | Excess $\varepsilon=0.15$ |
|---|---:|---:|---|---|
| $k_{\rm abs}=-1/2$ | $1.5+v=1.503333\ldots$ | $1/2$ | Pass | Fail |
| $k_{\rm reg}=-1/4$ | $1.625+v=1.628333\ldots$ | $1/8$ | Fail | Pass |

For $k_{\rm reg}$, even exact individual costs produce the loose decoupled bound

$$\sup_a J_a(k_{\rm reg})-\inf_a J_a^*=(1.625+v)-(1+v)=0.625,$$

while the actual worst matched-plant excess is $0.125$. The additional $0.5$ comes entirely from decoupling the comparator from the plant. All statements hold on the complete two-element prior by algebra; they are not conclusions from sampling a continuous uncertainty set. No novelty is asserted for this example.

## 5. Existing relative-performance results: what they actually certify

The [targeted register](../../literature/R2B_TARGETED_REVIEW.md) records exact versions, reading depth and publication metadata. Three results rule out a broad claim that robust relative-performance certification is absent.

### 5.1 Robust LQR with identified-model error bounds

[Dean et al., 1710.01688v3](https://arxiv.org/abs/1710.01688v3), Theorem 4.1, analyzes a robust system-level synthesis (SLS) controller based on spectral bounds $\|\widehat A-A\|\le\epsilon_A$, $\|\widehat B-B\|\le\epsilon_B$. Write

$$\zeta=(\epsilon_A+\epsilon_B\|K_*\|)\|(zI-A-BK_*)^{-1}\|_{H_\infty}.$$

For $\zeta\le1/5$ and the theorem's robust synthesis, it supplies a relative performance bound of $5\zeta$ for the performance quantity denoted $J$ in that proof. This compares against the **true-plant optimal LQR**, not a nominal-plant optimum. It is therefore a particularly strong comparator to any claimed need for a new relative guarantee.

**Normalization audit:** v3 Eq.(3.11) defines that $J$ as an **unsquared** $H_2$ norm. The quadratic average cost in Eq.(3.9) is proportional to $J^2$. Consequently, from $J/J_*\le1+5\zeta$, the corresponding quadratic-cost ratio is at most

$$(1+5\zeta)^2-1=10\zeta+25\zeta^2.$$

We do not copy $5\zeta$ unchanged into S1's quadratic cost. The proof's Lemma 4.2 uses $\gamma_0=\sqrt2\zeta/(1-\zeta)$; a later displayed line has an inconsistent $1+\zeta$ denominator, whereas the ensuing simplification uses $1-\zeta$. This local transcription issue does not create a research gap; use the declared lemma and check the algebra.

The result assumes the stated uncertainty accuracy and stability/sensitivity conditions. Its bound contains unknown $K_*$ and true closed-loop sensitivity, so obtaining a **computable uniform posterior certificate** requires valid bounds on those quantities over the compatible class. It does not directly provide S1's finite-horizon constrained comparison, bounded-support robust safety, or a safe stopping/acquisition guarantee. The robust SLS construction and standard structured identification remain essential comparators.

### 5.2 Robust regret relative to a nominal clairvoyant controller

[Liu–Seiler, 2307.14297v5](https://arxiv.org/abs/2307.14297v5), Definition 2 and Theorems 3–4, treats an LTI uncertainty interconnection with norm-bounded stable dynamic uncertainty. Its comparator $K_o$ is noncausal and optimal on the **nominal plant**. The mixed guarantee is

$$J(K,d,\Delta)<\gamma_d^2\|d\|_2^2+\gamma_J^2J(K_o,d,0)
\quad\forall d\in\ell_2\setminus\{0\},\ \forall\Delta\text{ admissible}.$$

Theorem 3 uses a stable invertible spectral factor of the right-hand quadratic disturbance form to reduce the fixed-controller guarantee to robust $H_\infty$ performance. Theorem 4 supplies a robust-analysis characterization; the paper's synthesis uses nonconvex $D$–$K$ iteration, so it is not a global minimax synthesis guarantee. The spectral-factor/bounded-real machinery is prior art; its full control-theoretic foundation is imported here.

Because the benchmark is nominal, it is not the same as subtracting each compatible plant's own constrained causal optimum. The future disturbance is adversarial energy-bounded, not S1's expected bounded-support deployment noise. No single-trajectory data-confidence or safe stopping theorem is supplied by this reduction.

### 5.3 Plant-specific clairvoyant comparison under uncertain dynamics

[Martin et al., 2304.14835v3](https://arxiv.org/abs/2304.14835v3), Proposition 1 and Theorem 1, is closer in two important respects: the comparator depends on the true parameter trajectory, and constraints are explicitly considered. The system is finite-horizon linear with uncertain (possibly time-varying) parameter trajectory $\theta$ drawn from a distribution. Policy variables describe causal linear disturbance feedback; the assumptions permit observing/reconstructing the past disturbances, including a full-column-rank disturbance channel.

Its benchmark knows both $\theta$ and the entire future disturbance. With lifted responses $F_\theta,G_\theta$, the unconstrained clairvoyant input map is

$$\Psi_u(\theta)=-(R+F_\theta^TQF_\theta)^{-1}F_\theta^TQG_\theta.$$

For a policy response $V=[Q^{1/2}\Phi_x;R^{1/2}\Phi_u]$ and oracle response $V_o$, a worst-energy regret bound on a specified plant has the exact Schur representation

$$\begin{bmatrix}I&V\\V^T&\gamma I+V_o^TV_o\end{bmatrix}\succeq0
\quad\Longleftrightarrow\quad V^TV-V_o^TV_o\preceq\gamma I.$$

Proposition 1 combines these constraints for a finite set of **sampled parameter scenarios** and robust disturbance constraints, producing an SDP. Theorem 1 gives a scenario guarantee: with confidence at least $1-\beta$ over iid parameter scenarios, the probability over a new $\theta$ of satisfying the joint regret/safety specification is at least $1-\epsilon$. Its sample condition is the usual binomial tail through decision dimension minus one, with a uniquely selected optimizer (or fixed tie-break). That is not a uniform guarantee for every $\theta$, nor a trajectory-based confidence sequence for one fixed unknown plant. The scenario theorem is an imported dependency.

A clairvoyant unconstrained oracle is at least as strong as the constrained causal comparator **when the physical task and admissible information are otherwise matched**, so bounding regret to that oracle can imply a bound to the weaker comparator. Here the scenario quantifier, data access, feedback information and disturbance objective are different. These differences must be resolved before applying the theorem, but they do not prove a novel gap. In particular, the mere presence of both uncertainty and constraints is already addressed.

## 6. Assessment under S1

No reviewed theorem was verified to give the **entire** S1 contract: one fixed unknown plant, reset-free bounded-support observations, hard trajectory constraints, finite-horizon expected deployment cost, plant-wise feasible static-gain comparator, uniform validity at stopping and nontrivial acquisition cost/termination. This is a scoped reading conclusion, not a proof that no such theorem exists.

More importantly, a missing theorem matching every clause is not evidence that this combination is consequential or mathematically novel. For a fixed confidence/compatible set and gain, (1), standard LQR relaxations and robust feasibility analysis already provide a direct sufficient route. If that route is adequate for the application, inventing a new certificate is unnecessary. If it is conservative, the relevant issue must be measured against a justified requirement and compared with robust SLS, scenario regret, parameter-dependent storage and classical constrained optimization before being called a research opportunity.

**R2B decision:** promote no original question. Stop extending the foundational sequence automatically. Take the exact comparator, physical requirement and existing-method adequacy test to a focused supervisor discussion. The [brief](../../research/SUPERVISOR_DISCUSSION_BRIEF.md) proposes a bounded analytical comparison for review, not an authorized algorithm or experiment.
