# Capability–application matrix

The application column refers to one selected case: frozen LeWM representations and the existing NGC readout on the published Reacher task. Related environments are literature context, not additional experiments.

| Scientific object | Applicable capability | Strong prior solution | What would still have to be established |
|---|---|---|---|
| Is the task quantity observable from the supplied images/history? | Fiber/kernel sufficiency; state estimation | Information states, Kalman filtering in LQG, approximate information states (AIS); NGC already fixes circular shoulder evaluation | A task-consistent observation contract; distinguish hidden velocity/winding from encoder loss |
| Does the representation retain relevant information? | Control-sensitive gain directions, linear quotient conditions | Cost-driven LQG representations; reward/value-aware models; classical observable-state estimation | A matched decoder/controller test; a failed linear probe alone is insufficient |
| Does the planner read retained information correctly? | Physical-versus-proxy cost comparison | NGC, temporal/value/quasimetric readouts; geometric visual servoing when calibrated | Remaining failure after the strongest readout; Reacher main outcomes currently offer little headroom |
| Does prediction uncertainty change candidate ordering? | Performance-difference/comparison inequalities; Lipschitz analysis | AIS Theorem 9; You et al. D4; standard optimization perturbation arguments | Planning-query error coverage, physical calibration and search gap; NGC needs branch/anchor checks |
| Can control performance/safety be certified? | R2B robust storage/S-lemma and model-set reasoning | Robust output-feedback MPC, tube/SLS methods, set-based estimation | Valid physical model class, disturbance set and actual constraints. None is inferred from latent MSE |
| Is more information acquisition necessary? | Task-optimal design/informativity | Application-oriented optimal design, TOPLE, dual/adaptive control | An observed ambiguity that remains after passive history estimation and prevents the required decision |
| Is a new architecture necessary? | Learning Allocation's capacity-versus-use discipline | Existing frozen-encoder readout changes already produce large gains | Evidence isolating an encoder information bottleneck rather than cost, predictor or optimizer |
| Does high-dimensional physics justify compression? | Option D conventional/structured reduction | POD/balanced reduction, physical parameter models | Not established in the two-joint Reacher case; no PDE or neural architecture branch opened |

The only numerical work was the [fixed evidence/cost audit](research/ApplicationBridge/BASELINE_CONTRACT.md). Direction 2 supplies the mathematical vocabulary for Direction 1's decision reliability. Direction 3 is explicitly deferred.
