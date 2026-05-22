"""02_dartboard.py — render a regulation dartboard in Manim.

Run:
    manim -ql 02_dartboard.py BoardIntro
    manim -qh 02_dartboard.py BoardIntro   # 1080p60 for the real render
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (
    DOWN,
    UP,
    Create,
    FadeIn,
    Scene,
    Text,
    config,
)

from dartboard import COLOR_BG, build_dartboard  # noqa: E402


# Use a dark background and 16:9
config.background_color = COLOR_BG


class BoardIntro(Scene):
    def construct(self):
        # Build the board directly at the desired radius so text stays readable.
        board = build_dartboard(radius=2.6)
        board.shift(0.4 * DOWN)   # leave room for title up top

        title = Text("A regulation dartboard", font_size=36, weight="BOLD")
        title.to_edge(UP, buff=0.3)

        subtitle = Text(
            "20 sectors · doubles (2×) · triples (3×) · bull (25) · bullseye (50)",
            font_size=18,
        )
        subtitle.next_to(title, DOWN, buff=0.15)

        self.play(FadeIn(title))
        self.play(FadeIn(subtitle))

        # Fade the board in piece by piece for a satisfying reveal.
        # Group all non-Text children (Circles, AnnularSectors, Lines, ...).
        from manim import Group
        non_text = Group(*[m for m in board if not isinstance(m, Text)])
        text_only = Group(*[m for m in board if isinstance(m, Text)])

        self.play(FadeIn(non_text, run_time=1.5))
        self.play(FadeIn(text_only, run_time=0.8))
        self.wait(1.2)
