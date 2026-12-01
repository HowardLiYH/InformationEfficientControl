# R2B solutions

Educational solutions to the [exercises](EXERCISES.md). Full derivations and source assumptions are in [satisfactory control](SATISFACTORY_CONTROL.md), [performance certificates](PERFORMANCE_CERTIFICATES.md) and [relative regret](ABSOLUTE_VS_RELATIVE_REGRET.md).

## 1. Cost series

For fixed initial $x_0$, $x_t=F^tx_0$. Substitute into the cost and move the fixed vectors outside the sum to obtain $J=x_0^TS_Kx_0$. Schur decay makes the series converge. Multiplying the series by $F^T$ and $F$ shifts its index, giving $S_K-F^TS_KF=Q_K$. The difference $H$ of two solutions obeys $H=(F^j)^THF^j\to0$, so the solution is unique. If $Q_K=0$, then $S_K=0$ even when $F$ is Schur; positive definiteness is not automatic.

## 2. Storage and strict slack

Rearrange the storage equality along each step, then sum:

$$\sum_{t=0}^{N-1}x_t^TQ_Kx_t=x_0^TSx_0-x_N^TSx_N-\sum_{t=0}^{N-1}x_t^TEx_t.$$

Since $S-F^TSF=Q_K+E\succ0$, the strict Lyapunov theorem gives Schur stability. Taking $N\to\infty$ yields $J\le x_0^TSx_0$. Conversely, solve $H-F^THF=I$ by its convergent series and use $S=S_K+\epsilon H$. Its storage residual is $\epsilon I$. For nonzero $x_0$, choose $\epsilon<(\gamma-J)/(x_0^THx_0)$. At $x_0=0$, both costs vanish, so any positive $\epsilon$ works for $\gamma>0$; do not write $J<x_0^TSx_0$.

## 3. Common storage

R2A gives $K=U_-G$ and $A+BK=X_+G$ for every exact compatible plant. Hence both $F$ and $Q_K$ are common, and the unique Lyapunov cost matrix and slack matrix $H$ above are common. This justifies the quantifier exchange. A noisy family need not have the same $F$, so plant-dependent Lyapunov solutions need not share one certificate. A common-storage LMI can then be conservative for robust performance.

## 4. LMI and dimensions

Let $C^TC=Q,D_c^TD_c=R,C^TD_c=0$, with $p$ output rows, and $Z_-=CX_-+D_cU_-$. Congruence by $Y$ gives

$$Y-(X_+\Theta)^TY^{-1}(X_+\Theta)-(Z_-\Theta)^T(Z_-\Theta)\succ0.$$

The Schur complement of $\operatorname{diag}(Y,I_p)$ produces the three-block LMI with sizes $n,n,p$. The independent initial-state inequality is equivalent to $[\gamma,x_0^T;x_0,Y]\succ0$. Here $Y\in\mathbb S^n$, $\Theta\in\mathbb R^{T\times n}$ and $X_-\Theta=Y$. Recover $G=\Theta Y^{-1}$ and $K=U_-\Theta Y^{-1}\in\mathbb R^{m\times n}$. Reverse the Schur complements to prove sufficiency, not merely a convenient parametrization.

## 5. Rank-deficient scalar

Compatibility gives $a=b+1/2$, so $F=1/2+b(1+k)$. Because $b$ is unrestricted, stability for every compatible plant forces $k=-1$. The resulting cost is the geometric series $2\sum_{t\ge0}(1/4)^t=8/3$. Strict thresholds are feasible exactly when $\gamma>8/3$. For $S=14/5$, the storage residual is $(3/4)(14/5)-2=1/10>0$, and $S<3$. Nevertheless $u_0=-1$ violates $|u|\le1/2$. Cost and safety are distinct.

## 6. Exact-optimality exception

With $K=0$, the state is $A^tx_0$. Since $QA=0$, every state penalty after time0 is zero, and the input penalty is zero. The total is the unavoidable $x_0^TQx_0$, which no other policy can improve because all terms are nonnegative. Schur $A$ satisfies the source's stabilizing convention; arbitrary $B$ need not be known. This proves the exceptional sufficiency. Theorem26's necessity uses common optimality for every $x_0$ and the stabilizing Riccati first-order conditions; a claim about one initial state or finite horizon is weaker and cannot inherit that necessity automatically.

## 7. Noisy reduction

Set $Y=S^{-1},L=KY,O=CY+D_cL,V=AY+BL$. The state inequality becomes $Y-V^TY^{-1}V-O^TO\succ0$. A first Schur complement gives $[G_Y,V^T;V,Y]\succ0$, and a second gives $G_Y\succ0$, $Y-VG_Y^{-1}V^T\succ0$. Thus

