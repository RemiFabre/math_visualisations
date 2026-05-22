"""04_sigma_sweep.py — animate the optimal-aim point as σ varies.

The "money shot" of the darts explainer. Run precompute_trajectory.py first
(once) to populate ./_cache/trajectory.npz, then:

    manim -qm 04_sigma_sweep.py SigmaSweep
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Circle,
    Dot,
    FadeIn,
    Rectangle,
    Scene,
    Text,
    VGroup,
    config,
    rate_functions,
)
from manim.mobject.value_tracker import ValueTracker

from dartboard import (  # noqa: E402
    COLOR_BG,
    build_dartboard,
)

config.background_color = COLOR_BG


# Load the precomputed trajectory cache.
_CACHE = Path(__file__).resolve().parent / "_cache" / "trajectory.npz"
if not _CACHE.exists():
    raise SystemExit(
        f"{_CACHE} missing — run precompute_trajectory.py first.")
_d = np.load(_CACHE)
SIGMAS = _d["sigmas"]              # (K,)
AIM_XY = _d["aim_xy"]              # (K, 2)
SCORE = _d["score"]                # (K,)


def aim_at(t: float) -> tuple[np.ndarray, float, float]:
    """Nearest-neighbour sampling: preserves the genuine discontinuity in the
    optimal-aim trajectory (T20 → T19 jump) rather than blurring it."""
    k = int(np.clip(round(t * (len(SIGMAS) - 1)), 0, len(SIGMAS) - 1))
    return AIM_XY[k], float(SIGMAS[k]), float(SCORE[k])


def _trail_color_hex(t: float) -> str:
    import matplotlib.cm as cm
    rgba = cm.plasma(np.clip(t, 0.0, 1.0))
    return "#{:02X}{:02X}{:02X}".format(int(rgba[0] * 255),
                                        int(rgba[1] * 255),
                                        int(rgba[2] * 255))


BOARD_RADIUS = 2.3   # scene units (R_DOUBLE_OUTER in scene coords)


class SigmaSweep(Scene):
    def construct(self):
        # ------------------- Title -------------------------------------------
        title = Text(
            "Where to aim, as your precision changes",
            font_size=32, weight="BOLD")
        title.to_edge(UP, buff=0.25)
        self.play(FadeIn(title))

        # ------------------- Board on the right ------------------------------
        board = build_dartboard(radius=BOARD_RADIUS, number_font_size=16)
        board.to_edge(RIGHT, buff=0.6).shift(0.3 * DOWN)
        self.play(FadeIn(board), run_time=1.0)

        board_origin = board.get_center()

        def board_xy(xy: np.ndarray) -> np.ndarray:
            return board_origin + np.array(
                [xy[0] * BOARD_RADIUS, xy[1] * BOARD_RADIUS, 0.0])

        # ------------------- σ slider on the left -----------------------------
        slider_height = 4.0
        slider_x = -5.0
        slider_top = board_origin[1] + slider_height / 2
        slider_bot = board_origin[1] - slider_height / 2

        slider_bar = Rectangle(width=0.10, height=slider_height,
                               fill_color="#222222", fill_opacity=1.0,
                               stroke_color="#666666", stroke_width=1)
        slider_bar.move_to([slider_x, board_origin[1], 0])

        s_lo_label = Text(f"σ = {SIGMAS[0]:.3f}", font_size=18)
        s_lo_label.next_to([slider_x, slider_bot, 0], DOWN, buff=0.15)
        s_hi_label = Text(f"σ = {SIGMAS[-1]:.3f}", font_size=18)
        s_hi_label.next_to([slider_x, slider_top, 0], UP, buff=0.15)

        slider_caption = Text("aiming\nprecision",
                              font_size=14, line_spacing=0.9)
        slider_caption.next_to(slider_bar, LEFT, buff=0.25)

        self.play(FadeIn(slider_bar), FadeIn(s_lo_label),
                  FadeIn(s_hi_label), FadeIn(slider_caption))

        # ------------------- Trackers ----------------------------------------
        t_tracker = ValueTracker(0.0)

        # ------------------- Slider handle (single Circle, in-place) ---------
        slider_handle = Circle(
            radius=0.18, color=_trail_color_hex(0.0), fill_opacity=1.0,
            stroke_color="#FFFFFF", stroke_width=2,
        )
        slider_handle.move_to([slider_x, slider_bot, 0])

        def update_handle(mob: Circle):
            tt = t_tracker.get_value()
            y = slider_bot + tt * (slider_top - slider_bot)
            mob.move_to([slider_x, y, 0])
            # mutate colour smoothly along the plasma ramp
            mob.set_fill(_trail_color_hex(tt), opacity=1.0)
            mob.set_stroke("#FFFFFF", width=2)

        slider_handle.add_updater(update_handle)

        # ------------------- Optimal-aim pin ---------------------------------
        xy0, sigma0, score0 = aim_at(0.0)
        p0 = board_xy(xy0)
        pin = VGroup(
            Circle(radius=0.14, color="#FFFFFF", fill_opacity=1.0,
                   stroke_color="#000000", stroke_width=2),
            Circle(radius=0.28, color="#FFFFFF", fill_opacity=0.0,
                   stroke_color="#FFFFFF", stroke_width=2),
        )
        pin.move_to(p0)

        def update_pin(mob: VGroup):
            tt = t_tracker.get_value()
            xy, _, _ = aim_at(tt)
            mob.move_to(board_xy(xy))

        pin.add_updater(update_pin)

        # ------------------- σ / score readout (Text, replaced via .become) --
        def _readout_text(tt: float) -> Text:
            _, sigma, score = aim_at(tt)
            sigma_mm = sigma * 170.0
            return Text(
                f"σ = {sigma:.3f} board units  ({sigma_mm:.0f} mm)     "
                f"E[score] = {score:.1f}",
                font_size=22,
            )

        readout = _readout_text(0.0)
        readout.next_to(title, DOWN, buff=0.25)

        def update_readout(mob: Text):
            tt = t_tracker.get_value()
            new = _readout_text(tt)
            new.next_to(title, DOWN, buff=0.25)
            mob.become(new)

        readout.add_updater(update_readout)

        # ------------------- Trail (built incrementally) ---------------------
        trail = VGroup()
        _last_k = [-1]

        def update_trail(_grp, dt):
            tt = t_tracker.get_value()
            k_now = int(np.clip(round(tt * (len(SIGMAS) - 1)),
                                0, len(SIGMAS) - 1))
            while _last_k[0] < k_now:
                _last_k[0] += 1
                k = _last_k[0]
                xy = AIM_XY[k]
                col = _trail_color_hex(k / (len(SIGMAS) - 1))
                trail.add(Dot(point=board_xy(xy), radius=0.075,
                              color=col, fill_opacity=0.90))

        trail.add_updater(update_trail)

        # ------------------- Add and animate ---------------------------------
        self.add(trail, slider_handle, pin, readout)
        self.wait(0.4)

        self.play(
            t_tracker.animate.set_value(1.0),
            run_time=11.0,
            rate_func=rate_functions.linear,
        )

        for mob in (slider_handle, pin, readout, trail):
            mob.clear_updaters()
        self.wait(1.5)
