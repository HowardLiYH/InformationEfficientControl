# LGP2 compatibility and attributed method

## Verified released artifacts

Hugging Face repository `YuhaiW/prism-jepa-pusht`, revision `4692768da32e6d022d10bc00e5cbf79e9eaa06d4`:

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| prior_head_pusht.pt | 2,048,449 | e4dae35d16ada9768e7371e368508c3927ba1487fe10bd5402ff7869f1972191 |
| lewm_object.ckpt | 72,344,373 | 4f4a3c9cd30c4bb265c991cb7a4607f90bebddcb47b59e8020cf4b9279a1f0b3 |

Both match the remote LFS hashes. Only these two artifacts were downloaded; no full dataset. The small unchanged prior is preserved in references; the converted world object is retained in cache solely for identity verification. Deployment reuses the existing LeWM, not the converted object's policy or rollout. [Access record](../../results/LGP2/01-official-artifact-access/access.json).

All **303 state tensors** are bitwise identical to our official frozen LeWM, including 198 encoder and 9 projector tensors. In explicit evaluation mode, the encoder/projector outputs also match exactly on the previously inspected source images. The artifact's prior configuration is z_dim192, two hidden512 GELU layers, H5, action_block5, action_dim2, and softplus output standard deviation plus0.05. Its511,076 parameters are loaded unchanged. Output1×5×5×2 is reshaped to1×5×10. Prior and existing action-scaler means/scales agree exactly. [Passed compatibility](../../results/LGP2/04-eval-mode-compatibility/compatibility.json).

## Preprocessing and retained failed checks

The first compatibility run incorrectly demanded bitwise equality between the two pixel pipelines. torchvision converts uint8 by multiplying by1/255; the upstream prior explicitly divides by255. The measured maximum normalized-pixel difference is7.152557e−7 on224×224 images. Independent arithmetic reproduces each pipeline exactly. The prior therefore uses its source division arithmetic while the existing world-model preprocessing remains unchanged. Both read the same physical image; there is no new observation channel or resizing change.

The second run omitted `.eval()` on the serialized comparison model. Its saved training flag is true, so the projector's batch normalization used training behavior. The passed rerun sets evaluation mode explicitly, as the upstream deployment policy does; identical tensors then give identical embeddings. These are retained audit errors, not hidden evidence of a different checkpoint or a reason to replace it. Runs02/03 and their source snapshots remain in the ledger; all CPU counts. The deployed frozen model and prior both use evaluation mode.

## Training-goal and supervision limitations

The [pinned training source](../../references/LGP2/prism/train_prior_head.py) uses cached frozen features and demonstrated25-action windows, conditioned on the episode's final image. Valid windows imply variable goal offsets of at least25; this is not fixed-offset100 supervision. The paper and model card describe the same terminal-goal convention. Source feature caching uses float16 storage before training; deployed features are float32, as in the official policy.

The source recipe trains on original episodes0–16816 and validates on16817–18684. All three prospectively selected LGP2 episodes5229,5744,5846 are in that stated training range. They are new to our local controller evaluation, **not independent prior-training holdouts**. NGC excludes them; world-model pretraining overlap remains uncertified. P1/P2 add demonstration-action supervision through a released head, whereas P0 does not. No evaluation-source future action is read or supplied to deployment.

The actual artifact lacks `goal_mode`, a seed and an episode-membership manifest. Its metadata has best_epoch1, six history entries, and early-stop arguments (`max_epochs15`, `patience5`); the pinned training script instead contains a15-epoch loop. Consequently, the exact training execution/membership cannot be independently reconstructed from this release. We distinguish the published recipe/model-card attestation from verified artifact facts, and make no bitwise training-reproduction or unseen-episode claim. This limitation does not change the identity of the original released prior that is actually evaluated. [Artifact metadata](../../results/LGP2/04-eval-mode-compatibility/prior-metadata.json).

## Initialization and uncertainty semantics

For diagonal Gaussian proposals with means μ0, μp and positive standard deviations σ0, σp, multiplication and completing the square gives, coordinatewise,

\[
v=(\sigma_0^{-2}+\sigma_p^{-2})^{-1},\qquad
\mu=v(\sigma_0^{-2}\mu_0+\sigma_p^{-2}\mu_p).
\]

The quadratic coefficient in the summed log densities is1/σ0²+1/σp², and the linear coefficient isμ0/σ0²+μp/σp²; dividing the latter by the former gives the mean. This is established Gaussian algebra, not a new result. The [official implementation](../../references/LGP2/prism/prism_mppi.py) adds epsilon1e−8 to each variance before inversion and floors the resulting standard deviation at0.05. The floor modifies the exact product covariance; it is a numerical/search choice, not a calibrated probability guarantee. Prior scale is fixed at1.

P0 retains μ0=0, σ0=1. P1 replaces only μ0 with μp. P2 applies the source regularized/floored product rule. The base solver's variable named `var` is used directly as a standard deviation; taking an extra square root would be incorrect. The prior floor and fused floor are distinct operations. No floor is added to later CEM refits. CEM subsequently recomputes the elite mean and PyTorch standard deviation; its recurrence, mean-as-first-sample rule, budget and best retention are unchanged.

The prior's standard deviation is a learned action-distribution scale from β-NLL. It is not a posterior over world-model error, conformal interval, confidence on physical success or certificate for selected plans. Mean-only initialization must be evaluated without assuming fusion is superior. No error-calibration head is fitted here.

The API adaptation changes `init_action_distrib(actions=None)` to our pinned solver's `(n_envs,actions=None)` entry point. It does not replace the source history-aware NGC evaluator with PRISM's policy. Current and goal images feed the prior; NGC retains its actual executed history. Prior-mean physical evaluation is diagnostic-only after the deployed index is fixed.

## Verification before new outcomes

Independent float64 Gaussian calculations agree with source arithmetic within7.11e−15, including active floors. All three adapted initial distributions match the official CEM class exactly. The deployed subclass inherits the original `solve` method unchanged. On old pair21, P0 reproduces all9,001 sampled/mean scores, all9,000 actions, final mean, RNG state and complete shortlist bitwise. [Audit](../../results/LGP2/05-gaussian-source-and-P0-audit/audit.json).

This is an attributed PRISM adaptation to NGC/CEM, offset100 and our CPU setup. It is not a reproduction of the full MPPI experiment, its training or GPU timing. Closest sources and mathematical status are in the [targeted register](../../literature/LGP2_TARGETED_VERIFICATION.md); the [prospective contract](EXPERIMENTAL_CONTRACT.md) fixes all three complete evaluation cells before outcomes.
