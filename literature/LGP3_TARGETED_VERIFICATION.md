# LGP3 targeted verification

This phase tests an existing attributed prior, not a new theorem or algorithm. Reuse [LGP2 source/provenance](LGP2_TARGETED_VERIFICATION.md) and exact released artifacts. Inspect the pinned [training source](../references/LGP2/prism/train_prior_head.py) at official commitf985e31b9b9c4f4f9c7e15fd4de9bc360b9fa316: line56 sets half-open fitting0:16817 and validation16817:18685; `build_window_indices` uses `range(ep_lo,ep_hi)`; lines259–263 and311 select/save the best validation-NLL state. Lines147–157 fit StandardScaler on the full action column. These facts imply recipe-disjointness from gradient fitting for episodes16892/17307/17347, not complete independence from model selection or normalization.

The released artifact has no exact membership manifest; previous artifact/source training-execution discrepancies remain documented in [LGP2 compatibility](../research/LGP2/COMPATIBILITY_AND_METHOD.md). Its best_epoch1 and validation history support a model-selection caveat, not a certified training/test partition. Frozen encoder/predictor training overlap remains uncertified. New outcomes cannot establish a novel Gaussian-fusion method or a general uncertainty guarantee.

The exact original NGC pair file is [offset100-seed0](../references/DAC1/offset100-seed0.json), SHA256f39e8394a3335f7debb343c330a1756f4450338643a98b785eda6d975394650d, pinned to NGC1312d35b62d7f643af494ae3954c10725cfab1ca via its [source manifest](../references/DAC1/SOURCE_MANIFEST.json). Seven pairs93–99 lie outside the fitting range; the user fixes93–95 before outcomes. Their graph exclusions and mirror mapping are verified from retained graph/source records. The mirror partition names are transport metadata, not scientific holdout labels.

A web retrieval of the pinned Hugging Face model-card page failed in this turn; no claim depends on that failure. Verification uses the previously hash-verified released artifact metadata and pinned primary source, not a replacement model or current unpinned branch.


## Completed empirical and originality assessment

All nine LGP3 episodes complete. SuccessesP0/P1/P2=2/3,2/3,1/3. Mean-only's pair94 efficiency improvement is finite-case positive evidence outside the gradient-fitting recipe; pair95 counters uniform benefit. These cases remain validation-exposed and are now inspected evidence for any future adaptation. Do not pool them with LGP2 or infer causality from cohort changes.

The [focused assessment](../research/LGP3/CONTRIBUTION_ASSESSMENT.md) uses an elementary maximum of native-hit indicators to distinguish inspected-set availability from selection. This is descriptive notation, not a new mathematical contribution. PRISM already addresses nonuniform mean-versus-PoG CEM results and initial-floor ablations in §IV-E/TableVI. No theorem-level novelty or new method is claimed. Mean/covariance changes remain coupled, and source action spread is not a physical-uncertainty certificate. Any later paper claim requires specific prior-art and correctness assessment beyond these three cases.
