# Observable Plot + Observable Framework

**Observable Plot version:** 0.6.17
**Observable Framework:** 2.x (actively developed)
**Observable Notebooks 2.0:** Technology preview (announced July 2025)
**License:** ISC (Plot), ISC (Framework)
**Homepage:** [observablehq.com/plot](https://observablehq.com/plot/) | [observablehq.com/framework](https://observablehq.com/framework/)
**npm:** `npm install @observablehq/plot` | `npm create observable@latest`

---

## What it is

**Observable Plot** is a concise grammar-of-graphics layer on top of D3, maintained by the D3 team. A density heatmap or contour plot takes 5–10 lines; no DOM manipulation required.

**Observable Framework** is a Vite-based static-site generator for data-driven articles and dashboards. You write Markdown with embedded JavaScript code blocks; Framework handles reactivity, builds, and deployment. Think "Bartosz Ciechanowski authoring style" but open source.

**Observable Notebooks 2.0** (announced July 2025): A new local HTML-based file format, Observable Notebook Kit CLI for static deployment, and a macOS Desktop app. The legacy cloud notebook format remains available.

---

## Setup on macOS 15 arm64 / Node 24

```bash
# Observable Plot (standalone, embed in any project)
npm install @observablehq/plot@0.6.17

# Observable Framework (full article scaffolding — recommended)
npm create observable@latest my-darts-explainer
cd my-darts-explainer
npm install
npm run dev
# → http://localhost:3000 with live-reload
```

Framework project structure:
```
my-darts-explainer/
  src/
    index.md          ← article content (markdown + JS fences)
    darts.js          ← data loader / simulation
  observablehq.config.js
```

---

## Darts project fit

**Very good — the recommended path for the companion article.** Observable Framework is the closest open-source analog to Bartosz Ciechanowski's authoring model.

| Need | Observable tool |
|---|---|
| Prose + interactive plot interleaved | Framework markdown with `${...}` blocks |
| Density heatmap | `Plot.density()` mark |
| σ slider | `Inputs.range()` — reactivity is automatic |
| Covariance ellipse | `Plot.ellipse()` mark (available 0.6.x) |
| Dartboard ring | `Plot.ellipse()` with fixed rx/ry |
| Score table / axis labels | `Plot.axisX()`, `Plot.text()` |
| Static site deploy | `npm run build` → `dist/` → Netlify/Cloudflare Pages |

---

## Minimal example — density heatmap in Framework

`src/index.md`:
```markdown
# Darts Monte Carlo

Adjust σ to see how aiming precision affects the distribution:

\`\`\`js
const sigma = view(Inputs.range([5, 120], { value: 40, label: "σ (pixels)" }));
\`\`\`

\`\`\`js
// Box-Muller Gaussian
function randn() {
  const u = Math.random(), v = Math.random();
  return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
}

const BOARD_R = 170;
const darts = Array.from({ length: 2000 }, () => ({
  x: randn() * sigma, y: randn() * sigma
})).filter(p => Math.hypot(p.x, p.y) <= BOARD_R);

display(Plot.plot({
  width: 600, height: 600,
  x: { domain: [-220, 220] }, y: { domain: [-220, 220] },
  marks: [
    Plot.density(darts, {
      x: "x", y: "y",
      bandwidth: 18, thresholds: 24,
      fill: "density", fillOpacity: 0.85
    }),
    // 1-sigma ellipse
    Plot.ellipse([{}], { rx: sigma, ry: sigma, stroke: "cyan", strokeWidth: 2 }),
    // Dartboard ring
    Plot.ellipse([{}], { rx: BOARD_R, ry: BOARD_R, stroke: "#666", fill: "none" })
  ],
  color: { scheme: "YlOrRd" },
  style: { background: "#111", color: "#eee" }
}));
\`\`\`
```

Framework's reactive cells re-run automatically when the slider changes — no event listeners to wire up.

---

## Standalone Plot example (no Framework)

```javascript
import * as Plot from "@observablehq/plot";

function randn(s = 1) {
  const u = Math.random(), v = Math.random();
  return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v) * s;
}

const sigma = 40;
const darts = Array.from({ length: 2000 }, () => ({
  x: randn(sigma), y: randn(sigma)
})).filter(p => Math.hypot(p.x, p.y) <= 170);

const chart = Plot.plot({
  width: 600, height: 600,
  marks: [
    Plot.density(darts, { x: "x", y: "y", bandwidth: 20, fill: "density" }),
    Plot.ellipse([{}], { rx: sigma, ry: sigma, stroke: "cyan" }),
    Plot.ellipse([{}], { rx: 170, ry: 170, stroke: "#888", fill: "none" })
  ],
  color: { scheme: "YlOrRd" }
});

document.body.appendChild(chart);
```

---

## Recording to MP4

Observable Framework serves via Vite's dev server. Use Playwright:

```bash
pnpm add -D playwright
npx playwright install chromium
```

```javascript
// record.js
import { chromium } from "playwright";
const browser = await chromium.launch();
const ctx = await browser.newContext({
  recordVideo: { dir: "videos/", size: { width: 1280, height: 900 } }
});
const page = await ctx.newPage();
await page.goto("http://localhost:3000");
// Programmatically move the slider to animate σ:
await page.evaluate(() => {
  const slider = document.querySelector("input[type=range]");
  let v = 5;
  const id = setInterval(() => {
    slider.value = v;
    slider.dispatchEvent(new Event("input", { bubbles: true }));
    if (++v > 120) clearInterval(id);
  }, 50);
});
await page.waitForTimeout(7000);
await ctx.close();
await browser.close();
```

```bash
ffmpeg -i videos/*.webm -c:v libx264 -crf 18 -pix_fmt yuv420p darts.mp4
```

---

## Strengths / Weaknesses

**Strengths:** Fastest path from data to published interactive article; reactive cells with no boilerplate; Framework static deploy is Netlify/GitHub Pages ready; Plot 0.6 has density, ellipse, arrow marks out of the box; Python/R data loaders supported server-side.

**Weaknesses:** Plot is pre-1.0 (minor-version API changes); deep customization eventually requires dropping to D3; Framework's UI reactivity is less powerful than Svelte for complex interactions; legacy Observable cloud notebooks have quirky reactive semantics.

---

## Notable users / showcases

- Observable HQ — [observablehq.com](https://observablehq.com)
- D3 author Mike Bostock's notebooks — [observablehq.com/@mbostock](https://observablehq.com/@mbostock)
- US Census Bureau open data
- MIT Vis & Society, CMU, UC Berkeley data-journalism courses
- [Observable 2025 year in review](https://observablehq.com/blog/observable-2025-year-in-review)
- [Observable Notebooks 2.0 preview](https://observablehq.com/notebook-kit/)
