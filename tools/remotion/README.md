# Remotion — Tool Notes

*Extracted from [`docs/research-code-animation.md`](../../docs/research-code-animation.md)*

---

## One-liner

React components + CSS + D3 = programmatic video; best when your content already lives in a React/web stack.

## License + Maturity

Source-available (not fully open-source). Free for individuals / companies ≤ 3 employees. Company license from $100/month (4 seats). v4.0.464, actively updated daily as of May 2026.
[remotion-dev/remotion](https://github.com/remotion-dev/remotion) | [License details](https://www.remotion.dev/docs/license)

## Install on macOS 15 / arm64

```bash
# Bootstrap a new Remotion project:
npx create-video@latest

# Or add to an existing React project:
npm install remotion @remotion/cli

# Preview in browser:
npx remotion studio

# Render to MP4:
npx remotion render src/index.ts HelloWorld out/video.mp4
```

**Pitfalls:**
- Rendering uses headless Chromium — ensure it's available (auto-downloaded by Remotion on first render).
- For cloud/CI rendering, use `@remotion/lambda` (AWS Lambda) or `@remotion/cloudrun` (GCP).
- Commercial teams must review the license before shipping; the free tier covers solo devs generously.
- No built-in LaTeX — use the `katex` npm package with `dangerouslySetInnerHTML`.

## Strengths for Math/Stats Content

| Feature | Notes |
|---------|-------|
| Heatmaps | `<canvas>` + D3 color scales (`d3-scale-chromatic`) render naturally |
| Data-driven | Pass JSON props; vary output per data record |
| React ecosystem | Use Recharts, visx, D3, Victory directly in video frames |
| CSS animations | Reuse web CSS transitions; `interpolate()` for frame-based tweening |
| Web output | Embed as interactive `<Player>` component in a React app |
| `interpolate()` | Manim-like frame-to-value mapping built into the core API |

## Weaknesses

- No Manim-style geometric construction animations (no `Create`, `Write`, etc.).
- LaTeX via KaTeX is functional but not as polished as a real TeX engine.
- Render speed (headless Chrome) is slower than GPU-accelerated alternatives for complex scenes.
- License is source-available, not fully OSS.

## Darts Project Fit

**Strong for heatmaps.** A canvas element with D3 `interpolateInferno` coloring is natural React code. The covariance ellipse maps to an SVG `<ellipse>` with `rx`/`ry`/`transform` driven by `interpolate()`. Weaker for 3Blue1Brown-style geometric proofs — there are no built-in construction animations. Best choice if the final output lives on a web page.

## Notable Channels / Showcases

- [Remotion Showcase](https://www.remotion.dev/showcase/) — GitHub Unwrapped, Spotify Wrapped clones, F1 graphics, basketball trackers
- [Jonny Burger (creator) on YouTube](https://www.youtube.com/@JonnyBurger)

---

## Samples in This Folder

*(To be added by the implementation agent)*

- `hello-world/` — minimal composition with `<AbsoluteFill>` and `interpolate`
- `gaussian-heatmap/` — canvas-drawn 2D Gaussian with animated sigma, D3 color scale
- `covariance-ellipse/` — SVG ellipse with animated `rx`, `ry`, rotation
- `dartboard-heatmap/` — expected-score heatmap over a dartboard SVG mask
