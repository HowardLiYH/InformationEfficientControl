# LGP1 targeted method/proof verification

2026-12-02. [Prior reading register](DAC_LITERATURE_READING_REGISTER.md) remains unchanged. New implementation is established-method reuse; no originality claim.

| Source | Inspection and use |
|---|---|
| [Elmachtoub–Grigas v5](https://arxiv.org/pdf/1710.08005v5), Definition3, Proposition3, Appendix B.3 | Finite-simplex loss, upper bound and subgradient checked against the paper. Author [solver/sgd.jl](https://github.com/paulgrigas/SmartPredictThenOptimize/blob/4002e9fe94a539c95d1e7520afd4f84d3063adf8/solver/sgd.jl), lines110–140, uses oracle(2s−c) and the same subgradient. Blob87f8b1a020d3c441be38ae8f7bfba04c70565a62. Julia was not executed; an independent numerical reference was. |
| [TRM v3](https://arxiv.org/html/2605.22164v3), §4.3/Eq.8, Appendix C.15/Eq.17, Appendix G | PushT uses a two-layer256-width head, task-state pair supervision and candidate-standardized hybrid costs; it differs from our linear native-margin head and data. Its candidate-availability/ranking distinction informs diagnostics. We test fixed-scale replacement scoring inside CEM, not the published hybrid or its training recipe. No TRM reproduction claim. |

The exact native finite-pool specialization and checked proof are in [METHOD_AND_VERIFICATION](../research/LGP1/METHOD_AND_VERIFICATION.md). SLSQP epigraph fitting uses standard convex optimization; success flags and constraint/objective residuals are retained for all fits. No generalization, conditional coverage or long-horizon control theorem is inferred. PRISM/DemoProp remain conditional proposal references, assessed after controller evidence; no prior or value training starts in this cycle.

## Conditional-stage source inspection

[Compatibility and reading record](../research/LGP1/CONDITIONAL_REFERENCES.md) pins PRISM v2, its author repository at `f985e31b9b9c4f4f9c7e15fd4de9bc360b9fa316`, inspected source blobs and the unverified artifact-level details. Table VI motivates separating mean-only initialization from uncertainty-weighted fusion; it does not establish a benefit in our offset-100/full-NGC setting. DemoProp v1 §§4.3–5 uses a different retrieval-information contract. No prior artifact, demo retrieval or value model was executed. Stage 6 remains an assessment, not a claimed mathematical consequence of failed short-horizon control.

## Native simulator interpretation

The pinned [PushT source](../references/DAC1/runtime/stable_worldmodel/envs/pusht/env.py), lines 318–350, applies relative positional commands with scale 100 and leaves the workspace-position clamp commented out. The action box remains [-1,1]. Consequently, bounded commands do not imply bounded position within the rendering window. Large measured excursions must be retained as controller outcomes under this source contract; adding a workspace clamp would change the experiment. The source-native success definition, lines 353–373, remains the joint position and wrapped-angle test. [Unchanged source provenance](../references/DAC1/SOURCE_MANIFEST.json). This is source inspection, not a new theorem or a claim about real-robot safety.
