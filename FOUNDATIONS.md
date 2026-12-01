# Mathematical foundations for information-efficient control

**R1 study notes · 2026-12-01 · established mathematics and worked exercises.**

The central distinction is between knowing a plant and knowing enough to make a specified decision. A model can remain uncertain while one controller works for every plausible plant. Conversely, a small prediction error need not certify an acceptable controller.

These notes derive standard results. They introduce no new theorem or algorithm. The [paper study](PAPER_STUDY.md) and [theorem matrix](THEOREM_AND_ASSUMPTION_MATRIX.md) state which published assumptions justify stronger claims. Numerical checks in [fixtures](fixtures/README.md) verify arithmetic, not general theorems.

## 1. Objects, timing and information

Start with the fully observed, discrete-time model

$$
x_{t+1}=A_\star x_t+B_\star u_t+w_t=\Theta_\star z_t+w_t,\qquad
z_t=\begin{bmatrix}x_t\\u_t\end{bmatrix}.
$$

Here $x_t\in\mathbb R^n$, $u_t\in\mathbb R^m$, $z_t\in\mathbb R^d$, $d=n+m$, and $\Theta_\star=[A_\star\ B_\star]\in\mathbb R^{n\times d}$. The unknown plant is fixed in a frequentist analysis. States, controls and disturbances may be random.

Let $\mathcal F_t$ contain observations through $x_t$, previous inputs and the current controller's random seed. The chosen $u_t$, hence $z_t$, is $\mathcal F_t$-measurable. The innovation satisfies $\mathbb E[w_t\mid\mathcal F_t]=0$. Future regressors can depend on $w_t$; the complete design matrix is therefore generally not independent of the complete noise matrix.

When vectorizing, use $\theta=\operatorname{vec}(\Theta^\top)\in\mathbb R^{nd}$, stacking rows of $\Theta$. This convention produces $I_n\otimes V$, rather than $V\otimes I_n$. Both conventions work if every matrix is permuted consistently.

Partial observation is a different contract:
$y_t=Cx_t+v_t$. Replacing $x_t$ with a noisy estimate in ordinary least squares creates an errors-in-variables problem. Observability, filtering, innovation models and parameter–state uncertainty must then be addressed. None of the fully observed calculations below silently supplies that theory.

## 2. Least squares and recursive least squares

Information is accumulated through regressors that distinguish parameter directions. Least squares exposes these directions directly.

For $T$ transitions, define

$$
G_T=\sum_{t<T}z_tz_t^\top,\quad
S_T=\sum_{t<T}x_{t+1}z_t^\top,\quad V_T=\lambda I_d+G_T,\quad\lambda>0.
$$

The ridge objective is
$L(\Theta)=\sum_{t<T}\|x_{t+1}-\Theta z_t\|_2^2+\lambda\|\Theta\|_F^2$.
Differentiating gives

$$
\nabla_\Theta L=-2S_T+2\Theta G_T+2\lambda\Theta.
$$

Setting the derivative to zero yields
$\widehat\Theta_T V_T=S_T$, so
$\widehat\Theta_T=S_TV_T^{-1}$.
In code, solve the linear system instead of explicitly forming an inverse.

Substitute the true dynamics:

$$
S_T=\Theta_\star G_T+\sum_{t<T}w_tz_t^\top.
$$

Since $G_T=V_T-\lambda I$,

$$
\widehat\Theta_T-\Theta_\star
=\left(\sum_{t<T}w_tz_t^\top-\lambda\Theta_\star\right)V_T^{-1}.
$$

The first term is noise; the second is regularization bias. Ridge makes a numerical solution unique even if data are uninformative. It does not make the plant identifiable.

For the recursive version, write $P=V^{-1}$, take a new pair $(z,y)$, and apply the Sherman–Morrison identity:

$$
P^+=P-\frac{Pzz^\top P}{1+z^\top Pz},\qquad
g=\frac{Pz}{1+z^\top Pz},\qquad
\widehat\Theta^+=\widehat\Theta+(y-\widehat\Theta z)g^\top.
$$

Initialize $P_0=\lambda^{-1}I,\widehat\Theta_0=0$. These updates equal batch ridge with the same $\lambda$; a forgetting factor would define a different objective.

**Small example.** Take scalar responses and $z_1=(1,0)^\top,z_2=(0,1)^\top,z_3=(1,1)^\top$, with $y=(2,-1,1)$. Then
$G=\left[\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right]$, $S=(3,0)$, and unregularized LS returns $(2,-1)$. With $\lambda=1$, $V=\left[\begin{smallmatrix}3&1\\1&3\end{smallmatrix}\right]$ and the answer is $(9/8,-3/8)$. The difference is bias, not an implementation error.

