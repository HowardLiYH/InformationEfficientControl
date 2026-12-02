# AB3 Entry Gate — Baseline Consolidation and Contribution Selection

Accepted AB2 commit: `1dd9e59664db93586153c7fdf75446b89b2eca34`

Continue directly on main in the private InformationEfficientControl repository. Commit and push authorized work without requiring pre-push inspection. Preserve every previous scientific snapshot and result.

## Principal objective

Maintain our research direction of control-relevant decision reliability in latent world models.

AB2 identified action-interface mismatch, discarded successful sampled sequences, residual prediction errors and latent-cost ranking reversals.

Resolve the established engineering and optimization issues before selecting our own methodological contribution.

## 1. Consolidate the existing planner baselines

Implement an attributed best-candidate-preserving return rule using the existing CEM search records.

Compare:

- B1 with its original fitted-mean return.
- B1 with best-candidate preservation.
- B2 with its original fitted-mean return.
- B2 with best-candidate preservation.

Include the returned mean in the predicted-cost comparison when appropriate. Use no simulator outcome or privileged physical state for selecting deployed actions.

Do not represent clipping, bounded sampling or best-candidate retention as novel.

Preserve the frozen model, action transformation, observation interface, task, planning horizon and CEM budget. Account for all additional scoring calls.

## 2. Execute actual closed-loop comparisons

Run the best-retention configurations on the existing ten matched pair/seed cells.

Reuse the existing B1/B2 episode records as pinned references after checking comparability.

Do not substitute successful post-hoc candidate replays for actual closed-loop controller outcomes. Replanning changes future visited states.

Measure success, physical goal error, steps to success, prediction error, optimization residual and computational cost.

If resources permit, prospectively select additional outcome-independent cases before executing them. Do not describe source-distribution cases as certified checkpoint-training holdouts.

## 3. Account for NGC

Investigate whether the published TwoRoom NGC graph can be faithfully reconstructed with the official frozen checkpoint, source-defined graph construction and legitimate selective dataset access.

If reconstructing a new graph from verified source observations rather than recovering the authors' exact graph, label that distinction explicitly.

Account separately for NGC's observation-history and action-handling conventions. Do not attribute every difference to its cost readout.

If feasible within the resource contract, execute a bounded matched NGC comparison. Otherwise document the access or compute blocker and preserve the strong published NGC evidence.

Do not launch another broad benchmark search.

## 4. Identify the residual research problem

After baseline consolidation, determine whether meaningful failures remain due to:

- Latent dynamics prediction.
- Physical-cost miscalibration or ranking reversals.
- Uncertainty in planning queries.
- Representation ambiguity.

Use our existing mathematical framework to separate these mechanisms.

Assess whether established methods can explain or resolve the remaining limitation.

Do not assume that improving the latent representation is necessary.

## 5. Formulate our contribution

Produce one concrete contribution proposal supported by the resulting evidence.

Specify the exact problem, proposed mathematical or methodological mechanism, closest existing solutions, expected improvement, evaluation contract and falsification criterion.

Maintain continuous targeted mathematical and contemporary-literature verification.

If the existing methods resolve the tested problem, report that conclusion and identify the specific remaining evidence requirement rather than inventing a new algorithm.

Do not automatically launch another foundational study or speculative research branch.

## Resources and deliverables

Maximum additional scientific CPU: 1,800 seconds. One scientific worker and one numerical thread. Maintain the existing storage reserve. No paid services, GPU requirements or new learner training.

Produce the complete matched-baseline results, residual failure attribution, provenance records and one scientifically justified contribution proposal.

Update the README, architecture diagram, progress checklist and AB0–AB5 roadmap.

Commit and push directly to main. Return the completed evidence for scientific review before implementing an original research method.
