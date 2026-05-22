# STATUS — math_visualisations

> Living audit document. Updated continuously as exploration progresses. Every entry links to the actual artifact so you can dip in anywhere.
>
> Last updated: 2026-05-22

---

## How to read this doc

- **[Tools shortlist](#tools-shortlist)** — every animation/viz toolkit explored, with verdict + folder link
- **[Reference channels & artists](#reference-channels--artists)** — who to draw inspiration from
- **[Darts project status](#darts-project-status)** — first concrete explainer
- **[Open questions for Rémi](#open-questions-for-rémi)** — flagged decisions/tastes I'd like input on (non-blocking)
- **[Research log](#research-log)** — chronological notes

---

## Quick wins so far

- **4 tools with working samples, same darts data across all of them:**
  - **Manim** — 5 scenes (hello, dartboard, heatmap, σ-sweep, samples scatter); see [tools/manim/renders/](./tools/manim/renders/)
  - **matplotlib** — animated heatmap sweep; see [tools/matplotlib/renders/](./tools/matplotlib/renders/)
  - **Typst + CeTZ** — static publication-style trajectory figure; see [tools/typst-cetz/renders/](./tools/typst-cetz/renders/)
  - **p5.js** — interactive single-page demo with draggable aim + σ slider; see [tools/p5js/samples/](./tools/p5js/samples/)
- **6 research docs** mapping the field; 13 tool READMEs seeded — [docs/](./docs/) · [tools/](./tools/)
- **Tibshirani 2011 paper confirmed** as the math foundation — see [docs/research-darts-viz.md](./docs/research-darts-viz.md)
- **Optimal-aim trajectory pre-computed** for 60 σ values (T20 → discontinuous jump to T19 at σ≈0.10 → drift toward bull) — see [tools/manim/samples/_cache/trajectory.npz](./tools/manim/samples/_cache/)
- **3 git commits** with clean history. Not pushed yet — see "Local working state" below.

---

## Tools shortlist

Status legend: 🟢 sample rendered locally · 🟡 installed, render in progress · 🟠 researched, not yet installed · 🔴 ruled out

| Tool | Folder | Status | Best for | Verdict from research |
|------|--------|--------|----------|------------------------|
| **Manim Community 0.20.1** | [tools/manim](./tools/manim/) | 🟢 [renders](./tools/manim/renders/) | The darts project, generic math explainers | **Primary recommendation.** `ImageMobject` accepts NumPy arrays directly (heatmap), `ParametricFunction` + `ValueTracker` drive parametric sweeps, `MathTex` gives real LaTeX when LaTeX is installed. The reference tool. |
| **Matplotlib FuncAnimation** | [tools/matplotlib](./tools/matplotlib/) | 🟡 sample script written, render pending | Quick scientific animations, heatmaps | **Fast baseline.** Lowest friction; same darts heatmap can be rendered in <50 lines of code. Document the styling recipe to get ~70% of Manim quality. |
| **Motion Canvas 3.17** | [tools/motion-canvas](./tools/motion-canvas/) | 🟠 researched | When iteration speed matters | Browser-based hot-reload editor + TypeScript generators. Best for voice-over sync. |
| **Remotion 4.0** | [tools/remotion](./tools/remotion/) | 🟠 researched | React-based motion graphics | Source-available; strong for heatmaps via D3 color scales. Weak on geometric construction animation. |
| **D3.js 7.9** | [tools/d3](./tools/d3/) | 🟠 researched | Bespoke web-interactive figures | Pair with Svelte 5 for Ciechanowski-quality companion articles. |
| **Three.js r184** | [tools/three-js](./tools/three-js/) | 🟠 researched | 3D web visualizations | |
| **p5.js 2.2** | [tools/p5js](./tools/p5js/) | 🟢 [interactive demo](./tools/p5js/samples/01_darts_interactive.html) · [screenshot](./tools/p5js/renders/01_darts_interactive_t19.png) | Live-coding demos, sketches | |
| **Observable Plot / Framework** | [tools/observable](./tools/observable/) | 🟠 researched | Rapid notebook-style prototyping | |
| **Plotly 6.7** | [tools/plotly](./tools/plotly/) | 🟠 researched | Interactive 3D plots, web export | |
| **Vedo / PyVista** | [tools/vedo-pyvista](./tools/vedo-pyvista/) | 🟠 researched | Python 3D scientific | |
| **Typst + CeTZ** | [tools/typst-cetz](./tools/typst-cetz/) | 🟢 [render](./tools/typst-cetz/renders/01_trajectory.png) | Static print-quality figures (no LaTeX needed) | `brew install typst`. Recommended over LaTeX for new projects. |
| **TikZ + PGFPlots** | [tools/tikz-pgfplots](./tools/tikz-pgfplots/) | 🟠 researched | Paper-quality math figures | Tectonic (50MB) > BasicTeX (140MB) > MacTeX (5GB). |
| **MoviePy 2.x** | [tools/moviepy](./tools/moviepy/) | 🟠 researched | Compositing, post-prod glue | Not animation; an editor. |
| **ManimGL** | — | 🔴 | — | 3b1b's personal fork. Don't adopt for new work; manim-ce is strictly better-documented. |
| **Theatre.js, Cavalry, Synfig, OpenToonz** | — | 🔴 | — | Out of scope for technical/math explainers. |
| **glumpy, mayavi** | — | 🔴 | — | Broken on Python 3.14 (or unmaintained). |
| **Blender Python API** | [tools/blender-python](./tools/blender-python/) | ⚪ deferred | Photoreal 3D, render farms | Skipped on first pass; revisit if a project demands photoreal 3D. |

---

## Reference channels & artists

Full catalogue with confirmed tooling and 3 verified URLs per creator: **[docs/reference-channels.md](./docs/reference-channels.md)** (22 creators).

Top-10 must-watch / must-read curated list: **[inspiration/README.md](./inspiration/README.md)**.

Style families identified:
- **Manim-clean-vector** (3b1b, Reducible) — Python + LaTeX. Our default.
- **Slide-Keynote-friendly** (StatQuest) — Apple Keynote only, surprisingly high pedagogy.
- **Unity/Godot simulation** (Sebastian Lague, Acerola, Primer) — C# / C# game engines.
- **Bartosz-interactive-web** (Bartosz Ciechanowski, Distill.pub, Nicky Case) — hand-rolled WebGL/Canvas; the peak craft tier.
- **Hybrid cinematic** (Veritasium, Quanta) — AfterEffects + Unreal + Python; high budget.
- **Physical-analog** (Numberphile, Mathologer) — pen, paper, plus subtle chyrons.

Color palettes documented: Manim default (`#1C1C2E` bg / `#58C4DD` blue / `#F7D96F` yellow), Quanta editorial (midnight blue + coral + gold), Bartosz pastels, Freya Holmer amber-on-dark.

---

## Darts project status

Project entry point: **[projects/darts/README.md](./projects/darts/README.md)** (math, board spec, storyboard, open questions).

Deep dive on visual ideas + prior art: **[docs/research-darts-viz.md](./docs/research-darts-viz.md)**.

### Progress checklist

- [x] **Math foundation** — Tibshirani 2011 paper located, summarised
- [x] **Dartboard spec verified** — WDF dimensions and sector order (20-1-18-4-13-6-10-15-2-17-3-19-7-16-8-11-14-9-12-5)
- [x] **Storyboard drafted** — 3 candidate narrative arcs in research doc
- [x] **Score field + Monte Carlo math implemented** — [tools/manim/samples/dartboard.py](./tools/manim/samples/dartboard.py)
- [x] **Dartboard renders cleanly in Manim** — [renders/02_dartboard_720p30.mp4](./tools/manim/renders/02_dartboard_720p30.mp4)
- [x] **Static expected-score heatmap renders** — [renders/03_heatmap_720p30.mp4](./tools/manim/renders/03_heatmap_720p30.mp4) · [still PNG](./tools/manim/renders/03_heatmap_still.png)
- [x] **Optimal-aim trajectory pre-computed** for 60 σ values
- [x] **σ-sweep animated scene rendered** — [Manim 480p15](./tools/manim/renders/04_sigma_sweep_480p15.mp4) · [matplotlib MP4](./tools/matplotlib/renders/01_heatmap_sweep.mp4)
- [x] **Same heatmap in matplotlib** for apples-to-apples — see `tools/matplotlib/samples/01_animated_heatmap.py` (renders the same data as Manim's 03_heatmap.py but in a single MP4 sweep)
- [ ] **Polish σ-sweep** at 720p30, add brighter trail, slow the jump for legibility
- [ ] **Choose primary animation tool** for the final video
- [ ] **Voiceover script + final composited video**

### Current best stills

| | |
|---|---|
| ![Dartboard](./tools/manim/renders/02_dartboard_still.png) | ![σ-sweep mid (σ≈0.09, still T20)](./tools/manim/renders/04_sigma_sweep_still_mid.png) |
| ![Heatmap σ=0.20](./tools/manim/renders/03_heatmap_still.png) | ![σ-sweep end (σ=0.35, near bull, trail visible)](./tools/manim/renders/04_sigma_sweep_still_end.png) |
| ![250 samples at T20, σ=0.10](./tools/manim/renders/05_samples_scatter_still_late.png) | ![Typst static trajectory figure](./tools/typst-cetz/renders/01_trajectory.png) |
| ![p5.js interactive — aim at T19, σ=0.18, live E[score]=14.6](./tools/p5js/renders/01_darts_interactive_t19.png) | |

---

## Open questions for Rémi

These are non-blocking — I keep exploring. Answer when you can. Each is also linked from the artifact it pertains to so you can dive into the context.

### Production specs

1. **Target spec** — YouTube 1080p / 4K, 30 vs 60 fps, 16:9 only or also a 9:16 short-form cut? (affects all renders)
2. **Length per video** — short (3-5 min), medium (8-12 min), or long-form (15-25 min)?
3. **Voiceover** — narrating yourself, AI-narrated, or text-on-screen only (Reducible-style)?
4. **Interactive companion** — also want a web-interactive Bartosz-style page, or only the video?

### Identity

5. **Palette + typography** — adopt one of the surveyed palettes (Manim default? Quanta editorial?) or define your own? I'll standardize across all tools' samples once we have a pick.
6. **Repo name + brand** — keep `math_visualisations` or rebrand for a channel? (Public so it'll surface in search.)

### Darts specifics

7. **Path to your Monte Carlo solver** — drop a path / repo URL and I'll wire it in, or do you prefer this repo to keep its own reimplementation (currently has one)?
8. **Anisotropic vs isotropic covariance** — research and the Tibshirani paper assume general 2×2 Σ. For the explainer, do you want to start isotropic (σ²I) for clarity, then "unlock" the full Σ for a final twist? Or full Σ from the start?
9. **σ-sweep range** — current default sweeps σ from 0.012 to 0.35 board units (≈ 2mm to 60mm). Realistic for what player skill level? Tibshirani used measured σ from amateur/pro players ≈ 1cm–6cm — happy to match that.
10. **The "twist" moment** — research suggests the most surprising visual moment is the **discontinuous jump T20 → T19** at σ ≈ 17mm. Plant this as the climax, or work toward a different revelation?

### Local environment

11. **LaTeX** — `brew install --cask basictex` needs admin (didn't auto-install). Options:
    - Install BasicTeX with `sudo` (you, when you're back) — biggest compatibility surface
    - Use Tectonic (`brew install tectonic`, no sudo, 50MB) — works for TikZ/Typst; haven't yet verified Manim integration
    - Skip LaTeX entirely (use `Text` not `MathTex`)
    Which? I've been using plain `Text` to keep moving; equation typography in renders is currently Unicode rather than real LaTeX.

---

## What I'd build next (prioritised)

When you're ready, here's how I'd extend this in roughly decreasing ROI. Pick any subset; I can run autonomously again.

1. **Naive-vs-optimal split-screen Manim scene** — same dartboard, same σ, two aim policies side-by-side, race the expected score over 1000 samples. The clearest "money shot" for a video.
2. **Dynamic-σ heatmap Manim scene** — like `04_sigma_sweep` but with the heatmap actually updating as σ changes (currently the heatmap is implicit; the sweep only shows the argmax + trail). Heavier to render but visually striking.
3. **Anisotropic σ branch** — replace `σ²I` with a full 2×2 Σ to show how directional bias changes the optimal aim. Story turn for the second half of the video.
4. **D3.js or Svelte+D3 web sample** — research says Svelte 5 + D3 is the closest open-source path to Bartosz Ciechanowski quality. Build the same heatmap + slider as a Svelte component → companion-article quality.
5. **Plotly 3D surface** — `E[score](aim_x, aim_y)` as a 3D height map. Different tool, different angle, valid for a "what if we visualised it in 3D" beat.
6. **Vedo or PyVista 3D dartboard** — the dartboard as a physical 3D object with a camera move. Bigger lift; only worth it if you want photoreal 3D in the explainer.
7. **Audio scratch track + voiceover** — once you've answered the production-spec questions, draft a script for the video and start aligning beats to scene timings.

Each of these is a separate atomic chunk; the existing scaffold (`STATUS.md`, the npz cache, the `score_at`/`expected_score_field` Python module) means none of them start from scratch.

## Local working state (for when you take over)

- **Git status:** clean. 3 commits on `main` (`f9295c1` initial, `d673644` scaffold + Manim/matplotlib, then σ-polish/Typst, then scatter, then p5.js).
- **Not pushed yet** — `git push origin main` from `/Users/remi/math_visualisations` when you want it on GitHub. I did not push without explicit go-ahead.
- **Python venvs** at `tools/manim/.venv` (3.12, Manim CE 0.20.1 + scipy + matplotlib) and `tools/matplotlib/.venv` (3.12, matplotlib + scipy + imageio-ffmpeg). Both excluded from git.
- **No LaTeX** installed. Open Q #11 above. Manim renders use `Text`, not `MathTex`. Easy to add later.
- **Typst** installed system-wide via `brew install typst` (0.14.2).
- **Playwright chromium** downloaded to `~/Library/Caches/ms-playwright/` — used to capture the p5.js screenshots; you can reuse it for recording any web demo to MP4 later.

## Research log

- **2026-05-22 09:43** — Repo cloned (initial commit only). Scaffolded folder structure under `tools/`, `docs/`, `projects/darts/`, `inspiration/`.
- **2026-05-22 09:49** — 6 Sonnet research agents dispatched in parallel (code-animation, Python viz, web viz, reference channels, static figures, darts prior art).
- **2026-05-22 09:53** — Manim CE 0.20.1 installed into `tools/manim/.venv` (Python 3.12 — 3.14 wheel availability not yet confirmed for `manimpango`).
- **2026-05-22 09:55** — Hello-world Manim scene rendered. `[01_hello_480p15.mp4](./tools/manim/renders/01_hello_480p15.mp4)`
- **2026-05-22 09:58** — Regulation dartboard rendered (`build_dartboard()` reusable). `[02_dartboard_720p30.mp4](./tools/manim/renders/02_dartboard_720p30.mp4)`
- **2026-05-22 09:58** — Expected-score heatmap (σ=0.20) overlaid via `ImageMobject` + Gaussian-FFT convolution. `[03_heatmap_720p30.mp4](./tools/manim/renders/03_heatmap_720p30.mp4)`
- **2026-05-22 10:00** — Research agents 1, 2, 5, 6 completed (code-animation, Python viz, static figures, darts). Tool READMEs seeded in `tools/{manim, matplotlib, plotly, vedo-pyvista, moviepy, tikz-pgfplots, typst-cetz, motion-canvas, remotion}/README.md`.
- **2026-05-22 10:00** — Optimal-aim trajectory pre-computed: 60 σ values, T20 → T19 jump observed near σ≈0.10 → drift toward bull at σ≈0.35.
- **2026-05-22 10:02** — Research agents 3, 4 completed (web viz, reference channels). All 6 agents done.
- **2026-05-22 10:17** — Matplotlib heatmap sweep rendered (80 frames). `[01_heatmap_sweep.mp4](./tools/matplotlib/renders/01_heatmap_sweep.mp4)`
- **2026-05-22 10:20** — Manim σ-sweep rendered after fixing updater-arg name (`_dt` → `dt`). Shows trajectory dots descending from T20 to T19 to bull as σ grows. `[04_sigma_sweep_480p15.mp4](./tools/manim/renders/04_sigma_sweep_480p15.mp4)`
- **2026-05-22 10:22** — Polished σ-sweep at 720p30 (slower sweep, bigger trail markers). `[04_sigma_sweep_720p30.mp4](./tools/manim/renders/04_sigma_sweep_720p30.mp4)`
- **2026-05-22 10:25** — Installed Typst 0.14.2 (`brew install typst`, no sudo needed). Built static publication-style trajectory figure with CeTZ — same data as Manim sample, rendered to PNG/PDF. `[01_trajectory.png](./tools/typst-cetz/renders/01_trajectory.png)`. Three tools now have working samples (Manim, matplotlib, Typst). Initial scaffold committed to git (commit `d673644`).
- **2026-05-22 10:30** — Added Monte Carlo samples-scatter Manim scene: 250 darts thrown at T20 aim with σ=0.10, color-coded by score, accumulating to E[score] ≈ 19 — the explanatory beat that drives home "T20 is not where you should aim with finite precision". `[05_samples_scatter_720p30.mp4](./tools/manim/renders/05_samples_scatter_720p30.mp4)` · `[still](./tools/manim/renders/05_samples_scatter_still_late.png)`
- **2026-05-22 10:30** — Built p5.js interactive demo: single-HTML page with draggable aim, σ slider, n-samples slider, "Aim T20/Bull/T19" quick buttons. Captured 2 representative screenshots via headless Playwright (chromium downloaded for the capture). 4 tool categories now have working samples (Manim, matplotlib, Typst, p5.js).
