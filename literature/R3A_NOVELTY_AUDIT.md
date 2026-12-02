# R3A targeted theorem-level novelty audit

**Cutoff: 2026-12-01.** Purpose: challenge the regret-radius derivations and one finite-radius underactuated conjecture. This is a bounded primary-source audit, not an exhaustive search or a novelty certificate. The accepted R1/R2A/R2B audits remain unchanged. The [source manifest](R3A_SOURCE_MANIFEST.json) fingerprints nine newly retrieved PDFs; copyrighted texts are not redistributed.

## Relevant primary results and actual reading depth

| Source/version | Closest mathematical result and contract | Reading and comparison |
|---|---|---|
| I20: van Waarde et al., [1908.00468v3](https://arxiv.org/abs/1908.00468v3), 2020-01-10; IEEE TAC 2020 | Thm16 common closed-loop representation; Thm26 common exact LQR optimality over the unrestricted exact-data affine class | Reuse accepted R2A/R2B proof reconstructions and pinned source. R3A D1–D2 are consequences with an attainment argument. A finite actuator prior invalidates unrestricted-class necessity arguments; this contract distinction is not itself novelty. |
| F18: Fazel et al., [ICML 2018 published paper and supplement](https://proceedings.mlr.press/v80/fazel18a.html) | Main Lemma6; supplement Lemmas10/12: cost difference and local geometry for stabilizing LQR gains | Setup and these proofs read. D4 uses their standard mechanism with our positive-feedback sign and initial-state second moment. No policy-gradient algorithm reproduced. |
| M19: Mania–Tu–Recht, [1902.07826v2](https://arxiv.org/abs/1902.07826v2), 2019-06-24; NeurIPS 2019 | Thms1–2: local certainty-equivalence performance, with nominal stability/Riccati sensitivity and, in Thm2, quantitative controllability; Lemma3 performance identity | §2, theorem statements and §2.3 proof chain read; selected perturbation machinery imported. This strongly precedes local quadratic task geometry. It does not directly compute our fixed post-data full-ball radius. D7 retains the constants that a uniform claim would incorrectly omit. |
| ZS21: Ziemann–Sandberg, [L4DC 2021, PMLR144:213–226](https://proceedings.mlr.press/v144/ziemann21a.html) | Prop.3 characterizes an uninformative optimal policy through Fisher-null directions changing the gain; Example2 treats scalar known drift/unknown actuator; Thm5 gives a local adaptive-regret lower bound | Assumptions, proposition and example read; Thm5 statement read, statistical lower-bound proof not reproduced. It concerns online information/regret with regular stochastic noise, not one common controller after fixed exact data. |
| CI26: Liu, [2609.37063v1](https://arxiv.org/abs/2609.37063v1), 2026-09-29, preprint | Definition1, Thm2 and Cor.2: controller identifiability for affine parameter families; invisible closed-loop directions, exact local optimal-gain invariance and gain-sensitivity characterization | §2.3 and Appendix A.1–A.2 proofs read, with relevant Riccati-smoothness dependency in A.3. Thm1's online-rate statement screened, not reproduced. For nonsingular drift, Cor.2 sharply restricts invisible controller-relevant directions. This directly precedes the broad idea of control-relevant ambiguity. Our finite ball, passive gain and plant-specific deployment regret differ from its local optimal-feedback invisibility contract; no novelty follows merely from that difference. |
| JSE19: Jongeneel–Summers–Mohajerin Esfahani, [CDC 2019, DOI 10.1109/CDC40024.2019.9028884](https://doi.org/10.1109/CDC40024.2019.9028884), [institutional published PDF](https://pure.tudelft.nl/ws/portalfiles/portal/114896487/Robust_Linear_Quadratic_Regulator_Exact_Tractable_Reformulation_1.pdf) | Definition III.1, Prop.III.6, ThmIII.7: exact robust **absolute** discounted LQ control for a covariance-weighted model uncertainty set, via game Riccati equations | Formulation, statements and §IV proof sketch read. Full extended proofs not checked; older author PDF URL redirects. Its uncertainty set depends on the induced covariance/closed loop, not our fixed actuator norm ball, and its objective lacks the plant-specific optimum subtraction. Its tractability and symmetry ideas challenge any broad claim that exact robust LQR remains unsolved. |

The [accepted R2B register](R2B_TARGETED_REVIEW.md) supplies three additional close comparators without a new broad reread: DS20 robust SLS and true-plant relative performance; LS24 robust regret with a nominal noncausal comparator; MF24 finite-horizon uncertain-system regret with a plant-specific clairvoyant comparator and scenario guarantees. Their precise guarantee, comparator and policy distinctions remain as recorded there. None is dismissed merely because it has a different title.

For the [linear-representation appendix](../mathematics/R3A/LINEAR_REPRESENTATIONS.md), the published E2C 2015, PCC 2020 and Tian et al. 2023 PDFs are pinned. Reading: E2C §§2.1–2.3; PCC §3/Lemmas1–2 statements; Tian §§2–4, Assumptions1–5, Prop.2 and Thm4/proof sketch. We did not independently reproduce their supplementary proofs or experiments. The appendix records the cost, observation-history and combined-policy qualifications; it is not a second novelty proposal.

## Result-by-result classification

| R3A statement | Nearest mechanism | Classification after this audit |
|---|---|---|
| D1–D3 exact-data collapse, zero criterion, slack split | I20 Thms16/26, coercivity, Lyapunov continuity | Established consequences and an explicit attainment argument |
| D4 pair obstruction; linear-representation condition L1 | F18/M19 performance difference; orthogonal projection | Straightforward consequences; no new-contribution claim |
| D5–D7 exact isotropic radius and sensitivity stress test | Scalar Riccati equation, SVD, local LQR sensitivity | Solved study specializations/counterexamples; no originality claim |
| D9 arbitrary-Schur full-actuation exact radius | Riccati order plus explicit matrix alignment | Locally developed proof; potentially meaningful extension, **novelty unresolved**. A full robust-game and matrix-inequality literature equivalence check remains necessary |
| D10–D11 weak-actuation optimum and spectral coefficient | Smooth Lyapunov/Riccati dependence, strong convexity, spectral variational principle | Locally derived partial result using standard tools; originality unresolved, quadratic mechanism already established |
| D12 stationarity; D13 planar exact case | Maximum directional derivative, symmetry and alignment | Standard-tool consequences and solved specialization |
| D14 exact robust domain | Classical two-state Jury criterion and norm-ball support function | Straightforward necessary-and-sufficient specialization |
| C*: general two-state, one-actuator finite-radius optimum | D9 missing actuator rank; closest local information results CI26 and M19; robust relative results retained from R2B | **Unresolved after this bounded investigation.** Exact prior art or a counterexample may exist; neither absence nor novelty is proved |
| Linear quotient/regret-preserving state reduction | Invariant subspaces, quadratic cost factorization, additive uncontrolled cost | Conditional standard implications; no architecture or new theorem claim |

The study does not label a theorem “original” merely because we derived a proof ourselves. Conversely, known building blocks do not make exploration pointless: the finite-radius rank/alignment obstruction is a concrete mathematical issue to review and investigate.

## Search record and limits

Twenty-one targeted query executions, followed by primary links and direct dependencies:

1. `"data informativity" "suboptimality" "regret"`
2. `"informativity" "near-optimal" control`
3. `"minimax regret" "linear quadratic" "unknown"`
4. `"linear quadratic" "performance difference lemma" Fazel`
5. `site.proceedings.mlr.press Fazel Ge Kakade Mesbahi 2018 Global Convergence Policy Gradient`
6. `"data informativity" "minimax" control regret`
7. `"informativity" "near-optimal control"`
8. `"certainty equivalence is efficient" linear quadratic control Mania Tu Recht`
9. `"data informativity" "regret" "optimal" control cost`
10. `"LQR" "minimax regret" "identification" "static"`
11. `"linear quadratic" "common" "optimal" "indistinguishable"`
12. `"minimax regret" control "input matrix" uncertainty`
13. `"regret" "unknown control direction" linear quadratic`
14. `"minimax" "actuator" "regret" linear control`
15. `"LQR" "norm-bounded" "zero" "regret"`
16. `"linear quadratic" "convex" "two" "single input" feedback cost`
17. `"minimax regret" "linear quadratic" "norm" uncertainty`
18. `"Robust Linear Quadratic Regulator: Exact Tractable Reformulation"`
19. `Embed to Control 2015 paper arxiv`
20. `Predictive Coding for Locally Linear Control paper`
21. `Can Direct Latent Model Learning Solve Linear Quadratic Gaussian Control paper`

Primary abstract/version screens, not full theorem audits: [Liu's fixed-set adaptive LQG](https://arxiv.org/abs/2611.01739v1), [degenerate LQR](https://arxiv.org/abs/2611.21927v1), and [Tian et al. Part II](https://arxiv.org/abs/2603.07437v1). The first two concern online learning; the last extends cost-driven latent LQG and explicitly reports an end-to-end guarantee. Its full proof remains unread here. A 2025 robust-LQR reinforcement-learning publisher record was only screened and does not support a theorem-level conclusion. Other third-party search hits were not used as technical evidence.

This review does not cover every robust-control game, model-reduction theorem or current preprint. These limits qualify novelty claims; they do not trigger abandonment of the selected research program. The next scientific discussion should examine the actual proofs and (C*), rather than infer a new algorithm from an unmatched keyword combination.
