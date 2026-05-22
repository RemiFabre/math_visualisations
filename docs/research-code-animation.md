# Code-Driven Animation Frameworks for Math Explainer Videos

*Research by Agent 1 — May 2026*

---

## 1. Manim Community (manim-ce)

**Elevator pitch:** The de-facto standard for 3Blue1Brown-style math explainer videos in Python — geometric primitives, LaTeX, and smooth camera work out of the box.

### License + Maturity

MIT. Actively maintained by a large open-source community; v0.20.1 released February 27, 2026. Requires Python ≥ 3.11. GitHub: [ManimCommunity/manim](https://github.com/ManimCommunity/manim). ~26k stars.

### Install on macOS 15 / arm64

```bash
# 1. System dependencies (Homebrew)
brew install ffmpeg py-cairo pango scipy
# LaTeX — full MacTeX (~6 GB) or lighter BasicTeX:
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
- `cairocffi` may fail on arm64 if `pkg-config` cannot find `cairo`; fix with `brew install pkg-config` first.
- BasicTeX misses many packages by default — the `tlmgr` line above covers most Manim needs.
- Apple Silicon: use a native arm64 Python (from python.org or `pyenv`), not the Rosetta shell.

Sources: [macOS install docs](https://docs.manim.community/en/stable/installation/macos.html), [PyPI](https://pypi.org/project/manim/)

### What it's good at

- **LaTeX first-class:** `MathTex(r"\sigma^2")` renders via a real LaTeX engine.
- **Geometric primitives:** `Circle`, `Ellipse`, `Polygon`, `Arrow`, `NumberPlane`, `Axes`.
- **Parametric curves:** `ParametricFunction(lambda t: (np.cos(t), np.sin(2*t), 0), t_range=[0, TAU])`.
- **Heatmaps:** `ImageMobject` accepts NumPy arrays; `GradientImageFromArray` for colormapped data.
- **Camera moves:** `self.camera.frame.animate.move_to(...)`, `ZoomedScene`.
- **3D:** `ThreeDScene`, `Surface`, `ParametricSurface` — quality is good for 2-D projections.

### What it's bad at

- **Render speed:** each frame runs Python; a 60-second scene can take 10–30 min to render at 1080p/60fps.
- **Interactive preview:** slow feedback loop compared to web tools; no live scrubbing.
- **3D lighting/shading:** OpenGL rendering lives in ManimGL (see below); manim-ce's 3D is limited.
- **Web-ready output:** produces MP4/GIF, not embeddable JS animations.

### Hello world — parametric covariance ellipse

Verified against [Example Gallery v0.20.1](https://docs.manim.community/en/stable/examples.html) and [ParametricFunction reference](https://docs.manim.community/en/stable/reference/manim.mobject.graphing.functions.ParametricFunction.html):

```python
from manim import *
import numpy as np

class CovarianceEllipse(Scene):
    def construct(self):
        axes = Axes(x_range=[-3, 3], y_range=[-3, 3], x_length=6, y_length=6)
        label = MathTex(r"\Sigma = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}")
        label.to_corner(UL)

        # Cholesky factor of the covariance matrix
        L = np.array([[np.sqrt(2), 0], [1/np.sqrt(2), 1/np.sqrt(2)]])

        def ellipse_point(t):
            pt = L @ np.array([np.cos(t), np.sin(t)])
            return axes.c2p(*pt)          # convert to scene coords

        ellipse = ParametricFunction(
            ellipse_point, t_range=[0, TAU], fill_opacity=0
        ).set_color(BLUE)

        self.play(Write(label), Create(axes))
        self.play(Create(ellipse), run_time=2)
        self.wait()
```

Render: `manim -pql scene.py CovarianceEllipse`

### Notable channels

- [3Blue1Brown](https://www.youtube.com/@3blue1brown) — the original; uses ManimGL (see below).
- [Reducible](https://www.youtube.com/@Reducible) — CS explainers with Manim-CE style polish.
- [vcubingX](https://www.youtube.com/@vcubingx) — math/physics, openly uses Manim.
- [The Bright Side of Mathematics](https://www.youtube.com/@brightsideofmaths) — analysis & topology.
- Made-with-Manim feed: [manim.community/awesome](https://www.manim.community/awesome/)

### Fit for the darts project

Excellent. `ImageMobject` renders a NumPy heatmap array directly over any background; `ParametricFunction` draws the covariance ellipse analytically; a `ValueTracker` drives a parametric sweep of the aiming point as precision varies. The only friction is render time for the final output — iterate in low quality (`-pql`) and render once at high quality.

---

## 2. ManimGL (3b1b's original)

**Elevator pitch:** Grant Sanderson's personal engine — OpenGL-accelerated, live interactive window, but opinionated API and less community documentation.

### License + Maturity

MIT. Latest: v1.7.2 (December 13, 2024). Development pace is slower than manim-ce and tied to 3b1b's own production needs. GitHub: [3b1b/manim](https://github.com/3b1b/manim), ~76k stars (includes historical stars from before the community fork).

### Install on macOS 15 / arm64

```bash
brew install ffmpeg mactex
# arm64 extra:
arch -arm64 brew install pkg-config cairo

pip install manimgl
# Or from source:
git clone https://github.com/3b1b/manim.git
cd manim && pip install -e .

# Test:
manimgl example_scenes.py OpeningManimExample
```

**Pitfalls:**
- Requires OpenGL — no headless render without a display; problematic in CI or SSH.
- PyOpenGL on arm64 may need `DYLD_LIBRARY_PATH` pointing to the Homebrew lib path.
- MacTeX is ~6 GB; use BasicTeX + `tlmgr` if disk space matters.
- The interactive window opens by default; add `-w` flag to write to file without interaction.

Sources: [3b1b/manim README](https://github.com/3b1b/manim), [3b1b docs](https://3b1b.github.io/manim/)

### What it's good at

- **Real-time interactive window:** press keyboard shortcuts to scrub, zoom, and tweak.
- **OpenGL-accelerated rendering:** much faster than manim-ce for 3D scenes.
- **Same conceptual model as manim-ce** — transferable knowledge.
- **LaTeX:** same pipeline via `Tex`/`MathTex`.

### What it's bad at

- **Smaller community and fewer docs** — API surface is less stable; breaking changes happen.
- **No headless rendering** without a virtual framebuffer.
- **Diverged from manim-ce** — community plugins/examples often don't work as-is.
- **Slower release cadence**: v1.7.2 dates to Dec 2024 with no newer published release as of May 2026.

### Hello world

```python
from manimlib import *

class GaussianCurve(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-0.5, 1.2))
        graph = axes.get_graph(lambda x: np.exp(-x**2), color=YELLOW)
        label = MathTex(r"e^{-x^2}").next_to(graph, UP)
        self.play(ShowCreation(graph), Write(label))
        self.wait()
