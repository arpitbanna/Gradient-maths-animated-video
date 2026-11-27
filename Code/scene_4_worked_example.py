"""
Scene 4 — Worked Example (Target: 2:10 - 3:35)
Step-by-step calculation for f(x, y) = x^2 + y^2 at P = (1, 2):
  Step 1: df/dx = 2x
  Step 2: df/dy = 2y
  Step 3: grad f(x, y) = [2x, 2y]^T
  Step 4: grad f(1, 2) = [2, 4]^T
  Step 5: ||grad f(1, 2)|| = sqrt(2^2 + 4^2) = 2*sqrt(5)
  Step 6: u_max = (1/sqrt(5), 2/sqrt(5))
Synchronized with live 1:1 XY-plane graph showing P(1, 2), components, gradient, and unit vector.
"""

from __future__ import annotations

import math
import numpy as np
from manim import (
    Arrow,
    BraceBetweenPoints,
    Create,
    DashedLine,
    Dot,
    DOWN,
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
    CONTOUR_LEVELS,
    EQUATION_WHITE,
    GRADIENT_ORANGE,
    IMPORTANT_YELLOW,
    MUTED_TEXT,
    UNIT_GOLD,
    X_AXIS_RED,
    Y_AXIS_GREEN,
    cue_budget,
    fit_wait,
    load_timings,
    make_2d_contour_circle,
    make_card,
    make_colored_2d_axes,
    make_header,
)


