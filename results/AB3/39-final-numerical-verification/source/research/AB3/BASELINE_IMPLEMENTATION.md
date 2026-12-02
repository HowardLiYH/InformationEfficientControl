# Established baseline implementation and information contract

The implementation changes the deployed return from a CEM solve, not its sampled search. It uses the unchanged AB2 runtime and checkpoint. [Pinneri et al.](https://proceedings.mlr.press/v155/pinneri21a/pinneri21a.pdf), §3.3 and Appendix E.3, already distinguish best-sequence execution from mean execution and retain the mean as an option. This is an attributed adaptation of that established idea, not full iCEM or an original optimizer.

## What the controller sees and selects

At each replan the controller receives the current RGB image and the fixed source RGB goal. It receives no physical position, simulator result or diagnostic calibration. The frozen encoder and predictor are in evaluation mode, with gradients disabled. Internal autoregression retains the published model's context; no extra executed history is supplied to the one-frame controller.

A proposed normalized action array has shape 5 × 10: five consecutive predictor blocks, each packing five distinct two-dimensional physical actions. For the fixed source normalizer T, both consolidated arms score the input T(clip(T⁻¹(u), −1, 1)). The simulator executes clip(T⁻¹(u), −1, 1). The exact float32 conversion order is inherited from AB2. This is not an increased action budget or an extra observation channel.

B1 retains the original Torch Gaussian CEM, forced mean candidate, elite mean and unbiased standard deviation update. B2 retains the attributed PETS truncated-normal recurrence, feasible normalized bounds, constrained variance and alpha=.25 update. Each uses 300 samples, 30 iterations and 30 elites. Dedicated planner RNGs reset per method/episode and continue across replans; no warm-start tail exists when the horizon and receding horizon both span 25 physical steps.

Let S contain the 9,000 evaluated sequences and m be the final fitted mean. The mean-return arm deploys m. The best-retention arm deploys a minimizer of the recorded model score over S ∪ {m}. Exact ties prefer m, then the earliest iteration/candidate. Selection reads only action/cost records. It does not inspect diagnostic trajectories. A separate selected-sequence query audits its terminal latent and numerical score without changing the winner.

Every deployed plan is executed in a fresh physical controller episode, stopping at first success or after 50 steps. A second solve uses that controller's actual reached image, not an AB2 replay state. The retained mean references on the old ten cells remain pinned at AB2; all 20 regenerated initial searches are checked against their complete AB2 samples, scores and mean actions. Optional new cases execute all four arms afresh.

## Additional queries and evidence

| Operation per solve | Sequence-level predictor evaluations | Purpose |
|---|---:|---|
| Unchanged CEM search | 9,000 | Adaptive candidate ranking |
| Final mean query | 1 | Include the fitted mean; already present in AB2 |
| Selected-plan audit, best arms | 1 | Retain prediction and numerical comparison; cannot revise selection |
| Evaluator-only raw/effective prediction for five sequences | 10 | Compare predicted and realized latents |
| Physical replay of those same five sequences | 5 simulator trajectories | First three sampled sequences, fitted mean and deployed plan |

Model encoding of actual replay images and the goal is additional to predictor rollout calls and is charged in the same CPU ledger. NGC additionally scores saved predicted/actual latents through its objective; these are objective evaluations, not extra dynamics rollouts. Graph encoding, access pilots, interrupted attempts and graph construction are separately charged. Search records are queries, not independent experimental replications.

Each full episode saves actually executed actions, states and RGB frames. Diagnostic replay always runs its full 25-step horizon, even if it crosses the success region earlier. Its prefix must equal the deployed trace exactly. Terminal-distance diagnostics, any-step replay success, and full closed-loop episode success are different measurements. No successful counterfactual replay is substituted for a controller outcome.

## NGC comparison and limits

The controlled NGC arm replaces only the terminal objective in B1-best. The source `NGCCost` is imported unchanged; graph nodes, shortest paths, anchor count and neighbor rule come from the fixed author recipe. The [NGC contract](NGC_COMPARISON_CONTRACT.md) distinguishes this one-frame/action-consistent/best-return controller from the published main three-frame-history/fitted-mean protocol. A new CPU graph reconstruction is not the recovered authors' graph.

The finite-pool return has zero **recorded-score** optimization residual by definition. This says nothing about unsampled action sequences, physical performance, prediction uncertainty or representation sufficiency. Re-query rounding and NGC branch changes are recorded separately. No source-distribution case is certified independent of checkpoint training, and no linear-control theorem is transferred to the nonlinear latent model.
