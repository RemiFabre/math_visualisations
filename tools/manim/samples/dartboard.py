"""dartboard.py — reusable dartboard geometry, scoring, and Manim mobjects.

Standard regulation dartboard (WDF / PDC spec). Lengths in mm; mobjects are
scaled so that the double-ring outer radius is 1 scene unit. Multiply by
MM_PER_UNIT to convert back to mm.

Sector order, clockwise from the top (20 at 12 o'clock):
    20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5
"""

from __future__ import annotations

import numpy as np
from manim import (
    PI,
    TAU,
    AnnularSector,
    Circle,
    Group,
    Line,
    Text,
)
from manim.utils.color import ManimColor

# ---------------------------------------------------------------------------
# Geometry (mm)
# ---------------------------------------------------------------------------

R_DOUBLE_OUTER_MM = 170.0
R_DOUBLE_INNER_MM = 162.0
R_TRIPLE_OUTER_MM = 107.0
R_TRIPLE_INNER_MM = 99.0
R_OUTER_BULL_MM = 16.0
R_INNER_BULL_MM = 6.35
NUMBER_RING_MM = 191.0

MM_PER_UNIT = R_DOUBLE_OUTER_MM

R_DOUBLE_OUTER = R_DOUBLE_OUTER_MM / MM_PER_UNIT
R_DOUBLE_INNER = R_DOUBLE_INNER_MM / MM_PER_UNIT
R_TRIPLE_OUTER = R_TRIPLE_OUTER_MM / MM_PER_UNIT
R_TRIPLE_INNER = R_TRIPLE_INNER_MM / MM_PER_UNIT
R_OUTER_BULL = R_OUTER_BULL_MM / MM_PER_UNIT
R_INNER_BULL = R_INNER_BULL_MM / MM_PER_UNIT
R_NUMBER_RING = NUMBER_RING_MM / MM_PER_UNIT

SECTOR_ORDER_CW = (20, 1, 18, 4, 13, 6, 10, 15, 2, 17,
                   3, 19, 7, 16, 8, 11, 14, 9, 12, 5)

NUM_SECTORS = 20
SECTOR_ANGLE = TAU / NUM_SECTORS


def sector_centre_angle(idx: int) -> float:
    """CCW angle (radians) of the centre of sector idx (0 = the 20 at top)."""
    return PI / 2 - idx * SECTOR_ANGLE


def sector_start_angle(idx: int) -> float:
    return sector_centre_angle(idx) - SECTOR_ANGLE / 2


# ---------------------------------------------------------------------------
# Palette
# ---------------------------------------------------------------------------

COLOR_BODY_BLACK = ManimColor("#181818")
COLOR_BODY_CREAM = ManimColor("#E9D9A8")
COLOR_RING_RED = ManimColor("#C7372F")
COLOR_RING_GREEN = ManimColor("#1F7A4C")
COLOR_BULL_GREEN = COLOR_RING_GREEN
COLOR_BULL_RED = COLOR_RING_RED
COLOR_NUMBER = ManimColor("#FFFFFF")
COLOR_WIRE = ManimColor("#9C9C9C")
COLOR_BG = ManimColor("#0E0E0E")


def is_even_position(idx: int) -> bool:
    """Position 0 is the 20-sector (cream body, red rings)."""
    return idx % 2 == 0


# ---------------------------------------------------------------------------
# Mobject construction
# ---------------------------------------------------------------------------