class Scene4WorkedExample(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG_COLOR
        timings = load_timings()

        header = make_header("Worked Example: f(x, y) = x² + y²", "Point P = (1, 2)")
        self.play(FadeIn(header), run_time=0.7)

        # Left calculation card
        left_card = make_card(width=6.35, height=5.85, fill_opacity=0.88)
        left_card.to_edge(LEFT, buff=0.45).shift(DOWN * 0.35)

        # Right 1:1 aspect-ratio 2D XY-plane
        # x_span = 7.6, y_span = 9.0; scale = 0.62 -> x_length = 4.712, y_length = 5.58
        axes = make_colored_2d_axes(
            x_range=(-3.2, 4.4, 1),
            y_range=(-2.2, 6.8, 1),
            x_length=4.712,
            y_length=5.58,
        ).to_edge(RIGHT, buff=0.55).shift(DOWN * 0.35)

        x_lbl = MathTex("x", font_size=24, color=X_AXIS_RED).next_to(axes.x_axis.get_end(), RIGHT, buff=0.1)
        y_lbl = MathTex("y", font_size=24, color=Y_AXIS_GREEN).next_to(axes.y_axis.get_end(), UP, buff=0.1)

        contours = VGroup(
            *[make_2d_contour_circle(axes, c, color=CONTOUR_CYAN, stroke_width=1.8) for c in CONTOUR_LEVELS]
        )
        for ring in contours:
            ring.set_fill(opacity=0.0).set_stroke(opacity=0.52)
        contour_p = make_2d_contour_circle(axes, 5, color=IMPORTANT_YELLOW, stroke_width=2.4)
        contour_p.set_fill(opacity=0.0).set_stroke(opacity=0.82)

        p_dot = Dot(axes.c2p(1, 2), radius=0.09, color=IMPORTANT_YELLOW)
        p_lbl = MathTex(r"P(1, 2)", font_size=24, color=IMPORTANT_YELLOW).next_to(p_dot, LEFT + DOWN, buff=0.1)

        # ------------------------------------------------------------------
        # Cue s4_c1: Setup f(x, y) = x^2 + y^2 and point P = (1, 2)
        # ------------------------------------------------------------------
        b1 = cue_budget(timings, "s4_c1", 11.0)
        fn_eq = MathTex(r"f(x, y) = x^2 + y^2", font_size=32, color=EQUATION_WHITE)
        f_val_eq = MathTex(r"f(1, 2) = 1^2 + 2^2 = 5", font_size=26, color=IMPORTANT_YELLOW)
        setup_grp = VGroup(fn_eq, f_val_eq).arrange(DOWN, buff=0.16)
        setup_grp.move_to(left_card.get_top() + DOWN * 0.72)

        elapsed = 0.7
        self.play(
            FadeIn(left_card),
            Create(axes),
            FadeIn(x_lbl, y_lbl),
            Create(contours),
            Create(contour_p),
            run_time=2.0,
        )
        elapsed += 2.0
        self.play(Write(fn_eq), FadeIn(p_dot, p_lbl), run_time=1.8)
        elapsed += 1.8
        self.play(Write(f_val_eq), run_time=1.4)
        elapsed += 1.4
        fit_wait(self, b1, elapsed)

        # ------------------------------------------------------------------
        # Cue s4_c2: Step 1 — df/dx = 2x
        # ------------------------------------------------------------------
        b2 = cue_budget(timings, "s4_c2", 12.0)
        step1_lbl = Text("Step 1: Differentiate w.r.t. x (y constant)", font_size=19, color=X_AXIS_RED)
        step1_eq = MathTex(r"\frac{\partial f}{\partial x} = 2x", font_size=30, color=EQUATION_WHITE)
        step1_grp = VGroup(step1_lbl, step1_eq).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        step1_grp.next_to(setup_grp, DOWN, buff=0.35).align_to(left_card, LEFT).shift(RIGHT * 0.45)

        elapsed = 0.0
        self.play(FadeIn(step1_lbl), Write(step1_eq), run_time=2.4)
        elapsed += 2.4
        fit_wait(self, b2, elapsed)

        # ------------------------------------------------------------------
        # Cue s4_c3: Step 2 — df/dy = 2y
        # ------------------------------------------------------------------
        b3 = cue_budget(timings, "s4_c3", 11.0)
        step2_lbl = Text("Step 2: Differentiate w.r.t. y (x constant)", font_size=19, color=Y_AXIS_GREEN)
        step2_eq = MathTex(r"\frac{\partial f}{\partial y} = 2y", font_size=30, color=EQUATION_WHITE)
        step2_grp = VGroup(step2_lbl, step2_eq).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        step2_grp.next_to(step1_grp, DOWN, aligned_edge=LEFT, buff=0.32)

        elapsed = 0.0
        self.play(FadeIn(step2_lbl), Write(step2_eq), run_time=2.4)
        elapsed += 2.4
        fit_wait(self, b3, elapsed)

        # ------------------------------------------------------------------
        # Cue s4_c4: Step 3 — Construct grad f(x, y) = [2x, 2y]^T
        # ------------------------------------------------------------------
        b4 = cue_budget(timings, "s4_c4", 11.0)
        step3_lbl = Text("Step 3: Construct the gradient vector", font_size=19, color=GRADIENT_ORANGE)
        step3_eq = MathTex(
            r"\nabla f(x, y) = \begin{bmatrix} 2x \\[4pt] 2y \end{bmatrix}",
            font_size=32,
            color=EQUATION_WHITE,
        )
        step3_grp = VGroup(step3_lbl, step3_eq).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        step3_grp.next_to(step2_grp, DOWN, aligned_edge=LEFT, buff=0.34)
        step3_box = SurroundingRectangle(step3_eq, color=GRADIENT_ORANGE, buff=0.12, corner_radius=0.08)

        elapsed = 0.0
        self.play(FadeIn(step3_lbl), Write(step3_eq), run_time=2.5)
        elapsed += 2.5
        self.play(Create(step3_box), run_time=0.9)
        elapsed += 0.9
        fit_wait(self, b4, elapsed)

        # ------------------------------------------------------------------
        # Cue s4_c5: Step 4 — Substitute P = (1, 2) -> (2, 4) & plot components
        # ------------------------------------------------------------------
        b5 = cue_budget(timings, "s4_c5", 15.0)
        # Compact Phase A into a neat top header inside left_card so Steps 4-6 stay crisp & uncrowded
        compact_top = MathTex(
            r"f(x,y)=x^2+y^2 \;\Rightarrow\; \nabla f(x,y)=\begin{bmatrix}2x\\2y\end{bmatrix}",
            font_size=26,
            color=CONTOUR_CYAN,
        ).move_to(left_card.get_top() + DOWN * 0.58)

        step4_lbl = Text("Step 4: Substitute P = (1, 2)", font_size=19, color=IMPORTANT_YELLOW)
        step4_eq = MathTex(
            r"\nabla f(1, 2) = \begin{bmatrix} 2(1) \\[3pt] 2(2) \end{bmatrix} = \begin{bmatrix} 2 \\[3pt] 4 \end{bmatrix}",
            font_size=30,
            color=GRADIENT_ORANGE,
        )
        step4_grp = VGroup(step4_lbl, step4_eq).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        step4_grp.next_to(compact_top, DOWN, buff=0.35).align_to(left_card, LEFT).shift(RIGHT * 0.45)

        # On the graph: components (+2 in x, +4 in y) and gradient arrow from (1,2) to (3,6)
        dx_line = DashedLine(axes.c2p(1, 2), axes.c2p(3, 2), color=X_AXIS_RED, stroke_width=2.8)
        dy_line = DashedLine(axes.c2p(3, 2), axes.c2p(3, 6), color=Y_AXIS_GREEN, stroke_width=2.8)
        dx_num = MathTex(r"\Delta x = 2", font_size=22, color=X_AXIS_RED).next_to(dx_line, DOWN, buff=0.1)
        dy_num = MathTex(r"\Delta y = 4", font_size=22, color=Y_AXIS_GREEN).next_to(dy_line, RIGHT, buff=0.1)

        grad_arrow = Arrow(
            axes.c2p(1, 2),
            axes.c2p(3, 6),
            buff=0,
            color=GRADIENT_ORANGE,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.13,
        )
        grad_lbl = MathTex(r"\nabla f(1,2)=(2,4)", font_size=22, color=GRADIENT_ORANGE).next_to(
            grad_arrow.get_end(), UP, buff=0.12
        )

        elapsed = 0.0
        self.play(
            FadeOut(setup_grp, step1_grp, step2_grp, step3_grp, step3_box),
            FadeIn(compact_top),
            run_time=1.0,
        )
        elapsed += 1.0
        self.play(FadeIn(step4_lbl), Write(step4_eq), run_time=2.6)
        elapsed += 2.6
        self.play(Create(dx_line), FadeIn(dx_num), Create(dy_line), FadeIn(dy_num), run_time=2.2)
        elapsed += 2.2
        self.play(Create(grad_arrow), FadeIn(grad_lbl), run_time=1.6)
        elapsed += 1.6
        fit_wait(self, b5, elapsed)

        # ------------------------------------------------------------------
        # Cue s4_c6: Step 5 — Magnitude ||grad f(1,2)|| = sqrt(20) = 2*sqrt(5)
        # ------------------------------------------------------------------
        b6 = cue_budget(timings, "s4_c6", 12.0)
        step5_lbl = Text("Step 5: Compute gradient magnitude", font_size=19, color=IMPORTANT_YELLOW)
        step5_eq = MathTex(
            r"\|\nabla f(1, 2)\| = \sqrt{2^2 + 4^2} = \sqrt{20} = 2\sqrt{5} \approx 4.47",
            font_size=24,
            color=EQUATION_WHITE,
        )
        step5_grp = VGroup(step5_lbl, step5_eq).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        step5_grp.next_to(step4_grp, DOWN, aligned_edge=LEFT, buff=0.36)

        len_brace = BraceBetweenPoints(
            axes.c2p(1, 2),
            axes.c2p(3, 6),
            direction=np.array([-2 / math.sqrt(5), 1 / math.sqrt(5), 0.0]),
            color=IMPORTANT_YELLOW,
        )
        len_tex = MathTex(r"2\sqrt{5}", font_size=22, color=IMPORTANT_YELLOW).next_to(
            len_brace.get_center(), LEFT + UP, buff=0.20
        )

        elapsed = 0.0
        self.play(
            FadeOut(grad_lbl),
            FadeIn(step5_lbl),
            Write(step5_eq),
            run_time=2.8,
        )
        elapsed += 2.8
        self.play(FadeIn(len_brace, len_tex), run_time=1.3)
        elapsed += 1.3
        fit_wait(self, b6, elapsed)

        # ------------------------------------------------------------------
        # Cue s4_c7: Step 6 — Unit gradient direction u_max
        # ------------------------------------------------------------------
        b7 = cue_budget(timings, "s4_c7", 13.0)
        step6_lbl = Text("Step 6: Normalize to unit direction", font_size=19, color=UNIT_GOLD)
        step6_eq = MathTex(
            r"\mathbf{u}_{\max} = \frac{1}{2\sqrt{5}}\begin{bmatrix} 2 \\ 4 \end{bmatrix} = \frac{1}{\sqrt{5}}\begin{bmatrix} 1 \\ 2 \end{bmatrix}",
            font_size=28,
            color=UNIT_GOLD,
        )
        step6_grp = VGroup(step6_lbl, step6_eq).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        step6_grp.next_to(step5_grp, DOWN, aligned_edge=LEFT, buff=0.36)

        u_end = (1 + 1 / math.sqrt(5), 2 + 2 / math.sqrt(5))
        unit_arrow = Arrow(
            axes.c2p(1, 2),
            axes.c2p(*u_end),
            buff=0,
            color=UNIT_GOLD,
            stroke_width=7,
            max_tip_length_to_length_ratio=0.28,
        )
        unit_lbl = MathTex(r"\mathbf{u}_{\max}", font_size=24, color=UNIT_GOLD).next_to(
            unit_arrow.get_end(), RIGHT + DOWN, buff=0.08
        )

        elapsed = 0.0
        self.play(FadeIn(step6_lbl), Write(step6_eq), run_time=2.8)
        elapsed += 2.8
        self.play(Create(unit_arrow), FadeIn(unit_lbl), run_time=1.6)
        elapsed += 1.6
        fit_wait(self, b7 - 0.8, elapsed)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
