# Full tutorial: InformationEfficientControl

50:45 · 10 chapters · 46 scenes · 122 mathematical display steps · Michael (`am_michael`) · 1080p / 30 fps.

[Watch](https://howardliyh.github.io/InformationEfficientControl/tutorial/) · [Illustrated transcript](https://howardliyh.github.io/InformationEfficientControl/tutorial/) · [Text transcript](../../site/tutorial/transcript.md) · [Downloads](https://github.com/HowardLiYH/InformationEfficientControl/releases/tag/full-tutorial-2026-12-06)

The tutorial explains the final study from task construction through latent prediction, NGC, CEM, repeated replanning, policy-conditioned continuation value, paired selection/assessment and uncertainty. It includes worked examples and the full results interpretation. It performs no new scientific experiment.

## Source and verification

- Research snapshot: `f15020048f5c7cea8de3d09df001a6875c7d7e4f`.
- [Narration and equations](production-source/source/iec.py).
- [Manim diagrams](production-source/iec_visuals.py) and [renderer](production-source/render.py).
- [Build instructions](production-source/BUILD.md).
- [Arithmetic, saved-table and source-contract checks](verification/mathematics-verification.json).
- [Equation and caption preflight](verification/preflight.json).
- [Static layout and animation-preflight review](verification/static-visual-review.json).
- [Media verification](verification/media-verification.json).
- [Resource verification](verification/resource-verification.json).
- [Measured timings](timing.json) and [release checksums](SHA256SUMS).

Sentence starts and ends use measured audio; subdivisions within long sentences are estimated. The final video contains visible English captions plus an optional additional subtitle track and native chapters. The local model and voice are pinned; no voice cloning, paid service or background music is used. Original instructional diagrams are not new physical rollouts and are not affiliated with 3Blue1Brown.

The renderer uses one process at a time, a bounded three-frame queue and one encoding thread. The prior scientific datasets, source implementations, original report and all earlier results are unchanged.
