# Matrix inequalities and the matrix S-lemma

**R2A · reconstruction of established results · 2026-12-01.** The central gap to resolve is how an implication over infinitely many matrices becomes one finite semidefinite condition. Its validity depends on the shape of the uncertainty set and the locations of strict inequalities. A theorem called a “strict S-lemma” is not necessarily the same theorem in two sources.

Primary sources, with fixed versions:

- [van Waarde–Camlibel–Mesbahi, arXiv 2006.00870v2, 9 December 2020](https://arxiv.org/abs/2006.00870v2), subsequently IEEE TAC 67(1), 162–175 (2022), DOI [10.1109/TAC.2020.3047577](https://doi.org/10.1109/TAC.2020.3047577).
- [van Waarde–Camlibel–Eising–Trentelman, arXiv 2203.12959v3, 21 February 2023](https://arxiv.org/abs/2203.12959v3), SIAM JCO 61(4), 2251–2281 (2023), DOI [10.1137/22M1486807](https://doi.org/10.1137/22M1486807). This is a direct proof dependency, not a new broad literature search.
- [2023 informativity tutorial, arXiv 2302.10488v1](https://arxiv.org/abs/2302.10488v1), Theorems 13–15; [2025 book, edition 1, July 2025](https://henkvanwaarde.github.io/papers/DBCbook/DBCbook.pdf), Appendix A, especially A.15–A.23. The mutable book URL is fixed by the [source fingerprint](../../literature/R2A_SOURCE_MANIFEST.json).

These notes reconstruct the required matrix reductions. The classical scalar S-lemma is an explicit imported theorem; its convex-separation argument is explained below, but Dines's convexity theorem and separation are not proved from axioms. No new theorem is claimed.

## 1. Positive semidefiniteness and generalized Schur complements

For a real symmetric $H\in\mathbb S^d$, $H\succeq0$ means $v^THv\ge0$ for every $v\in\mathbb R^d$. The spectral theorem writes $H=V\operatorname{diag}(\lambda_i)V^T$ with orthogonal $V$. Thus $H\succeq0$ iff every $\lambda_i\ge0$, and $v^THv=0$ then implies $Hv=0$. Strict positivity requires every eigenvalue positive. This is a quadratic-form order, not entrywise comparison. Congruence $T^THT$ preserves nonnegativity, and preserves equivalence when $T$ is invertible.

Consider $H=\begin{bmatrix}A&B\\B^T&C\end{bmatrix}$ with $A\in\mathbb S^q$, $C\in\mathbb S^r$, $B\in\mathbb R^{q\times r}$. If $C\succ0$, completing the square gives

$$\begin{bmatrix}x\\y\end{bmatrix}^TH\begin{bmatrix}x\\y\end{bmatrix}
=x^T(A-BC^{-1}B^T)x+(y+C^{-1}B^Tx)^TC(y+C^{-1}B^Tx).$$

Consequently $H\succ0$ iff $C\succ0$ and $A-BC^{-1}B^T\succ0$. For a singular $C\succeq0$, an extra condition is essential:

$$H\succeq0\iff C\succeq0,\quad \ker C\subseteq\ker B,\quad A-BC^\dagger B^T\succeq0.$$

Necessity of the kernel condition: for $v\in\ker C$, evaluate the quadratic form at $(x,tv)$. It equals $x^TAx+2t x^TBv$. Nonnegativity for every real $t$ forces $x^TBv=0$ for every $x$, hence $Bv=0$. This implies $CC^\dagger B^T=B^T$. Completing the square with $C^\dagger$ now gives the same identity, with $C^{-1}$ replaced by $C^\dagger$. Choosing $y=-C^\dagger B^Tx$ proves necessity of the remaining Schur inequality, and the sum-of-nonnegative-terms identity proves sufficiency. The pseudoinverse acts as reciprocal on nonzero eigenvalues and as zero on the kernel.

## 2. QMI geometry and three different feasibility conditions

Write $N\in\mathbb S^{q+r}$ in blocks $N_{11}\in\mathbb S^q$, $N_{22}\in\mathbb S^r$. For $Z\in\mathbb R^{r\times q}$ define

$$Q_N(Z)=\begin{bmatrix}I_q\\Z\end{bmatrix}^TN\begin{bmatrix}I_q\\Z\end{bmatrix},\qquad
\mathcal Z_r(N)=\{Z:Q_N(Z)\succeq0\},\quad
\mathcal Z_r^+(N)=\{Z:Q_N(Z)\succ0\}.$$

The structured class used in the book is

$$N\in\Pi_{q,r}\iff N_{22}\preceq0,\quad\ker N_{22}\subseteq\ker N_{12},\quad
S:=N_{11}-N_{12}N_{22}^\dagger N_{21}\succeq0.$$

Set $D=-N_{22}\succeq0$ and $C=-N_{22}^\dagger N_{21}\in\mathbb R^{r\times q}$. Expanding and using the kernel condition yields

$$Q_N(Z)=S-(Z-C)^TD(Z-C).\tag{1}$$

Thus $C$ is feasible. Directions in $\ker D$ do not change feasibility; they make a cylinder, not a bounded ellipsoid. The set is compact iff $N_{22}\prec0$. The invertible congruence with $T_C=\begin{bmatrix}I&0\\C&I\end{bmatrix}$ gives $T_C^TNT_C=\operatorname{diag}(S,N_{22})$.

| Condition | Meaning for $N\in\Pi_{q,r}$ | Consequence |
|---|---|---|
| Nonempty graph QMI | $S\succeq0$ | At least $Z=C$ exists |
| Generalized matrix Slater | $S\succ0$ | Some $Q_N(Z)\succ0$ |
| Ordinary vector Slater | $S$ has at least one positive eigenvalue | Some $v^TNv>0$ |
| Degenerate, no positive eigenvalue | $S=0$ | $N\preceq0$; feasible graphs satisfy $D(Z-C)=0$ |

For $q>1$, nonzero singular $S$ satisfies ordinary but not generalized Slater. Neither should be silently replaced by the other.

## 3. The imported scalar theorem and its role

For symmetric real $M,N$ with some $v_0^TNv_0>0$, the homogeneous scalar S-lemma says

$$v^TNv\ge0\Rightarrow v^TMv\ge0\quad\text{for all }v
\iff \exists\alpha\ge0:\ M-\alpha N\succeq0.\tag{2}$$

The same conclusion follows when the premise is $v^TNv>0$ and the conclusion remains non-strict. To recover the boundary, let $v^TNv=0$. If $Nv\ne0$, perturb toward $Nv$ with the appropriate sign; if $Nv=0$, perturb toward $v_0$. In either case positive values approach $v$, so continuity transfers nonnegativity of the conclusion.

The reason a *single* multiplier works is the convexity of the two-quadratic-form image cone, supplied by Dines's theorem. Separating that cone from the quadrant with first coordinate positive and second coordinate negative gives coefficients $\alpha,\gamma\ge0$ with $\gamma v^TMv-\alpha v^TNv\ge0$. Slater rules out $\gamma=0$; division gives (2). This is a dependency explanation, not an independent proof of Dines or convex separation. The nonhomogeneous scalar theorem is quoted as Theorem 5 in the 2020 preprint; its Theorem 6 uses a **strict premise and non-strict conclusion**.

A strict-conclusion scalar variant under ordinary Slater follows from (2): the subset of the unit sphere with $v^TNv\ge0$ is compact. If $v^TMv>0$ there, its minimum is positive. Subtract a smaller $\epsilon I$, apply (2), and recover $M-\alpha N\succ0$.

## 4. Reconstruct the original generalized-Slater matrix theorem

### Homogeneous implication (2020 Theorem 7)

Let $M,N\in\mathbb S^d$, and suppose $\bar X\in\mathbb R^{d\times k}$ satisfies $\bar X^TN\bar X\succ0$. Assume $X^TNX\succ0$ implies $X^TMX\succeq0$ for every $X\in\mathbb R^{d\times k}$. To use (2), take any $x$ with $x^TNx>0$.

Choose $k-1$ independent columns of $V\in\mathbb R^{k\times(k-1)}$ in the kernel of the row $x^TN\bar X$ (for $k=1$, no extra columns are needed). With $Y=\bar XV$, $Y^TNY\succ0$ and $x^TNY=0$. Hence $[x\ Y]^TN[x\ Y]\succ0$. The implication gives $x^TMx\ge0$. The strict-premise scalar theorem now gives $M-\alpha N\succeq0$. Conversely that multiplier implies the matrix implication by congruence. This also proves equivalence with a non-strict matrix premise.

### Graph implication (2020 Theorem 9)

Suppose some $\bar Z$ satisfies $Q_N(\bar Z)\succ0$ and every $Q_N(Z)\succeq0$ implies $Q_M(Z)\succeq0$. For any $X=\begin{bmatrix}X_1\\X_2\end{bmatrix}$ with $X^TNX\succ0$, perturb $X_1$ to $X_1+\epsilon I$ along a sequence tending to zero where it is invertible. Strict positivity survives sufficiently small perturbations. Define $Z_\epsilon=X_2(X_1+\epsilon I)^{-1}$, so $X_\epsilon=[I;Z_\epsilon](X_1+\epsilon I)$. Congruence transfers the graph implication to $X_\epsilon^TMX_\epsilon\succeq0$; the limit gives $X^TMX\succeq0$. Apply Theorem 7 with $k=q$. Thus

$$\mathcal Z_r(N)\subseteq\mathcal Z_r(M)
\iff\exists\alpha\ge0:\ M-\alpha N\succeq0$$

under generalized Slater. This version does not require $N\in\Pi_{q,r}$.

### Strict conclusions (2020 Theorems 11 and 13)

If generalized Slater holds and $\mathcal Z_r(N)$ is bounded, compactness supplies a uniform $\epsilon>0$ such that $Q_M(Z)\succeq\epsilon(I+Z^TZ)$ on the set. Apply Theorem 9 to $M-\epsilon I$: a strict graph conclusion is equivalent to $M-\alpha N\succ0$ (Theorem 11).

For unbounded sets, full positive definiteness may be impossible. Theorem 13 assumes $M_{22}\preceq0$, $N_{22}\preceq0$, the kernel condition and generalized Slater, and uses instead

$$M-\alpha N\succeq\begin{bmatrix}\beta I_q&0\\0&0\end{bmatrix},\quad \alpha\ge0,\ \beta>0.\tag{3}$$

Sections 5–7 reconstruct a stronger structured result that implies this version and also handles failure of generalized Slater.

## 5. Lift a vector into a feasible matrix (book A.15)

Let $N\in\Pi_{q,r}$, $x\in\mathbb R^q\setminus\{0\}$ and $y\in\mathbb R^r$ satisfy $[x;y]^TN[x;y]\ge0$. We need a feasible $Z$ with $Zx=y$. Put $w=y-Cx$, $s=x^TSx$. By (1), $w^TDw\le s$.

If $s>0$, set $Z=C+w x^TS/s$. Then $Zx=y$ and

$$(Z-C)^TD(Z-C)=\frac{w^TDw}{s^2}Sxx^TS\preceq S.$$

The last inequality follows from $(x^TSz)^2\le(x^TSx)(z^TSz)=s z^TSz$ for every $z$; this is Cauchy–Schwarz after multiplying by $S^{1/2}$. If $s=0$, then $Dw=0$. Set $Z=C+w x^T/(x^Tx)$. It maps $x$ to $y$ and its quadratic penalty is zero. Both cases prove the lifting statement, including singular $S$.

Now assume $N$ has a positive eigenvalue. A non-strict graph implication implies the scalar-vector implication in (2): vectors with $x\ne0$ lift as above. If a violating vector has $x=0$, its feasibility implies $N_{22}y=0$ and the kernel condition implies $N[0;y]=0$. Perturb it by a vector with strictly positive $N$ quadratic form. Such a vector has a nonzero upper block since $N_{22}\preceq0$. The perturbed vector remains a violation for small perturbations and now lifts, a contradiction. The reverse implication follows by testing $[x;Zx]$ for all $x$.

This proves the reduction in book A.16(a). Combining it with (2) proves book A.17 / 2023 Theorem 4.7 / tutorial Theorem 13. Only **ordinary** Slater is required.

If $N_{22}\prec0$, every nonzero feasible vector has $x\ne0$. The same lift transfers strict graph positivity to strict vector positivity, proving A.16(b). Ordinary Slater plus the strict scalar theorem then gives $M-\alpha N\succ0$. When $S=0$, congruence gives $N=\operatorname{diag}(0,-D)$ in shifted coordinates, with $D\succ0$. Strict positivity of $M$ on the kernel of $N$ gives a positive upper block; a Schur complement and sufficiently large $\alpha\ge0$ make $M-\alpha N\succ0$. This reconstructs the required degenerate Finsler argument. Together these cases give book A.20 / 2023 Theorem 4.10 / tutorial Theorem 14.

## 6. Strict graph conclusion on an unbounded set: ordinary-Slater case

Assume $N\in\Pi_{q,r}$, $M_{22}\preceq0$, and $Q_M(Z)\succ0$ for all feasible $Z$. We first show

$$\ker N_{22}\subseteq\ker M_{22}\cap\ker M_{12}.\tag{4}$$

Take $v\in\ker N_{22}$. For any feasible $Z$, every $Z+t v w^T$ is feasible, with arbitrary real $t$ and $w\in\mathbb R^q$. The quadratic coefficient in $t$ in $Q_M$ is $w v^TM_{22}v w^T$. Since $M_{22}\preceq0$, positivity for both signs and unbounded magnitudes forces $v^TM_{22}v=0$, hence $M_{22}v=0$ by the spectral theorem. The linear coefficient then is $M_{12}v w^T+w v^TM_{21}$. Choose $w=M_{12}v$; if nonzero, one sign of $t$ makes the form negative. Thus $M_{12}v=0$ as well.

Project columns of $Z$ onto $\operatorname{im}N_{22}$; (4) and the kernel condition mean neither QMI changes. In this subspace $D$ is positive definite, so (1) bounds the projected $Z$. The projected feasible set is closed, nonempty and bounded, hence compact. Continuity of the least eigenvalue yields $\mu=\min_Z\lambda_{\min}Q_M(Z)>0$. Pick $0<\beta<\mu$.

If $S\ne0$, $N$ has a positive eigenvalue. Apply the non-strict result of section 5 to $M-\operatorname{diag}(\beta I,0)$. We obtain (3). Its converse is immediate: congruence gives $Q_M(Z)\succeq\alpha Q_N(Z)+\beta I\succeq\beta I\succ0$. This reconstructs book A.21 / 2023 Theorem 4.11, with a weaker Slater assumption than the original 2020 Theorem 13.

## 7. Remove Slater using the degenerate case

It remains to handle $S=0$. Feasible matrices are exactly $Z=C+V$ with $DV=0$. The same kernel argument proves (4). Under $T_C$ from section 2, write

$$T_C^TNT_C=\begin{bmatrix}0&0\\0&-D\end{bmatrix},\qquad
T_C^TMT_C=\begin{bmatrix}\Theta&B\\B^T&M_{22}\end{bmatrix},$$

where $\Theta=Q_M(C)\succ0$ and $B=M_{12}+C^TM_{22}$. Equation (4) implies both $M_{22}$ and $B$ annihilate $\ker D$. Choose $0<\beta<\lambda_{\min}\Theta$. The Schur complement needed for (3) in these coordinates is

$$M_{22}+\alpha D-B^T(\Theta-\beta I)^{-1}B\succeq0.\tag{5}$$

Every term vanishes on $\ker D$. On $\operatorname{im}D$, the least eigenvalue of $D$ is strictly positive, so a sufficiently large nonnegative $\alpha$ dominates the fixed negative part in (5). If the range is zero there is nothing to dominate. Invert the congruence; $T_C^T\operatorname{diag}(\beta I,0)T_C=\operatorname{diag}(\beta I,0)$, so (3) holds in the original coordinates.

This is the matrix Finsler-type step (book A.22 / 2023 Theorem 4.12). Combining sections 6 and 7 proves the exact variant required by book Theorem 6.25:

$$\boxed{N\in\Pi_{q,r},\ M_{22}\preceq0:\quad
\mathcal Z_r(N)\subseteq\mathcal Z_r^+(M)
\iff \exists\alpha\ge0,\beta>0:\ M-\alpha N\succeq\operatorname{diag}(\beta I_q,0).}$$

This is **book Corollary A.23 = tutorial Theorem 15 = 2023 Corollary 4.13**. No Slater assumption is required. The original 2020 paper alone does not supply this full statement.

## 8. Small counterexamples that protect the assumptions

1. **Dropping Slater from the non-strict theorem fails.** Take $q=r=1$, $N=\operatorname{diag}(0,-1)$ and $M=\begin{bmatrix}0&1\\1&0\end{bmatrix}$. The only feasible $Z$ is zero, and $Q_M(0)=0$. But $\det(M-\alpha N)=-1$ for every $\alpha$, so no PSD multiplier exists.
2. **Full positive definiteness is too strong on a cylinder.** With $q=1,r=2$, let $N=\operatorname{diag}(1,-1,0)$ and $M=\operatorname{diag}(1,0,0)$. Feasibility means $|z_1|\le1$ with $z_2$ arbitrary. $Q_M=1$ always, but $M-\alpha N$ has a zero last row for every $\alpha$. Condition (3) does hold with $\alpha=\beta=1/2$.
3. **The no-Slater strict theorem succeeds.** For $N=\operatorname{diag}(0,-1)$ and $M=\begin{bmatrix}1&1\\1&0\end{bmatrix}$, $Q_M(0)=1$. Choose $\alpha=2$, $\beta=1/2$; $M-\alpha N-\operatorname{diag}(\beta,0)=\begin{bmatrix}1/2&1\\1&2\end{bmatrix}\succeq0$.
4. **A pseudoinverse without a kernel condition is not a Schur test.** $\begin{bmatrix}1&1\\1&0\end{bmatrix}$ has $C=0$ and $A-BC^\dagger B^T=1$, but determinant $-1$. The omitted kernel condition is exactly what fails.

## 9. What has and has not been reconstructed

The PSD/Schur identities, graph geometry, lifting, matrix reductions, kernel/compactness argument and degenerate completion are derived above. Scalar S-lemma/Dines/separation, the spectral theorem, finite-dimensional compactness, pseudoinverse identities and standard continuity results are declared foundational dependencies. These notes do not constitute a formal proof-assistant verification or a complete reconstruction of every result in the three sources. Strict feasibility, empty-set exclusion and numerical tolerance checks remain distinct issues.

**Takeaway:** the noisy-control theorem needs the structured, strict-conclusion, top-block-margin version of the matrix S-lemma. The positive margin belongs on the upper block; generalized Slater and full positive definiteness of the multiplier matrix are unnecessary for that version.
