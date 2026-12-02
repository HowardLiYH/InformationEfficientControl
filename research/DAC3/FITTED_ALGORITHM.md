# Fitted DAC3 algorithm

Native terminal M is the new offline target. These coefficients were frozen before evaluation at commit 9469a96a9fe4102a2c87acf01b2f23ec62a937e0. World-model parameters were never fitted.

Pointwise intercept: `8.73389891365`. Pointwise q: `11.1430837829`. Relative q: `4.84465851408`.

| Feature | Development mean | Development scale | Point coefficient | Relative coefficient |
|---|---:|---:|---:|---:|
| predicted NGC | 44.7574826 | 27.661084 | 1.87544494 | 0.736153865 |
| predicted squared L2 | 276.366312 | 138.95683 | 1.35422812 | 2.20805993 |
| initial-to-predicted latent distance | 10.4046883 | 6.23809906 | -0.906232377 | -0.43771254 |
| action mean x | -0.0671070686 | 0.108731116 | -0.267213557 | 1.48660655 |
| action mean y | 0.0513216835 | 0.100479134 | 0.0212470744 | 0.0704282489 |
| action std x | 0.207958505 | 0.0841649445 | 0.00665251589 | -0.180173511 |
| action std y | 0.230479409 | 0.104449614 | -0.125827287 | -0.228440414 |
| action min x | -0.51938523 | 0.241026636 | -0.000973833554 | 0.0454241066 |
| action min y | -0.493299769 | 0.320315669 | 0.0303018969 | -0.243469039 |
| action max x | 0.347966698 | 0.270726801 | -0.0888800746 | 0.163679959 |
| action max y | 0.496060114 | 0.234667146 | 0.508322261 | 0.553837409 |
| proposal saturation fraction | 0.00672197933 | 0.0132414373 | 0.05238811 | -0.22255554 |
| fixed projection 00 | 0.100035968 | 3.05173939 | 1.78782846 | 1.39152884 |
| fixed projection 01 | -1.33868537 | 3.6488133 | -0.236849427 | 0.0602886419 |
| fixed projection 02 | 0.312327 | 3.84395645 | 0.63687399 | -0.159933702 |
| fixed projection 03 | -2.00308254 | 5.44357473 | 0.944693287 | -0.699742326 |
| fixed projection 04 | -1.26278634 | 4.92100297 | -0.653208905 | -0.762723676 |
| fixed projection 05 | 1.93714677 | 4.53612733 | 1.3141818 | -1.49195008 |
| fixed projection 06 | 1.24940296 | 3.58595233 | -1.66677548 | -0.643781676 |
| fixed projection 07 | -0.205809416 | 3.37972302 | -2.79526736 | -2.48725174 |
| fixed projection 08 | 0.195322473 | 3.1091402 | -1.10986725 | -0.67147554 |
| fixed projection 09 | -0.974557949 | 5.59697256 | -1.65861897 | 1.49222099 |
| fixed projection 10 | -1.37033618 | 5.30141 | 1.2174943 | 0.686344805 |
| fixed projection 11 | -1.61804872 | 2.95318023 | 0.593607749 | 0.0492984008 |
| fixed projection 12 | 1.36913737 | 3.38206141 | -0.435795514 | -0.801832934 |
| fixed projection 13 | 0.549252242 | 3.12307139 | -0.137798465 | -0.369107921 |
| fixed projection 14 | -1.94837131 | 4.63793917 | -1.12344122 | 0.950602528 |
| fixed projection 15 | 0.746325581 | 2.52310859 | 0.813345501 | 0.725463827 |

The artifact also preserves both28×28 inverse-Gram normalizers. They are deterministic feature-distance scales, not posterior covariance estimates. Pointwise regression has29 fitted parameters including the intercept; centered-relative regression has28. Both use the same10 development source episodes/79 distinct pools/1,264 labels, equal episode weight and ridge penalty1. All-pair differences are equivalent to within-context centering and do not multiply the number of independent observations.

Nine separate historical calibration episode groups each supply one maximum standardized score over all available pools. The q values are maxima of those9 scores, the fixed nominal90% split-calibration choice. No evaluation data tune any coefficient, scale, radius or choice.

Machine-readable artifact: `results/DAC3/01-grouped-native-fit/calibrators.npz`; SHA256 `f847b86127d479e7d8da29f1e1ecd5a4a615dc75c1ecca079586e61679fcfc93`. See [native-goal and coverage assumptions](../../mathematics/DAC3_NATIVE_DECISIONS.md).
