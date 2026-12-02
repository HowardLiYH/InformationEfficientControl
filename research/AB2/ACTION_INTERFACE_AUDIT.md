# AB2 action-interface audit

The principal issue is a coordinate mismatch between the actions scored by the original planner and the actions applied by the simulator. B1 corrects that interface while preserving the original proposal/update mechanism. B2 also changes the proposal distribution using established PETS bounded CEM. Neither intervention establishes a new algorithm or guarantees improved control.

## Source chain and conventions

| Stage | Inspected source | Actual convention |
|---|---|---|
| Original training data | `references/AB2/lewm/utils.py`, `train.py`; dataset readers | Raw two-coordinate action at each physical step; remove NaN rows for statistics. Training uses torch mean/std, with default unbiased std; normalize before contiguous five-action packing. NaNs at boundaries become0 during training. |
| Original evaluation normalization | `references/AB2/lewm/eval.py` | sklearn StandardScaler fitted to complete available source action column, excluding NaN rows. Population std; not fitted to these five pairs. |
| Block construction | pinned dataset `__getitem__`, HDF5 `_load_slice`; original policy | Twenty-five distinct actions `(25,2)` pack as `(5,10)`. “action_block5” does not mean repeating one 2D action five times. |
| CEM proposals | AB1 pinned `planning/solver/cem.py` | Unbounded Gaussian in normalized coordinates; mean0/std1 initially; first candidate is mean. `batch_var` is actually a standard deviation, updated with unbiased torch.std. |
| CEM return | same source | Final elite mean, with no check that its own score is best. The source output field `costs` is mean elite cost, not returned-plan cost; AB2 reevaluates the returned plan. |
| Actuator interface | `policy.py:WorldModelPolicy.get_action`; `two_room/env.py:step` | Unpack, sklearn inverse-transform in float32, simulator casts to float32 and clips each coordinate to[-1, 1]. Speed5 scales the applied displacement, followed by collisions. |
| Actual observations | frozen TwoRoom renderer | RGB only enters planning; positions, collision outcomes and physical goal distances remain evaluator-side. |
| Replanning | `PlanConfig`, original LeWM evaluation YAML | Horizon5/receding5/action_block5, 50-step episode budget. Original history_len defaults1. Each replan receives the current image only; no executed action history is supplied. No warm-start tail is available. |
| Predictor internal context | frozen `LeWM.rollout` | Autoregressive predicted frames, with up to 3 frame/action blocks. This is distinct from a history of real executed observations. |
| NGC history, not executed | `references/AB2/ngc/evaluation/history.py` | Up to 3 real frames and standardized **clipped executed** action blocks; history is prepended to future proposals. Importing this into B0 would change the accepted baseline. |

Original LeWM source pin: `lucas-maes/le-wm@8edfeb336732b5f3ce7b8b210d0ba370a09e2cac`. Executed simulator/model/planner runtime: `galilai-group/stable-worldmodel@4506b1a40c4e9feacdac4150903480afe101639f`, inherited unchanged from AB1. The more recent runtime's separate training script/scaler is inspected infrastructure, **not evidence of how the released checkpoint was trained**. The original training uses a slightly different std convention from evaluation; AB2 preserves evaluation units for every method, with its difference quantified separately in the cached-column audit. Exact checkpoint training statistics and membership are not bundled, so source reconstruction is not an exact training-log reproduction.

## Normalized feasible interval

Let the physical action be `a in R²`, its normalized model coordinate `u in R²`, and fixed vectors `mu,sigma in R²`, with positive sigma. Source evaluation defines

\[
T(a)_j=(a_j-\mu_j)/\sigma_j,\qquad T^{-1}(u)_j=\sigma_j u_j+\mu_j.
\]

The physical constraint is `-1<=a_j<=1`. Subtracting mu and dividing by positive sigma preserves both inequalities, giving

\[
\ell_j={-1-\mu_j\over\sigma_j}\le u_j\le
h_j={1-\mu_j\over\sigma_j}.
\]

With the complete source action statistics already verified in AB1:

