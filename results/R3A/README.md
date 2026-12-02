# R3A mathematical evidence

**Final: 13 tests passed; 16.648416 total scientific CPU seconds in seven retained runs.** The first two runs have invalid Riccati comparator references and must not be used as evidence for or against the conjecture.

- [Run ledger](runs.jsonl) and [accounting explanation](RESOURCE_LEDGER.md).
- [Original 18-case search](01-underactuated-counterexample-search/search.json) and [invalid refinement](02-triangular-refinement/refinement.json): raw gains, solver statuses and outcomes retained.
- [Reference diagnosis](03-numerical-reference-diagnosis): balanced/unbalanced Riccati, finite Riccati iteration and direct Lyapunov comparisons. The pre-audit module is preserved there.
- [Corrected search](04-checked-counterexample-search/search.json): same six fixed two-state drifts, three actuator radii, 193 plants per case and five gain starts; references audited for every plant. Maximum apparent improvement $2.7712\times10^{-13}$, consistent with rounding. This is neither a continuum guarantee nor a global search certificate.
- [Final check summary](07-robust-domain-verification/verification.json), [numeric diagnostics](07-robust-domain-verification/diagnostics.json), [test output](07-robust-domain-verification/stderr.txt) and [source hashes](07-robust-domain-verification/source_manifest.json).
- [Start preservation manifest](preservation_start.json), [historical preservation](historical_preservation.json) and [delivery audit](delivery_audit.json).

The search includes ordinary, nonnormal and near-boundary stable drifts. Its optimizer status flags and iteration-limit outcomes are retained in each attempt; lack of a candidate is not proof. The corrected worker does not erase or reinterpret the original failed reference as success.

## Implementation and reproducibility

Use the existing environment specified by `requirements-r2a.lock`. The new [formula utilities](../../src/information_efficient_control/regret_geometry.py) are analytical-example support, not a learning algorithm. The [tests](../../tests/test_r3a_geometry.py) check scalar values, rank effects, performance difference, matrix alignment, exact sign-pair arithmetic, stability sensitivity, planar underactuation, the exact robust domain and the reference regression.

For a later authorized repeat, use the one-worker wrapper, not a direct scientific import:

```sh
python3 scripts/run_r3a.py --label independent-verification
```

This command is documented for reproducibility, not an instruction to extend the completed R3A phase. The legacy exploration scripts remain executable only to reproduce the invalid attempts; use `explore_r3a_checked.py` for an audited reference if later authorized. Source manifests explain the difference. Never interpret a successfully exited numerical script as validation of its scientific reference.
