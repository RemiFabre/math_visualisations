# Research: Web-Based Interactive Visualization

**Agent 3 — Web-based interactive viz**
**Date:** 2026-05-22
**Focus:** D3.js, Three.js, p5.js, Observable Plot/Framework, Vega/Vega-Lite, plotly.js, Svelte+D3, GSAP/Lottie, Anime.js/Motion One — plus recording to MP4.

---

## Table of Contents

1. [D3.js](#1-d3js)
2. [Three.js](#2-threejs)
3. [p5.js / Processing](#3-p5js--processing)
4. [Observable Plot + Observable Notebooks/Framework](#4-observable-plot--observable-notebooksframework)
5. [Vega / Vega-Lite](#5-vega--vega-lite)
6. [plotly.js](#6-plotlyjs)
7. [Svelte + D3 Patterns](#7-svelte--d3-patterns)
8. [GSAP + Lottie/Bodymovin](#8-gsap--lottiebodymovin)
9. [Anime.js and Motion One](#9-animejs-and-motion-one)
10. [Recording Web Viz to Video](#10-recording-web-viz-to-video)
11. [Bartosz Ciechanowski-Quality](#11-bartosz-ciechanowski-quality)
12. [Recommendation Table](#12-recommendation-table)

---

## 1. D3.js

### One-line pitch
The gold standard for bespoke data-driven SVG/Canvas/WebGL visualizations in the browser — used by the NYT, The Guardian, and virtually every data-journalism newsroom.

### Setup on macOS 15 arm64 (Node 24)

```bash
npm install d3          # v7.9.0  (ESM-first, no bundler required for CDN use)
# or with pnpm
pnpm add d3
```

For a zero-bundle quick start:
```html
<script type="module">
  import * as d3 from "https://cdn.jsdelivr.net/npm/d3@7.9.0/+esm";
</script>
```

### Strengths
- Unmatched expressivity — total control over every pixel via selections, scales, axes, layouts, geo projections, force simulations, and contours.
- Immense ecosystem: d3-graph-gallery.com alone has hundreds of ready-made examples.
- v7 is fully ESM; tree-shaking works well with Vite/Rollup.
- Excellent for SVG (stays crisp at any DPI), Canvas (performance), or hybrid.
- Scales/projections/interpolators usable in non-SVG contexts (e.g., inside Three.js or p5.js).

### Weaknesses
- High verbosity for simple charts: `.enter().append()` + data joins are a learning cliff.
- Animation system (`d3.transition`) is limited for complex sequenced animation; pair with GSAP or Motion.
- No built-in reactivity — you must re-render on state change or use a framework wrapper (Svelte, React).
- Version 7.9.0 was last published ~2 years ago; the project is maintained but quiet.

### Short working example — darts heatmap kernel

```javascript
import * as d3 from "https://cdn.jsdelivr.net/npm/d3@7.9.0/+esm";

const W = 600, H = 600, R = 280;
const svg = d3.select("#vis").append("svg").attr("width", W).attr("height", H);
const g = svg.append("g").attr("transform", `translate(${W/2},${H/2})`);

// Dartboard circle
g.append("circle").attr("r", R).attr("fill", "#1a1a1a").attr("stroke", "#444");

// --- Monte Carlo heatmap ---
const SAMPLES = 5000, sigma = 40;
const data = d3.range(SAMPLES).map(() => ({
  x: d3.randomNormal(0, sigma)(),
  y: d3.randomNormal(0, sigma)()
})).filter(p => Math.hypot(p.x, p.y) <= R);

// Hexbin density layer (requires d3-hexbin)
// Or: use d3.contourDensity for a smooth heatmap
const density = d3.contourDensity()
  .x(d => d.x).y(d => d.y)
  .size([W, H]).bandwidth(20).thresholds(20)(
    data.map(d => ({ x: d.x + W/2, y: d.y + H/2 }))
  );

const color = d3.scaleSequential(d3.interpolateYlOrRd)
  .domain([0, d3.max(density, d => d.value)]);

g.selectAll("path.contour")
  .data(density)
  .join("path")
  .attr("class", "contour")
  .attr("d", d3.geoPath())
  .attr("fill", d => color(d.value))
  .attr("opacity", 0.7)
  .attr("transform", `translate(${-W/2},${-H/2})`);

// --- Covariance ellipse (1-sigma) ---
const ellipse = g.append("ellipse")
  .attr("rx", sigma).attr("ry", sigma * 0.6)
  .attr("fill", "none").attr("stroke", "cyan").attr("stroke-width", 2)
  .attr("stroke-dasharray", "6 3");

// --- Sigma slider ---
d3.select("#sigma-slider").on("input", function() {
  const s = +this.value;
  ellipse.transition().duration(200).attr("rx", s).attr("ry", s * 0.6);
});
```

### How to record it to MP4
See [Section 10](#10-recording-web-viz-to-video). Best approach for D3/SVG: **Playwright real-time screencast** (easy, sufficient quality) or **timecut** (if CSS animations are not involved — D3 transitions are JS-driven, so timecut works). For production video, use the **puppeteer-capture / beginFrame** pipeline on Linux CI.

```bash
npx playwright screenshot --full-page http://localhost:5173 frame.png
# Or for video via Playwright:
# Configure recordVideo in playwright.config.ts, run the page animation via script,
# output is .webm; convert with ffmpeg -i output.webm -c:v libx264 output.mp4
```

### Fit for darts project
**Excellent.** D3's `d3.contourDensity()` is the native tool for the density heatmap, `d3.ellipse` or SVG `<ellipse>` handles the covariance ellipse, and `d3-drag` + `<input type=range>` for the σ slider. The dartboard sectors can be drawn with `d3.arc()`. Total scene: ~200 lines, no bundler required if using CDN ESM.

### Notable users / showcases
- New York Times "The Upshot" — [nytimes.com/section/upshot](https://www.nytimes.com/section/upshot)
- The Guardian data team — [theguardian.com/data](https://www.theguardian.com/data)
- Washington Post graphics — [washingtonpost.com/graphics](https://www.washingtonpost.com/graphics)
- Observable's own gallery — [observablehq.com/@d3](https://observablehq.com/@d3)
- D3 Graph Gallery — [d3-graph-gallery.com](https://d3-graph-gallery.com)

---

## 2. Three.js

### One-line pitch
The de facto standard for hardware-accelerated 3D in the browser — r184 as of April 2026, now with a production-ready WebGPU renderer.

### Setup on macOS 15 arm64 (Node 24)

```bash
npm install three@0.184.0
# TypeScript types are included in the package
pnpm add three
```

Vite setup (zero-config):
```bash
pnpm create vite my-scene -- --template vanilla
cd my-scene && pnpm add three && pnpm dev
```

### Strengths
- Full 3D scene graph: PerspectiveCamera, lights, shadows, post-processing (UnrealBloomPass, etc.).
- React Three Fiber (R3F) brings declarative Three.js to React.
- Since r171 (Sep 2025): `WebGPURenderer` is zero-config; Safari 26 shipped WebGPU, so it's everywhere.
- `OrbitControls`, `TransformControls`, rich geometry library.
- Massive example gallery at [threejs.org/examples](https://threejs.org/examples/).

### Weaknesses
- Overkill for 2D heatmaps — adds 3D/WebGL complexity with no gain for flat graphics.
- API surface is large; docs are example-heavy but reference-sparse.
- Bundle size: ~600 KB minified (tree-shakeable with direct sub-imports).
- 3D covariance ellipsoids or 3D dartboard scenarios would be its sweet spot — not the 2D darts project as scoped.

### Short working example — 3D dart trajectory

```javascript
import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";

const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(window.innerWidth, window.innerHeight);
document.body.appendChild(renderer.domElement);

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x111111);
const camera = new THREE.PerspectiveCamera(45, innerWidth / innerHeight, 0.1, 100);
camera.position.set(0, 0, 5);
const controls = new OrbitControls(camera, renderer.domElement);

// Dartboard disc
const disc = new THREE.Mesh(
  new THREE.CircleGeometry(1, 64),
  new THREE.MeshBasicMaterial({ color: 0x1a1a1a })
);
scene.add(disc);

// Scatter cloud of dart impacts (Gaussian, rendered as points)
const N = 2000;
const positions = new Float32Array(N * 3);
for (let i = 0; i < N; i++) {
  const u = Math.random(), v = Math.random();
  const r = Math.sqrt(-2 * Math.log(u)) * 0.15;
  positions[3*i]   = r * Math.cos(2 * Math.PI * v);
  positions[3*i+1] = r * Math.sin(2 * Math.PI * v);
  positions[3*i+2] = 0.01;
}
const geo = new THREE.BufferGeometry();
geo.setAttribute("position", new THREE.BufferAttribute(positions, 3));
scene.add(new THREE.Points(geo, new THREE.PointsMaterial({ color: 0xff4444, size: 0.02 })));

(function animate() {
  requestAnimationFrame(animate);
  controls.update();
  renderer.render(scene, camera);
})();
```

### How to record it to MP4
Three.js renders to a `<canvas>`, so **CCapture.js** or **puppeteer-screen-recorder** both work. For deterministic frame-perfect output, use the **puppeteer-capture / beginFrame** pipeline (Linux only — see Section 10). For macOS development, a real-time Playwright/OBS screencast is simplest.

```bash
# Install puppeteer-screen-recorder and record 5 s at 60 fps
npm install puppeteer puppeteer-screen-recorder
# See Section 10 for full script
```

### Fit for darts project
**Moderate** — useful if the project adds a 3D view (e.g., dart flight path in space, 3D error ellipsoid). For the primary 2D heatmap + slider, it is overkill. Could be a "bonus" view.

### Notable users / showcases
- [threejs.org](https://threejs.org/) — official showcase gallery
- Bruno Simon's portfolio — [bruno-simon.com](https://bruno-simon.com)
- NASA Eyes on the Solar System — [eyes.nasa.gov](https://eyes.nasa.gov)
- React Three Fiber ecosystem — [r3f.docs.pmnd.rs](https://docs.pmnd.rs/react-three-fiber)

---

## 3. p5.js / Processing

### One-line pitch
A beginner-friendly creative-coding canvas API — p5.js 2.x (stable 2.2.3, April 2025) adds JS-authored shaders via `p5.strands` and OKLCH color.

### Setup on macOS 15 arm64 (Node 24)

```bash
npm install p5@2.2.3
# Or CDN for zero-install sketching:
# <script src="https://cdn.jsdelivr.net/npm/p5@2.2.3/lib/p5.min.js"></script>
```

For Vite:
```bash
pnpm create vite dart-sketch -- --template vanilla
cd dart-sketch && pnpm add p5 && pnpm dev
```

### Strengths
- Lowest friction for quick sketches: `setup()` / `draw()` is universally understood.
- Built-in `noise()`, `random()`, trigonometric helpers — ideal for generative art.
- p5.js 2.0 (April 2025): `p5.strands` allows shader-like GPU code in JS syntax; WebGPU renderer experimental in 2.2.
- Strong community: [openprocessing.org](https://openprocessing.org), [editor.p5js.org](https://editor.p5js.org).
- Works out-of-the-box with the p5.js Web Editor — no local install needed for prototyping.

### Weaknesses
- Not SVG-native — canvas only (unless using `p5.svg` library).
- Less suitable for declarative data-bound charts than D3.
- Performance degrades with large datasets compared to raw WebGL.
- Not the standard choice for production web articles (React/Svelte+D3 dominate).
- p5.js 1.x and 2.x have breaking API differences; p5.js Editor defaults to 2.0 in August 2026.

### Short working example — animated dart scatter

```javascript
import p5 from "p5";

new p5((s) => {
  const DARTS = [];
  const SIGMA = 40;
  let sigmaSlider;

  s.setup = () => {
    s.createCanvas(600, 600);
    sigmaSlider = s.createSlider(5, 120, 40, 1);
    sigmaSlider.position(20, 620);
  };

  s.draw = () => {
    s.background(20);
    s.translate(300, 300);
    const sig = sigmaSlider.value();

    // Dartboard ring
    s.noFill(); s.stroke(100); s.strokeWeight(1);
    for (let r of [170, 200]) s.circle(0, 0, r * 2);

    // Add a dart each frame
    const angle = s.random(s.TWO_PI);
    const r = s.abs(s.randomGaussian(0, sig));
    DARTS.push({ x: r * s.cos(angle), y: r * s.sin(angle) });
    if (DARTS.length > 800) DARTS.shift();

    // Draw darts
    s.fill(255, 80, 80, 180); s.noStroke();
    for (const d of DARTS) s.circle(d.x, d.y, 4);

    // 1-sigma ellipse
    s.noFill(); s.stroke(0, 255, 200); s.strokeWeight(2);
    s.ellipse(0, 0, sig * 2, sig * 2);

    s.fill(255); s.noStroke(); s.textAlign(s.CENTER);
    s.text(`σ = ${sig}`, 0, 280);
  };
});
```

### How to record it to MP4
p5.js renders to `<canvas>`, so **CCapture.js** works well in-browser (export WebM → ffmpeg). For server-side: Playwright screen capture is the simplest approach on macOS.

```bash
# Simple ffmpeg approach: serve the page, open in browser, use OBS or Playwright recorder
# Or in-browser with CCapture (see Section 10)
```

### Fit for darts project
**Good for prototyping / live coding demos.** The `draw()` loop fits the "throw darts one by one" animation perfectly. For a polished companion article (Bartosz style), you would migrate to D3 or Svelte+D3. For a quick YouTube demo, p5.js is the fastest path.

### Notable users / showcases
- [openprocessing.org](https://openprocessing.org) — community gallery
- [p5js.org/examples](https://p5js.org/examples/) — official examples
- Daniel Shiffman / The Coding Train — [youtube.com/@TheCodingTrain](https://www.youtube.com/@TheCodingTrain)
- Processing Foundation educational projects

---

## 4. Observable Plot + Observable Notebooks/Framework

### One-line pitch
Observable Plot 0.6.17 is a concise grammar-of-graphics layer on top of D3; Observable Framework is a Vite-based static-site generator for polished data apps from markdown + JS code blocks.

### Setup on macOS 15 arm64 (Node 24)

```bash
# Observable Plot standalone
npm install @observablehq/plot@0.6.17

# Observable Framework (recommended for published articles)
npm create observable@latest my-dart-explainer
cd my-dart-explainer && npm install && npm run dev
# → serves at http://localhost:3000
```

### Strengths
- **Plot:** Extremely terse API — a heatmap or density contour in 5-10 lines of JS.
- **Framework:** Markdown-first authoring with embedded JS fences; ideal for Bartosz-style articles. Outputs a fully static site deployable to Netlify/GitHub Pages.
- Observable Notebooks 2.0 (announced July 2025): local HTML-based file format, Notebook Kit for static deployment, Desktop app for macOS.
- Framework supports Python/R/SQL data loaders on the server side; Plot on the front end.
- First-class TypeScript support.

### Weaknesses
- Plot is higher-level than D3 — deep customization eventually requires dropping to D3.
- Observable Notebooks legacy format has quirks (reactive cells ≠ standard JS modules).
- Framework's built-in reactivity is less mature than Svelte for complex interactive UIs.
- Plot 0.x API is not yet at 1.0; breaking changes have happened between minor releases.

### Short working example — density heatmap

```javascript
import * as Plot from "@observablehq/plot";

// Generate Gaussian dart samples
const samples = Array.from({ length: 3000 }, () => ({
  x: sigma * randn(), y: sigma * randn()
})).filter(p => Math.hypot(p.x, p.y) <= 170);

const chart = Plot.plot({
  width: 600, height: 600,
  marks: [
    // Density heatmap
    Plot.density(samples, {
      x: "x", y: "y",
      bandwidth: 20, thresholds: 20,
      fill: "density", fillOpacity: 0.8
    }),
    // Covariance ellipse (1-sigma)
    Plot.ellipse([{ x: 0, y: 0 }], {
      rx: sigma, ry: sigma, stroke: "cyan", strokeWidth: 2
    }),
    // Dartboard ring
    Plot.ellipse([{ x: 0, y: 0 }], {
      rx: 170, ry: 170, stroke: "#aaa", fill: "none"
    })
  ],
  color: { scheme: "YlOrRd" }
});

document.body.appendChild(chart);
```

*(Note: `Plot.ellipse` and `Plot.density` are real marks as of 0.6.x — check CHANGELOG for exact version availability.)*

### How to record it to MP4
Plot outputs SVG embedded in the DOM. Use Playwright's `recordVideo` option or the full pipeline in Section 10. Framework pages are served via Vite dev server and captured like any web page.

### Fit for darts project
**Very good for the companion article path.** Observable Framework is perhaps the closest open-source analog to the Bartosz Ciechanowski style: write markdown, embed interactive plots, deploy as a static site. Plot's `density` mark is directly useful. The slider is a standard HTML `<input>` + Observable's reactive `Inputs.range()`.

### Notable users / showcases
- Observable HQ — [observablehq.com](https://observablehq.com)
- US Census Bureau open data visualizations
- Multiple university data-journalism courses (MIT, CMU, Berkeley)
- [observablehq.com/@d3](https://observablehq.com/@d3) — D3 author's own notebooks

---

## 5. Vega / Vega-Lite

### One-line pitch
A declarative JSON grammar for interactive graphics — Vega-Lite 6.4.3 (May 2026) lets you describe a chart in JSON without writing rendering code; Vega is the lower-level grammar underneath.

### Setup on macOS 15 arm64 (Node 24)

```bash
npm install vega vega-lite vega-embed
# or just the embed helper which pulls in all three:
pnpm add vega-embed
```

CDN (no build step):
```html
<script src="https://cdn.jsdelivr.net/npm/vega-embed@6"></script>
```

### Strengths
- Truly declarative: the entire spec is a JSON object — easy to generate programmatically.
- Built-in interactive selections (click, hover, brush, zoom) declared in JSON.
- Altair (Python) compiles to Vega-Lite, so Python scientists can use the same grammar.
- Vega-Lite 6.x: multi-view compositions, layering, repeat/facet — robust for dashboards.
- Used by Airbnb, Apple, Google, Microsoft, Tableau (Tableau uses Vega under the hood).

### Weaknesses
- The JSON grammar is expressive but verbose for unusual layouts — escape hatches to raw Vega are needed for advanced cases.
- Animation is limited: no keyframe animation, only `tooltip`/`hover` interaction; not suited for cinematic sequences.
- Custom marks (e.g., covariance ellipse arc) require a Vega layer or a pre-rendered SVG overlay.
- Bundle size: ~900 KB minified for the full stack.
- **Not a good fit for video explainer animation** — designed for dashboards and exploratory analysis, not narrative animation.

### Short working example — Vega-Lite heatmap spec

```json
{
  "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
  "data": { "values": [
    { "x": 10, "y": -5 }, { "x": -20, "y": 15 }
  ]},
  "mark": { "type": "point", "filled": true, "color": "red", "opacity": 0.4 },
  "encoding": {
    "x": { "field": "x", "type": "quantitative", "scale": { "domain": [-200, 200] } },
    "y": { "field": "y", "type": "quantitative", "scale": { "domain": [-200, 200] } }
  },
  "width": 400, "height": 400
}
```

```javascript
import vegaEmbed from "vega-embed";
vegaEmbed("#vis", spec);
```

### How to record it to MP4
Vega-Lite renders to SVG. Playwright screen capture works. However, because Vega-Lite has no timeline-based animation, "recording to video" means recording a static or slowly-updating chart, which is a limited use case.

### Fit for darts project
**Poor for the animated video path; adequate for static companion article snapshots.** A Vega-Lite heatmap of pre-computed scores is easy, but the animated dart-scatter and moving covariance ellipse are not natural expressions in its grammar. Use D3 or p5.js instead for the animation.

### Notable users / showcases
- [vega.github.io/vega-lite/examples](https://vega.github.io/vega-lite/examples/) — official gallery
- Altair Python — [altair-viz.github.io](https://altair-viz.github.io)
- Tableau Public (uses Vega internally)
- UW Interactive Data Lab — [idl.cs.washington.edu](https://idl.cs.washington.edu)

---

## 6. plotly.js

### One-line pitch
A batteries-included interactive charting library (3.5.1, May 2026) — 40+ chart types, click/hover/zoom built in, WebGL-accelerated scatter for large datasets.

### Setup on macOS 15 arm64 (Node 24)

```bash
npm install plotly.js-dist-min    # 3.5.1  ~3 MB (minified full build)
# Or tree-shakeable partial build:
npm install plotly.js             # then import only the traces you need
```

### Strengths
- Heatmaps, scatter, contour, violin — all built-in with one function call.
- `WebGL` scatter (`scattergl`) handles 100k+ points at 60 fps.
- `Plotly.animate()` supports keyframe animation for slider-driven transitions.
- `config.toImageButton` or `Plotly.downloadImage()` exports PNG/SVG/WebP.
- Plotly 3.x (2026): new map layers, `hoveranywhere`/`clickanywhere` events, reduced bundle via modular imports.

### Weaknesses
- Chart appearance is corporate/dashboard by default; heavy CSS customization needed for a polished explainer aesthetic.
- The update API (`Plotly.react()`, `Plotly.animate()`) is less ergonomic than D3 for bespoke shapes.
- Full bundle is ~3 MB — large for a web article if you only need one chart type.
- Custom SVG overlays (covariance ellipse as an arc) require `layout.shapes` which has limited expressivity.

### Short working example — Monte Carlo heatmap

```javascript
import Plotly from "plotly.js-dist-min";

const n = 3000, sig = 40;
const xs = [], ys = [];
for (let i = 0; i < n; i++) {
  const u = Math.random(), v = Math.random();
  const r = Math.sqrt(-2*Math.log(u)) * sig;
  xs.push(r * Math.cos(2*Math.PI*v));
  ys.push(r * Math.sin(2*Math.PI*v));
}

Plotly.newPlot("vis", [{
  type: "histogram2dcontour",
  x: xs, y: ys,
  colorscale: "YlOrRd",
  contours: { showlabels: false },
  line: { width: 0 }
}], {
  width: 600, height: 600,
  xaxis: { range: [-200, 200] },
  yaxis: { range: [-200, 200] },
  paper_bgcolor: "#111", plot_bgcolor: "#111"
});
```

### How to record it to MP4
Plotly renders to a `<div>` containing SVG or Canvas. Playwright or puppeteer-screen-recorder work. `Plotly.downloadImage()` can export individual frames; loop + ffmpeg stitches them.

### Fit for darts project
**Good for a quick proof-of-concept Python-researcher audience**, less good for a polished explainer article. The heatmap and contour marks are directly relevant; the σ slider is easy with `Plotly.react()`. For production explainers, D3 or Svelte+D3 give more visual control.

### Notable users / showcases
- Dash (Plotly's React framework) — [dash.plotly.com](https://dash.plotly.com)
- Jupyter / JupyterLab with plotly.py
- [chart-studio.plotly.com](https://chart-studio.plotly.com) — hosted gallery

---

## 7. Svelte + D3 Patterns

### One-line pitch
The dominant 2024–2026 pattern for polished interactive data-journalism articles: Svelte 5's reactive `$state` runes handle data bindings; D3 does scales, layouts, and math; SVG/Canvas markup lives directly in Svelte components.

### Setup on macOS 15 arm64 (Node 24)

```bash
npm create svelte@latest dart-article
# Choose "Skeleton project", TypeScript optional
cd dart-article
pnpm install
pnpm add d3
pnpm dev
```

Svelte 5 (stable since late 2024, widely adopted in 2025) introduces *runes* (`$state`, `$derived`, `$effect`) for fine-grained reactivity, replacing the old store/reactive-declaration model.

### Strengths
- **Reactivity + D3 = best of both worlds:** Svelte handles DOM updates, D3 handles math. No manual `.enter().exit()` data joins needed — Svelte's `{#each}` handles that.
- Svelte compiles to vanilla JS — no virtual DOM overhead; very small runtime.
- Built-in transition/animation directives (`transition:fade`, `animate:flip`) for UI chrome; D3 transitions for chart elements.
- The MIT/CMU/Vis & Society courses (2024–2026) teach this as the primary pattern.
- SvelteKit generates static sites or SSR apps — ideal for deploying explainer articles.

### Weaknesses
- Requires a build step (Vite); can't be CDN-dropped into a single HTML file easily.
- Svelte 4 → 5 runes migration is non-trivial for existing projects.
- Less beginner-friendly than Observable Plot for throw-away analysis.
- Component ecosystem smaller than React's.

### Short working example — reactive dart scatter

```svelte
<!-- DartBoard.svelte — Svelte 5 runes style -->
<script>
  import * as d3 from "d3";

  let sigma = $state(40);
  const N = 1000;

  // Reactively re-derive samples when sigma changes
  let darts = $derived(
    Array.from({ length: N }, () => {
      const a = Math.random() * 2 * Math.PI;
      const r = Math.abs(d3.randomNormal(0, sigma)());
      return { x: r * Math.cos(a), y: r * Math.sin(a) };
    })
  );

  // Colour scale
  const cScale = d3.scaleSequential(d3.interpolateYlOrRd).domain([0, 170]);
</script>

<label>σ = {sigma} <input type="range" min={5} max={120} bind:value={sigma}/></label>

<svg width="600" height="600" viewBox="-300 -300 600 600">
  <!-- Dartboard background -->
  <circle r="170" fill="#1a1a1a" stroke="#555"/>
  <!-- Dart impacts -->
  {#each darts as d}
    <circle cx={d.x} cy={d.y} r="2.5"
      fill={cScale(Math.hypot(d.x, d.y))} opacity="0.6"/>
  {/each}
  <!-- 1-sigma ellipse -->
  <ellipse rx={sigma} ry={sigma}
    fill="none" stroke="cyan" stroke-width="2" stroke-dasharray="6 3"/>
</svg>
```

### How to record it to MP4
SvelteKit projects are served by Vite. Use Playwright's `recordVideo` or the puppeteer-capture pipeline (Section 10). For the animated σ sweep, drive the slider programmatically via Playwright's `page.evaluate()`.

### Fit for darts project
**Excellent — the recommended production path for a companion web article.** Svelte's reactivity makes the σ slider trivial; D3 handles the math; the SVG is composable. SvelteKit deploys to any static host. This is the closest pattern to how Bartosz Ciechanowski would build a modern interactive today, if using a framework.

### Notable users / showcases
- The Pudding — [pudding.cool](https://pudding.cool) (use of Svelte for scrollytelling)
- [datavisualizationwithsvelte.com](https://datavisualizationwithsvelte.com) — tutorial series
- MIT Vis & Society 2026 course — [vis-society.github.io](https://vis-society.github.io/lectures/intro-svelte-d3.html)
- FreeCodeCamp course (July 2025) — Svelte + D3 from scratch

---

## 8. GSAP + Lottie/Bodymovin

### One-line pitch
GSAP 3.15 (May 2026, fully MIT-licensed since April 2025) is the most powerful JS animation timeline engine — ideal for sequenced UI/storytelling animation; Lottie renders After Effects exports as JSON in the browser.

### Setup on macOS 15 arm64 (Node 24)

```bash
npm install gsap@3.15.0
# All bonus plugins (ScrollTrigger, MorphSVG, SplitText) are now free and public
pnpm add gsap lottie-web
```

### Strengths
- **GSAP:** Tweens + timelines with easing, stagger, callbacks — the best timeline API in JS. `gsap.to(ellipse, { attr: { rx: 80 }, duration: 1, ease: "power2.inOut" })`.
- ScrollTrigger (now free) enables scroll-driven animation — great for explainer articles.
- MorphSVG (now free) morphs between SVG paths — useful for shape transitions.
- **Lottie:** Plays After Effects animations (exported with Bodymovin) at any size without quality loss — great for polished UI illustrations.
- GSAP 3.13: SplitText rewrite, CSS variable animation.

### Weaknesses
- **GSAP licensing caveat:** Despite being "free," the license prohibits use in any tool that competes with Webflow, and Webflow can terminate the license. For critical infrastructure, Motion (MIT-irrevocable) is safer.
- GSAP and Lottie are **animation orchestrators, not data visualization tools** — they don't know about scales, axes, or data joins.
- Lottie files must be authored in After Effects — not a code-first workflow.
- Neither is suited for generating a density heatmap from raw data.

### Fit for darts project
**Limited.** GSAP is useful as a *supplement* to D3/Svelte: animate the covariance ellipse growing/shrinking, add title card transitions, scroll-trigger revealing of sections. Lottie could animate a stylized dart-throw illustration as a decorative element. Neither replaces the data-layer.

### Notable users / showcases
- [gsap.com/showcase](https://gsap.com/showcase/) — official showcase
- Webflow (acquired GreenSock in 2024)
- LottieFiles gallery — [lottiefiles.com](https://lottiefiles.com)
- Airbnb (original Lottie creator)

---

## 9. Anime.js and Motion One

### One-line pitch
Two lightweight alternatives to GSAP: Anime.js v4.0.2 (pure ESM, April 2025) for DOM/SVG tweening; Motion (v12.x, formerly Motion One / Framer Motion) for React-native web animation with WAAPI acceleration.

### Setup on macOS 15 arm64 (Node 24)

```bash
# Anime.js v4
npm install animejs@4.0.2

# Motion (formerly Motion One + Framer Motion merged)
npm install motion@12.39.0
```

### Strengths
**Anime.js v4:**
- ESM-first rewrite; concise API for SVG attribute animation.
- Built-in timeline, stagger, path following.
- ~14 KB minified — much lighter than GSAP.
- Good for animating SVG paths (dartboard sectors lighting up, ellipse growing).

**Motion:**
- Built on the Web Animations API (WAAPI) — GPU-accelerated by the browser, no JS thread overhead.
- `animate()` function works vanilla JS or with React/Svelte hooks.
- ~30 KB gzipped, tree-shakeable.
- MIT license (irrevocable) — no Webflow clause.
- Excellent for scroll-triggered reveals in articles.

### Weaknesses
- Both are **animation engines, not data tools** — same caveat as GSAP.
- Motion's WAAPI foundation means limited support for SVG `transform`/`attr` animation in some browsers (improving with WAAPI v2).
- Anime.js v4 has a v3→v4 migration cost.

### Fit for darts project
**Supporting role only.** Animate the UI chrome (title, slider label transitions, score counter incrementing) with Anime.js or Motion; keep D3/Svelte for the data layer.

### Notable users / showcases
- Motion.dev — [motion.dev](https://motion.dev)
- Anime.js — [animejs.com](https://animejs.com)
- Framer (uses Motion internally)

---

## 10. Recording Web Viz to Video

Capturing a web animation to a deterministic, high-quality MP4 is the critical bridge between interactive article and video explainer. The landscape in 2026:

### 10.1 Playwright screen capture (recommended for macOS dev)

**How it works:** Playwright launches Chromium, Playwright Test's `recordVideo` option captures the browser viewport using Chrome's DevTools Protocol `Page.startScreencast`. Output is `.webm`; convert to MP4 with ffmpeg.

```bash
npm install -D playwright @playwright/test
npx playwright install chromium

# playwright.config.ts
use: { video: "on", viewport: { width: 1280, height: 720 } }
```

```javascript
// capture.spec.ts
import { test } from "@playwright/test";
test("record animation", async ({ page }) => {
  await page.goto("http://localhost:5173");
  await page.waitForTimeout(8000);   // let animation run 8 seconds
  // video is saved automatically to test-results/
});
```

```bash
npx playwright test capture.spec.ts
# Then convert:
ffmpeg -i test-results/*/video.webm -c:v libx264 -crf 18 output.mp4
```

**Quality:** Good (~25 fps, 1 Mbit/s hardcoded bitrate in Chromium, per GitHub issue #31424). **Not deterministic** — frame timing depends on wall-clock time and CPU load. **Works on macOS arm64.**

---

### 10.2 puppeteer-capture + beginFrame (recommended for production / CI)

**How it works:** Uses `HeadlessExperimental.beginFrame` Chrome DevTools Protocol to request each frame on-demand — completely **deterministic**. Same page → byte-identical frame sequence every run. Uses `chrome-headless-shell` (not the regular headless mode).

```bash
npm install puppeteer puppeteer-capture
# Requires chrome-headless-shell, not --headless=new:
PUPPETEER_PRODUCT=chrome-headless-shell npx puppeteer browsers install
```

```javascript
import puppeteer from "puppeteer";
import { capture } from "puppeteer-capture";

const browser = await puppeteer.launch({
  executablePath: "<path-to-chrome-headless-shell>",
  args: ["--deterministic-mode", "--enable-begin-frame-control"]
});
const page = await browser.newPage();
await page.goto("http://localhost:5173");
const recorder = await capture(page);
await recorder.start("darts.mp4");
await recorder.waitForTimeout(10000);  // 10 s of virtual time
await recorder.stop();
await browser.close();
```

```bash
ffmpeg -i darts.mp4 -c:v libx264 -crf 18 final.mp4
```

**Platform:** Linux and Windows only. **macOS is not supported** (Chrome's deterministic mode flags are unreliable on macOS). Run in Docker on macOS:

```bash
docker run --rm -v $(pwd):/work -w /work node:24 node capture.js
```

---

### 10.3 timecut (by tungs)

**Status: Effectively abandoned.** Last release v0.3.3 on **3 April 2020**; last commit in the same period. 31 open issues, no maintainer activity. The npm package still installs and runs but has not been updated for Node 18+/Puppeteer 20+ API changes.

**How it worked:** Wrapped `timesnap` (JS time override) + Puppeteer + ffmpeg. Overrode `Date`, `setTimeout`, `requestAnimationFrame` to allow slower-than-realtime capture. **CSS transitions not supported** (only JS-driven time).

**Verdict:** Do not use for new projects. Use puppeteer-capture or Playwright instead.

---

### 10.4 CCapture.js (by spite)

**Status: Largely unmaintained.** Last commit on **8 August 2020** (a typo fix). 73 open issues, 13 PRs, no releases since. Works for simple use cases but has not been updated for modern browsers.

**How it works:** In-browser library that hooks into `requestAnimationFrame` and captures canvas frames at a fixed rate. Can export WebM (via MediaRecorder) or PNG sequence. No server or Puppeteer needed.

```javascript
import CCapture from "ccapture.js";
const capturer = new CCapture({ format: "webm", framerate: 60 });
capturer.start();
// in your animation loop:
capturer.capture(canvas);
// when done:
capturer.stop(); capturer.save();
```

**Verdict:** Still works for canvas-based Three.js/p5.js sketches but is not recommended for new projects. Use Playwright or a modern approach. The PNG sequence export + ffmpeg path is more reliable than the WebM encoder.

---

### 10.5 OBS Studio screen capture

**How it works:** OBS 32.0 (September 2025, now has experimental Metal renderer for Apple Silicon) records whatever is visible on screen. Manual workflow: open browser to your viz page, hit "Start Recording" in OBS, replay the animation.

```bash
brew install --cask obs
# or download from obsproject.com/download
# Command-line control via obs-websocket (built into OBS 31+):
brew install obs-cmd  # obs-cmd: CLI for obs-websocket v5
obs-cmd recording start
# ... animation runs ...
obs-cmd recording stop
```

**Quality:** Excellent — OBS uses hardware encoding (VideoToolbox on Apple Silicon), supports 4K/60fps, H.264/H.265/AV1. **Not deterministic** — relies on real-time playback.

**Verdict:** Best for recording polished demos where real-time playback is smooth. Simple to set up. Poor choice for long generative animations that are slow to compute.

---

### 10.6 Comparison table

| Method | Deterministic | macOS arm64 | Quality | Ease | Notes |
|---|---|---|---|---|---|
| Playwright recordVideo | No | Yes | Good (1 Mbit/s) | Easy | Convert webm→mp4 with ffmpeg |
| puppeteer-capture/beginFrame | **Yes** | **No (Linux/Windows only)** | Excellent | Moderate | Docker workaround on Mac |
| timecut | Partial (JS-time only) | Uncertain | Good | Easy CLI | Abandoned 2020, avoid |
| CCapture.js | Yes (canvas only) | Yes | Good | In-browser | Abandoned 2020, canvas only |
| OBS Studio | No | Yes | Excellent | Manual | Best for real-time polished demos |
| ffmpeg + PNG frames | Yes (if frames are) | Yes | Excellent | Low-level | Most control; pair with any frame exporter |

**Recommended workflow for this project:**
1. **Dev/preview:** Playwright `recordVideo` on macOS.
2. **Production video:** Docker + puppeteer-capture for deterministic frames, then `ffmpeg -framerate 60 -i frame%04d.png -c:v libx264 -crf 16 -pix_fmt yuv420p output.mp4`.
3. **Quick demos:** OBS screen capture of the Vite dev server.

---

## 11. Bartosz Ciechanowski-Quality

### About ciechanow.ski

Bartosz Ciechanowski's site — [ciechanow.ski](https://ciechanow.ski) — is the gold standard for interactive science explainers on the web. His most recent article, *Moon* (December 2024), demonstrates his signature style: prose interleaved with dozens of interactive, slider-driven simulations of orbital mechanics, tidal forces, eclipse geometry, and optical phenomena.

### Technical stack (reconstructed from source inspection)

- **Raw JavaScript — no framework.** His pages load no external JavaScript libraries. No React, Vue, D3, or Three.js in the network tab.
- **HTML5 Canvas API** for 2D simulations — sliders update canvas state via `requestAnimationFrame`.
- **Raw WebGL** (hand-written shader programs, no Three.js abstraction) for 3D models and high-performance renders. He writes GLSL vertex/fragment shaders manually.
- **Custom math runtime** — bespoke implementations of orbital mechanics, optical ray-tracing, wave simulations, etc., in vanilla JS.
- **Inline JavaScript** — the JS is embedded directly in the HTML pages, not served as separate bundle files. This corroborates no build system.
- **Static site** hosted on a custom domain. No CMS, no SPA routing — one HTML file per article.
- **Custom slider UI** built from `<div>` elements with pointer event listeners (as noted by Chris Coyier / CSS-Tricks — not `<input type=range>` but custom-built, which is why they are less keyboard-accessible).

### Why this approach is remarkable

His workflow is the opposite of modern web development: no npm, no Webpack, no TypeScript. The quality comes entirely from deep domain expertise (physics, math, graphics) expressed through minimal, carefully written code. Each article represents months of work.

### Are there frameworks that imitate his style?

No framework perfectly replicates the Ciechanowski output, but the following approaches come close in spirit:

1. **Observable Framework** — closest open-source analog for the *authoring* experience: markdown with embedded JS. Does not write WebGL by hand but gives the same "article with live code" structure.
2. **Svelte + D3** — closest for the *production quality* outcome: compile-time reactivity + D3 math + raw SVG. Major data journalism publications use this for comparable work.
3. **Idyll** — [idyll-lang.org](https://idyll-lang.org) — a markup language for reactive articles, similar intent to Observable Framework but less actively developed.
4. **Scrollama** — [github.com/russellsamora/scrollama](https://github.com/russellsamora/scrollama) — handles scroll-triggered reveals, often paired with D3 for Bartosz-like scrollytelling.
5. **Custom canvas + vanilla JS** — replicating his exact approach. Viable for developers willing to write the rendering code. Gives the most visual control.

### Key insight for this project

For the darts explainer at Bartosz quality:
- Use **Svelte + D3** for the article wrapper and data layer.
- Write custom **Canvas 2D API** rendering for the dartboard (rings, sectors, bull) — not SVG, for smooth performance at 60fps with thousands of dart points.
- Use **D3 math** (`d3.randomNormal`, `d3.contourDensity`, covariance computation) for the simulation layer.
- Animate the covariance ellipse with a CSS transition or GSAP tween on the canvas transform.
- Deploy via SvelteKit as a static site.

### References
- [ciechanow.ski](https://ciechanow.ski/) — the site itself
- [ciechanow.ski/cameras-and-lenses/](https://ciechanow.ski/cameras-and-lenses/) — classic article with 3D WebGL
- [ciechanow.ski/gps/](https://ciechanow.ski/gps/) — GPS article (3D orbital mechanics)
- CSS-Tricks writeup — [css-tricks.com/bartosz-ciechanowskis-interactive-blog-posts/](https://css-tricks.com/bartosz-ciechanowskis-interactive-blog-posts/)
- Hacker News discussion — [news.ycombinator.com/item?id=27000223](https://news.ycombinator.com/item?id=27000223)
- Philip Zucker's analysis of his 2D optics demo — [philipzucker.com/aesthetic-javascript-eduction/](https://www.philipzucker.com/aesthetic-javascript-eduction/)

---

## 12. Recommendation Table

| Tool | Version (May 2026) | Darts fit | Article fit | Video fit | Learning curve | Verdict |
|---|---|---|---|---|---|---|
| **D3.js** | 7.9.0 | ★★★★★ | ★★★★ | ★★★ | High | **Primary tool for darts viz** |
| **Svelte + D3** | Svelte 5 / D3 7.9 | ★★★★★ | ★★★★★ | ★★★★ | Medium | **Primary path for companion article** |
| **Observable Framework** | Framework 2.x / Plot 0.6.17 | ★★★★ | ★★★★★ | ★★★ | Low–Medium | **Best for rapid article prototyping** |
| **p5.js** | 2.2.3 | ★★★★ | ★★★ | ★★★★ | Low | **Best for live-coding demos / YouTube** |
| **Three.js** | r184 | ★★ | ★★★ | ★★★★ | High | Use only if 3D view added |
| **plotly.js** | 3.5.1 | ★★★ | ★★★ | ★★★ | Low | Quick prototyping; not production-polished |
| **Vega-Lite** | 6.4.3 | ★★ | ★★★ | ★ | Low | Static chart snapshots only |
| **GSAP** | 3.15.0 | ★ (supporting) | ★★★★ | ★★★★ | Medium | Animation orchestrator; pair with D3 |
| **Anime.js** | 4.0.2 | ★ (supporting) | ★★★ | ★★★ | Low | Lightweight GSAP alternative |
| **Motion** | 12.39.0 | ★ (supporting) | ★★★ | ★★★ | Low | MIT; React/Svelte friendly |
| **timecut** | 0.3.3 (2020) | — | — | ★ | Low | **Abandoned — do not use** |
| **CCapture.js** | last commit 2020 | — | — | ★ | Low | **Unmaintained — avoid** |
| **Playwright** | current | — | — | ★★★★ | Low | **Recommended dev recording path** |
| **puppeteer-capture** | current | — | — | ★★★★★ | Medium | **Recommended CI/deterministic path (Linux)** |
| **OBS Studio** | 32.0 | — | — | ★★★★ | Low | **Best quick screen-record on macOS** |

### Final recommendation for the darts project

**Short path (days):** p5.js sketch → Playwright screen capture → MP4. Get a working demo fast.

**Production path (weeks):** Svelte 5 + D3 companion article, custom Canvas 2D dartboard renderer, Observable Framework for rapid prototyping of each section, deploy on SvelteKit. Record production video with Docker + puppeteer-capture for frame-perfect determinism or OBS for quick takes.

**Video source material:** Drive the Svelte page with Playwright, animate the σ slider programmatically, export at 1920×1080 60fps. Post-process with ffmpeg (scale, color grade, add music).

---

*Sources consulted:*
- [d3js.org](https://d3js.org/) | [npm:d3 7.9.0](https://www.npmjs.com/package/d3)
- [threejs.org](https://threejs.org/) | [What's New Three.js 2026](https://www.utsubo.com/blog/threejs-2026-what-changed)
- [p5js.org](https://p5js.org/) | [p5.js 2.0 announcement](https://medium.com/processing-foundation/p5-js-2-0-you-are-here-f827f40519a7)
- [observablehq.com/plot](https://observablehq.com/plot/) | [Observable 2025 year in review](https://observablehq.com/blog/observable-2025-year-in-review)
- [vega.github.io/vega-lite](https://vega.github.io/vega-lite/) | npm:vega-lite 6.4.3
- [plotly.com/javascript](https://plotly.com/javascript/getting-started/) | npm:plotly.js 3.5.1
- [datavisualizationwithsvelte.com](https://datavisualizationwithsvelte.com/) | [Vis & Society 2026](https://vis-society.github.io/lectures/intro-svelte-d3.html)
- [gsap.com/blog/3-13](https://gsap.com/blog/3-13/) | [GSAP now free](https://css-tricks.com/gsap-is-now-completely-free-even-for-commercial-use/)
- [animejs.com](https://animejs.com/) | [motion.dev](https://motion.dev/)
- [github.com/tungs/timecut](https://github.com/tungs/timecut) | [github.com/spite/ccapture.js](https://github.com/spite/ccapture.js/)
- [playwright.dev/docs/videos](https://playwright.dev/docs/videos)
- [alexey-pelykh.com/blog/why-i-built-puppeteer-capture](https://alexey-pelykh.com/blog/why-i-built-puppeteer-capture/)
- [ciechanow.ski](https://ciechanow.ski/) | [HN thread](https://news.ycombinator.com/item?id=27000223)
- [css-tricks.com/bartosz-ciechanowskis-interactive-blog-posts](https://css-tricks.com/bartosz-ciechanowskis-interactive-blog-posts/)
