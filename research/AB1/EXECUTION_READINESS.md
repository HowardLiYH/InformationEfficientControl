# AB1 execution readiness — 2026-12-02

**One actual frozen-model planning diagnostic completed on the single TwoRoom fallback.** Original NGC-main Reacher execution remains input-blocked in this phase; CPU infeasibility of Reacher itself has not been established. No training or new algorithm was run.

## Reacher access finding

The pinned NGC repository and checkpoint inventory expose the exact main Reacher checkpoint. The inspected Git tree/Hugging Face model tree contain checkpoint/config files and released aggregate outcomes, but no original 5,000-node latent cache or candidate-level planning traces; the GitHub release list is empty. Original pair files supply episode/step indices, not images/states/statistics. The original archive is 23,750,614,946 bytes, versus approximately 9.57 GB free at initialization. It was not downloaded.

The converted `fracapuano/lewm-reacher@852681f88696cd00b0c8cd6eb3baf5eddfba1a65` card identifies the exact original revision/hash, but explicitly documents JPEG recompression. That establishes provenance, not unchanged encoder inputs or a verified original NGC graph. No graph was synthesized, shrunk or silently replaced. Reconstructing the complete source graph through another mirror was not established within this bounded readiness investigation. This is an access/reconstruction limitation, not evidence that the method fails or requires a GPU mathematically.

## One fallback: official LeWM, same physical-planning question, TwoRoom

The original TwoRoom archive is 3,425,937,909 bytes. A 1 MiB range probe confirms its tar member is a 12,775,849,984-byte HDF5 file, so full extraction also exceeds available disk. Instead, a source-episode-preserving HDF5 mirror permits selective byte-range reads. The lossy JPEG mirror was not used.

| Component | Exact source / verification |
|---|---|
| Frozen original LeWM model | `quentinll/lewm-tworooms@77adaae0bc31deab21c93740d1f8bb947cd0bdec`; 72,290,849 bytes; SHA-256 `566f223624ea4bfb39dbfe6ae731198dd6ea73b7b8919fed6b1ecafca810f7dd`, independently matched to pinned LFS metadata |
| Predictor, planner, simulator | NGC's dependency `galilai-group/stable-worldmodel@4506b1a40c4e9feacdac4150903480afe101639f`; exact code/function provenance in [runtime manifest](../../references/AB1/RUNTIME_MANIFEST.json) |
| Source data mirror | `PeterLiZijia/nfwm@6ea3ba8f4614b9741cea10e7c12b7ea95f691b1a`; original episode IDs retained; no NFWM model used |
| Prospective pair | NGC pair seed 0, offset 25, first pair: source episode 26/start 50/goal 75; local mirror train episode 23, rows2070–2095 |
| Action normalization | All 910,809 finite source action rows across the two disjoint episode partitions; checked against sklearn StandardScaler; no subset-fitted statistics |
| Planner | Original squared-L2 objective, CEM 300 samples ×30 iterations ×30 elites, five blocks of five actions, seed 42; CPU device port only |
| Evaluation | Five prospectively fixed sequences; full 25-step physical replay, including after any intermediate success; simulator state never supplied to planner |

This is a **CPU-port development diagnostic using an official frozen checkpoint and published source settings**, not the full LeWM/NGC benchmark reproduction. The original LeWM cost is a squared latent norm (the implementation named GoalMSE sums its entries); it is not the NGC readout with its graph removed. NGC margins are therefore not measured. The selected source episode lies in the mirror's train partition; no independent held-out claim is made.

## Numerical fidelity and resource checks

All 26 recorded physical states replay exactly. An initially stricter bitwise RGB gate failed: 518 of 3,913,728 channel values differ, each by one uint8 level (MAE0.00013235 on a0–255 scale). The failure and [pre-planning amendment](INPUT_FIDELITY_AMENDMENT.md) are retained. The exact cause of the archived-renderer rounding difference is unresolved. Frozen-encoder source-versus-CPU-render discrepancies at the start/goal are0.00720/0.01230 in latent norm. Thus bitwise original rendering is not claimed.

Checkpoint keys load strictly. Batch-versus-single latent maximum discrepancy is1.69e-5; candidate score discrepancy is6.10e-5. Source sklearn inverse-scaling arithmetic differs from the pilot's algebraic float64 form by at most 4.04e-7 in actions and 7.63e-6 in an intermediate state; all five terminal positions/errors and success classifications are unchanged. Repeated returned-sequence replay is identical.

The unchanged CEM solve consumed **11.504575 CPU seconds / 11.577793 wall seconds**. The complete planning/replay pilot consumed 15.198040 CPU seconds, peaked at 683,507,712 bytes RSS, and ran one numerical thread. All AB1 scientific work, including failed checks, access probes and plotting, consumed **31.347004 / 1,800 CPU seconds**. See [ledger](../../results/AB1/RESOURCE_LEDGER.md). Source/checkpoint/dependency/range cache occupies about253 MiB; review evidence about11 MiB before source copies. Free space remained above the additional 5 GiB operational floor. Host free space varied independently; no historical files were deleted.

Python 3.11.7, Torch 2.12.0, Torchvision 0.27.0, NumPy 1.26.4, Transformers 4.57.6, stable-pretraining0.1.8 and Gymnasium 1.3.0 were used. The published CUDA/Python 3.10/Torch 2.11 environment was not reproduced. All global numerical thread variables and Torch intra/inter-op counts were set to one. No GPU or paid service was used.

## Historical evidence integrity

All303 protected scientific/reference files from the accepted AB0 worktree are unchanged; the only difference among the304 preservation-manifest entries is the administrative `.gitignore` cache exclusion. All seven requested historical pinned trees and54 present/three absent-file checks pass. OptionsA–D and the R3B checkout are unchanged. The legacy preservation helper also compares mutable checkout HEADs: it flags Learning Allocation's clean checkout, now715770a5028d3692b2598f9def7c4a1a89720c8b, whose recorded commit time precedes AB1. Its three frozen evidence trees remain identical. No Learning Allocation write was performed; the drift and the helper's failed overall flag are preserved in [the assessment](../../results/AB1/preservation_assessment.json), not silently cleared.
