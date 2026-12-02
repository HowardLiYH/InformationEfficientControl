# Resolution of C*: the antipodal state-cost argument

Status, 2026-12-01: **locally proved; originality unresolved**. This is an internal reconstruction and challenge by the same research assistant, not external peer review. See the [provenance register](../../literature/MATHEMATICAL_PROVENANCE.md). The proof uses established Stein-equation algebra and convex perspectives; independently obtaining it does not make it new.

## Contract and notation

Let A be a fixed real Schur 2-by-2 matrix, b a fixed but unknown 2-by-1 actuator, and k a 1-by-2 static gain. The convention is u_t=k x_t and x_(t+1)=(A+bk)x_t. The initial second moment is E[x_0 x_0^T]=I; no stochastic process noise is present. Define

\[
 J_b(k)=\sum_{t=0}^{\infty}\operatorname{tr}\big[(I+k^Tk)(A+bk)^t((A+bk)^t)^T\big].
\]

The admissible gains stabilize every b in the uncertainty set S. The comparator J_b^* is each plant's own unconstrained known-plant LQR optimum with Q=I and R=1. Set C_0=J_b(0), independent of b, and

\[
 \Phi_S(k)=\sup_{b\in S}[J_b(k)-J_b^*].
\]

C* specifies S={b:||b||_2<=beta}, for any finite beta>=0. We prove the slightly more general case of any nonempty compact centrally symmetric S: b in S implies -b in S. No restriction of the ball to a sampled boundary, sign pair, or gain subclass is made.

## B1: exact state-only cost

For Schur F in R^(2-by-2), write tau=tr(F), delta=det(F), omega=F_12-F_21. The Jury inequalities imply h=1-delta>0 and s=1+delta>|tau|. Put D=h(s^2-tau^2)>0. Then

\[
 T(F):=\sum_{t\ge0}\|F^t\|_F^2
 =1+\frac{h+\omega^2/h}{s-\tau^2/s}. \tag{B1}
\]

Here is a direct verification that does not rely on an infinite-series rearrangement. Cayley–Hamilton gives F^2=tau F-delta I. Substitute this identity into W-FWF^T for

\[
 W=I+\frac{sFF^T-\delta\tau(F+F^T)+\delta^2sI}{D}.
\]

The result is I. The Stein solution is unique because F is Schur: the inverse of W -> W-FWF^T is the convergent series sum F^t(·)(F^t)^T. Thus this W is the state Gramian and T=tr W. Taking its trace yields

\[
 T=\frac{(1+\delta)(2+\|F\|_F^2)-2\tau^2}{D}.
\]

For F=[[a,c],[e,d]], ||F||_F^2=tau^2-2delta+(c-e)^2. Substitution and division by h s give (B1). The general symbolic Stein residual and both scalar identities were checked exactly in run 05. This is a check of the displayed algebra, not a substitute for the uniqueness argument.

## B2: quasiconvexity on rank-one affine families

The intuition is that opposite actuator signs cannot both reduce the state-only cost below their midpoint. Convexity of the cost is more than we need, and is false. Convexity of its sublevel sets is sufficient.

For a fixed gamma>=1, the positive denominator in (B1) gives the equivalent inequality

\[
 T(F)\le\gamma\quad\Longleftrightarrow\quad
 h+\frac{\omega^2}{h}+(\gamma-1)\frac{\tau^2}{s}
 -(\gamma-1)s\le0. \tag{B2}
\]

The function x^2/y is convex for y>0: its Hessian is

\[
 \frac{2}{y^3}\begin{bmatrix}y\\-x\end{bmatrix}
 \begin{bmatrix}y&-x\end{bmatrix}\succeq0.
\]

Consequently (B2) is convex in (tau,delta,omega) on the convex Jury domain h>0, s-tau>0, s+tau>0. Nonempty sublevels have gamma>=2 since T includes ||I||_F^2=2; lower sublevels are empty. This also handles gamma<1 without a sign mistake.

Now consider F(t)=F_0+tE with rank(E)<=1. Its trace and omega are affine. Its determinant is affine because the quadratic term is t^2 det(E)=0. The Jury-stable t values form an interval. Taking the affine preimage of (B2) proves that T(F(t)) has convex sublevel sets on this interval. More generally, for fixed b, all three invariants are affine in the entire row k in F=A+bk, so the stable gain domain and its state-cost sublevels are convex.

In particular, if A+bk and A-bk are Schur, then their midpoint A is Schur and

\[
 T(A)\le\max\{T(A+bk),T(A-bk)\}. \tag{B3}
\]

This is ordinary optimization quasiconvexity (Boyd–Vandenberghe, sections 3.1.5, 3.2.6 and 3.4.1), not the different notion called quasiconvexity in the calculus of variations. We do not assert convexity or quasiconvexity of the complete LQR objective with its gain-dependent input term.

## B3: exact minimax regret and strictness

**Theorem.** Under the contract above, for every admissible k,

\[
 \boxed{\Phi_S(k)\ge\Phi_S(0)+\|k\|_F^2},\qquad
 \min_k\Phi_S(k)=C_0-\min_{b\in S}J_b^*. \tag{B4}
\]

Thus k=0 is the unique minimizer, including beta=0. In particular C* is true under its exact assumptions.

**Proof.** First, (A,b) is stabilizable for every b because A itself is Schur. With Q,R positive definite, the stabilizing Riccati solution and J_b^* are continuous in b. One way to verify continuity is to differentiate the Riccati residual: its derivative in P is the invertible closed-loop Stein operator. Local implicit-function neighborhoods cover the compact set S. Therefore a comparator minimizer b_* exists. Also J_-b^*=J_b^*: replacing every control action by its negative leaves the state trajectory and its quadratic input cost unchanged.

Choose the pair b_*,-b_* only as witnesses inside the original set S. Both closed loops are stable for an admissible k. At time zero the input cost for either plant equals tr(k^Tk)=||k||_F^2. Every subsequent input cost is nonnegative. Applying (B3),

\[
 \max\{J_{b_*}(k),J_{-b_*}(k)\}
 \ge \max\{T(A+b_*k),T(A-b_*k)\}+\|k\|_F^2
 \ge C_0+\|k\|_F^2.
\]

The two comparators are equal, so subtracting their common value gives

\[
 \Phi_S(k)\ge C_0-J_{b_*}^*+\|k\|_F^2
 =\Phi_S(0)+\|k\|_F^2.
\]

Zero is admissible and attains the stated value. If k is nonzero the last term is positive. This proves both optimality and uniqueness. No exchange of min and max, cost convexity, first-order stationarity, or worst-boundary-regret assumption is used. QED.

## What the theorem settles and what it does not

The conjecture concerns a price of unresolved actuator information at deployment. If A is known and one exact transition with scalar u!=0 is available, b=(x_+-Ax)/u identifies the entire actuator. Therefore this theorem establishes neither a difficult sample-complexity problem nor an operational excitation bottleneck.

The theorem does not cover general multi-input perturbations, arbitrary state/initial weights, process-noise accumulated infinite cost, constrained MPC, nonlinear learned latents, or adaptive controllers that acquire information while controlling. These exclusions are mathematical domain limits, not proposed modifications to manufacture a learning advantage. No extension is implemented here.
