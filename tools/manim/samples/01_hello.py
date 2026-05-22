"""01_hello.py — minimal Manim CE smoke test (LaTeX-free).

Run from this folder with the venv active:
    manim -ql 01_hello.py HelloScene
        -ql = 480p15 (quick low quality) — use -qh for 1080p60, -qk for 4K.

A LaTeX-rich version lives in 02_latex.py and requires BasicTeX to be on PATH.
"""

from manim import (
    BLUE,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    YELLOW,
    Circle,
    Create,
    FadeIn,
    Scene,
    Square,
    Text,
    Transform,
    Write,
)


class HelloScene(Scene):
    def construct(self):
        title = Text("math_visualisations · Manim CE smoke test", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))

        square = Square(side_length=2, color=BLUE).shift(2 * LEFT)
        circle = Circle(radius=1, color=YELLOW).shift(2 * RIGHT)
        self.play(Create(square), Create(circle))

        subtitle = Text("e^(i·π) + 1 = 0", font_size=40)
        subtitle.next_to(title, DOWN, buff=1.0)
        self.play(FadeIn(subtitle, shift=0.5 * DOWN))

        self.play(Transform(square, circle.copy().shift(LEFT)))
        self.wait(0.5)