$$M=\operatorname{diag}\big(Y,-[Y;L]G_Y^{-1}[Y;L]^T\big)$$

is strictly positive on the graphs satisfying the data QMI. Original Theorem13 needs the lower-block sign/kernel conditions and generalized Slater. The selected noise model has $\Phi_{22}\prec0$ and nonempty consistency, supplying the required $N$ structure. It yields $M-\alpha N\succeq\operatorname{diag}(\beta I,0)$ for $\alpha\ge0,\beta>0$. Taking the Schur complement with $[Y,O^T;O,I]$ in reverse gives the five-block LMI. Finally $[Z,E^T;E,Y]\succeq0$ means $Z\succeq E^TSE$; $\operatorname{tr}Z<\Gamma^2$ gives the cost bound. Necessity is for the common-storage problem, not for arbitrary plant-dependent certificates.

## 8. Noisy scalar

For any nonzero $k$, unrestricted $b$ makes $a+bk$ unstable somewhere, so $k=0$. The largest cost is at $a=0.7$: $1/(1-0.49)=100/51$. With $S=99/50$, the smallest storage residual is $(99/50)(51/100)-1=49/5000$. The multiplier witness has $Y=50/99,L=0,Z=199/100,\alpha=7/2,\beta=1/1000$. Its reduced $2\times2$ matrix has positive diagonals and determinant; the remaining null row is permitted. Also $ZY-1>0$ and $Z<2$. This verifies the entire compatible strip. Equality to $100/51$ cannot meet a strict performance bound. At historical radius zero, generalized Slater fails, but the exact compatible set has a valid satisfactory controller; the implementation's scope rejection is not an impossibility result.

## 9. Four different costs

With no future forcing, initial-state cost is $x_0^TS_Kx_0$. For known channel $E$, squared $H_2$ norm is $\operatorname{tr}(E^TS_KE)$. Taking $E=x_0$ recovers the initial-state cost. For iid zero-mean unit-covariance future driving noise, the same trace is limiting expected per-step output energy; arbitrary covariance requires the corresponding channel scaling. Persistent noise generally makes infinite total expected cost diverge. $H_\infty$ instead bounds total output energy relative to adversarial input energy, with an initial storage term if $x_0\ne0$. None supplies robust state/input constraints without an additional argument.

## 10. Correct lower bound

From $J\le U$ and $\ell\le J^*$, negation gives $-J^*\le-\ell$. Add to get $J-J^*\le U-\ell$; take a matched-plant supremum, then optionally decouple it. A feasible baseline satisfies $J^*\le J_b$, so $J-J_b\le J-J^*$, the wrong direction for an upper certificate. The unconstrained causal finite-horizon LQR optimum is a legitimate lower bound for the same task restricted to feasible static gains, because its admissible policy set is larger. Changing the horizon or noise objective destroys this simple set-inclusion argument.

## 11. Two-plant minimizers

$u_0=k\in[-1,0]$ and $x_1\in[-1.1,1.1]$ prove feasibility for the whole gain class. The zero-mean noise has variance $1/300$, hence

$$J_a(k)=1+v+k^2+(a+k)^2=1+v+a^2/2+2(k+a/2)^2.$$

Thus $k_a^*=-a/2$. Absolute-cost quadratics cross at $-1/2$, where their upper envelope is minimized; the worst cost is $1.5+v$ and worst excess is $1/2$. Excess-cost quadratics cross at $-1/4$, where both equal $1/8$; the worst absolute cost is $1.625+v$. The decoupled upper-minus-lower value is $1.625+v-(1+v)=0.625$, five times the matched-plant excess $0.125$. This gap comes from losing dependence on the plant, not statistical estimation error.

## 12. Prior-art comparison

DS20 bounds robust SLS performance against true-plant unconstrained LQR using spectral identification-error and sensitivity bounds. LS24 compares uncertain closed-loop disturbance energy to a nominal noncausal oracle, reduced to robust $H_\infty$ analysis. MF24 compares to a plant-specific clairvoyant oracle with a finite-horizon scenario confidence guarantee and robust disturbance constraints. S1 instead has a fixed unknown plant, trajectory-derived uncertainty, plant-wise feasible static gains, finite-horizon expected cost and uniform validity at stopping. Each transfer needs explicit matching of these objects.

If an unsquared norm ratio is at most $1+5\zeta$, its squared-cost ratio is at most $(1+5\zeta)^2$, so relative quadratic excess is bounded by $10\zeta+25\zeta^2$. A different conjunction of assumptions is not itself novel: the application must need it, existing methods must have a documented limitation, and the proposed conclusion must exceed a routine composition. R2B establishes none of those prerequisites for a new contribution; focused supervisor review is the stopping recommendation.
