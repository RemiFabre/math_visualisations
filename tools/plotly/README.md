# plotly / plotly express

**One-line pitch:** Interactive browser-based plots with built-in animation slider support; exports PNG/SVG via headless Chrome (kaleido), but no native MP4.

## Install (macOS 15 arm64, Python 3.14)

```bash
pip install plotly kaleido     # plotly 6.x + kaleido 1.x — Python 3.14 compatible ✅
pip install pandas             # needed for plotly express DataFrames
```

kaleido 1.x (new Rust-based version) auto-downloads Chromium on first use — no separate browser install needed.

## Key capabilities

- Interactive 3D: `go.Surface`, `go.Scatter3d`, `go.Volume`
- Built-in animation via `frames=` + play/pause slider (no JavaScript required)
- `plotly.express.imshow`, `density_heatmap`, `contour` — one-liners for 2D data
- `go.Contour` with smooth interpolation
- HTML export is self-contained (~3–6 MB with CDN option to reduce size)
- `layout.template="plotly_dark"` — dark mode out of the box

## Animation slider pattern

```python
import plotly.graph_objects as go

frames = [go.Frame(data=[go.Heatmap(z=compute(s))], name=f"s={s:.2f}")
          for s in sigma_vals]

fig = go.Figure(data=[go.Heatmap(z=compute(sigma_vals[0]))], frames=frames,
                layout=go.Layout(
                    updatemenus=[dict(type="buttons",
                                      buttons=[dict(label="Play",
                                                    method="animate",
                                                    args=[None])])],
                    template="plotly_dark"
                ))
fig.write_html("output.html", include_plotlyjs="cdn")
```

## Export paths

| Format | Command | Notes |
|--------|---------|-------|
| HTML (interactive) | `fig.write_html("out.html")` | Self-contained; use `include_plotlyjs="cdn"` |
| PNG | `fig.write_image("out.png", scale=2)` | Requires kaleido; ~1–3 s/image |
| SVG | `fig.write_image("out.svg")` | Vector, requires kaleido |
| MP4 | No native support | Export PNG frames in a loop, then: `ffmpeg -framerate 30 -i frame_%04d.png -c:v libx264 -crf 18 -pix_fmt yuv420p out.mp4` |

## Fit for darts project

Best for the **interactive companion** (blog/web embed) where readers can scrub through the σ sweep with a slider. For MP4 video production, prefer matplotlib (10–100× faster frame rendering). Combine: matplotlib for video, plotly for the web article.

## Docs

- Animations: https://plotly.com/python/animations/
- Heatmaps: https://plotly.com/python/heatmaps/
- Static image export: https://plotly.com/python/static-image-export/
- Dark theme: https://plotly.com/python/templates/
