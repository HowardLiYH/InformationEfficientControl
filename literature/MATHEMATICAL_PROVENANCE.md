# Mathematical provenance register

Permanent requirement: [governance](../governance/MATHEMATICAL_PRIOR_ART_REQUIREMENT.md). Updated 2026-12-01. Each entry separates correctness from originality. “Independent” below means a separate internal derivation, not independent researchers. No entry is a verified new contribution. Source locations and access limits are detailed in the [R3B audit](R3B_NOVELTY_ASSESSMENT.md).

## P01 — D9 actuator Gram comparison

Statement: for Schur A, Q,R=rho I positive, any ||B||_2<=beta and any beta-coisometry Bbar, P_Bbar^*<=P_B^*. Assumptions include m>=n for the coisometry, beta>0; beta=0 is trivial. Ingredients: minimum-energy realization of a virtual force, finite-horizon dynamic programming, monotone Riccati limits. Closest foundations: Lancaster–Rodman, comparison chapter 13 (not fully proof-read here); the repository's accepted LQR foundations. Existing theory implies the conclusion. Independent proof: virtual-force argument in the R3B audit, different from R3A's inverse-order route. Category: **standard consequence**. Novelty uncertainty: none claimed. Significance: identifies every full coisometry as an optimistic comparator.

## P02 — D9 alignment

Statement: for any H in R^(n-by-n) and K in R^(m-by-n), m>=n, there exists B0 in R^(n-by-m) with B0 B0^T=I and HB0K positive semidefinite. Ingredients: polar/SVD factorization, compactness. References: Higham 1986 Thm1.1, section2.1 equations(2.1)–(2.3), section6.1; Bhatia–Jain–Lim 2017 equations(8)–(9), p.5, and Bhatia textbook ch.4. Prior results imply this weighted polar construction. Independent proof: full-column K with possibly singular H, then compact limit for deficient K; written in the audit. Category: **standard consequence**. Significance: adversarial alignment; not a novel geometric-mean lemma.

## P03 — D9 full-actuation regret

Statement: under Schur A, Q,M positive, R=rho I, m>=n and the full spectral actuator ball, Phi(K)>=C0-c_beta+rho lambda_min(M)||K||_F^2. Ingredients: P01–P02 and telescoping the Lyapunov residual. References: P01–P02; standard LQR cost-difference identity, Fazel 2018 main Lemma6 and supplement Lemmas10/12 (accepted R3A audit); status-quo comparison in R3B audit. No inspected source directly states the complete same-contract conclusion. Independent proof: alternate ordering, polar and telescoping chain. Category: **independently derived specialization**. Originality uncertainty remains for the assembly. Significance: exact radius for fully actuated symmetric uncertainty, not an information-acquisition theorem.

## P04 — D10 small-radius optimality and quantitative sufficient radius

Statement: fixed Schur A, Q,M positive, R=rho I and any input dimension admit beta0>0 such that zero uniquely minimizes full-ball regret for beta<=beta0. A sufficient beta0 satisfies (A1) in the audit, with L,C defined there. Ingredients: convolution/small gain, Neumann inverse, parallelogram identity, B=0 coercivity, performance difference. Closest references: Mania–Tu–Recht 2019 Lemma3 and local perturbation results; Boyd–Vandenberghe sections3.1–3.2 for the original strong-convexity route. Established ingredients imply the displayed sufficient conditions; no new perturbation technique. Independent proof: written alternative avoiding Hessian arguments; original compact-uniform Hessian proof also audited. Category: **independently derived specialization**. No optimal threshold or uniform near-instability claim. Significance: explicit conservative sufficient radius replaces an existential step.

## P05 — D11 spectral asymptotics

Statement: r_beta=(beta^2/rho) sum_(i<=min(n,m)) lambda_i(P0 A W A^T P0)+O(beta^4), W-AWA^T=M, under P04's fixed parameters. Ingredients: analytic Riccati implicit function, invertible Stein operator, uniform Taylor bound, Ky Fan variational principle. References: Sun2004 section2 and section3.2 equations(3.7)–(3.10); Liu2026 AppendixA.1 Lemma2; Sun1998 and Lancaster–Rodman ch.14 located but not full-proof-read. Standard sensitivity machinery implies the expansion after specialization; the minimax interpretation also uses P04. Independent proof: derivative in epsilon=beta^2, rather than R3A's performance-difference expansion; numerical fourth-order scaling checked. Category: **independently derived specialization**. Significance: identifies leading control-relevant actuator directions. Novelty not claimed.

## P06 — D13 and D14

D13 statement: A=aI+cJ, a^2+c^2<1, Q=qI,M=I,R=rho, one actuator in a full ball: zero uniquely minimizes regret at every finite radius. Ingredients: rotational invariance, actuator rescaling and P03's residual idea; now also implied by P09 with scalar weights. Category: **independently derived specialization**, locally proved, no separate novelty claim.

D14 statement: robust stability over the whole two-state actuator ball is exactly the three strict inequalities in the R3B audit. Assumptions: real A, scalar input, static gain, closed Euclidean ball. Ingredients: classical second-order Jury/Hurwitz equivalence, affine rank-one determinant and norm support function. Prior theory implies the statement. Alternative proof: bilinear unit-disk/half-plane transform; extrema tested directly. Category: **standard consequence**. Significance: a complete stability certificate, not a regret certificate.

