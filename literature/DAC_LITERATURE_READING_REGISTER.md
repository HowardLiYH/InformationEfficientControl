# Targeted reading register after DAC3

Access/review date: 2026-12-02. User request: literature on how researchers facing similar algorithmic failures improve their methods; explicitly no experiments. [Synthesis and recommendations](../research/DAC_LITERATURE_FOLLOWUP.md). Scientific base: `d233553492aad178f9d29ebcfc21cc01f1729ff4`.

This is a purpose-specific review of training losses, planning-query shift, candidate generation, horizon and selection uncertainty. It is not a systematic survey or an originality certificate. Published performance is reported evidence, not locally reproduced evidence. Code was read, never imported or executed.

## Primary readings

| ID | Source/version | Locations inspected | Reading status |
|---|---|---|---|
| LF-1 | [World Model Control by Trajectory Reachability Models](https://arxiv.org/html/2605.22164v3), arXiv:2605.22164v3, 2026-11-30; preprint | §§3–5, Eqs.5–8; Appendix C.14–C.15, Tables29–31; Appendix G, Tables39–41; selected H/I results | Method and relevant experimental protocols/results read. No local reproduction. A public executable implementation was not verified. |
| LF-2 | Elmachtoub–Grigas, [Smart “Predict, then Optimize”](https://arxiv.org/pdf/1710.08005v5), arXiv v5, 2020-11-19; Management Science 68(1), 2022 | §3.2 Definition3/Proposition3; §4 Assumption1/Theorem1; Appendix B.3/B.5; author SGD source | Upper-bound/convexity proof checked. Consistency premises and proof chain inspected; no general consistency guarantee imported. |
| LF-3 | [Closing the Train-Test Gap in World Models for Gradient-Based Planning](https://arxiv.org/html/2512.09929v2), v2, 2026-10-01; preprint | §§2.2–3.2, Algorithm2/Eq.6; §§4.1–4.4; §5; Appendix C.3 | Method, ablations and limitations read. README checked; training implementation not independently audited. |
| LF-4 | Hansen–Su–Wang, [TD-MPC2](https://arxiv.org/pdf/2310.16828v2), v2, 2024-03-21; ICLR2024 | §§3.1–3.2; Appendix J; source `_estimate_value`, `_plan` | Terminal-value and policy-proposal implementation inspected. Current source includes later revisions; not asserted to be the exact paper release. |
| LF-5 | [AD-WM](https://arxiv.org/html/2609.30264v2), v2, 2026-09-25; preprint | §III A–E/Eqs.1–8; §IV B–D/Tables II–III | Relevant objectives, counterfactual diagnostics and task-specific outcomes read; no source execution. |
| LF-6 | Trabucco et al., [Conservative Objective Models](https://proceedings.mlr.press/v139/trabucco21a/trabucco21a.pdf), ICML2021 | §3/Eqs.3–4/Algorithms1–2; §4/Proposition1, PDF p.5 | Method and theorem assumptions inspected. Supplementary proof not independently checked; no guarantee transferred. |
| LF-7 | Zhao–Jiang–Qi, [Beyond Prediction Residuals: Conformal Regret Calibration for Robust Contextual Linear Optimization](https://arxiv.org/html/2611.11973v1), 2026-11-09; preprint | §3/Proposition1/Theorem1/Eqs.8,13; selected §4 | Statements/conditions rechecked. Earlier Appendix A.1 reading remains recorded in DAC3; no new independent full proof audit claimed. |

## Version and access corrections

TRM v3 is newer than the v2 in the preserved [DAC3 register](DAC3_TARGETED_VERIFICATION.md). The older file remains unchanged. The train–test-gap paper was inspected at v2, not only its original 2025 version.

An older author-hosted [SPO draft](https://optimization-online.org/wp-content/uploads/2018/12/6398.pdf) was initially opened. Final theorem identifiers above refer to **arXiv v5**: the loss-properties result is Proposition3, not the older draft's Proposition2. The final assumptions must not be inferred from the older draft.

The previously encountered `nimitkalra/robust-world-model-planning` address returned 404. The verified repository below links to the paper and identifies its authors. This access correction is not a scientific result. The NSF-hosted SPO PDF did not open through the browser tool; the primary arXiv v5 full text was accessible. No inaccessible source is presented as read.

## Source implementation pins

| Repository / commit | Read-only material inspected | Recorded blob SHA |
|---|---|---|
| [paulgrigas/SmartPredictThenOptimize](https://github.com/paulgrigas/SmartPredictThenOptimize/tree/4002e9fe94a539c95d1e7520afd4f84d3063adf8), `4002e9fe94a539c95d1e7520afd4f84d3063adf8` | README; `solver/sgd.jl`, especially deterministic/stochastic SPO+ versus LS gradient paths | README `a9fd942fb5d01b30d38424a6d5ad5114212bf02c`; SGD `87f8b1a020d3c441be38ae8f7bfba04c70565a62` |
| [qw3rtman/robust-world-model-planning](https://github.com/qw3rtman/robust-world-model-planning/tree/c97ac5f6113347e5ecc93ffb01220c05d686748b), `c97ac5f6113347e5ecc93ffb01220c05d686748b` | README, method entry points and checkpoint links only; checkpoints not downloaded | README `b04ffb369ab0c356f6cc9235d6be9324d3ad7459` |
| [nicklashansen/tdmpc2](https://github.com/nicklashansen/tdmpc2/tree/332f19e4aba4bffe2dc736f45ea7f7bdc585903a), `332f19e4aba4bffe2dc736f45ea7f7bdc585903a` | README; `tdmpc2/tdmpc2.py`, planning/value paths | README `ddf858acdd38f3f78310702f00c67e1207743d8d`; code `6d19f52de096e50a53b89c653b29e8676a3cc1c2` |

Pins identify inspected upstream material; they are not dependencies installed in this repository. Published code availability does not establish compatibility with our checkpoint, simulator, native goal, source splits or CPU limit. TRM, AD-WM, COMs and conformal-regret code availability was not comprehensively audited.

## Local evidence and provenance

The implementation comparison uses only the existing [DAC3 method document](../research/DAC3/METHOD_AND_VALIDATION.md), [scientific report](../research/DAC3/SCIENTIFIC_REPORT.md), [results](../research/DAC3/RESULTS.md) and saved source descriptions. No new candidate replay, metric calculation, fitting or test episode was undertaken.

New mathematical attribution is limited to LF-M1 in [MATHEMATICAL_PROVENANCE.md](MATHEMATICAL_PROVENANCE.md#lf-m1--spo-loss-properties). Other inequalities and exchangeability caveats reuse the preserved DAC3 provenance. The applicability rankings in the synthesis are research judgments, not theorems, verified improvements or novel method claims.
