"""01_animated_heatmap.py — matplotlib FuncAnimation baseline.

Animates the expected-score heatmap (Gaussian-convolved score field) for a
dartboard as σ sweeps from very precise to very imprecise. Same math as the
Manim version in tools/manim/samples/03_heatmap.py — produced here to compare
tooling at the same task.

Run:
    python 01_animated_heatmap.py            # writes ../renders/heatmap_sweep.mp4
    python 01_animated_heatmap.py --gif      # writes ../renders/heatmap_sweep.gif
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import animation, patches
from matplotlib.colors import Normalize

# -----------------------------------------------------------------------------
# Local copy of the dartboard math (kept self-contained — no Manim import).
# -----------------------------------------------------------------------------

R_DOUBLE_OUTER_MM = 170.0
R_DOUBLE_INNER_MM = 162.0
R_TRIPLE_OUTER_MM = 107.0
R_TRIPLE_INNER_MM = 99.0
R_OUTER_BULL_MM = 16.0
R_INNER_BULL_MM = 6.35
MM_PER_UNIT = R_DOUBLE_OUTER_MM

R_DOUBLE_OUTER = R_DOUBLE_OUTER_MM / MM_PER_UNIT
R_DOUBLE_INNER = R_DOUBLE_INNER_MM / MM_PER_UNIT
R_TRIPLE_OUTER = R_TRIPLE_OUTER_MM / MM_PER_UNIT
R_TRIPLE_INNER = R_TRIPLE_INNER_MM / MM_PER_UNIT
R_OUTER_BULL = R_OUTER_BULL_MM / MM_PER_UNIT
R_INNER_BULL = R_INNER_BULL_MM / MM_PER_UNIT

SECTOR_ORDER_CW = (20, 1, 18, 4, 13, 6, 10, 15, 2, 17,
                   3, 19, 7, 16, 8, 11, 14, 9, 12, 5)
NUM_SECTORS = 20
SECTOR_ANGLE = 2 * np.pi / NUM_SECTORS


def score_grid(n: int = 400, extent: float = 1.05) -> np.ndarray:
    xs = np.linspace(-extent, extent, n)
    ys = np.linspace(-extent, extent, n)
    X, Y = np.meshgrid(xs, ys)
    R = np.hypot(X, Y)
    A = np.arctan2(Y, X)

    a = (np.pi / 2 + SECTOR_ANGLE / 2) - A
    a = np.mod(a, 2 * np.pi)
    sector_idx = (a // SECTOR_ANGLE).astype(np.int32) % NUM_SECTORS
    sector_value = np.array(SECTOR_ORDER_CW, dtype=np.int16)[sector_idx]

    out = np.zeros((n, n), dtype=np.int16)
    out[(R > R_OUTER_BULL) & (R < R_TRIPLE_INNER)] = sector_value[
        (R > R_OUTER_BULL) & (R < R_TRIPLE_INNER)]
    out[(R > R_TRIPLE_OUTER) & (R < R_DOUBLE_INNER)] = sector_value[
        (R > R_TRIPLE_OUTER) & (R < R_DOUBLE_INNER)]
    out[(R >= R_TRIPLE_INNER) & (R <= R_TRIPLE_OUTER)] = 3 * sector_value[
        (R >= R_TRIPLE_INNER) & (R <= R_TRIPLE_OUTER)]
    out[(R >= R_DOUBLE_INNER) & (R <= R_DOUBLE_OUTER)] = 2 * sector_value[
        (R >= R_DOUBLE_INNER) & (R <= R_DOUBLE_OUTER)]
    out[R <= R_OUTER_BULL] = 25
    out[R <= R_INNER_BULL] = 50
    out[R > R_DOUBLE_OUTER] = 0
    return out


def expected_score_field(sigma: float, n: int = 400, extent: float = 1.05
                         ) -> np.ndarray:
    from scipy.signal import fftconvolve
    score = score_grid(n=n, extent=extent).astype(np.float32)
    dx = 2 * extent / (n - 1)
    radius = max(int(np.ceil(4 * sigma / dx)), 2)
    k = np.arange(-radius, radius + 1) * dx
    g = np.exp(-0.5 * (k / sigma) ** 2)
    g /= g.sum()
    tmp = fftconvolve(score, g[None, :], mode="same")
    return fftconvolve(tmp, g[:, None], mode="same")


# -----------------------------------------------------------------------------
# Style — try to make matplotlib not look like default matplotlib.
# -----------------------------------------------------------------------------

plt.rcParams.update({
    "figure.facecolor": "#0E0E0E",
    "axes.facecolor": "#0E0E0E",
    "axes.edgecolor": "#888888",
    "axes.labelcolor": "#DDDDDD",
    "axes.titlecolor": "#FFFFFF",
    "xtick.color": "#888888",
    "ytick.color": "#888888",
    "text.color": "#FFFFFF",
    "font.family": ["DejaVu Sans"],
    "savefig.facecolor": "#0E0E0E",
    "axes.titlesize": 14,
    "axes.titleweight": "bold",
})


# -----------------------------------------------------------------------------
# Animation
# -----------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--gif", action="store_true", help="GIF instead of MP4")
    parser.add_argument("--n-frames", type=int, default=80)
    parser.add_argument("--n-grid", type=int, default=350)
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--dpi", type=int, default=120)
    parser.add_argument("--sigma-min", type=float, default=0.012)
    parser.add_argument("--sigma-max", type=float, default=0.30)
    args = parser.parse_args()

    sigmas = np.geomspace(args.sigma_min, args.sigma_max, args.n_frames)

    # Pre-compute fields so the animation just blits them.
    print("Precomputing fields...")
    fields = []
    aims = []
    xs = np.linspace(-1.05, 1.05, args.n_grid)
    ys = np.linspace(-1.05, 1.05, args.n_grid)
    X, Y = np.meshgrid(xs, ys)
    disc_mask = np.hypot(X, Y) <= R_DOUBLE_OUTER

    for sigma in sigmas:
        f = expected_score_field(sigma=float(sigma), n=args.n_grid, extent=1.05)
        f_masked = np.where(disc_mask, f, -np.inf)
        j, i = np.unravel_index(np.argmax(f_masked), f.shape)
        aims.append((xs[i], ys[j]))
        fields.append(f)
    aims = np.array(aims)

    vmin = min(f[disc_mask].min() for f in fields)
    vmax = max(f.max() for f in fields)
    print(f"  field range: {vmin:.2f} .. {vmax:.2f}")

    # ---- Figure --------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7.2, 7.2), dpi=args.dpi)
    fig.subplots_adjust(left=0.05, right=0.95, top=0.92, bottom=0.05)

    ax.set_xlim(-1.15, 1.15)
    ax.set_ylim(-1.15, 1.15)
    ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)

    # Static dartboard sectors as patches (small but recognisable backdrop).
    body_cream = "#E9D9A8"
    body_black = "#181818"
    ring_red = "#C7372F"
    ring_green = "#1F7A4C"
    for k in range(NUM_SECTORS):
        centre_angle = np.pi / 2 - k * SECTOR_ANGLE
        start = np.degrees(centre_angle - SECTOR_ANGLE / 2)
        ang = np.degrees(SECTOR_ANGLE)
        cream = (k % 2 == 0)
        body = body_cream if cream else body_black
        ring = ring_red if cream else ring_green
        # body annulus 1
        ax.add_patch(patches.Wedge((0, 0), R_TRIPLE_INNER, start, start + ang,
                                   width=R_TRIPLE_INNER - R_OUTER_BULL,
                                   facecolor=body, edgecolor="none"))
        # triple ring
        ax.add_patch(patches.Wedge((0, 0), R_TRIPLE_OUTER, start, start + ang,
                                   width=R_TRIPLE_OUTER - R_TRIPLE_INNER,
                                   facecolor=ring, edgecolor="none"))
        # body annulus 2
        ax.add_patch(patches.Wedge((0, 0), R_DOUBLE_INNER, start, start + ang,
                                   width=R_DOUBLE_INNER - R_TRIPLE_OUTER,
                                   facecolor=body, edgecolor="none"))
        # double ring
        ax.add_patch(patches.Wedge((0, 0), R_DOUBLE_OUTER, start, start + ang,
                                   width=R_DOUBLE_OUTER - R_DOUBLE_INNER,
                                   facecolor=ring, edgecolor="none"))
    # Bulls
    ax.add_patch(patches.Circle((0, 0), R_OUTER_BULL, facecolor=ring_green,
                                edgecolor="none"))
    ax.add_patch(patches.Circle((0, 0), R_INNER_BULL, facecolor=ring_red,
                                edgecolor="none"))

    # Heatmap image (initial frame). We mask outside the disc.
    masked_field = np.where(disc_mask, fields[0], np.nan)
    im = ax.imshow(masked_field, extent=(-1.05, 1.05, -1.05, 1.05),
                   origin="lower", cmap="inferno",
                   alpha=0.78, zorder=10,
                   norm=Normalize(vmin=vmin, vmax=vmax))

    # Aim pin
    pin_ring = patches.Circle(aims[0], 0.04, fill=False, edgecolor="#FFFFFF",
                              linewidth=2, zorder=20)
    pin = patches.Circle(aims[0], 0.018, facecolor="#FFFFFF",
                         edgecolor="#000000", linewidth=1, zorder=21)
    ax.add_patch(pin_ring)
    ax.add_patch(pin)

    # Title & subtitle texts
    title_text = ax.set_title(
        "Expected score under Gaussian aim", pad=8, fontsize=15)
    sigma_text = ax.text(
        0.5, 1.04, "", transform=ax.transAxes, ha="center",
        fontsize=11, color="#FFD56A")

    def update(frame: int):
        sigma = sigmas[frame]
        masked = np.where(disc_mask, fields[frame], np.nan)
        im.set_data(masked)
        pin.center = aims[frame]
        pin_ring.center = aims[frame]
        sigma_mm = sigma * 170.0
        sigma_text.set_text(
            f"σ = {sigma:.3f} board units  ({sigma_mm:.0f} mm)")
        return im, pin, pin_ring, sigma_text

    print("Animating...")
    anim = animation.FuncAnimation(
        fig, update, frames=len(sigmas), interval=1000 // args.fps, blit=False)

    out_dir = Path(__file__).resolve().parent.parent / "renders"
    out_dir.mkdir(exist_ok=True)
    if args.gif:
        out_path = out_dir / "01_heatmap_sweep.gif"
        anim.save(out_path, writer="pillow", fps=args.fps, dpi=args.dpi)
    else:
        out_path = out_dir / "01_heatmap_sweep.mp4"
        anim.save(
            out_path,
            writer=animation.FFMpegWriter(
                fps=args.fps,
                codec="libx264",
                extra_args=["-pix_fmt", "yuv420p", "-crf", "18",
                            "-preset", "medium"],
            ),
            dpi=args.dpi,
        )
    print(f"Wrote {out_path}")
    plt.close(fig)


if __name__ == "__main__":
    sys.exit(main() or 0)
