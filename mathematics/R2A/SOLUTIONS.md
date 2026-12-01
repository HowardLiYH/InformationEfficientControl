# R2A exercise solutions

These solutions reproduce established mathematics. Work from [the exercises](EXERCISES.md) first. The complete contextual proofs and sources are in the three mathematical notes.

## 1. One controller can suffice without one plant

The transition gives $1/2=a-b$, hence $(a,b)=(b+1/2,b)$ for every real $b$. The stacked data $[1;-1]$ has rank one, below two, so the plant is not identified. With $K=-1$, $a+bK=b+1/2-b=1/2$ for every $b$. The same fixed gain stabilizes the entire line. The reversed quantifier would allow a gain depending on an unknown plant and would not justify an implementable choice based only on these data.

## 2. Moore–Penrose versus a designed right inverse

Since $X_-X_-^T=1+36/25=61/25$,

$$G_{\rm MP}=\frac{[1,6/5]^T}{61/25}=\begin{bmatrix}25/61\\30/61\end{bmatrix}.$$

Then $X_+G_{\rm MP}=(6/5)(25/61)+(61/25)(30/61)=30/61+6/5=516/305>1$. Instead take $G=[61/25,-6/5]^T$. Directly,

$$X_-G=61/25-36/25=1,\quad
X_+G=(6/5)(61/25)-(61/25)(6/5)=0,$$

and $K=U_-G=-6/5$. A right-inverse equality alone does not impose stability.

## 3. Nilpotence is only the intermediate conclusion

For $a>0$, homogeneity of eigenvalues gives $\rho(a^{-1}F+F_0)<a^{-1}$. Continuity as $a\to\infty$ yields $\rho(F_0)=0$. Cayley–Hamilton gives nilpotence, but $\begin{bmatrix}0&1\\0&0\end{bmatrix}$ is nonzero and nilpotent.

If $[A_0\ B_0]D=0$, then $[F_0^TA_0\ F_0^TB_0]D=0$. Applying the same argument to this allowed perturbation says $F_0^TF_0$ is nilpotent. It is symmetric PSD, hence orthogonally diagonalizable with all eigenvalues zero: $F_0^TF_0=0$. Therefore $\|F_0x\|^2=0$ for every $x$, and $F_0=0$. A bounded prior may exclude arbitrary multiples or the left-multiplied perturbation, so the necessity proof cannot simply be reused.

## 4. Published Example 19

Inverting the triangular $X_-$ gives $G=\begin{bmatrix}1&-1/2\\0&1\end{bmatrix}$. Multiplication yields $K=[-1,-1/2]$ and $F=\begin{bmatrix}1/2&-1/2\\1&1/2\end{bmatrix}$. The characteristic equation is $(\lambda-1/2)^2+1/2=0$, so $\lambda=(1\pm i\sqrt2)/2$, with modulus $\sqrt3/2$.

For the stated $Y$, $P=X_-Y=\operatorname{diag}(1,2)$. Then

$$FPF^T=\operatorname{diag}(3/4,3/2),\qquad P-FPF^T=\operatorname{diag}(1/4,1/2)\succ0.$$

The exact LMI has lower-right block $P\succ0$ and Schur complement $P-FPF^T\succ0$, so it is PD. Stacked rank is only two while $n+m=3$, leaving a nontrivial compatible family.

## 5. Controller-to-LMI and back

Schur stability implies convergence of $P=\sum_{j\ge0}F^j(F^j)^T$. Its first term is $I$, so $P\succ0$, and shifting the series gives $P-FPF^T=I$. With $Y=GP$, $X_-Y=P$ and $X_+Y=FP$. The LMI becomes $\begin{bmatrix}P&FP\\PF^T&P\end{bmatrix}\succ0$ by the Schur complement.

Conversely a feasible $Y$ gives $P=X_-Y\succ0$ and $G=YP^{-1}$. Thus $X_-G=I$, and the same Schur complement gives $P-FPF^T\succ0$ with $F=X_+G$. In the metric $S=P^{-1/2}FP^{1/2}$, this means $I-SS^T\succ0$, hence $\|S\|_2<1$. Consequently also $I-S^TS\succ0$, and congruence gives $P^{-1}-F^TP^{-1}F\succ0$. This is precisely decrease of $V(x)=x^TP^{-1}x$.

## 6. Why the kernel condition appears

For $H=[A,B;B^T,C]$ and $v\in\ker C$,

$$[x;tv]^TH[x;tv]=x^TAx+2t x^TBv.$$

