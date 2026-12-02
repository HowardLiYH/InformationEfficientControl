# Independent reconstruction of R3A D9–D11 and D13–D14

This is an alternative internal proof audit, not an independent author or external referee. The accepted R3A text at `9aee459ad54eeafb22d2b3be9719fa84fc1e3f86` remains unchanged. No incorrect theorem among these five was found. Their standard ingredients are now attributed more explicitly; rank-deficient extensions and uniformity are supplied below.

## D9: Gram ordering, alignment and cost residual

Let A be Schur, Q,M positive definite, R=rho I, rho>0, and m>=n. Let P0 solve P0-A^TP0 A=Q and C0=tr(P0 M). The actuator uncertainty is ||B||_2<=beta.

**Alternative ordering proof.** A beta-coisometry Bbar satisfies Bbar Bbar^T=beta^2 I. For any virtual force v=B u produced by a feasible B, Bbar can reproduce v using ubar=Bbar^T v/beta^2, with ||ubar||^2=||v||^2/beta^2<=||u||^2. Thus every finite-horizon trajectory achievable with B can be matched with no greater input cost using Bbar. Dynamic programming and the increasing finite-horizon limit give P_Bbar^*<=P_B^*. Beta=0 is handled directly. This is an established optimal-control comparison, independent of the original inverse-monotonicity calculation.

**Alternative alignment proof.** Set H=A^TP0 and G=K^TK. First suppose K has full column rank; H may already be singular. Write K=U G^(1/2), U^TU=I. Take a square orthogonal polar factorization

\[
 H^T G^{-1/2}=O P,\qquad O^TO=I,\ P\succeq0.
\]

An orthogonal O exists even for singular H by extending the singular vectors in the SVD. Define B0=O U^T. Then B0 B0^T=I and

\[
 HB0K=HO G^{1/2}=G^{1/2}P G^{1/2}\succeq0.
\]

The middle equality follows by transposing the polar factorization: G^(-1/2)H=P O^T. For rank-deficient K, approximate K by full-column-rank K_j. The compact set {B:BB^T=I} has a convergent subsequence B_j -> B0; multiplication and the closed positive-semidefinite cone give HB0K>=0. This limit is an existence proof; it does not justify replacing inverses with pseudoinverses in the original formula.

Higham (1986), Theorem 1.1 and section 2.1 equations (2.1)–(2.3), already supply the polar/SVD construction. Section 6.1 connects it to orthogonal Procrustes. For nonsingular H the original symmetric factor S is exactly the matrix geometric mean G#(HH^T), characterized by S G^-1 S=HH^T; see Bhatia–Jain–Lim (2017), equations (8)–(9), and their pointer to Bhatia's textbook chapter 4. **The alignment lemma is a standard consequence, not a new matrix-analysis theorem.**

**Alternative residual proof.** For B=beta B0 and F=A+BK, form

\[
 E=Q+\rho K^TK+F^TP0F-P0
 =\rho K^TK+K^TB^TP0BK+HBK+(HBK)^T\succeq\rho K^TK.
\]

Sum x_t^T E x_t to a finite horizon. The P0 terms telescope. Schur stability sends the terminal expected quadratic term to zero, leaving J_B(K)-C0=sum E[x_t^T E x_t]>=rho tr(K^TK M). Ordering makes every coisometry a comparator minimizer, with common value c_beta. Thus

\[
 \Phi(K)\ge C0-c_\beta+\rho\lambda_{\min}(M)\|K\|_F^2.
\]

This confirms D9 including singular A and deficient K. The minimax assembly is an independently derived specialization; originality beyond the standard ingredients remains unresolved.

## D10: an alternative small-gain proof with a conservative explicit radius

This proof avoids claiming that symmetry alone implies optimality and avoids depending on unquantified strong convexity. Let W solve W-AWA^T=M, m0=lambda_min(M), and

\[
 L=\sqrt{\kappa_2(Q)}\sum_{j\ge0}\|A^j\|_2<\infty,\quad
 C=\|W\|_2(\rho+\|P0\|_2)\|P0\|_2^2\|A\|_F^2/\rho^2.
\]

For A!=0 choose any beta0>0 satisfying all four strict inequalities

\[
 \beta_0<1,\quad L\beta_0<1,\quad
 2C0 L^2\beta_0^2<\rho m0,\quad
 C\beta_0^2<\rho\lambda_{\min}(W). \tag{A1}
\]

Such a beta0 exists. These constants are conservative, not an optimal threshold. For A=0, zero feedback attains the unavoidable initial state cost and is uniquely minimax for every beta because of the initial input penalty.

For ||K||_F<=1, transform each state sequence by Q^(1/2) and represent the initial ensemble by columns of M^(1/2). The causal convolution operator

\[
 (T Z)_t=\sum_{s<t}Q^{1/2}A^{t-1-s}BKQ^{-1/2}Z_s
\]

has induced sequence norm at most eta=L beta ||K||_F<1, by the convolution triangle inequality. Under opposite actuator signs the state sequences are Z_+=(I-T)^-1 Z0 and Z_-=(I+T)^-1 Z0. Their mean is Y=(I-T^2)^-1 Z0. The parallelogram identity gives

\[
 \tfrac12(\|Z_+\|^2+\|Z_-\|^2)\ge\|Y\|^2
 \ge C0/(1+\eta^2)^2\ge C0(1-2\eta^2).
\]

