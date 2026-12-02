# DAC1 — decision-aware calibration on frozen PushT

**Decision: do not advance the current calibration prototype to fitting or claim an improved method.** The prospectively frozen development gate failed. Its physical-proxy component also proved less diagnostic of the native task than intended. The result is a bounded, mixed headroom finding, not a general rejection of action-relative calibration or learned representations.

AB4 is accepted at `47bbc9e25ba28aff628a8d771c65a9f86ecc14b9` and TwoRoom remains closed. This investigation used the original PushT offset 100 pairs, the official frozen LeWM checkpoint, a full source-recipe 5,000-node NGC graph and native physics. The [contract](EXPERIMENTAL_CONTRACT.md) was committed at8f9fb3617e74863f3ea7f911880c06f128e363b6; its pre-outcome clarification at ac91f9513473cb46b80d8da842bdfb0a9fb15c46. The prepared prototype was committed at4a06eb4 before the development outcomes.

## Actual experiment and result

Eight distinct development source episodes each produced one unchanged 300×30 CEM search, its separately scored fitted mean, and a deterministic 16-plan shortlist. All 128 shortlisted plans were physically replayed for 25 steps from the same complete contact history, then encoded with the frozen encoder. These are 8 source contexts, not128 independent replications. Predicted, center-repaired, response-repaired and realized latent scores were compared on exactly the same plans. No simulator outcome influenced proposals or the original retained plan.

| Selection score on the common NGC shortlist | Mean author physical proxy (px) | Native hit within 25 steps |
|---|---:|---:|
| Predicted NGC, best retained |191.568|0/8|
| Oracle center-repaired NGC |195.188|0/8|
| Oracle response-repaired NGC |193.978|0/8|
| Oracle realized NGC |197.750|0/8|

Realized-NGC selection improved the proxy in only1/8 contexts, worsened it in6 and tied in1. Both frozen gate clauses failed. No candidate among the128 replays hit native success within 25 steps. The native 200-step episode limit was not changed: these were initial-query diagnostics, not shortened benchmark controller episodes. The L2 repair rows in [all results](RESULTS.md) rescore the same NGC shortlist; they are not a separate L2-CEM controller comparison.

Prediction errors and ranking changes are real: mean within-context predicted/realized-cost Spearman is0.5944, mean pair-sign accuracy0.7402, and mean baseline realized-NGC regret1.4083. The oracle makes that finite-pool latent regret zero by definition, yet fails the declared proxy gate. This establishes the distinction between latent-cost regret and a physical diagnostic; it does not establish physical control regret.

![All eight development contexts](../../results/DAC1/19-final-metric-figures/development-headroom.png)

## Important qualification: the proxy is not native goal distance

Post-hoc visual inspection and a [native-state audit](../../results/DAC1/18-native-goal-metric-audit/native-goal-audit.json) exposed a limitation of our gate. The author's workload proxy adds pusher-to-block-centroid distance to RMS block displacement. At the exact goal, the latter is zero but the former need not be. Therefore a lower proxy can favor leaving the native goal. Selecting a published metric did not by itself justify treating it as a sufficient gate for physical goal attainment. This was a limitation of our experimental formulation; it is preserved rather than silently repaired after outcomes.

| Selection | Mean native joint position error (px) | Mean wrapped angle error (rad) |
|---|---:|---:|
| Predicted NGC |117.054|1.38815|
| Oracle center repair |114.775|1.42024|
| Oracle response repair |115.508|1.42206|
| Oracle realized NGC |116.095|1.36390|
| Oracle minimum workload proxy |159.131|1.52465|

Realized-NGC selection thus slightly improves these two native errors on average while worsening the workload proxy. The differences are descriptive, over 8 initial contexts with no native hits; neither statistical significance nor meaningful full-episode improvement is established. No new weighted combination, success threshold or post-hoc replacement gate was introduced.

Pair 5 illustrates the distinction. The exact goal itself has workload proxy211.869px. Predicted-NGC selection gives native position error25.678px; realized-NGC selection gives20.895px. Both narrowly miss the native20px position threshold, but the proxy incorrectly favors the former. The minimum-proxy candidate is much farther from the native target (164.849px). This explanatory case was chosen post hoc; the full 8-context results remain the claim basis.

![Post-hoc metric illustration](../../results/DAC1/19-final-metric-figures/pair 5-readout-example.png)

The source goal image's observed gray T and blue pusher specify the target. The green rendering overlay is preserved from the source simulator; it must not be substituted for the supplied image-goal state. No pixels or simulator physics were edited.

## What was verified, and what remains untested

