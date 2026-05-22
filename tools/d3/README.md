# D3.js

**Version:** 7.9.0 (ESM, last published ~2024; stable)
**License:** ISC
**Homepage:** [d3js.org](https://d3js.org/)
**npm:** `npm install d3`

---

## What it is

D3 (Data-Driven Documents) is the foundational JavaScript library for bespoke data visualization in the browser. It provides building blocks — scales, axes, layouts, shapes, geo projections, transitions — that you compose into any chart or diagram imaginable. The New York Times, The Guardian, and Washington Post run their data-journalism teams on it.

D3 does **not** prescribe chart types. You build geometry from data using selections (`d3.select`), scales (`d3.scaleLinear`), and generators (`d3.line`, `d3.arc`, `d3.contourDensity`).

---

## Setup on macOS 15 arm64 / Node 24

```bash
# Option A: npm
npm install d3

# Option B: pnpm
pnpm add d3

# Option C: no build step (CDN ESM — works in a plain HTML file)
# <script type="module">
#   import * as d3 from "https://cdn.jsdelivr.net/npm/d3@7.9.0/+esm";
# </script>
```

Vite project (recommended for articles):
```bash
pnpm create vite my-viz -- --template vanilla
cd my-viz && pnpm add d3 && pnpm dev
```

---

## Darts project fit

**Excellent.** The darts Monte Carlo explainer maps cleanly onto D3 primitives:

| Need | D3 tool |
|---|---|
| Dartboard sectors | `d3.arc()` |
| Gaussian scatter | `d3.randomNormal()` |
| Density heatmap | `d3.contourDensity()` |
| Covariance ellipse | SVG `<ellipse>` with D3 scales |
| σ slider | `<input type=range>` + `d3.transition()` |
| Color scale | `d3.scaleSequential(d3.interpolateYlOrRd)` |

Typical scene size: ~150–250 lines of JS, no bundler required for prototyping.

---

## Minimal example — animated Gaussian scatter

```html
<!DOCTYPE html>
<html>
<body>
<input id="sig" type="range" min="5" max="120" value="40">
<div id="vis"></div>
<script type="module">
import * as d3 from "https://cdn.jsdelivr.net/npm/d3@7.9.0/+esm";

const W = 600, H = 600, R = 170;
const svg = d3.select("#vis").append("svg")
  .attr("width", W).attr("height", H)
  .attr("viewBox", `${-W/2} ${-H/2} ${W} ${H}`);

// Dartboard
svg.append("circle").attr("r", R).attr("fill","#1a1a1a").attr("stroke","#555");
[107, 160, 170].forEach(r =>
  svg.append("circle").attr("r", r).attr("fill","none").attr("stroke","#333")
);

// 1-sigma covariance ellipse
const ellipse = svg.append("ellipse")
  .attr("fill","none").attr("stroke","cyan")
  .attr("stroke-width", 2).attr("stroke-dasharray","6 3");

function update(sigma) {
  const rng = d3.randomNormal(0, sigma);
  const pts = d3.range(600).map(() => ({ x: rng(), y: rng() }))
    .filter(p => Math.hypot(p.x, p.y) <= R);

  svg.selectAll("circle.dart")
    .data(pts).join("circle").attr("class","dart")
    .attr("cx", d => d.x).attr("cy", d => d.y).attr("r", 2.5)
    .attr("fill","tomato").attr("opacity", 0.6);

  ellipse.transition().duration(300)
    .attr("rx", sigma).attr("ry", sigma);
}

update(40);
d3.select("#sig").on("input", function(){ update(+this.value); });
</script>
</body>
</html>
```

---

## Recording to MP4

**Quick (macOS):** Open in browser, use OBS or Playwright `recordVideo`.

**Production (deterministic):** Use `puppeteer-capture` on Linux (Docker on Mac):
```bash
docker run --rm -v $(pwd):/work -w /work node:24 node capture.js
ffmpeg -i darts.webm -c:v libx264 -crf 18 -pix_fmt yuv420p darts.mp4
```

See [`docs/research-web-viz.md`](../../docs/research-web-viz.md) — Section 10 for the full workflow.

---

## Strengths / Weaknesses

**Strengths:** Total visual control; SVG stays crisp at any DPI; enormous community; excellent for interactive articles.

**Weaknesses:** Verbose data-join API; no built-in reactivity (pair with Svelte for articles); v7.9.0 is stable but quiet (last release ~2024).

---

## Notable users / showcases

- NYT Upshot — [nytimes.com/section/upshot](https://www.nytimes.com/section/upshot)
- D3 Graph Gallery — [d3-graph-gallery.com](https://d3-graph-gallery.com)
- Observable's D3 notebooks — [observablehq.com/@d3](https://observablehq.com/@d3)