Nonnegativity for all real $t$ forces $Bv=0$. With that condition, $CC^\dagger B^T=B^T$ and square completion is valid. The counterexample has $C=0$, $C^\dagger=0$ and a positive apparent complement $A=1$, but $B(1)=1\ne0$. Its determinant is $-1$, so it is indefinite.

## 7. Ordinary and generalized Slater differ

For $N=\operatorname{diag}(1,0,-1)$, $S=\operatorname{diag}(1,0)$ and $C=0$. Write $Z=[z_1,z_2]$. Feasibility is

$$\begin{bmatrix}1-z_1^2&-z_1z_2\\-z_1z_2&-z_2^2\end{bmatrix}\succeq0.$$

The second diagonal entry forces $z_2=0$, then $|z_1|\le1$. The set is nonempty. $N$ has a positive eigenvalue (ordinary Slater), but every feasible QMI has a zero eigenvalue (no generalized Slater). For $N=\operatorname{diag}(0,-1)$, feasibility is $-z^2\ge0$, so only $z=0$ is feasible, and neither Slater condition holds.

## 8. Constructive lifting

Put $w=y-Cx$ and $s=x^TSx$. If $s>0$, take $Z=C+w x^TS/s$. Then $Zx=Cx+w=y$. Also

$$(Z-C)^TD(Z-C)=\frac{w^TDw}{s^2}Sxx^TS\preceq\frac1sSxx^TS\preceq S.$$

The first inequality uses $w^TDw\le s$. The second holds because for every $z$, $(x^TSz)^2\le(x^TSx)(z^TSz)$, ordinary Cauchy–Schwarz for $S^{1/2}x,S^{1/2}z$. If $s=0$, $w^TDw=0$ forces $Dw=0$. Taking $Z=C+w x^T/(x^Tx)$ maps $x$ correctly and makes the penalty zero. This deals with the singular case explicitly.

## 9. A cylinder with a strict graph conclusion

The premise is $1-z_1^2\ge0$; $z_2$ is arbitrary. The conclusion is $Q_M(Z)=1>0$. Yet $M-\alpha N=\operatorname{diag}(1-\alpha,\alpha,0)$ always has a zero eigenvalue. With $\alpha=\beta=1/2$, subtracting $\operatorname{diag}(\beta,0,0)$ leaves $\operatorname{diag}(0,1/2,0)\succeq0$. The lower zero direction belongs to uncertainty invisible to the QMI, not a loss of strictness in the graph conclusion.

## 10. Degenerate premise: distinguish the conclusions

The feasible graph is $z=0$. For $M_0$, $Q_{M_0}(0)=0$, so only the non-strict conclusion holds. But $M_0-\alpha N=[0,1;1,\alpha]$ has determinant $-1$ for every $\alpha$, excluding a PSD multiplier. For $M_1$, $Q_{M_1}(0)=1>0$. At $\alpha=2,\beta=1/2$,

$$M_1-\alpha N-\operatorname{diag}(\beta,0)=\begin{bmatrix}1/2&1\\1&2\end{bmatrix}\succeq0.$$

Its determinant is zero and diagonal entries are positive. Generally, shift to $N=\operatorname{diag}(0,-D)$, eliminate kernel directions using the strict graph condition and $M_{22}\preceq0$, and choose $\alpha$ large enough that $M_{22}+\alpha D-B^T(\Theta-\beta I)^{-1}B\succeq0$ on $\operatorname{im}D$. The kernel contributes zero; the positive eigenvalues of $D$ dominate the fixed negative part on its range.

## 11. Residual equivalence and nonempty data

$D_\Phi$ has $(2n+m)$ rows and $(n+T)$ columns; $\Phi$ is $(n+T)\times(n+T)$; $N$ is $(2n+m)\times(2n+m)$; $Z=[A^T;B^T]$ is $(n+m)\times n$. The identity

$$[I_n\ A\ B]D_\Phi=[I_n\ X_+-AX_--BU_-]$$

shows $Q_N(Z)=Q_\Phi(W^T)$. A compatible plant supplies such a residual; conversely this residual is itself the witness to compatibility. No statistical approximation is used.

For emptiness, take scalar $X_-=U_-=0$, $X_+=1$, and the zero-noise bound $\Phi=\operatorname{diag}(0,-1)\in\Pi_{1,1}$. The transition would require $1=0$ for every plant. Thus the noise class is nonempty but the compatible plant class is empty. The numerical code rejects this case instead of claiming vacuous robustness.

