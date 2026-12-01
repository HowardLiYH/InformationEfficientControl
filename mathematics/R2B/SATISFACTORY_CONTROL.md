# Satisfactory control from exact data

**R2B · established-theory reconstruction · 2026-12-01.** Sources: [2025 book, edition 1, July 2025](https://henkvanwaarde.github.io/papers/DBCbook/DBCbook.pdf), Proposition 7.10, Lemma 7.11, Theorem 7.14 and Corollary 7.15, printed pp.158–162; [van Waarde–Mesbahi, 1912.07671v2, 7 May 2020](https://arxiv.org/abs/1912.07671v2), Proposition 1, Theorem 9 and Corollary 10; [Data Informativity, 1908.00468v3](https://arxiv.org/abs/1908.00468v3), Lemma 25 and Theorem 26 for exact optimality. Fixed PDF hashes are in the [R2B source manifest](../../literature/R2B_SOURCE_MANIFEST.json).

The gap to resolve is that making a trajectory decay says little about how much state error or control effort accumulates before it decays. A satisfactory controller must stabilize the plant **and** meet a specified cost threshold. The textbook's result provides an exact data test for that task under its particular information contract.

## 1. Contract, dimensions and notation

Consider the deterministic, discrete-time LTI plant $x_{t+1}=Ax_t+Bu_t$, with $x_t\in\mathbb R^n$, $u_t\in\mathbb R^m$. The unknown matrices $A\in\mathbb R^{n\times n}$ and $B\in\mathbb R^{n\times m}$ are fixed. Full state/input measurements are exact. For $T$ transitions, $X_-,X_+\in\mathbb R^{n\times T}$ and $U_-\in\mathbb R^{m\times T}$. Define

$$D=\begin{bmatrix}X_-\\U_-\end{bmatrix},\qquad
\Sigma_D=\{(A,B):[A\ B]D=X_+\}\ne\varnothing.$$

This is the unrestricted class of **all real compatible plants**; it is not intersected with a compact physical prior. Choose fixed $Q\in\mathbb S^n$, $Q\succeq0$, $R\in\mathbb S^m$, $R\succ0$, initial state $x_0\in\mathbb R^n$ and threshold $\gamma>0$. For $u_t=Kx_t$, $K\in\mathbb R^{m\times n}$, set

$$F=A+BK,\quad Q_K=Q+K^TRK,\qquad
J_{A,B}(x_0,K)=\sum_{t=0}^\infty x_t^TQ_Kx_t.$$

Satisfactory means $F$ is Schur **and** $J_{A,B}(x_0,K)<\gamma$. Data informativity asks for one such $K$ for every $(A,B)\in\Sigma_D$. The initial state need not equal the first state of the historical data. It is a prescribed deployment condition.

Notation warning: here $S$ is the **state storage matrix**, corresponding to the book's $P$. We use $Y=S^{-1}$. R2A used a dual Lyapunov matrix called $P$ for $P-FPF^T\succ0$. Neither transpose order nor inverse may be silently carried across conventions.

## 2. Cost equation from the trajectory definition

If $F$ is Schur, $x_t=F^t x_0$, so

$$J(x_0,K)=\sum_{t=0}^\infty x_0^T(F^t)^TQ_KF^t x_0
=x_0^T S_K x_0,\qquad
S_K=\sum_{t=0}^\infty(F^t)^TQ_KF^t\succeq0.$$

The series converges because powers of a Schur matrix decay geometrically up to a fixed constant. Shifting its index gives

$$S_K-F^TS_KF=Q_K.\tag{1}$$

This solution is unique: if $H=F^THF$, then iteration gives $H=(F^j)^THF^j\to0$, hence $H=0$. No expectation is used; all quantities in this calculation are deterministic. If $Q_K$ is singular, $S_K$ need not be positive definite.

## 3. Quadratic storage and the telescoping argument

Suppose $S=S^T\succ0$ satisfies

$$S-F^TSF-Q_K=E\succ0.\tag{2}$$

Along a trajectory,

$$x_t^TQ_Kx_t=x_t^TSx_t-x_{t+1}^TSx_{t+1}-x_t^TEx_t.$$

Sum for $t=0,\ldots,N-1$. Each intermediate storage appears once positively and once negatively:

$$\sum_{t=0}^{N-1}x_t^TQ_Kx_t
=x_0^TSx_0-x_N^TSx_N-\sum_{t=0}^{N-1}x_t^TEx_t
\le x_0^TSx_0.$$

Because $Q_K\succeq0$, (2) also implies $S-F^TSF\succ0$, which proves Schur stability. Therefore $x_N\to0$ and the infinite sum satisfies $J(x_0,K)\le x_0^TSx_0$. With $x_0^TSx_0<\gamma$, the desired strict cost bound follows. When $x_0=0$, both costs are zero; do not assert the strict intermediate inequality $J<x_0^TSx_0$ in that case.

Conversely, assume $F$ is Schur and $x_0^TS_Kx_0<\gamma$. Define

$$H=\sum_{t=0}^\infty(F^t)^TF^t\succ0,\qquad H-F^THF=I.$$

For any $\epsilon>0$, $S=S_K+\epsilon H\succ0$ and $S-F^TSF-Q_K=\epsilon I\succ0$. If $x_0\ne0$, choose

$$0<\epsilon<\frac{\gamma-x_0^TS_Kx_0}{x_0^THx_0}.$$

Then $x_0^TSx_0<\gamma$. If $x_0=0$, any positive $\epsilon$ works. We have reconstructed the necessity and sufficiency in Proposition 7.10, including singular cost weights and the strict threshold. Replacing $<$ by $\le$ can invalidate necessity of a strictly slack storage certificate at the boundary.

## 4. Why a common storage matrix is necessary in the exact-data theorem

A common satisfactory $K$ is in particular a common stabilizer. [R2A Theorem 16 reconstruction](../R2A/EXACT_DATA_INFORMATIVITY.md) proves that every such gain has

$$X_-G=I_n,\quad K=U_-G,\quad F=X_+G=A+BK\quad\forall(A,B)\in\Sigma_D,$$

for some right inverse $G\in\mathbb R^{T\times n}$. This uses the unrestricted affine class and the nonempty-data assumption.

A priori, Proposition 7.10 only supplies plant-dependent matrices $S_{A,B}$. But $F$ is identical for all compatible plants and $Q_K$ depends only on the same fixed $K,Q,R$. Therefore the cost equation (1), its unique solution $S_K$, and the auxiliary $H$ are identical. The same $S=S_K+\epsilon H$ works for every plant. No interchange of $\forall(A,B)\exists S_{A,B}$ with $\exists S\forall(A,B)$ is made without this argument.

This proves **Theorem 7.14**: data are informative for satisfactory LQR at $(x_0,\gamma)$ iff there exist $G\in\mathbb R^{T\times n}$ and $S=S^T\succ0$ such that

$$X_-G=I_n,\quad
S-(X_+G)^TS(X_+G)-Q-(U_-G)^TR(U_-G)\succ0,\quad x_0^TSx_0<\gamma.\tag{3}$$

Sufficiency follows by substituting $A+BK=X_+G$ into the storage proof. Necessity follows from the common-closed-loop argument and the preceding construction. It also characterizes every common satisfactory gain as $K=U_-G$ for a feasible pair $(G,S)$.

This common-storage necessity does **not** automatically extend to noisy compatible families or to arbitrary compact/structured priors: a common stabilizer then need not collapse all closed loops to one matrix.

## 5. Derive Corollary 7.15 without skipping the inverse change

Choose $C\in\mathbb R^{p\times n}$ and $D_c\in\mathbb R^{p\times m}$ such that

$$C^TC=Q,\qquad D_c^TD_c=R,\qquad C^TD_c=0.$$

A universal choice uses $p=n+m$, $C=[Q^{1/2};0]$, $D_c=[0;R^{1/2}]$. We write $D_c$ to distinguish the performance-output matrix from the stacked data $D$. Let $Z_-=CX_-+D_cU_-\in\mathbb R^{p\times T}$.

Set $Y=S^{-1}\succ0$, $\Theta=GY\in\mathbb R^{T\times n}$. Then $X_-\Theta=Y$, $FY=X_+\Theta$, and $(C+D_cK)Y=Z_-\Theta$. Congruence of (3)'s storage inequality by $Y$ gives

$$Y-(FY)^TY^{-1}(FY)-((C+D_cK)Y)^T((C+D_cK)Y)\succ0.$$

Here $YSY=Y$ and $YF^TSFY=(FY)^TS(FY)$; matrix order has been preserved. Taking the Schur complement of the diagonal block $\operatorname{diag}(Y,I_p)$ yields the equivalent LMI

$$\mathcal L_{\mathrm{LQ}}=
\begin{bmatrix}
Y&\Theta^TX_+^T&\Theta^TZ_-^T\\
X_+\Theta&Y&0\\
Z_-\Theta&0&I_p
\end{bmatrix}\succ0.\tag{4}$$

The initial-state bound is independently equivalent to

$$\begin{bmatrix}\gamma&x_0^T\\x_0&Y\end{bmatrix}\succ0,\tag{5}$$

because its Schur complement is $\gamma-x_0^TY^{-1}x_0>0$. The block dimensions in (4) are $n,n,p$; (5) has dimension $1+n$.

Conversely, from (4), (5) and $X_-\Theta=Y$, recover

$$G=\Theta Y^{-1},\quad S=Y^{-1},\quad K=U_-\Theta Y^{-1}.$$

Then $X_-G=I$, and reversing both Schur complements gives (3). This proves both directions and the gain characterization in Corollary 7.15. There is no free trace normalization: the fixed $I_p$ block and prescribed $\gamma,x_0$ matter.

## 6. The role of the initial-state requirement

A bound for one $x_0$ is not a bound for every state of the same Euclidean norm. For a given storage matrix:

- One initial state: $x_0^TSx_0<\gamma$.
- An ellipsoid $\{x:x^TW^{-1}x\le1\}$, $W\succ0$: the largest stored value is $\lambda_{\max}(W^{1/2}SW^{1/2})$.
- All states with normalized bound $J(x,K)\le\gamma\|x\|^2$: $S\preceq\gamma I$ is sufficient (strict storage adds slack).
- A random initial state with second moment $M_0=\mathbb E[x_0x_0^T]$: expected cost is $\operatorname{tr}(S_KM_0)$, by $x^TSx=\operatorname{tr}(Sxx^T)$ and linearity of expectation. $M_0$ equals covariance only if the initial mean is zero.

None of these variants supplies state/input constraints automatically. For example, the rank-deficient scalar controller below has $u_0=-1$ at $x_0=1$, violating an independently specified input bound $|u|\le1/2$ despite its cost certificate.

## 7. Stabilization, satisfactory performance and exact optimality

Stabilization only requires a stable common $F$. Satisfactory control adds a threshold for a specified initial condition. Exact LQR optimality requires the same gain to achieve each compatible plant's own optimum **for every initial state**, with the source's stabilizing optimal-control convention.

Data Informativity Theorem 26 says exact optimality in the unrestricted class requires either unique identification plus solvability of the stabilizing LQR problem, or the exceptional case in which all compatible $A$ are the same Schur matrix, $QA=0$, and $K=0$ is optimal. It does not say approximate or satisfactory performance requires identification.

Here is the central necessity argument. By common stabilization, $F$ is fixed. The common gain therefore has a common cost matrix $S_*$ from (1). Optimality's Riccati first-order condition gives

$$B^TS_*F=-RK,\qquad A^TS_*F=S_*-Q.$$

For any null perturbation $[A_0\ B_0]D=0$, subtraction gives $[A_0\ B_0]^TS_*F=0$. Left multiplication preserves null perturbations, so also $[A_0\ B_0]^TH^TS_*F=0$ for every $H\in\mathbb R^{n\times n}$. If any null perturbation is nonzero, one of its columns $v$ is nonzero. Since $Hv$ can be any vector, $v^TH^TS_*F=0$ for every $H$ forces $S_*F=0$. Then $RK=0$, hence $K=0$, $A=F$ is common and Schur, and the cost equation gives $S_*=Q$, so $QA=0$. Otherwise there is no nonzero null perturbation and the plant is uniquely identified.

Conversely, identification reduces the problem to the solvable known-plant LQR. In the exceptional case, $K=0$ gives only the unavoidable initial state cost, since $QAx=0$ makes every later state penalty zero; no input can lower the initial penalty and all remaining penalties are nonnegative. Thus it is optimal.

**Imported dependency:** known-plant Riccati existence/optimality. The source Theorem 23 uses stabilizability and observability of eigenvalues on the unit circle for its stabilizing optimization convention. The usual stronger stabilizability/detectability assumptions suffice for standard LQR; they are not asserted to be the source's exact weakest hypotheses. All numerical DARE references here have $Q\succ0,R\succ0$ and stabilizable plants.

## 8. Hand-solvable separating examples

**Rank-deficient but satisfactory.** $X_-=1,U_-=-1,X_+=1/2$ gives $a-b=1/2$. The only common stabilizing gain is $K=-1$, with $F=1/2$. For $Q=R=x_0=1$,

$$J=\frac{1+(-1)^2}{1-(1/2)^2}=\frac83.$$

Thus $\gamma=3$ is feasible; $\gamma=5/2$ and the strict boundary $\gamma=8/3$ are impossible. An analytic storage is $S=14/5$: $S-F^2S-2=1/10>0$ and $S<3$. Identification fails because stacked rank is one rather than two. Exact optimality also fails: the compatible plant $(a,b)=(1/2,0)$ optimally uses $K=0$, whereas $K=-1$ wastes input effort.

**Stable but too costly.** $X_-=1,U_-=0,X_+=9/10$ leaves $b$ unrestricted and forces a common gain $K=0$. It stabilizes every plant but costs $100/19>5$, so a threshold $5$ cannot be certified. The same data satisfy threshold $6$. No new algorithm is needed to explain the difference.

**Two-state arithmetic reference.** Reuse the published stabilization Example 19 data from R2A with $Q=I_2,R=1,x_0=e_1$. Its common $K=[-1,-1/2]$, $F=[1/2,-1/2;1,1/2]$ have

$$S_K=\frac1{11}\begin{bmatrix}100&4\\4&49\end{bmatrix},\quad
S_K-F^TS_KF=I+K^TK,\quad J(e_1,K)=100/11.$$

The new cost calculation is educational, not a published-experiment reproduction. Threshold $10$ succeeds and $9$ fails. Substitution in the three independent symmetric entries verifies the equation.

## 9. Why this is not S1's deployment theorem

[R1 study question S1](../../research/REVISED_OPEN_QUESTIONS.md) uses a finite horizon $H$, a specified initial distribution, known bounded-support stochastic disturbances, compact controller/physical-prior sets, robust state/input constraints and a **plant-wise constrained comparator**. The textbook here uses an infinite deterministic horizon, one initial state, no future forcing or constraints, and the unrestricted exact-data class.

For S1's fixed gain and additive zero-mean future noise with covariance $\Omega$, a finite-horizon recursion is

$$S_H=Q_f,\quad S_t=Q_K+F^TS_{t+1}F,\qquad
J=\operatorname{tr}(S_0M_0)+\sum_{t=0}^{H-1}\operatorname{tr}(S_{t+1}\Omega).$$

This is a separate elementary dynamic-programming calculation, not Theorem 7.14 transferred to stochastic deployment. Persistent nonzero noise generally makes an undiscounted infinite **total** cost diverge even for a stable plant; steady-state average cost is a different object. Feasibility under robust constraints still requires its own analysis.
