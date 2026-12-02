# DAC3 measured outcomes

Native success by200 actions is primary. M=max(p/20,a/(π/9)); terminal/minimum M and candidate/episode outcomes remain distinct. Two source episodes, one planner seed; queries are dependent.

## Actual closed-loop controllers

| Pair | Method | Success | First hit | Steps | Terminal M | Minimum M | Position px | Angle rad | CPU s |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 19 | NGC-best | 0 | None | 200 | 6.697 | 6.193 | 54.118 | 2.338 | 127.129 |
| 19 | pointwise-native | 0 | None | 200 | 10.864 | 7.742 | 217.273 | 1.690 | 129.993 |
| 19 | relative-native | 0 | None | 200 | 8.403 | 6.255 | 121.484 | 2.933 | 126.625 |
| 19 | relative-regret-native | 0 | None | 200 | 8.773 | 6.255 | 140.079 | 3.062 | 127.103 |
| 20 | NGC-best | 0 | None | 200 | 12.077 | 8.703 | 241.550 | 1.605 | 128.135 |
| 20 | pointwise-native | 0 | None | 200 | 11.144 | 8.776 | 222.882 | 1.822 | 130.883 |
| 20 | relative-native | 0 | None | 200 | 27.094 | 8.776 | 541.871 | 1.853 | 127.720 |
| 20 | relative-regret-native | 0 | None | 200 | 24.143 | 8.776 | 482.866 | 1.830 | 128.879 |

The episode clocks include diagnostic replay/recording and exclude the shared initial search. The ledger charges initial searches once and includes model imports; standalone logical/new scoring counts remain in every episode.

## Matched physical decisions on distinct common pools

| Pair | Method | Pools | Mean physical regret | Mean terminal M | Mean-score sign accuracy | Decision-score sign accuracy | Elite mean regret | Query hits |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 19 | NGC-best | 28 | 0.623 | 8.138 | 0.602 | 0.602 | 0.207 | 0 |
| 19 | pointwise-native | 28 | 1.087 | 8.603 | 0.496 | 0.496 | 0.279 | 0 |
| 19 | relative-native | 28 | 1.011 | 8.527 | 0.458 | 0.458 | 0.365 | 0 |
| 19 | relative-regret-native | 28 | 0.828 | 8.343 | 0.458 | 0.460 | 0.338 | 0 |
| 20 | NGC-best | 27 | 0.798 | 11.387 | 0.715 | 0.715 | 0.138 | 0 |
| 20 | pointwise-native | 27 | 1.396 | 11.985 | 0.605 | 0.605 | 0.222 | 0 |
| 20 | relative-native | 27 | 4.573 | 15.162 | 0.348 | 0.348 | 0.560 | 0 |
| 20 | relative-regret-native | 27 | 3.885 | 14.474 | 0.348 | 0.367 | 0.537 | 0 |

Physical candidate regret is terminal M minus the minimum terminal M in that exact shortlist. Elite-mean regret is normalized by its native cost range. Query hits concern25-step candidate traces, not independently deployed episodes. NGC is compared by rank and physical outcomes, never by unscaled NGC-versus-M RMSE.

## Empirical coverage and sharpness

| Pair | Pools | Point coverage | Pair coverage | Point M RMSE | Relative difference RMSE | Mean radius | Mean physical cost span |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 19 | 28 | 28/28 | 26/28 | 3.285 | 1.663 | 6.716 | 2.588 |
| 20 | 27 | 26/27 | 18/27 | 10.784 | 3.515 | 6.289 | 5.636 |

These are descriptive pool fractions; whole-episode and selected-row indicators are separately preserved in summary.json. No certified90% closed-loop coverage. Full native trajectories, latent errors, physical proxy/path diagnostics, bounds, oracles and source indices remain in raw records.

Full summary: `results/DAC3/07-matched-native-analysis/summary.json`.
