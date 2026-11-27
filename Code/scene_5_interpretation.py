"""
Scene 5 — Interpretation (Target: 3:35 - 4:30)
Connects algebra back to 3D geometry on z = x^2 + y^2 at P_3 = (1, 2, 5):
  1. Direction: D_u f = grad f . u = ||grad f|| cos(theta), maximized at u_max
  2. Magnitude: ||grad f(1, 2)|| = 2*sqrt(5) gives maximum rate of increase
  3. Perpendicularity: nonzero gradient is perpendicular to contours x^2 + y^2 = c (c=1,4,9,16)
"""

from __future__ import annotations

import math
from manim import (
    Arrow3D,
    Create,
    DEGREES,
    DashedLine,
    Dot3D,
    DOWN,
    FadeIn,
    FadeOut,
    LEFT,
    Line3D,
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
    CONTOUR_LEVELS,
    EQUATION_WHITE,
    GRADIENT_ORANGE,
    IMPORTANT_YELLOW,
    MUTED_TEXT,
    TANGENT_PINK,
    UNIT_GOLD,
    cue_budget,
    fit_wait,
    load_timings,
    make_3d_contour_circle,
    make_card,
    make_colored_3d_axes,
    make_paraboloid_surface,
)


class Scene5Interpretation(ThreeDScene):
    def construct(self) -> None:
        self.camera.background_color = BG_COLOR
        timings = load_timings()

        # ------------------------------------------------------------------
        # Cue s5_c1: Return to 3D surface, P_3=(1,2,5), (2,4), and u_max
        # ------------------------------------------------------------------
        b1 = cue_budget(timings, "s5_c1", 13.0)
        self.set_camera_orientation(phi=58 * DEGREES, theta=-52 * DEGREES, zoom=0.78)

        axes = make_colored_3d_axes(
            x_range=(-4.2, 4.5, 1),
            y_range=(-4.2, 6.8, 1),
            z_range=(0, 12, 2),
            x_length=5.65,
            y_length=7.15,
            z_length=4.0,
        )
        # Shift 3D model slightly left so right-hand HUD cards never obscure the point
        axes.shift(LEFT * 1.5 + DOWN * 0.35)

        surface = make_paraboloid_surface(
            axes, u_range=(-2.5, 2.5), v_range=(-2.5, 2.5), resolution=(26, 26), fill_opacity=0.52
        )
        contours = VGroup(
            *[make_3d_contour_circle(axes, c, z_level=0.02, color=CONTOUR_CYAN) for c in CONTOUR_LEVELS]
        )
        contour_p = make_3d_contour_circle(axes, 5, z_level=0.03, color=IMPORTANT_YELLOW)

        p_xy = axes.c2p(1, 2, 0.04)
        p_surf = axes.c2p(1, 2, 5.0)
        drop_line = DashedLine(p_xy, p_surf, color=IMPORTANT_YELLOW, stroke_width=2.5)
        dot_xy = Dot3D(point=p_xy, radius=0.09, color=IMPORTANT_YELLOW)
        dot_surf = Dot3D(point=p_surf, radius=0.11, color=IMPORTANT_YELLOW)

        grad_arrow = Arrow3D(
            start=p_xy,
            end=axes.c2p(3, 6, 0.04),
            thickness=0.038,
            height=0.25,
            base_radius=0.085,
            color=GRADIENT_ORANGE,
        )
        unit_arrow = Arrow3D(
            start=p_xy,
            end=axes.c2p(1 + 1 / math.sqrt(5), 2 + 2 / math.sqrt(5), 0.06),
            thickness=0.045,
            height=0.20,
            base_radius=0.075,
            color=UNIT_GOLD,
        )

        p3_lbl = MathTex(r"P_3(1,2,5)", font_size=24, color=IMPORTANT_YELLOW).move_to(axes.c2p(1.2, 2.2, 5.8))

        hud_header = VGroup(
            make_card(width=5.4, height=0.85, fill_opacity=0.88),
            Text("Geometric Meaning at P = (1, 2)", font_size=22, weight="BOLD", color=CONTOUR_CYAN),
        )
        hud_header[1].move_to(hud_header[0].get_center())
        hud_header.to_corner(UP + RIGHT, buff=0.35)
        hud_header.set_opacity(0)
        self.add_fixed_in_frame_mobjects(hud_header)

        elapsed = 0.0
        self.play(
            Create(axes),
            FadeIn(surface),
            Create(contours),
            Create(contour_p),
            hud_header.animate.set_opacity(1),
            run_time=2.4,
        )
        elapsed += 2.4
        self.play(
            FadeIn(dot_xy, dot_surf, grad_arrow, unit_arrow),
            Create(drop_line),
            run_time=2.0,
        )
        elapsed += 2.0
        self.add_fixed_orientation_mobjects(p3_lbl)
        fit_wait(self, b1, elapsed)

        # ------------------------------------------------------------------
        # Cue s5_c2: Idea 1 — Direction & D_u f = grad f . u = ||grad f|| cos(theta)
        # ------------------------------------------------------------------
        b2 = cue_budget(timings, "s5_c2", 15.0)
        grad_angle = math.atan2(2.0, 1.0)
        theta_offset = ValueTracker(math.pi * 0.72)

        probe_arrow = always_redraw(
            lambda: Arrow3D(
                start=axes.c2p(1, 2, 0.05),
                end=axes.c2p(
                    1 + 1.2 * math.cos(grad_angle + theta_offset.get_value()),
                    2 + 1.2 * math.sin(grad_angle + theta_offset.get_value()),
                    0.05,
                ),
                thickness=0.032,
                height=0.2,
                base_radius=0.07,
                color=EQUATION_WHITE,
            )
        )

        card1 = make_card(width=5.4, height=1.75, fill_opacity=0.90)
        card1_txt = VGroup(
            Text("1. Direction of Steepest Increase", font_size=20, weight="BOLD", color=GRADIENT_ORANGE),
            MathTex(r"D_{\mathbf{u}}f = \nabla f \cdot \mathbf{u} = \|\nabla f\|\cos\theta", font_size=24, color=EQUATION_WHITE),
            Text("Maximum occurs when θ = 0° (along u_max)", font_size=17, color=UNIT_GOLD),
        ).arrange(DOWN, buff=0.14)
        card1_grp = VGroup(card1, card1_txt)
        card1_txt.move_to(card1.get_center())
        card1_grp.next_to(hud_header, DOWN, buff=0.22)
        card1_grp.set_opacity(0)
        self.add_fixed_in_frame_mobjects(card1_grp)

        elapsed = 0.0
        self.add(probe_arrow)
        self.play(card1_grp.animate.set_opacity(1), run_time=1.2)
        elapsed += 1.2
        self.play(theta_offset.animate.set_value(0.0), run_time=3.8)
        elapsed += 3.8
        fit_wait(self, b2, elapsed)

        # ------------------------------------------------------------------
        # Cue s5_c3: Idea 2 — Magnitude ||grad f(1,2)|| = 2*sqrt(5)
        # ------------------------------------------------------------------
        b3 = cue_budget(timings, "s5_c3", 13.5)
        self.remove(probe_arrow)

        card2 = make_card(width=5.4, height=1.55, fill_opacity=0.90)
        card2_txt = VGroup(
            Text("2. Magnitude = Maximum Slope", font_size=20, weight="BOLD", color=IMPORTANT_YELLOW),
            MathTex(r"\max_{\|\mathbf{u}\|=1} D_{\mathbf{u}}f = \|\nabla f(1,2)\| = 2\sqrt{5} \approx 4.47", font_size=22, color=EQUATION_WHITE),
            Text("Max height gain per unit horizontal step", font_size=17, color=MUTED_TEXT),
        ).arrange(DOWN, buff=0.12)
        card2_grp = VGroup(card2, card2_txt)
        card2_txt.move_to(card2.get_center())
        card2_grp.next_to(card1_grp, DOWN, buff=0.20)
        card2_grp.set_opacity(0)
        self.add_fixed_in_frame_mobjects(card2_grp)

        elapsed = 0.0
        self.play(card2_grp.animate.set_opacity(1), run_time=1.4)
        elapsed += 1.4
        self.move_camera(phi=44 * DEGREES, theta=-62 * DEGREES, run_time=3.2)
        elapsed += 3.2
        fit_wait(self, b3, elapsed)

        # ------------------------------------------------------------------
        # Cue s5_c4: Idea 3 — Perpendicularity to contours c = 1, 4, 9, 16
        # ------------------------------------------------------------------
        b4 = cue_budget(timings, "s5_c4", 13.5)
        tan_start = axes.c2p(1 - 1.2 * (-2) / math.sqrt(5), 2 - 1.2 * 1 / math.sqrt(5), 0.04)
        tan_end = axes.c2p(1 + 1.2 * (-2) / math.sqrt(5), 2 + 1.2 * 1 / math.sqrt(5), 0.04)
        tangent_seg = Line3D(tan_start, tan_end, thickness=0.028, color=TANGENT_PINK)

        card3 = make_card(width=5.4, height=1.65, fill_opacity=0.90)
        card3_txt = VGroup(
            Text("3. Perpendicular to Contours", font_size=20, weight="BOLD", color=CONTOUR_CYAN),
            MathTex(r"(2, 4) \cdot (-2, 1) = -4 + 4 = 0", font_size=23, color=EQUATION_WHITE),
            Text("Nonzero ∇f ⊥ contour  (c = 1, 4, 9, 16)", font_size=17, color=CONTOUR_CYAN),
        ).arrange(DOWN, buff=0.12)
        card3_grp = VGroup(card3, card3_txt)
        card3_txt.move_to(card3.get_center())
        card3_grp.next_to(card2_grp, DOWN, buff=0.20)
        card3_grp.set_opacity(0)
        self.add_fixed_in_frame_mobjects(card3_grp)

        elapsed = 0.0
        self.play(FadeIn(tangent_seg), card3_grp.animate.set_opacity(1), run_time=1.8)
        elapsed += 1.8
        self.move_camera(phi=25 * DEGREES, theta=-70 * DEGREES, run_time=3.2)
        elapsed += 3.2
        fit_wait(self, b4 - 0.9, elapsed)
        self.play(
            *[FadeOut(m) for m in [
                axes, surface, contours, contour_p, drop_line, dot_xy, dot_surf,
                grad_arrow, unit_arrow, p3_lbl, tangent_seg,
            ]],
            hud_header.animate.set_opacity(0),
            card1_grp.animate.set_opacity(0),
            card2_grp.animate.set_opacity(0),
            card3_grp.animate.set_opacity(0),
            run_time=0.9,
        )
