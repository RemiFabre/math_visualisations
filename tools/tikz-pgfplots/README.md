# TikZ / PGFPlots

> Part of the math_visualisations toolbox · static publication-quality figures

## What it is

TikZ is the de-facto standard drawing library for LaTeX — it produces pixel-perfect PDF vector figures with full LaTeX math rendering.  
PGFPlots is built on TikZ and adds data-driven plots: scatter, line, bar, heatmap, contour, and 3D surfaces.

- TikZ 3.1.9a / PGFPlots 1.18.2 (August 2025)
- Docs: [tikz.dev](https://tikz.dev) | [pgfplots.net](http://pgfplots.net)

## Install on macOS 15 arm64

### Option A — Tectonic (lowest friction, ~50 MB)

```bash
brew install tectonic   # v0.16.9; native arm64 bottle
```

Tectonic auto-downloads any required LaTeX packages on first compile.  
No `tlmgr`, no manual package management.  
Docs: [tectonic-typesetting.github.io/book/latest](https://tectonic-typesetting.github.io/book/latest/)

### Option B — BasicTeX (~140 MB + packages)

Download the PKG from [tug.org/mactex/morepackages.html](https://tug.org/mactex/morepackages.html), then:

```bash
sudo tlmgr update --self
sudo tlmgr install pgf pgfplots collection-fontsrecommended
```

### Option C — MacTeX (full, ~5 GB)

Download the PKG from [tug.org/mactex](https://tug.org/mactex/).  
Everything included; zero extra steps after install.

## Quick compile

```bash
# With Tectonic:
tectonic dart_ellipse.tex       # → dart_ellipse.pdf

# With BasicTeX / MacTeX:
pdflatex dart_ellipse.tex       # → dart_ellipse.pdf
```

## Example: Gaussian ellipse on dartboard

Save as `dart_ellipse.tex` and compile with either command above.

```latex
\documentclass[tikz,border=4pt]{standalone}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}

\begin{document}
\begin{tikzpicture}
  % Dartboard boundary
  \draw[gray, thick] (0,0) circle (2cm);
  \node[gray] at (2.3,0) {\small bullseye};

  % 1-sigma Gaussian ellipse (covariance major=1.2, minor=0.6, rotated 30°)
  \draw[blue!70!black, thick, rotate=30]
    (0,0) ellipse (1.2cm and 0.6cm);

  % Mean point
  \filldraw[red] (0.3, 0.2) circle (2pt)
    node[above right] {$\boldsymbol{\mu}$};

  % Annotation arrow
  \draw[->, >=stealth, orange] (0.8,-0.9)
    -- (0.55, 0.05)
    node[midway, right] {$1\sigma$ contour};

  % Equation
  \node at (0,-2.7) {%
    $p(\mathbf{x}) = \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$};
\end{tikzpicture}
\end{document}
```

## Convert PDF to PNG at 300 DPI

```bash
# Using ImageMagick (brew install imagemagick):
convert -density 300 dart_ellipse.pdf dart_ellipse.png

# Using poppler (brew install poppler):
pdftoppm -r 300 -png dart_ellipse.pdf dart_ellipse

# To SVG (brew install pdf2svg):
pdf2svg dart_ellipse.pdf dart_ellipse.svg
```

## Useful TikZ libraries for darts project

```latex
\usetikzlibrary{arrows.meta}      % nice arrowheads
\usetikzlibrary{calc}             % coordinate arithmetic
\usetikzlibrary{patterns}         % hatching
\usetikzlibrary{decorations}      % squiggly lines, braces
\usetikzlibrary{positioning}      % node relative placement
```

## PGFPlots heatmap snippet

```latex
\begin{tikzpicture}
\begin{axis}[
  colormap/hot,
  xlabel={$x_1$}, ylabel={$x_2$},
  title={Dart throw density},
]
\addplot3[surf, shader=interp, samples=30,
          domain=-2:2, domain y=-2:2]
  { exp(-x^2 - y^2) };
\end{axis}
\end{tikzpicture}
```

## Fit for darts project

- Import a PNG heatmap with `\includegraphics` and overlay TikZ annotations.
- Use `\filldraw`, `\draw`, `\node` for mean point, ellipse, arrows.
- Full LaTeX math in every label — `$\mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$` renders perfectly.

## See also

Full research notes: [../../docs/research-static-figures.md](../../docs/research-static-figures.md)
