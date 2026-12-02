# DAC3 resource ledger

Scientific execution is closed. Nine successful recorded runs used **1,069.360536 / 1,800 scientific CPU seconds**. One scientific worker and one configured numerical thread; no GPU, paid resource or world-model retraining. Unused resources authorize no additional experiment.

| Run | Scientific CPU s | Wall s | Exit |
|---|---:|---:|---:|
| 01-grouped-native-fit | 0.524120 | 0.941 | 0 |
| 02-prospective-source-inputs | 0.738622 | 26.574 | 0 |
| 03-independent-fit-audit | 0.191159 | 0.292 | 0 |
| 04-new-initial-evaluation-pools | 30.307211 | 33.009 | 0 |
| 05-pair19-four-method-closed-loop | 515.310570 | 525.837 | 0 |
| 06-pair20-four-method-closed-loop | 520.108110 | 553.435 | 0 |
| 07-matched-native-analysis | 0.177689 | 0.349 | 0 |
| 08-independent-outcome-verification | 1.267094 | 1.392 | 0 |
| 09-native-trajectory-figure | 0.735961 | 1.068 | 0 |

The minimum recorded reservation/completion free space was 8,893,677,568 bytes, above the 5 GiB reserve (5,368,709,120 bytes). Each physical replan also checked that reserve. No failed scientific run was discarded; all nine completed successfully. Gym array-casting, undefined historical Spearman and temporary Matplotlib-cache warnings remain in stderr. They did not alter the frozen method or execution.

## Scoring and replay accounting

Eight actual episodes each executed 200 primitive actions and eight replans. Each logical solve scores 9,000 CEM samples plus the final mean. The eight controllers therefore represent 576,064 logical scoring sequences. Two initial searches are shared under exact input/RNG checks; 58 actual new searches score 522,058 sequences in total. No extra rescoring is hidden in the learned selectors: they use stored latent outputs and the same 16 candidates.

All 64 controller visits replay 16 candidates for 25 actions: 25,600 diagnostic primitive steps. The two separately charged initial-pool runs add 800 diagnostic steps. Actual controller execution adds 1,600 actions. Duplicate initial replays are retained and charged; deduplication affects descriptive pool counts only, not resource accounting.

Run01 includes historical dataset assembly, ten held-episode fits, final fitting, calibration and independent algebra references. Run02 charges selective source observation access. Run03 is the additional independent fit audit. Runs04–06 include world-model imports, planning, graph scoring, simulator diagnostics and recording. Runs07–09 contain descriptive analysis, independent outcome checks and the figure. Every run stores its exact command, immutable sources and source hashes.

The selector profile averages 0.434 ms for all four selection rules together on one fixed pool (100 repetitions). Standalone logical episode planner time is approximately 135–139 CPU seconds; shared actual initial costs are counted once. Episode clocks include diagnostic replay/recording and exclude the separately charged initial search, so they are not deployment-only latency.

Documentation, Git delivery and final file/hash preservation checks are administrative and launch no model, simulator, learner or new numerical analysis. [Raw ledger](runs.jsonl) · [scientific report](../../research/DAC3/SCIENTIFIC_REPORT.md).
