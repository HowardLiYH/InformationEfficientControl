# R3A claim and conjecture register

Date: 2026-12-01. “Locally proved” means a written analytical argument checked within this investigation, not independent peer review or established originality. No entry is a verified new contribution. Numerical fixtures verify arithmetic, not universal statements.

| ID | Statement | Status and evidence | Refinement or remaining issue |
|---|---|---|---|
| R1 | Exact unrestricted data give $r=v-c$ and the same minimizers for absolute cost and regret | Established-theory consequence; D1 from I20 Thm16 | Does not transfer to arbitrary compact priors |
| R2 | With $Q,R,M_0\succ0$, controller attainment and zero-radius characterization | Written consequence/attainment argument; D2, I20 Thm26 | Plant optimum infimum may be unattained |
| R3 | Certificate slack separates into achieved-cost and optimistic-comparator errors | Algebraic identity; D3 | No universal computational tractability |
| R4 | Gain separation gives $r\ge\lambda_{\min}(M_0)\lambda_{\min}(R)d^2/4$ | Standard performance-difference consequence; D4 | Not a matching general upper bound |
| R5 | Isotropic passive-data radius $d[p_0-p(\beta)]$, uniquely zero gain | Solved elementary specialization; D5–D7 | Retained as exact reference case, not novelty claim |
| R6 | Full actuator ball, $m\ge n$, any Schur drift: zero uniquely minimax | Locally developed proof; D9 alignment plus Riccati ordering; numerical witnesses checked | Potentially meaningful extension; novelty and independent proof review unresolved |
| R7 | Any $m$, fixed Schur drift: zero uniquely minimax for sufficiently small $\beta$ | Locally developed proof; D10 compact smoothness/strong convexity | Threshold exists but no explicit usable radius derived |
| R8 | Small-radius value has the tight spectral coefficient $\rho_u^{-1}\sum_{i\le d}\lambda_i(P_0AW_AA^TP_0)$ | Locally derived consequence of established sensitivity and R7; D11 | Constants not uniform near instability |
| R9 | Zero is first-order stationary; spanning active gradients imply a strict local minimum | Standard maximum-rule consequence; D12 | Global optimality does not follow |
| R10 | Planar rotation/contraction with one actuator: zero uniquely minimax at every finite radius | Locally proved symmetry/alignment specialization; D13 | General anisotropic drift lacks its symmetry |
| R11 | Complete two-state/one-actuator robust domain is three strict norm inequalities | Classical Jury/support-function consequence; D14 | Does not imply objective convexity |
| C* | Every Schur two-state drift with one actuator, $Q=M_0=I,R=1$, full finite actuator ball has zero as a minimax regret gain | **Unproved; sole recommended research target.** D15 | No validated counterexample in the 18 grid cases; not evidence of universal truth |
| F1 | Non-identification alone imposes a uniform positive regret gap | False; CE1 | Task geometry is essential |
| F2 | Optimistic comparator always equals initial penalty | False; CE2 | Uncontrolled subspace retains cost |
| F3 | Small model/gain diameter uniformly guarantees small regret | False; CE3 | Require uniform sensitivity/stability assumptions |
| F4 | Sign symmetry alone makes zero minimax | False; exact CE5 | Full-ball geometry or additional curvature needed |
| N1 | Triangular numerical example refutes C* | **Invalid evidence**, not a conjecture resolved mathematically; F3 | Bad Riccati reference; corrected search removed apparent improvement |

The [linear-representation appendix](LINEAR_REPRESENTATIONS.md) adds conditional standard quotient and regret-preservation implications. It proposes no second conjecture, neural model or independent research branch.

## How C* should be challenged

First verify D9–D13 independently. Then attack a genuinely anisotropic $2\times2$ Schur matrix at finite radius. A proof must control the entire actuator ball and every robustly feasible row gain. A disproof must certify a nonzero gain's full-ball regret below a rigorous lower bound for zero's regret; a finite grid cannot supply that upper bound. If C* fails, preserve the example and seek the structural obstruction within this same question. If exact prior art settles it, retain the derivation, establish the equivalence, and review whether the remaining uncertainty geometry has a consequential unresolved aspect. Neither event alone ends the broader research program.
