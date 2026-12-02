# DAC2 scientific resource ledger

Ceiling: 1,800 additional CPU seconds; one worker and one numerical thread; at least 5 GiB free. All ten scientific runs completed successfully. All source snapshots, stdout, stderr and resource records are retained. Administrative document/hash/Git work is separate.

| Run | CPU seconds | Wall seconds | Exit |
|---|---:|---:|---:|
| 01-reserved-calibration-contexts | 144.357597 | 172.699 | 0 |
| 02-fit-and-calibrate | 0.105961 | 0.185 | 0 |
| 03-reserved-evaluation-contexts | 33.919963 | 36.254 | 0 |
| 04-pair17-four-method-closed-loop | 513.336397 | 524.026 | 0 |
| 05-pair18-four-method-closed-loop | 498.373846 | 534.841 | 0 |
| 06-pair17-l2-reference | 120.371088 | 131.900 | 0 |
| 07-pair18-l2-reference | 110.634437 | 113.460 | 0 |
| 08-matched-outcome-analysis | 0.158275 | 0.251 | 0 |
| 09-independent-outcome-verification | 1.539132 | 1.662 | 0 |
| 10-native-trajectory-figure | 0.761624 | 1.284 | 0 |

Total: **1423.558320 / 1,800 CPU seconds**. Unused: 376.441680s; this does not authorize additional scientific execution.

Each of the eight principal episodes retains 72,008 logical model-scoring sequences; each reuses only its initial 9,001-sequence query and performs 63,007 new sequences. Those two shared initial queries are charged once in run 03. Each L2 episode performs 72,008 new sequences. All 80 controller solves retain 16 diagnostic replays of 25 actions each (32,000 diagnostic actions), separately from 2,000 actually deployed actions. Calibration and initial evaluation queries add their own recorded work. No diagnostic outcome selects a deployed action.

The episode clocks include evaluator work and exclude shared initial NGC searches/model startup; the ledger includes all of that compute. The analysis records actual-new and standalone logical planner CPU separately. A 100-call profile of all four rules averaged 0.000395 CPU seconds per 16-candidate pool; this is a small descriptive CPU profile, not a real-time deployment guarantee.

Every start/finish disk record exceeds 5 GiB. Runtime thread flags and torch configuration enforce one numerical thread. No GPU, paid resource or world-model fit. Matplotlib used a temporary cache because the default user cache was read-only; the figure completed successfully. Source-environment casting warnings are preserved in stderr.
