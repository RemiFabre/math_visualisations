# Static Publication-Quality Math Figures — Research Notes

> Agent 5 output · May 2026  
> Scope: still frames for thumbnails, chapter markers, blog posts, and paper-style figures.  
> Project context: darts Monte Carlo explainer.

---

## Table of Contents

1. [TikZ / PGFPlots](#1-tikz--pgfplots)
2. [Asymptote](#2-asymptote)
3. [Typst + CeTZ](#3-typst--cetz)
4. [matplotlib pgf backend + tikzplotlib](#4-matplotlib-pgf-backend--tikzplotlib)
5. [Inkscape + TexText](#5-inkscape--textext)
6. [MetaPost](#6-metapost)
7. [draw.io / Diagrams.net](#7-drawio--diagramsnet)
8. [Mermaid](#8-mermaid)
9. [Excalidraw](#9-excalidraw)
10. [Penrose](#10-penrose)
11. [Special: Tectonic vs MacTeX vs nothing](#special-section-tectonic-vs-mactex-vs-nothing)
12. [Special: Penrose maturity verdict](#special-section-penrose-maturity-verdict)
13. [Recommendation table](#recommendation-table)

---

## 1. TikZ / PGFPlots

**One-line pitch:** The de-facto standard for publication-quality figures in academic papers — if it appeared in a Nature or JMLR figure, it was probably TikZ.

### Install path on macOS 15 arm64

TikZ is bundled inside every major TeX distribution. You do **not** install TikZ separately; you install a TeX distribution that includes it.

| Option | Download size | Command |
|--------|--------------|---------|
| **MacTeX** (full, recommended) | ~5 GB | Download PKG from [tug.org/mactex](https://tug.org/mactex/) |
| **BasicTeX** (minimal) | ~140 MB | Download PKG from [tug.org/mactex/morepackages.html](https://tug.org/mactex/morepackages.html), then `sudo tlmgr install pgf pgfplots` |
| **Tectonic** (see §Special) | ~50 MB binary | `brew install tectonic` — downloads packages on demand |

Latest versions as of 2025: TikZ 3.1.9a, PGFPlots 1.18.2 (released August 2025).

After MacTeX/BasicTeX: all TeX binaries land in `/Library/TeX/texbin/`; add to `$PATH` if needed.

### Strengths for math figures

- Pixel-perfect vector output at any scale (PDF-native).
- Full LaTeX math rendering at zero extra cost — `$\mathcal{N}(\mu, \Sigma)$` in any label.
- PGFPlots handles data plots (scatter, heatmap, contour) directly from CSV.
- Huge ecosystem: `\usetikzlibrary{arrows.meta,positioning,calc,patterns,decorations}`.
- Externalization (`\tikzexternalize`) caches compiled sub-figures as standalone PDFs.
- Widely understood — StackExchange answers for virtually every edge case.

### Weaknesses

- Verbose syntax; a simple annotated heatmap can be 80+ lines.
- Compilation is slow without externalization.
- Requires a working TeX installation (~140 MB minimum).
- Debugging error messages are cryptic.
- No interactive preview; you edit → compile → view cycle.

### Short working example — Gaussian ellipse on a circle

```latex
% compile: pdflatex dart_ellipse.tex  (or: tectonic dart_ellipse.tex)
\documentclass[tikz,border=4pt]{standalone}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}

\begin{document}
\begin{tikzpicture}
  % Dartboard circle
  \draw[gray, thick] (0,0) circle (2cm);
  \node[gray] at (2.3,0) {\small bullseye};

  % 1-sigma Gaussian ellipse (covariance major=1.2, minor=0.6, angle=30deg)
  \draw[blue!70!black, thick, rotate=30]
    (0,0) ellipse (1.2cm and 0.6cm);

  % Mean point
  \filldraw[red] (0.3, 0.2) circle (2pt)
    node[above right] {$\boldsymbol{\mu}$};

  % Annotation
  \draw[->, >=stealth, orange] (0.8,-0.9)
    -- (0.55, 0.05)
    node[midway, right] {$1\sigma$ contour};

  % Axis labels (PGFPlots-style)
  \node at (0,-2.7) {%
    $p(\mathbf{x}) = \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$};
\end{tikzpicture}
\end{document}
```

### Output formats and DPI

- Primary output: **PDF** (lossless vector, press-ready).
- Convert to PNG: `convert -density 300 figure.pdf figure.png` (ImageMagick) or `pdftoppm -r 300`.
- Convert to SVG: `pdf2svg figure.pdf figure.svg` (install: `brew install pdf2svg`).
- For web: 300 DPI PNG or SVG export; TikZ figures are inherently resolution-independent.

### Fit for darts project

Excellent. PGFPlots supports 2D heatmaps (`matrix plot*`), contour overlays, and scatter plots. A frozen heatmap can be imported as a PNG and overlaid with annotated TikZ layers for the ellipse, mean point, and equation labels. The LaTeX-quality math typesetting matches any paper-style figure.

---

## 2. Asymptote

**One-line pitch:** A C++-syntax descriptive vector language with built-in 3D and tight LaTeX integration — the tool of choice when TikZ 3D feels too painful.

### Install path on macOS 15 arm64

```bash
brew install asymptote   # version 3.11; native arm64 bottle
```

Asymptote also ships with MacTeX (full version). For standalone use, `brew` is cleanest. Requires a LaTeX distribution for label rendering (use the same MacTeX/BasicTeX/Tectonic path as TikZ).

### Strengths for math figures

- Native 3D with OpenGL preview (`-V` flag) and PDF-embedded interactive PRC objects.
- LaTeX labels rendered natively — no separate label-render step.
- Coordinate geometry feels natural: `draw(circle((0,0), 2));`, `label("$\mu$", (0,0));`.
- Can be embedded directly in LaTeX files via `\begin{asy}...\end{asy}` with `asymptote.sty`.
- Produces EPS or PDF; 2D output is PostScript-perfect.

### Weaknesses

- Niche user base; fewer Stack Overflow answers than TikZ.
- C++ syntax is verbose for simple figures.
- 3D interactive output (PRC) only works inside Adobe Acrobat — not web-friendly.
- Requires a LaTeX installation for label rendering.
- Slower iteration than Python-based tools.

### Short working example — Gaussian ellipse on a circle

```asymptote
// dart_ellipse.asy  →  asy -f pdf dart_ellipse.asy
import graph;
size(6cm);
defaultpen(fontsize(10pt));

// Dartboard boundary
draw(circle((0,0), 2), gray+linewidth(1.2));
label("bullseye", (2.3, 0), gray);

// 1-sigma Gaussian ellipse (rotated 30 degrees)
path ellipse = scale(1.2, 0.6) * unitcircle;
draw(rotate(30) * ellipse, blue+linewidth(1.2));

// Mean point
pair mu = (0.3, 0.2);
dot(mu, red+4);
label("$\boldsymbol{\mu}$", mu+(0.15,0.15));

// Annotation arrow
draw((0.8,-0.9){up}..{dir(120)}(0.55, 0.05),
     orange, Arrow);
label("$1\sigma$ contour", (0.9,-0.6), orange);

// Equation below
label("$p(\mathbf{x}) = \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$",
      (0, -2.7));
```

Compile: `asy -f pdf dart_ellipse.asy` → produces `dart_ellipse.pdf`.

### Output formats and DPI

- Native: **EPS** and **PDF** (vector).
- PNG via: `asy -f png -density 300 dart_ellipse.asy`.
- SVG: `asy -f svg dart_ellipse.asy`.

### Fit for darts project

Good for pure-geometry figures and 3D covariance visualisations. Less convenient than TikZ for overlay-on-raster-heatmap workflows.

---

## 3. Typst + CeTZ

**One-line pitch:** A fast, modern LaTeX replacement with Markdown-like syntax; CeTZ is its TikZ equivalent — draw in Typst without touching LaTeX at all.

### Install path on macOS 15 arm64

```bash
brew install typst        # version 0.14.2; native arm64 bottle
```

CeTZ is a **Typst package** — no separate install. Reference it at the top of your `.typ` file:

```typst
#import "@preview/cetz:0.5.2": canvas, draw
```

Typst downloads the package from [typst.app/universe/package/cetz](https://typst.app/universe/package/cetz/) on first compile. Current CeTZ version: **0.5.2** (released May 7, 2026).

### Strengths for math figures

- Zero LaTeX install required — Typst handles math rendering natively.
- Sub-second incremental compilation (`typst watch` gives live PDF preview).
- CeTZ API is deliberately TikZ-inspired, so TikZ knowledge transfers.
- Typst math syntax is cleaner than LaTeX: `$cal(N)(mu, Sigma)$`.
- CeTZ 0.5.2 includes chart and plot libraries (`cetz-plot`).
- Output is always a clean PDF; PNG/SVG via third-party converters.

### Weaknesses

- Much younger ecosystem than TikZ — fewer examples, libraries, and answers.
- `cetz-plot` is still maturing; complex heatmaps require manual code.
- Not accepted by most academic journals (which require LaTeX source).
- SVG export requires `typst compile --format svg` — SVG support is experimental in some versions.
- No equivalent of `\tikzexternalize` caching (but compilation is already fast).

### Short working example — Gaussian ellipse on a circle

```typst
// dart_ellipse.typ  →  typst compile dart_ellipse.typ
#import "@preview/cetz:0.5.2": canvas, draw

#set page(width: 8cm, height: 8cm, margin: 0.5cm)

#canvas({
  import draw: *

  // Dartboard boundary
  circle((0,0), radius: 2, stroke: gray + 1.2pt)
  content((2.4, 0), text(fill: gray)[bullseye])

  // 1-sigma Gaussian ellipse (rotated 30 deg)
  group({
    rotate(30deg)
    ellipse((0, 0), a: 1.2, b: 0.6,
            stroke: blue.darken(30%) + 1.2pt)
  })

  // Mean point
  circle((0.3, 0.2), radius: 0.06, fill: red, stroke: none)
  content((0.5, 0.38), $bold(mu)$)

  // Annotation
  bezier-through((0.8, -0.9), (0.65, -0.3), (0.55, 0.05),
                 stroke: orange, mark: (end: ">"))
  content((1.05, -0.6), text(fill: orange)[$1 sigma$ contour])

  // Equation below diagram
  content((0, -2.8),
    $p(bold(x)) = cal(N)(bold(mu), bold(Sigma))$)
})
```

### Output formats and DPI

- Primary: **PDF** via `typst compile dart_ellipse.typ`.
- PNG: `typst compile --format png --ppi 300 dart_ellipse.typ`.
- SVG: `typst compile --format svg dart_ellipse.typ` (experimental).

### Fit for darts project

Very good for blog-post-style figures where you control the full document. Not ideal if the pipeline must produce LaTeX-compatible output. The fast compile loop makes iterating on annotated figures pleasant.

---

## 4. matplotlib pgf backend + tikzplotlib

**One-line pitch:** Get LaTeX-quality fonts and seamless document integration from the Python plots you already have.

### Install path on macOS 15 arm64

```bash
# matplotlib pgf backend: already in matplotlib, but needs a LaTeX install
pip install matplotlib         # if not already present

# For pgf backend rendering:
brew install tectonic           # or install BasicTeX/MacTeX

# For tikzplotlib (convert matplotlib → TikZ source):
pip install tikzplotlib          # v0.10.1, last released 2022
```

### Strengths for math figures

**matplotlib pgf backend:**
- Uses XeLaTeX/LuaLaTeX to render all text → fonts in the figure *exactly* match the document.
- `plt.savefig('figure.pgf')` embeds raw PGF commands for direct `\input{}` in LaTeX.
- `plt.savefig('figure.pdf')` produces a standalone press-ready PDF.
- `rcParams["text.usetex"] = True` with `"pgf.rcfonts": False` gives Computer Modern fonts.
- Works with any matplotlib plot, including imshow() heatmaps.

**tikzplotlib:**
- Converts a matplotlib figure to editable TikZ/PGFPlots source.
- Useful when a collaborator needs to tweak the figure in a LaTeX editor.

### Weaknesses

- Requires a working LaTeX install for the pgf backend to render text.
- tikzplotlib is **effectively unmaintained** (last release v0.10.1, January 2022; 101 open issues, 36 pending PRs). Do not rely on it for new work.
- 3D plots are not supported by tikzplotlib.
- pgf compilation is slower than a plain `savefig('figure.png')` because it shells out to XeLaTeX.
- Font size mismatches between figure text and document body require manual `rcParams` tuning.

### Short working example — heatmap with LaTeX labels via pgf backend

```python
# dart_heatmap.py
import numpy as np
import matplotlib
matplotlib.use("pgf")
import matplotlib.pyplot as plt

matplotlib.rcParams.update({
    "pgf.texsystem": "xelatex",
    "text.usetex": True,
    "font.family": "serif",
    "pgf.rcfonts": False,
})

rng = np.random.default_rng(42)
x = rng.multivariate_normal([0, 0], [[0.5, 0.3],[0.3, 0.4]], 500)

fig, ax = plt.subplots(figsize=(4, 4))
h = ax.hist2d(x[:,0], x[:,1], bins=30, cmap="hot", density=True)
ax.set_xlabel(r"$x_1$ (horizontal offset)")
ax.set_ylabel(r"$x_2$ (vertical offset)")
ax.set_title(r"Dart throw density: $p(\mathbf{x}) = \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$")
fig.colorbar(h[3], ax=ax, label=r"density")

fig.savefig("dart_heatmap.pdf")   # standalone PDF
fig.savefig("dart_heatmap.pgf")   # embeddable PGF snippet
```

Include in a LaTeX document:
```latex
\usepackage{pgf}
\input{dart_heatmap.pgf}
```

### Output formats and DPI

- PDF (vector) via `savefig('fig.pdf')`.
- PGF source via `savefig('fig.pgf')`.
- PNG: `savefig('fig.png', dpi=300)` — bypasses pgf, no LaTeX fonts.
- SVG: `savefig('fig.svg')` — bypasses pgf, no LaTeX fonts.

For LaTeX fonts in SVG, use pgf → then `pdf2svg`.

### Fit for darts project

Ideal if the darts figures are already being generated in Python (e.g., as part of a simulation pipeline). The heatmap from `hist2d` or `imshow` can be saved as a PDF or PGF snippet with publication-quality fonts for a blog post or paper.

---

## 5. Inkscape + TexText

**One-line pitch:** Draw complex figures visually with a full SVG editor, then drop in typeset LaTeX equations as re-editable SVG objects.

### Install path on macOS 15 arm64

1. Download Inkscape 1.4.4 arm64 DMG from [inkscape.org/release/1.4.4/mac-os-x](https://inkscape.org/release/inkscape-1.4.4/mac-os-x/) and drag to Applications.
2. Install a LaTeX distribution (BasicTeX or Tectonic; see §Special section).
3. Install TexText 1.12.0:
   - Download the `.zip` from the [TexText GitHub releases](https://github.com/textext/textext/releases).
   - Unzip and copy the `textext` folder to `~/.config/inkscape/extensions/`.
   - Restart Inkscape; find TexText under Extensions → Text → TexText.

**Caution:** TexText maintainers do not own a macOS machine. macOS Inkscape's Python subsystem is sometimes broken. Track [github.com/textext/textext/issues/218](https://github.com/textext/textext/issues/218) if it fails.

### Strengths for math figures

- WYSIWYG editing — good for non-programmers or complex layout adjustments.
- TexText renders any LaTeX fragment to a scalable SVG group, re-editable later.
- Export to SVG, PDF, PNG at any resolution via File → Export.
- Good for annotating raster screenshots (e.g., a frozen video frame).

### Weaknesses

- Not scriptable / reproducible — every change requires GUI interaction.
- macOS support is fragile (see known TexText issues above).
- SVG files grow complex quickly; version-controlling is painful.
- Not suitable for parametric or data-driven figures.

### Short working example

1. Open Inkscape; draw a circle and an ellipse for the dartboard.
2. Extensions → Text → TexText → type `$p(\mathbf{x}) = \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$` → Render.
3. Position the rendered formula below the ellipse.
4. File → Export as PDF or PNG (set DPI to 300).

### Output formats and DPI

- SVG (native), PDF, PNG at user-specified DPI.
- EPS via `inkscape --export-eps`.

### Fit for darts project

Practical for **one-off annotations** on a frozen video frame — e.g., adding an equation label to a screenshot of the simulation. Not suitable for reproducible, parametric figure generation.

---

## 6. MetaPost

**One-line pitch:** Donald Knuth's Metafont descendant — pure vector elegance, beloved in academic typography, but showing its age.

### Install path on macOS 15 arm64

MetaPost is bundled in MacTeX and BasicTeX — it is the `mpost` binary. With BasicTeX:

```bash
# After installing BasicTeX (mpost is included):
which mpost   # → /Library/TeX/texbin/mpost
```

No separate install needed if you have any MacTeX-family distribution.

### Strengths for math figures

- Bézier curves and exact geometry: the language was *designed* for this.
- TeX label rendering built-in via `btex...etex` blocks.
- Produces clean EPS/PDF with minimal overhead.
- Long history in academic publishing (math and physics journals).

### Weaknesses

- Syntax is archaic and unintuitive to modern developers.
- No active feature development (maintenance-only).
- 3D support requires the `featpost` package, which is limited.
- Far fewer learning resources than TikZ.
- Superseded in practice by TikZ for all new work.

### Short working example

```metapost
% dart_ellipse.mp  →  mpost dart_ellipse.mp  (produces dart_ellipse.1 as EPS)
beginfig(1);
  u := 1cm;

  % Dartboard circle
  draw fullcircle scaled 4u withcolor .6white withpen pencircle scaled 1.2pt;

  % Gaussian ellipse (rotated 30 deg, major=2.4u, minor=1.2u)
  draw fullellipse xscaled 2.4u yscaled 1.2u rotated 30
    withcolor (0,.3,.8) withpen pencircle scaled 1.2pt;

  % Mean point
  fill fullcircle scaled 4pt shifted (.6u, .4u) withcolor red;
  label.urt(btex $\boldsymbol{\mu}$ etex, (.6u, .4u));

  % Equation
  label(btex $p(\mathbf{x}) = \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$ etex,
        (0, -2.7u));
endfig;
end
```

### Output formats and DPI

- EPS (native); convert to PDF with `epstopdf dart_ellipse.1`.
- PNG: `convert -density 300 dart_ellipse.1 dart_ellipse.png`.

### Fit for darts project

Not recommended for new work. If you already know MetaPost, it produces beautiful output — but TikZ or Typst+CeTZ are better investments of learning time.

---

## 7. draw.io / Diagrams.net

**One-line pitch:** A free, browser-based diagramming tool best suited for flowcharts and system diagrams — not math figures.

### Install path on macOS 15 arm64

- **Web**: [app.diagrams.net](https://app.diagrams.net) — no install.
- **Desktop**: Download DMG from [github.com/jgraph/drawio-desktop/releases](https://github.com/jgraph/drawio-desktop/releases) (arm64 build available).

### Strengths

- Zero friction for flowcharts, architecture diagrams, decision trees.
- Exports to SVG, PDF, PNG (though CLI SVG export does not render MathJax formulas — [known issue](https://github.com/jgraph/drawio-desktop/issues/223)).
- Good for conceptual figures (e.g., "Monte Carlo loop" flowchart for a blog post).

### Weaknesses

- MathJax support is partial and does not export correctly to SVG via CLI.
- Not scriptable — no way to generate figures from data.
- No LaTeX-quality typesetting.
- Not suitable for data-driven or parametric figures.

### Fit for darts project

Limited. Acceptable only for high-level conceptual flowcharts (e.g., the algorithm loop). Use TikZ or Typst for anything involving equations or data.

---

## 8. Mermaid

**One-line pitch:** Markdown-style text-to-diagram for flowcharts and sequence diagrams — not for math or data figures.

### Install path on macOS 15 arm64

```bash
npm install -g @mermaid-js/mermaid-cli   # provides mmdc CLI
```

### Strengths

- Effortless flowcharts and sequence diagrams from plain text.
- Renders inside GitHub READMEs natively.
- Math support via `$$ ... $$` delimiters (KaTeX, since v10.9.0) — but you must supply KaTeX stylesheets separately.
- SVG output.

### Weaknesses

- No data plotting, no coordinate geometry, no parametric curves.
- Math rendering in exported SVG is unreliable without correct KaTeX setup.
- Not intended for publication figures.

### Fit for darts project

Not suitable for the core figures. Could be used in a blog post to show the Monte Carlo algorithm as a flowchart.

---

## 9. Excalidraw

**One-line pitch:** Hand-drawn aesthetic vector diagrams in a browser — charming for explainer sketches, not for publication precision.

### Install path on macOS 15 arm64

- **Web**: [excalidraw.com](https://excalidraw.com) — no install.
- **VS Code extension**: Excalidraw VS Code (local `.excalidraw` files).

### Strengths

- Hand-drawn style is approachable and popular in technical blog posts.
- SVG and PNG export (with embedded scene data for re-editing).
- Fonts embedded as `@font-face` in exported SVG — renders correctly without external deps.
- Fast to sketch concepts.

### Weaknesses

- Not suitable for precise mathematical figures (no coordinate grid, no data import).
- No LaTeX math rendering.
- Hand-drawn style may clash with academic publication norms.
- Not scriptable.

### Fit for darts project

Good for thumbnail sketches or blog-post illustration of the *concept* (e.g., a rough dartboard sketch). Not for the actual data visualisation.

---

## 10. Penrose

**One-line pitch:** A CMU research system that generates mathematical diagrams from declarative constraint-based notation — powerful concept, still maturing.

### Install path on macOS 15 arm64

- **Browser editor**: [penrose.cs.cmu.edu/try](https://penrose.cs.cmu.edu/try) — no install; fastest way to evaluate.
- **npm** (local): `npm install @penrose/core` (MIT license; see [github.com/penrose/penrose](https://github.com/penrose/penrose)).

### Three DSLs

| DSL | Role |
|-----|------|
| **Substance** | Declare mathematical objects: `AutoSet S`, `Point p`, `Belongs p S` |
| **Style** | Visual encoding: how to draw each object type |
| **Domain** | Type hierarchy for the domain |

### Current status

- Version **v3.3.0**, released September 28, 2025.
- 7.9k GitHub stars; 2,773 commits; MIT licensed.
- Active Discord community and documentation at [penrose.cs.cmu.edu/docs](https://penrose.cs.cmu.edu/docs).

See dedicated verdict below in [Special: Penrose maturity verdict](#special-section-penrose-maturity-verdict).

---

## Special Section: Tectonic vs MacTeX vs nothing

### The problem

TikZ requires LaTeX. MacTeX is the standard macOS distribution but downloads ~5 GB. Is there a lighter path?

### Option 1 — MacTeX (full)

- **Download**: PKG installer from [tug.org/mactex](https://tug.org/mactex/) (~5 GB download, ~7 GB installed).
- **What you get**: Everything — TeX, LaTeX, LuaLaTeX, XeLaTeX, BibTeX, Biber, MetaPost, every CTAN package, GUI apps (TeXShop, TeX Live Utility).
- **TikZ/PGFPlots**: Included, up to date. Zero extra steps.
- **When to use it**: You plan to do serious LaTeX work (papers, theses). One install, zero friction ever after.

### Option 2 — BasicTeX (minimal MacTeX subset)

- **Download**: PKG from [tug.org/mactex/morepackages.html](https://tug.org/mactex/morepackages.html) (~140 MB download).
- **What you get**: The TeX Live core: `pdflatex`, `xelatex`, `lualatex`, `mpost`, `tlmgr`. GUI apps and most packages are excluded.
- **TikZ/PGFPlots**: **Not bundled** — install via:
  ```bash
  sudo tlmgr update --self
  sudo tlmgr install pgf pgfplots collection-fontsrecommended
  ```
  Each `tlmgr install` downloads from CTAN. A TikZ-capable BasicTeX ends up around 300–400 MB on disk.
- **When to use it**: You want LaTeX for figures only and prefer a smaller install. More setup friction than MacTeX.

### Option 3 — Tectonic (lowest friction)

- **Download**: Single ~50 MB binary.
  ```bash
  brew install tectonic          # v0.16.9; native arm64 bottle
  # or:
  curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net | sh
  ```
- **What you get**: A self-contained XeTeX engine that **auto-downloads packages on first use** from a TeX Live bundle hosted at `https://relay.fullyjustified.net/`. No `tlmgr`, no manual package installs.
- **TikZ/PGFPlots support**: Works for the vast majority of TikZ usage. Tectonic's bundle tracks TeX Live; TikZ 3.1.9a and PGFPlots 1.18.2 are available. Some niche packages may lag or be absent.
- **Known limitations**:
  - Built on XeTeX, not pdfLaTeX or LuaLaTeX. XeTeX is no longer actively developed; some `microtype` features (e.g., character protrusion) are limited.
  - No V2 `tectonic.toml` project file required for standalone `.tex` files — just `tectonic file.tex`.
  - Offline-first workflows need a pre-warm step: compile once with network access to cache packages in `~/.cache/Tectonic/`.
- **Docs**: [tectonic-typesetting.github.io/book/latest](https://tectonic-typesetting.github.io/book/latest/)

### Option 4 — Nothing (Typst instead)

If you are willing to move away from LaTeX entirely, **Typst + CeTZ** (`brew install typst`, no LaTeX at all) is the lowest-friction path to publication-quality vector figures with rendered math. The trade-off is losing compatibility with LaTeX-only journals and the TikZ ecosystem.

### Verdict

| Goal | Recommendation |
|------|---------------|
| One-off TikZ figure, minimal install | **Tectonic** (`brew install tectonic`) |
| Serious LaTeX work (papers, theses) | **MacTeX** |
| Small install, full `tlmgr` control | **BasicTeX** + manual `tlmgr install pgf pgfplots` |
| No LaTeX at all | **Typst + CeTZ** |

---

## Special Section: Penrose Maturity Verdict

**Site**: [penrose.cs.cmu.edu](https://penrose.cs.cmu.edu)  
**Paper**: "Penrose: From Mathematical Notation to Beautiful Diagrams", SIGGRAPH 2020 — [penrose.cs.cmu.edu/siggraph20](https://penrose.cs.cmu.edu/siggraph20)  
**GitHub**: [github.com/penrose/penrose](https://github.com/penrose/penrose) (v3.3.0, Sep 2025; 7.9k stars; MIT)

### What Penrose does

Penrose separates *what* from *how*: you declare mathematical objects and relationships (Substance DSL), define visual encodings (Style DSL), and Penrose's optimizer finds a layout satisfying the constraints. You do not specify coordinates — Penrose places things.

This is genuinely novel: no other tool in this list can take "draw a set S and a point p that belongs to S" and automatically produce a valid, aesthetically pleasing diagram without pixel-level guidance.

### Maturity assessment

| Criterion | Status |
|-----------|--------|
| Versioning | v3.x (major rewrite from v2); semantically stable API |
| Active development | Yes — 2,773 commits; v3.3.0 released Sep 2025 |
| Community | Discord, docs site, research papers |
| Production use | Research/educational use; not widely adopted in industry |
| Output formats | SVG (primary), PNG via browser screenshot |
| LaTeX math in labels | Via KaTeX rendering |
| Limitations | No raster/heatmap support; constraint solver can produce suboptimal layouts; no PDF output |

### Verdict for darts project

**Not yet practical for the darts heatmap figure.** Penrose excels at *topological* and *relational* diagrams (sets, graphs, linear algebra) where coordinate-free layout is a feature. For a figure that requires a precise heatmap image with overlaid annotations and equations, TikZ or matplotlib-pgf are better choices.

Penrose is worth watching for future use — particularly for figures illustrating abstract mathematical structures (e.g., probability space diagrams, measure theory). Try it at [penrose.cs.cmu.edu/try](https://penrose.cs.cmu.edu/try) before committing.

---

## Recommendation Table

| Use case | Best tool | Runner-up | Notes |
|----------|-----------|-----------|-------|
| **Paper / journal figure** (PDF, LaTeX source required) | TikZ + PGFPlots | Asymptote | Industry standard; editors and reviewers expect it |
| **Blog post figure** (PNG or SVG, no LaTeX requirement) | Typst + CeTZ | matplotlib pgf | Fast iteration; Typst math is clean; no 5 GB install |
| **Python-pipeline figure** (data already in numpy/pandas) | matplotlib pgf backend | tikzplotlib (legacy) | Keep the Python workflow; get LaTeX fonts for free |
| **Thumbnail for a video** (eye-catching, high resolution) | matplotlib pgf → PDF → PNG 300dpi | Inkscape + TexText | High DPI PNG from a vector source is best; Inkscape for manual polish |
| **"Beautiful static frame to drop into a video"** | TikZ (standalone class) or Typst | matplotlib pgf | `standalone` class gives a zero-margin PDF; convert at 300 dpi |
| **Conceptual / relational diagram** | Penrose (research) or draw.io | Mermaid | Penrose for math relations; draw.io for flowcharts |
| **Quick sketch for a blog post** | Excalidraw | draw.io | Hand-drawn aesthetic; no install |
| **3D math figure** | Asymptote | TikZ (limited) | Asymptote 3D is much stronger than TikZ 3D |
| **Algorithm flowchart in a README** | Mermaid | draw.io | Renders natively on GitHub |

### For the darts project specifically

The recommended stack:

1. **Python (matplotlib)** generates the frozen heatmap as a high-DPI PNG or via the pgf backend as a PDF.
2. **TikZ** (or Typst+CeTZ as a no-LaTeX alternative) overlays the covariance ellipse, mean point marker, and the equation `$p(\mathbf{x}) = \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$` as a standalone figure.
3. Convert the PDF to PNG at 300 DPI for video thumbnails and chapter markers.

For the lowest-friction path with no existing LaTeX install: use **Typst + CeTZ** (`brew install typst`, that is all).

---

## References

- TikZ installation: [tikz.dev/installation](https://tikz.dev/installation)
- MacTeX: [tug.org/mactex](https://tug.org/mactex/)
- BasicTeX / more packages: [tug.org/mactex/morepackages.html](https://tug.org/mactex/morepackages.html)
- Tectonic install: [tectonic-typesetting.github.io/book/latest/getting-started/install.html](https://tectonic-typesetting.github.io/book/latest/getting-started/install.html)
- Tectonic Homebrew formula: [formulae.brew.sh/formula/tectonic](https://formulae.brew.sh/formula/tectonic)
- Typst Homebrew formula: [formulae.brew.sh/formula/typst](https://formulae.brew.sh/formula/typst)
- CeTZ on Typst Universe: [typst.app/universe/package/cetz](https://typst.app/universe/package/cetz/)
- CeTZ docs: [cetz-package.github.io](https://cetz-package.github.io/)
- Asymptote Homebrew formula: [formulae.brew.sh/formula/asymptote](https://formulae.brew.sh/formula/asymptote)
- Asymptote LaTeX usage: [asymptote.sourceforge.io/doc/LaTeX-usage.html](https://asymptote.sourceforge.io/doc/LaTeX-usage.html)
- matplotlib pgf backend docs: [matplotlib.org/stable/users/explain/text/pgf.html](https://matplotlib.org/stable/users/explain/text/pgf.html)
- tikzplotlib GitHub: [github.com/nschloe/tikzplotlib](https://github.com/nschloe/tikzplotlib)
- TexText docs: [textext.github.io/textext](https://textext.github.io/textext/)
- TexText macOS install: [textext.github.io/textext/install/macos.html](https://textext.github.io/textext/install/macos.html)
- Inkscape 1.4.4 arm64: [inkscape.org/release/1.4.4/mac-os-x](https://inkscape.org/release/1.4.4/mac-os-x/)
- MetaPost: [tug.org/metapost.html](https://tug.org/metapost.html)
- draw.io export: [drawio.com/doc/faq/export-diagram](https://www.drawio.com/doc/faq/export-diagram)
- Mermaid math config: [mermaid.ai/open-source/config/math.html](https://mermaid.ai/open-source/config/math.html)
- Excalidraw export: [docs.excalidraw.com/docs/@excalidraw/excalidraw/api/utils/export](https://docs.excalidraw.com/docs/@excalidraw/excalidraw/api/utils/export)
- Penrose: [penrose.cs.cmu.edu](https://penrose.cs.cmu.edu/)
- Penrose SIGGRAPH 2020 paper: [penrose.cs.cmu.edu/siggraph20](https://penrose.cs.cmu.edu/siggraph20)
- Penrose GitHub: [github.com/penrose/penrose](https://github.com/penrose/penrose)
- PGFPlots on CTAN: [ctan.org/pkg/pgfplots](https://ctan.org/pkg/pgfplots)
- PGFPlots 2026 overview: [dasroot.net/posts/2026/01/latex-figures-and-graphics-tikz-and](https://dasroot.net/posts/2026/01/latex-figures-and-graphics-tikz-and/)
