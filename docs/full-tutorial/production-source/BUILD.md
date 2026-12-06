# Rebuilding the full tutorial

This is educational production, not a scientific experiment launcher. The reference script is `source/iec.py`. It contains every spoken sentence, mathematical display, scene label and chapter source.

## Environment

The local production reuses Manim Community 0.19.0, Python 3.11, TeX Live 2025 with `latex`/`dvisvgm`, FFmpeg 8.1, Avenir Next, and the existing Kokoro 0.9.4 environment. Exact installed versions are exported with the release. Font and numerical-library differences can affect rendered pixels or voice waveforms.

Narration is the selected `am_michael` voice at speed 1.0. Model `hexgrad/Kokoro-82M`, revision `f3ff3571791e39611d31c381e3a41a3af07b4987`; voice SHA-256 `9a443b79a4b22489a5b0ab7c651a0bcd1a30bef675c28333f06971abbd47bd37`. No voice cloning, music, paid API or cloud rendering is used. The model cache must already contain those assets; production runs offline.

Set `MANIM_PYTHON` to your Manim environment's Python executable, `KOKORO_CACHE_DIR` to the pinned Hugging Face cache, and `FFMPEG_BIN` to your FFmpeg executable. Put LaTeX and dvisvgm on PATH. Run these steps sequentially from this directory:

```sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
# Use the Kokoro environment for narration.
python audio_build.py iec
# Use the Manim environment for equation exports and static checks.
"$MANIM_PYTHON" preflight.py
# Visually inspect output/review/sheets before rendering.
python build_video.py iec
python package.py iec
```

Manim's queue is bounded to three full-HD frames and its codec uses one thread. Do not use the older four-worker launcher from the other tutorial projects. The renderer and packaging guard at least 5 GiB of raw free space. Completed scene receipts are content-addressed for resumability. Caption boundaries are based on measured narration sentences; phrase subdivisions inside long sentences are estimated proportionally, not forced word alignment.

The complete MP4 contains burned English captions, an optional additional subtitle track, native chapter metadata and continuous normalized narration. The HTML transcript has locally compiled SVG equations and timestamp seek links. The publication workflow places videos in a versioned GitHub release, not in the Git working tree.

## Evidence boundary

Primary scientific snapshot: `f15020048f5c7cea8de3d09df001a6875c7d7e4f`. The final manuscript, source-context tables, code contracts and prior-art assessment are linked in `references.py`. All geometric cartoons, Gaussian search sketches and small arithmetic examples are labelled illustrations. Empirical numbers are read from the preserved final tables. The tutorial does not assert a new algorithm, a reliable average selector improvement, or that the experiment proves information loss in the encoder.

## Recheck the published tutorial

Run `python verify_math.py` from this directory inside the full repository to recompute the saved-table arithmetic and source-contract checks; this reads existing artifacts only. After rendering and packaging, run `python verify_media.py` to decode every video, check durations and caption ordering, and export actual frames for manual visual review. It uses FFmpeg and ffprobe on the recorded production paths. Adjust those executable paths for another platform. Keep these checks sequential with rendering.
