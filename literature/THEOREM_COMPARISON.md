# Theorem-level comparison and proof boundaries

Updated 2026-12-01. References use the IDs and exact versions in [CONTEMPORARY_REVIEW](CONTEMPORARY_REVIEW.md). These are mathematical paraphrases and original explanations. The aim is to identify differences in guarantees without turning those differences into an unearned novelty claim.

## 1. Consistency, task sufficiency and acquisition

I20 Thm. 16: for exact state/input data and the unrestricted consistent LTI class, a common stabilizer exists iff a right inverse $G$ of $X_-$ makes $X_+G$ Schur; $K=U_-G$. The sufficiency proof is the identity $A+BK=X_+G$. The necessity proof uses the affine nullspace of consistent systems: uncontrolled directions could otherwise be perturbed without bound. That argument was read; it explains why a restricted physical prior can change the necessary rank condition.

I20 Thm. 26 is substantially more restrictive for a common **exactly optimal** LQR controller. IB25 Thm. 7.14/Cor. 7.15 already relax the goal to a strict absolute cost threshold. Its proof uses a common closed-loop map and a quadratic storage inequality, which telescopes along trajectories. The relevant book proofs were read. A robust threshold test therefore is not a new contribution by itself.

For noise, I23 Thm. 16 / IB25 Thm. 6.25 convert robust common-quadratic stabilization over a QMI set into an equivalent LMI. The derivation and book proof were read; the general matrix S-lemma proof is not independently reconstructed. Exactness is relative to the stated QMI and common-quadratic certificate class. An incorrect noise bound invalidates the interpretation even if the LMI solver returns feasible.

## 2. Active Informativity: the direct contemporary overlap

AI26 uses measured states and inputs, an initial full-row-rank data matrix, an aggregate noise-energy bound $E_TE_T^T\preceq\Delta_T$, and a one-step bound $e_Te_T^T\preceq\Omega_T$, with $\Omega_T=\Delta_{T+1}-\Delta_T$. Its compact input set is not a state-safety set. Implementation additionally needs the tractable representation used by its conic programs.

The normalized control certificate has form
$C_T(v,\alpha,\rho)=F(v,\rho)-\alpha O N_TO^T$, with controller/certificate variables $v$, multiplier $\alpha$, quality $\rho$, data matrix $N_T$ and fixed transformation $O$. The optimum $\rho_T^*$ is the best value in that normalized certificate program; it is not asserted to equal the unconstrained optimal controller's physical cost.

Lemma 1 derives the exact update

$$C_{T+1}=C_T+\alpha hh^T-\alpha R,$$

where $h=O[y^T,-x^T,-u^T]^T$ and $R=O\operatorname{diag}(\Omega_T,0)O^T$. The positive rank-one information term competes with the enlarged noise allowance. The consistent sets need not be nested merely because an extra sample is added.

Thm. 1's cheaper directional SOCP concerns improvement in the current weakest certificate direction, with its stated signal-versus-disturbance condition. This is weaker than improving every direction of the full matrix.

Thm. 2's robust SDP uses a finite cover of admissible predictions, shared positive multiplier and approximation tolerance $\epsilon_T$. Given a feasible design with improvement $\delta_T\ge\epsilon_T$ and current feasible quality $\bar\rho_T$ within $\epsilon_T$ of optimal, it ensures, for every admissible next observation,

$$\rho_{T+1}^*\ge\bar\rho_T+\delta_T\ge\rho_T^*.$$

The proof uses a Schur complement and a robust lower bound on the rank-one update, then the feasibility of the constructed next certificate. The theorem statements, relevant lemmas and proofs were read. **Feasibility and tolerance are hypotheses.** Algorithm 1 can fall back to its directional SOCP when the robust SDP is infeasible; that fallback does not inherit Thm. 2 automatically. Neither theorem supplies an always-feasible policy, a minimum number of safe samples, or finite arrival at a desired certificate threshold.

This is close prior art for any proposed “active control-informativity” problem. An extension would have to identify a meaningful theorem beyond this conditional improvement, not simply add the word stopping.

## 3. Statistical efficiency and stopping

W21 supplies smooth task-dependent local minimax lower bounds and upper bounds for exploration at a chosen horizon. Its relevant formal assumptions and central reduction/CE proof were read; full technical and algorithm proof dependencies remain incomplete. The smooth local Hessian does not automatically describe a constrained optimizer at an active-set change. Conversely, the absence of a hard-constraint theorem in W21 does not imply that constrained experiment design is new; B06, L23 and the contemporary MPC papers address that subject under other contracts.

HE26 treats a **finite known set of LTI hypotheses**, not an unrestricted unknown matrix. With known Gaussian covariance $\Sigma_w\succ0$, the discrimination accumulated between true model $\theta_\star$ and alternative $\theta_i$ is

$$d_i(T)=\sum_{t<T}\|\Delta A_i x_t+\Delta B_i u_t\|_{\Sigma_w^{-1}}^2.$$

Conditional Gaussian likelihoods have KL divergence $\tfrac12\mathbb E d_i(T)$. The lower-bound proof in Appendix B.1 applies a change of measure to the event of correct identification. Its input-design comparisons explain when even oracle active design can offer little gain over isotropic inputs. Do not drop adaptive cross terms from a covariance expansion unless the theorem's input/noise-independence contract warrants it.

The likelihood test compares weighted residual sums $\varepsilon_i$. It stops once every alternative's residual exceeds the selected model's by $2\log(N/\delta)$, where $N$ is the number of alternatives in the paper's convention. Appendix E.1 establishes correctness via likelihood-ratio martingales, Ville's inequality and a union bound. Its high-probability stopping-time bound additionally needs quantitative discrimination/excitation and the quadratic-noise concentration condition in the proof. We read this proof. Merely asserting positive expected PE is not the full termination hypothesis.

