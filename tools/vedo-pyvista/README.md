# vedo / PyVista

**One-line pitch:** Python wrappers around VTK for hardware-accelerated 3D scientific visualization — meshes, surfaces, volumes, and offscreen MP4 export.

## Install (macOS 15 arm64, Python 3.14)

```bash
pip install vedo       # 2026.6.x — Python 3.14 compatible ✅
pip install pyvista    # 0.48.x — Python 3.14 compatible ✅
# Both automatically install vtk 9.6.x (arm64 wheels on PyPI)
```

**Python 3.14 status:** vedo 2026.6.1 and pyvista 0.48.4 verified working. VTK 9.6.2 arm64 wheels available.  
**Skip mayavi** — incompatible with Python 3.14 (traitsui issues).

## vedo — concise 3D API

```python
import vedo

# 3D score landscape as a point cloud
pts = vedo.Points(xyz_array, r=3).cmap("inferno", z_values)
plt = vedo.Plotter(offscreen=True, size=(800, 800))
plt.show(pts, axes=1, bg="k")

# Record camera rotation to MP4
vid = vedo.Video("score_landscape.mp4", fps=30, backend="ffmpeg")
for i in range(90):
    plt.camera.Azimuth(4)   # 4° per frame = full rotation
    plt.render()
    vid.add_frame()
vid.close()
plt.close()
```

## PyVista — pandas-style mesh API

```python
import pyvista as pv
import numpy as np

N = 80
x = np.linspace(-2, 2, N)
X, Y = np.meshgrid(x, x)
Z = np.exp(-0.5 * (X**2 + Y**2) / 0.6**2) * 50

grid = pv.StructuredGrid(X, Y, Z)
grid["score"] = Z.ravel()

pl = pv.Plotter(off_screen=True, window_size=(800, 800))
pl.add_mesh(grid, scalars="score", cmap="inferno", show_scalar_bar=False)
pl.background_color = "black"

pl.open_movie("score_3d.mp4", framerate=30)
for angle in range(0, 360, 4):
    pl.camera.azimuth = angle
    pl.write_frame()
pl.close()
```

## What they're good at

- Hardware-accelerated 3D: surfaces, volumes, meshes, streamlines
- Offscreen rendering — no display required for CI/server
- Built-in MP4 export: vedo via `vedo.Video`, PyVista via `pl.open_movie()`
- 3D covariance ellipsoid: `vedo.Ellipsoid(pos, axes=[a,b,c])` or `pv.ParametricEllipsoid(a,b,c)`
- Screenshot: `plt.screenshot("frame.png")` / `pl.screenshot("frame.png")`

## What they're bad at

- Overkill for 2D dartboard heatmaps — adds ~200 MB VTK dependency
- 3D text and LaTeX annotation is primitive
- Learning curve for camera path control is steeper than matplotlib

## Export paths

| Tool | MP4 | PNG | Notes |
|------|-----|-----|-------|
| vedo | `vedo.Video("out.mp4")` | `plt.screenshot("out.png")` | ffmpeg subprocess |
| PyVista | `pl.open_movie("out.mp4")` | `pl.screenshot("out.png")` | imageio-ffmpeg |

## Fit for darts project

**Optional cinematic B-roll.** Not needed for the core 2D heatmap animation. Excellent for a 3D score-landscape flyover — the Gaussian surface rotating on black with inferno colormap makes a striking opening shot. Budget 1–2 hours to dial in the camera path.

## Docs

- vedo: https://vedo.embl.es/
- vedo Video class: https://vedo.embl.es/docs/vedo/video.html
- PyVista: https://docs.pyvista.org/
- PyVista movie example: https://docs.pyvista.org/version/stable/examples/02-plot/movie.html
