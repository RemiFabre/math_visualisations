"""05_samples_scatter.py — Monte Carlo throws falling onto the board.

The narrative beat: "every throw is a random sample." We start with a few
darts at the aim point, scale to a swarm, color them by their score, and
overlay a 2σ covariance ellipse plus a running expected-score counter.

Run:
    manim -qm 05_samples_scatter.py SamplesScatter
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
from manim import (
    DOWN,
    PI,
    RIGHT,
    UP,
    Circle,
    Create,
    Dot,
    FadeIn,
    FadeOut,
    Scene,
    Text,
    VGroup,
    config,
)

from dartboard import (  # noqa: E402
    COLOR_BG,
    build_dartboard,
    score_at,
)

config.background_color = COLOR_BG


# Aim near T20 — the "obvious" beginner choice.
AIM_X = 0.00
AIM_Y = 0.608   # T20 area
SIGMA = 0.10    # board units (~17 mm) — borderline-precise
N_SAMPLES = 250
BOARD_RADIUS = 2.7   # scene units


def score_colour(score: int) -> str:
    """Map a single-throw score to a colour. Higher = warmer."""
    import matplotlib.cm as cm
    # Normalise score into [0, 1]. 60 = T20 max; 0 = miss.
    t = float(np.clip(score / 60.0, 0.0, 1.0))
    rgba = cm.plasma(t)
    return "#{:02X}{:02X}{:02X}".format(int(rgba[0] * 255),
                                        int(rgba[1] * 255),
                                        int(rgba[2] * 255))


class SamplesScatter(Scene):
    def construct(self):
        scale = BOARD_RADIUS
        board = build_dartboard(radius=scale, number_font_size=16)
        board.shift(0.3 * DOWN)
        self.play(FadeIn(board), run_time=0.8)

        board_origin = board.get_center()

        def board_xy(x: float, y: float) -> np.ndarray:
            return board_origin + np.array(
                [x * scale, y * scale, 0.0])

        # ---- Aim crosshair --------------------------------------------------
        aim_pos = board_xy(AIM_X, AIM_Y)
        aim_cross = VGroup(
            Circle(radius=0.10, color="#FFFFFF", fill_opacity=0,
                   stroke_color="#FFFFFF", stroke_width=2),
            Circle(radius=0.04, color="#FFFFFF", fill_opacity=1,
                   stroke_color="#000000", stroke_width=1),
        ).move_to(aim_pos)

        aim_label = Text(
            f"aim: ({AIM_X:+.2f}, {AIM_Y:+.2f})  ·  σ = {SIGMA:.2f}",
            font_size=22,
        ).to_edge(UP, buff=0.3)

        self.play(FadeIn(aim_label), FadeIn(aim_cross))
        self.wait(0.4)

        # ---- 2σ covariance ellipse (Manim-style) ----------------------------
        # Isotropic Σ = σ²I, so the 2σ contour is a circle of radius 2σ.
        ellipse_2s = Circle(
            radius=2 * SIGMA * scale, color="#FFD56A",
            fill_opacity=0.05, stroke_color="#FFD56A", stroke_width=2,
        ).move_to(aim_pos)
        ellipse_label = Text("2σ contour", font_size=18,
                             color="#FFD56A").next_to(
            ellipse_2s, DOWN, buff=0.05).shift(2 * SIGMA * scale * UP)
        self.play(Create(ellipse_2s), FadeIn(ellipse_label))
        self.wait(0.3)

        # ---- Sample one dart at a time, scaling up to N_SAMPLES -------------
        rng = np.random.default_rng(2026)

        def sample_xy() -> tuple[float, float, int]:
            x = AIM_X + rng.normal(0.0, SIGMA)
            y = AIM_Y + rng.normal(0.0, SIGMA)
            return x, y, score_at(x, y)

        # Running readout
        running_mean = 0.0
        n_so_far = 0

        readout = Text("n = 0    mean = 0.0", font_size=22)
        readout.to_edge(DOWN, buff=0.3)
        self.play(FadeIn(readout))

        all_dots: list[Dot] = []
        all_scores: list[int] = []

        # First 6 throws: slow + individually animated
        for i in range(6):
            x, y, s = sample_xy()
            d = Dot(point=board_xy(x, y), radius=0.06,
                    color=score_colour(s), fill_opacity=0.95)
            all_dots.append(d)
            all_scores.append(s)
            n_so_far += 1
            running_mean = float(np.mean(all_scores))
            new_readout = Text(
                f"n = {n_so_far}    mean = {running_mean:.1f}    last = {s}",
                font_size=22,
            ).to_edge(DOWN, buff=0.3)
            self.play(FadeIn(d, scale=0.4),
                      readout.animate.become(new_readout),
                      run_time=0.35)

        # Next batches: faster animations
        for n_batch, batch_runtime in [(14, 1.0), (30, 1.0),
                                       (60, 1.2), (140, 1.5)]:
            batch_dots = []
            for _ in range(n_batch):
                x, y, s = sample_xy()
                d = Dot(point=board_xy(x, y), radius=0.045,
                        color=score_colour(s), fill_opacity=0.88)
                batch_dots.append(d)
                all_dots.append(d)
                all_scores.append(s)
            n_so_far += n_batch
            running_mean = float(np.mean(all_scores))
            new_readout = Text(
                f"n = {n_so_far}    E[score] ≈ {running_mean:.1f}",
                font_size=22,
            ).to_edge(DOWN, buff=0.3)
            self.play(
                *[FadeIn(d, scale=0.6) for d in batch_dots],
                readout.animate.become(new_readout),
                run_time=batch_runtime,
            )

        self.wait(1.2)

        # ---- Highlight the gap between "aim at T20" and the actual mean ----
        annotation = Text(
            f"aiming at T20 with σ={SIGMA:.2f}  →  E[score] ≈ {running_mean:.1f}",
            font_size=22, color="#FFD56A",
        ).to_edge(DOWN, buff=0.3)
        self.play(readout.animate.become(annotation))
        self.wait(1.0)
