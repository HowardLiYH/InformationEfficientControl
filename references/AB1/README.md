# Selected runtime provenance

Only the model/planner/TwoRoom source needed for the AB1 CPU port is retained, with hashes in RUNTIME_MANIFEST.json. Upstream stable-worldmodel declares MIT in its pinned pyproject.toml; no standalone license file is present in that pinned tree. Stable-pretraining0.1.8 source is reproduced for the exact vit_hf/preprocessing definition. PETS CEM is a read-only prior-art reference, not executed. The frozen checkpoint and large source data remain external/cache-only; their immutable references and hashes are in results/AB1/access.

Three connector-retrieved source files may carry one extra trailing newline; the manifest distinguishes exact Git blobs from trailing-newline-only differences. Scientific functions are unchanged. The selective import adapter bypasses unrelated package initialization and training/environment dependencies. It does not change model, dynamics, objective or CEM equations.