## P07 — B1 exact two-state state cost

Statement: T(F)=1+[1-delta+omega^2/(1-delta)]/[1+delta-tau^2/(1+delta)] for real Schur F, tau=tr F, delta=det F, omega=F12-F21, Q=M=I. Ingredients: Cayley–Hamilton and unique Stein solution. Closest literature: classical Lyapunov/Stein and H2 Gramian identities; no claim of discovering a new norm formula. Existing linear algebra implies it. Independent proof: explicit W residual and trace manipulation; exact symbolic identity and direct Stein checks. Category: **standard consequence**. Significance: exposes the perspective structure missed by the Hessian route.

## P08 — B2 rank-one quasiconvexity

Statement: on any stable rank-one affine matrix line, T of P07 has convex sublevels; for fixed b, the stable row-gain domain and {k:T(A+bk)<=gamma} are convex. Exact sublevel inequality is (B2) in the proof. Assumptions: two real states, Q=M=I, fixed b or rank-one line, strict Schur domain. Ingredients: P07, determinant affinity, quadratic-over-linear convexity. References: Boyd–Vandenberghe section3.1.5 p.73, section3.2.6 p.89 Example3.18, section3.4.1 pp.95–96; classical second-order H2 literature still requires a broader historical equivalence check. Established perspective theory implies the conclusion once P07 is supplied. Independent proof: complete, exact algebra checked. Category: **independently derived specialization**. Originality unresolved; no theorem promotion. Significance: supplies the precise antipodal inequality without false convexity.

## P09 — C* and compact symmetric extension

Statement: for Schur two-state A, Q=M=I,R=1, nonempty compact centrally symmetric single-actuator set S, every common stabilizing static k satisfies Phi_S(k)>=Phi_S(0)+||k||^2 and zero uniquely attains C0-min_S J_b^*. Ingredients: P08, opposite-sign oracle equality, Riccati continuity/compact attainment, initial input cost. References: P05/P08; Montiel Olea et al.2026 Proposition2 and AppendixA.1/C.8–C.9 compared at theorem level, not equivalent. No inspected theorem directly implies the whole conclusion without this assembly. Independent proof: B1–B4, including zero radius, non-controllability, interior actuators and strictness. Category: **independently derived specialization**. Originality and external correctness review remain open. Significance: resolves the exact finite-radius conjecture, without claiming operational acquisition difficulty.

## P10 — consequences and coordinate extension

Statements: (i) r_beta=C0-c_beta is nondecreasing and 0<=r_beta<=C0-2; an oracle minimum can be placed on the actuator boundary; (ii) epsilon-minimax gains necessarily have ||k||<=sqrt(epsilon); (iii) Q positive, M=mu Q^-1 and R=rho>0 yield the gap rho tr(kMk^T) on compact symmetric sets. Ingredients: actuator rescaling, initial penalty, P09 and y=Q^(1/2)x. Prior: standard quadratic coordinate changes and P09. All independently written in FINITE_RADIUS_ANALYSIS and STRUCTURAL_CHARACTERIZATION. Category: **standard consequence**; no novelty uncertainty promoted. Significance: clarifies what extends and what does not. Boundary statement concerns the oracle minimum only.

## P11 — disproved convexity and failed routes

Statement refuted: every two-state single-actuator LQR cost is convex along a stable gain line. Assumptions and exact matrices: CE-B1 in COUNTEREXAMPLES; j''(0)=-2952787509819918688476684700342/46313073301407140882709968913. Ingredients: P07's weighted Gramian and differentiated Stein equations. Closest references: general LQR nonconvexity (Fazel2018); that general result does not by itself supply this precise two-state rank-one example. Independent status: exact rational calculation agrees with a separate Stein derivative; full-ball Jury margins positive. Category: **disproved conjecture**. No originality claim for the witness. The unrestricted nonnegative-even-numerator premise also failed numerically; that exploratory evidence is not promoted to a universal theorem.

## P12 — one-transition identification

Statement: known A, exact state pair (x,x_+) and scalar u!=0 imply b=(x_+-Ax)/u. Assumptions are essential; no observation noise or unknown drift. Established ingredient: solving a linear equation, classical system identification. Category: **established**. Independently checked by substitution. Existing mathematics completely answers this identification question. Significance: prevents overstating the deployment-regret theorem as a sample-complexity result.

## Frozen earlier mathematics

The exact statements, assumptions and references for R1/R2A/R2B remain in their accepted proof-dependency matrices and source registers; R3A D1–D8/D12 and the linear-representation appendix retain their original taxonomy. They are indexed, not silently reclassified as new. See [R2A proof map](../mathematics/R2A/PROOF_DEPENDENCY_MATRIX.md), [R2B proof map](../mathematics/R2B/PROOF_DEPENDENCY_MATRIX.md), [R3A register](../mathematics/R3A/CONJECTURE_REGISTER.md), and [representation appendix](../mathematics/R3A/LINEAR_REPRESENTATIONS.md). A future substantive use must add a concrete application-specific provenance entry. ApplicationBridge has its own branch and must maintain this permanent requirement independently.
