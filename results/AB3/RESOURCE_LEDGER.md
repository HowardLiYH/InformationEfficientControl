# AB3 scientific resource ledger

Completed **39 runs; 1044.872257 / 1,800 scientific CPU seconds**. One serial scientific worker and one numerical thread; no training, GPU or paid service. Every recorded reservation/completion retains at least 5 GiB free. Four asynchronous network connections during graph access are I/O only.

All imports, failed/interrupted access attempts, extraction, graph construction, model/simulator execution, analysis, plots and numerical checks are charged. Administrative formatting, file hashes and Git delivery do not execute scientific models. CPU is measured from child-process user + system resource usage; wall time includes network waiting. Unused allowance does not authorize another experiment.

| Run | CPU seconds | Wall seconds | Exit |
|---|---:|---:|---:|
| 01-selection-and-input-gates | 1.176258 | 2.398 | 0 |
| 02-pair0-seed42 | 32.851735 | 34.388 | 0 |
| 03-pair0-seed43 | 43.257700 | 44.576 | 0 |
| 04-pair1-seed42 | 23.063649 | 24.008 | 0 |
| 05-pair1-seed43 | 23.092760 | 24.024 | 0 |
| 06-pair2-seed42 | 23.557733 | 24.498 | 0 |
| 07-pair2-seed43 | 23.352368 | 24.379 | 0 |
| 08-pair3-seed42 | 33.386859 | 34.307 | 0 |
| 09-pair3-seed43 | 33.585385 | 34.675 | 0 |
| 10-pair4-seed42 | 22.760943 | 23.775 | 0 |
| 11-pair4-seed43 | 23.931670 | 25.221 | 0 |
| 12-ngc-source-access-pilot | 14.065558 | 389.122 | -15 |
| 13-ngc-selective-frames-pilot | 11.803515 | 266.653 | 0 |
| 14-ngc-transport-reuse-audit | 0.359111 | 8.743 | 0 |
| 15-ngc-full-source-graph | 13.287709 | 317.604 | -15 |
| 16-ngc-source-graph-prefetch | 225.636025 | 4105.907 | 0 |
| 17-ngc-pair0-seed42 | 16.267062 | 17.912 | 0 |
| 18-ngc-pair0-seed43 | 15.692388 | 16.556 | 0 |
| 19-ngc-pair1-seed42 | 15.667512 | 16.624 | 0 |
| 20-ngc-pair1-seed43 | 15.807153 | 16.757 | 0 |
| 21-ngc-pair2-seed42 | 15.707149 | 16.627 | 0 |
| 22-ngc-pair2-seed43 | 15.919762 | 17.027 | 0 |
| 23-ngc-pair3-seed42 | 16.077986 | 17.113 | 0 |
| 24-ngc-pair3-seed43 | 15.619560 | 16.470 | 0 |
| 25-ngc-pair4-seed42 | 15.320130 | 16.162 | 0 |
| 26-ngc-pair4-seed43 | 15.683968 | 16.254 | 0 |
| 27-additional-source-inputs | 1.661517 | 13.619 | 0 |
| 28-additional-pair5-seed42 | 73.668203 | 75.650 | 0 |
| 29-additional-pair5-seed43 | 63.625766 | 65.190 | 0 |
| 30-additional-pair6-seed42 | 64.550841 | 66.351 | 0 |
| 31-additional-pair6-seed43 | 63.219755 | 71.066 | 0 |
| 32-ngc-additional-pair5-seed42 | 15.533291 | 17.091 | 0 |
| 33-ngc-additional-pair5-seed43 | 15.968793 | 16.874 | 0 |
| 34-ngc-additional-pair6-seed42 | 15.817249 | 16.592 | 0 |
| 35-ngc-additional-pair6-seed43 | 15.895735 | 16.624 | 0 |
| 36-matched-evidence-analysis | 0.936957 | 1.676 | 0 |
| 37-saved-query-attribution | 1.345515 | 1.695 | 0 |
| 38-final-review-figure | 0.578184 | 0.750 | 0 |
| 39-final-numerical-verification | 5.138803 | 6.059 | 0 |

Runs 12 and 15 were explicitly interrupted for access-engineering changes; their assessments, partial data and charges are preserved. Run 36's first plot had overlapping labels/low-contrast text; run 38 renders the same saved outcomes readably, preserving the first plot. No scientific metric was changed.

The [optional cohort gate](optional_cohort_gate.json) was evaluated at 706.931648 CPU seconds, before additional-source extraction/outcomes, with a conservative 780-second reservation. The [additional NGC gate](optional_ngc_gate.json) was evaluated at 973.657730 seconds and reserved 348 seconds. Pair/seed selection was already fixed in the prospective contract.

[Exact commands and resource records](runs.jsonl) · [final integrity](FINAL_INTEGRITY.json) · [evidence index](README.md).
