# LGP3 prospective experimental contract

Accepted base381de8ba48ecc0dcbdc4605c5b9aae962523aff9. Exactly three user-selected cases: pair93/source16892/start0; pair94/source17307/start94; pair95/source17347/start97. The pinned original offset100/seed0 pair file is unchanged. Planner seed42. No replacements, optional expansion, outcome-based selection or tuning. Start/goal observations are task inputs; source future actions/outcomes do not enter deployment. Existing graph excludes all three source episodes. Verify access before executing any new evaluation.

## Information and controllers

Reuse the exact official LeWM weights, released PRISM prior, normalization, source simulator and full reconstructed5000-node NGC. P0 uses CEM mean0/std1; P1 uses prior mean/std1; P2 uses source PoG scale1, epsilon1e-8 per input variance and initial std floor0.05. Keep300 samples×30 iterations,top30 refit, mean-first sample, scored final mean, retained best across9001 records, effective clipped actions,1-frame initial/3-frame executed history,25-action horizon/execution blocks, original native criterion and200-action budget. No scoring model or parameter changes.

Pass cloned prior tensors to the solver and retain separate original tensors for diagnostics; assert they remain unchanged after search. This changes ownership only. Before new evaluation, reproduce an existing LGP2 P1 search (all9000 samples/scores, final mean, shortlist, retained index and RNG) exactly to verify deployed semantics. Keep all historical aliased records unchanged. Every new prior diagnostic must match the original head, not the post-search fitted mean.

Published recipe fits prior weights using episodes0–16816, validates on16817–18684, selects the minimum-validation-NLL checkpoint, and fits action normalization on the full action column. Selected cases are outside gradient fitting but inside that validation range; scaler and frozen world-model exposure are additional caveats. No exact released membership manifest is available. Label recipe-disjoint from prior fitting, not independently certified training holdouts. Mirror train/eval partitions do not define this split.

## Measurements and interpretation

Actual native success/first hit; final/minimum M=max(joint pusher/block positional error/20,wrapped T-angle error/(pi/9)); raw position/angle; executed steps/pusher path;16-shortlist best terminal/trajectory margin, native-hit availability, selected physical terminal regret, predicted/realized NGC ranking, latent prediction error and compute. Each solve adds one raw-prior evaluator-only score/replay after the deployment index is fixed. Score9001 deployment sequences plus1 diagnostic; replay17 sequences. Future simulator outcomes never select plans.

Compare generators at common initial contexts; later contexts are policy-dependent. Candidate queries are not independent replications. Availability describes the inspected16 candidates, not all9000 samples or reachability. Terminal25-action regret and anytime native success remain distinct. Retain negative findings. Compare against LGP2 descriptively without pooling training-overlap and recipe-disjoint cases into one success estimate.

## Resources, audit and stopping

One separate1800-scientific-CPU-second ledger counts imports, access, verification, failures, simulations and analysis. One scientific worker and one numerical thread;5-GiB reserve. LGP2 largest full cell434.755410 CPU seconds and largest completed query23.748 seconds motivate at most570 CPU seconds per three-controller cell, under the cumulative guard. This leaves90 seconds if all three consume that reservation; access/old-case check/final arithmetic audits are expected much smaller than their reservations. Reservations may be reduced to the remaining budget, never increase the phase cap. Stop only for a substantive correctness/access/resource blocker, not unfavorable interim outcomes. No further learner or campaign follows from unused CPU.

Freeze code, sources, selected inputs and this contract before local new outcomes. Independently audit CEM recurrence/RNG, head/init arithmetic, action conversion, native states, selection and executed prefixes. Preserve all accepted-base blobs outside current navigation indices. Complete all three matched cells continuously; update README/checklist/literature/decision log; commit and push private main and return for scientific review. Stage6 remains unauthorized.
