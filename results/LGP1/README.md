# LGP1 completed evidence

Stages 2–4 are complete: matched fitting, verified search integration and all ten actual controller episodes. Every controller achieved 0/2 native successes. [Scientific report and final decision](../../research/LGP1/SCIENTIFIC_REPORT.md).

Ten successful scientific runs used **1,370.488316 / 1,800 CPU seconds**, one worker and numerical thread. [Serial ledger](runs.jsonl) records every scientific import, fit, audit and experiment. Minimum recorded free space was 10,710,204,416 bytes, above the 5-GiB reserve. [Final preservation/resource audit](FINAL_INTEGRITY.json) verifies 10,360 prior protected blobs, 242 source-snapshot hashes and the unchanged checkpoint/graph/head/deployed sources. Every run retains stdout/stderr and immutable source copies.

| Evidence | Location |
|---|---|
| Established SPO+ oracle/subgradient and small primal–dual check | [01 audit](01-spo-reference-audit/audit.json) |
| Grouped validation, optimizer records and fitted heads | [02 fit](02-grouped-head-fitting/fit.json), [coefficients](02-grouped-head-fitting/heads.npz) |
| Exact inherited CEM/baseline agreement | [03 audit](03-old-context-runtime-audit/audit.json) |
| Actual integrated-score arithmetic and readable coefficients | [04 audit](04-integrated-score-audit/audit.json), [heads](04-integrated-score-audit/fitted-heads.json) |
| Prospectively specified source inputs | [05 access](05-prospective-source-inputs/inputs.json) |
| All five actual pair-21 controllers | [06 cell](06-pair21-five-arm-closed-loop/cell.json) |
| All five actual pair-22 controllers | [07 cell](07-pair22-five-arm-closed-loop/cell.json) |
| Complete outcomes, paired contrasts, common pools and attribution | [08 summary](08-final-matched-analysis/summary.json), [queries](08-final-matched-analysis/queries.json) |
| Independent scores, source-native states, actions and execution | [09 verification](09-independent-final-verification/verification.json) |
| Actual trajectory figure | [10 PNG](10-actual-trajectory-figure/native-trajectories.png), [SVG](10-actual-trajectory-figure/native-trajectories.svg) |

Each controller directory retains its episode trajectory and every solve's 9,000-sample search bank, scored mean, 16-candidate shortlist, pre-replay deployed index, full-contact simulator replays and diagnostics. Future physical outcomes never select deployed actions. The 80 query visits yield 75 distinct replayed pools; none contains a native-success trajectory. Coverage is limited to the replayed shortlist. Source episodes and candidate queries must not be counted as independent samples interchangeably.

The contract was frozen at `e58fd4f`; fit/deployment sources were pushed at `00a0becff9ba0a070d0fe8939d2c173ef7517e6e` before new futures. All historical science is preserved. No stages 5–6 execution, world-model retraining, GPU or paid service occurred. Scientific execution stops at the completed stage-4 review boundary.
