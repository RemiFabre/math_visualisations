"""03_heatmap.py — overlay an expected-score heatmap on the dartboard.

Shows the central money-shot of the darts explainer: a heatmap of expected
score over the board for a fixed precision σ, with the optimal aim pin.

Run:
    manim -ql 03_heatmap.py HeatmapScene
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
from manim import (
    DOWN,
    UP,
    Circle,
    Dot,
    FadeIn,
    Group,
    ImageMobject,
    Scene,
    Text,
    config,
)

from dartboard import (  # noqa: E402
    COLOR_BG,
    R_DOUBLE_OUTER,
    build_dartboard,
    expected_score_field,
)

config.background_color = COLOR_BG


SIGMA = 0.20   # scene units (~34 mm) — a "club average" precision
GRID_N = 600
EXTENT = 1.05


def _make_heatmap_png(out_path: Path) -> Path:
    """Compute expected_score_field, colormap it, mask to the dartboard disc,
    and save as a transparent PNG. Returns the path."""
    import matplotlib.cm as cm

    field = expected_score_field(SIGMA, n=GRID_N, extent=EXTENT)
    # Normalise to [0, 1] using the 1st/99th percentile so colour spans well.
    lo, hi = np.percentile(field, 2), np.percentile(field, 99)
    norm = np.clip((field - lo) / (hi - lo), 0.0, 1.0)
    rgba = (cm.inferno(norm) * 255).astype(np.uint8)

    # Alpha mask: only show inside the double-ring disc, slight feather.
    xs = np.linspace(-EXTENT, EXTENT, GRID_N)
    ys = np.linspace(-EXTENT, EXTENT, GRID_N)
    X, Y = np.meshgrid(xs, ys)
    R = np.hypot(X, Y)
    feather = 0.01
    alpha = np.clip((R_DOUBLE_OUTER + feather - R) / (2 * feather), 0.0, 1.0)
    # Composite alpha with overall heatmap opacity 0.78 so the board shows through.
    rgba[..., 3] = (alpha * 0.78 * 255).astype(np.uint8)

    # Flip vertically so matplotlib's image origin matches Manim's +y-up.
    rgba = np.flipud(rgba)

    from PIL import Image
    Image.fromarray(rgba, mode="RGBA").save(out_path)
    return out_path


def _argmax_xy() -> tuple[float, float, float]:
    """Return (x, y, value) of the expected-score argmax over the disc."""
    field = expected_score_field(SIGMA, n=GRID_N, extent=EXTENT)
    xs = np.linspace(-EXTENT, EXTENT, GRID_N)
    ys = np.linspace(-EXTENT, EXTENT, GRID_N)
    X, Y = np.meshgrid(xs, ys)
    mask = np.hypot(X, Y) <= R_DOUBLE_OUTER
    field_masked = np.where(mask, field, -np.inf)
    j, i = np.unravel_index(np.argmax(field_masked), field.shape)
    return float(xs[i]), float(ys[j]), float(field_masked[j, i])


class HeatmapScene(Scene):
    def construct(self):
        scale = 2.6   # board double-outer radius, in scene units
        board = build_dartboard(radius=scale)
        board.shift(0.4 * DOWN)

        title = Text(f"Expected score · σ = {SIGMA:.2f} (board units)",
                     font_size=30, weight="BOLD")
        title.to_edge(UP, buff=0.3)

        # Render & cache the heatmap PNG once per run.
        renders_dir = Path(__file__).resolve().parent / "_cache"
        renders_dir.mkdir(exist_ok=True)
        png_path = renders_dir / f"heatmap_sigma_{int(SIGMA*1000):04d}.png"
        if not png_path.exists():
            _make_heatmap_png(png_path)

        heatmap = ImageMobject(str(png_path))
        # ImageMobject default width is 4 units. We want it to span the
        # board (radius 1 scene-unit * scale). The image was computed over
        # [-EXTENT, +EXTENT] so its full width corresponds to 2*EXTENT*scale.
        heatmap.set(width=2 * EXTENT * scale)
        heatmap.move_to(board.get_center())

        # Compute the argmax point and place a pin (in board-centred coords).
        ax, ay, value = _argmax_xy()
        pin_world = board.get_center() + np.array([ax * scale, ay * scale, 0])
        pin = Dot(point=pin_world, radius=0.10,
                  color="#FFFFFF", stroke_color="#000000", stroke_width=2)
        pin_ring = Circle(radius=0.20, color="#FFFFFF", stroke_width=2,
                          fill_opacity=0).move_to(pin_world)

        legend = Text(
            f"Optimal aim → ({ax:+.2f}, {ay:+.2f})   E[score] ≈ {value:.1f}",
            font_size=22)
        legend.to_edge(DOWN)

        self.play(FadeIn(title))
        self.play(FadeIn(board))
        self.wait(0.4)
        self.play(FadeIn(heatmap), run_time=1.2)
        self.play(FadeIn(pin), FadeIn(pin_ring))
        self.play(FadeIn(legend))
        self.wait(1.6)
