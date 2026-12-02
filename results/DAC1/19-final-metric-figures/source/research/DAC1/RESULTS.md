# DAC1 measured results

These are bounded source-episode diagnostics, not a complete benchmark reproduction. Oracle25-step hits are not actual closed-loop controller successes.

## Frozen development headroom gate

```json
{
  "fit_gate_passed": false,
  "primary_gate": false,
  "alternate_gate": false,
  "contexts": 8,
  "physical_improvements": 1,
  "predicted_selected_mean_physical": 191.56810518968672,
  "realized_selected_mean_physical": 197.75004433924323,
  "predicted_native_successes": 0,
  "realized_native_successes": 0,
  "claim": "descriptive within-shortlist headroom only; not closed-loop improvement or learnability"
}
```

| Score/repair on common NGC shortlist | Mean physical proxy (px) | Native hits within25 steps /8 |
|---|---:|---:|
| l2_predicted | 192.791 | 0 |
| l2_center | 193.483 | 0 |
| l2_response | 213.810 | 0 |
| l2_realized | 202.246 | 0 |
| ngc_predicted | 191.568 | 0 |
| ngc_center | 195.188 | 0 |
| ngc_response | 193.978 | 0 |
| ngc_realized | 197.750 | 0 |

## All development contexts

| Pair | Predicted selection physical | Realized selection physical | Physical shortlist minimum | Predicted latent regret | Pair sign accuracy | Realized-cost/physical Spearman |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 181.742 | 182.807 | 181.742 | 0.3186 | 0.739 | 0.728 |
| 1 | 183.366 | 183.506 | 183.366 | 0.6084 | 0.849 | 0.743 |
| 2 | 166.708 | 186.918 | 166.708 | 3.5338 | 0.783 | 0.729 |
| 3 | 193.491 | 224.993 | 179.128 | 5.2390 | 0.308 | -0.762 |
| 4 | 227.988 | 222.935 | 222.571 | 1.0905 | 0.767 | 0.868 |
| 5 | 208.786 | 209.816 | 75.907 | 0.4398 | 0.767 | -0.515 |
| 6 | 164.110 | 164.110 | 149.748 | 0.0000 | 0.850 | 0.815 |
| 7 | 206.354 | 206.915 | 205.978 | 0.0366 | 0.858 | 0.794 |

The physical shortlist minimum is an evaluator-only oracle, not a deployable baseline. The L2 rows above rescore the same NGC shortlist; they are not independent L2-CEM controller outcomes. All128 candidate plans remain dependent within their8 source contexts.

```json
{
  "mean_physical_shortlist_min": 170.6436111920893,
  "mean_predicted_latent_regret": 1.4083196520805359,
  "mean_prediction_to_realized_spearman": 0.5944409789316194,
  "mean_pair_sign_accuracy": 0.7401960784313726,
  "mean_predicted_physical_spearman": 0.5797794117647059,
  "mean_realized_physical_spearman": 0.4251353136211291,
  "native_success_candidates": 0,
  "shortlist_candidates": 128,
  "independent_context_units": 8
}
```

No closed-loop prototype outcomes are reported. Consult the gate/resource decision; candidate replay success is not substituted.

All physical metrics are evaluator-only. L2 and NGC searches have different objectives; learned selectors share NGC proposals at a matched context. Initial searches may be reused with identical input hashes and restored RNG state; report actual and standalone logical calls separately.

Raw summary: `results/DAC1/15-negative-headroom-analysis/summary.json`.
