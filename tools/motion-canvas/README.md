# Motion Canvas — Tool Notes

*Extracted from [`docs/research-code-animation.md`](../../docs/research-code-animation.md)*

---

## One-liner

TypeScript + generators + a real-time browser editor — "Manim for web devs" with frame-accurate voice-over sync.

## License + Maturity

MIT. Created by Aarthificial (Jacob). v3.17.2 (December 14, 2024). ~18.6k GitHub stars, 94 releases.
[motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas)

## Install on macOS 15 / arm64

```bash
# Bootstrap a new project (Node ≥ 18 required):
npm init @motion-canvas@latest my-scene
cd my-scene
npm install
npm start        # opens browser editor at localhost:9000

# Add to an existing Vite/TypeScript project:
npm install @motion-canvas/core @motion-canvas/2d
```

**Pitfalls:**
- Node 22+ recommended for best Vite compatibility.
- No native LaTeX — uses KaTeX via plugin; covers most display math.
- Keyframe data is stored in a JSON sidecar file — commit it alongside your `.tsx` sources.

## Strengths for Math/Stats Content

| Feature | Notes |
|---------|-------|
| Real-time editor | Instant visual feedback in browser; scrub any frame |
| Voice-over sync | Built-in audio track with frame-accurate waveform |
| Generator timing | `yield* shape().scale(2, 0.5)` is readable and precise |
| TypeScript | Refactor/autocomplete; type-safe scene graph |
| Web export | MP4 via WASM or PNG sequence; embeddable `<Player>` |
| Geometric shapes | `Circle`, `Ellipse`, `Rect`, `Line`, `Spline` built-in |

## Weaknesses

- No real LaTeX renderer — KaTeX is functional but not identical to a full TeX engine.
- No built-in 3D — integrate Three.js manually if needed.
- No `ImageMobject` equivalent for heatmaps — use `<Img>` with a canvas-drawn PNG buffer.
- Smaller ecosystem than Manim-CE for science/stats primitives.

## Darts Project Fit

**Good.** Animated covariance ellipse is clean with `<Ellipse>` and signal-driven `width`/`height`/`rotation`. The heatmap requires pre-rendering a NumPy image externally and importing it — workable but not seamless. Best choice if the output needs to be browser-embeddable or voice-over-synchronized.

## Notable Channels

- [Aarthificial's YouTube](https://www.youtube.com/@aarthificial) — game dev explainers
- [Hacker News discussion (Feb 2026)](https://news.ycombinator.com/item?id=47191043)

---

## Samples in This Folder

*(To be added by the implementation agent)*

- `hello-circle/` — basic scene with a circle growing from a point
- `covariance-ellipse/` — ellipse with animated principal axes
- `gaussian-heatmap/` — imported PNG heatmap with scene overlay
- `parametric-sweep/` — signal-driven sweep of aim position
