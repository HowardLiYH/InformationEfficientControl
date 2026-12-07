# InformationEfficientControl

## Can a Latent Planner Leave the Task Recoverable?

**Yuhao Li · A paired continuation study on PushT**

[Project page](https://howardliyh.github.io/InformationEfficientControl/) · [Paper](research/FinalStudy/paper.pdf) · [Final research package](research/FinalStudy/README.md) · [Full tutorial](https://howardliyh.github.io/InformationEfficientControl/tutorial/)

**Paper updated 6 December 2026.** [Read the revised paper](research/FinalStudy/paper.pdf) · [Revision details and previous version](research/FinalStudy/EDITORIAL_REVISION_20261206.md). The completed evidence and scientific conclusions are unchanged.

**Research status: complete.** This repository preserves the completed investigation of control-relevant representations, latent planning and policy-conditioned continuation. The final evidence supports heterogeneous consequences of changing a short-horizon decision. It does not establish a new deployable algorithm or a reliably positive average benefit of the continuation selector.

## Watch the full ground-up tutorial

[![Watch the full tutorial with chapters and captions](site/tutorial/poster.jpg)](https://howardliyh.github.io/InformationEfficientControl/tutorial/)

**50:45 · 10 chapters · Michael narration · Manim animation · English captions · 1080p.**

Start with the construction of the simulated tasks, then build the world-model and planning pipeline, derive continuation values and uncertainty, calculate worked examples, and interpret the completed evidence. Every displayed equation has a matching explanation in the illustrated transcript.

[Watch and read](https://howardliyh.github.io/InformationEfficientControl/tutorial/) · [Download full MP4](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/full-tutorial.mp4) · [Transcript](site/tutorial/transcript.md) · [SRT](site/tutorial/full-tutorial.srt) · [WebVTT](site/tutorial/full-tutorial.vtt) · [All video downloads](https://github.com/HowardLiYH/InformationEfficientControl/releases/tag/full-tutorial-2026-12-06) · [Production and verification](docs/full-tutorial/README.md)

<details>
<summary><strong>Chapters and individual downloads</strong></summary>

| Start | Chapter | Download |
| --- | --- | --- |
| [0:00](https://howardliyh.github.io/InformationEfficientControl/tutorial/?t=0.000) | The question: can the controller still finish? | [MP4](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-01.mp4) · [captions](site/tutorial/chapter-01.vtt) |
| [2:57](https://howardliyh.github.io/InformationEfficientControl/tutorial/?t=177.233) | Construct the task and define success | [MP4](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-02.mp4) · [captions](site/tutorial/chapter-02.vtt) |
| [8:12](https://howardliyh.github.io/InformationEfficientControl/tutorial/?t=491.933) | From pixels to a latent planning score | [MP4](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-03.mp4) · [captions](site/tutorial/chapter-03.vtt) |
| [13:19](https://howardliyh.github.io/InformationEfficientControl/tutorial/?t=799.233) | Search, guidance and repeated replanning | [MP4](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-04.mp4) · [captions](site/tutorial/chapter-04.vtt) |
| [18:49](https://howardliyh.github.io/InformationEfficientControl/tutorial/?t=1128.767) | Define policy-conditioned continuation value | [MP4](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-05.mp4) · [captions](site/tutorial/chapter-05.vtt) |
| [24:21](https://howardliyh.github.io/InformationEfficientControl/tutorial/?t=1460.800) | Design the two-bank comparison | [MP4](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-06.mp4) · [captions](site/tutorial/chapter-06.vtt) |
| [28:01](https://howardliyh.github.io/InformationEfficientControl/tutorial/?t=1680.733) | Selection bias and uncertainty, step by step | [MP4](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-07.mp4) · [captions](site/tutorial/chapter-07.vtt) |
| [34:58](https://howardliyh.github.io/InformationEfficientControl/tutorial/?t=2098.300) | Reconstruct the measured results | [MP4](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-08.mp4) · [captions](site/tutorial/chapter-08.vtt) |
| [40:41](https://howardliyh.github.io/InformationEfficientControl/tutorial/?t=2441.267) | Interpret controls, resource costs and limitations | [MP4](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-09.mp4) · [captions](site/tutorial/chapter-09.vtt) |
| [45:32](https://howardliyh.github.io/InformationEfficientControl/tutorial/?t=2731.567) | Connect the mathematics to control-oriented world models | [MP4](https://github.com/HowardLiYH/InformationEfficientControl/releases/download/full-tutorial-2026-12-06/chapter-10.mp4) · [captions](site/tutorial/chapter-10.vtt) |

</details>

Captions are burned into the picture; the MP4 also contains native chapter metadata and an optional additional English subtitle track. The project page provides browser playback, chapter seeking and searchable, source-linked equations. Worked illustrations are distinct from archived experimental observations.

## The scientific question

An action can improve a predicted terminal score while making subsequent completion difficult. We hold the physical context, goal, executed history and remaining deadline fixed; compare nominated executable prefixes; then assess the selected and reference prefixes under the same remaining controller on independent search streams.

The frozen visual model is LeWM; NGC supplies the geometric terminal score; the guided baseline initializes CEM with the released PRISM prior mean. This is an adaptation and assessment of existing components. The evaluator's exact-physics and continuation labels are privileged information, not inputs available to a deployable learned router.

## Findings and limits

| Comparison | Evidence | Interpretation |
| --- | --- | --- |
| Single-decision intervention | 20 active contexts; four changed decisions; 55 versus 34 hits over 320 paired assessment comparisons | +6.56 percentage points; conservative 95% finite-cohort interval **[−6.26, +14.36]**. Average benefit remains inconclusive. |
| Broad U/G reference | 120 sources × two seeds; guided 77/240, unguided 48/240 | Existing prior guidance helped on this source contract; this is a separate estimand and cohort. |
| Privileged mechanism controls | Exact endpoint scoring, physical search, horizon and feedback controls | Local recovery witnesses and mixed effects; no proof of encoder insufficiency or physical impossibility. |

The study is simulator-only. Historical checkpoint training exposure is uncertified. Source clustering, finite seeds, the post-launch resource amendment and separate Mac/T4 series remain explicit. The 1,656 primary job receipts are not 1,656 independent experimental units. The report is a technical manuscript, not presented here as peer-reviewed validation.

## Explore and reproduce

- [Paper and editable sources](research/FinalStudy/README.md): manuscript, interview talk, technical talk and numerical closeout.
- [Foundations and worked examples](research/FinalStudy/INTERVIEW_STUDY_GUIDE.md).
- [Claim-to-evidence review](research/FinalStudy/CLAIMS_AND_REVIEW.md) and [mathematical audit](research/FinalStudy/MATHEMATICAL_AUDIT.md).
- [Prior art and research history](research/FinalStudy/PRIOR_ART_AND_HISTORY.md).
- [Scientific production closeout](research/IntegratedStudy/T4Production/PRODUCTION_CLOSEOUT.md).
- [Offline table and report reproduction](research/FinalStudy/README.md#reproduction).
- [Tutorial source, checks and reproducibility](docs/full-tutorial/README.md).

## Historical evidence

The [previous README, preserved verbatim](README-HISTORY-2026-12-06.md), records earlier investigation phases, authorizations and platform decisions. Its running/paused statuses and private-repository descriptions are historical. All prior implementations, results and reproducibility artifacts remain preserved. This publication adds educational presentation and does not reopen scientific experiments.
