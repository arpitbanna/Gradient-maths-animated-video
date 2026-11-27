"""
Scene 1 — Hook / Context (Target: 0:00 - 0:35)
Presents the required opening frame (title, concept, student name/ID),
introduces the 3D bowl surface z = x^2 + y^2 with a moving point, and poses
the steepest-ascent motivating question.
"""

from __future__ import annotations

import math
from manim import (
    Arrow3D,
    Create,
    DEGREES,
    DOWN,
    Dot3D,
    FadeIn,
    FadeOut,
    LEFT,
    Line,
    MathTex,
    RIGHT,
    Text,
    ThreeDScene,
    UP,
    ValueTracker,
    VGroup,
    always_redraw,
)

from config import (
    BG_COLOR,
    CONTOUR_CYAN,
    EQUATION_WHITE,
    GRADIENT_ORANGE,
    IMPORTANT_YELLOW,
    MUTED_TEXT,
    PANEL_BORDER,
    STUDENT_ID,
    STUDENT_NAME,
    SUBJECT_NAME,
    TOPIC_NAME,
    VIDEO_SUBTITLE,
    VIDEO_TITLE,
    cue_budget,
    fit_wait,
    load_timings,
    make_card,
    make_colored_3d_axes,
    make_paraboloid_surface,
    paraboloid_z,
)