```

Note: ManimGL uses `ShowCreation` (not `Create`) and `manimlib` import.

### Notable channels

- [3Blue1Brown](https://www.youtube.com/@3blue1brown) — all his videos from ~2017 onward use ManimGL.
- [3b1b/videos](https://github.com/3b1b/videos) — source code for most published scenes.

### Fit for the darts project

Feasible but not recommended unless you need real-time scrubbing during development. For the final deliverable, manim-ce is better supported, has more heatmap tooling (NumPy → `ImageMobject`), and doesn't require a display server.

---

## 3. Motion Canvas

**Elevator pitch:** TypeScript + generators + a real-time browser editor — "Manim for web devs" with frame-accurate voice-over sync.

### License + Maturity

MIT. Created by Aarthificial (Jacob). Latest stable: v3.17.2 (December 14, 2024); ~18.6k GitHub stars, 94 releases. Actively maintained. GitHub: [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas).

### Install on macOS 15 / arm64

```bash
# Bootstrap a new project (Node ≥ 18 required):
npm init @motion-canvas@latest my-scene
cd my-scene
npm install
npm start        # opens browser editor at localhost:9000

# Or add to an existing Vite project:
npm install @motion-canvas/core @motion-canvas/2d
```

**Pitfalls:**
- Node 22+ recommended; older versions may have `--openssl-legacy-provider` issues with Vite.
- No native LaTeX — math uses web fonts or KaTeX via a plugin; looks good but isn't the same as a full LaTeX render.
- The editor stores keyframe data in a JSON sidecar; commit it alongside your `.tsx` sources.

Sources: [motioncanvas.io](https://motioncanvas.io), [npm @motion-canvas/create](https://www.npmjs.com/package/@motion-canvas/create)

### What it's good at

- **Real-time editor:** instant visual feedback in the browser; scrub any frame.
- **Voice-over sync:** built-in audio track with frame-accurate waveform display.
- **Generator-based timing:** `yield* circle().scale(2, 0.5)` reads naturally.
- **Web export:** renders to MP4 (via WASM) or PNG sequence, easy to embed.
- **TypeScript:** refactor, autocomplete, and type safety out of the box.

### What it's bad at

- **No real LaTeX** — KaTeX covers most display math but gaps exist.
- **No 3D built-in** — the 2D renderer is canvas-based; 3D requires integrating Three.js manually.
- **Heatmaps require custom work** — no `ImageMobject` equivalent; you'd use `<Img>` with a canvas-drawn buffer or a D3 color scale overlay.
- **Smaller ecosystem** than manim-ce; fewer ready-made primitives for stats/science.

### Hello world — animated covariance ellipse

Source pattern from [motioncanvas.io/docs](https://motioncanvas.io/docs/) and [Medium tutorial](https://medium.com/@hhartleyjs/animations-in-javascript-with-motion-canvas-2a61fce7d66f):

```typescript
// src/scenes/ellipse.tsx
import { makeScene2D, Circle, Ellipse } from "@motion-canvas/2d";
import { createRef, all } from "@motion-canvas/core";

