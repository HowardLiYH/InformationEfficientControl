# Exact-data informativity: complete proof reconstruction

**R2A · established mathematics · 2026-12-01.** Source: van Waarde, Eising, Trentelman and Camlibel, [Data Informativity, arXiv 1908.00468v3](https://arxiv.org/abs/1908.00468v3), Lemma 15, Theorems 16–17 and Example 19. These notes reconstruct both directions; they claim no original theorem. Work through [the exercises](EXERCISES.md) before opening [the solutions](SOLUTIONS.md).

## 1. The question and the information contract

We need to distinguish two questions: does the data determine the plant, and does it determine a controller that works for every possible plant? A controller can be justified even when many plants remain possible. The important quantifier is **one controller for all consistent plants**.

The true, fixed, discrete-time LTI system is

$$x_{t+1}=A_\star x_t+B_\star u_t,$$

where $x_t\in\mathbb R^n$, $u_t\in\mathbb R^m$, $A_\star\in\mathbb R^{n\times n}$ and $B_\star\in\mathbb R^{n\times m}$. States and inputs are measured exactly, and there is no transition noise in this section. Define

$$X_-=[x_0,\ldots,x_{T-1}]\in\mathbb R^{n\times T},\quad
X_+=[x_1,\ldots,x_T]\in\mathbb R^{n\times T},\quad
U_-=[u_0,\ldots,u_{T-1}]\in\mathbb R^{m\times T},$$
$$D=\begin{bmatrix}X_-\\U_-\end{bmatrix}\in\mathbb R^{(n+m)\times T},\qquad
\Sigma_D=\{(A,B):[A\ B]D=X_+\}.$$

Assume $\Sigma_D\ne\varnothing$; data from the stated true system ensure this. The class contains **all real pairs** satisfying this equation. There is no additional physical prior, sparsity restriction or parameter bound. These qualifications are crucial to necessity.

We use $u=Kx$, with $K\in\mathbb R^{m\times n}$. A matrix $F$ is **Schur stable** when every complex eigenvalue has modulus strictly less than one. Informative data for stabilization means

$$\exists K\quad\forall(A,B)\in\Sigma_D:\quad \rho(A+BK)<1.$$

This is stronger than saying each consistent pair has some stabilizer. The controller cannot depend on which indistinguishable plant happens to be true.

## 2. Identification, nullspaces and right inverses

Fix one consistent pair $(\bar A,\bar B)$. Every other consistent pair can be written

$$[A\ B]=[\bar A\ \bar B]+[A_0\ B_0],\qquad [A_0\ B_0]D=0.$$

Define $\Sigma_D^0=\{(A_0,B_0):[A_0\ B_0]D=0\}$. Unique identification is equivalent to $\Sigma_D^0=\{0\}$, which is equivalent to $\operatorname{rank}D=n+m$:

- If $D$ has full row rank, it has a right inverse $D^R$ with $DD^R=I_{n+m}$. Multiplying $[A_0\ B_0]D=0$ by $D^R$ gives $[A_0\ B_0]=0$.
- If rank is deficient, choose nonzero $h\in\ker D^T$ and nonzero $v\in\mathbb R^n$. Then $vh^TD=0$, so adding $vh^T$ produces a distinct consistent pair.

The state-data matrix $X_-$ has a right inverse $G\in\mathbb R^{T\times n}$ precisely when its rank is $n$. A convenient one is $X_-^T(X_-X_-^T)^{-1}$. It is only **one** right inverse. Every right inverse is

$$G=X_-^\dagger+(I_T-X_-^\dagger X_-)Z,\quad Z\in\mathbb R^{T\times n},$$

where $X_-^\dagger$ denotes the Moore–Penrose inverse in these notes. The source's right-inverse notation is not restricted to the Moore–Penrose choice. Stability must be imposed separately.

## 3. The necessity argument: why all consistent closed loops become identical

This is the substantive step in Lemma 15. Suppose a fixed $K$ stabilizes every pair in $\Sigma_D$. Let $(A_0,B_0)\in\Sigma_D^0$, and set

$$F=\bar A+\bar BK,\qquad F_0=A_0+B_0K.$$

For every $a\ge0$, $(\bar A+aA_0,\bar B+aB_0)$ is consistent. Thus $\rho(F+aF_0)<1$. Divide by $a>0$:

$$\rho(a^{-1}F+F_0)=a^{-1}\rho(F+aF_0)<a^{-1}.$$

The spectral radius is continuous in the entries of a finite matrix. Let $a\to\infty$ to obtain $\rho(F_0)=0$. Every eigenvalue of $F_0$ is therefore zero. By Cayley–Hamilton, $F_0^n=0$: it is nilpotent. **Nilpotent does not yet mean zero.**

Now use the structure of the entire nullspace family. Since $[A_0\ B_0]D=0$,

$$[F_0^TA_0\ F_0^TB_0]D=F_0^T[A_0\ B_0]D=0.$$

This new pair also belongs to $\Sigma_D^0$, so the same argument says its closed-loop perturbation

$$F_0^TA_0+F_0^TB_0K=F_0^TF_0$$

is nilpotent. But $F_0^TF_0$ is symmetric positive semidefinite. A symmetric matrix is orthogonally diagonalizable; a nilpotent symmetric matrix has only zero diagonal eigenvalues and must be zero. Hence $F_0^TF_0=0$. For every $x$,

$$\|F_0x\|_2^2=x^TF_0^TF_0x=0,$$

and consequently **$F_0=0$**. Thus every admissible perturbation satisfies $A_0+B_0K=0$.

The argument uses arbitrary multiples of every null perturbation and closure under left multiplication by $F_0^T$. A bounded or structured physical prior need not have these properties.

## 4. Translate the nullspace statement into a right inverse

Let $H=\begin{bmatrix}I_n\\K\end{bmatrix}\in\mathbb R^{(n+m)\times n}$ be the vertical block matrix. The preceding result says that $LD=0$ implies $LH=0$ for every $L\in\mathbb R^{n\times(n+m)}$.

Equivalently,

$$\ker D^T\subseteq\ker H^T.$$

To see this row by row, take any $h\in\ker D^T$, put $h^T$ in one row of $L$ and set its other rows to zero. Then $LH=0$ forces $h^TH=0$. Conversely, every row of an $L$ satisfying $LD=0$ lies in $\ker D^T$.

Taking orthogonal complements and using $(\ker D^T)^\perp=\operatorname{im}D$ gives

$$\operatorname{im}H\subseteq\operatorname{im}D.$$

Therefore some $G\in\mathbb R^{T\times n}$ satisfies $DG=H$. Its upper and lower blocks are

$$X_-G=I_n,\qquad U_-G=K.$$

The upper equation proves $\operatorname{rank}X_-=n$. For any consistent pair,

$$X_+G=[A\ B]DG=[A\ B]\begin{bmatrix}I_n\\K\end{bmatrix}=A+BK.$$

Since $K$ stabilizes every pair, $X_+G$ is Schur. This proves necessity in Theorem 16, including its characterization of every common stabilizing gain.

## 5. Sufficiency and the complete statement

Conversely, suppose $X_-G=I_n$ and $F=X_+G$ is Schur. Define $K=U_-G$. For every $(A,B)\in\Sigma_D$,

$$A+BK=AX_-G+BU_-G=(AX_-+BU_-)G=X_+G=F.$$

Every consistent plant therefore has the same stable closed-loop matrix. We have proved both directions:

> Under the exact-data, nonempty, unrestricted consistent-class contract, the data admit a common stabilizing feedback iff $X_-$ has a right inverse $G$ with $X_+G$ Schur. The common gains are exactly $K=U_-G$ for these right inverses.

In particular $T\ge n$ is necessary, but it is not sufficient: the right inverse must produce a stable map. Full identification requires the stronger rank $n+m$, but stabilization can occur at lower data rank.

## 6. Why a Lyapunov inequality characterizes Schur stability

For $F\in\mathbb R^{n\times n}$,

$$\rho(F)<1\quad\Longleftrightarrow\quad
\exists P=P^T\succ0:\ P-FPF^T\succ0.$$

If $F$ is Schur, its powers decay geometrically up to a fixed constant (obtainable from Jordan form), and

$$P=\sum_{j=0}^{\infty}F^j(F^j)^T$$

converges. The $j=0$ term is $I$, so $P\succ0$. Shifting the summation index gives $P-FPF^T=I$.

Conversely, premultiply and postmultiply $P-FPF^T\succ0$ by $P^{-1/2}$. With $S=P^{-1/2}FP^{1/2}$,

$$I-SS^T\succ0.$$

Thus the largest singular value of $S$ is below one. Since $S$ is similar to $F$, $\rho(F)=\rho(S)\le\|S\|_2<1$. This also explains why an eigenvalue of modulus exactly one is excluded.

The book's $P$ is a **dual Lyapunov matrix**. The state Lyapunov function is $V(x)=x^TP^{-1}x$, rather than automatically $x^TPx$. Equivalently $Q=P^{-1}$ satisfies $Q-F^TQF\succ0$.

## 7. Derive the LMI, in both directions

Let $Y\in\mathbb R^{T\times n}$ be the source's $\Theta$, renamed to avoid confusion with plant parameters. Theorem 17 asks for

$$P=X_-Y=P^T,\qquad
\mathcal L(Y)=\begin{bmatrix}X_-Y&X_+Y\\Y^TX_+^T&X_-Y\end{bmatrix}\succ0.$$

All four blocks are $n\times n$; $\mathcal L$ is $2n\times2n$ and affine in $Y$.

**LMI implies controller.** A positive-definite block matrix has $P\succ0$. Define $G=YP^{-1}$. Then $X_-G=I_n$ and $X_+Y=(X_+G)P=FP$. The Schur complement of the lower-right $P$ is

$$P-(X_+Y)P^{-1}(X_+Y)^T
=P-FPP^{-1}PF^T=P-FPF^T\succ0.$$

Thus $F$ is Schur and
$$K=U_-G=U_-Y(X_-Y)^{-1}.$$

**Controller implies LMI.** By Theorem 16, take the right inverse $G$ belonging to that gain. Since $F=X_+G$ is Schur, choose $P\succ0$ with $P-FPF^T\succ0$. Set $Y=GP$. Then $X_-Y=P$ and $X_+Y=FP$; reversing the Schur-complement calculation proves $\mathcal L(Y)\succ0$ and recovers the original gain.

This proves equivalence and the characterization of **all** common gains. It does not show that a particular pseudoinverse is stabilizing. Unlike general uncertain families, here every common gain collapses all compatible closed loops to the same $F$, so a common quadratic Lyapunov matrix adds no restriction.

## 8. Hand-solvable examples

### A. Stabilization without identification

For $n=m=T=1$, take $X_-=1,U_-=-1,X_+=1/2$. Consistency means $a-b=1/2$, an unbounded line. Identification fails, but $G=1,K=-1,F=1/2$. With $Y=1$, the LMI is

$$\begin{bmatrix}1&1/2\\1/2&1\end{bmatrix},$$

whose eigenvalues are $1/2,3/2$. This is an exact certificate for the entire line, not for finitely many sampled plants.

### B. Full state-data rank without a common stabilizer

Take $X_-=1,U_-=0,X_+=6/5$. Then $a=6/5$ and $b$ is unrestricted. The consistent plant with $b=0$ cannot be stabilized by any gain. Equivalently the only right inverse is $G=1$, giving $F=6/5$. At $X_+=1$, the same argument gives a boundary case: stability is not strict, and a semidefinite LMI is insufficient.

### C. Published two-state Example 19

The source uses

$$X_-=\begin{bmatrix}1&1/2\\0&1\end{bmatrix},\quad
X_+=\begin{bmatrix}1/2&-1/4\\1&1\end{bmatrix},\quad U_-=\begin{bmatrix}-1&-1\end{bmatrix}.$$

The stacked data has rank two, below $n+m=3$. Yet

$$G=X_-^{-1}=\begin{bmatrix}1&-1/2\\0&1\end{bmatrix},\quad
K=\begin{bmatrix}-1&-1/2\end{bmatrix},\quad
F=\begin{bmatrix}1/2&-1/2\\1&1/2\end{bmatrix}.$$

The eigenvalues are $(1\pm i\sqrt2)/2$, of modulus $\sqrt3/2<1$. Choose $Y=\begin{bmatrix}1&-1\\0&2\end{bmatrix}$. Then $P=X_-Y=\operatorname{diag}(1,2)$ and $P-FPF^T=\operatorname{diag}(1/4,1/2)\succ0$. This reproduces the published arithmetic example, not a full published experiment.

### D. The Moore–Penrose choice can fail

For a scalar plant $a=6/5,b=1$, the inputs $0,1$ from $x_0=1$ produce
$X_-=[1,6/5]$, $X_+=[6/5,61/25]$, $U_-=[0,1]$. The Moore–Penrose right inverse gives $F=516/305>1$. The different right inverse $G=[61/25,-6/5]^T$ gives $X_-G=1$, $F=0$ and $K=-6/5$. Searching over right inverses is essential.

### E. Why a physical prior changes necessity

Let all measured states and inputs be zero. Over the unrestricted class every $(a,b)$ is consistent, including $a=2,b=0$, so certification is impossible. If independent physics restricts $a\in[-1/2,1/2]$, then $K=0$ stabilizes every allowed plant even though $\operatorname{rank}X_-=0$. The unrestricted-class rank necessity no longer applies. The prior must be justified independently of the desired conclusion.

## 9. Numerical interpretation

The implementation reports the singular values, chosen rank tolerance, right-inverse and gain residuals, eigenvalue moduli, Lyapunov margin and LMI minimum eigenvalue. A floating-point solver status is not a universal proof. Examples A–C have analytic certificates; B and E have explicit adverse plants. Near rank or stability boundaries, a numerical result may be indeterminate.

**Takeaway:** exact-data stabilization is possible without identification because a common gain can make all data-consistent closed loops identical. The necessity proof depends on the unrestricted affine class; the LMI is an equivalent way to find the required right inverse.
