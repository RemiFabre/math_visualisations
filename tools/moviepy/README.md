# moviepy

**One-line pitch:** Python video editing and compositing library — assemble rendered frames, add title cards, overlay clips, fade in/out, and export MP4 in a few lines.

## Install (macOS 15 arm64, Python 3.14)

```bash
pip install moviepy    # 2.x — Python 3.14 compatible ✅
# moviepy 2.x bundles imageio-ffmpeg; no separate ffmpeg binary required
# (brew ffmpeg also works and is faster for encoding)

# Optional: for TextClip (animated captions)
brew install imagemagick
```

## API change: v1 → v2

moviepy 2.x broke backward compatibility. Most StackOverflow answers are for v1.

| v1 (old) | v2 (current) |
|----------|--------------|
| `from moviepy.editor import *` | `from moviepy import *` |
| `VideoClip.write_videofile(fps=30)` | same, but `fps` is now mandatory |
| `clip.fx(vfx.fadein, 1)` | `clip.with_effects([vfx.FadeIn(1)])` |

## Core workflow for the darts project

```python
from moviepy import ImageSequenceClip, ColorClip, concatenate_videoclips
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def render_frame(sigma):
    """Render one matplotlib frame; return as numpy RGB array."""
    N = 200
    x = np.linspace(-2, 2, N)
    X, Y = np.meshgrid(x, x)
    Z = np.exp(-0.5 * (X**2 + Y**2) / sigma**2)
    fig, ax = plt.subplots(figsize=(5, 5), facecolor="#0d0d0d")
    ax.set_facecolor("#0d0d0d"); ax.axis("off")
    ax.imshow(Z, extent=[-2,2,-2,2], origin="lower", cmap="inferno", vmin=0, vmax=1)
    ax.set_title(f"σ = {sigma:.2f}", color="white", fontsize=14)
    fig.canvas.draw()
    buf = np.frombuffer(fig.canvas.tostring_rgb(), dtype=np.uint8)
    frame = buf.reshape(fig.canvas.get_width_height()[::-1] + (3,))
    plt.close(fig)
    return frame

# Render frames in memory (no disk I/O)
sigma_vals = np.concatenate([np.linspace(0.3, 1.0, 45),
                              np.linspace(1.0, 0.3, 45)])
frames = [render_frame(s) for s in sigma_vals]

# Assemble: 1s black intro + animation + 1s black outro
main = ImageSequenceClip(frames, fps=30)
black = ColorClip(size=(500, 500), color=(13, 13, 13), duration=1.0)
final = concatenate_videoclips([black, main, black])

final.write_videofile(
    "darts_composed.mp4",
    fps=30,
    codec="libx264",
    ffmpeg_params=["-crf", "18", "-pix_fmt", "yuv420p"]
)
```

## Export paths

| Format | Command | Notes |
|--------|---------|-------|
| **MP4** | `clip.write_videofile("out.mp4", codec="libx264", ffmpeg_params=["-crf","18","-pix_fmt","yuv420p"])` | Main use case |
| **GIF** | `clip.write_gif("out.gif", fps=15)` | Large files; use sparingly |
| **WebM** | `clip.write_videofile("out.webm", codec="libvpx-vp9")` | Smaller for web |
| **PNG frames** | `clip.write_images_sequence("frame_%04d.png")` | For external post-processing |

## Useful clip operations

```python
from moviepy import VideoFileClip, concatenate_videoclips, CompositeVideoClip
from moviepy import vfx

# Load existing video
clip = VideoFileClip("scene.mp4")

# Trim
clip2 = clip.subclipped(2.5, 8.0)

# Speed change
slow = clip.with_effects([vfx.MultiplySpeed(0.5)])

# Fade
faded = clip.with_effects([vfx.FadeIn(0.5), vfx.FadeOut(0.5)])

# Concatenate scenes
final = concatenate_videoclips([intro, scene1, transition, scene2, outro])

# Overlay (picture-in-picture)
composite = CompositeVideoClip([background, foreground.with_position(("right","bottom"))])
```

## Fit for darts project

**Essential as a post-production layer.** Use matplotlib's `FuncAnimation` for core animation, then pass rendered frames through moviepy to add title cards, scene transitions, and fade-in/out. The `ImageSequenceClip` from a list of NumPy arrays (no disk I/O) is the cleanest pipeline for programmatically generated content.

## Docs

- moviepy v2: https://www.moviepy.com/
- GitHub: https://github.com/Zulko/moviepy
- ImageSequenceClip: https://www.moviepy.com/getting_started/VideoClips/ImageSequenceClip.html
- Effects reference: https://www.moviepy.com/ref/VideoClip/VideoClip.html
