# Noisy-data performance certificates

**R2B · established-theory reconstruction · 2026-12-01.** Main source: [van Waarde–Camlibel–Mesbahi, 2006.00870v2](https://arxiv.org/abs/2006.00870v2), Definition 16, Theorem 17, Remark 18 and proof, PDF pp.8–9. Theorem 20 is surveyed, not implemented. Its matrix S-lemma dependency is reconstructed in [R2A](../R2A/MATRIX_S_LEMMA.md). The exact versions and reading limits are in the [targeted register](../../literature/R2B_TARGETED_REVIEW.md).

A noisy record leaves several possible plants. We can ask for one controller and one quadratic storage function that bound cost for all of them. This is a precise, established robust-performance task; it is stronger than merely finding a stabilizer and may be conservative relative to allowing a different storage function for each plant.

## 1. Separate the uncertainty objects

| Object | Meaning and required information | Does not imply |
|---|---|---|
| Historical transition error $W_-$ | Unknown fixed matrix in $X_+=AX_-+BU_-+W_-$, constrained by a known QMI | A future noise distribution or covariance |
| Compatible plant $(A,B)$ | Fixed during deployment, belongs to the data-consistent class | Arbitrary switching between plants at every step |
| Future channel $E$ | Known map from disturbance $d_t$ to state, $x_{t+1}=Fx_t+Ed_t$ | Historical errors use the same channel or magnitude |
| Process covariance $\Omega$ | Second moment of zero-mean, temporally independent future disturbances | A pointwise bound, or a deterministic energy bound |
| Worst-case energy $\sum\|d_t\|^2$ | Adversarial square-summable future forcing in an $H_\infty$ objective | A stochastic expectation or a hard state bound |
| Initial second moment $M_0$ | $\mathbb E[x_0x_0^T]$, including the mean contribution | A robust support bound |
| Constraint sets $X,U$ | Required states/inputs for every allowed trajectory | A consequence of stability or small average cost |

For the historical record, use the R2A convention

$$\begin{bmatrix}I_n\\W_-^T\end{bmatrix}^{\!T}\Phi
\begin{bmatrix}I_n\\W_-^T\end{bmatrix}\succeq0,\qquad
\Phi\in\mathbb S^{n+T}.$$

For the selected original Theorem 17, Assumption 1 requires **$\Phi_{22}\prec0$**. Together with nonempty noise consistency, this implies $\Phi_{11}-\Phi_{12}\Phi_{22}^{-1}\Phi_{12}^T\succeq0$. The resulting $N$ has $N_{22}\preceq0$ and $\ker N_{22}\subseteq\ker N_{12}$, the structural conditions required by Theorem 13. R2A also studied broader semidefinite-noise formulations; they are not silently substituted for this original source contract. Existence of a compatible true plant is assumed. Set

$$N=\begin{bmatrix}I&X_+\\0&-X_-\\0&-U_-\end{bmatrix}
\Phi\begin{bmatrix}I&X_+\\0&-X_-\\0&-U_-\end{bmatrix}^{\!T},\quad
\mathcal Z=\begin{bmatrix}A^T\\B^T\end{bmatrix}\in\mathbb R^{(n+m)\times n}.$$

Then $(A,B)\in\Sigma_D$ iff $[I;\mathcal Z]^TN[I;\mathcal Z]\succeq0$. There is no probabilistic confidence claim unless the historical bound itself has a separately proved coverage probability. Numerical QMI/kernel checks are diagnostics, not a substitute for those modeling assumptions.

## 2. The selected performance contract

Choose fixed known $C\in\mathbb R^{p\times n}$, $D_c\in\mathbb R^{p\times m}$ and $E\in\mathbb R^{n\times d}$. Let $F=A+BK$, $C_K=C+D_cK$. The future performance system is

$$x_{t+1}=Fx_t+Ed_t,\quad z_t=C_Kx_t,\quad
G_{A,B,K}(z)=C_K(zI-F)^{-1}E.$$

There is no direct disturbance feedthrough in $z_t$. With $F$ Schur, the squared $H_2$ norm is

$$\|G_{A,B,K}\|_{H_2}^2
=\sum_{j\ge0}\operatorname{tr}\big(E^T(F^j)^TC_K^TC_KF^jE\big)
=\operatorname{tr}(E^TS_KE),$$

where $S_K-F^TS_KF=C_K^TC_K$. Here $S_K$ is plant-dependent in general.

The selected theorem instead asks for **one** $S=S^T\succ0$ and one $K$ such that

$$S-F^TSF-C_K^TC_K\succ0\quad\forall(A,B)\in\Sigma_D,
\qquad \operatorname{tr}(E^TSE)<\Gamma^2.\tag{1}$$

The symbol $\Gamma$ is an $H_2$ **norm** bound, and the implementation argument `gamma_squared` is $\Gamma^2$. In 1912.07671v2's separate $H_2$ formulation, the symbol $\gamma$ bounds squared norm instead. Compare actual objectives, not the symbol names.

For a single stable plant, strict norm slack permits $S=S_K+\epsilon H$ as in the exact-data notes. For a family, individual $S_{A,B}$ need not admit a common replacement. Thus Theorem 17 is necessary and sufficient for the **common quadratic certificate in Definition 16**, not for every possible robust-performance controller.

## 3. Inverse change and strict matrix S-lemma

Let $Y=S^{-1}\succ0$, $L=KY\in\mathbb R^{m\times n}$ and $O=CY+D_cL\in\mathbb R^{p\times n}$. Define $V=AY+BL$. Congruence of (1) by $Y$ gives

$$Y-V^TY^{-1}V-O^TO\succ0.$$

Set $G_Y=Y-O^TO$. The Schur complement of $Y$ shows that the preceding inequality is equivalent to

$$\begin{bmatrix}G_Y&V^T\\V&Y\end{bmatrix}\succ0.$$

Now take the other Schur complement: this is equivalent to $G_Y\succ0$ and $Y-VG_Y^{-1}V^T\succ0$. Since $V=[A\ B][Y;L]$, define

$$M=\begin{bmatrix}Y&0\\0&-[Y;L]G_Y^{-1}[Y;L]^T\end{bmatrix}.$$

Its lower block is negative semidefinite. The robust inequality has become

$$[I;\mathcal Z]^TM[I;\mathcal Z]\succ0
\quad\text{whenever}\quad[I;\mathcal Z]^TN[I;\mathcal Z]\succeq0.\tag{2}$$

The original source's Theorem 13 applies when the noise/QMI conditions hold and **generalized Slater** holds:

$$\exists\bar{\mathcal Z}: [I;\bar{\mathcal Z}]^TN[I;\bar{\mathcal Z}]\succ0.$$

Under those assumptions, (2) is equivalent to existence of $\alpha\ge0$, $\beta>0$ such that

$$M-\alpha N\succeq\operatorname{diag}(\beta I_n,0_{n+m}).\tag{3}$$

The sufficiency direction is direct congruence: the right side contributes $\beta I_n$, and the data term contributes a positive semidefinite matrix. Necessity uses the strict matrix S-lemma, not pointwise plant sampling or an unjustified minimum over an unbounded compatible set. The earlier R2A notes explicitly track the imported scalar separation foundations. Later no-Slater variants exist; we do not silently replace this source's assumptions or claim failure of Slater proves impossibility of control.

## 4. Derive the implemented LMI

Take the Schur complement of the positive block $\left[\begin{smallmatrix}Y&O^T\\O&I_p\end{smallmatrix}\right]$, whose upper Schur complement is $G_Y$. Equation (3) becomes

$$\begin{bmatrix}
Y-\beta I&0&0&0&0\\
0&0&0&Y&0\\
0&0&0&L&0\\
0&Y&L^T&Y&O^T\\
0&0&0&O&I_p
\end{bmatrix}
-\alpha\begin{bmatrix}N&0\\0&0_{n+p}\end{bmatrix}\succeq0.\tag{4}$$

Its block sizes are $n,n,m,n,p$, total $3n+m+p$. The leading $N$ block has size $2n+m$. Add

$$\begin{bmatrix}Y&O^T\\O&I_p\end{bmatrix}\succ0,\qquad
\begin{bmatrix}Z&E^T\\E&Y\end{bmatrix}\succeq0,\qquad
\operatorname{tr}Z<\Gamma^2,\tag{5}$$

where $Z=Z^T\in\mathbb R^{d\times d}$. The second matrix says $Z\succeq E^TY^{-1}E$ by the Schur complement; taking traces proves the required cost upper bound. The trace block is allowed to be semidefinite, so setting $Z=E^TSE$ proves necessity without extra strict slack there.

Recover $K=LY^{-1}$, $S=Y^{-1}$. Equations (4)–(5) imply (3), then (2), then the storage inequality (1), so every compatible closed loop is Schur and its squared norm is below $\Gamma^2$. Conversely, a common certificate (1) gives $Y,L,Z$, positive $G_Y$, and (2); generalized Slater and Theorem 13 provide $\alpha,\beta$, and the Schur complements recover (4)–(5). This reconstructs both directions of Theorem 17 with Remark 18's known channel.

The implementation checks the original theorem's Slater contract before solving. Its zero-noise/no-Slater fixture is labeled **outside this selected necessity contract**, not an impossible control problem. For that fixture the exact-data result already gives a valid certificate.

## 5. Relation to satisfactory LQR and future forcing

Choose $C^TC=Q,D_c^TD_c=R,C^TD_c=0$. For $E=x_0$ viewed as one column, $\operatorname{tr}(E^TS_KE)=x_0^TS_Kx_0$ is the deterministic initial-state cost with no subsequent forcing. The algebra is the impulse/initial-state equivalence; it does not add process noise to that initial-state problem. For $E=I$, it is the sum of costs from unit initial directions.

For temporally independent zero-mean unit-covariance $d_t$, the same squared norm equals the limiting expected per-step output energy of the stable system. For a specified state-noise covariance $\Omega$, use $E E^T=\Omega$ with unit-covariance driving noise. A channel's image alone is insufficient to specify its stochastic scale. Infinite total expected cost with persistent noise generally diverges; neither the $H_2$ certificate nor a historical QMI changes that fact.

## 6. Analytic universal checks

**Scalar compatible strip.** $X_-=1,U_-=0,X_+=1/2$ and $\Phi=\operatorname{diag}(1/25,-1)$ imply $a\in[3/10,7/10]$, with unrestricted $b$. Any common stabilizer must have $K=0$. For $Q=R=E=1$, worst squared norm is $1/(1-(7/10)^2)=100/51$. Budget $2$ is feasible, $1.9$ is impossible, and equality $100/51$ does not satisfy the strict specification.

A rational witness is $S=99/50$, $Y=50/99$, $L=0$, $Z=199/100$, $\alpha=7/2$, $\beta=1/1000$. The uniform storage margin is $S(1-(7/10)^2)-1=49/5000>0$. For an independent multiplier check, the nonzero $2\times2$ Schur residual has diagonal entries $Y+(21/100)\alpha-\beta$ and $\alpha-50/49$, off-diagonal $-\alpha/2$. Its two diagonal entries and determinant are positive. The unused $b$ row is zero, as permitted by the semidefinite inequality. Also $ZY-1>0$ and $Z<2$. The exact rational checks are in the tests; no sampled plant is needed.

**Two-state compact ellipsoid.** The fixed data are

$$X_-=[1,0,1;\ 0,1,0],\quad X_+=[0,1,0;\ 1,0,0],\quad U_-=[1,0,0],$$

from nominal $A_0=[0,1;0,0],B_0=[0;1]$. Historical $\|W_-\|_2\le0.02$ and invertible stacked data $D$ define a compact compatible family. For $K=0$, let $T_K=D^{-1}[I;K]$. Then $F=X_+T_K-W_-T_K$, so $\|F-F_0\|_2\le\delta=0.02\|T_K\|_2=0.02$. For any $S\succ0$,

$$\lambda_{\min}(S-F^TSF-Q_K)\ge
\lambda_{\min}(S-F_0^TSF_0-Q_K)-2\|SF_0\|_2\delta-\|S\|_2\delta^2.$$

This follows by expanding both cross terms and the quadratic perturbation and bounding their spectral norms. With $Q=I,R=1,S=\operatorname{diag}(1.1,2.5)$, the lower bound is $0.1-2(1.1)(0.02)-2.5(0.02)^2=0.055>0$, and $\operatorname{tr}S=3.6<4$. Conversely the compatible nominal plant has optimum trace cost $3$, so budget $2.9$ is impossible. This independent norm argument certifies the entire set, not a finite grid. It does not prove this sufficient norm estimate is necessary.

## 7. Surveyed formulations and limits

**$H_\infty$:** [2006.00870v2, Definition 19/Theorem 20](https://arxiv.org/abs/2006.00870v2) applies the same common-storage and original Slater framework to robust disturbance attenuation. The underlying strict bounded-real storage condition for a known $E$ is

$$\begin{bmatrix}
S-F^TSF-C_K^TC_K&-F^TSE\\
-E^TSF&\Gamma^2 I-E^TSE
\end{bmatrix}\succ0.$$

It gives $V(x_{t+1})-V(x_t)+\|z_t\|^2-\Gamma^2\|d_t\|^2<0$ for nonzero $(x_t,d_t)$. Summing yields output-energy attenuation for $x_0=0$, or the additional initial storage term for nonzero $x_0$. Bounded-real equivalence is an imported standard result. No $H_\infty$ data LMI is implemented here. Energy attenuation is not robust state/input constraint satisfaction.

**Known input delays:** the [2026 journal article](https://doi.org/10.1080/18824889.2026.2722719) and [2605.01880v1](https://arxiv.org/abs/2605.01880v1) augment the state with known delayed inputs, dimension $N=n+md$. The preprint Theorem 2, inequalities (24)–(25), gives a **sufficient** robust suboptimal-LQ design with prescribed quadratic historical noise bound, known order/delay and fixed cost. It bounds cost by $\gamma\|X_0\|^2$ for augmented initial states. It is not a plant-wise regret guarantee or a safety theorem. We read its sufficiency chain and Lemma 2/Appendix A dependency, but did not resolve the necessity proof's invocation of generalized Slater or compare every proof with the publisher version (PDF access denied). These are source-audit limits, not proposed research contributions. See the register for a dimensional typo in the preprint's gain-variable declaration.

**Active Informativity:** [2609.37683v1, §III.A, Examples 1–2](https://arxiv.org/abs/2609.37683v1) packages certificates as $F(\vartheta,\rho)-\alpha ON_TO^T\succeq0$. Example 1's normalized stability margin is not control cost. Example 2 uses $\rho=-\gamma_2^2$ and variables $(Y,L,Z)$, including the $H_2$ trace/output blocks. Improving $\rho$ improves a certified **absolute squared norm bound**. It does not establish a gap to each true plant's optimum. Startup full rank, historical energy/noise-increment bounds and admissible inputs are separate assumptions. We did not implement the acquisition algorithm, reproduce its full theorem or infer hard state safety from input admissibility.

**1912.07671v2's $H_2$ result:** Proposition 2, Theorem 13 and Corollary 15 concern an information contract with observed historical disturbance data and an unknown disturbance matrix. That is different from Theorem 17's unmeasured historical residual and prescribed future channel. Their equations cannot be combined without changing the available information.

## 8. What a failed solve establishes

Strict LMIs are implemented with a declared positive numerical margin. `infeasible` refers to that finite-margin optimization; it is not by itself an exact mathematical impossibility proof. `optimal_inaccurate`, `infeasible_inaccurate`, solver exceptions and no-Slater scope rejections remain indeterminate. Accepted floating-point candidates have independent matrix, recovery and cost checks, but are not interval-certified proofs. The rational and norm-bounded examples above provide separate analytic universal evidence. Details and every raw outcome are retained in [results](../../results/R2B/README.md).