| Coordinate | mean | population std | normalized lower | normalized upper |
|---|---:|---:|---:|---:|
| x |0.0030934159554243212|0.8675473574286615|-1.1562405295412461|1.1491091241397176|
| y |-0.05298253984909538|0.8686383074953468|-1.0902322082496663|1.2122220845696885|

The effective model query is

\[
u_{\mathrm{eff}}=T\big(\operatorname{clip}_{[-1,1]^2}(T^{-1}(u))\big).
\]

In real arithmetic this equals coordinatewise `clip(u,ell,h)`: below ell the physical command clips to-1, inside the interval it is unchanged, and above h it clips to+1. This is elementary affine-coordinate handling, not a novel clipping lemma. B1 explicitly performs all three source-compatible operations, preserving their float32 rounding rather than substituting a mathematically equivalent different floating-point expression.

## Numerical verification and limitations

`results/AB2/02-interface-and-input-gates/checks.json` records bitwise equality between sklearn conversion and an independently arranged Torch implementation that casts after each float32 source operation. The action-block round trip passes. At the lower x endpoint, finite conversion can produce `-1.0000001192092896`; this is a numerical overshoot, not a large out-of-range proposal. Report strict counts and counts exceeding1e-6 separately. The raw NPZ field named `count_above_1e6_tolerance` implements **1e-6**, as the saved code shows; its spelling is retained in immutable raw records. The final analysis uses an unambiguous `sampled_saturation_above_tolerance` field.

Preserve AB1's earlier `clipped_action_entries` field and correction: comparing a float64 command with a float32 applied action counts rounding changes. `strictly_outside_action_bounds` is the meaningful strict saturation count there; AB2 never rewrites the old evidence. AB2 uses exact source evaluation inversion before testing bounds.

All five 26-frame recorded trajectories replay with zero state error. Maximum source/render difference is 1 uint8 level, under the preexisting AB1 CPU-port gate; mean absolute image errors range about0.0000524–0.0001324. Source/render endpoint latent differences remain measured rather than asserted zero. Pair 0 input NPZ is byte-identical to AB1. B0 pair 0/seed 42 reproduces all 9,000 original candidate actions and scores bitwise before its new, authorized second replan. This establishes conformance of the accepted initial solve, not exact equivalence to the original authors' GPU execution.

The independent PETS fixture extracts and executes the original NumPy `obtain_solution` function from its pinned source without importing TensorFlow. At the same quadratic costs, all 30 populations and final mean agree bitwise with the adaptation; sampled values satisfy the derived bounds. Source epsilon early stopping is disabled solely to match the required30 iterations. The original optimizer uses a population variance and alpha0.25 smoothing; those differences from B0/B1 are retained and reported. No source baseline is weakened to favor a new method.

## Overlap and NGC access

Five source episodes have distinct physical goals; all reside in the later mirror's `train` split. That split is not the official model's training assignment. The original source splits overlapping training clips, not disjoint episodes, so these cases must be labeled development/prospective source-distribution diagnostics, not independent model-training holdouts.

NGC remains an unexecuted comparator. Its source supplies a graph-building recipe and the paper reports results with the official checkpoint, but an already encoded graph/node artifact with verified provenance for our checkpoint and pair exclusions was not established. Reusing a graph from a different encoder would be invalid. The available graph-builder explicitly encodes nodes with CUDA; porting/reconstructing it and verifying exclusions is additional work, not an observed AB2 result. This access limitation does not imply that NGC fails or is intrinsically CPU-infeasible. Its strong published TwoRoom results remain relevant disconfirming prior evidence for a new readout/representation contribution.

## Complete recorded-action convention check

The offline cached-column audit (`results/AB2/14-training-action-conventions/training-action-audit.json`) verifies910,809 finite rows, each within the physical box. Original LeWM training torch std is[0.8675478101, 0.8686388135], versus evaluation population std approximately[0.8675473574, 0.8686383075]. Maximum normalized difference on recorded actions is 8.34465027e-7. This small source-convention discrepancy was measured without changing any baseline. The exact checkpoint run/split remains unverified.
