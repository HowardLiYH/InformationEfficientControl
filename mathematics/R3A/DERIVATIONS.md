# R3A derivations: what non-identification costs in control

**Status:** established consequences, solved special cases, locally developed proof arguments and one unresolved conjecture; no verified novelty claim. D9–D12 are the substantive extension attempted during R3A and require independent scientific scrutiny. Use the [problem contract](../../research/R3A_PROBLEM_FORMULATION.md). All gains use $u=Kx$; transpose/inverse conventions follow R2B. We reuse accepted proofs instead of repeating them.

## D1. General exact-data regret loses no information by separating the plant

Let $\Sigma_D$ be the unrestricted nonempty exact compatible class and assume $\mathcal K_D\ne\varnothing$. [Data Informativity, 1908.00468v3, Theorem16](https://arxiv.org/abs/1908.00468v3), reconstructed in R2A, gives

$$K=U_-G,\quad X_-G=I_n,\qquad A+BK=X_+G=:F_K\quad\forall\theta\in\Sigma_D.$$

The same gain therefore has the same stage matrix $Q_K=Q+K^TRK$, Lyapunov solution $P_K$, and achieved cost $C_D(K)=\operatorname{tr}(P_KM_0)$ on all compatible plants. Define the separate, optimistic known-plant value

$$c_D=\inf_{\theta\in\Sigma_D}J_\theta^*,\qquad
v_D=\inf_{K\in\mathcal K_D}C_D(K).$$

Every known-plant optimum is at least the unavoidable initial penalty $q_0=\operatorname{tr}(QM_0)$ and no larger than any common controller's cost, so $q_0\le c_D\le v_D<\infty$. For each common $K$, take the plant supremum without exchanging optimization orders:

$$\sup_{\theta\in\Sigma_D}[J_\theta(K)-J_\theta^*]
=\sup_\theta[C_D(K)-J_\theta^*]
=C_D(K)-\inf_\theta J_\theta^*.$$

The second term is independent of $K$. Hence

$$\boxed{r(D)=v_D-c_D.}\tag{1}$$

The minimizers of worst absolute cost and worst additive regret coincide in **this** contract. The formula is a direct consequence of the existing common-closed-loop theorem, not a new minimax interchange theorem. Computing $c_D$ for a general matrix family remains a separate plant-dependent optimization; (1) is not a universal efficient algorithm.

R2B's different-minimizer example used a compact physical prior and a finite horizon. There the fixed-gain cost varies between plants; its conclusion does not conflict with (1). A common gain identifies its own closed loop, not necessarily the capabilities of a plant-specific optimal gain.

## D2. Attainment and the zero-radius criterion

The robust gain set can be written as a closed affine constraint plus stability:

$$\mathcal L_D=\{K:\operatorname{im}[I;K]\subseteq\operatorname{im}Z_D\},\quad
\mathcal K_D=\{K\in\mathcal L_D:\rho(\bar A+\bar BK)<1\},$$

where $(\bar A,\bar B)$ is any one compatible pair. The affine condition is linear in $K$: multiply $[I;K]$ by a matrix whose rows span $\ker Z_D^T$. This is the R2A nullspace characterization.

To prove attainment rather than assume it, take a minimizing sequence with $C_D(K_j)\le c$ for some finite $c$. The time-zero input cost implies

$$C_D(K_j)\ge\operatorname{tr}(K_j^TRK_jM_0)
\ge\lambda_{\min}(R)\lambda_{\min}(M_0)\|K_j\|_F^2.$$

Thus $K_j$ is bounded; a subsequence converges to $\bar K\in\mathcal L_D$. Write $F_j=\bar A+\bar BK_j\to\bar F$. For every finite $N$, continuity gives

$$\sum_{t=0}^{N}\operatorname{tr}\big((F_j^t)^TQF_j^tM_0\big)
\longrightarrow\sum_{t=0}^{N}\operatorname{tr}\big((\bar F^t)^TQ\bar F^tM_0\big)\le c.$$

The sum is at least $\lambda_{\min}(Q)\lambda_{\min}(M_0)\sum_{t=0}^N\|\bar F^t\|_F^2$. Boundedness for every $N$ implies $\bar F^t\to0$, hence $\bar F$ is Schur. Including $Q+\bar K^TR\bar K$ in the same finite-sum argument gives lower semicontinuity of total cost and $C_D(\bar K)\le\liminf C_D(K_j)=v_D$. Since $v_D$ is its infimum, equality holds. Thus both $v_D$ and $r(D)$ attain their controller infima. Compactness of the plant class was not needed.

If $r(D)=0$, the attaining gain has nonnegative excess at most zero for each plant. Moreover, $P_K-P_\theta^*\succeq0$ by known-plant LQR optimality. Because $M_0\succ0$,

$$\operatorname{tr}[(P_K-P_\theta^*)M_0]=0\quad\Longrightarrow\quad P_K=P_\theta^*.$$

Indeed $M_0^{1/2}(P_K-P_\theta^*)M_0^{1/2}$ is positive semidefinite with zero trace, so all its eigenvalues vanish. The gain is optimal for every initial state. Conversely such a common optimum gives zero radius. Applying [I20 Theorem26](https://arxiv.org/abs/1908.00468v3), and using $Q\succ0$, yields

$$r(D)=0\quad\Longleftrightarrow\quad
\text{the plant is uniquely identified, or every compatible }A=0.\tag{2}$$

The latter case allows unknown $B$ and $K=0$; all cost beyond the initial penalty can be avoided. This is a corollary of the published exact-optimality characterization plus attainment, not a new identifiability theorem. The full hypotheses matter: compact structured priors, singular $Q$ or singular $M_0$ invalidate the simplified criterion, as the counterexamples show. Identification is sufficient for zero radius, not necessary for arbitrarily small positive radius.

## D3. Separate two sources of certificate conservatism

Suppose an available certificate gives $U_D(K)\ge C_D(K)$ and a constant $\ell_D\le c_D$. Its regret upper bound is $U_D(K)-\ell_D$. Subtract the exact regret of that gain:

$$[U_D(K)-\ell_D]-[C_D(K)-c_D]
=[U_D(K)-C_D(K)]+[c_D-\ell_D].\tag{3}$$

Thus there are an upper-cost error and a lower-optimum error. **There is no loss from decoupling the plant index in this exact unrestricted class**, because the achieved cost is already constant over plants. Using $\ell_D=q_0$ is valid but may be loose; $c_D=q_0$ is not a universal identity. D6 computes the discrepancy exactly in a matrix family.

## D4. Standard performance-difference geometry and incompatible plants

Fix one stabilizable plant and its LQR solution $P_\theta^*,K_\theta^*$. Let $H_\theta=R+B^TP_\theta^*B\succ0$. The known-plant stationarity condition is $H_\theta K_\theta^*=-B^TP_\theta^*A$. Expanding $Q+K^TRK+(A+BK)^TP_\theta^*(A+BK)-P_\theta^*$ around $K_\theta^*$ cancels the linear terms and gives

$$Q+K^TRK+F_{\theta,K}^TP_\theta^*F_{\theta,K}-P_\theta^*
=(K-K_\theta^*)^TH_\theta(K-K_\theta^*).$$

Subtract this from the Lyapunov equation for $P_{\theta,K}$ and iterate the resulting stable equation. With

$$W_{\theta,K}=\sum_{t\ge0}F_{\theta,K}^tM_0(F_{\theta,K}^t)^T\succeq M_0,$$

cyclicity and linearity of trace give

$$J_\theta(K)-J_\theta^*
=\operatorname{tr}\big[W_{\theta,K}(K-K_\theta^*)^TH_\theta(K-K_\theta^*)\big].\tag{4}$$

This is the standard LQR performance-difference identity: [Fazel et al., ICML2018, main Lemma6; supplement Lemmas10/12](https://proceedings.mlr.press/v80/fazel18a.html), and [Mania–Tu–Recht, 1902.07826v2, Lemma3](https://arxiv.org/abs/1902.07826v2). The former uses the opposite feedback sign; the latter states the stationary-noise version. Here the accumulated initial-state second moment replaces stationary covariance, via the displayed Lyapunov/trace derivation. It is not a transfer of noise assumptions.

Equation (4) implies the uniform elementary lower bound

$$J_\theta(K)-J_\theta^*\ge\mu\|K-K_\theta^*\|_F^2,\qquad
\mu=\lambda_{\min}(M_0)\lambda_{\min}(R)>0.$$

For two compatible plants with optimal-gain distance $d=\|K_1^*-K_2^*\|_F$, the triangle inequality shows any gain is at least $d/2$ from one optimum. Therefore

$$r(D)\ge\mu d^2/4.\tag{5}$$

In particular, if $\varepsilon<\mu d^2/4$, the plants' $\varepsilon$-acceptable gain sets cannot share a robustly feasible gain. This is a straightforward consequence of (4) and triangle inequality, not a new lower-bound technique. It gives a sufficient incompatibility test, not an exact characterization of the radius. A converse needs uniform upper control of $\|W_{\theta,K}\|$ and $\|H_\theta\|$ and feasible gains; unweighted gain distance alone is insufficient.

## D5. Solve the selected passive-data family with a finite actuator bound

Take the formulation's $A=aI_n$, $Q=qI_n$, $R=\rho_u I_m$, $M_0=I_n$, $|a|<1$, $q,\rho_u>0$, $\|B\|_2\le\beta$, and $d=\min(n,m)$. Assume first $\beta>0$.

**Step 1: all robustly feasible gains.** If $|a|+\beta\|K\|_2<1$, then $\|aI+BK\|_2<1$ for every admissible $B$, which proves sufficiency. For necessity, take a full singular-value decomposition $K=V\Lambda U^T$, where $U$ is $n\times n$, $V$ is $m\times m$, and $\Lambda$ has $d$ nonnegative singular values $\sigma_i$. Define the adversarial plant

$$B_K=s\beta U_dV_d^T,\qquad s=\begin{cases}\operatorname{sign}(a),&a\ne0,\\1,&a=0.\end{cases}$$

Its norm is $\beta$ and $B_KK=s\beta U_d\operatorname{diag}(\sigma_i)U_d^T$. The eigenvalues of $aI+B_KK$ in these directions have modulus $|a|+\beta\sigma_i$. Thus robust Schur stability requires exactly $|a|+\beta\|K\|_2<1$. No smaller gain class has been imposed.

**Step 2: known-plant comparator.** For a plant with singular values $s_i\ge0$, orthogonal state/input changes preserve isotropic dynamics, costs and $M_0$. The LQR separates into $d$ scalar controlled modes and $n-d$ unactuated modes. Write $p_0=q/(1-a^2)$. A scalar mode of actuator magnitude $s>0$ has Riccati value $p(s)$ solving

$$p(s)=q+\frac{a^2\rho_u p(s)}{\rho_u+s^2p(s)},$$

or

$$s^2p(s)^2+[\rho_u(1-a^2)-q s^2]p(s)-q\rho_u=0.\tag{6}$$

Use its positive root and set $p(0)=p_0$. Its optimal gain is $k^*(s)=-as p(s)/(\rho_u+s^2p(s))$. Greater actuator magnitude cannot increase the optimal cost: reproduce a smaller actuator's state response with proportionally smaller input and no greater input effort. Hence $p(s)\ge p(\beta)$ whenever $s\le\beta$.

Every compatible optimum satisfies

$$J_B^*=\sum_{i=1}^d p(s_i)+(n-d)p_0\ge d p(\beta)+(n-d)p_0=:c_\beta,$$

with equality when all $d$ singular values equal $\beta$ (a scaled partial isometry).

**Step 3: an exact upper bound for zero feedback.** For $K=0$, all closed loops equal $aI$ and $J_B(0)=np_0$. Therefore its worst regret is exactly $np_0-c_\beta=d[p_0-p(\beta)]$.

**Step 4: prove no other gain improves it.** For any robustly feasible $K$, use the plant $B_K$ constructed in Step1. Its known-plant optimum is $c_\beta$, because all $d$ singular values of $B_K$ are $\beta$. The cost of the chosen gain is diagonal in the same state basis:

$$J_{B_K}(K)=\sum_{i=1}^d\frac{q+\rho_u\sigma_i^2}{1-(|a|+\beta\sigma_i)^2}+(n-d)p_0\ge np_0.$$

For any nonzero $\sigma_i$, that term is strictly larger than $p_0$: its numerator increases and its positive denominator does not increase. Thus every nonzero feasible gain has strictly greater worst regret than zero feedback. We have the exact elementary specialization

$$\boxed{r_\beta(D)=d[p_0-p(\beta)],\qquad K_{\rm mm}=0.}\tag{7}$$

The same gain minimizes absolute robust cost, but for a different reason from D1: the ball contains $B=0$, for which any nonzero gain incurs unnecessary input cost. The **fixed-gain** cost need not be plant-independent for other gains in this bounded-prior class. The zero gain is uniquely minimax even at $a=0$; in that case its radius is zero. If $\beta=0$, the plant is fully known with $B=0$ and again $K=0,r=0$; the feasible gain set is then all finite gains.

This derivation uses orthogonal decomposition, scalar DARE and an explicit worst plant. It has no learning algorithm or finite-grid universal-certification step. The novelty audit treats it as a study result/elementary specialization, not a new contribution.

## D6. Remove the actuator bound and quantify the crude certificate's slack

For unrestricted $B$, the only robustly stabilizing gain is zero: any nonzero $K$ is defeated by the same $B_K$ construction with sufficiently large magnitude. Since $p(s)\downarrow q$ as $s\to\infty$,

$$c_\infty=dq+(n-d)p_0,\qquad
\boxed{r_\infty(D)=d\frac{qa^2}{1-a^2}.}\tag{8}$$

For $0<|a|<1$, every finite $s$ has $p(s)>q$ by the first equation in (6). The most favorable comparator value and worst regret are **not attained by a finite plant**, although the minimizing controller is attained. This is why replacing infimum with minimum over the unbounded compatible family would be wrong.

The elementary lower-optimum bound $q_0=nq$ would give regret upper bound $np_0-nq=nqa^2/(1-a^2)$. The exact radius is only $dqa^2/(1-a^2)$. Thus its additive overestimate is $(n-d)qa^2/(1-a^2)$ and, for $a\ne0,d>0$, its ratio to the true radius is $n/d$. The mismatch is the unavoidable uncontrolled-subspace cost missing from the lower comparator bound, not a loss from decoupling a plant index.

For $n=2,m=1,a=1/2,q=\rho_u=1$, common cost is $8/3$, comparator infimum is $7/3$, and radius is $1/3$. Subtracting only the initial penalty2 gives $2/3$, twice the correct value. For fixed $n,m,q,\rho_u$ and $a\to0$, the radius tends to zero while $B$ remains completely unidentified and its unrestricted parameter diameter remains infinite.

The finite-$\beta$ radius increases to (8); it is zero at $\beta=0$. This dependence is information-contract dependence, not permission to choose a favorable actuator bound after seeing results. Physical plausibility of an unrestricted actuator family must be discussed separately.

## D7. Quantitative sensitivity and the failed uniform converse

For a scalar finite bound $\beta$ and fixed stable $a$, expand (6) about $\beta=0$. The identity (4), applied to $K=0$, yields exactly

$$p_0-p(\beta)=\frac{(\rho_u+\beta^2p(\beta))[k^*(\beta)]^2}{1-a^2}.
$$

As $\beta\to0$, $p(\beta)\to p_0$ and $k^*(\beta)/\beta\to-a p_0/\rho_u$. Therefore

$$\frac{r_\beta(D)}{\beta^2}\longrightarrow
\frac{a^2q^2}{\rho_u(1-a^2)^3}\quad(n=m=1).\tag{9}$$

This is the familiar quadratic local performance sensitivity with a stability-dependent constant; compare [Mania et al., Theorems1–2 and Lemma3](https://arxiv.org/abs/1902.07826v2). It is not uniform as $a$ approaches one.

For an explicit stress test, hold $q=\rho_u=M_0=1$, put $a=1-t^4$, $\beta=t^5$ and let $t\downarrow0$. In (6), divide by the relevant powers of $t$: $t^4p(\beta)\to1/2$. Consequently $k^*(\beta)/t\to-1/2$, and the exact identity above gives

$$t^2r_\beta(D)\to1/8.$$

The compatible actuator interval has diameter $2t^5\to0$, and the two endpoint optimal gains differ by order $t\to0$, yet the irreducible additive regret diverges like $1/(8t^2)$. In fact $|k^*(b)|\le |a|\beta p_0/\rho_u=O(t)$ for every $|b|\le\beta$, so the entire optimal-gain set shrinks. These plants are observationally indistinguishable under the exact passive record. The endpoint pair $B=\pm\beta$ already imposes the lower bound; the entire interval has the same minimax radius. This disproves a uniform implication from small parameter/gain ambiguity to small regret without uniform dynamic sensitivity. It does not contradict a local theorem whose constants depend on the fixed nominal plant.

## D8. Monotonicity and the next step within the same question

Adding valid data or an independently justified prior shrinks the compatible class, enlarges the feasible common-controller set and cannot increase (R), with the same objective/comparator contract. This elementary monotonicity is not an acquisition-cost guarantee. Nor does positive $r(D)$ say identification is impossible: it says the **current record and prior** do not allow a smaller guaranteed excess with a fixed common gain.

The isotropic case is a starting point. The following derivations remove isotropy, identify where the proof relies on full actuation, and isolate a finite-radius underactuated conjecture. Related prior art and unsuccessful attempts guide these extensions; neither ends the research program.

## D9. Full actuation: an exact result for arbitrary stable drift

Fix any Schur $A\in\mathbb R^{n\times n}$, $Q,M_0\succ0$, $R=\rho_u I_m$, $m\ge n$, and $\beta>0$. The plant class contains **every** $B$ with $\|B\|_2\le\beta$. Let

$$P_0-A^TP_0A=Q,\qquad C_0=\operatorname{tr}(P_0M_0).$$

Let $P_\beta^*$ be the known-plant Riccati solution for any $B$ satisfying $BB^T=\beta^2I_n$, for example $B=\beta[I_n\ 0]$. We claim

$$r_\beta=C_0-\operatorname{tr}(P_\beta^*M_0),\qquad K_{\rm mm}=0\text{ uniquely}.\tag{10}$$

This is a locally developed proof argument, not a novelty-certified theorem.

**Comparator ordering.** For positive definite $P$, the one-step Riccati map is

$$T_B(P)=Q+A^T(P^{-1}+BB^T/\rho_u)^{-1}A.$$

It is increasing in $P$ and decreasing in $BB^T$ in the positive-semidefinite order, by the inverse-order rule. Starting with the one-stage value $Q\succ0$, induction compares every finite-horizon value. Since $BB^T\preceq\beta^2I$, passage to the stabilizing infinite-horizon limits gives $P_B^*\succeq P_\beta^*$. Those limits exist because $A$ itself is Schur and $Q\succ0$. Consequently

$$c_\beta:=\min_{\|B\|_2\le\beta}J_B^*=\operatorname{tr}(P_\beta^*M_0).$$

Every scaled coisometry $BB^T=\beta^2I$ attains this value. Zero feedback has cost $C_0$ on every plant and therefore gives the upper bound in (10).

**Alignment lemma.** For arbitrary $H\in\mathbb R^{n\times n}$ and $K\in\mathbb R^{m\times n}$ with $m\ge n$, there is $B_0\in\mathbb R^{n\times m}$ such that $B_0B_0^T=I$ and $HB_0K$ is symmetric positive semidefinite.

First suppose $H$ is invertible and $K$ has full column rank. Write $G=K^TK\succ0$ and set

$$S=G^{1/2}(G^{-1/2}HH^TG^{-1/2})^{1/2}G^{1/2},\qquad
B_0=H^{-1}SG^{-1}K^T.$$

By direct multiplication, $SG^{-1}S=HH^T$. Hence

$$B_0B_0^T=H^{-1}SG^{-1}SH^{-T}=I,\qquad HB_0K=S\succeq0.$$

For singular $H$ or rank-deficient $K$, choose invertible/full-column-rank approximating matrices. Their coisometries lie in a compact set. A converging subsequence has a limit $B_0$; continuity and closedness of the positive-semidefinite cone preserve both required properties. This approximation proves a matrix lemma; it does not change the physical plant or impose an unreported nonsingularity assumption.

**Adversarial plant and lower bound.** For any robustly stable gain $K$, apply the lemma to $H=A^TP_0$ and take $B=\beta B_0$. This plant still attains $c_\beta$. For $F=A+BK$,

$$E:=Q+K^TRK+F^TP_0F-P_0
=\rho_u K^TK+K^TB^TP_0BK+HBK+(HBK)^T\succeq\rho_u K^TK.$$

Subtracting the Lyapunov equations yields

$$P_{B,K}-P_0=\sum_{t\ge0}(F^t)^TEF^t\succeq E.$$

The series is valid because $K$ is robustly feasible and thus stabilizes this particular $B$. Taking traces gives the stronger lower bound

$$\sup_B[J_B(K)-J_B^*]\ge C_0-c_\beta+
\rho_u\lambda_{\min}(M_0)\|K\|_F^2.\tag{11}$$

Equations (10) and uniqueness follow. The proof handles nonnormal $A$ and anisotropic $Q,M_0$. It requires the isotropic input penalty and the complete spectral-norm actuator ball. For $\beta=0$, the known uncontrolled plant makes the result immediate. It does not require $A$ invertible; that restriction applies only to the direct numerical witness construction.

**Why this does not settle underactuation.** If $m<n$, no $B$ can satisfy $BB^T=\beta^2I$. The most favorable actuator subspace depends on $A,Q,M_0$. Rotating it to make $A^TP_0BK$ positive semidefinite can increase the known-plant optimum, so the two inequalities no longer meet at the same plant. This is the precise missing step, not a failure of Riccati existence.

## D10. Any actuator dimension: zero feedback is minimax for sufficiently small uncertainty

Hold one Schur $A$, positive definite $Q,M_0$, $R=\rho_u I_m$, and dimensions fixed. Define $\phi_\beta(K)=\sup_{\|B\|\le\beta}[J_B(K)-J_B^*]$ on robustly feasible gains. There exists $\beta_0>0$ such that $K=0$ is the unique minimizer whenever $0\le\beta<\beta_0$.

Here is a local-to-global proof, with the uniformity steps made explicit. Let

$$W_A-AW_AA^T=M_0,\qquad c=\rho_u\lambda_{\min}(W_A)>0.$$

Since the uncertainty ball includes $B=0$, for every feasible $K$,

$$\phi_\beta(K)\ge J_{B=0}(K)-J_{B=0}^*
=\rho_u\operatorname{tr}(K^TKW_A)\ge c\|K\|_F^2.\tag{12}$$

Choose any fixed finite gain radius $\delta>0$. Schur stability is open. Thus all $A+BK$ with $\|K\|_F\le\delta$ are stable for sufficiently small $\beta$, uniformly on this compact set. On this neighborhood, the Lyapunov inverse and therefore $J_B(K)$ are smooth in $B,K$. At $B=0$ the Hessian with respect to the entries of $K$ is the constant positive-definite matrix corresponding to $2\rho_u W_A\otimes I_m$. Uniform continuity on the compact neighborhood gives a common strictly positive Hessian lower bound for all sufficiently small $B$ and all $\|K\|_F\le\delta$.

Subtracting $J_B^*$ does not change this Hessian. The supremum of functions with the same strong-convexity constant is strongly convex on that gain ball. Also $P_{-B}^*=P_B^*$ and $J_{-B}(-K)=J_B(K)$, so $\phi_\beta(-K)=\phi_\beta(K)$. Strong convexity applied to $K,-K$ makes zero its unique minimizer inside the ball.

Finally $P_B^*\to P_0$ uniformly as $\beta\to0$ (smooth Riccati dependence near the stable $B=0$ plant), so $\phi_\beta(0)\to0$. For small enough $\beta$ it is less than $c\delta^2$. Inequality (12) excludes every gain outside the ball. This proves the global claim. It is an existence result for a plant-dependent threshold, not a computable universal $\beta_0$ and not a convexity claim at arbitrary radius.

## D11. Tight leading order and task-sensitive actuator directions

In the setting of D10 put $d=\min(n,m)$ and

$$T=P_0 A W_A A^TP_0\succeq0.$$

Write $B=\beta G$, $\|G\|_2\le1$. Smoothness of the stabilizing Riccati branch at $B=0$ follows from the invertible derivative $X\mapsto X-A^TXA$; the Riccati equation depends on $B$ through $BB^T$. Uniformly on this compact $G$ set,

$$P_{\beta G}^*=P_0+O(\beta^2),\quad
K_{\beta G}^*=-\frac{\beta}{\rho_u}G^TP_0A+O(\beta^3),\quad
H_{\beta G}=\rho_u I+O(\beta^2).$$

Apply (4) at $K=0$, whose state Gramian is exactly $W_A$. Then

$$C_0-J_{\beta G}^*
=\frac{\beta^2}{\rho_u}\operatorname{tr}(G^TTG)+O(\beta^4).$$

The remainder is uniform, so taking the supremum preserves its order. The spectral variational principle gives $\max_{\|G\|_2\le1}\operatorname{tr}(G^TTG)=\sum_{i=1}^{d}\lambda_i(T)$, with eigenvalues in decreasing order. To see this, diagonalize $T$; $GG^T$ has eigenvalues at most one and rank at most $d$, and equality is achieved by the leading $d$ eigenvectors. D10 makes this zero-gain upper bound an actual minimax value for sufficiently small radius:

$$\boxed{r_\beta=\frac{\beta^2}{\rho_u}\sum_{i=1}^{d}\lambda_i(T)+O(\beta^4).}\tag{13}$$

The coefficient is tight, not merely an upper estimate. It depends on dynamics, task weights and initial-state energy; it is not the Euclidean size of an unidentified parameter set. For $A=aI,Q=qI,M_0=I$, it reduces to $d a^2q^2/[\rho_u(1-a^2)^3]$, agreeing with D7. This uses established sensitivity/performance geometry plus a spectral maximization; novelty is not claimed for that mechanism.

## D12. What stationarity says—and does not say—at finite radius

For a finite ball, let $\mathcal B_* =\arg\min_{\|B\|\le\beta}J_B^*$. It is nonempty and compact. At zero gain the active worst-regret plants are exactly these optimistic comparators. Differentiating the Lyapunov equation at $K=0$ gives, for a gain direction $L$,

$$D J_B(0)[L]=2\operatorname{tr}(W_A A^TP_0BL)
=\langle 2B^TP_0AW_A,L\rangle_F.$$

The directional derivative of $\phi_\beta$ is therefore

$$\phi_\beta'(0;L)=\max_{B\in\mathcal B_*}
\langle 2B^TP_0AW_A,L\rangle_F.\tag{14}$$

One may justify the maximum rule directly: use a fixed active maximizer for the lower directional bound; for the upper bound choose maximizers along a sequence of step sizes, extract a compact subsequence, and use uniform first-order expansion to show its limit is active. Sign symmetry puts both $B$ and $-B$ in $\mathcal B_*$, so (14) is always nonnegative. Thus **every** such passive-data problem is first-order stationary at zero. First-order stationarity cannot resolve global minimax optimality.

If the active gradients span the entire $mn$-dimensional gain space, their symmetric convex hull contains a neighborhood of zero. Equation (14) is then bounded below by $c_1\|L\|_F$ for some $c_1>0$. Uniform Taylor expansion of the active functions gives $\phi_\beta(K)\ge\phi_\beta(0)+c_1\|K\|_F-O(\|K\|_F^2)$, a strict local minimum. With a single optimal actuator direction and its negative, orthogonal gain directions have zero first-order change; second-order and global effects remain unresolved.

An attempted proof using symmetry alone fails: the exact two-actuator sign-pair counterexample in [COUNTEREXAMPLES](COUNTEREXAMPLES.md) has a nonzero controller better than zero even though the regret objective is even. It does not refute the complete-ball conjecture, because that uncertainty set has only two plants.

## D13. A further exact underactuated case: planar rotation and contraction

The alignment obstruction suggests looking for systems where changing the actuator direction leaves the comparator unchanged. Take $n=2,m=1$, $A=aI+cJ$ with $J=\left[\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right]$, $a^2+c^2<1$, $Q=qI$, $M_0=I$ and scalar $R=\rho_u>0$. Every planar rotation $U$ commutes with $A$. Rotating state coordinates therefore shows that $J_b^*$ depends only on $\|b\|$, and input rescaling shows it is nonincreasing in that norm. Consequently every $\|b\|=\beta$ attains the same minimum $c_\beta=J_{\beta e_1}^*$.

Here $P_0=qI/(1-a^2-c^2)$. If $A\ne0$, then $H=A^TP_0$ is invertible. For any nonzero row gain $k$, choose

$$b=\beta\frac{H^{-1}k^T}{\|H^{-1}k^T\|_2}.$$

Then $Hbk=\beta k^Tk/\|H^{-1}k^T\|\succeq0$. The Lyapunov residual proof in D9 applies verbatim to this rank-one actuator and gives

$$\phi_\beta(k)\ge C_0-c_\beta+\rho_u\|k\|_2^2.$$

Thus zero is uniquely minimax, with exact radius $2q/(1-a^2-c^2)-J_{\beta e_1}^*$. This formula reduces the comparator to one ordinary two-state DARE; it is not a scalar closed form. If $A=0$ or $\beta=0$, zero optimality follows directly. This result explains the rotation cases of the search without relying on the grid. It also pinpoints the role of rotational symmetry: a general anisotropic $A$ does not permit us to rotate the favorable actuator freely.

## D14. Exact robust feasibility for the two-state, one-actuator target

One obstacle can be removed without solving the regret optimization. Put $\tau=\operatorname{tr}A$, $\delta=\det A$, and let $k\in\mathbb R^{1\times2}$. The rank-one determinant identity, valid even for singular $A$, gives

$$\operatorname{tr}(A+bk)=\tau+kb,\qquad
\det(A+bk)=\delta+k\operatorname{adj}(A)b.$$

For a real $2\times2$ matrix $F$, the strict Schur/Jury criterion is

$$1-\det F>0,\qquad1-\operatorname{tr}F+\det F>0,\qquad1+\operatorname{tr}F+\det F>0.$$

For conjugate eigenvalues the first condition bounds their squared modulus and the other two are squared distances from $\pm1$; for real roots the latter exclude crossing $\pm1$, while the determinant condition excludes both roots lying beyond the same endpoint. Applying this criterion and the exact support function $\max_{\|b\|\le\beta}vb=\beta\|v\|_2$ gives the necessary and sufficient robust conditions

$$\begin{aligned}
1-\delta&>\beta\|k\operatorname{adj}(A)\|_2,\\
1-\tau+\delta&>\beta\|k(\operatorname{adj}(A)-I)\|_2,\\
1+\tau+\delta&>\beta\|k(\operatorname{adj}(A)+I)\|_2.
\end{aligned}\tag{15}$$

Thus the **complete** common-stabilizer set for (C*) is a centrally symmetric convex intersection of three strict norm inequalities. Compactness of the actuator ball justifies the strict uniform maxima. This is a direct classical criterion plus support-function calculation, not a new robust-stability theorem. It eliminates the need to certify stability by a plant grid in a future disproof. The regret objective itself has not thereby been proved convex. A rational Lyapunov formula on this domain may help resolve (C*); no global nonnegativity certificate was obtained here.

## D15. The one unresolved target

For $n=2,m=1$, $Q=M_0=I_2,R=1$, arbitrary Schur $A$, and the **entire** ball $\|b\|_2\le\beta<\infty$, is zero feedback always a minimax additive-regret gain? Equivalently, does every common stabilizing row $k$ satisfy

$$\sup_{\|b\|\le\beta}[J_b(k)-J_b^*]\ \ge\ C_0-\min_{\|b\|\le\beta}J_b^*?\tag{C*}$$

We do not add uniqueness to the conjecture; proving optimality is the first target. D5, D10 and D13 settle special cases. D9 identifies the absent rank/alignment step. D12 identifies why a first-order numerical search alone cannot decide it. D14 supplies an exact feasible domain. The validated finite search found no improvement above floating-point scale, but is neither an exhaustive controller search nor a continuum certificate. A certified counterexample to (C*) would be substantive progress and would lead to a refined condition within this question, not abandonment of information-efficient control.
