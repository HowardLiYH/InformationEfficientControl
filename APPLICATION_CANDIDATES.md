# Ranked research questions within one program

The program studies whether learned physical representations support reliable control. The three items below are a dependency chain, not three independent projects. Only question 1 received source/numerical investigation. Scores are qualitative scientific judgments, not pooled empirical metrics or probabilities of novelty.

| Rank / role | Question | Need after prior art | Distinctiveness / depth | Doctoral alignment | CPU / independent validation |
|---|---|---|---|---|---|
| 1 — principal investigation | When does a frozen latent control readout preserve physically meaningful plan ordering under prediction uncertainty? | Documented proxy/readout issue; strongest Reacher comparator largely solves success, so remaining practical need is unproven | Exact NGC sensitivity issue; elementary local theory already follows from classical results; substantive contribution not yet established | High: information retained versus used by physical world models | Outcome/source audit feasible; live query calibration/data access unresolved; externally falsifiable with released baseline |
| 2 — supporting analysis | What can actually be certified about the selected representation-based decisions? | Missing calibration/coverage is real in available records, but generic certificate theorems already exist | AIS, robust MPC and contemporary latent-planning bounds are strong prior art; new theorem need unestablished | High when attached to question 1 | Small linear checks feasible; nonlinear full-policy certification not demonstrated |
| 3 — conditional extension | Which additional observations would resolve only ambiguity that changes those decisions? | No acquisition bottleneck demonstrated in this application | Task-optimal design/dual control already extensive; no novelty inferred from combining them with latents | Relevant only after questions 1–2 expose missing information | No acquisition experiment authorized or selected |

## 1. Frozen representation/readout decision reliability

**Formulation.** For available history (H_t), fixed encoder (E), fixed predictor (F), fixed goal (g), and candidate controls (\mathcal U_t), let (z_H(U)) and (\widehat z_H(U)) be actual/predicted terminal encodings. Define physical cost (J_t(U)), proxy score (C(z_H(U),g)), and selected action sequence (\widehat U\in\arg\min C(\widehat z_H(U),g)), with an explicit search residual if minimization is approximate. Investigate the finite-pool regret

$$
 J_t(\widehat U)-\min_{U\in\mathcal U_t}J_t(U)
$$

and whether it is explained by physical-score calibration, prediction error after the readout, or optimizer error. For NGC, additionally measure the certified branch/anchor radius (m(q)) in [AB-M4](mathematics/ApplicationBridge/LATENT_READOUT_AUDIT.md). A useful representation must support the relevant decisions, not merely accurate reconstruction or a convenient Euclidean geometry.

**Evidence/importance.** LeWM and NGC document a prediction/probe/planning mismatch; NGC changes the cost with a frozen representation. Our exact cost witness shows why norm-error certification does not automatically survive that remedy. Reliable planning cannot be assessed from encoder dimension or latent MSE alone. However, our Reacher outcome audit supplies strong disconfirming evidence against needing another representation learner on the tested main protocol.

**Closest and strongest prior art.** NGC for the exact frozen-model application; AIS Theorem 9 for general approximate information states; Predictability D4 and Vacuity Barrier Theorem 2 for score comparison; cost-driven LQG for explicit history/cost sufficiency. Geometric vision/history estimation plus physical MPC is the classical comparator once priors/calibration access are matched. DINO-WM/PLDM and reward-aware TD-MPC2 cannot be treated as matched without their supervision/pretraining contracts.

**Potential contribution.** Only if real planning queries expose a consequential residual issue: a validated evaluation/certification result relating readout margins, physical calibration and selected-plan failures, or a provably useful correction justified by that evidence. The already-derived (2\varepsilon) and local Lipschitz inequalities are not sufficient novelty. No new objective is proposed here.

**Assumptions.** Explicit task-consistent observations, fixed model/graph/goal, candidate set, separately validated physical calibration and planning-query error coverage; finite-precision margins for an actual certificate. No global linearity, observability or safety assumption is silently added.

**Falsifier.** Strong existing readouts and matched classical estimators already meet the requirement; real errors remain below stable margins; or candidate failures are explained by search/protocol rather than representation/readout. The empirical branch of this question must survive these controls before method development.

