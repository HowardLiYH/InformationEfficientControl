# AB2 scientific resource ledger

Separate allowance: 1,800 CPU seconds. All scientific subprocesses ran serially, with numerical thread variables and Torch intra/inter-op threads configured to 1. No GPU, training or paid compute. Imports, extraction, simulator/model execution, plotting and numerical verification are charged. Repository inspection, literature reading, document formatting, hashes and Git delivery are administrative.

| Run | CPU seconds | Wall seconds | Peak RSS bytes | Exit |
|---|---:|---:|---:|---:|
| 01-source-pairs | 1.213744 | 28.890 | 70877184 | 0 |
| 02-interface-and-input-gates | 3.833719 | 5.814 | 590020608 | 0 |
| 03-pair 0-seed 42 | 76.527125 | 89.006 | 693026816 | 0 |
| 04-pair 0-seed 43 | 65.889045 | 68.782 | 715620352 | 0 |
| 05-development-calibration | 0.148318 | 0.627 | 34029568 | 0 |
| 06-pair 1-seed 42 | 57.093168 | 72.206 | 637337600 | 0 |
| 07-pair 1-seed 43 | 38.645684 | 43.918 | 696303616 | 0 |
| 08-pair 2-seed 42 | 62.707733 | 68.886 | 695484416 | 0 |
| 09-pair 2-seed 43 | 47.309034 | 52.925 | 697401344 | 0 |
| 10-pair 3-seed 42 | 46.356436 | 48.654 | 715259904 | 0 |
| 11-pair 3-seed 43 | 45.678993 | 47.356 | 712048640 | 0 |
| 12-pair 4-seed 42 | 44.134629 | 45.815 | 757891072 | 0 |
| 13-pair 4-seed 43 | 53.256508 | 54.837 | 782630912 | 0 |
| 14-training-action-conventions | 1.287936 | 2.201 | 355287040 | 0 |
| 15-matched-evidence-analysis | 2.360474 | 3.386 | 135544832 | 0 |
| 16-saved-candidate-witnesses | 9.897989 | 10.889 | 553074688 | 0 |
| 17-final-numerical-verification | 0.820331 | 1.383 | 219430912 | 0 |

Total: **557.160866 /1,800 scientific CPU seconds**. All 17 scientific runs completed successfully. Maximum per-run RSS: 782,630,912 bytes. Lowest recorded free space at reservations/completions: 8,182,206,464 bytes; floor 5,368,709,120 bytes (5GiB). Each planning solve also checks the floor before writing its records.

CPU reservations include 2 seconds beyond each worker cap; the wrapper refuses a reservation exceeding the remaining global allowance. It also refuses overlapping/unresolved reservations. Actual charges, source snapshots, commands and results are retained in `runs.jsonl` and each run directory. No unused allowance authorizes AB3.

Administrative checks retain the historical Learning Allocation HEAD discrepancy already documented in AB1; its immutable trees/files still match. This is not a scientific run failure.