export default makeScene2D(function* (view) {
  view.fill("#1a1a2e");

  const ellipse = createRef<Ellipse>();

  view.add(
    <Ellipse
      ref={ellipse}
      width={80}
      height={40}
      stroke="#4fc3f7"
      lineWidth={3}
      fill="rgba(79,195,247,0.1)"
    />
  );

  // Animate to final covariance shape
  yield* all(
    ellipse().width(300, 1.2),
    ellipse().height(180, 1.2),
    ellipse().rotation(35, 1.2),   // principal axis angle
  );
  yield* ellipse().stroke("#ff7043", 0.5);
  yield* view.wait(0.5);
});
```

### Notable channels

- [Aarthificial's YouTube](https://www.youtube.com/@aarthificial) — game dev explainers made with Motion Canvas.
- [Hacker News thread (Feb 2026)](https://news.ycombinator.com/item?id=47191043) — community discussion with additional creator examples.

### Fit for the darts project

Good for the animated covariance ellipse and the parametric sweep (drive ellipse axes via a signal over time). The heatmap over irregular dart-board shape is harder — you'd need to blit a NumPy-generated PNG into the scene, which works but breaks the "all-in-code" aesthetic. Best suited if you want a browser-embeddable output or need tight voice-over sync.

---

## 4. Remotion

**Elevator pitch:** React components + CSS + D3 = programmatic video; best when your content already lives in a React/web stack.

### License + Maturity

Proprietary (source-available). Free for individuals and companies ≤ 3 employees; company license from $100/month for 4 seats. Latest: v4.0.464 (actively updated daily as of May 2026). GitHub: [remotion-dev/remotion](https://github.com/remotion-dev/remotion).

### Install on macOS 15 / arm64

```bash
npx create-video@latest    # interactive scaffold
# or add to existing React project:
npm install remotion @remotion/cli

# Preview:
npx remotion studio

