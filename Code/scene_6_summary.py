"""
Scene 6 — Summary & Credits (Target: 4:30 - 5:00)
Displays 'THREE THINGS TO REMEMBER', the general gradient formula,
and the required closing frame with Summary, Credits, AI Disclosure, and 'Thank You!'.
"""

from __future__ import annotations

from manim import (
    Create,
    DOWN,
    FadeIn,
    FadeOut,
    LEFT,
    Line,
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
    AI_TOOLS_NOTE,
    ANIMATION_ENGINE,
    BG_COLOR,
    CONTOUR_CYAN,
    EQUATION_WHITE,
    GRADIENT_ORANGE,
    IMPORTANT_YELLOW,
    MUTED_TEXT,
    STUDENT_ID,
    STUDENT_NAME,
    SUBJECT_NAME,
    TOPIC_NAME,
    Y_AXIS_GREEN,
    cue_budget,
    fit_wait,
    load_timings,
    make_card,
)


class Scene6Summary(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG_COLOR
        timings = load_timings()

        # ------------------------------------------------------------------
        # Cue s6_c1: THREE THINGS TO REMEMBER + general gradient formula
        # ------------------------------------------------------------------
        b1 = cue_budget(timings, "s6_c1", 18.0)

        summary_title = Text(
            "THREE THINGS TO REMEMBER",
            font_size=36,
            weight="BOLD",
            color=IMPORTANT_YELLOW,
        ).to_edge(UP, buff=0.55)
        underline = Line(LEFT * 4.5, RIGHT * 4.5, color=GRADIENT_ORANGE, stroke_width=2.5).next_to(
            summary_title, DOWN, buff=0.14
        )

        items = [
            ("1.", "The gradient is a vector of partial derivatives.", EQUATION_WHITE),
            ("2.", "It points in the direction of steepest increase (⊥ to contours).", GRADIENT_ORANGE),
            ("3.", "Its magnitude gives the maximum directional derivative.", CONTOUR_CYAN),
        ]

        rows = VGroup()
        for num, text_str, col in items:
            row_card = make_card(width=11.0, height=0.92, fill_opacity=0.86)
            row_lbl = VGroup(
                Text(num, font_size=26, weight="BOLD", color=IMPORTANT_YELLOW),
                Text(text_str, font_size=24, color=col),
            ).arrange(RIGHT, buff=0.3)
            row_lbl.move_to(row_card.get_center()).align_to(row_card, LEFT).shift(RIGHT * 0.4)
            rows.add(VGroup(row_card, row_lbl))
        rows.arrange(DOWN, buff=0.25).next_to(underline, DOWN, buff=0.4)

        formula = MathTex(
            r"\nabla f(x, y) = \begin{bmatrix} \dfrac{\partial f}{\partial x} \\[8pt] \dfrac{\partial f}{\partial y} \end{bmatrix}",
            font_size=36,
            color=EQUATION_WHITE,
        ).next_to(rows, DOWN, buff=0.45)
        formula_box = SurroundingRectangle(formula, color=Y_AXIS_GREEN, buff=0.18, corner_radius=0.1)

        elapsed = 0.0
        self.play(FadeIn(summary_title), Create(underline), run_time=1.0)
        elapsed += 1.0

        for row in rows:
            self.play(FadeIn(row), run_time=1.6)
            elapsed += 1.6
            self.wait(0.8)
            elapsed += 0.8

        self.play(Write(formula), Create(formula_box), run_time=2.0)
        elapsed += 2.0
        fit_wait(self, b1, elapsed)

        # ------------------------------------------------------------------
        # Cue s6_c2: Closing Frame — Summary, Credits, AI Disclosure & Thank You!
        # ------------------------------------------------------------------
        b2 = cue_budget(timings, "s6_c2", 12.0)

        self.play(
            FadeOut(summary_title, underline, rows, formula, formula_box),
            run_time=0.8,
        )

        closing_card = make_card(width=11.8, height=6.1, fill_opacity=0.92)
        thank_you = Text("Thank You!", font_size=44, weight="BOLD", color=IMPORTANT_YELLOW)
        recap_line = Text(
            "Key Takeaway:  ∇f = (∂f/∂x, ∂f/∂y)  gives steepest ascent direction & rate",
            font_size=21,
            color=CONTOUR_CYAN,
        )
        divider = Line(LEFT * 4.8, RIGHT * 4.8, color=GRADIENT_ORANGE, stroke_width=2.0)

        credits_lines = VGroup(
            Text(f"Topic: {TOPIC_NAME}   |   Subject: {SUBJECT_NAME}", font_size=20, color=EQUATION_WHITE),
            Text(f"Student Name: {STUDENT_NAME}   |   Student ID: {STUDENT_ID}", font_size=20, color=EQUATION_WHITE),
            Text(f"Animation: {ANIMATION_ENGINE} (Python) & LaTeX", font_size=19, color=MUTED_TEXT),
            Text(AI_TOOLS_NOTE, font_size=18, color=MUTED_TEXT),
            Text(
                "References: J. Stewart (Multivariable Calculus), Manim CE Docs, 3Blue1Brown Inspiration",
                font_size=17,
                color=MUTED_TEXT,
            ),
        ).arrange(DOWN, buff=0.22)

        closing_stack = VGroup(thank_you, recap_line, divider, credits_lines).arrange(DOWN, buff=0.28)
        closing_stack.move_to(closing_card.get_center())

        elapsed = 0.8
        self.play(FadeIn(closing_card, thank_you, recap_line), Create(divider), run_time=1.4)
        elapsed += 1.4
        self.play(FadeIn(credits_lines), run_time=1.6)
        elapsed += 1.6
        fit_wait(self, b2, elapsed)
