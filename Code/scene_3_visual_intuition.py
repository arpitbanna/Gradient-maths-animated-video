"""
Scene 3 — Visual Intuition (Target: 1:15 - 2:10)
The centerpiece 3D visualization:
- z = x^2 + y^2 paraboloid over colored 3D axes (X=Red, Y=Green, Z=Blue)
- Point P = (1, 2) in the XY-plane linked vertically to P_3 = (1, 2, 5) on the surface
- Bright orange gradient arrow from (1, 2)
- Concentric cyan contour circles x^2 + y^2 = c
- Smooth camera rotation revealing perpendicularity (90-deg angle) at P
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
    Polygon,
    RIGHT,
    Text,
    ThreeDScene,
    UP,
    VGroup,
)

from config import (
    BG_COLOR,
    CONTOUR_CYAN,
    CONTOUR_LEVELS,
    EQUATION_WHITE,
    GRADIENT_ORANGE,
    IMPORTANT_YELLOW,
    TANGENT_PINK,
    X_AXIS_RED,
    Y_AXIS_GREEN,
    Z_AXIS_BLUE,
    cue_budget,
    fit_wait,
    load_timings,
    make_3d_contour_circle,
    make_card,
    make_colored_3d_axes,
    make_paraboloid_surface,
)


class Scene3VisualIntuition(ThreeDScene):
    def construct(self) -> None:
        self.camera.background_color = BG_COLOR
        timings = load_timings()

        # ------------------------------------------------------------------
        # Cue s3_c1: 3D axes + z = x^2 + y^2 bowl surface
        # ------------------------------------------------------------------
        b1 = cue_budget(timings, "s3_c1", 13.5)
        self.set_camera_orientation(phi=64 * DEGREES, theta=-46 * DEGREES, zoom=0.80)

        # Axes range accommodates P=(1,2) and exact gradient tip (1+2, 2+4) = (3,6)
        axes = make_colored_3d_axes(
            x_range=(-4.0, 4.5, 1),
            y_range=(-4.0, 6.8, 1),
            z_range=(0, 12, 2),
            x_length=5.95,
            y_length=7.56,
            z_length=4.2,
        )
        axes.shift(DOWN * 0.15)

        surface = make_paraboloid_surface(
            axes, u_range=(-2.5, 2.5), v_range=(-2.5, 2.5), resolution=(28, 28), fill_opacity=0.68
        )

        x_lbl = MathTex("x", font_size=26, color=X_AXIS_RED).move_to(axes.c2p(4.7, 0, 0))
        y_lbl = MathTex("y", font_size=26, color=Y_AXIS_GREEN).move_to(axes.c2p(0, 7.0, 0))
        z_lbl = MathTex("z", font_size=26, color=Z_AXIS_BLUE).move_to(axes.c2p(0, 0, 12.5))
        self.add_fixed_orientation_mobjects(x_lbl, y_lbl, z_lbl)

        hud_title = VGroup(
            make_card(width=5.4, height=1.05, fill_opacity=0.86),
            VGroup(
                Text("Visual Intuition", font_size=22, weight="BOLD", color=CONTOUR_CYAN),
                MathTex(r"z = f(x, y) = x^2 + y^2", font_size=28, color=EQUATION_WHITE),
            ).arrange(DOWN, buff=0.1),
        )
        hud_title[1].move_to(hud_title[0].get_center())
        hud_title.to_corner(UP + LEFT, buff=0.32)
        hud_title.set_opacity(0)
        self.add_fixed_in_frame_mobjects(hud_title)

        elapsed = 0.0
        self.play(
            Create(axes),
            FadeIn(surface),
            hud_title.animate.set_opacity(1),
            run_time=2.5,
        )
        elapsed += 2.5
        self.move_camera(phi=62 * DEGREES, theta=-22 * DEGREES, run_time=4.5)
        elapsed += 4.5
        fit_wait(self, b1, elapsed)

        # ------------------------------------------------------------------
        # Cue s3_c2: Point P=(1,2), surface point P_3=(1,2,5), gradient arrow
        # ------------------------------------------------------------------
        b2 = cue_budget(timings, "s3_c2", 14.0)
        p_xy = axes.c2p(1, 2, 0.03)
        p_surf = axes.c2p(1, 2, 5.0)
        grad_end_xy = axes.c2p(3, 6, 0.03)

        dot_xy = Dot3D(point=p_xy, radius=0.09, color=IMPORTANT_YELLOW)
        dot_surf = Dot3D(point=p_surf, radius=0.11, color=IMPORTANT_YELLOW)
        drop_line = DashedLine(p_xy, p_surf, color=IMPORTANT_YELLOW, stroke_width=2.6, dash_length=0.14)

        grad_arrow = Arrow3D(
            start=p_xy,
            end=grad_end_xy,
            thickness=0.04,
            height=0.26,
            base_radius=0.09,
            color=GRADIENT_ORANGE,
        )

        p_xy_lbl = MathTex(r"P(1, 2)", font_size=24, color=IMPORTANT_YELLOW).move_to(axes.c2p(1.5, 1.35, 0.25))
        p_surf_lbl = MathTex(r"P_3(1, 2, 5)", font_size=26, color=IMPORTANT_YELLOW).move_to(axes.c2p(1.3, 2.3, 5.9))
        grad_lbl = MathTex(r"\nabla f(1, 2)", font_size=26, color=GRADIENT_ORANGE).move_to(axes.c2p(3.2, 5.5, 0.45))

        hud_pt = VGroup(
            make_card(width=4.6, height=1.3, fill_opacity=0.88),
            VGroup(
                MathTex(r"P = (1, 2) \;\longrightarrow\; P_3 = (1, 2, 5)", font_size=24, color=IMPORTANT_YELLOW),
                MathTex(r"\nabla f(1, 2) = (2, 4)", font_size=26, color=GRADIENT_ORANGE),
            ).arrange(DOWN, buff=0.15),
        )
        hud_pt[1].move_to(hud_pt[0].get_center())
        hud_pt.to_corner(UP + RIGHT, buff=0.32)
        hud_pt.set_opacity(0)
        self.add_fixed_in_frame_mobjects(hud_pt)

        elapsed = 0.0
        self.play(FadeIn(dot_xy), hud_pt.animate.set_opacity(1), run_time=1.3)
        elapsed += 1.3
        self.add_fixed_orientation_mobjects(p_xy_lbl)
        self.play(Create(drop_line), FadeIn(dot_surf), run_time=1.8)
        elapsed += 1.8
        self.add_fixed_orientation_mobjects(p_surf_lbl)
        self.play(FadeIn(grad_arrow), run_time=1.6)
        elapsed += 1.6
        self.add_fixed_orientation_mobjects(grad_lbl)
        self.move_camera(phi=56 * DEGREES, theta=-50 * DEGREES, run_time=3.5)
        elapsed += 3.5
        fit_wait(self, b2, elapsed)

        # ------------------------------------------------------------------
        # Cue s3_c3: Contour circles x^2 + y^2 = c underneath surface
        # ------------------------------------------------------------------
        b3 = cue_budget(timings, "s3_c3", 13.5)
        contours = VGroup(
            *[make_3d_contour_circle(axes, c, z_level=0.02, color=CONTOUR_CYAN) for c in CONTOUR_LEVELS]
        )
        contour_through_p = make_3d_contour_circle(axes, 5, z_level=0.03, color=IMPORTANT_YELLOW)
        contour_through_p.set_stroke(width=3.2)

        hud_contour = VGroup(
            make_card(width=4.6, height=1.05, fill_opacity=0.88),
            VGroup(
                Text("Contour Circles", font_size=21, weight="BOLD", color=CONTOUR_CYAN),
                MathTex(r"x^2 + y^2 = c \quad (c=1,4,5,9,16)", font_size=22, color=EQUATION_WHITE),
            ).arrange(DOWN, buff=0.1),
        )
        hud_contour[1].move_to(hud_contour[0].get_center())
        hud_contour.to_corner(DOWN + LEFT, buff=0.32)
        hud_contour.set_opacity(0)
        self.add_fixed_in_frame_mobjects(hud_contour)

        elapsed = 0.0
        self.play(
            Create(contours),
            Create(contour_through_p),
            hud_contour.animate.set_opacity(1),
            surface.animate.set_opacity(0.45),
            run_time=3.0,
        )
        elapsed += 3.0
        fit_wait(self, b3, elapsed)

        # ------------------------------------------------------------------
        # Cue s3_c4: Perpendicularity (90-degree angle) at P=(1, 2)
        # ------------------------------------------------------------------
        b4 = cue_budget(timings, "s3_c4", 14.0)
        # Tangent along circle at (1, 2) has direction (-2, 1)
        t_start = axes.c2p(1 - 1.1 * (-2) / math.sqrt(5), 2 - 1.1 * (1) / math.sqrt(5), 0.03)
        t_end = axes.c2p(1 + 1.1 * (-2) / math.sqrt(5), 2 + 1.1 * (1) / math.sqrt(5), 0.03)
        tangent_line = Line3D(start=t_start, end=t_end, thickness=0.025, color=TANGENT_PINK)

        # Right-angle square in data coords along u_grad=(1/sqrt(5), 2/sqrt(5)) & u_tan=(-2/sqrt(5), 1/sqrt(5))
        s = 0.42 / math.sqrt(5)
        p0 = (1.0, 2.0)
        p1 = (p0[0] + 1 * s, p0[1] + 2 * s)
        p2 = (p0[0] + 1 * s - 2 * s, p0[1] + 2 * s + 1 * s)
        p3 = (p0[0] - 2 * s, p0[1] + 1 * s)
        right_angle_box = Polygon(
            axes.c2p(*p0, 0.04),
            axes.c2p(*p1, 0.04),
            axes.c2p(*p2, 0.04),
            axes.c2p(*p3, 0.04),
            color=IMPORTANT_YELLOW,
            stroke_width=2.6,
            fill_color=IMPORTANT_YELLOW,
            fill_opacity=0.25,
        )

        hud_perp = VGroup(
            make_card(width=4.6, height=1.1, fill_opacity=0.90),
            VGroup(
                Text("90° Perpendicular!", font_size=22, weight="BOLD", color=IMPORTANT_YELLOW),
                MathTex(r"\nabla f(1,2) \perp \text{contour } (x^2+y^2=5)", font_size=22, color=EQUATION_WHITE),
            ).arrange(DOWN, buff=0.1),
        )
        hud_perp[1].move_to(hud_perp[0].get_center())
        hud_perp.to_corner(DOWN + RIGHT, buff=0.32)
        hud_perp.set_opacity(0)
        self.add_fixed_in_frame_mobjects(hud_perp)

        elapsed = 0.0
        # Tilt camera upward toward a steep overhead view to reveal the 90-degree angle cleanly
        self.move_camera(phi=26 * DEGREES, theta=-68 * DEGREES, zoom=0.78, run_time=3.2)
        elapsed += 3.2
        self.play(
            FadeIn(tangent_line),
            Create(right_angle_box),
            hud_perp.animate.set_opacity(1),
            run_time=2.0,
        )
        elapsed += 2.0
        fit_wait(self, b4 - 0.9, elapsed)
        self.play(
            *[FadeOut(m) for m in [
                axes, surface, dot_xy, dot_surf, drop_line, grad_arrow,
                contours, contour_through_p, tangent_line, right_angle_box,
                x_lbl, y_lbl, z_lbl, p_xy_lbl, p_surf_lbl, grad_lbl,
            ]],
            hud_title.animate.set_opacity(0),
            hud_pt.animate.set_opacity(0),
            hud_contour.animate.set_opacity(0),
            hud_perp.animate.set_opacity(0),
            run_time=0.9,
        )
