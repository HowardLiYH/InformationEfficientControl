# Fitting and calibration, before evaluation

Six source episodes/twelve paired rows fit five standardized allocation features. Two separate episodes/four rows choose the abstention threshold. No evaluation outcomes accessed.

| Ridge lambda | Leave-one-episode-out MSE |
|---:|---:|
| 1.0 | 1.444239503 |
| 10.0 | 1.162820974 |
| 100.0 | 1.139621757 |

| Threshold multiple of development target RMS | Calibration mean terminal margin |
|---:|---:|
| 0.0 | 9.576383226 |
| 0.25 | 9.576383226 |
| 0.5 | 10.717144981 |
| 1.0 | 10.717144981 |

Selected lambda=100.0, threshold=0.243754935. Strong shrinkage leaves a nearly constant preference for further unguided search(intercept-0.286352); this is not evidence of a successful contextual signal. Preserve it unchanged and complete all prospective comparisons. Calibration is threshold validation, not certified uncertainty coverage.

Artifact: `results/LGP5/05-grouped-allocation-fit/allocator.json`; exact hashes in ALLOCATOR_FREEZE.json.
