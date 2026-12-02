# Baseline feasibility and concrete investigation

**Completed:** a fixed reanalysis of released LeWM/NGC Reacher outcomes and a mathematical/source-code audit of the existing NGC cost. **Not performed:** new learner training, frozen-encoder inference, simulator control reruns, classical-controller experiments or a benchmark campaign. This distinction is essential: reproducing an aggregation is not independent replication of the underlying experiments.

## Empirical result

All 54 selected files passed source-hash and contract checks. They contain 5,400 planner-run outcomes: two costs, three offsets, three pair seeds, three planner seeds and 100 pairs per seed. Planner seeds were averaged within each pair. Offsets were analyzed separately; no historical-project or cross-task metric was pooled.

| Published goal offset | L2 success (%) | NGC success (%) | Paired NGC − L2 (percentage points) | Pair-bootstrap 95% interval | Gained / lost pairs |
|---|---:|---:|---:|---:|---:|
| 25 | 99.56 | 99.44 | −0.11 | [−0.78, 0.56] | 4 / 5 |
| 50 | 95.56 | 100.00 | +4.44 | [2.33, 6.89] | 15 / 0 |
| 100 | 80.56 | 100.00 | +19.44 | [15.22, 23.78] | 68 / 0 |

These are the NGC authors' main-protocol checkpoint/data outcomes, not the official LeWM checkpoint under its original protocol. NGC has five failed planner outcomes at offset 25, and zero at offsets 50 and 100. L2 has four, forty and 175 respectively. All 900 pair summaries and the unmodified source outcomes are retained.

**Dependence check:** each offset's 300 pairs come from 297 distinct episodes because the pair seeds reuse three episodes. The predeclared pair bootstrap is retained to reconstruct the published procedure; an explicitly additional episode-cluster sensitivity gives intervals [−0.78, 0.55], [2.33, 6.82] and [15.21, 23.84] points. This does not change the qualitative reading. The intervals condition on the available trained checkpoint/graphs; they do not cover training-seed variation, selection of this paper or real-world systems. Exact source bootstrap draws differ because our stream starts separately for Reacher/each offset instead of consuming earlier tasks' draws. We do not claim bitwise reproduction of published confidence intervals.

The strongest directly applicable existing readout largely removes the observed Reacher deficit. A new representation learner is therefore **not justified by these outcomes**. Nor does the result prove that all control-relevant information is retained: success on this finite task cannot certify every downstream task, velocity condition or safety requirement.

## Protocol limits that change the interpretation

NGC's main protocol uses zero initial velocity, excludes already-successful starts and compares the unlimited shoulder on the circle. These are published settings; we did not change them. The original LeWM protocol differs. NGC Appendix C.1 reports a −1.3-point difference with a [−9.3, 6.7] interval for the original released Reacher checkpoint at offset 25. That paper-only result is not numerically reanalyzed here, and it is not pooled with the table above. Main-protocol gains cannot be attributed to a method by subtracting across protocols.

The small outcome archive removes executed actions and contains no candidate-level latent prediction errors, physical rollout scores, calibrated uncertainty or constraint traces. Thus **prediction error and uncertainty coverage are unavailable**, not zero. It cannot separate encoder loss from prediction, cost or search failures, or support a safety claim. Native task success and physical terminal distance are also different metrics.

## Mathematical/source-code result

The [full derivation](mathematics/ApplicationBridge/LATENT_READOUT_AUDIT.md) investigates the existing NGC terminal readout. Its hard local-distance/graph-route switch can be discontinuous. An exact 16-node construction retains the published 15-neighbor/four-anchor rules; the witness analytically extends to 5,000 nodes. It is an analytical fixture, not a benchmark with a reduced graph budget.

For two queries separated by (2\epsilon), the exact readout gap is (1.6+2\epsilon). The source implementation gives:

| Query separation | Released-code cost change / separation |
|---:|---:|
| .02 | 81.0000 |
| .002 | 800.9882 |
| .0002 | 8000.4996 |

This refutes our initial global-Lipschitz conjecture, which the NGC paper does not assert. It does not refute the published success rates. A **conditional local 1-Lipschitz bound** is proved when perturbations cannot change the branch or nearest-anchor set. Twelve perturbation checks corroborate the proof. The argument uses established distance/order-statistic/envelope inequalities; originality is not certified.

No latent cloud from a trained Reacher encoder was used in this fixture. Whether discontinuities or small margins materially affect real action choices is unresolved. This is precisely why we do not turn the counterexample into a proposed replacement objective.

## Failures and compute

Run 01 completed the outcome reanalysis, then failed an absolute (10^{-4}) source-versus-float64 agreement assertion near a coincident node. Run 02 retained the numerical discrepancy and checked the scientifically relevant jump instead; the source itself documents float32 matrix-product-distance cancellation. Run 03 added the graph-size and episode-dependence audit. No raw run was overwritten, and no result was selected by improving the benchmark.

Total measured scientific CPU: **5.727948 / 1,800 seconds**, including all imports and the failed run, with one worker and one configured numerical thread; Torch thread counts explicitly read as one. No GPU was initialized. [Ledger](results/ApplicationBridge/RESOURCE_LEDGER.md) · [raw final results](results/ApplicationBridge/03-final-contract-check/reacher_reanalysis.json) · [cost fixture](results/ApplicationBridge/03-final-contract-check/ngc_cost_diagnostic.json).

Upstream timing remains in the raw records and in `upstream_timings.json`, labeled **NVIDIA RTX 4090**. It is not a CPU estimate. The local runtime is Python 3.11.7, NumPy 1.26.4, SciPy 1.11.4 and Torch 2.12.0 on macOS ARM; this differs from the published full-control stack. Only portable numerical source functions were executed.

## Reproduction and remaining access barrier

The [contract](research/ApplicationBridge/BASELINE_CONTRACT.md) preceded scientific execution. The [source manifest](references/ApplicationBridge/ngc/SOURCE_MANIFEST.json) preserves unmodified selected source/outcomes with upstream provenance and MIT attribution. No complete training/checkpoint archive was copied. Reanalysis can be rerun after review with the recorded environment using `python3 scripts/run_application_bridge.py --label <new-label>`; the wrapper refuses unresolved reservations or excess budget. The instruction is documentation, not authorization for another phase.

A live matched investigation still needs the frozen checkpoint, 5,000 actual graph-node images or their verified latents, candidate-level predictions, reproducible state replay and a matched classical image/history estimator. The released Reacher image archive is 23.75 GB and the official planner stack targets CUDA. We did not reduce CEM or graph settings to claim CPU feasibility. Portable arithmetic is demonstrated feasible; the complete live comparison under this budget is **not established**, rather than proved impossible.

**Decision:** retain Direction 1 as the research program, with a focused question about usable/calibrated latent information. Do not begin a new encoder or readout algorithm. Review the [specific next measurement](NEXT_CONTRIBUTION_PROPOSAL.md) before any further execution.