# Render:
npx remotion render src/index.ts HelloWorld out/video.mp4
```

**Pitfalls:**
- Headless Chrome is used for rendering — ensure `chromium` is available or use `@remotion/lambda` for cloud rendering.
- Commercial use requires checking the license carefully; the free tier is generous for solo devs.
- No built-in LaTeX — use KaTeX (`katex` npm package + `dangerouslySetInnerHTML`) or MathJax.

Sources: [remotion.dev](https://www.remotion.dev/), [license](https://www.remotion.dev/docs/license)

### What it's good at

- **Full React ecosystem:** use any React chart library (Recharts, Victory, D3, visx) directly inside video frames.
- **CSS animations:** trivially reuse web CSS transitions.
- **Data-driven video:** pass JSON props; render a different video per data record programmatically.
- **Web output:** ship the same composition as an interactive React Player component.
- **Heatmaps via D3:** `d3-contour` or a simple `<canvas>` element works naturally.

### What it's bad at

- **Math aesthetics:** no Manim-style geometric animation primitives; no built-in SVG morphing.
- **LaTeX:** KaTeX is functional but not as polished as a real LaTeX render.
- **Render speed:** Headless Chrome-based rendering is slower than GPU-accelerated solutions for complex scenes.
- **License:** not fully open-source; commercial teams must pay.

### Hello world — Gaussian heatmap with D3

```tsx
// src/HelloWorld.tsx
import { AbsoluteFill, useCurrentFrame, interpolate } from "remotion";
import * as d3 from "d3";

export const HelloWorld: React.FC = () => {
  const frame = useCurrentFrame();
  const sigma = interpolate(frame, [0, 60], [20, 80]);  // animate spread

  const canvas = React.useRef<HTMLCanvasElement>(null);
  React.useEffect(() => {
    if (!canvas.current) return;
    const ctx = canvas.current.getContext("2d")!;
    const W = 400, H = 400;
    const imgData = ctx.createImageData(W, H);
    const colorScale = d3.scaleSequential(d3.interpolateInferno).domain([0, 1]);

    for (let y = 0; y < H; y++) {
      for (let x = 0; x < W; x++) {
        const dx = x - W / 2, dy = y - H / 2;
        const val = Math.exp(-(dx*dx + dy*dy) / (2 * sigma * sigma));
        const [r, g, b] = d3.color(colorScale(val))!.rgb();
        const i = (y * W + x) * 4;
        imgData.data[i] = r; imgData.data[i+1] = g;
        imgData.data[i+2] = b; imgData.data[i+3] = 255;
      }
    }
    ctx.putImageData(imgData, 0, 0);
  }, [sigma]);

  return (
    <AbsoluteFill style={{ background: "#000", justifyContent: "center", alignItems: "center" }}>
      <canvas ref={canvas} width={400} height={400} />
    </AbsoluteFill>
  );
};
```

### Notable channels

- [Remotion Showcase](https://www.remotion.dev/showcase/) — GitHub Unwrapped, Spotify Wrapped clones, F1 graphics, basketball trackers.
- [Jonny Burger's YouTube](https://www.youtube.com/@JonnyBurger) — creator demos.

### Fit for the darts project

Strong for the heatmap (canvas + D3 color scales are natural in React) and the animated covariance ellipse (SVG `<ellipse>` with interpolated `rx`, `ry`, `transform`). Weaker for a 3Blue1Brown aesthetic — there are no built-in geometric construction animations. Best choice if the final output needs to live on a web page or in a React app.

---

## 5. Theatre.js

**Elevator pitch:** A visual keyframe timeline editor that lives inside your browser app, primarily for animating existing DOM/Three.js scenes rather than generating new video content.

### License + Maturity

Dual: `@theatre/core` is Apache 2.0; `@theatre/studio` (the editor UI) is AGPL 3.0. v1.0 has been described as "around the corner" for some time; development briefly moved private (team iterating faster) and is being pushed back to public. Last public release: 0.7.x. Caution: the project is less actively developed than Theatre.js 2024 promises suggested; verify current status before committing.

Sources: [theatrejs.com](https://www.theatrejs.com/), [github.com/theatre-js/theatre](https://github.com/theatre-js/theatre)

### Install on macOS 15 / arm64

```bash
npm install @theatre/core @theatre/studio
```

### What it's good at

- **Visual timeline editing:** drag keyframes, tune easing curves in a GUI without rewriting code.
- **Three.js / R3F integration:** excellent for 3D camera fly-throughs and object animations.
- **Fine-tuning motion:** graph editor for speed curves, useful when timing feels robotic.

### What it's bad at

- **Not a rendering pipeline** — produces no standalone video file; you screen-record or use a separate exporter.
- **No math primitives or LaTeX.**
- **AGPL studio license** is problematic if the editing UI is bundled in a commercial product.
- **Maturity uncertainty**: development pace has been inconsistent.

### Hello world (concept — verify against current docs)

```javascript
import { getProject } from "@theatre/core";
import studio from "@theatre/studio";
studio.initialize();