Both input costs include rho tr(K M K^T) at time zero. Consequently the mean achieved cost is at least C0+[rho m0-2C0 L^2 beta^2]||K||_F^2. Apply this at an oracle-minimizing B and -B, whose comparators agree, to establish strict minimax optimality inside the unit gain ball.

For ||K||_F>1, the plant B=0 gives Phi(K)>=rho lambda_min(W)||K||_F^2. Meanwhile P_B^*<=P0, ||K_B^*||_F<=beta ||P0||_2 ||A||_F/rho, and the standard LQR performance-difference identity evaluated at K=0 gives Phi(0)<=C beta^2 for beta<=1. The last inequality in (A1) excludes every gain outside the unit ball. The bound uses ||P0||_2||A||_F, **not** the unjustified inference ||P_B A||_F<=||P0 A||_F from Loewner order.

The original R3A proof also survives audit: the cost Hessian at (B,K)=(0,0) is uniformly positive, continuity on a fixed compact neighborhood supplies a common positive lower bound for every sufficiently small B, and an even strongly convex supremum is minimized at zero there. The B=0 coercivity argument is essential to exclude distant gains. Neither proof is uniform as A approaches instability.

## D11: direct Riccati differentiation rather than the original cost-difference route

Write B=beta G, ||G||_2<=1, epsilon=beta^2. The Riccati residual is

\[
 P-Q-A^TPA+\epsilon A^TPG(\rho I+\epsilon G^TPG)^{-1}G^TPA=0.
\]

At epsilon=0 its derivative in P is the Stein operator S(X)=X-A^T X A, invertible because A is Schur. The implicit-function theorem gives

\[
 P_{\beta G}^*=P0-\beta^2Y_G+O(\beta^4),\qquad
 Y_G-A^TY_G A=\rho^{-1}A^TP0GG^TP0A. \tag{A2}
\]

Why is the remainder uniform? Parameterize by the small symmetric matrix D=BB^T/rho instead of independently selecting neighborhoods for each G. The inverse form P-Q-A^T(P^-1+D)^-1 A=0 is analytic near (P0,0), P0 positive definite. A single finite-dimensional neighborhood has bounded second derivatives. Since ||D||=O(beta^2) uniformly in G, Taylor's remainder is uniformly O(beta^4). The nearby gain is Schur by continuity and the stabilizing solution is unique, so this local analytic branch is the relevant LQR branch.

Taking traces in (A2) against M and using W-AWA^T=M gives

\[
 \operatorname{tr}(Y_G M)=\rho^{-1}\operatorname{tr}(G^T P0 A W A^T P0 G).
\]

Maximizing this quadratic form under ||G||_2<=1 gives the sum of the largest d=min(n,m) eigenvalues (the established Ky Fan variational principle). D10 identifies zero as the minimax gain at sufficiently small beta, hence

\[
 r_\beta=\frac{\beta^2}{\rho}\sum_{i=1}^{d}\lambda_i(P0 A W A^T P0)+O(\beta^4).
\]

This is an independently derived specialization of classical Riccati sensitivity and spectral optimization. It is not a new perturbation theorem. Sun (2004), section 2's invertible periodic Stein operator and section 3.2 equations (3.7)–(3.10), provide the same established linearization ingredients in a broader setting; constant periodic coefficients specialize to the time-invariant operator. Sun (1998) and Lancaster–Rodman chapter 14 were located but their complete proofs were not accessible in this audit. Liu (2026), Appendix A.1 Lemma 2, explicitly differentiates the optimal Bellman and stationarity identities. Our self-contained differentiation avoids claiming to have verified an inaccessible theorem.

## D13: planar rotation and contraction

For A=aI+cJ, J=[[0,-1],[1,0]], a^2+c^2<1, Q=qI, M=I and R=rho, rotations commute with A and map actuator directions into one another. The optimal comparator is consequently constant on each actuator sphere. Increasing actuator magnitude cannot increase its optimal cost because it can reproduce the same force using less input effort. Choose a sphere direction so A^TP0 b is a nonnegative multiple of k^T (A=0 is trivial). The same telescoping residual as in D9 proves zero is uniquely minimax. This confirms the original group-invariance proof. B4 now supplies an independent stronger proof in two states with one actuator, after scaling Q and R.

## D14: Jury conditions via a different stability transformation

For the polynomial z^2-tau z+delta, substitute z=(1+s)/(1-s) and clear (1-s)^2. The transformed quadratic is

\[
 (1+\tau+\delta)s^2+2(1-\delta)s+(1-\tau+\delta).
\]

The unit disk maps to the open left half-plane. The real quadratic Hurwitz criterion requires its three coefficients to have the same positive sign; they cannot all be negative since their sum is four. Thus Schur stability is equivalent to 1-delta>0 and 1±tau+delta>0, with strictness excluding roots at ±1.

For F=A+bk, trace(F)=trace(A)+kb and det(F)=det(A)+k adj(A)b, including singular A. Minimizing the three affine inequalities over ||b||<=beta uses the Euclidean support function. The exact domain is

\[
 1-\delta_A>\beta\|k\operatorname{adj}A\|_2,\quad
 1-\tau_A+\delta_A>\beta\|k(\operatorname{adj}A-I)\|_2,\quad
 1+\tau_A+\delta_A>\beta\|k(\operatorname{adj}A+I)\|_2.
\]

This is a standard consequence of classical Schur/Jury and rank-one determinant identities. Strict inequalities matter: equality gives a marginal plant in the closed ball. It certifies stability, not a finite-grid bound on worst regret.
