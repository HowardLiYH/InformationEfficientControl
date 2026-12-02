# R3A researcher discussion guide

The central gap is between knowing how a system evolves without input and knowing how valuable control could be if its actuator were known. A robust controller must work for every actuator still compatible with the data, while the comparator is allowed to know the true actuator. The regret radius measures the price of that informational disadvantage.

Read the [formulation](R3A_PROBLEM_FORMULATION.md), then D5, D9 and D14 in the [derivations](../mathematics/R3A/DERIVATIONS.md). The remaining sections support and challenge these arguments.

## 1. Why can zero feedback have positive regret?

For $x^+=ax+bu$, $|a|<1$, zero feedback costs $p_0=q/(1-a^2)$. If $b$ is known, the optimal value $p(b)$ can be lower. Unknown signs make a gain helpful for one actuator harmful for another. The exact scalar full-ball radius is $p_0-p(\beta)$, even though zero is the best common decision. “Best given current information” and “near the fully informed optimum” are different claims.

Check that the actuator bound is physical side information, not inferred from the passive record. Explain why coordinate-state transition columns may require multiple records rather than one isotropic trajectory.

## 2. Where is the strongest proof step?

In D9, merely showing every gain has a costly plant is insufficient: that plant must also have the right comparator cost. Verify the alignment lemma line by line:

- $G=K^TK$ and $SG^{-1}S=HH^T$.
- $B_0=H^{-1}SG^{-1}K^T$ gives both $B_0B_0^T=I$ and $HB_0K=S\succeq0$.
- The singular extension uses a compact family of coisometries.
- The same $B=\beta B_0$ minimizes the known-plant optimum and makes the chosen gain at least as costly as zero.

Challenge whether Riccati ordering and the strict input-cost lower bound really justify the universal statement. Numerical witnesses are checks, not replacements for those arguments.

## 3. Why is underactuation still unresolved?

With one actuator in two states, it cannot cover every state direction simultaneously. Rotating a favorable actuator to oppose the controller may worsen its own optimum. This breaks the matching of the upper and lower bounds. D13 resolves the rotation/contraction case because its comparator is direction-independent. General anisotropy removes that symmetry.

D14 is useful progress: for a row gain $k$, three norm inequalities exactly characterize stability for the whole actuator ball. Convexity of that feasible set does not imply convexity of regret. The sole unresolved conjecture C* asks whether zero still minimizes it for every Schur two-state drift.

## 4. What evidence would change the conclusion?

A counterexample needs two different certificates: an upper bound on the nonzero gain's regret over **all** actuators, and a lower bound on zero's worst regret. A finite grid gives lower bounds on plant suprema, so comparing two grid maxima is insufficient. Stability can now be checked analytically by D14. Keep the failed conjecture and analyze its mechanism if it is refuted.

Review the retained solver failure before trusting a near-zero improvement: the original DARE result had a large residual and disagreed with direct Lyapunov evaluation. The corrected search is inconclusive, not a universal confirmation.

## 5. What is actually original?

No verified new contribution is claimed. Performance difference, Riccati ordering, exact-data informativity and local sensitivity are established. The full-actuation proof is locally developed and merits independent checking and a deeper equivalence audit. The finite-radius underactuated statement remains unproved; not finding an identical theorem does not prove it is open.

Scientific review should decide whether the proof obstacle has enough significance to justify the next bounded study. Related work supplies tools and competing explanations; it is not automatically a reason to stop exploring.

## 6. What does this say about latent representations?

A linear representation $z=Lx$ can implement only gains $GL$. From performance difference, discarded directions must satisfy $\|K_\theta^*(I-L^\dagger L)\|_F\le\sqrt{\varepsilon/\mu}$ for every compatible plant if one seeks regret at most $\varepsilon$. That is necessary, not sufficient: the retained optimal gains may still disagree across plants.

Ask separately whether the projection closes dynamics, preserves the cost or only its excess, retains uncertainty relationships and exposes constrained directions. With positive-definite state cost, a lower-dimensional projection cannot exactly reproduce every state cost. An autonomous, uncontrolled, decoupled component can sometimes be discarded because its cost cancels plant-wise from regret. The [appendix](../mathematics/R3A/LINEAR_REPRESENTATIONS.md) proves the conditions and explains why the main full actuator ball does not automatically satisfy them.

The key takeaway is that informative data and sufficient representations must be judged against a specified control task and uncertainty contract. R3A gives exact cases, proof tools and one precise unresolved target; it does not yet justify a new learning architecture.
