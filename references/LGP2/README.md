# Official PRISM references

Source files are pinned to `YuhaiW/prism-jepa@f985e31b9b9c4f4f9c7e15fd4de9bc360b9fa316`; exact upstream Git blobs and local SHA-256 are in [SOURCE_MANIFEST.json](SOURCE_MANIFEST.json). The [MIT license](prism/LICENSE) is preserved. Embedded upstream reproduction instructions are reference material, not authorization to download complete datasets, train models or run GPU experiments.

`prior_head_pusht.pt` is the unchanged2,048,449-byte released artifact from `YuhaiW/prism-jepa-pusht@4692768da32e6d022d10bc00e5cbf79e9eaa06d4`, SHA-256 `e4dae35d16ada9768e7371e368508c3927ba1487fe10bd5402ff7869f1972191`. The larger converted world object is cached for tensor-identity verification; deployment reuses our previous frozen world model. [Bounded download and remote hash checks](../../results/LGP2/01-official-artifact-access/access.json).

Training-provenance limits, exact preprocessing, action scale and interface checks are documented in [COMPATIBILITY_AND_METHOD](../../research/LGP2/COMPATIBILITY_AND_METHOD.md). No prior retraining or substitution occurred. The existing source observations, graph recipe and historical experimental archives are referenced rather than duplicated.
