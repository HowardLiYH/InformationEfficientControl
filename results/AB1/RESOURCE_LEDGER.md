# AB1 scientific resource ledger

Additional allowance: 1,800 CPU seconds; one worker and one configured numerical thread. All numerical imports, failed runs, source data reads, model inference, simulator evaluations and plotting are included through OS child user+system time. Repository inspection, metadata HTTP downloads, dependency installation and documentation are setup/administration, not learner execution. No GPU or paid service.

| Run | Exit | CPU seconds | Wall seconds | Peak RSS bytes |
|---|---:|---:|---:|---:|
| 01-original-archive-prefix | 0 | 0.156385 | 3.287 | 30752768 |
| 02-source-slice-structure | -15 | 4.677748 | 184.500 | 47316992 |
| 03-selected-source-structure | 0 | 0.117104 | 0.188 | 51773440 |
| 04-source-input-extraction | 1 | 0.154976 | 0.346 | 50970624 |
| 05-mapped-source-input-extraction | 0 | 2.564922 | 61.243 | 165068800 |
| 06-frozen-model-source-replay-preflight | 1 | 0.931702 | 1.609 | 306708480 |
| 07-cpu-port-fidelity-and-runtime | 0 | 4.201275 | 7.580 | 603914240 |
| 08-actual-planning-query-pilot | 0 | 15.198040 | 16.688 | 683507712 |
| 09-evidence-and-source-arithmetic-audit | 0 | 1.994139 | 3.282 | 325681152 |
| 10-full-trajectory-figure | 0 | 0.699197 | 1.043 | 89948160 |
| 11-review-figure-layout | 0 | 0.651516 | 0.899 | 92897280 |

Total: **31.347004 / 1,800 CPU seconds**. All reservations closed. The maximum RSS is an OS process high-water measure, not the sum of unrelated runs. No further scientific run is authorized by unused allowance.

Run 02 was deliberately terminated during broad remote HDF5 metadata enumeration. Run 04 failed on a manifest key (`test_source_episodes`, not `eval_source_episodes`) before extraction. Run 06 failed the exact-RGB gate; the pre-planning CPU-port amendment and run 07 preserve the discrepancy. Run 10 only expands the figure viewport to include the full saved trajectories; it does not repeat model/simulator execution.

Run11 adjusts only the saved-data figure typography after visual inspection; no new model or simulator computation.
