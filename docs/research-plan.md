# Research plan

## Goal

Build a curated toolbox of animation/visualization tools for technical-video explainers (3Blue1Brown-style), plus a concrete first project: the darts Monte Carlo explainer.

## Approach

1. **Parallel web research** by 6 Sonnet agents covering the field (code-driven animation frameworks, Python scientific viz, web-based interactive viz, reference channels, static math figures, darts-specific approaches).
2. **Local implementation** by Opus (this session) — install the most promising tools, render samples, document install friction.
3. **Living audit doc** (`STATUS.md`) updated after every step.
4. **Darts as forcing function** — once 3-4 tools have generic samples, build the same dartboard-heatmap scene in each so we can compare apples-to-apples for the actual video project.

## Research agent assignments

| Agent | Focus | Deliverable |
|-------|-------|-------------|
| 1 | Code-driven animation frameworks: Manim (Community + GL), Motion Canvas, Remotion, Theatre.js, Cavalry | `docs/research-code-animation.md` |
| 2 | Python scientific viz: matplotlib animation, plotly, bokeh, altair, vedo/pyvista, glumpy/vispy, moviepy | `docs/research-python-viz.md` |
| 3 | Web-based interactive viz: D3, Three.js, p5.js, Observable Plot, Vega-Lite, Svelte+D3 patterns, screen-record-to-video | `docs/research-web-viz.md` |
| 4 | Reference channels & their tooling: 3b1b, Reducible, Veritasium, Bartosz Ciechanowski, Quanta, Sebastian Lague, StatQuest, Distill.pub, Nicky Case | `docs/reference-channels.md` |
| 5 | Static high-quality math figures: TikZ/PGFPlots, Asymptote, Typst+CeTZ, matplotlib pgf backend, SVG hand-craft | `docs/research-static-figures.md` |
| 6 | Darts-specific visualization approaches: heatmaps, covariance ellipses, optimal-policy trajectories, dartboard rendering, prior art | `docs/research-darts-viz.md` |

## Selection criteria

When picking which tools to deeply invest in, weigh:
- **Output quality** (does it actually look like 3b1b?)
- **Authoring speed** (how fast to iterate on a 30-second scene)
- **Math-friendliness** (LaTeX rendering, vector geometry primitives, ease of plotting)
- **Install friction** (matters less for power tools, more for "I want this in my Python venv")
- **Fit for darts specifically** (heatmap-over-shape, smooth parametric sweeps)
