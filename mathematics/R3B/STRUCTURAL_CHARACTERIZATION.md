# Structural conditions and scope

The sufficient mechanism is now precise: a common stable center, rank-one closed-loop perturbations in two states, convex state-cost sublevels in trace/determinant/skew coordinates, equal opposite-sign comparators, and a positive initial input penalty. None of the searches or proofs establishes that these conditions are necessary for zero minimaxity in every other contract.

| Assumption | Role | What can be concluded |
|---|---|---|
| Two real states and one actuator | Trace, determinant and skew entry are affine in the feedback row | Exact quasiconvex state-cost argument |
| Schur A | Zero is feasible; finite C0 and stable Riccati branch | No need for controllability of (A,b) |
| Q=M0=I, R=1 | Frobenius state cost; positive time-zero input cost | Strict gap Phi(k)-Phi(0)>=||k||^2 |
| Compact centrally symmetric actuator set | Oracle minimum attained and both signs available | Ball shape and full dimensionality are unnecessary |
| Fixed static gain after data | One gain must handle both signs | No guarantee for adaptive information-seeking policies |

**Metric-matched extension (standard coordinate-change consequence).** If Q is positive definite, M0=mu Q^-1 with mu>0, and R=rho>0, use y=Q^(1/2)x, transformed actuator Q^(1/2)b and gain l=k Q^-1/2. State and initial weights become I and mu I. The image of a compact symmetric uncertainty set remains compact and symmetric. The same proof yields

\[
 \Phi(k)\ge\Phi(0)+\rho\operatorname{tr}(kM0k^T).
\]

This does not cover arbitrary independent Q and M0. The small-radius result D10 does cover arbitrary positive weights and arbitrary input dimension, but only locally in actuator radius. D9 separately covers full actuation at any radius. Their proof mechanisms should not be conflated.

The finite-radius proof uses only one adverse member of an oracle-minimizing antipodal pair. It therefore answers the earlier “compensation” question without bounding a tradeoff between achieved-cost increase and comparator loss at a different direction.

The [frozen linear-representation appendix](../R3A/LINEAR_REPRESENTATIONS.md) remains a conditional future bridge. A quotient must preserve relevant dynamics, cost, uncertainty and constraints; an invertible coordinate change must transform cost weights as well. C* supplies no justification for neural encoders or claims about nonlinear latent compression. ApplicationBridge is separately authorized and does not require this result as an input.

Partial calibration, asymmetric posterior sets, bounded noise and constrained excitation could change the opposite-sign mechanism. They are unimplemented possibilities, not newly selected projects. The exact known-A model identifies b in one nonzero-input transition; a meaningful information-acquisition extension requires an independently motivated physical contract.
