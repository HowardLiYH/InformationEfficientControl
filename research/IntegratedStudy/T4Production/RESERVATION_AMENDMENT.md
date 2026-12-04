# T4 checkpoint reservation amendment

Effective after the verified production receipt `6f922b0472f9710d5562ff3ebf1448a60b53d813`. Operational authorization covers renewable checkpoint reservations for long jobs. The frozen manifest SHA-256 is `f94bfbe65728bf61264a433c1565731fa8c31ec08bdbf1656d3f774889e07d8a`.

## Incident and accounting

The 75 completion markers, their recorded artifact hashes and all 34 active recovery files verified. The active physical CEM journal is at prefix G, query 01, next iteration 25 of 30. The original Git generation contains the global RNG/contact snapshot, the completed prefix and the active episode/search journals. Colab showed zero sessions and zero unit rate by 19:52 EST on December 3. Manage sessions again showed no active sessions before this reconciliation.

The last receipt recorded 2,373.554 CPU seconds for a job forecast at 2,400. The dispatcher armed an ITIMER_REAL alarm for the outstanding 26.446 seconds minus one second. Its preceding five-iteration groups took 55.3–56.4 wall seconds. The CPU forecast reduced a wall-clock watchdog below the observed cost of the next progress interval. Both the retained receipt and the displayed cell end time fall within 18:54 EST. This is a sufficient operational explanation. The process exit signal and exact allocation end time were not preserved.

Charge the full outstanding 26.446 CPU seconds to the job and another 120 seconds to the cumulative CPU ledger for release/publication. Charge the entire unobserved period through the first confirmed zero-session upper bound at 1.50 units/hour (1.448 units). Preserve measured allocated wall separately from that 3,474-second uncertain billing interval. The displayed account balance fell 3.50 units across the session. That observation is not an itemized debit. The resulting pre-relaunch cumulative balances are 12.817 CPU hours and 5.526 unit upper estimate. See the [immutable retirement accounting](../../../results/ColabProduction/sessions/27942267-f32c-444c-9fa2-643bbebadcbd-retired.json).

## Evidence for the remaining physical jobs

Intervals include publication and restoration overhead measured between successive ledger samples. They are dependent observations, not population guarantees. Counts include the interrupted case.

| Policy | Jobs remaining | Original whole-job CPU estimate | Five-iteration receipts | CPU seconds min / median / max | Wall seconds min / median / max |
|---|---:|---:|---:|---|---|
| FN | 61 | 2,400 s | 59 | 44.4 / 47.8 / 78.2 | 46.4 / 51.7 / 80.5 |
| FE | 13 | 5,400 s | 54 | 54.3 / 64.2 / 90.0 | 56.7 / 67.4 / 92.6 |

Three completed FN jobs consumed 283, less than 1, and 559 CPU seconds. Three completed FE jobs consumed 335, less than 1, and 3,308 seconds. The interrupted FN job alone had already consumed 2,374 seconds before reconciliation. Variation in prefixes, native hits and restored contact history prevents reliable whole-job hard timeouts. No evaluation outcome was used to select a different schedule or workload.

## Operational rule

At admission or the next verified scientific boundary, reserve at most the lesser of 480 seconds, the manifest's single-job allowance, available global CPU after the release reserve, and remaining metered allocation converted at 1.50 units/hour after the release reserve. A single-core worker bounds a lost segment's CPU by elapsed wall time. The old watchdog continues to guard Git publication. Extension becomes effective only after private main acknowledges the successor generation, with publication time deducted. A worker that ceases to advance cannot renew by sending heartbeats. Five physical CEM iterations, ordinary planning queries and completed jobs retain their existing boundaries. Future physical receipts identify the query path and iteration.

Cumulative job CPU persists across slices and recovery. The original whole-job estimate remains a forecasting quantity. Reports treat its overrun separately from an overdue durable checkpoint. The 612,000-second pre-audit ceiling, 36,000-second final audit reserve within 648,000 seconds total, 170 existing units, single worker and thread, hash verification, platform admission and 5 GiB Colab raw storage reserve continue to apply. AWS and Mac scientific dispatch remain fenced.
