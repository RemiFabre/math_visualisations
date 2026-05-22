# Manim Community (manim-ce) — Tool Notes

*Extracted from [`docs/research-code-animation.md`](../../docs/research-code-animation.md)*

---

## One-liner

The de-facto standard for 3Blue1Brown-style math explainer videos in Python — geometric primitives, LaTeX, and smooth camera work out of the box.

## License + Maturity

MIT. v0.20.1 released February 27, 2026. Python ≥ 3.11. ~26k GitHub stars.
[ManimCommunity/manim](https://github.com/ManimCommunity/manim)

## Install on macOS 15 / arm64

```bash
# 1. System dependencies
brew install ffmpeg py-cairo pango scipy
# LaTeX — BasicTeX is lighter than full MacTeX (~6 GB):
brew install --cask basictex
sudo tlmgr update --self && sudo tlmgr install \
  standalone preview doublestroke relsize fundus-calligra \
  wasysym physics dvisvgm dvipng wasy cm-super babel-english

# 2. Python package (in a venv)
python3 -m venv .venv && source .venv/bin/activate
pip install manim

# 3. Smoke test
manim --version
```

**Pitfalls:**
- `cairocffi` fails on arm64 if `pkg-config` cannot find `cairo` — run `brew install pkg-config` first.
- Use a native arm64 Python (python.org or `pyenv`), not Rosetta.
- BasicTeX misses packages — the `tlmgr` line above covers most Manim needs.

## Strengths for Math/Stats Content

| Feature | Notes |
|---------|-------|
| LaTeX | `MathTex(r"\sigma^2")` via real LaTeX engine |
| Parametric curves | `ParametricFunction(lambda t: ..., t_range=[0, TAU])` |
| Heatmaps | `ImageMobject(numpy_array)` or `GradientImageFromArray` |
| Geometric primitives | `Circle`, `Ellipse`, `Polygon`, `Arrow`, `NumberPlane`, `Axes` |
| Camera moves | `self.camera.frame.animate.move_to(...)`, `ZoomedScene` |
| 3D | `ThreeDScene`, `Surface`, `ParametricSurface` |

## Weaknesses

- Slow render feedback loop (10–30 min for a 60-second 1080p/60fps scene).
- No live scrubbing — iterate in `-pql` (low quality) mode.
- 3D shading/lighting weaker than ManimGL's OpenGL renderer.

## Darts Project Fit

**Excellent.** `ImageMobject` renders a NumPy heatmap over any background; `ParametricFunction` + `ValueTracker` drive the covariance ellipse sweep as precision varies; `MathTex` annotates formulae. Render bottleneck is manageable with low-quality preview workflow.

## Notable Channels

- [3Blue1Brown](https://www.youtube.com/@3blue1brown)
- [Reducible](https://www.youtube.com/@Reducible)
- [vcubingX](https://www.youtube.com/@vcubingx)
- [The Bright Side of Mathematics](https://www.youtube.com/@brightsideofmaths)
- [Made with Manim feed](https://www.manim.community/awesome/)

---

## Samples in This Folder

*(To be added by the implementation agent)*

- `hello_latex.py` — `MathTex` and `Write` animation
- `covariance_ellipse.py` — animated covariance ellipse via `ParametricFunction`
- `gaussian_heatmap.py` — 2D Gaussian rendered as `ImageMobject` over a dartboard outline
- `parametric_sweep.py` — `ValueTracker`-driven sweep of optimal aim point