class Scene1Hook(ThreeDScene):
    def construct(self) -> None:
        self.camera.background_color = BG_COLOR
        timings = load_timings()

        # ------------------------------------------------------------------
        # Cue s1_c1: Opening frame (present on frame 0 as required)
        # ------------------------------------------------------------------
        b1 = cue_budget(timings, "s1_c1", 7.5)
        card = make_card(width=11.4, height=5.4, fill_opacity=0.92)
        title = Text(VIDEO_TITLE.upper(), font_size=44, weight="BOLD", color=EQUATION_WHITE)
        subtitle = Text(VIDEO_SUBTITLE, font_size=26, color=CONTOUR_CYAN)
        divider = Line(LEFT * 4.5, RIGHT * 4.5, color=GRADIENT_ORANGE, stroke_width=2.5)
        concept_line = Text(
            f"Topic: {TOPIC_NAME}   |   Function: f(x, y) = x² + y²",
            font_size=22,
            color=IMPORTANT_YELLOW,
        )
        subject_line = Text(f"Subject: {SUBJECT_NAME}", font_size=20, color=MUTED_TEXT)
        student_line = Text(
            f"Student Name: {STUDENT_NAME}     •     Student ID: {STUDENT_ID}",
            font_size=20,
            color=EQUATION_WHITE,
        )

        title_stack = VGroup(
            title, subtitle, divider, concept_line, subject_line, student_line
        ).arrange(DOWN, buff=0.28)
        title_group = VGroup(card, title_stack)
        title_group.move_to([0, 0, 0])

        # Add immediately so frame 0 has all required assessment identifiers
        self.add_fixed_in_frame_mobjects(title_group)
        self.play(Create(divider), run_time=1.0)
        fit_wait(self, b1 - 1.2, 1.0)
        self.play(FadeOut(title_group), run_time=1.2)
        self.remove_fixed_in_frame_mobjects(title_group)

        # ------------------------------------------------------------------
        # Cue s1_c2: 3D Bowl surface + moving point across z = x^2 + y^2
        # ------------------------------------------------------------------
        b2 = cue_budget(timings, "s1_c2", 13.0)
        self.set_camera_orientation(phi=65 * DEGREES, theta=-48 * DEGREES, zoom=0.88)

        axes = make_colored_3d_axes(
            x_range=(-3.2, 3.2, 1),
            y_range=(-3.2, 3.2, 1),
            z_range=(0, 12, 2),
            x_length=6.0,
            y_length=6.0,
            z_length=4.2,
        )
        surface = make_paraboloid_surface(
            axes, u_range=(-2.4, 2.4), v_range=(-2.4, 2.4), resolution=(26, 26), fill_opacity=0.72
        )

        hud_surface = VGroup(
            make_card(width=5.1, height=0.85, fill_opacity=0.84),
            MathTex(r"z = f(x, y) = x^2 + y^2", font_size=30, color=EQUATION_WHITE),
        )
        hud_surface[1].move_to(hud_surface[0].get_center())
        hud_surface.to_corner(UP + LEFT, buff=0.35)
        hud_surface.set_opacity(0)
        self.add_fixed_in_frame_mobjects(hud_surface)

        t_tracker = ValueTracker(0.0)

        def path_xy(t: float) -> tuple[float, float]:
            # Smooth path ending cleanly at (1.0, 1.25) on the bowl
            x = -1.2 + 2.2 * t
            y = -0.8 + 2.05 * t + 0.35 * math.sin(math.pi * t)
            return x, y

        hiker = always_redraw(
            lambda: Dot3D(
                point=axes.c2p(*path_xy(t_tracker.get_value()), paraboloid_z(*path_xy(t_tracker.get_value()))),
                radius=0.11,
                color=IMPORTANT_YELLOW,
            )
        )

        elapsed = 0.0
        self.play(Create(axes), FadeIn(surface), hud_surface.animate.set_opacity(1), run_time=2.4)
        elapsed += 2.4

        self.add(hiker)
        self.begin_ambient_camera_rotation(rate=0.09)
        self.play(t_tracker.animate.set_value(1.0), run_time=5.2)
        elapsed += 5.2
        fit_wait(self, b2, elapsed)

        # ------------------------------------------------------------------
        # Cue s1_c3: Steepest ascent question + candidate arrows vs gradient
        # ------------------------------------------------------------------
        b3 = cue_budget(timings, "s1_c3", 14.5)
        self.stop_ambient_camera_rotation()

        px, py = path_xy(1.0)
        pz = paraboloid_z(px, py)
        p_3d = axes.c2p(px, py, pz)

        # Candidate directions tangent-projected along the surface
        def surface_step_end(dx: float, dy: float, scale: float = 0.72):
            nx = px + dx * scale
            ny = py + dy * scale
            nz = paraboloid_z(nx, ny)
            return axes.c2p(nx, ny, nz)

        # Steepest ascent direction is proportional to (2*px, 2*py)
        grad_norm = math.hypot(2 * px, 2 * py)
        ux, uy = (2 * px) / grad_norm, (2 * py) / grad_norm

        decoy_dirs = [
            (1.0, 0.0),      # Pure +x
            (0.0, 1.0),      # Pure +y
            (-uy, ux),       # Contour tangent (flat)
        ]
        decoy_arrows = VGroup(
            *[
                Arrow3D(
                    start=p_3d,
                    end=surface_step_end(dx, dy, 0.78),
                    thickness=0.025,
                    height=0.18,
                    base_radius=0.06,
                    color=MUTED_TEXT,
                )
                for dx, dy in decoy_dirs
            ]
        )
        steepest_arrow = Arrow3D(
            start=p_3d,
            end=surface_step_end(ux, uy, 0.92),
            thickness=0.04,
            height=0.22,
            base_radius=0.08,
            color=GRADIENT_ORANGE,
        )

        q_card = make_card(width=6.2, height=1.35, fill_opacity=0.88)
        q_text = Text(
            "Which direction climbs\nupward as quickly as possible?",
            font_size=24,
            color=IMPORTANT_YELLOW,
        )
        q_group = VGroup(q_card, q_text)
        q_text.move_to(q_card.get_center())
        q_group.to_corner(UP + RIGHT, buff=0.35)
        q_group.set_opacity(0)
        self.add_fixed_in_frame_mobjects(q_group)

        ans_card = make_card(width=5.4, height=1.1, fill_opacity=0.90)
        ans_card.set_stroke(GRADIENT_ORANGE, width=2.2)
        ans_tex = VGroup(
            Text("Steepest Ascent =", font_size=22, color=EQUATION_WHITE),
            MathTex(r"\nabla f(x, y)", font_size=34, color=GRADIENT_ORANGE),
        ).arrange(RIGHT, buff=0.25)
        ans_group = VGroup(ans_card, ans_tex)
        ans_tex.move_to(ans_card.get_center())
        ans_group.to_corner(DOWN + RIGHT, buff=0.4)
        ans_group.set_opacity(0)
        self.add_fixed_in_frame_mobjects(ans_group)

        elapsed = 0.0
        self.play(q_group.animate.set_opacity(1), FadeIn(decoy_arrows), run_time=2.2)
        elapsed += 2.2
        self.move_camera(phi=58 * DEGREES, theta=-30 * DEGREES, run_time=2.8)
        elapsed += 2.8
        self.play(
            decoy_arrows.animate.set_opacity(0.35),
            FadeIn(steepest_arrow),
            ans_group.animate.set_opacity(1),
            run_time=2.2,
        )
        elapsed += 2.2
        fit_wait(self, b3 - 1.0, elapsed)
        self.play(
            FadeOut(axes),
            FadeOut(surface),
            FadeOut(hiker),
            FadeOut(decoy_arrows),
            FadeOut(steepest_arrow),
            hud_surface.animate.set_opacity(0),
            q_group.animate.set_opacity(0),
            ans_group.animate.set_opacity(0),
            run_time=1.0,
        )
