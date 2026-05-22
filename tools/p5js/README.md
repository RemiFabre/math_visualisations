# p5.js

**Version:** 2.2.3 stable (April 2025); 2.3.0-rc.2 in testing
**License:** LGPL-2.1
**Homepage:** [p5js.org](https://p5js.org/)
**npm:** `npm install p5`
**Online editor:** [editor.p5js.org](https://editor.p5js.org)

---

## What it is

p5.js is a creative-coding library that brings the spirit of Processing to the browser. Its `setup()` / `draw()` paradigm is the fastest way from zero to an animated canvas sketch. p5.js 2.0 (April 2025) adds:

- **`p5.strands`** — write GPU shader logic in JavaScript (compiled to GLSL); no GLSL knowledge required.
- **OKLCH color mode** and variable font support.
- **Experimental WebGPU renderer** (2.2, in progress).

p5.js Editor defaults to 2.0 in August 2026; until then it serves 1.x by default.

---

## Setup on macOS 15 arm64 / Node 24

```bash
# Via npm (for Vite workflow)
npm install p5@2.2.3

# CDN — no install (use in plain HTML or p5.js Editor)
# <script src="https://cdn.jsdelivr.net/npm/p5@2.2.3/lib/p5.min.js"></script>
```

Vite project:
```bash
pnpm create vite dart-sketch -- --template vanilla
cd dart-sketch && pnpm add p5 && pnpm dev
```

Instance mode (ESM-friendly):
```javascript
import p5 from "p5";
new p5((s) => {
  s.setup = () => s.createCanvas(600, 600);
  s.draw  = () => { /* ... */ };
});
```

---

## Darts project fit

**Excellent for live-coding demos and YouTube explainers.** The `draw()` loop perfectly suits "throw a dart each frame and watch the scatter grow." For a polished companion article (Bartosz-style), you would eventually migrate to D3 or Svelte+D3 — but p5.js is the fastest path to a working demo.

| Need | p5.js tool |
|---|---|
| Dartboard rings | `circle()` in `draw()` |
| Gaussian samples | `randomGaussian()` built-in |
| Animated scatter | accumulate in array, draw each frame |
| Covariance ellipse | `ellipse()` with reactive size |
| σ slider | `createSlider()` |
| Color by radius | `lerpColor()` |

---

## Minimal example — live dart scatter with σ slider

```javascript
import p5 from "p5";

new p5((s) => {
  const BOARD_R = 170;
  const darts = [];
  let sigmaSlider;

  s.setup = () => {
    s.createCanvas(600, 640);
    sigmaSlider = s.createSlider(5, 120, 40, 1);
    sigmaSlider.position(20, 610);
    sigmaSlider.style("width", "560px");
    s.colorMode(s.HSB, 360, 100, 100, 100);
  };

  s.draw = () => {
    s.background(0, 0, 10);
    s.translate(300, 300);

    const sig = sigmaSlider.value();

    // Dartboard rings
    s.noFill();
    s.stroke(0, 0, 40);
    s.strokeWeight(1);
    for (const r of [32, 64, 107, 160, BOARD_R]) {
      s.circle(0, 0, r * 2);
    }

    // Add one dart per frame
    const angle = s.random(s.TWO_PI);
    const r = Math.abs(s.randomGaussian(0, sig));
    if (r <= BOARD_R) darts.push({ x: r * s.cos(angle), y: r * s.sin(angle) });
    if (darts.length > 1200) darts.shift();

    // Draw darts (colour by distance: green=close, red=far)
    s.noStroke();
    for (const d of darts) {
      const dist = s.constrain(Math.hypot(d.x, d.y) / BOARD_R, 0, 1);
      s.fill(s.lerp(120, 0, dist), 90, 95, 70);  // green → red
      s.circle(d.x, d.y, 4);
    }

    // 1-sigma ellipse
    s.noFill();
    s.stroke(180, 80, 100);  // cyan
    s.strokeWeight(2);
    s.drawingContext.setLineDash([6, 3]);
    s.ellipse(0, 0, sig * 2, sig * 2);
    s.drawingContext.setLineDash([]);

    // Label
    s.fill(255);
    s.noStroke();
    s.textAlign(s.CENTER);
    s.text(`σ = ${sig} px  |  darts = ${darts.length}`, 0, 280);
  };
});
```

---

## Recording to MP4

p5.js renders to `<canvas>`. Three options:

**Option A — OBS Studio (macOS, simplest):**
Open the Vite dev server (`http://localhost:5173`) in a browser, record with OBS. Output: MP4 via VideoToolbox (H.264/H.265).

**Option B — Playwright screen capture:**
```bash
pnpm add -D playwright
npx playwright install chromium
```
```javascript
// record.js
import { chromium } from "playwright";
const browser = await chromium.launch();
const ctx = await browser.newContext({ recordVideo: { dir: "videos/", size: { width: 600, height: 640 } } });
const page = await ctx.newPage();
await page.goto("http://localhost:5173");
await page.waitForTimeout(12000);
await ctx.close();
await browser.close();
// Video saved to videos/*.webm — convert with ffmpeg:
// ffmpeg -i videos/*.webm -c:v libx264 -crf 18 output.mp4
```

**Option C — CCapture.js (in-browser, last resort):**
CCapture is unmaintained (last commit 2020) but still works for canvas animations. Import via CDN, hook into `draw()`, export WebM or PNG sequence.

---

## Strengths / Weaknesses

**Strengths:** Fastest zero-to-sketch; `randomGaussian()` built-in; p5.strands for GPU shaders; great for teaching and live coding; massive openprocessing.org community.

**Weaknesses:** Canvas-only (no SVG); not data-binding-aware; less polished than D3/Svelte for production articles; p5.js 1.x → 2.x API breaks.

---

## Notable users / showcases

- Daniel Shiffman / The Coding Train — [youtube.com/@TheCodingTrain](https://www.youtube.com/@TheCodingTrain)
- [openprocessing.org](https://openprocessing.org) — community gallery
- [p5js.org/examples](https://p5js.org/examples/) — official examples
- Processing Foundation education projects
- p5.strands announcement — [medium.com/@ProcessingOrg](https://medium.com/@ProcessingOrg/p5-js-2-1-and-2-2-expanding-graphics-avenues-with-p5-strands-improvements-and-webgpu-9771d40c8b1d)

---

## Samples in this folder

- **[samples/01_darts_interactive.html](./samples/01_darts_interactive.html)** —
  single-page Monte Carlo darts demo. Drag on the board to change your aim,
  move the σ slider, watch the swarm + live E[score] update. The aim quick-buttons
  (T20, bull, T19) make it easy to compare strategies.

  Captured screenshots (full page, taken via headless Playwright):

  | Default — aim at T20, σ=0.10 | Aim at T19, σ=0.18 |
  |---|---|
  | ![Default](./renders/01_darts_interactive_default.png) | ![T19](./renders/01_darts_interactive_t19.png) |

  Open locally:
  ```bash
  open tools/p5js/samples/01_darts_interactive.html
  ```
  No build step, no dependencies — p5.js is loaded from a CDN.
