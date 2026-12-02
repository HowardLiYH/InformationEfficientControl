# AB4 scientific resource ledger

Hard ceiling: 1,800 additional scientific CPU seconds, one worker/thread, at least 5 GiB free. Completed total: **298.994461 CPU seconds**. No unused allowance authorizes further work.

| Run | CPU seconds | Wall seconds | Exit |
|---|---:|---:|---:|
| 01-published-outcomes | 0.046568 | 0.091 | 0 |
| 02-independent-ab3-audit | 4.819198 | 6.025 | 0 |
| 03-prospective-inputs | 5.088218 | 36.991 | 0 |
| 04-pair0-b1-best | 34.361735 | 36.744 | 0 |
| 05-pair0-ngc-b1-best | 16.283949 | 17.135 | 0 |
| 06-pair2-b1-best | 13.071361 | 13.896 | 0 |
| 07-pair2-ngc-b1-best | 15.891033 | 16.716 | 0 |
| 08-pair3-b1-best | 67.906015 | 69.711 | 0 |
| 09-pair3-ngc-b1-best | 41.256535 | 42.542 | 0 |
| 10-pair4-b1-best | 63.996258 | 64.975 | 0 |
| 11-pair4-ngc-b1-best | 28.689951 | 29.829 | 0 |
| 12-saved-evidence-attribution | 3.148046 | 4.091 | 0 |
| 13-tie-history-reference | 1.665888 | 2.482 | 1 |
| 14-tie-history-reference-fixed | 1.691512 | 2.600 | 0 |
| 15-figure-layout | 0.631514 | 0.915 | 0 |
| 16-final-numerical-verification | 0.446680 | 0.781 | 0 |

All imports, source extraction, failed scientific checks, controller evaluations, saved-data analysis and plot rendering are included. Run13 is a retained import failure; run14 corrects only the import export. Runs12/15 retain both figure layouts. Wrapper source snapshots and the raw JSONL record the reservation, actual resource usage, free bytes and command for each run. Administrative source hashing, report formatting, Git operations and preservation checks do not execute scientific calculations and are excluded.