def build_dartboard(*, radius: float = 2.8, show_numbers: bool = True,
                    show_wires: bool = True,
                    number_font_size: int | None = None) -> Group:
    """Build a regulation-proportion dartboard as a Manim Group.

    `radius` is the desired final scene-unit radius of the double-ring outer
    edge. The group is built at this scale directly (no post-scale needed) so
    that Text font sizes stay readable.
    """
    parts: list = []

    if number_font_size is None:
        # Empirically calibrated so digits sit cleanly in the number ring.
        number_font_size = max(int(round(radius * 11)), 18)
    s = radius   # convenience alias — every length below is in units of R_DOUBLE_OUTER

    r_double_out = R_DOUBLE_OUTER * s
    r_double_in = R_DOUBLE_INNER * s
    r_triple_out = R_TRIPLE_OUTER * s
    r_triple_in = R_TRIPLE_INNER * s
    r_outer_bull = R_OUTER_BULL * s
    r_inner_bull = R_INNER_BULL * s
    r_number_ring = R_NUMBER_RING * s

    for idx in range(NUM_SECTORS):
        start = sector_start_angle(idx)
        cream = is_even_position(idx)
        body_color = COLOR_BODY_CREAM if cream else COLOR_BODY_BLACK
        ring_color = COLOR_RING_RED if cream else COLOR_RING_GREEN

        parts.append(AnnularSector(
            inner_radius=r_outer_bull, outer_radius=r_triple_in,
            start_angle=start, angle=SECTOR_ANGLE,
            color=body_color, fill_opacity=1.0, stroke_width=0))
        parts.append(AnnularSector(
            inner_radius=r_triple_in, outer_radius=r_triple_out,
            start_angle=start, angle=SECTOR_ANGLE,
            color=ring_color, fill_opacity=1.0, stroke_width=0))
        parts.append(AnnularSector(
            inner_radius=r_triple_out, outer_radius=r_double_in,
            start_angle=start, angle=SECTOR_ANGLE,
            color=body_color, fill_opacity=1.0, stroke_width=0))
        parts.append(AnnularSector(
            inner_radius=r_double_in, outer_radius=r_double_out,
            start_angle=start, angle=SECTOR_ANGLE,
            color=ring_color, fill_opacity=1.0, stroke_width=0))

    parts.append(Circle(radius=r_outer_bull, color=COLOR_BULL_GREEN,
                        fill_opacity=1.0, stroke_width=0))
    parts.append(Circle(radius=r_inner_bull, color=COLOR_BULL_RED,
                        fill_opacity=1.0, stroke_width=0))

    if show_wires:
        for r in (r_outer_bull, r_triple_in, r_triple_out,
                  r_double_in, r_double_out):
            parts.append(Circle(radius=r, color=COLOR_WIRE,
                                stroke_width=1.0, fill_opacity=0.0))
        for idx in range(NUM_SECTORS):
            ang = sector_start_angle(idx)
            x0, y0 = r_outer_bull * np.cos(ang), r_outer_bull * np.sin(ang)
            x1, y1 = r_double_out * np.cos(ang), r_double_out * np.sin(ang)
            parts.append(Line([x0, y0, 0], [x1, y1, 0],
                              color=COLOR_WIRE, stroke_width=1.0))

    number_mobs: list = []
    if show_numbers:
        for idx, value in enumerate(SECTOR_ORDER_CW):
            ang = sector_centre_angle(idx)
            x = r_number_ring * np.cos(ang)
            y = r_number_ring * np.sin(ang)
            t = Text(str(value), font_size=number_font_size,
                     color=COLOR_NUMBER, weight="BOLD")
            t.move_to([x, y, 0])
            number_mobs.append(t)

    return Group(*parts, *number_mobs)


# ---------------------------------------------------------------------------
# Scoring
# ---------------------------------------------------------------------------

def sector_value_for_angle(angle_rad: float) -> int:
    """Return the sector point value (1..20) for a given angle (CCW from +x)."""
    a = (PI / 2 + SECTOR_ANGLE / 2) - angle_rad
    a = a % TAU
    idx = int(a // SECTOR_ANGLE) % NUM_SECTORS
    return SECTOR_ORDER_CW[idx]


def score_at(x: float, y: float) -> int:
    """Score of a dart landing at (x, y) in scene units (double-outer = 1)."""
    r = float(np.hypot(x, y))
    if r > R_DOUBLE_OUTER:
        return 0
    if r <= R_INNER_BULL:
        return 50
    if r <= R_OUTER_BULL:
        return 25
    ang = float(np.arctan2(y, x))
    val = sector_value_for_angle(ang)
    if R_TRIPLE_INNER <= r <= R_TRIPLE_OUTER:
        return 3 * val
    if R_DOUBLE_INNER <= r <= R_DOUBLE_OUTER:
        return 2 * val
    return val


def score_grid(n: int = 400, extent: float = 1.05) -> np.ndarray:
    """Vectorised score map on an n×n grid spanning [-extent, +extent]²."""
    xs = np.linspace(-extent, extent, n)
    ys = np.linspace(-extent, extent, n)
    X, Y = np.meshgrid(xs, ys)
    R = np.hypot(X, Y)
    A = np.arctan2(Y, X)

    a = (PI / 2 + SECTOR_ANGLE / 2) - A
    a = np.mod(a, TAU)
    sector_idx = (a // SECTOR_ANGLE).astype(np.int32) % NUM_SECTORS
    sector_value = np.array(SECTOR_ORDER_CW, dtype=np.int16)[sector_idx]

    out = np.zeros((n, n), dtype=np.int16)
    single = (R > R_OUTER_BULL) & (R < R_TRIPLE_INNER)
    out[single] = sector_value[single]
    single2 = (R > R_TRIPLE_OUTER) & (R < R_DOUBLE_INNER)
    out[single2] = sector_value[single2]
    triple = (R >= R_TRIPLE_INNER) & (R <= R_TRIPLE_OUTER)
    out[triple] = 3 * sector_value[triple]
    double = (R >= R_DOUBLE_INNER) & (R <= R_DOUBLE_OUTER)
    out[double] = 2 * sector_value[double]
    out[R <= R_OUTER_BULL] = 25
    out[R <= R_INNER_BULL] = 50
    out[R > R_DOUBLE_OUTER] = 0
    return out


def expected_score_field(sigma: float, n: int = 400, extent: float = 1.05
                         ) -> np.ndarray:
    """Convolve the score grid with a Gaussian of std `sigma` (scene units).
    Returns an (n, n) float array of expected score per aim point."""
    from scipy.signal import fftconvolve

    score = score_grid(n=n, extent=extent).astype(np.float32)
    dx = 2 * extent / (n - 1)
    radius = max(int(np.ceil(4 * sigma / dx)), 2)
    k = np.arange(-radius, radius + 1) * dx
    g = np.exp(-0.5 * (k / sigma) ** 2)
    g /= g.sum()
    tmp = fftconvolve(score, g[None, :], mode="same")
    out = fftconvolve(tmp, g[:, None], mode="same")
    return out