const project = getProject("Darts Demo");
const sheet = project.sheet("Aim");
const dot = sheet.object("AimPoint", { x: 0, y: 0, opacity: 1 });
dot.onValuesChange(({ x, y, opacity }) => {
  // update your canvas/DOM element with x, y, opacity
});
// Then animate the sequence in the Theatre.js Studio GUI
await sheet.sequence.play({ iterationCount: Infinity });
```

### Fit for the darts project

Not well-suited as the primary tool. Useful only if you want to hand-tune specific easing on camera moves or add cinematic polish to a Three.js scene. Not a replacement for Manim or Motion Canvas for math-focused content.

---

## 6. Cavalry

**Elevator pitch:** Procedural 2D motion-graphics app (think "After Effects but data-driven") now free thanks to Canva acquisition; JavaScript scripting for generative animation.

### License + Maturity

Free since April 2026 (acquired by Canva); previously ~£192/year. Enterprise SSO requires Canva Enterprise. macOS + Windows native app. v2.x actively maintained.

Sources: [cavalry.scenegroup.co/pricing](https://cavalry.scenegroup.co/pricing/), [CG Channel announcement](https://www.cgchannel.com/2026/04/canva-makes-motion-graphics-and-animation-app-cavalry-free/)

### Install on macOS 15 / arm64

Download the macOS app from [cavalry.scenegroup.co](https://cavalry.scenegroup.co/). No `brew` formula; it's a `.dmg` installer. arm64 native.

### What it's good at

- **Node-based procedural graph** for generative, data-driven motion graphics.
- **JavaScript scripting layer** with 100+ API calls for custom effectors and data feeds.
- **Live data:** pull from CSV or web API and map values to visual parameters.
- **Motion design aesthetics:** excellent for broadcast-style animated infographics.

### What it's bad at

- **Not code-first:** the primary authoring mode is GUI; code is secondary.
- **No LaTeX rendering.**
- **No direct video output for web** — renders to MOV/MP4, not embeddable JS.
- **Canva dependency concern:** long-term direction may shift toward Canva's commercial goals.
- **No headless/CI rendering** without a running app instance.

### Hello world

Cavalry scripting is invoked from within the app GUI. A minimal script to plot a Gaussian:

```javascript
// Cavalry JavaScript Layer — runs inside the app
const api = require("api");
const W = 400;
for (let i = 0; i < W; i++) {
  const x = (i / W - 0.5) * 6;
  const y = Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI);
  api.setAttr(`points[${i}].position`, [i - W/2, y * 200]);
}
```

### Fit for the darts project

Marginal. The GUI-first workflow is slow for parametric math content. Better for polished motion-graphics packaging of a final result than for the exploratory math animation the darts project needs.

---

## 7. Synfig Studio

**Elevator pitch:** Free open-source 2D animation with mathematical parameter linking — but designed for traditional character animation, not math explainers.

### License + Maturity

GPL 3.0. Actively developed; v1.5.3 released 2024. Cross-platform.

### Install on macOS 15 / arm64

```bash
brew install --cask synfigstudio
```

### What it's good at / bad at

- **Parameter linking via math expressions** is genuinely useful for procedural shapes.
- **NOT math-explainer-friendly:** no LaTeX, no coordinate-system API, steep GUI learning curve.
- **Instability** reported by users on complex projects.

**Verdict for darts project:** Not relevant. Skip.

---

## 8. OpenToonz

**Elevator pitch:** Professional 2D animation studio (used by Studio Ghibli) now open-source. Frame-by-frame and cut-out workflows.

**Verdict for darts project:** Not relevant. Designed for character/cel animation, not data-driven math explainers. Skip.

---

## 9. Notable 2024–2026 Entrants Worth Knowing

### Manim Web (manim-web, varunrao.com)

Browser-based Manim subset — run Manim scenes in the browser without local install. Early-stage, limited API coverage. Useful for demos/sharing but not production. [manim.varunrao.com](https://manim.varunrao.com/)

### AnimG

AI-to-animation pipeline: describe an animation in English, get Manim code out. More a productivity wrapper than a new framework. [animg.app](https://animg.app/en/manim-for-youtube)

### Reanimate (Haskell)

Haskell animation library for SVG explainers. Impressive output quality, LaTeX support, but tiny community. [reanimate.app](https://reanimate.app/) — worth knowing, not worth adopting for a Python-centric team.

---

## Recommendation Table

| Criterion | Manim-CE | ManimGL | Motion Canvas | Remotion | Theatre.js | Cavalry |
|-----------|----------|---------|---------------|----------|------------|---------|
| **Darts project** | ★★★★★ | ★★★☆☆ | ★★★★☆ | ★★★★☆ | ★★☆☆☆ | ★★☆☆☆ |
| **Generic explainer videos** | ★★★★★ | ★★★★☆ | ★★★★☆ | ★★★☆☆ | ★★☆☆☆ | ★★★☆☆ |
| **Speed-to-iterate** | ★★★☆☆ | ★★★☆☆ | ★★★★★ | ★★★★☆ | ★★★★☆ | ★★★☆☆ |
| **LaTeX quality** | ★★★★★ | ★★★★★ | ★★★☆☆ | ★★★☆☆ | ★☆☆☆☆ | ★☆☆☆☆ |
| **Heatmap support** | ★★★★☆ | ★★★☆☆ | ★★☆☆☆ | ★★★★★ | ★☆☆☆☆ | ★★☆☆☆ |
| **3D capability** | ★★★☆☆ | ★★★★☆ | ★★☆☆☆ | ★★☆☆☆ | ★★★★☆ | ★★☆☆☆ |
| **Install friction** | ★★★☆☆ | ★★☆☆☆ | ★★★★★ | ★★★★☆ | ★★★★★ | ★★★★☆ |
| **Open-source / free** | ✅ MIT | ✅ MIT | ✅ MIT | ⚠️ Source-avail | ⚠️ AGPL studio | ✅ Free (Canva) |

### Recommendation summary

1. **Darts project** → **Manim-CE** as primary. `ImageMobject` for NumPy heatmaps, `ParametricFunction` + `ValueTracker` for the ellipse sweep, `MathTex` for annotated formulae. Supplement with **Remotion** if you want a web-embeddable interactive version.

2. **Generic explainer videos** → **Manim-CE** for heavy math; **Motion Canvas** for iterative web-native explainers where voice-over sync matters.

3. **Speed-to-iterate** → **Motion Canvas** wins outright — instant hot-reload in the browser editor, TypeScript autocomplete, no LaTeX compile round-trip.

---

*Sources consulted:*
- [Manim Community docs v0.20.1](https://docs.manim.community/en/stable/)
- [ManimCommunity/manim GitHub](https://github.com/ManimCommunity/manim/releases)
- [3b1b/manim GitHub](https://github.com/3b1b/manim)
- [motion-canvas/motion-canvas GitHub](https://github.com/motion-canvas/motion-canvas)
- [motioncanvas.io](https://motioncanvas.io/)
- [remotion.dev](https://www.remotion.dev/)
- [remotion license](https://www.remotion.dev/docs/license)
- [theatrejs.com](https://www.theatrejs.com/)
- [cavalry.scenegroup.co](https://cavalry.scenegroup.co/pricing/)
- [CG Channel — Cavalry free](https://www.cgchannel.com/2026/04/canva-makes-motion-graphics-and-animation-app-cavalry-free/)
- [Manim awesome list](https://www.manim.community/awesome/)
- [HN: Motion Canvas maturity](https://news.ycombinator.com/item?id=47191043)