## 12. Finite noisy LMI

With block sizes $n,n,m$,

$$M=\begin{bmatrix}P&0&0\\0&-P&-PK^T\\0&-KP&-KPK^T\end{bmatrix},\quad
M_{22}=-[I;K]P[I;K]^T\preceq0.$$

Corollary A.23 gives $M-\alpha N\succeq\operatorname{diag}(\beta I,0,0)$ with $\alpha\ge0,\beta>0$. Set $L=KP$. Introducing a final $P$ block replaces the nonlinear third diagonal $-LP^{-1}L^T$ by the Schur complement of

$$\begin{bmatrix}P-\beta I&0&0&0\\0&-P&-L^T&0\\0&-L&0&L\\0&0&L^T&P\end{bmatrix}
-\alpha\operatorname{diag}(N,0).$$

Its second diagonal block is $-P-\alpha X_-\Phi_{22}X_-^T\succeq0$, which contradicts $P\succ0$ if $\alpha=0$. Divide by $\alpha>0$ to set it to one and preserve $K$. There is no remaining free common scaling once the fixed $N$ has coefficient one, so trace normalization is not justified. Zero rows may remain in the augmented LMI; the strict $P$ and $\beta$ conditions are sufficient to give a strict graph conclusion.

## 13. A complete interval proof

Consistency is $a=1/2-w$, $|w|\le\eta$, while $b$ is unrestricted. Any $K\ne0$ makes $a+bK$ unbounded over $b$, hence cannot be common. $K=0$ works exactly when the largest possible $|a|$, namely $1/2+\eta$, is below one. Thus the threshold is $\eta<1/2$.

At $\eta=1/5$, the nonzero upper block of the analytic LMI is $[61/100,-1/2;-1/2,1/2]$, whose determinant is $61/200-1/4=11/200>0$. Its last block is $1/2$ and the third row is zero, so the whole matrix is PSD. Independently, $P-a^2P\ge(1/2)(1-49/100)=51/200>0$ over the entire interval.

At zero noise the interval collapses, but Slater fails; the no-Slater theorem still applies. At $\eta=1/2$, the pair $(a,b)=(1,0)$ excludes strict stabilization. A gain error of any nonzero size is amplified by unrestricted $b$, so “numerically almost zero” is not a formal universal certificate. Record the numerical residual and use the exact analytic witness separately; never silently round a general returned gain and call the original output certified.

## 14. Universal bound and limits

For square invertible $E$, $[A\ B]=X_+E^{-1}-WE^{-1}$. Multiplying by $H=[I;K]$ and moving into the dual metric gives

$$P^{-1/2}(A+BK)P^{1/2}=P^{-1/2}X_+E^{-1}HP^{1/2}-P^{-1/2}WE^{-1}HP^{1/2}.$$

The triangle inequality and $\|W\|_2\le\eta$ give the bound in the notes. It holds for every such $W$ algebraically. A finite list cannot exclude a violating disturbance elsewhere in a continuous set.

If the resulting uniform contraction is $c<1$ and future $\|d_t\|\le\delta$ is separately known, iterating $\|z_{t+1}\|\le c\|z_t\|+\|P^{-1/2}\|\delta$ yields the geometric sum and ultimate bound. None of the listed extra claims follows automatically: state constraints need invariant-set/constraint analysis, cost needs a performance certificate, sensor error needs its own model, novelty needs a distinct contribution, and SDP failure addresses only its specified class (and numerical failure may not even establish that).

## 15. Equal actions do not mean equal uncertainty sets

If $z=By$ and $y\ne0$, take $\bar B=zy^T/\|y\|^2$. Then $\bar By=z$ and $\|A\bar B\|_F=\|Az\|/\|y\|\le\|AB\|_2$. Conversely a Frobenius bound implies the spectral bound. If $y=0$, both action sets are zero. Yet $I_2$ has spectral norm one and Frobenius norm $\sqrt2$, so the corresponding unit matrix sets differ.

The 2026 theorem requires $N_{22}=Q_{22}\otimes I_p$, obtained in its control specialization from $\Phi_{22}=\varphi\otimes I_n$. For a strict conclusion, a top-block-margin multiplier is equivalent when additionally $M_{22}\preceq0$ or $N_{22}\prec0$. Its non-strict counterpart requires positive scalar generalized Schur complement for the single-multiplier characterization. The notes review these established/preprint results; this phase does not implement the new model.