## 3. Closed-loop identifiability and persistent excitation

Two parameters cannot be distinguished if they make the same predictions on every visited regressor. In noiseless data,

$$
(\Theta-\Theta_\star)Z=0,\qquad Z=[z_0,\ldots,z_{T-1}].
$$

Unrestricted $\Theta$ is uniquely determined exactly when $\operatorname{rank}Z=d$. Indeed, full row rank provides a right inverse; otherwise a nonzero $h\in\ker Z^\top$ allows perturbations $vh^\top$ that leave the observations unchanged.

Under fixed feedback $u_t=Kx_t$,

$$
z_t=\begin{bmatrix}I_n\\K\end{bmatrix}x_t,\quad
\operatorname{rank}G_T\le n<n+m.
$$

The observed transition depends on $F=A+BK$. For any matrix $D\in\mathbb R^{n\times m}$, the pair
$A'=A-DK,\ B'=B+D$ has the same $F$. Process noise can excite the state thoroughly without resolving this ambiguity in unrestricted $A,B$.

This does **not** mean feedback data never identify physical parameters. If

$$
A(\vartheta)=A_0+\sum_{i=1}^p\vartheta_iA_i,\quad
B(\vartheta)=B_0+\sum_{i=1}^p\vartheta_iB_i,
$$

then
$x_{t+1}-A_0x_t-B_0u_t=\Phi_t\vartheta+w_t$, where
$\Phi_t=[A_1x_t+B_1u_t,\ldots,A_px_t+B_pu_t]\in\mathbb R^{n\times p}$.
Identification requires rank in this $p$-dimensional parameter space. For a scalar system with known $b=1$, unknown $a$, and known feedback $k$, observing $a+k$ determines $a$.

Three distinct excitation statements are:

1. **Finite-data rank:** $G_T\succ0$. This permits inversion but says little about accuracy.
2. **Uniform window PE:** $\sum_{s=t}^{t+L-1}z_sz_s^\top\succeq\alpha I$ for every $t$, with fixed $L,\alpha>0$. This supplies a linear growth lower bound.
3. **Expected excitation:** $\mathbb E G_T\succeq \alpha T I$. This alone does not ensure a well-conditioned realized $G_T$.

For the last distinction, draw one $Z\sim\operatorname{Bernoulli}(1/2)$, then set every scalar regressor to $z_t=Z$. Although $\mathbb E G_T=T/2$, with probability $1/2$ there is no information at any time. Conditional excitation plus suitable probability/concentration assumptions can avoid this pathology; unconditional expectation alone cannot. This elementary counterexample is not a counterexample to every theorem using additional assumptions.

## 4. Data informativity: the control question

Given exact input-state data, define

$$
X_-=[x_0,\ldots,x_{T-1}],\quad X_+=[x_1,\ldots,x_T],\quad
U_-=[u_0,\ldots,u_{T-1}],
$$

and
$\Sigma_D=\{(A,B):X_+=AX_-+BU_-\}$.
For a desired controller property $\mathcal P$, data are informative if **one** controller establishes $\mathcal P$ for **every** plant in $\Sigma_D$. The order of quantifiers matters:

$$
\exists K\ \forall(A,B)\in\Sigma_D,\ \mathcal P(A,B,K),
$$

which is stronger than $\forall(A,B)\exists K$. Individual stabilizability does not supply a common controller.

