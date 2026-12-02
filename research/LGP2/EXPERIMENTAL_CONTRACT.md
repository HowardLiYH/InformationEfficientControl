# LGP2 prospective contract

Frozen before accessing new local outcomes. Accepted base abee4e2d48832188d7cfcc7d414c94e0f1a53d31. One continuous stage5 cycle; no SE/SPO+ tuning or automatic stage6.

## Fixed sample and resource calculation

Three complete cells: pair23/source5229/start26, pair24/source5744/start0, pair25/source5846/start2; planner seed42. These are the next three entries in the pinned offset100/seed0 source list after LGP1. No replacement, omission or optional expansion after outcomes. All three source episodes are excluded from the existing NGC graph. They fall within the published PRISM training recipe's0–16816 range: new local controller evaluations, NOT unseen-prior-training or checkpoint-training holdouts. Actual artifact lacks a membership manifest; no independent generalization claim.

LGP1's largest complete controller CPU was142.879 seconds including physical candidate diagnostics. Nine controllers at that bound cost1285.913 seconds; reserve250 for compatibility/implementation/access and264.087 for variation/final checks. Twelve controllers at the observed bound would already consume1714.551 before those overheads, so select three cells rather than four. The hard serial ledger enforces1800 including imports, failures and audits, one worker/thread,5-GiB free reserve. Each three-arm cell may reserve460 CPU seconds; no outcome-dependent resizing.

## Controllers and unchanged physical task

P0: full NGC-best with default CEM mean0/std1. P1: set initial mean to the released prior mean and retain std1. P2: source PoG initialization with prior scale1, epsilon1e-8 in variances and fused-standard-deviation floor0.05. The prior itself uses softplus(raw)+0.05. Only initialization changes. CEM retains300 samples,30 iterations,top30, unchanged elite mean/std recurrence (including its correction convention), and best across9000 samples plus scored final mean. No clamp is added to subsequent elite standard deviations.

Retain the official frozen LeWM, reconstructed full5000-node NGC, source effective/clipped action transformation, 1-frame initial/3-frame executed-history cost, original rest-start/contact physics,25-action planning/execution blocks, offset100 and200-action maximum. All three methods replan at their own states, with independently initialized seed42 generators. No shared future outcomes or evaluation-source actions guide deployment.

Use only the released PRISM MLP artifact; no retraining or substituted prior. Verify exact world-model state tensors and action normalization before deployment. The prior reads the current and goal images with its own source normalization and CLS/projector path; it does not replace the NGC history evaluator. Keep any measured floating-point normalization difference explicit. Fixed prior output is5×5×2, reshaped to1×5×10. Goal prior features are cached within each controller episode.

This is an attributed adaptation to our NGC/CEM framework, not reproduction of the full published MPPI benchmark, GPU throughput or training protocol. Prior supervision is additional offline demonstration-action information for P1/P2. Report training-goal and overlap limits even when tensor compatibility passes.

## Evaluation and diagnostics

Deploy the retained best NGC candidate from the existing16-plan shortlist; write its index before physical future replays. Every solve scores9001 model sequences for deployment. Evaluate the released prior-mean sequence separately after selection, adding one evaluator-only model score and one physical replay to the16 standard candidates for every arm. P0 prior inference is diagnostic-only. Do not insert this diagnostic plan into deployment except where P1's ordinary initial-mean sample naturally includes it. No oracle or diagnostic outcome changes selection.

Record actual native success/first hit, terminal/minimum native M=max(joint position error/20,wrapped angle/(π/9)), position/orientation error, pusher path length and CPU. Replay complete contact histories and check executed prefixes exactly. Report16-shortlist native-hit availability, best terminal/trajectory margin, selected physical regret, NGC ranking and latent prediction error. Keep prior-only and17-plan augmented diagnostics distinct from deployable16-plan availability. One-step replay/oracle regret is not full-episode control.

Compare generators at identical initial states; later pools are policy dependent. Candidate queries are dependent, not independent experimental replications. Count9001 deployment scores plus1 diagnostic score, prior inference/encoding time, physical replays and original external training information. No statistical uncertainty or coverage certificate follows from the prior standard deviations.

## Checks, decision and stopping

Before new episodes: official prior/checkpoint hashes; exact model tensors; source/independent normalization and Gaussian fusion checks; initial solver mapping and unchanged recurrence; one old-context P0 regression against LGP1. Freeze all deployed sources and new inputs before outcomes. Preserve failed compatibility checks and every result.

After all cells: independent native-state/action/retention/initialization/recurrence checks and source/preservation/resource audit. Report whether mean-only or fusion improves actual decisions, without forcing fusion. If better candidates are available but not selected, distinguish scoring error; absent successes do not alone establish an unavoidable horizon limitation. Assess stage6 only, without new learner, hierarchy, architecture or cases. Commit/push private main and return for scientific review.
