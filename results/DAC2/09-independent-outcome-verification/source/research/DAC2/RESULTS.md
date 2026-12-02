# DAC2 measured outcomes

Primary endpoint: actual native success by200 actions. M=max(position/20,wrapped angle/(π/9)); native success iff M<1. Terminal/minimum M differ. Two source episodes, one seed; no population significance or checkpoint-holdout claim.

## Actual closed-loop episodes

| Pair | Method | Success | First hit | Steps | Terminal M | Minimum M | Position px | Angle rad | CPU s |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 17 | NGC-best | 0 | None | 200 | 8.071 | 4.034 | 161.411 | 0.281 | 127.796 |
| 17 | pointwise | 0 | None | 200 | 7.514 | 3.496 | 150.275 | 0.282 | 125.696 |
| 17 | pointwise-upper | 0 | None | 200 | 7.277 | 3.783 | 145.531 | 0.281 | 126.542 |
| 17 | relative-regret | 0 | None | 200 | 2.443 | 2.418 | 48.852 | 0.281 | 128.902 |
| 18 | NGC-best | 0 | None | 200 | 7.206 | 4.674 | 144.129 | 1.904 | 113.818 |
| 18 | pointwise | 0 | None | 200 | 5.602 | 4.685 | 98.703 | 1.956 | 121.392 |
| 18 | pointwise-upper | 0 | None | 200 | 5.695 | 4.685 | 113.909 | 1.980 | 132.122 |
| 18 | relative-regret | 0 | None | 200 | 6.244 | 4.685 | 124.876 | 1.837 | 125.794 |
| 17 | L2-best | 0 | None | 200 | 7.325 | 3.773 | 146.510 | 0.281 | 116.538 |
| 18 | L2-best | 0 | None | 200 | 5.388 | 4.804 | 85.273 | 1.881 | 106.926 |

Initial NGC searches were shared with exact input/RNG checks; displayed controller CPU excludes that shared search. Scientific resource accounting includes it once. Standalone logical/model-scoring counts and actual new calls are in each episode record. L2, if present, uses its own proposal objective.

## Coverage and prediction diagnostics on unique visited NGC pools

| Source pair | Unique pools | Point coverage | Relative coverage | Raw/point RMSE | Raw/relative pair RMSE | Mean pair radius |
|---:|---:|---:|---:|---:|---:|---:|
| 17 | 29 | 29/29 | 29/29 | 0.812/37.250 | 1.175/3.199 | 58.804 |
| 18 | 26 | 24/26 | 26/26 | 13.139/20.087 | 13.817/13.464 | 69.292 |

These are empirical descriptive fractions, not certified90% closed-loop coverage. Deduplication avoids counting identical initial pools four times, but does not make later pools independent. Calibration used9 contexts only.

## Matched counterfactual choices on common pools

| Pair | Selector | Pools | Changes from NGC | Query hits | Mean terminal M | Mean latent regret | Mean sign accuracy | Mean elite regret |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 17 | NGC-best | 29 | 0 | 0 | 7.047 | 0.142 | 0.592 | 0.188 |
| 17 | pointwise | 29 | 28 | 0 | 7.297 | 1.157 | 0.536 | 0.230 |
| 17 | pointwise-upper | 29 | 29 | 0 | 6.982 | 0.176 | 0.536 | 0.196 |
| 17 | relative-regret | 29 | 29 | 0 | 5.775 | 0.828 | 0.623 | 0.150 |
| 18 | NGC-best | 26 | 0 | 0 | 5.737 | 2.922 | 0.685 | 0.099 |
| 18 | pointwise | 26 | 23 | 0 | 5.757 | 2.666 | 0.654 | 0.110 |
| 18 | pointwise-upper | 26 | 25 | 0 | 5.646 | 1.231 | 0.654 | 0.095 |
| 18 | relative-regret | 26 | 22 | 0 | 5.821 | 3.419 | 0.634 | 0.126 |

Query hits mean a25-step replay encounters native success. They are not actual full-episode controller successes. Counterfactual choices and all oracles are evaluator-only. The pool distribution is the union of the actual controllers’ visited contexts; no causal population effect is estimated.

Raw summary: `results/DAC2/08-matched-outcome-analysis/summary.json`. Full per-query oracles, bounds, coverage, candidate arrays and physical traces remain in the raw evidence.