For noiseless, unrestricted input-state systems, [van Waarde et al. (2020), Theorems 16–17](https://arxiv.org/abs/1908.00468v3) give necessary and sufficient stabilization conditions. There must be a right inverse $G\in\mathbb R^{T\times n}$ with $X_-G=I_n$ and $X_+G$ Schur stable. Then $K=U_-G$.

The sufficiency calculation is short:

$$
X_+G=(AX_-+BU_-)G=A+B(U_-G)=A+BK.
$$

Thus all consistent plants have the same stable closed-loop matrix. Necessity requires the paper's nullspace argument; it is not inferred from this calculation alone.

An equivalent synthesis LMI uses $Y\in\mathbb R^{T\times n}$:

$$
X_-Y=(X_-Y)^\top,\qquad
\begin{bmatrix}X_-Y&X_+Y\\Y^\top X_+^\top&X_-Y\end{bmatrix}\succ0,\qquad
K=U_-Y(X_-Y)^{-1}.
$$

The Schur complement gives a discrete Lyapunov inequality. A numerical LMI solver's status still needs residual and definiteness checks.

**Scalar example without identification.** One transition has $x_0=1,u_0=-1,x_1=0.5$. Then $\Sigma_D=\{(a,b):a-b=0.5\}$, an infinite set. $G=1$, $K=-1$, and every consistent closed loop equals $0.5$. There is enough information for stabilization, but not for recovering $a,b$.

Exact infinite-horizon LQR is more demanding: Theorem 26 of the same paper requires identification except for a specified zero-controller degeneracy. Do not generalize the stabilization example to exact optimal control. Approximate, finite-horizon or prior-restricted tasks are different problems.

With bounded noise, use
$\Sigma_D=\{(A,B):X_+-AX_--BU_-\in\mathcal W_T\}$.
Quadratic matrix inequalities and the matrix S-lemma can yield certificates. Their necessity depends on the noise model, regularity and certificate class. A common quadratic certificate is not equivalent to unrestricted robust stabilizability in every setting. See the [contemporary comparison](literature/THEOREM_COMPARISON.md).

## 5. Observational equivalence and acceptable controllers

The practical question is whether indistinguishable plants require different decisions. Define

$$
\mathcal K_\varepsilon(\theta)=
\{K:\ K\text{ satisfies the specified constraints and }
J_\theta(K)-J_\theta^\star\le\varepsilon\}.
$$

If every plant compatible with observation admits the same acceptable $K$, further identification may be unnecessary. If two observationally identical plants have disjoint acceptable sets, no amount of the same passive data can certify a uniformly correct decision.

Consider $x_1=0.8x_0+bu_0$, $b\in\{+1,-1\}$, $x_0=1$, and one-step cost $J_b(k)=x_0^2+u_0^2+x_1^2$, with $u_0=kx_0$. Completing the square,

$$
J_b(k)=1+k^2+(0.8+bk)^2
=1.32+2(k+0.4b)^2.
$$

For $\varepsilon=0.08$, the acceptable intervals are $[-0.6,-0.2]$ for $b=1$, and $[0.2,0.6]$ for $b=-1$. They satisfy $|u_0|\le1, |x_1|\le2$, but do not overlap. At $\varepsilon=0.32$, both admit $k=0$.

During passive observation with $u_t=0$, the two plants generate identical state laws, including when both have the same additive noise law. Any data-based randomized decision therefore has the same distribution $Q$ under both plants. For disjoint acceptable sets,

$$
Q(\mathcal K_\varepsilon(+1))+Q(\mathcal K_\varepsilon(-1))\le1.
$$

At least one success probability is at most $1/2$. This is a standard indistinguishability argument, not an original impossibility theorem.

For Gaussian exploration noise of variance $\sigma^2>0$, the conditional transition means differ by $2u_t$. The chain rule for relative entropy gives, at fixed time $T$,

$$
\mathrm{KL}(P_+^T\|P_-^T)
=\mathbb E_+\sum_{t<T}\frac{(2u_t)^2}{2\sigma^2}
=\frac{2}{\sigma^2}\mathbb E_+\sum_{t<T}u_t^2.
$$

If a uniformly $\delta$-correct decision distinguishes the disjoint sets, data processing gives KL at least
$\operatorname{kl}(1-\delta,\delta)=(1-2\delta)\log((1-\delta)/\delta)$, for $0<\delta<1/2$.
Hence necessary input energy is at least
$\frac{\sigma^2}{2}\operatorname{kl}(1-\delta,\delta)$.
This is an educational specialization of classical testing/change-of-measure reasoning; see [Kaufmann et al., Lemma 1](https://www.jmlr.org/papers/v17/14-328.html). Random stopping requires the appropriate stopped-likelihood/integrability conditions, not just replacing $T$ by an arbitrary random variable.

This Gaussian example illustrates information necessity. It does not assert almost-sure bounded-state safety under unbounded disturbances.

## 6. Information and estimator uncertainty

For a fixed deterministic design $Z$ and independent Gaussian response noise $w_t\sim N(0,\sigma^2I_n)$, ordinary LS with invertible $G$ has

$$
\operatorname{Cov}(\widehat\theta-\theta_\star)
=\sigma^2(I_n\otimes G^{-1}).
$$

For ridge, the covariance becomes
$\sigma^2(I_n\otimes V^{-1}GV^{-1})$ and the bias is nonzero.
To see the scalar-response result, write the noise vector $w\in\mathbb R^T$:

$$
\widehat\theta-\mathbb E\widehat\theta=V^{-1}Zw,\quad
\operatorname{Cov}(\widehat\theta)
=V^{-1}Z(\sigma^2I_T)Z^\top V^{-1}.
$$

The matrices can be pulled outside the expectation because the design is fixed. Do not use this as an exact conditional covariance given a whole adaptively generated $Z$. In dynamical systems, martingale concentration supplies finite-sample statements instead.

The Gaussian conditional log likelihood is, up to constants,
$-\frac1{2\sigma^2}\sum\|x_{t+1}-\Theta z_t\|^2$.
Differentiating its mean score information yields
$\mathcal I_T=\sigma^{-2}(I_n\otimes\mathbb E G_T)$.
Fisher information, observed Gram matrices, asymptotic covariance and time-uniform confidence sets are related but distinct objects.

Also distinguish second moment from covariance:

$$
M=\mathbb E[xx^\top],\qquad
\operatorname{Cov}(x)=M-\mu\mu^\top,\quad\mu=\mathbb E x.
$$

They coincide only if $\mu=0$. For fixed $W$,
$\mathbb E[Wxx^\top W^\top]=W M W^\top$, by linearity without changing matrix order.

## 7. Experiment design and task geometry

For a feasible information matrix $V(\xi)$, classical criteria include A-optimality $\operatorname{tr}V^{-1}$, D-optimality $-\log\det V$, and E-optimality $-\lambda_{\min}(V)$. The design $\xi$ might specify allocations, input spectra or a causal policy. Dynamics constrain which $V$ are realizable; an arbitrary positive definite matrix need not be physically attainable.

For a smooth decision $a_\star(\theta)\in\mathbb R^q$, define excess loss
$R(a;\theta_\star)=J_{\theta_\star}(a)-J_{\theta_\star}(a_\star(\theta_\star))$.
At an unconstrained interior optimum, $\nabla_aJ_{\theta_\star}(a_\star)=0$. Put
$D=\partial a_\star/\partial\theta\in\mathbb R^{q\times p}$ and
$H_a=\nabla_a^2J_{\theta_\star}(a_\star)\in\mathbb R^{q\times q}$.
For error $e=\widehat\theta-\theta_\star$,

$$
a_\star(\theta_\star+e)=a_\star+D e+O(\|e\|^2),
$$

$$
R(a_\star(\theta_\star+e);\theta_\star)
=\tfrac12 e^\top H_\theta e+O(\|e\|^3),\qquad
H_\theta=D^\top H_aD.
$$

The chain rule ordinarily contains second derivatives of $a_\star$ multiplied by the action gradient. That gradient vanishes here, which explains their disappearance. At a suboptimal acquired anchor it need not vanish; a Hessian-only approximation then misses a first-order term.

If $e$ has mean $b$ and covariance $C$, expand $e=(e-b)+b$:

$$
\mathbb E[e^\top H_\theta e]
=\operatorname{tr}(H_\theta C)+b^\top H_\theta b.
$$

The cross terms vanish because $\mathbb E(e-b)=0$; the trace identity converts a scalar quadratic form to a covariance-weighted trace. Ignoring bias and using a justified covariance approximation motivates $\operatorname{tr}(H_\theta V^{-1})$. This motivation is not itself a finite-sample optimality proof.

**Allocation exercise.** For two independently measured parameters, information is $\operatorname{diag}(t_1,t_2)$, $t_1+t_2=T$, and task weights are $9,1$. Minimize $9/t_1+1/t_2$. Lagrange stationarity gives $9/t_1^2=1/t_2^2$, hence $t_1=3T/4,t_2=T/4$. The value is $16/T$, versus $20/T$ under equal allocation. This static calculation is not a TOPLE reproduction.

At constraint switches, smoothness can fail: minimizing $(a-\theta)^2$ over $a\ge0$ gives $a_\star(\theta)=\max(0,\theta)$. Its derivative changes at zero. Local Hessian theory cannot automatically be extended through such a switch. Well-posed parametric optimization and fixed active sets can recover local sensitivity; the absence of unconstrained smoothness alone does not establish a research gap.

## 8. Finite-horizon LQR and sensitivity

For $h=0,\ldots,H-1$, minimize

$$
\mathbb E\left[\sum_{h=0}^{H-1}(x_h^\top Q_hx_h+u_h^\top R_hu_h)
+x_H^\top Q_Hx_H\right],
$$

with $Q_h\succeq0,R_h\succ0$, known dynamics and independent zero-mean additive noise covariance $W_h$. Set $P_H=Q_H$. Suppose the next value is $x^\top P_{h+1}x+c_{h+1}$.

The noise expectation contributes $\operatorname{tr}(P_{h+1}W_h)$; the cross term is zero. The terms involving $u$ are

$$
u^\top S_hu+2u^\top N_hx,\quad
S_h=R_h+B^\top P_{h+1}B\succ0,\quad N_h=B^\top P_{h+1}A.
$$

Complete the square:

$$
u^\top S_hu+2u^\top N_hx
=(u+S_h^{-1}N_hx)^\top S_h(u+S_h^{-1}N_hx)
-x^\top N_h^\top S_h^{-1}N_hx.
$$

Therefore

$$
K_h=-S_h^{-1}N_h,\quad
P_h=Q_h+A^\top P_{h+1}A-N_h^\top S_h^{-1}N_h,\quad
c_h=c_{h+1}+\operatorname{tr}(P_{h+1}W_h).
$$

We consistently use $u=Kx$; some sources instead write $u=-Kx$.
The finite-horizon recursion needs no infinite-horizon stability assumption. It also does not enforce input/state constraints.

For sensitivity, differentiate the optimality equation $S_hK_h+N_h=0$:

$$
(dS_h)K_h+S_h(dK_h)+dN_h=0,\qquad
dK_h=-S_h^{-1}(dN_h+(dS_h)K_h).
$$

Here

$$
dS_h=dR_h+(dB)^\top P B+B^\top(dP)B+B^\top P(dB),
$$

$$
dN_h=(dB)^\top P A+B^\top(dP)A+B^\top P(dA),
$$

where $P=P_{h+1}$ and $dP=dP_{h+1}$. Propagate derivatives backward, beginning with $dP_H=dQ_H$.
With $F_h=A+BK_h$, differentiation of
$P_h=Q_h+K_h^\top R_hK_h+F_h^\top P_{h+1}F_h$
and cancellation using $S_hK_h+N_h=0$ gives

$$
dP_h=dQ_h+K_h^\top(dR_h)K_h+F_h^\top(dP_{h+1})F_h
+(dA+dB K_h)^\top P_{h+1}F_h
+F_h^\top P_{h+1}(dA+dB K_h).
$$

The canceled $dK_h$ terms are precisely the first-order change at an optimal action.
For $H=1,a=0.8,b=1,Q_0=R_0=Q_1=1$, $K=-0.4,P_0=1.32$, $\partial K/\partial a=-1/2$, and $\partial P_0/\partial a=0.8$.

To evaluate an acquired gain sequence, use its actual closed loop and propagate
$M_{h+1}=F_hM_hF_h^\top+W_h$ when the noise has zero conditional mean. Sum $\operatorname{tr}((Q_h+K_h^\top R_hK_h)M_h)$ and the terminal term. Re-solving the optimal Riccati equation on the estimated plant is not evaluation on the true plant.

## 9. Robust constrained MPC and uncertainty

A small prediction covariance is not a safety certificate. Robust MPC certifies behavior for every disturbance and plant in an explicit set.

For known nominal $A,B$, use nominal $z^+=Az+Bv$ and actual $u=v+Ke$, $e=x-z$. Then
$e^+=(A+BK)e+w$.
A robust positively invariant error set $\mathcal Z$ satisfies

$$
(A+BK)\mathcal Z\oplus\mathcal W\subseteq\mathcal Z.
$$

Enforce $z\in\mathcal X\ominus\mathcal Z$, $v\in\mathcal U\ominus K\mathcal Z$. By definition of the Pontryagin difference, adding any admissible error preserves the original constraints.

For scalar $F=0.5$, $\mathcal W=[-0.1,0.1]$, choose $\mathcal Z=[-0.2,0.2]$, since $0.5(0.2)+0.1=0.2$. If $\mathcal X=[-1,1]$, $\mathcal U=[-0.5,0.5]$, $K=-0.5$, tightened bounds are $|z|\le0.8$, $|v|\le0.4$.

Unknown dynamics add model residuals; the error inclusion must cover them too. A terminal invariant set, admissible terminal control, compatible terminal cost, initial feasibility and valid disturbance/model bounds support the standard shifted-plan recursive-feasibility argument. Shrinking nested parameter sets preserves old robust constraints; replacing them with nonnested estimates may not.

Set membership is deterministic conditional on a correct noise bound:

$$
\Theta_{t+1}=\Theta_t\cap
\{\theta:x_{t+1}-A(\theta)x_t-B(\theta)u_t\in\mathcal W\}.
$$

For known $b=1$, $x=1,u=0.5,x^+=0.85$, $|w|\le0.1$, the new restriction is $a\in[0.25,0.45]$.
Outer approximations must contain the intersection. A covariance ellipsoid is not interchangeable with this hard consistency set.

Recursive feasibility, stability, parameter convergence, task performance and computational deadline satisfaction are separate conclusions. A controller may have one without the others. Gaussian posterior credible intervals do not, by themselves, establish deterministic disturbance bounds.

## 10. Anytime-valid confidence and stopping

Repeatedly inspecting a fixed-time confidence interval changes its error guarantee. A stopping rule needs coverage that is valid at the selected time.

For scalar-response regression $y_t=z_t^\top\theta_\star+\eta_t$, let $z_t$ be predictable, $\eta_t$ conditionally $\sigma$-sub-Gaussian, $\|\theta_\star\|_2\le S$, and $V_t=\lambda I+\sum_{s<t}z_sz_s^\top$. [Abbasi-Yadkori, Pál and Szepesvári (2011), Theorems 1–2](https://papers.neurips.cc/paper_files/paper/2011/file/e1d5be1c7f2f456670de3d53c7b54f4a-Paper.pdf) imply simultaneous coverage with radius

$$
\beta_t=\sigma\sqrt{2\log\frac{\det(V_t)^{1/2}}
{\det(\lambda I)^{1/2}\delta}}+\sqrt\lambda S,\qquad
C_t=\{\theta:\|\widehat\theta_t-\theta\|_{V_t}\le\beta_t\}.
$$

The estimation identity gives
$\widehat\theta-\theta_\star=V^{-1}(\sum z\eta-\lambda\theta_\star)$.
Taking the $V$-norm and using the triangle inequality yields the martingale norm plus $\sqrt\lambda S$, because $V\succeq\lambda I$. The self-normalized theorem bounds the first term simultaneously in time. Multiple output rows require an explicit joint bound or allocation of failure probability, for example $\delta/n$ per row.

An even simpler example uses iid $N(\mu,\sigma^2)$ observations, known $\sigma$, and $\delta_t=6\delta/(\pi^2t^2)$. Gaussian tails give

$$
\Pr\!\left(|\bar y_t-\mu|>
\sigma\sqrt{2\log(2/\delta_t)/t}\right)\le\delta_t.
$$

Since $\sum_{t\ge1}\delta_t=\delta$, a union bound proves simultaneous coverage. The wider intervals pay for repeated inspection.

Now define the certificate-based stopping rule

$$
\tau=\inf\{t:\exists K\ \forall\theta\in C_t,\quad
K\in\mathcal K_\varepsilon(\theta)\}.
$$

On the event $\theta_\star\in C_t$ for all $t$, a returned certificate is correct. Consequently
$\Pr(\tau<\infty,\widehat K\notin\mathcal K_\varepsilon(\theta_\star))\le\delta$.
This elementary composition establishes **correctness on stopping**. It does not prove finite stopping, optimal sample complexity, safe exploration or tractable robust optimization.

Computing the certificate can be difficult. A valid upper bound on $J_\theta(K)$ minus a valid lower bound on $J_\theta^\star$, uniformly over $C_t$, is sufficient. A numerical approximation to the optimum with no certified error is not a valid lower bound.

Bayesian stopping instead maximizes prior-averaged utility by comparing continuation and terminal values. That is an established dynamic-programming question, distinct from uniform frequentist $\delta$-correctness. Neither criterion dominates the other without specifying the scientific objective.

## 11. Study checkpoints

Before interpreting a control-learning result, answer:

1. What is observed, unknown, fixed and random? Is the plant in the model class?
2. Is the target identification, stabilization, approximate control or exact optimality?
3. Is the guarantee deterministic, asymptotic, fixed-time or simultaneous in time?
4. Is a condition necessary, sufficient, or necessary only within a certificate class?
5. Does the result control learning cost, deployment loss, constraints or solver time?

Useful exercises are to rederive the scalar indistinguishability example, verify the right-inverse stabilization certificate, derive RLS from batch ridge, and differentiate the one-step Riccati formula before reading the fixture output.

**Key takeaway:** information is sufficient only relative to a stated task and uncertainty contract. Reusing established certificates and stopping arguments is foundational learning, not evidence of novelty.
