# Frozen research evidence and reusable infrastructure

All five projects remain concluded. References below are immutable commit links, not active-development instructions. This repository does not import their experimental archives or authorize A3/B3/C3/D3 or further GAUSE work.

| Project | Exact snapshot | Status retained |
|---|---|---|
| Learning Allocation — presentation | [8896559d23775da319b65a696d29b44327c3a20f](https://github.com/HowardLiYH/learning-allocation/tree/8896559d23775da319b65a696d29b44327c3a20f) | Concluded empirical mechanism study |
| Learning Allocation — final experimental evidence | [c030fd1febe69e87e31d3a85cf92a84981189884](https://github.com/HowardLiYH/learning-allocation/tree/c030fd1febe69e87e31d3a85cf92a84981189884) | No validated superior algorithm |
| Learning Allocation — manuscript package | [c0b89ad685f168218290ad292a7917e042325b90](https://github.com/HowardLiYH/learning-allocation/tree/c0b89ad685f168218290ad292a7917e042325b90) | Final interpretation and claim/evidence limits |
| A — ControlRelevantMemory | [53e488cfdececcd63d1f654b583be960df7d4681](https://github.com/HowardLiYH/ControlRelevantMemory/tree/53e488cfdececcd63d1f654b583be960df7d4681) | A0–A2 complete; current method stopped |
| B — ControlAwareIdentification | [5f327fbf7ff6ce6af32b8ee3d103c51a68710077](https://github.com/HowardLiYH/ControlAwareIdentification/tree/5f327fbf7ff6ce6af32b8ee3d103c51a68710077) | B0–B2 complete; current method stopped |
| C — StructuredDynamicsAdaptation | [acd1b2e7aebb28251c5d3add3be04aea011bd52e](https://github.com/HowardLiYH/StructuredDynamicsAdaptation/tree/acd1b2e7aebb28251c5d3add3be04aea011bd52e) | C0–C2 complete; streaming refresh stopped |
| D — ControlOrientedOperators | [c7ee5ce522b042b984f947137699b51e2fbddafe](https://github.com/HowardLiYH/ControlOrientedOperators/tree/c7ee5ce522b042b984f947137699b51e2fbddafe) | D0–D2 complete; initial operator proposal stopped |

## Comparative interpretation

This is a compact index to the unchanged [Joint Problem Discovery Report](../reports/joint-review/Joint_Problem_Discovery_Report.pdf). Evidence is not pooled across projects.

| Project | Why the proposed development was unnecessary in its test | Useful mathematics / strongest disconfirmation | Limits and claim status |
|---|---|---|---|
| Learning Allocation | The completed study did not validate a superior algorithm; mechanism observations and confounds did not justify further development | Allocation/specialization diagnostics and claim–evidence discipline; strong rehearsal/retention comparators, including CLEAR, undermined superiority interpretations | **Descriptive/mixed** mechanism evidence; specialization and sparse activity are not themselves retention. Independent validation remains essential; no validated superior algorithm |
| A | Cheap per-regime models and sufficient-statistics banks already retained returning-regime control capability | Ridge/LS sufficient statistics, LQR evaluation, memory accounting; model/statistics banks were decisive | **Established within the tested storage/accounting contract**: no dense-sketch storage advantage. High-dimensional partial observation/nonlinear regimes **untested** |
| B | Full-model identification was already inexpensive and sufficiently accurate; little practical headroom remained | Valid prediction–control misalignment, local control geometry, CE evaluation; full ridge identification strongest practical comparator | Mathematical mismatch **established** under its assumptions; practical gain **not established**. Estimated geometry near a suboptimal anchor has nonzero first-order terms; nonlinear/constrained tasks **untested** |
| C | Classical empirical-Bayes identification was highly competitive; no material need for continual basis refresh was demonstrated | Fixed-basis transfer, structured regression and uncertainty; empirical Bayes/structured classical identification | Fixed-basis transfer **descriptive/useful** in tested setting; incremental adaptive-basis benefit **unestablished/mixed**; broad continual adaptation **untested** |
| D | Known-form physical identification, full-order control and ordinary reduction efficiently solved the small fully observed advection–diffusion setting | Fourier/finite-difference agreement, physical parameter identification, Riccati/Lyapunov control, conventional reduction | **Established within the tested setting**: no demonstrated operator-learning need. Partial/noisy sensing, nonlinear distributed dynamics and expensive-scale operation **untested** |

“Established” in this table does not mean a universal field-wide theorem. Each empirical conclusion belongs to the pinned project assumptions and baselines. The four feasibility stops are valuable negative evidence about those proposals, not a general rejection of learning-based control.

## Priority reading and reusable implementations

For Learning Allocation, read the manuscript snapshot's [MANUSCRIPT](https://github.com/HowardLiYH/learning-allocation/blob/c0b89ad685f168218290ad292a7917e042325b90/research/adaptive_modular_gause_stage9b/MANUSCRIPT.md), [CRITICAL_ASSESSMENT](https://github.com/HowardLiYH/learning-allocation/blob/c0b89ad685f168218290ad292a7917e042325b90/research/adaptive_modular_gause_stage9b/CRITICAL_ASSESSMENT.md), [CLAIM_EVIDENCE](https://github.com/HowardLiYH/learning-allocation/blob/c0b89ad685f168218290ad292a7917e042325b90/research/adaptive_modular_gause_stage9b/CLAIM_EVIDENCE.md), and [stage 9a resolution](https://github.com/HowardLiYH/learning-allocation/blob/c0b89ad685f168218290ad292a7917e042325b90/research/adaptive_modular_gause_stage9a_resolution/REPORT.md). The three stage-9b documents are absent at the earlier experimental-evidence commit; do not pretend they were read there.

For A–D, start with `README.md`, `decision.md` and the pinned `research/` reports/assessments. D additionally contains mathematics and an external benchmark review. Reusable code is a reference implementation within its tested contract:

- A: [identification](https://github.com/HowardLiYH/ControlRelevantMemory/blob/53e488cfdececcd63d1f654b583be960df7d4681/src/crm/identification.py), [LQR](https://github.com/HowardLiYH/ControlRelevantMemory/blob/53e488cfdececcd63d1f654b583be960df7d4681/src/crm/lqr.py), [numerical tests](https://github.com/HowardLiYH/ControlRelevantMemory/blob/53e488cfdececcd63d1f654b583be960df7d4681/tests/test_numerics.py).
- B: [fitting](https://github.com/HowardLiYH/ControlAwareIdentification/blob/5f327fbf7ff6ce6af32b8ee3d103c51a68710077/src/cai/fit.py), [numerics](https://github.com/HowardLiYH/ControlAwareIdentification/blob/5f327fbf7ff6ce6af32b8ee3d103c51a68710077/src/cai/numerics.py).
- C: [identification](https://github.com/HowardLiYH/StructuredDynamicsAdaptation/blob/acd1b2e7aebb28251c5d3add3be04aea011bd52e/src/sda/identification.py), [LQR](https://github.com/HowardLiYH/StructuredDynamicsAdaptation/blob/acd1b2e7aebb28251c5d3add3be04aea011bd52e/src/sda/lqr.py).
- D: [Fourier dynamics](https://github.com/HowardLiYH/ControlOrientedOperators/blob/c7ee5ce522b042b984f947137699b51e2fbddafe/src/coo/fourier.py), [finite-difference reference](https://github.com/HowardLiYH/ControlOrientedOperators/blob/c7ee5ce522b042b984f947137699b51e2fbddafe/src/coo/fd_reference.py), [reduction](https://github.com/HowardLiYH/ControlOrientedOperators/blob/c7ee5ce522b042b984f947137699b51e2fbddafe/src/coo/reduction.py).

No historical tests or experiments were rerun for this R1 package. Read-only verification compares pinned Git trees, selected file hashes, local HEADs and worktree status; see [preservation_before](preservation_before.json) and [preservation_after](preservation_after.json). The Learning Allocation local checkout is at a different later HEAD, which was preserved; the three requested objects were inspected directly. C was inspected through the checkout containing the exact requested publication snapshot.
