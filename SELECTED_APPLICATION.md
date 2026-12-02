# Selected application and reproducibility contract

**Published method/application:** LeWorldModel (LeWM), with its Euclidean goal readout and the published Neighborhood Graph Cost (NGC) comparator, on the two-joint DeepMind Control Reacher configuration. The executed milestone is an author-outcome reanalysis plus a mathematical/source-code diagnostic. It is not a new physical rollout reproduction.

## Physical and information contract

The task moves a simulated planar arm to a goal joint configuration. Its practical analogue is vision-based goal-pose control of a robot arm; this benchmark alone does not establish industrial relevance, contact safety or hardware robustness. State is (x=(q_1,q_2,\dot q_1,\dot q_2)); underlying mechanics have the usual rigid-body form (M(q)\ddot q+C(q,\dot q)\dot q+D\dot q=B u), implemented by the pinned MuJoCo/DMControl model, not identified or replaced here. The shoulder is unlimited and the wrist is bounded. Actions are two scaled actuator commands in ([-1,1]^2).

Planning observes 224×224 RGB images and previous actions, with up to three context frames at stride five. The first NGC main-protocol plan starts from one image with zeroed velocities. Physical state is used by the evaluator to initialize and score episodes, not supplied as a latent-policy observation. The frozen image encoder/projector has 192-dimensional output; the predictor conditions on frame/action history. An image alone cannot determine velocity.

Model mismatch is approximation error of the learned encoder/predictor/readout and distribution shift from recorded behavior to planning queries. The selected release does not specify a calibrated physical parameter-uncertainty set, sensor-noise budget or hard state-safety constraint. Do not invent one. Native actuator bounds and the wrist limit remain part of the source environment; success tolerance is a goal criterion, not a safety certificate.

## Pins and published settings

| Item | Exact source/configuration |
|---|---|
| LeWM source inspected | [`8edfeb336732b5f3ce7b8b210d0ba370a09e2cac`](https://github.com/lucas-maes/le-wm/tree/8edfeb336732b5f3ce7b8b210d0ba370a09e2cac), `config/eval/reacher.yaml`, `solver/cem.yaml`, `eval.py` |
| NGC source executed for arithmetic | [`1312d35b62d7f643af494ae3954c10725cfab1ca`](https://github.com/youzunzhi/ngc-latent-manifold/tree/1312d35b62d7f643af494ae3954c10725cfab1ca), `ngc/graph.py`, `ngc/cost.py`, `analysis/success.py` |
| Published NGC runtime | `stable-worldmodel@4506b1a40c4e9feacdac4150903480afe101639f`; DMControl 1.0.43, MuJoCo 3.10.0; Python 3.10/Linux/CUDA lock. This is not the local arithmetic-only environment |
| Author main Reacher checkpoint | HF `Zunzhi/ngc-checkpoints@c62f91b9d6012766191776ba589591b4cb357854`, `checkpoints/project/reacher/weights_epoch_10.pt`; author-listed SHA256 `e23682a16e772469d7dc76ed2c6f303e0fd31d6f6ccff4cb751566bf5d3cfec5`; 72,298,430 bytes, seed 3072, epoch 10. Metadata inspected, weights not downloaded/independently hashed |
| Original released LeWM checkpoint | HF `quentinll/lewm-reacher@62adae4b71dc474ddf8f794c476ebfe737a743ca`; distinct from the preceding checkpoint; not used by the reanalyzed main-table records |
| Dataset | HF `quentinll/lewm-reacher`, `reacher.tar.zst`, 23,750,614,946 bytes, LFS SHA256 `4ff2385e49712caa89f21b8e0a246e2614b621d3f22cf2d1224d845e879a1cc2`; metadata retained, archive not downloaded |
| Planner | CEM: 300 samples/iteration, 30 iterations, 30 elites; horizon five blocks, five actions/block; execute five blocks then replan; no changes |
| NGC graph | 5,000 training frames; mutual 15 neighbors; four query/goal anchors; excluded evaluation episodes under the published rule; no graph rebuilt here |
| Reanalyzed outcomes | All 54 main-table Reacher files, goal offsets 25/50/100, pair seeds 0/1/2, planner seeds 42/43/44; source hashes and exact pair metadata retained |

A newer stable-worldmodel checkout at `21446f1ede6d5284e981bd7b47f432b994e6d812` was also inspected for feasibility, but it is not substituted for the published runtime. Pinned runtime `dmcontrol.py` and `custom_tasks/reacher.py` were separately read. One wrapper step repeats the DMControl action twice; planner blocks count wrapper actions, not individual physics integration steps.

## Objective and protocol separation

The LeWM planner minimizes squared latent terminal distance. NGC replaces only the readout in the paired comparison. The evaluator asks whether both joint errors become smaller than 0.05 rad within the allowed episode. For the **NGC main protocol**, shoulder error is circular, starts already meeting the goal are removed, velocities start at zero, and the step budget is twice the published offset. Within each pair both costs receive the same model, observations, goal, graph-data eligibility and planner seeds.

The **original LeWM protocol** samples 50 pairs at offset 25, initializes recorded velocities and uses the native raw-coordinate shoulder criterion. NGC's Appendix C.1 reports that comparison separately. Do not subtract results across these protocols to claim a representation or cost gain. The circular criterion is an existing published alternative justified by rotational symmetry, not a modification made here.

## Strong comparators and information access

| Comparator | Information/knowledge | What can fairly be concluded here? |
|---|---|---|
| Frozen LeWM + NGC | Same images/actions/model as paired L2; additionally accesses an offline training-latent graph | Strongest directly relevant released comparator; outcomes audited |
| DINO-WM / PLDM | Pixel-based learned/pretrained representations; pretraining and dynamics-training budgets differ | Contemporary representation baselines reviewed; not rerun or declared matched by name alone |
| TD-MPC2 / cost-driven representations | Reward/value/cost supervision may exceed goal-image-only training; state versus pixel checkpoints differ | Necessary task-aware prior art; published DMC scores are not this goal-pose contract |
| Calibrated geometric vision + history estimator + MPC/visual servo | Same raw images/actions possible, but camera/arm priors and calibration labels must be shared/accounted for | Strong classical route; no matched implementation has been established/run in this phase |
| Full-state physical-model MPC/iLQR | True state and physics unavailable to the pixel planner | Evaluator-only upper-reference/diagnostic; not a fair deployable baseline |
| POD/balanced reduction | State/linear model and task-output information | Useful for appropriate high-dimensional linear physics, not a credible primary pixel-Reacher comparator |

## Feasibility and falsification

The [pre-execution contract](research/ApplicationBridge/BASELINE_CONTRACT.md) selected inexpensive outcome reanalysis and exact cost diagnostics because their inputs are complete. The live training/planning stack is not demonstrated CPU-feasible under 1,800 seconds: it targets CUDA, needs large image data and graph encodings, and each full CEM solve evaluates 45,000 predicted block transitions before batching effects. No CPU timing is extrapolated from the released GPU timing.

Falsification of a new representation-development rationale: a strong existing readout already meets the reported task, or apparent failure is explained by observation/task mismatch. The audited results largely satisfy this falsifier on Reacher. A remaining mathematical sensitivity issue is worth measuring, but its relevance on real latent clouds is not established. Missing candidate-level predictions and simulator replay prevent measuring prediction error, uncertainty coverage or classical-control comparisons from this outcome archive.
