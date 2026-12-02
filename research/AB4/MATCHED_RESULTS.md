# Matched offset-75 results

Four new source-distribution physical pairs; planner seed 42. Native budget 150 steps and strict 16 px success threshold. Contract frozen at `ab523a9a3815697ffb17978b6223b2577556d2e3`. No additional pairs were added after outcomes.

| Pair | Controller | Success | First hit | Steps observed | Final error (px) | Traveled path (px) | Path / source first-hit prefix |
|---:|---|:---:|---:|---:|---:|---:|---:|
| 0 | B1-best | yes | 74 | 74 | 13.76 | 344.03 | 0.861 |
| 0 | NGC-B1-best | yes | 23 | 23 | 11.09 | 123.75 | 0.310 |
| 2 | B1-best | yes | 23 | 23 | 14.36 | 112.95 | 0.293 |
| 2 | NGC-B1-best | yes | 21 | 21 | 15.98 | 94.28 | 0.245 |
| 3 | B1-best | no | — | 150 | 89.85 | 691.85 | 1.595 |
| 3 | NGC-B1-best | yes | 72 | 72 | 15.22 | 435.98 | 1.005 |
| 4 | B1-best | no | — | 150 | 150.13 | 500.07 | 1.351 |
| 4 | NGC-B1-best | yes | 48 | 48 | 13.08 | 274.20 | 0.741 |

The source reference is the same recorded trajectory stopped at its first native hit; it is **not an optimal path**. The ratio is descriptive, not a regret certificate or a modified success criterion. Net Euclidean progress per traveled distance, minimum goal error and exact zero-motion counts are in [episodes.csv](../../results/AB4/12-saved-evidence-attribution/episodes.csv).

B1-best: **2/4 successes**, 99.25 mean observed steps (failures censored at 150), 412.22 px mean traveled path. NGC-B1-best: **4/4 successes**, 41.00 mean first-hit steps, 232.05 px mean traveled path. NGC uses fewer steps and less path on each of these four cases; no statistical population advantage is asserted. Its final goal error is not uniformly lower, and the native task stops as soon as the threshold is reached.

![Actual closed-loop trajectories](../../results/AB4/15-figure-layout/trajectories.png)

The initial render is retained in run 12; run 15 corrects only layout. Black markers denote starts, green stars goals, dashed green circles native success thresholds. Gray walls give visual context; the simulator also applies agent-radius exclusion, doorway margin and pushback.

## Actual selected-query prediction diagnostics

These are full 25-step replay endpoints, including steps after an earlier success. They must not replace the actual episode outcomes above. L2 scores are squared latent distances; NGC scores are graph/readout distances. **Do not pool their scales.** Every selected action minimizes its recorded 9,001-element pool; this does not certify global search quality.

### B1-best

| Pair | Replan | Predicted score | Realized score | Latent error norm | Endpoint error (px) |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 283.5233 | 324.2393 | 6.5132 | 59.55 |
| 0 | 1 | 293.2577 | 370.6040 | 8.5978 | 77.51 |
| 0 | 2 | 286.5303 | 257.4258 | 3.4275 | 10.48 |
| 2 | 0 | 189.9621 | 288.2159 | 6.7167 | 9.23 |
| 3 | 0 | 249.1477 | 335.3506 | 9.6553 | 79.21 |
| 3 | 1 | 255.5722 | 323.4777 | 9.1775 | 101.17 |
| 3 | 2 | 256.5271 | 310.3401 | 9.5552 | 91.45 |
| 3 | 3 | 254.2089 | 372.2806 | 10.3946 | 97.34 |
| 3 | 4 | 254.6741 | 327.0629 | 8.9668 | 97.91 |
| 3 | 5 | 257.6630 | 300.8754 | 6.3595 | 89.85 |
| 4 | 0 | 385.9152 | 408.7732 | 3.0911 | 122.40 |
| 4 | 1 | 206.6291 | 396.4505 | 12.8345 | 154.89 |
| 4 | 2 | 238.0059 | 425.5391 | 15.9482 | 138.20 |
| 4 | 3 | 210.6968 | 391.7117 | 12.4227 | 155.60 |
| 4 | 4 | 206.5431 | 398.4449 | 12.8560 | 154.48 |
| 4 | 5 | 172.4643 | 407.2532 | 14.7251 | 150.13 |

### NGC-B1-best

| Pair | Replan | Predicted score | Realized score | Latent error norm | Endpoint error (px) |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 3.3006 | 1.4748 | 3.4893 | 0.99 |
| 2 | 0 | 3.1688 | 1.2037 | 3.3636 | 0.58 |
| 3 | 0 | 2.9239 | 368.1901 | 22.6941 | 69.82 |
| 3 | 1 | 152.4481 | 155.5695 | 5.9981 | 125.88 |
| 3 | 2 | 3.6648 | 2.4802 | 4.6642 | 1.36 |
| 4 | 0 | 25.9385 | 249.9110 | 20.8635 | 52.93 |
| 4 | 1 | 3.6919 | 0.8467 | 3.9746 | 0.58 |

## Search and computation

23 solves: 16 L2, 7 NGC. Mean search CPU per solve is 10.0248 s and 12.4161 s, respectively. All four initial 300-candidate populations match exactly across controllers. Search trajectories subsequently differ because each objective changes elite selection and each controller visits its own states. All 23 recorded pool residuals are zero. Each pool contains 9,001 distinct proposed and effective sequences; physical coverage is only the fixed five-query subset.

All scoring calls are accounted separately: 207,000 sampled predictor sequences, 23 returned means, 23 selected audits, 230 diagnostic predictor sequences (raw/effective views of five queries), 115 physical replays and 230 additional NGC objective evaluations on stored latents. No diagnostic score selects deployed actions. Extra encoder calls for realized/goal images and import/setup costs are included in charged CPU; per-run timing includes more than CEM search.

Total AB4 scientific CPU is **298.994461 s** across 16 retained runs, including input extraction, independent audits, failures, analysis and figure rendering. One worker and one numerical thread; no training/GPU. [Ledger](../../results/AB4/runs.jsonl).

## History gate and claim limits

No NGC-B1-best episode fails, so the contract’s conditional history-aware episode comparison is not triggered. Source-history mechanics are independently checked, but full published-protocol performance is **not locally reproduced**. No unresolved failure is attributed to a new scientific need, and no claim is made that history has no efficiency benefit.

Four pairs and one planner seed provide descriptive attribution only. Their source-order rule was fixed before incidental exposure to one published outcome file; this is outcome-independent selection, not complete blinding. They are not certified checkpoint-training holdouts. The source graph is reconstructed, not the recovered author graph. CPU/numerical differences and the one-level renderer discrepancy remain. The larger published offset-75 failures are neither contradicted nor explained away by this sample.

Raw per-query scores/rankings, NGC geometry, counts and episode summaries: [analysis.json](../../results/AB4/12-saved-evidence-attribution/analysis.json). Decision: [close the bounded attribution study](SCIENTIFIC_DECISION.md).
