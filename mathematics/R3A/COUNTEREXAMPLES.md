# R3A counterexamples and unsuccessful attempts

These records distinguish mathematical refutations from numerical artifacts. All formulas use the contract and sign convention in [DERIVATIONS](DERIVATIONS.md).

## CE1 — “Non-identification forces a positive uniform regret gap”: false

With $A=aI_n$, unknown unrestricted $B$, $Q=qI,R=\rho_u I,M_0=I$, D6 gives $r_\infty=\min(n,m)qa^2/(1-a^2)$. The unidentified actuator family has infinite diameter, yet the radius tends to zero as $a\to0$ and is exactly zero at $a=0$. This does not refute I20's exact optimality theorem; its exceptional zero-drift case is included there. Refined conclusion: near-optimality is task-sensitive, not equivalent to parameter identification.

## CE2 — “The optimistic compatible optimum is always the initial penalty”: false

Take $n=2,m=1,a=1/2,q=\rho_u=1$. The optimum infimum over arbitrary actuators is $7/3$, greater than the initial penalty $2$. The missing $1/3$ is unavoidable uncontrolled-mode cost. The common-controller cost is $8/3$, so the exact regret radius is $1/3$, whereas subtracting only the initial penalty gives $2/3$. This is an exact example, not a solver gap. More generally the crude-bound ratio is $n/\min(n,m)$.

## CE3 — “Small parameter or optimal-gain diameter uniformly implies small regret”: false

Use the scalar family $a=1-t^4$, $|b|\le t^5$, $Q=R=M_0=1$. D7 proves the whole optimal-gain set is $O(t)$ while $r\sim1/(8t^2)$. Both parameter and gain diameters shrink; regret diverges. The stability margin vanishes. A valid local upper bound must retain the nominal stability and dynamic-sensitivity constants. This is consistent with established certainty-equivalence bounds, not a contradiction of them.

## CE4 — “Zero expected excess implies the optimal value matrices agree” without full support: false

Let $A=\tfrac12I_2$, $B=(0,1)^T$, $Q=I_2,R=1$, and $M_0=\operatorname{diag}(1,0)$. Zero feedback is optimal on the supported first-state initial conditions, but suboptimal on the second state. Thus $\operatorname{tr}[(P_0-P^*)M_0]=0$ while $P_0-P^*\ne0$. This tests the trace-to-matrix step in D2, not the complete unrestricted-data theorem. The positive-definite initial second moment cannot be dropped silently.

A different limitation is structural: an unknown actuator on a decoupled memoryless state can be irrelevant even when another known state has nonzero drift. The structured-family example in Liu's controller-identifiability preprint §6.3 is attributed prior art, not our discovery. D2's unrestricted compatible-set criterion must not be transferred to such priors.

## CE5 — “Sign symmetry of actuator uncertainty makes zero feedback minimax”: false

This attempted proof would have used $\phi(K)=\phi(-K)$ to conclude minimization at zero. Evenness alone does not imply convexity or global minimality.

An exact refutation uses $A=rJ$, $J=\left[\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right]$, $Q=R=M_0=I_2$, and the two-plant prior $B\in\{I_2,-I_2\}$. For $K=\operatorname{diag}(k,-k)$, direct multiplication gives $(A\pm K)^2=(k^2-r^2)I$. Consequently both closed loops are Schur when $|r^2-k^2|<1$. The stage matrix is $(1+k^2)I$, and the squared Frobenius norms of the even and odd powers sum as a geometric series:

$$J_{\pm I}(K)=\frac{2(1+k^2)(1+r^2+k^2)}{1-(r^2-k^2)^2}.$$

At $r=9/10,k=1/5$, this cost is $38480/4071$, strictly less than the zero-gain cost $200/19$. The two plants have identical known-plant optimum costs because changing the sign of $B$ only changes the sign of the optimal gain. Subtracting those equal comparators preserves the strict improvement. Thus nonzero feedback beats zero in worst regret.

This is **not** a counterexample to (C*), nor to D9: its uncertainty set omits almost every actuator orientation in the full norm ball. The refinement is to use the actual geometry of the full ball. D9 exploits a coisometry; D10 adds local strong convexity; D13 exploits planar rotational invariance.

## F1 — Extend isotropic SVD diagonalization to arbitrary drift: failed step

An actuator SVD rotates the state coordinates. Unless the drift and task weights have the required symmetry, that rotation does not preserve their matrices, so the scalar Riccati modes do not decouple. The failed proof is not repaired by assuming simultaneous diagonalization without scientific reason. D9 replaces it with matrix ordering and an alignment lemma. D13 retains only the legitimate planar rotational symmetry.

## F2 — Extend the full-actuation proof to one actuator: unresolved step

D9 needs a comparator-minimizing plant that also makes $A^TP_0BK$ positive semidefinite. Underactuation prevents $BB^T=\beta^2I$ and destroys direction-independent comparator cost in a general drift. Picking a favorable direction and then rotating it is invalid. For $n=2,m=1$, a possible approach is to compare the cost of an aligned actuator with the increase in its own oracle cost; no bound closing that difference was derived in R3A. The conjecture remains (C*), not a theorem.

## F3 — Numerical “counterexample” invalidated by a Riccati reference failure

Runs 01 and 02 appeared to favor nonzero feedback for a triangular drift. Refinement produced contradictory values. Run 03 isolated the cause:

- $A=\left[\begin{smallmatrix}.8&2\\0&-.5\end{smallmatrix}\right]$, $b=(-.05,.05\sin\pi)^T$.
- The default balanced DARE routine returned a value-matrix trace near $4.6124$ with residual about $4.2963$.
- Direct Lyapunov evaluation of its recovered gain gave about $10.34077$; unbalanced DARE and a 200-step Riccati iteration agreed at that value.

The nearly zero second actuator component triggered this runtime-specific numerical problem. The apparent regret improvement was not mathematical evidence. The original scripts, source fingerprints, candidate gains, unsuccessful optimizations and raw logs are retained; the two exploratory runs are classified **invalid for scientific inference**. This is a local numerical diagnostic, not a universal statement about SciPy balancing.

Run 04 repeats the same 18 cases with each Riccati reference checked against its residual and direct recovered-gain Lyapunov cost. No improvement exceeded $2.8\times10^{-13}$. This is consistent with (C*) but proves neither global gain optimality nor continuum plant coverage. Runs 05–06 check the analytical formulas and the numerical-reference regression. See [results](../../results/R3A/README.md).

## F4 — Replace global minimax analysis with first-order stationarity: insufficient

D12 proves that zero is stationary for every full sign-symmetric actuator ball: the active gradients occur in opposite pairs. Therefore a local method stopping near zero is weak evidence for global optimality. A nonlocal proof or certified continuum counterexample is needed for (C*). This limitation explains the finite search; it does not justify running an unbounded optimization campaign.
