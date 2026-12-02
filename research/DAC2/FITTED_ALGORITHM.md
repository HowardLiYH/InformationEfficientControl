# Fitted DAC2 algorithm

The code and target are unchanged from accepted DAC1. These coefficients were frozen before evaluation at commit 5cc929e733dbea9beb0d666dd0afe060158ad64d. World-model parameters were never fitted.

Pointwise intercept: `8.38017283659`. Pointwise q: `45.7553375028`. Relative q: `43.9385740998`.

| Feature | Development mean | Development scale | Point coefficient | Relative coefficient |
|---|---:|---:|---:|---:|
| predicted NGC | 49.8271165 | 27.1354508 | -13.2741968 | -9.63678291 |
| predicted squared L2 | 301.079237 | 132.450235 | 24.0282643 | 6.38690609 |
| initial-to-predicted latent distance | 11.5478128 | 6.19679273 | 14.2436539 | 3.96146446 |
| action mean x | -0.0836256501 | 0.114537793 | -1.40674163 | -1.84357313 |
| action mean y | 0.0647975338 | 0.104727923 | -0.827741244 | -1.24368171 |
| action std x | 0.199250797 | 0.0728892471 | 4.303087 | 0.992034974 |
| action std y | 0.225424738 | 0.0972645798 | 0.296365309 | -0.940860645 |
| action min x | -0.527192006 | 0.240025781 | 2.39357222 | 0.267400841 |
| action min y | -0.489396978 | 0.323038922 | -3.24454783 | 0.350841549 |
| action max x | 0.307484669 | 0.258069604 | 1.99235375 | -1.34804626 |
| action max y | 0.489295001 | 0.225929449 | -8.30307545 | 0.279219812 |
| proposal saturation fraction | 0.00640625 | 0.011972258 | -2.27797392 | 0.539136122 |
| fixed projection 00 | -0.642467918 | 2.81964545 | -1.29367645 | -2.45659199 |
| fixed projection 01 | -1.49496249 | 3.99464538 | 8.98319052 | -3.08251243 |
| fixed projection 02 | -0.137581825 | 3.66077252 | -3.05300253 | -4.45918267 |
| fixed projection 03 | -1.8397144 | 5.23480009 | 1.43324308 | 5.92867898 |
| fixed projection 04 | -1.68745688 | 5.32367361 | 2.16563521 | -0.55295155 |
| fixed projection 05 | 2.00482827 | 5.03291603 | 0.0593609692 | 1.06986331 |
| fixed projection 06 | 0.934261408 | 3.60610954 | -7.52318527 | -1.38497105 |
| fixed projection 07 | 0.0269115487 | 3.61441747 | 5.29009265 | -5.12507456 |
| fixed projection 08 | -0.222398635 | 3.27091055 | 0.96085958 | 3.06673999 |
| fixed projection 09 | -1.15022339 | 6.19138088 | -8.28934886 | 4.68034536 |
| fixed projection 10 | -1.3368045 | 5.81346376 | 7.06502091 | -3.40583009 |
| fixed projection 11 | -1.64883687 | 3.18310856 | -2.87949541 | -2.35007174 |
| fixed projection 12 | 0.40723873 | 2.99972121 | -1.4554718 | -4.72898601 |
| fixed projection 13 | 0.365872862 | 3.31820843 | 3.60361239 | 1.74219329 |
| fixed projection 14 | -2.52316217 | 4.85558413 | -1.15168778 | 3.20825023 |
| fixed projection 15 | 0.797896809 | 2.69159556 | -0.945577349 | -2.28751478 |

The artifact also preserves both 28×28 inverse-Gram normalizers. They are deterministic feature-distance scales, not posterior covariance estimates. Pointwise regression has 29 fitted parameters including the intercept; centered-relative regression has 28. Both use the same 8 development contexts/128 candidate labels and ridge penalty 1. All-pair differences are equivalent to within-context centering and do not multiply the number of independent observations.

Nine additional calibration contexts each supply one maximum standardized score. The q values are maxima of those 9 scores, the fixed nominal 90% split-calibration choice. No evaluation data tune any coefficient, scale, radius or choice.

Machine-readable artifact: `results/DAC2/02-fit-and-calibrate/calibrators.npz`; SHA256 `c99690e2739f8f3268c7085a6adf2f32702df322c8a9e45ab5623aeb8e569414`. See [native-goal and coverage assumptions](../../mathematics/DAC2_NATIVE_GOAL_AND_COVERAGE.md).
