"""
Scene 2 — Concept Introduction (Target: 0:35 - 1:15)
Introduces the gradient vector as the combination of partial derivatives
df/dx and df/dy on a clean 2D coordinate system.
"""

from __future__ import annotations

from manim import (
    Arrow,
    Create,
    DOWN,
    Dot,
    FadeIn,
    FadeOut,
    LEFT,
    MathTex,
    RIGHT,
    Scene,
    SurroundingRectangle,
    Text,
    UP,
    VGroup,
    Write,
)

from config import (
    BG_COLOR,
    CONTOUR_CYAN,
    EQUATION_WHITE,
    GRADIENT_ORANGE,
    IMPORTANT_YELLOW,
    MUTED_TEXT,
    X_AXIS_RED,
    Y_AXIS_GREEN,
    cue_budget,
    fit_wait,
    load_timings,
    make_card,
    make_colored_2d_axes,
    make_header,
)


class Scene2Introduction(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG_COLOR
        timings = load_timings()

        header = make_header("What Is the Gradient?", "2-Variable Scalar Function")
        self.play(FadeIn(header), run_time=0.8)

        # ------------------------------------------------------------------
        # Cue s2_c1: Clean coordinate system + introduce f(x, y)
        # ------------------------------------------------------------------
        b1 = cue_budget(timings, "s2_c1", 11.0)
        axes = make_colored_2d_axes(
            x_range=(-1, 5, 1),
            y_range=(-1, 5, 1),
            x_length=5.2,
            y_length=4.8,
        ).to_edge(LEFT, buff=0.7).shift(DOWN * 0.35)

        x_lbl = MathTex("x", font_size=26, color=X_AXIS_RED).next_to(axes.x_axis.get_end(), RIGHT, buff=0.15)
        y_lbl = MathTex("y", font_size=26, color=Y_AXIS_GREEN).next_to(axes.y_axis.get_end(), UP, buff=0.12)

        sample_pt = Dot(axes.c2p(2, 2), radius=0.09, color=IMPORTANT_YELLOW)
        pt_lbl = MathTex("(x, y)", font_size=26, color=IMPORTANT_YELLOW).next_to(sample_pt, DOWN + LEFT, buff=0.12)

        right_card = make_card(width=6.2, height=5.75, fill_opacity=0.86)
        right_card.to_edge(RIGHT, buff=0.5).shift(DOWN * 0.25)

        fn_tex = MathTex(r"z = f(x, y)", font_size=38, color=EQUATION_WHITE)
        fn_desc = Text("Differentiable function of two variables", font_size=20, color=MUTED_TEXT)
        fn_block = VGroup(fn_tex, fn_desc).arrange(DOWN, buff=0.14)
        fn_block.move_to(right_card.get_top() + DOWN * 0.72)

        elapsed = 0.8
        self.play(
            Create(axes),
            FadeIn(x_lbl, y_lbl),
            FadeIn(right_card),
            Write(fn_tex),
            FadeIn(fn_desc),
            run_time=2.2,
        )
        elapsed += 2.2
        self.play(FadeIn(sample_pt, pt_lbl), run_time=1.0)
        elapsed += 1.0
        fit_wait(self, b1, elapsed)

        # ------------------------------------------------------------------
        # Cue s2_c2: Partial derivative wrt x and partial derivative wrt y
        # ------------------------------------------------------------------
        b2 = cue_budget(timings, "s2_c2", 14.5)
        dx_arrow = Arrow(axes.c2p(2, 2), axes.c2p(3.4, 2), buff=0, color=X_AXIS_RED, stroke_width=5)
        dy_arrow = Arrow(axes.c2p(2, 2), axes.c2p(2, 4.1), buff=0, color=Y_AXIS_GREEN, stroke_width=5)

        px_row = VGroup(
            MathTex(r"\frac{\partial f}{\partial x}", font_size=36, color=X_AXIS_RED),
            Text(":  slope along x  (y fixed)", font_size=21, color=EQUATION_WHITE),
        ).arrange(RIGHT, buff=0.25)
        py_row = VGroup(
            MathTex(r"\frac{\partial f}{\partial y}", font_size=36, color=Y_AXIS_GREEN),
            Text(":  slope along y  (x fixed)", font_size=21, color=EQUATION_WHITE),
        ).arrange(RIGHT, buff=0.25)

        partials_group = VGroup(px_row, py_row).arrange(DOWN, aligned_edge=LEFT, buff=0.26)
        partials_group.next_to(fn_block, DOWN, buff=0.30)

        dx_tag = MathTex(r"\frac{\partial f}{\partial x}", font_size=24, color=X_AXIS_RED).next_to(dx_arrow, DOWN, buff=0.12)
        dy_tag = MathTex(r"\frac{\partial f}{\partial y}", font_size=24, color=Y_AXIS_GREEN).next_to(dy_arrow, LEFT, buff=0.12)

        elapsed = 0.0
        self.play(Create(dx_arrow), FadeIn(dx_tag), Write(px_row), run_time=2.6)
        elapsed += 2.6
        self.wait(1.0)
        elapsed += 1.0
        self.play(Create(dy_arrow), FadeIn(dy_tag), Write(py_row), run_time=2.6)
        elapsed += 2.6
        fit_wait(self, b2, elapsed)

        # ------------------------------------------------------------------
        # Cue s2_c3: Combine into gradient vector nabla f(x, y)
        # ------------------------------------------------------------------
        b3 = cue_budget(timings, "s2_c3", 14.5)
        grad_arrow = Arrow(
            axes.c2p(2, 2),
            axes.c2p(3.4, 4.1),
            buff=0,
            color=GRADIENT_ORANGE,
            stroke_width=6,
        )
        grad_tag = MathTex(r"\nabla f", font_size=30, color=GRADIENT_ORANGE).next_to(
            grad_arrow.get_end(), RIGHT + UP, buff=0.08
        )

        grad_def = MathTex(
            r"\nabla f(x, y) = \begin{bmatrix} \dfrac{\partial f}{\partial x} \\[8pt] \dfrac{\partial f}{\partial y} \end{bmatrix} = \left(\frac{\partial f}{\partial x},\, \frac{\partial f}{\partial y}\right)",
            font_size=28,
            color=EQUATION_WHITE,
        )
        grad_def.next_to(partials_group, DOWN, buff=0.32)
        grad_box = SurroundingRectangle(grad_def, color=GRADIENT_ORANGE, buff=0.14, corner_radius=0.1)

        meaning_text = Text(
            "Direction = steepest climb   •   Length = steepness",
            font_size=18,
            color=IMPORTANT_YELLOW,
        ).next_to(grad_box, DOWN, buff=0.18)

        elapsed = 0.0
        self.play(Create(grad_arrow), FadeIn(grad_tag), Write(grad_def), run_time=2.8)
        elapsed += 2.8
        self.play(Create(grad_box), FadeIn(meaning_text), run_time=1.4)
        elapsed += 1.4
        fit_wait(self, b3 - 0.8, elapsed)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
