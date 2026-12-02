# LGP3 actual matched outcomes

All prospectively fixed P0/P1/P2 cells. Lower native M is better; success requires M<1 at an executed step.

| Pair | Controller | Success | First hit | Steps | Terminal M | Minimum M | Position error | Angle error | Pusher path | CPU s |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 93 | P0 | 0 | None | 200 | 4.901 | 2.171 | 98.017 | 0.558 | 2463.3 | 144.23 |
| 93 | P1 | 0 | None | 200 | 5.379 | 2.452 | 107.574 | 1.279 | 2549.6 | 147.56 |
| 93 | P2 | 0 | None | 200 | 2.511 | 1.621 | 50.211 | 0.373 | 1243.8 | 147.55 |
| 94 | P0 | 1 | 135 | 135 | 0.930 | 0.930 | 18.608 | 0.228 | 1954.7 | 111.08 |
| 94 | P1 | 1 | 25 | 25 | 0.427 | 0.427 | 8.548 | 0.028 | 430.1 | 18.00 |
| 94 | P2 | 0 | None | 200 | 7.825 | 2.758 | 156.508 | 0.074 | 3376.5 | 149.99 |
| 95 | P0 | 1 | 24 | 24 | 0.967 | 0.967 | 19.348 | 0.065 | 290.9 | 14.64 |
| 95 | P1 | 1 | 47 | 47 | 0.983 | 0.983 | 19.658 | 0.134 | 476.4 | 32.54 |
| 95 | P2 | 1 | 49 | 49 | 0.874 | 0.874 | 17.488 | 0.224 | 376.9 | 34.03 |

CPU includes evaluator diagnostics. P0 prior inference is diagnostic-only; deployable model-scoring budgets are matched per solve. No optimal-path efficiency claim.

## Common initial contexts

| Pair | Controller | Best available terminal M | Best trajectory M | Native-hit candidates | Selected terminal M | Prior-mean terminal M | Prior-mean trajectory M |
|---:|---|---:|---:|---:|---:|---:|---:|
| 93 | P0 | 1.960 | 1.346 | 0 | 2.817 | 6.362 | 5.730 |
| 93 | P1 | 2.272 | 2.222 | 0 | 2.629 | 6.362 | 5.730 |
| 93 | P2 | 1.626 | 1.611 | 0 | 1.626 | 6.362 | 5.730 |
| 94 | P0 | 2.393 | 2.393 | 0 | 2.458 | 11.378 | 11.378 |
| 94 | P1 | 0.322 | 0.322 | 8 | 0.427 | 11.378 | 11.378 |
| 94 | P2 | 4.188 | 4.188 | 0 | 4.188 | 11.378 | 11.378 |
| 95 | P0 | 0.719 | 0.719 | 9 | 0.812 | 6.756 | 6.756 |
| 95 | P1 | 0.858 | 0.858 | 3 | 1.147 | 6.756 | 6.756 |
| 95 | P2 | 1.066 | 1.066 | 0 | 1.194 | 6.756 | 6.756 |

Available candidates refer to the16-plan shortlist. The prior mean is an additional evaluator-only replay; it does not extend the deployed selection set. Later states differ between controllers.

## Later own-policy diagnostics

| Pair | Controller | Queries | Mean selected regret | Mean realized-NGC oracle regret | Shortlists with native hits | Prior-mean hit queries | Unselected available hits |
|---:|---|---:|---:|---:|---:|---:|---:|
| 93 | P0 | 8 | 0.720 | 0.583 | 0 | 0 | 0 |
| 93 | P1 | 8 | 0.143 | 0.357 | 0 | 0 | 0 |
| 93 | P2 | 8 | 0.223 | 0.348 | 0 | 0 | 0 |
| 94 | P0 | 6 | 1.179 | 0.607 | 2 | 2 | 1 |
| 94 | P1 | 1 | 0.105 | 0.000 | 1 | 0 | 0 |
| 94 | P2 | 8 | 2.175 | 1.645 | 0 | 0 | 0 |
| 95 | P0 | 1 | 0.093 | 0.000 | 1 | 0 | 0 |
| 95 | P1 | 2 | 0.151 | 0.156 | 2 | 1 | 1 |
| 95 | P2 | 2 | 0.080 | 0.009 | 1 | 1 | 0 |

These averages include the initial query and all later policy-dependent queries. They are descriptive, not matched-state causal comparisons. Realized-NGC selection is evaluator-only, with first-index tie handling; it is not an executed controller. Queries/candidates are dependent.
Full evidence: `results/LGP3/06-matched-analysis/summary.json` and `queries.json`.
