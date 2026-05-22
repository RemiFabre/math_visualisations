# matplotlib

**One-line pitch:** The universal Python plotting workhorse — complete animation pipeline from NumPy array to MP4 in one file, no browser required.

## Install (macOS 15 arm64, Python 3.14)

```bash
pip install matplotlib          # 3.10.x — Python 3.14 compatible ✅
brew install ffmpeg             # required for MP4 writer
```

## Key animation capabilities

- `FuncAnimation` — frame-by-frame animation with blit support for performance
- `ArtistAnimation` — pre-render all frames then assemble
- Writers: `ffmpeg` (MP4/WebM), `pillow` (GIF), `html` (JS-animated HTML)
- `matplotlib.patches.Ellipse` — native covariance ellipse support
- `imshow` / `pcolormesh` — heatmaps with custom colormaps
- PGF backend for LaTeX-quality vector export

## Export MP4

```python
from matplotlib.animation import FuncAnimation
ani = FuncAnimation(fig, update, frames=120, interval=33, blit=True)
ani.save(
    "output.mp4",
    writer="ffmpeg",
    fps=30,
    dpi=150,
    extra_args=["-vcodec", "libx264", "-crf", "18", "-pix_fmt", "yuv420p"]
)
```

**ffmpeg flags that matter:**
- `-crf 18` — near-lossless quality (18–23 is production range)
- `-pix_fmt yuv420p` — required for QuickTime/Twitter/YouTube compatibility
- `-vcodec libx264` — H.264, universally supported

## Animated heatmap + covariance ellipse (darts example)

See `research-python-viz.md §1` for the full 40-line example that animates a bivariate Gaussian heatmap while morphing the 1-sigma covariance ellipse.

Key pattern:
```python
im = ax.imshow(Z0, ..., animated=True)
ellipse = mpatches.Ellipse((0, 0), ..., animated=True)

def update(frame):
    # compute new Z, new ellipse parameters
    im.set_data(Z_new)
    ellipse.set(width=w, height=h, angle=a)
    return im, ellipse

ani = FuncAnimation(fig, update, frames=N, blit=True)
```

## Styling to not look like matplotlib

Full recipe in `docs/research-python-viz.md §11`. Quick version:

```python
plt.rcParams.update({
    "figure.facecolor": "#0d0d0d",
    "axes.facecolor":   "#0d0d0d",
    "text.color":       "#e8e8e8",
    "font.family":      "sans-serif",
    "font.size":        14,
})
ax.axis("off")  # for pure math animations
# Use cmap="inferno" or "magma" on dark backgrounds
```

## Fit for darts project

**Primary tool.** `imshow` for score heatmap, `Ellipse` patch for covariance, `FuncAnimation` for the σ-sweep animation, ffmpeg writer for MP4 export. Single-file, no browser, deterministic output.

## Docs

- Animation API: https://matplotlib.org/stable/api/animation_api.html
- FuncAnimation gallery: https://matplotlib.org/stable/gallery/animation/
- PGF backend: https://matplotlib.org/stable/users/explain/text/pgf.html
- Style sheets: https://matplotlib.org/stable/gallery/style_sheets/
