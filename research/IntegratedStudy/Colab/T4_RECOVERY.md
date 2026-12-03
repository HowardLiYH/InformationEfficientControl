# T4 benchmark and deliberate cold recovery

**Recovery passed.** The initial T4 wrote query 0 at action 25 to private main and released ownership. Colab ended that VM. A different VM with the same T4 model, driver, numerical libraries and CPU signature verified the manifest, restored simulator contacts and continued from query 1. It completed the 200-action U/442 episode. In an independent file-by-file check against a fresh trajectory, all 143 numerical arrays matched in shape, dtype and bytes, including 72,008 scores, planner RNG, retained plans, physical states, observations and executed actions. The first query's published files retained their original hashes. This establishes same-signature recovery on the fixed D0 case. [Cold checkpoint](https://github.com/HowardLiYH/InformationEfficientControl/commit/ec5f0678d1c878bd59a76d9760ae2dbb0fc0d15e) · [Audit](T4_RECOVERY_AUDIT.json)

## Measured development results

| Fixed D0 workload | T4 wall seconds | Worker and child CPU seconds | Timed CUDA stream seconds |
|---|---:|---:|---:|
| Fresh U, 8 queries | 45.76 | 27.75 | 18.21 |
| G, 8 queries | 45.93 | 27.83 | 18.38 |
| H50, one 9,001-score query | 7.17 | 5.12 | 4.28 |
| H75, one 9,001-score query | 9.37 | 7.32 | 6.52 |
| U continuation after fixed prefix, 7 queries | 41.08 | 25.15 | 16.40 |

The warm wall timings include the running worker's checkpointing between measurements. They exclude fresh runtime setup, availability waits and part of the terminal push. Setup on the two successful launches took 26.84 and 31.70 seconds before the benchmark subprocess started. Archived Mac timings for U/G were 205.64/202.19 wall seconds including worker setup. The EC2 U episode used 242.89 CPU seconds. These accounting intervals differ. D0 U and G both ran the full 200 actions without a native hit. These are development timing and recovery cases, with no population-level efficacy inference.

The Colab host used Python 3.13, NumPy 2.4.6 and a Tesla T4 with 15,360 MiB. Initial setup failed while creating the virtual environment. A subsequent check passed fixed latent/cost regressions and then detected an archived physical velocity discrepancy of 0.000023865. Relative-action scaling produces a float32 displacement, and NumPy 2 changed its scalar addition to Pymunk's double position. The adapter restores the original promotion after scaling. The original tolerances were retained. All 200 replayed physical states then had zero error, the native flags matched, and the historical five-step observation frames passed exact comparison. Across eight archived plans the largest absolute cost and latent-coordinate discrepancies were 0.000015259 and 0.000005484.

## Metering and remaining work

The account's Resources panel identified a **Colab Pro** subscription and an active T4 rate of approximately **1.32 compute units per hour**. Accelerator type alone was insufficient evidence of free-tier service. The runtime was disconnected and deleted as soon as metering was identified. Manage sessions showed **zero active sessions**, and Resources showed **zero units/hour** and a displayed balance of 869.02 units. An opening balance was not captured, so exact unit consumption is unknown. No purchase was made. Any further use of an existing balance requires the user's authorization.

Seven of nine jobs finished. FN, the native-physics controller, is recoverable from iteration 20 of 30, with 6,000 of 9,001 scores already durable. FE, which combines physical replay and encoded-outcome scoring, has yet to start. All 175 journal and result files verified. The ledger includes 1,188.235 development CPU seconds, including two conservative 450-second charges for stopped attempts. The cumulative scientific ledger stands at 10.3188 CPU hours, including the original 99 production jobs. Production was untouched.

**Decision.** Keep production paused. The learned-model path is substantially faster on this device and cold recovery works, but the physical-controller costs carry enough weight in the full schedule that a whole-campaign GPU forecast from the completed jobs alone would be misleading. Resume the same FN journal and FE schedule only under verified free access or an explicit compute-unit allowance. Retain the historical frozen cohort and platform labels. [Reproducible audit](audit_results.py) · [Development ledger](../../../results/ColabDevelopment/state.json)

The user subsequently authorized up to 0.5 additional existing units for FN and FE. Two delayed Git receipts from the stopped VM advanced the recoverable FN depth from 10 to 20 iterations before the next claim.
