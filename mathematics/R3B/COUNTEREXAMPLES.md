# Counterexamples and unsuccessful proof routes

All accepted R3A counterexamples and invalid numerical runs remain unchanged. This file records R3B's failed routes; none is a counterexample to C*.

## CE-B1: rank-one convexity is false

Take the exact rational matrices

\[
 A=\begin{bmatrix}-91/100&-219/100\\1/50&-4/25\end{bmatrix},\quad
 b=\begin{bmatrix}-8\\31/10\end{bmatrix},\quad v=\begin{bmatrix}-3/50&-1\end{bmatrix}.
\]

For j(t)=J_b(tv) with Q=M0=I and R=1, exact rational differentiation gives

\[
 j''(0)=\frac{-2952787509819918688476684700342}{46313073301407140882709968913}<0
 \quad(\text{approximately }-63.7571057011).
\]

The three Jury margins for A are 4053/5000, 11297/5000 and 597/5000. The actuator belongs to the beta=9 ball. At |t|=1/1000 the squared D14 margins (left side squared minus right side squared) are, in the same order,

`16425579634407/25000000000000`, `127615786821607/25000000000000`, and `356307867207/25000000000000`, all strictly positive. Thus the example is inside an open neighborhood of gains stabilizing the **entire** ball, not a numerical artifact at an unstable plant.

Run 05 independently matches the rational-cost derivative to differentiated Stein equations. Run 06 checks that the mean of the two endpoint costs is below the midpoint cost, while their maximum exceeds it. Convexity controls the mean; quasiconvexity controls the maximum. Confusing these would invalidate the minimax proof. The counterexample's classification is **disproved conjecture** for convexity; no originality claim is made for a nonconvexity example in LQR.

## Other retained attempts

1. **Nonnegative even numerator coefficient.** Run 01 tested 4,000 random directions and found 209 negative coefficients in its algebraic sign-pair route. Some pairs were unstable, so this only refutes the unrestricted coefficient premise; it is not a full-ball regret counterexample. The script records the best negative witness and 20 retained examples. Its compact `negative_H` list can repeat the running-best witness, so use `negative_H_count` and the per-trial rows for the count, not that list as 20 distinct witnesses.
2. **Antipodal cost decrease.** Run 02 tested 6,000 stable-ray cases and found no simultaneous improvement at opposite signs. This was inconclusive numerical evidence before B2. Run 02 also examined 270 active-oracle curvature configurations with approximate angular minimizers. No negative envelope curvature was found; these calculations do not establish global optimality.
3. **Rank-one Hessian positivity.** Run 03 found seven negative state-cost second derivatives in 12,000 trials, but none in the tested directions tangent to a cost level. This motivated quasiconvexity. No finite sample proves that property; B2 does.
4. **Direct bordered-Hessian factorization.** Run 04 produced a large exact expression without a transparent sign proof. The factorization is retained as an unsuccessful route. Established quadratic-over-linear convexity resolved the obstacle more simply.

R3A's exact two-input sign-pair example remains a valid warning: symmetry alone does not imply zero is minimax. Its BK can have rank two; the determinant ceases to be affine on the connecting line. It does not contradict B2–B4.
