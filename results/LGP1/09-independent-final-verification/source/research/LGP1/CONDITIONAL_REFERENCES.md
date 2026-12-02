# Conditional proposal/value references — no implementation

This records read-only compatibility inspection. Whether stage5 is warranted is decided from the completed LGP1 evidence, not from these papers alone. No prior was downloaded, loaded, fitted or deployed; no new proposal method or value learner was implemented.

## PRISM

[PRISM v2](https://arxiv.org/html/2606.07974v2), §§III-B–C and IV-D–E/TableVI, distinguishes a prior mean from uncertainty-weighted Gaussian fusion. In published PushT CEM comparisons, mean-only initialization exceeds fusion at K32/64 and ties its mean at K128. Consequently, uncertainty weighting should be a controlled comparison, not an assumed improvement. These offset25 results do not establish efficacy with our offset100/full-NGC contract.

The [released PushT bundle](https://huggingface.co/YuhaiW/prism-jepa-pusht/tree/main) lists a2.05-MB prior and72.3-MB world-model object. Its model card identifies the upstream quentinll/lewm-pusht weights. Source inspection finds the same CLS-token-plus-projector encoding pattern as our frozen LeWM and normalized action-sequence output. This supports **structural plausibility**, not verified tensor/normalizer equality.

At [code commit f985e31](https://github.com/YuhaiW/prism-jepa/tree/f985e31b9b9c4f4f9c7e15fd4de9bc360b9fa316), the following source facts constrain reuse:

| Inspected source | Compatibility finding |
|---|---|
| `prior_head.py` (bloba09dfad5689603aad7980567ca1005ff7600010a) | Takes current/goal embeddings; emits normalized means/stds for H×action_block×action_dim. Actual released tensor configuration still needs artifact inspection. |
| `prism_head_policy.py` (blob5e7d753f71cb88871cd577caa9e826dcc8e886a5) | Loads its encoder/projector; image normalization assumes already224×224 images. Our transform explicitly resizes and our cost uses executed history. Preserve those contracts rather than swapping the whole policy. |
| `prism_cem.py` (blob8caf4f9adb638931a25ccba384b18628930c653f) | Prior enters initialization; CEM subsequently refits its spread. Its `init_action_distrib(actions=None)` API differs from our pinned `(n_envs,actions=None)`. The released subclass is not a direct import replacement. |
| `convert_hf_checkpoint.py` (blob27cc7a83c787400ecb4ea8297e8e03f3abfce01f) | Constructs the JEPA components and strictly loads upstream weights; this is source evidence of conversion, not our own tensor comparison. |
| `jepa_cache.py` (blob37b57035cdffdd31f6a92673a7a35f2d7449ac47) | Reads frozen image features with the CLS/projector path. No cache was constructed here. |

Before any future deployment, exact encoder/projector identity, feature preprocessing, action-scaler statistics, output shape and source-episode training overlap must be checked. These are unresolved compatibility facts, not evidence the prior is unusable. The released head's training goals and the local long-offset evaluation are not automatically distribution-matched. CPU feasibility of inference is unmeasured here. A full expert-data archive is not needed merely to inspect an already released head, but reproducing its training would be a separate resource/supervision commitment.

The Hugging Face metadata API did not open through the web tool; its model card and file listing did. We do not claim an exact release-weight hash from that listing. The GitHub source revision is pinned above. External reproduction prompts in upstream documentation are reference material, not authorization to start their experiments.

## DemoProp

[Search or Scoring?, v1](https://arxiv.org/html/2611.25347v1), §§4.3–5, retrieves demonstration action windows and compares warm-start, expansion, restricted selection and averaging. The main PushT retrieval uses current/goal proprioception and excludes the query's source trajectory, including its noise variants. That information/index contract differs from our image/history deployment interface. It cannot be transferred as a matched baseline by silently exposing privileged state. Its fixed-candidate error assumptions are not guarantees for adaptive CEM. We inspected these method statements and assumptions, not the supplementary proofs or released implementation. Keep it as a conditional retrieval reference.

## Stage6

The prior [TD-MPC2 reading](../../literature/DAC_LITERATURE_READING_REGISTER.md) explains terminal value and learned proposals. LGP1 neither tests a value function nor identifies long-horizon learning as necessary. Stage6 remains deferred unless the completed attribution and subsequent scientific review justify that larger training problem. No automatic combination of these references is proposed.
