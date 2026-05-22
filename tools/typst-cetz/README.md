# Typst + CeTZ

> Part of the math_visualisations toolbox · static publication-quality figures

## What it is

**Typst** is a modern, fast typesetting system — a LaTeX alternative with Markdown-inspired syntax and sub-second incremental compilation.  
**CeTZ** (Ce-Te-Z, "CeTZ Easy TiZ") is the TikZ-equivalent drawing library for Typst: an API inspired by TikZ and Processing.

- Typst 0.14.2 (current stable, May 2026)
- CeTZ 0.5.2 (released May 7, 2026)
- Typst docs: [typst.app](https://typst.app) | GitHub: [github.com/typst/typst](https://github.com/typst/typst)
- CeTZ docs: [cetz-package.github.io](https://cetz-package.github.io) | Typst Universe: [typst.app/universe/package/cetz](https://typst.app/universe/package/cetz/)

## Install on macOS 15 arm64

```bash
brew install typst    # v0.14.2; native arm64 bottle; Apache-2.0
```

**No LaTeX install required.** Typst handles math rendering natively.

CeTZ is a Typst package — declare it at the top of your `.typ` file and Typst downloads it automatically on first compile:

```typst
#import "@preview/cetz:0.5.2": canvas, draw
```

## Quick compile

```bash
typst compile dart_ellipse.typ          # → dart_ellipse.pdf
typst compile --format png --ppi 300 dart_ellipse.typ   # → dart_ellipse.png
typst watch dart_ellipse.typ            # live-reload PDF preview
```

## Example: Gaussian ellipse on dartboard

Save as `dart_ellipse.typ` and run `typst compile dart_ellipse.typ`.

```typst
#import "@preview/cetz:0.5.2": canvas, draw

#set page(width: 8cm, height: 8cm, margin: 0.5cm)

#canvas({
  import draw: *

  // Dartboard boundary
  circle((0,0), radius: 2, stroke: gray + 1.2pt)
  content((2.4, 0), text(fill: gray)[bullseye])

  // 1-sigma Gaussian ellipse (rotated 30 degrees)
  group({
    rotate(30deg)
    ellipse((0, 0), a: 1.2, b: 0.6,
            stroke: blue.darken(30%) + 1.2pt)
  })

  // Mean point
  circle((0.3, 0.2), radius: 0.06, fill: red, stroke: none)
  content((0.5, 0.38), $bold(mu)$)

  // Annotation arrow
  bezier-through((0.8, -0.9), (0.65, -0.3), (0.55, 0.05),
                 stroke: orange,
                 mark: (end: ">"))
  content((1.05, -0.6), text(fill: orange)[$1 sigma$ contour])

  // Equation below diagram
  content((0, -2.8),
    $p(bold(x)) = cal(N)(bold(mu), bold(Sigma))$)
})
```

## Typst math syntax quick-reference

| LaTeX | Typst |
|-------|-------|
| `$\mathcal{N}$` | `$cal(N)$` |
| `$\boldsymbol{\mu}$` | `$bold(mu)$` |
| `$\boldsymbol{\Sigma}$` | `$bold(Sigma)$` |
| `$\mathbb{R}^2$` | `$RR^2$` |
| `$\frac{1}{2}$` | `$1/2$` |

## Output formats

| Format | Command |
|--------|---------|
| PDF (vector) | `typst compile file.typ` |
| PNG at 300 DPI | `typst compile --format png --ppi 300 file.typ` |
| SVG (experimental) | `typst compile --format svg file.typ` |

## CeTZ drawing primitives

```typst
import draw: *

line((0,0), (1,0))                            // line
circle((0,0), radius: 1)                      // circle
ellipse((0,0), a: 1.5, b: 0.8)               // ellipse
rect((0,0), (2,1))                            // rectangle
bezier((0,0), (1,1), (2,0), (3,1))           // cubic Bézier
content((x,y), [label text or $math$])        // label
mark: (end: ">")                              // arrowhead on stroke
group({ rotate(45deg); ... })                 // transform group
```

## Fit for darts project

- Use `image("heatmap.png", width: 4cm)` to place a raster heatmap, then overlay CeTZ annotations.
- Full Typst math (`$cal(N)(bold(mu), bold(Sigma))$`) in every `content()` call.
- `typst watch` gives a live PDF preview while editing — fast iteration.
- No LaTeX install needed; `brew install typst` is all you need.

## Limitations

- Not accepted by journals that require LaTeX source (use TikZ for paper submissions).
- `cetz-plot` for heatmaps still maturing; complex colormaps need manual code.
- SVG export is experimental in some versions.

## See also

Full research notes: [../../docs/research-static-figures.md](../../docs/research-static-figures.md)
