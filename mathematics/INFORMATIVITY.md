# Data informativity: certificates before complete identification

Established mathematics, studied 2026-12-01. Sources: [2020 TAC paper](https://arxiv.org/abs/1908.00468v3), [2023 tutorial](https://arxiv.org/abs/2302.10488v1), and [2025 textbook](https://henkvanwaarde.github.io/papers/DBCbook/DBCbook.pdf), edition 1, Chapters 6–7. The book is linked, not redistributed.

## 1. The quantifiers are the central idea

For a prior class $\Sigma$, let $\Sigma_D\subseteq\Sigma$ contain every system consistent with the observations and noise assumptions. Data identify the system when $\Sigma_D$ has one member (or one equivalence class under unobservable coordinates). Data permit a common controller when

$$\exists K\quad\forall(A,B)\in\Sigma_D:\quad K\text{ meets the specified task}.$$

This differs from $\forall(A,B)\exists K$: a different stabilizer for each possible plant cannot be selected from indistinguishable data. It also differs from fitting one convenient member of $\Sigma_D$.

For exact measured states, define $X_-\in\mathbb R^{n\times T}$, $X_+\in\mathbb R^{n\times T}$, $U_-\in\mathbb R^{m\times T}$. Then
$\Sigma_D=\{(A,B):X_+=AX_-+BU_-\}$. Without structural prior restrictions, full identification requires $\operatorname{rank}[X_-^T,U_-^T]^T=n+m$.

The 2020 Theorem 16 requires less for stabilization: there exists $G\in\mathbb R^{T\times n}$ with $X_-G=I_n$ and $X_+G$ Schur. Set $K=U_-G$. For every consistent plant,

$$A+BK=AX_-G+BU_-G=X_+G.$$

Thus all consistent plants have the same stable closed-loop matrix. Necessity uses the unrestricted affine family of consistent plants and its null directions; it is not valid for an arbitrary restricted prior by merely copying the rank test. Theorem 17 expresses the test as an LMI in $Y\in\mathbb R^{T\times n}$:

$$X_-Y=(X_-Y)^T,\qquad
\begin{bmatrix}X_-Y&X_+Y\\Y^TX_+^T&X_-Y\end{bmatrix}\succ0,$$
$$K=U_-Y(X_-Y)^{-1}.$$

The Schur complement supplies a Lyapunov inequality. This is a necessary-and-sufficient data test under its exact-data/unrestricted-model assumptions, not a new stopping criterion invented here.

## 2. Optimality and satisfactory performance are different tasks

The 2020 Theorem 26 characterizes **exact infinite-horizon LQR optimality** for all consistent plants, with $Q\succeq0,R\succ0$. It generally requires identification and LQR solvability. The exceptional common solution is $K=0$ when every consistent $A$ is the same Schur matrix $A_s$ and $QA_s=0$. This does not imply that approximate or merely satisfactory control requires identification.

For an absolute cost threshold, the 2025 book's Theorem 7.14 says exact data are informative for suboptimal LQR at initial state $x_0$ and level $\gamma$ iff there exist $P\succ0$ and a right inverse $G$ of $X_-$ such that, with $F=X_+G$ and $K=U_-G$,

$$F^TPF-P+Q+K^TRK\prec0,\qquad x_0^TPx_0<\gamma.$$

Why this gives a performance certificate: write $x_{t+1}=Fx_t$, multiply the matrix inequality on both sides by $x_t$, and obtain

$$x_t^TQx_t+u_t^TRu_t < x_t^TPx_t-x_{t+1}^TPx_{t+1}.$$

Sum from zero to $T-1$. The intermediate storage terms cancel. The terminal storage is nonnegative, so the partial cost is below $x_0^TPx_0$. Stability permits the infinite-horizon limit, yielding $J(x_0,K)<\gamma$. Every consistent plant shares $F$, which makes the certificate uniform. Corollary 7.15 uses a Schur complement and $Y=P^{-1}$ to give an LMI.

An absolute upper bound $J<\gamma$ is not the same target as regret $J-J^*\le\varepsilon$. To certify regret from an upper cost bound, one also needs a valid lower bound on the unknown optimum. Merely changing the symbol $\gamma$ to $\varepsilon$ does not create a theorem extension.

## 3. Noisy data and quadratic stabilization

Let $W_-=X_+-AX_--BU_-$. A known quadratic noise bound has the form

$$\begin{bmatrix}I\\W_-^T\end{bmatrix}^T
\Phi\begin{bmatrix}I\\W_-^T\end{bmatrix}\succeq0.$$

Here $\Phi\in\mathbb S^{n+T}$, with $\Phi_{22}\preceq0$,
$\ker\Phi_{22}\subseteq\ker\Phi_{12}$, and generalized Schur complement
$\Phi_{11}-\Phi_{12}\Phi_{22}^{\dagger}\Phi_{21}\succeq0$. These define the admissible QMI class used in the tutorial/book. For an aggregate energy bound $W_-W_-^T\preceq\Delta$, choose $\Phi=\operatorname{diag}(\Delta,-I_T)$.

Substitution, with
$D=[I\ X_+;\ 0\ {-X_-};\ 0\ {-U_-}]$, gives $N=D\Phi D^T$ and

$$\Sigma_D=\left\{(A,B):
\begin{bmatrix}I\\A^T\\B^T\end{bmatrix}^TN
\begin{bmatrix}I\\A^T\\B^T\end{bmatrix}\succeq0\right\}.$$

The task now asks for **one common quadratic Lyapunov matrix** as well as one gain:
$P-(A+BK)P(A+BK)^T\succ0$ for every consistent plant. This restriction matters: a necessary-and-sufficient quadratic-stability test is not necessary for every possible robust controller.

Tutorial Theorem 16 / book Theorem 6.25 state the equivalent finite LMI. There must exist $P\in\mathbb S^n,P\succ0$, $L\in\mathbb R^{m\times n}$, $\beta>0$, with block sizes $n,n,m,n$, such that

$$\begin{bmatrix}
P-\beta I&0&0&0\\0&-P&-L^T&0\\0&-L&0&L\\0&0&L^T&P
\end{bmatrix}
-\begin{bmatrix}N&0\\0&0\end{bmatrix}\succeq0.$$

Then $K=LP^{-1}$. The proof converts implication between two QMIs into a multiplier condition using the matrix S-lemma, changes variables, and applies a Schur complement. The multiplier can be normalized to one because it must be positive in this synthesis setting. We read this theorem's proof; the general matrix S-lemma dependency remains a study priority.

Tutorial Theorem 17 gives a strictly positive variant **with extra assumptions** $\Phi_{22}\prec0$ and full row rank of $[X_-^T,U_-^T]^T$. Those extra hypotheses must not be imposed on the broader Theorem 16 or silently removed from Theorem 17.

For fixed deterministic noise bounds, these are robust certificates. For Gaussian noise, an almost-sure finite energy bound is unavailable. A probabilistically calibrated bound must state whether it is fixed-time or simultaneous over time before it can justify adaptive stopping.

## 4. Where active informativity fits

[Active Informativity v1](https://arxiv.org/abs/2609.37683v1) already chooses inputs to improve a certificate built from such noisy consistent sets. It assumes initially full row rank data and bounds cumulative and next-step disturbance energy. Its strongest monotonic-performance conclusion is conditional on a feasible certificate-improvement SDP and its approximation tolerance. The fallback directional improvement does not inherit the full conclusion automatically.

This existing work removes “actively gather data until control is possible” as a defensible novelty claim by itself. A future contribution would need a precise additional result, a consequential application, and a proof that does more than combine an existing confidence set with an existing robust certificate.