The [protocol audit](SOURCE_AND_PROTOCOL_AUDIT.md) pins checkpoint, source observations, action scaler, simulator, graph exclusions and published history. The full graph uses 5,000 source observations, mutual 15 neighbors and 4 anchors, with one bridging edge. Lossless packed distances reconstruct bitwise. It is a new source-recipe graph, not the authors' recovered artifact.

An independent calculation verifies effective actions and best retention on all 8 contexts; native success agrees on all 3,200 primitive replay transitions. Float64 NGC reference scores differ by at most 0.00011014. Independent rectangle-area quadrature agrees with the author physical proxy within 0.0000138px. A first overly strict1e-8-pixel audit tolerance failed and is retained; the corrected audit explicitly accounts for float32 goal arithmetic. The simulator pilot verifies exact complete-contact replay, source rest initialization and three-frame/two-block history. Initial source/CPU image mismatch is retained (mean0.380813/255; maximum80/255), with no claim of bitwise GPU reproduction.

| Status | Finding |
|---|---|
| Verified implementation / source result | Native actions, retention, physics replay, success arithmetic, full graph/readout, pinned released outcome records |
| Descriptive | Failed8-context gate; prediction/ranking errors; all oracle repair and native-error numbers |
| Mixed / limited | Realized scores worsen the workload proxy but slightly improve mean native errors; no meaningful full-episode headroom established |
| Established mathematics / standard consequences | Paired ridge identity, simultaneous difference-to-regret bound, conditional split calibration, metric-band minimax equality, need for a physical readout relationship |
| Untested | Fitted calibration effectiveness, uncertainty coverage, all four requested learned/uncertainty selection comparisons, full200-step closed-loop improvement, generalization, necessary representation ambiguity |
| Not established | Novel algorithm, novel theorem, validated independent scientific contribution |

The small pointwise and centered-relative ridge modules, uncertainty normalizers and selectors are implemented as an **unexecuted conditional prototype**. No fitted weights or calibration radii were produced. Nine calibration and two evaluation episodes have only their prespecified source inputs retrieved; no local candidate labels or closed-loop outcomes were accessed for them. Their absence is a consequence of the failed gate, not an access or compute blocker. Coverage is therefore unmeasured. Source-episode separation would not certify checkpoint-training holdouts or exchangeability, and initial-context calibration would not certify shifted closed-loop plans.

## Targeted prior art and mathematical interpretation

The [theorem/method register](../../literature/DAC1_TARGETED_VERIFICATION.md) covers the requested AD-WM, prediction-error and predictability papers, NGC/directed reachability, conformal MPC, ranking-and-selection and regret optimization. The close contemporary [conformal-regret-set paper](https://arxiv.org/html/2611.11973v1) already develops post-hoc regret calibration and robust refinement. A finite shortlist maps to a simplex cost-vector problem; changing terminology does not confer novelty.

Our paired regression is centered ridge/fixed-effects algebra. Context-level maximum residual scores are established conformal constructions. The proposed nonuniform pair radii form a metric, so the upper-regret selector exactly solves minimax regret over its coherent difference-band set; this follows from standard Lipschitz distance potentials, not a new theorem. That set need not describe physically realizable errors, and valid coverage still requires assumptions not established by the source-order split. The [mathematical note](../../mathematics/DAC1_CALIBRATION.md) and [provenance register](../../literature/MATHEMATICAL_PROVENANCE.md) retain proofs, assumptions and classifications.

## Development recommendation and stopping decision

Do not fit or promote this particular residual-target prototype on the present evidence. Do not infer that a new encoder, representation, uncertainty estimator or optimizer is required. The preserved data support a narrow conclusion: exact realized-NGC scores alone do not pass this workload-proxy gate on these initial shortlists; the gate cannot decisively answer native control efficacy.

The specific remaining evidence requirement, if scientific review authorizes continuation, is **prospectively defined native-goal headroom over actual closed-loop decisions**, with position and angle retained separately and the published workload proxy treated as secondary. This should use the verified PushT framework and strong controllers; it is not a recommendation for a new benchmark search or an automatic campaign. Any revised gate must be fixed before new outcomes. Independent source contexts and adequate uncertainty calibration would still be needed before claiming a useful calibration contribution. No follow-on execution is authorized by unused CPU.

The bounded investigation closes at **398.814955/1,800 scientific CPU seconds**,19 retained runs, one scientific worker/thread. All failed/interrupted attempts are charged. A transient external disk-space drop triggered the guard; only reproducible DAC1 transport cache was evicted, and the user freed space. Final reserve verification is recorded in [integrity](../../results/DAC1/FINAL_INTEGRITY.json). No learner fitting, world-model training, GPU, paid service or public release occurred. Preserve all historical evidence, commit/push private main and return for scientific review.
