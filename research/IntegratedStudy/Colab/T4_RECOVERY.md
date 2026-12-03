# T4 benchmark and deliberate cold recovery

**Recovery passed.** The initial T4 wrote query 0 at action 25 to private main and released ownership. Colab ended that VM. A different VM with the same T4 model, driver, numerical libraries and CPU signature verified the manifest, restored simulator contacts and continued from query 1. It completed the 200-action U/442 episode. In an independent file-by-file check against a fresh trajectory, all 143 numerical arrays matched in shape, dtype and bytes, including 72,008 scores, planner RNG, retained plans, physical states, observations and executed actions. The first query's published files retained their original hashes. This establishes same-signature recovery on the fixed D0 case. [Cold checkpoint](https://github.com/HowardLiYH/InformationEfficientControl/commit/ec5f0678d1c878bd59a76d9760ae2dbb0fc0d15e) · [Audit](T4_RECOVERY_AUDIT.json)

**Final status.** All nine jobs completed. All 183 retained development files verified. The final T4 automatically released after publishing the FE result. Colab confirmed zero active sessions and zero current unit usage. Production remains paused.

## Measured development results

| Fixed D0 workload | T4 wall seconds | Worker and child CPU seconds | Timed CUDA stream seconds |
|---|---:|---:|---:|
| Fresh U, 8 queries | 45.76 | 27.75 | 18.21 |
| G, 8 queries | 45.93 | 27.83 | 18.38 |
| H50, one 9,001-score query | 7.17 | 5.12 | 4.28 |
| H75, one 9,001-score query | 9.37 | 7.32 | 6.52 |
| U continuation after fixed prefix, 7 queries | 41.08 | 25.15 | 16.40 |
| FN, one 9,001-score physical query | 228.23 | 217.77 | 0.00 |
| FE, one 9,001-score physical query with outcome encoding | 277.80 | 254.72 | 22.97 |

The warm wall timings include the running worker's checkpointing between measurements. They exclude fresh runtime setup, availability waits and part of the terminal push. Setup on the two successful launches took 26.84 and 31.70 seconds before the benchmark subprocess started. Archived Mac timings for U/G were 205.64/202.19 wall seconds including worker setup. The EC2 U episode used 242.89 CPU seconds. These accounting intervals differ. D0 U and G both ran the full 200 actions without a native hit. These are development timing and recovery cases, with no population-level efficacy inference.

The Colab host used Python 3.13, NumPy 2.4.6 and a Tesla T4 with 15,360 MiB. Initial setup failed while creating the virtual environment. A subsequent check passed fixed latent/cost regressions and then detected an archived physical velocity discrepancy of 0.000023865. Relative-action scaling produces a float32 displacement, and NumPy 2 changed its scalar addition to Pymunk's double position. The adapter restores the original promotion after scaling. The original tolerances were retained. All 200 replayed physical states then had zero error, the native flags matched, and the historical five-step observation frames passed exact comparison. Across eight archived plans the largest absolute cost and latent-coordinate discrepancies were 0.000015259 and 0.000005484.

## Metering, shutdown and resource accounting

The T4 selection was initially mistaken for free-tier access. The signed-in Resources panel identified Colab Pro with a rate of approximately 1.32 existing compute units per hour. On discovering that rate, the development VM was deleted; zero active sessions and zero usage rate were confirmed. The opening balance for the initial attempts was not recorded. Those attempts had no unit authorization and their exact unit consumption is unknown. No purchase was made.

The user then authorized at most 0.5 additional existing units. A third T4 used the same numerical signature and resumed FN from iteration 20 of 30, with 6,000 scores already published. It completed the 9,001-score query and then the full FE query. Each job performed 225,025 candidate simulator steps in addition to context restoration. A 14-minute runtime cutoff and automatic release on exit guarded the allowance. The third VM recorded 33.18 seconds of setup and 359.64 seconds between worker initialization and the last cost record, about 0.14 units for those intervals at the displayed rate, before connection and finalization overhead. The balance displayed 869.02 before the authorized reconnect and 868.96 after automatic release. Displayed balances can lag. These figures do not establish a final itemized debit.

The ledger includes 1,523.750 development CPU seconds. Two stopped attempts were conservatively charged their full outstanding reservations (900 seconds total). Including the immutable historical charge, the cumulative ledger is **10.4120 CPU hours**. The independent audit checked all 183 scientific files and confirmed all nine jobs completed in order, with no remaining owner or reservation. The original 99 production jobs retain their Mac provenance. [Audit and measured job costs](T4_RECOVERY_AUDIT.json) · [Reproducible audit](audit_results.py) · [Scientific execution ledger](../../../results/ColabDevelopment/state.json)

## Production decision for review

Using the previously frozen workload with a complete same-platform rebuild of 1,704 jobs, controller-specific D0 timings give a central estimate of **75.46 active wall hours, 63.16 additional CPU hours and 11.42 timed CUDA-stream hours**. A continuously allocated T4 at 1.32 units/hour would consume about **99.6 existing units** for that production estimate. Reconnects, queueing, setup, retry and final audit add cost or calendar time. The CPU estimate plus the existing ledger and 10-hour audit reserve gives **83.58 cumulative CPU hours**, within 180 on this estimate. The Mac-only plan would retain all 99 original jobs and requires roughly 90.07 further production CPU hours. Full EC2 migration was previously estimated at 165.12 further production CPU hours. These CPU totals and T4 wall time measure different quantities.

The native-only and physical-plus-encoding workload blocks account for roughly 50 of the 75 projected wall hours. Their Mac reference query starts from a different D0 contact history, so these are throughput proxies. If those two blocks alone took half or twice the estimated time, active wall time would be roughly 50 or 125 hours. This is a workload sensitivity calculation, not a confidence interval. A persistent A5000 could eliminate some allocation gaps but this pilot did not measure that machine's physical CPU throughput. Running independent simulation workers concurrently would require a change to the original single-worker resource contract.

**Recommendation.** The validated T4 is a credible production option if the user approves a separate metered allocation and reviews the production dispatcher. The notebook implements the development schedule. A same-platform production namespace, its dependency-aware dispatch of the complete frozen manifest and its archive limits still need to be integrated and verified. Keep the Mac and AWS production fences intact pending that decision. [Measured-rate forecast](T4_FORECAST.json) · [Original platform comparisons](../Campaign/Migration/FULL_REMOTE_DECISION.md)