For a **control task**, different hypotheses may share acceptable controllers. Replacing hypothesis labels by controller labels changes the decision problem, but does not by itself prove a new lower or upper bound. One needs a well-defined answer space, potentially overlapping correct-answer sets, a safety/reachability contract, and a matching achievable acquisition rate. Standard testing reductions already give necessary information inequalities when acceptable-controller sets are disjoint.

AY11's time-uniform self-normalized confidence sets can be composed with a robust certificate to obtain correctness on stopping. [FOUNDATIONS](../FOUNDATIONS.md) derives that implication explicitly. Neither this elementary composition nor a union bound is an original theorem here. H21 is identified for further study; it was not proof-audited, so no absent confidence-sequence result is claimed.

## 4. Safety and operational restrictions

SL26's v2 Definition 4 permits a chosen/reset state $x_k\in S$, exact observation $A_\star x_k$, and requires $Ax_k\in S$ for every currently consistent $A$. The prior and safe sets are polyhedral. Thm. 8 says Algorithm 1 either identifies $A_\star$ within at most $n$ one-step queries or correctly declares one-step safe learning impossible. The proof and Cor. 9 were read: each successful query increases the span of known directions; if all robustly safe query directions lie in the known span and the model set is still nonsingleton, no future safe query sequence can escape the information trap. This is a strong necessity result, with a different access model from an uncontrolled reset-free physical trajectory.

L23 uses a single evolving state, bounded disturbances, affine parameter uncertainty, robust tubes, a common stabilizer and terminal invariance. Its recursive-feasibility argument is a shift-and-append construction. Its expected-PE/convergence dependency questions are retained in [PAPER_STUDY](../PAPER_STUDY.md), and are not used to claim a new research opportunity.

HU26 considers $x_{t+1}=f_\theta(x_t,u_t)$, noisy output $y_t=Hx_t+e_t$, unknown state/parameter/noise quantities and box restrictions. The information for parameters is obtained after eliminating nuisance state variables through a Schur complement. A receding-horizon criterion measures predicted covariance reduction; block likelihood estimation and unscented prediction update the design. A Cramér–Rao lower bound is not a valid upper bound on actual estimator error. The implemented state restriction is relaxed into a finite penalty; the sigmoid parameterization enforces input bounds. The main equations were read; no formal finite-sample constraint or efficiency theorem is supplied in this inspected version. The pendulum example is useful application evidence for a problem class, not proof that a new method is needed.

GP26 combines an active-learning performance plan with a robust contingency branch, sharing the immediate input. Thm. 3 preserves recursive feasibility under Assumptions 1–2 and initial feasibility: zero extra excitation recovers the passive feasible construction. Thm. 2's earlier-paper dependency was identified but not independently audited. A fixed valid uncertainty bound supports safety; a learned GP mean/variance is not automatically such a bound. These results provide feasibility, not sample-optimal learning or an anytime task certificate.

## 5. Bayesian value of information and stopping

DB26's hyperstate consists of the physical state and posterior over the unknown function. For a compact finite-dimensional policy class, almost-sure continuity of trajectory cost, an integrable supremum envelope and iid sampled uncertainty paths, Thm. 1 gives uniform almost-sure sample-average convergence as the number of paths grows. Global minimizers then converge in value to the best policy **within that class**. The proof was read; its uniform-law-of-large-numbers dependency is standard but not independently reconstructed. This does not establish global optimality of a local optimizer, finite-sample safety or optimality over all measurable policies.

OS26 defines a finite-horizon Bayesian reward including experiment cost and information. For a fixed design policy, Thm. 3.1 stops when terminal reward is no less than expected continuation value under optimal future stopping. Appendix A's backward-induction proof was read. Terminal posterior/prior KL and sums of incremental KL have equal **expected** information utility under the specified model; arbitrary realized KL values do not telescope pathwise. The policy-gradient approximation is not an exact dynamic-programming solution. This is a distinct target from a uniform frequentist probability of returning an unacceptable controller.

OED24 already sets up goal-oriented utility and belief-state sequential design with physical state, admissible actions and Bayesian updating. Selected derivations were read, not all computational methods. Consequently, a new combination of information utility, constraints and stopping is not novel simply because its terminology differs.

## 6. Exact minimal experiments

SE25 studies noiseless input/output data of a minimal LTI system, with known upper bounds $N$ on state dimension and $L$ on lag. Identification is up to similarity, not a unique state coordinate matrix. For true dimension $n$, lag $\ell$, input dimension $m$, define $L_a=\min(L,N-n+\ell)$. Thm. 8's adaptive procedure attains length

$$T=L_a+(L_a+1)m+n.$$

The data-dependent rank test in Thm. 4 and the online rank-growth construction identify the stopping time without knowing $n,\ell$ in advance. The Thm. 8 proof was read; the older result underlying Thm. 4 was not independently reproved. The guarantee relies on exact ranks and inputs outside appropriate proper affine subspaces. Noisy rank thresholds, input safety and approximate control are different contracts, not consequences of this theorem.

## 7. What this comparison warrants

The literature establishes control sufficiency, active control-relevant information, several safety mechanisms, sequential correctness, optimal stopping and necessity bounds in substantial settings. The joint combination sought by a physical application may still require research, but **R1 has not established that gap**. No positive original claim is made from an unread dependency, absent keyword, numerical noncomparison or a mixture of assumptions from different papers.
