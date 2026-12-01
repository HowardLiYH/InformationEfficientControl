# R2A exercises — attempt before consulting solutions

These are study exercises about established results, not open research claims. The separate [solutions](SOLUTIONS.md) should be opened after writing an attempt. Use $u=Kx$ throughout. All matrices are real. A semicolon in a block expression denotes vertical concatenation.

## Exact data

**1. Quantifiers and rank.** For $X_-=1,U_-=-1,X_+=1/2$, describe every compatible $(a,b)$. Does the data uniquely identify the plant? Find one common stabilizer and prove it works for the entire class. Explain why “each compatible plant has some stabilizer” would not answer the same question.

**2. A right inverse is a choice.** Let $X_-=[1,6/5]$, $X_+=[6/5,61/25]$, $U_-=[0,1]$. Compute the Moore–Penrose right inverse and its closed loop. Find a different right inverse that makes the closed loop zero. Recover the gain.

**3. The missing step in necessity.** A common gain gives $\rho(F+aF_0)<1$ for all $a\ge0$. Derive $\rho(F_0)=0$. Give a nonzero nilpotent matrix to explain why this is insufficient. Use closure of the exact-data null family under left multiplication to prove $F_0=0$. State which step can fail under a bounded physical prior.

**4. Published two-state example.** For the matrices in exact-data Example C, compute $G,K,F$ and the eigenvalue moduli. Verify $Y=\begin{bmatrix}1&-1\\0&2\end{bmatrix}$, calculate $P=X_-Y$ and $P-FPF^T$, and explain why the four-block LMI is strictly positive even though identification fails.

**5. Derive the exact LMI from a controller.** Assume $X_-G=I$, $F=X_+G$ Schur. Construct a positive $P$ using an infinite series, then $Y=GP$. Prove the exact LMI and its reverse direction. Explain why $V(x)=x^TP^{-1}x$ is the Lyapunov function in this convention.

## Matrix inequalities

**6. Singular Schur complement.** Prove the kernel condition in the generalized Schur-complement test by evaluating a block quadratic form at $(x,tv)$ with $v\in\ker C$. Show why $\begin{bmatrix}1&1\\1&0\end{bmatrix}$ defeats a test that only substitutes $C^\dagger$ for $C^{-1}$.

**7. Three feasibility notions.** For $N=\operatorname{diag}(1,0,-1)$ with upper block size two, compute $S$, the feasible matrices $Z\in\mathbb R^{1\times2}$, and decide whether ordinary Slater, generalized Slater and nonemptiness hold. Repeat for $N=\operatorname{diag}(0,-1)$ with upper size one.

**8. Construct a lift.** Let $S\succeq0,D\succeq0$, $x\ne0$, and $(y-Cx)^TD(y-Cx)\le x^TSx$. Construct $Z$ with $Zx=y$ and $(Z-C)^TD(Z-C)\preceq S$, treating $x^TSx>0$ and $x^TSx=0$ separately. Identify the Cauchy–Schwarz step and its metric.

**9. Strictness and cylinders.** For $N=\operatorname{diag}(1,-1,0)$ and $M=\operatorname{diag}(1,0,0)$ with upper size one, find the feasible set and show the strict graph implication holds. Prove no $M-\alpha N\succ0$ is possible. Find valid $\alpha\ge0,\beta>0$ for the top-block-margin condition.

**10. No Slater: failure and success.** With $N=\operatorname{diag}(0,-1)$, compare $M_0=\begin{bmatrix}0&1\\1&0\end{bmatrix}$ and $M_1=\begin{bmatrix}1&1\\1&0\end{bmatrix}$. Which graph implications hold? Why does the non-strict multiplier test fail for $M_0$? Give a strict-conclusion top-block-margin witness for $M_1$. Then explain how the shifted-block argument in the notes generalizes that witness.

## Noisy certification and interpretation

**11. Derive the uncertainty QMI.** For arbitrary $n,m,T$, write every matrix dimension in the transformation from $X_+=AX_-+BU_-+W$ to $N=D_\Phi\Phi D_\Phi^T$. Prove both directions of the compatibility equivalence. Show why the data-compatible set can be empty even when $\Phi\in\Pi_{n,T}$.

**12. Recover Theorem 6.25.** Starting from $P-(A+BK)P(A+BK)^T\succ0$ on the compatible set, derive $M$, its lower-block sign, the multiplier inequality, $L=KP$ and the four-block LMI. Prove $\alpha>0$. Explain why the augmented LMI need not be PD and why adding $\operatorname{tr}P=1$ after normalizing $\alpha$ is not justified.

**13. Full scalar uncertainty interval.** For $X_-=1,U_-=0,X_+=1/2$ and $|w|\le\eta$, find the compatible set, all possible common gains and the exact feasibility threshold. Verify the analytic certificate $P=1/2,L=0,\beta=1/10$ at $\eta=1/5$. What changes at $\eta=0$ and $\eta=1/2$? Why can rounding a tiny nonzero gain to zero conceal a logically significant error?

**14. Certificate, computation and future performance.** Derive the independent norm bound in noisy-data §7. Explain why it is universal while testing ten compatible plants is not. Derive the future-disturbance bound under a separately supplied disturbance radius. Identify which of the following remain unproved: state constraints, optimal control cost, sensor-error handling, novelty, and general impossibility of control after SDP failure.

**15. Contemporary comparison, without implementation.** Prove that spectral- and Frobenius-norm bounded matrices have the same possible actions on one fixed vector using a rank-one construction. Explain why their matrix sets need not be equal. State the extra structural hypothesis of the 2026 preprint and distinguish its strict and non-strict multiplier results.

## Suggested self-assessment

A successful attempt states dimensions and quantifiers, identifies the exact theorem used, handles singular/boundary cases, and distinguishes an analytic statement from a floating-point observation. If a step is unclear, isolate that step for discussion rather than memorizing the final LMI.
