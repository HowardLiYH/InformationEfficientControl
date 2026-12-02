# Finite-radius analysis

The [proof](CONJECTURE_PROOFS.md) resolves C* without computing the oracle-minimizing actuator direction. This avoids the earlier obstacle: a direction that raises achieved cost need not minimize the comparator. Quasiconvex state-cost sublevels permit using the comparator-minimizing direction itself, choosing its adverse sign without changing its oracle value.

## Exact cost and domain

For any positive semidefinite state-stage matrix S and Schur two-state F, with initial second moment I, let tau=tr F, delta=det F and D=(1-delta)((1+delta)^2-tau^2). Then

\[
 J(F,S)=\frac{[(1+\delta)-(1-\delta)\tau^2]\operatorname{tr}S
 +(1+\delta)\operatorname{tr}(SFF^T)-2\delta\tau\operatorname{tr}(SF)}{D}.
\]

This follows by tracing the exact Gramian in B1 against S. Substituting S=I+k^Tk evaluates the actual LQR cost. It is useful for checks and interval evaluation, but a small denominator near instability can still cause floating cancellation. The tests compare it to an independently solved Stein equation. D14's three strict inequalities give the entire robust gain domain; no actuator grid is needed for this stability certificate.

## First and second order

At k=0, P0-A^TP0A=I and W0-AW0A^T=I. The achieved-cost derivative in direction v is 2 tr(v^T b^T P0 A W0); the comparator does not depend on k. Opposite b signs give opposite derivatives, so stationarity of the maximum alone says little.

For E=bv, differentiation gives

\[
 P_1-A^TP_1A=E^TP0A+A^TP0E,
\]
\[
 P_2-A^TP_2A=2v^Tv+2E^TP0E+2E^TP_1A+2A^TP_1E.
\]

These are standard differentiated Stein equations, not new sensitivity results. They generated the local-curvature challenges. The exact negative-curvature example in [COUNTEREXAMPLES](COUNTEREXAMPLES.md) shows that neither state-only cost nor full LQR cost needs to be convex along a rank-one line. The successful proof uses sublevels instead of Hessian positivity. The large bordered-Hessian symbolic factorization from run 04 is preserved; it was not a sign certificate and is superseded by the perspective argument.

## Value, bounds and actuator radius

Let c_beta=min_(||b||<=beta) J_b^*. B4 gives the exact minimax value r_beta=C0-c_beta. The oracle minimum can be attained on the boundary for beta>0: increasing actuator length permits reproducing the same state force using no more input effort. This statement is about the **oracle minimum**, not the location of the worst regret of an arbitrary nonzero gain. All numerical checks of arbitrary gains included interior actuator radii.

Since every LQR cost contains the initial state penalty, 2<=c_beta<=C0, so 0<=r_beta<=C0-2. The value is nondecreasing in beta. D11 sharpens its small-radius behavior to r_beta=beta^2 lambda_max(P0 A W0 A^T P0)+O(beta^4). These are established comparison/sensitivity consequences. No closed scalar formula for c_beta for arbitrary A is claimed.

For any epsilon>=0, B4 implies a necessary condition for epsilon-minimax deployment: ||k||_F<=sqrt(epsilon). It is not a sufficient condition without further stability and sensitivity bounds. This gives a concrete control consequence of the unidentified actuator symmetry.

## Certification policy

The bounded searches attempted to falsify a stronger antipodal inequality and explored active-oracle curvature. No C* counterexample candidate survived even the exploratory stage. Consequently no candidate needed a full-ball interval regret upper bound. After the analytic proof, a separate numerical optimization campaign was unnecessary. The universal result rests on B1–B4; finite-grid observations remain descriptive. If this proof were later refuted, the searches alone would leave C* unresolved.