**Minimal next feasibility measurement.** Instrument one unchanged, published offset-25 Reacher pair set, retaining every CEM candidate score/latent, actual simulator terminal embedding and physical score. Compare L2 and NGC with matched seeds/observations; physical-model rollout is evaluator-only. Audit predictions versus margins and candidate regret before considering any intervention. Actual data/CPU readiness is a gate, not an assumption. It was not executed here.

**Compute.** This phase's complete portable audit used 5.727948 CPU seconds. A live solve uses 300×30×5 predicted block transitions; the official graph has 5,000 nodes and a 100 MB float32 distance table, and image data are 23.75 GB compressed. No defensible full CPU runtime estimate exists yet. Unchanged-model throughput and verified sliced data are prerequisites, not grounds to shrink a baseline.

## 2. Supporting certification of the same decisions

**Formulation.** Given a compatible physical/predictive model set (\Sigma_D), seek an upper certificate for

$$
\sup_{\theta\in\Sigma_D}\left[J_\theta(\pi_E)-\inf_{\pi\in\Pi_{\rm feasible}}J_\theta(\pi)\right],
$$

or an application-justified absolute threshold, with observation history and constraints fixed. This is not the same comparator as a finite candidate pool. In an AIS formulation, require conditional reward error (\varepsilon_t) and transition discrepancy (\delta_t), then use the established recursion (\alpha_t=\varepsilon_t+\rho_{\mathcal F}(\widehat V_{t+1})\delta_t+\alpha_{t+1}), giving a (2\alpha_t) policy bound under the source assumptions.

**Importance/evidence.** The selected record does not contain the uncertainty/cost premises required for such a certificate. Existing (H_2), S-lemma and LQG results cannot certify the nonlinear pixel benchmark by substitution. This is an applicability gap, not automatically a new theorem gap.

**Prior/strongest solution.** AIS, robust state estimation/MPC/SLS and R2B's exact/noisy common-storage results where appropriate; contemporary calibrated latent-cost bounds. These already use uncertainty and performance geometry.

**Potential contribution/assumptions.** A nonvacuous, independently validated certificate for question 1 only if its model/error premises can be measured and existing methods are inadequate. Requires coverage, a justified comparator and actual physical constraints. No claim of uniform safety from marginal or held-out average error.

**Falsifier/minimal test/compute.** Apply the strongest existing bound to verified query errors first. If adequate, reuse it; if errors are unavailable, do not invent a theorem. Small certificate calculations are CPU-feasible, but acquiring valid nonlinear error sets may dominate. No separate certificate-development branch follows.

## 3. Conditional information acquisition

**Formulation.** If question 1 reveals a genuine ambiguity, a future experiment policy (\mu) could minimize the expected post-data decision radius

$$
\mathbb E_{D'\mid D,\mu}\!\left[\inf_{\pi\in\Pi}\sup_{\theta\in\Sigma_{D\cup D'}}
\{J_\theta(\pi)-J_\theta^*\}\right]
$$

subject to application-derived experiment cost and constraints. Bayesian expectation and worst-case compatible sets must be specified consistently; this expression is a question template, not a finished theorem contract.

**Importance/evidence/prior.** Task-relevant uncertainty can matter more than full identification, but no such bottleneck has been demonstrated here. Application-oriented experiment design, TOPLE, adaptive MPC and dual control are the starting solutions, not weak comparators.

**Potential contribution/assumptions.** Only an independently motivated observation/action restriction and a demonstrated decision-relevant ambiguity can justify this extension. Required assumptions include experiment causality, noise/parameter model, admissible probes and a feasible baseline controller.

**Falsifier/minimal test/compute.** Passive history/state estimation or inexpensive full identification resolves the ambiguity; then no active-acquisition contribution is needed. First inspect existing recorded trajectories for that ambiguity. Do not launch a probing/training campaign. No compute request or third project is selected.

**Decision:** question 1 is the principal *investigation*, with question 2 as support and question 3 dormant. No candidate is yet justified as an original algorithm/theorem contribution. See the concrete review proposal next.
