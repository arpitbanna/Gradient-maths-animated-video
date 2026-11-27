"""
Shared configuration, colour palette, student metadata placeholders,
audio timing loader, and reusable visual helpers for the M3 Gradient Animation.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from manim import (
    BLUE,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Axes,
    DashedLine,
    Dot,
    Dot3D,
    Line,
    MathTex,
    RoundedRectangle,
    Surface,
    Text,
    ThreeDAxes,
    VGroup,
    WHITE,
)

# ---------------------------------------------------------------------------
# Project paths
# ---------------------------------------------------------------------------
CODE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CODE_DIR.parent
ASSETS_DIR = PROJECT_ROOT / "Assets"
AUDIO_DIR = ASSETS_DIR / "Audio"
TIMINGS_FILE = AUDIO_DIR / "timings.json"

# ---------------------------------------------------------------------------
# Student & Assessment Metadata (Editable Placeholders)
# ---------------------------------------------------------------------------
VIDEO_TITLE = "Understanding the Gradient"
VIDEO_SUBTITLE = "The Mathematics of Steepest Ascent"
TOPIC_NAME = "Gradient"
SUBJECT_NAME = "Linear Algebra and Calculus (M3)"
STUDENT_NAME = "ARPIT SINGH PAWAR"
STUDENT_ID = "E25B070505"
ANIMATION_ENGINE = "Manim Community Edition"
AI_TOOLS_NOTE = "AI Tools Used: Antigravity AI (script/code/storyboard), edge-tts (voiceover)"

# ---------------------------------------------------------------------------
# Official Colour Palette (Section 4 specification)
# ---------------------------------------------------------------------------
BG_COLOR = "#0B1021"           # Deep navy / almost black
PANEL_BG = "#121A33"           # Subtle card fill
PANEL_BORDER = "#2B3D6B"       # Subtle card border
SURFACE_LOW = "#1B4F72"        # Deep ocean blue
SURFACE_HIGH = "#1ABC9C"       # Bright teal
GRADIENT_ORANGE = "#FF8C00"    # Bright orange for gradient vector
UNIT_GOLD = "#FFD166"          # Yellow / gold for unit vector & key values
IMPORTANT_YELLOW = "#F4D03F"   # Yellow for important numerical values
X_AXIS_RED = "#FF4D4D"         # Red for X-axis
Y_AXIS_GREEN = "#2ECC71"       # Green for Y-axis
Z_AXIS_BLUE = "#3498DB"        # Blue for Z-axis
CONTOUR_CYAN = "#7FDBFF"       # Light cyan for contour lines
EQUATION_WHITE = "#FFFFFF"     # White for equations
MUTED_TEXT = "#B8C4E0"         # Soft slate-white for secondary captions
TANGENT_PINK = "#FF6B9D"       # Distinct accent for tangent vector comparison

# ---------------------------------------------------------------------------
# Mathematical Constants for f(x, y) = x^2 + y^2
# ---------------------------------------------------------------------------
POINT_2D = (1.0, 2.0)
POINT_3D = (1.0, 2.0, 5.0)
GRAD_AT_P = (2.0, 4.0)
GRAD_MAGNITUDE = 2.0 * math.sqrt(5.0)
UNIT_GRAD = (1.0 / math.sqrt(5.0), 2.0 / math.sqrt(5.0))
CONTOUR_LEVELS = [1, 4, 9, 16]


def paraboloid_z(x: float, y: float) -> float:
    """Evaluate f(x, y) = x^2 + y^2."""
    return x * x + y * y


def load_timings() -> dict[str, dict[str, float]]:
    """
    Load cue durations from Assets/Audio/timings.json if generated.
    Falls back to sensible default durations when previewing scenes standalone.
    """
    defaults: dict[str, float] = {
        "s1_c1": 7.5, "s1_c2": 13.0, "s1_c3": 14.5,
        "s2_c1": 11.0, "s2_c2": 14.5, "s2_c3": 14.5,
        "s3_c1": 13.5, "s3_c2": 14.0, "s3_c3": 13.5, "s3_c4": 14.0,
        "s4_c1": 11.0, "s4_c2": 12.0, "s4_c3": 11.0, "s4_c4": 11.0,
        "s4_c5": 15.0, "s4_c6": 12.0, "s4_c7": 13.0,
        "s5_c1": 13.0, "s5_c2": 15.0, "s5_c3": 13.5, "s5_c4": 13.5,
        "s6_c1": 18.0, "s6_c2": 12.0,
    }
    if TIMINGS_FILE.exists():
        data = json.loads(TIMINGS_FILE.read_text(encoding="utf-8"))
        cues = data.get("cues", {})
        return {
            cue_id: {
                "duration": float(info["duration"]),
                "padded": float(info["padded_duration"]),
            }
            for cue_id, info in cues.items()
        }
    return {k: {"duration": v, "padded": v} for k, v in defaults.items()}


def cue_budget(timings: dict[str, dict[str, float]], cue_id: str, fallback: float = 10.0) -> float:
    """Return total seconds allocated to a narration cue."""
    entry = timings.get(cue_id)
    if entry is None:
        return fallback
    return entry["padded"]


def fit_wait(scene, total_budget: float, elapsed: float) -> None:
    """Wait the exact remaining time in a cue budget so video stays locked to audio."""
    remaining = total_budget - elapsed
    if remaining > 0.05:
        scene.wait(remaining)


def make_header(title_text: str, badge_text: str = "") -> VGroup:
    """Create a clean, non-overlapping top header bar for 2D scenes."""
    title = Text(title_text, font_size=30, weight="BOLD", color=EQUATION_WHITE)
    title.to_corner(UP + LEFT, buff=0.45)
    group = VGroup(title)
    if badge_text:
        badge = Text(badge_text, font_size=20, color=CONTOUR_CYAN)
        badge.to_corner(UP + RIGHT, buff=0.45)
        group.add(badge)
    underline = Line(
        start=LEFT * 6.5,
        end=RIGHT * 6.5,
        stroke_width=1.5,
        stroke_opacity=0.4,
        color=PANEL_BORDER,
    ).next_to(title, DOWN, buff=0.16, aligned_edge=LEFT)
    group.add(underline)
    return group


def make_card(width: float, height: float, fill_opacity: float = 0.82) -> RoundedRectangle:
    """Create a dark translucent card panel for clean equation grouping."""
    return RoundedRectangle(
        corner_radius=0.18,
        width=width,
        height=height,
        fill_color=PANEL_BG,
        fill_opacity=fill_opacity,
        stroke_color=PANEL_BORDER,
        stroke_width=1.8,
    )


def make_colored_3d_axes(
    x_range=(-3.5, 3.5, 1),
    y_range=(-3.5, 3.5, 1),
    z_range=(0, 12, 2),
    x_length=6.4,
    y_length=6.4,
    z_length=4.4,
) -> ThreeDAxes:
    """Create a 3D coordinate system with X=Red, Y=Green, Z=Blue."""
    axes = ThreeDAxes(
        x_range=x_range,
        y_range=y_range,
        z_range=z_range,
        x_length=x_length,
        y_length=y_length,
        z_length=z_length,
        axis_config={"include_tip": True, "tip_length": 0.2, "stroke_width": 2.4},
    )
    axes.x_axis.set_color(X_AXIS_RED)
    axes.y_axis.set_color(Y_AXIS_GREEN)
    axes.z_axis.set_color(Z_AXIS_BLUE)
    return axes


def make_paraboloid_surface(
    axes: ThreeDAxes,
    u_range=(-2.8, 2.8),
    v_range=(-2.8, 2.8),
    resolution=(28, 28),
    fill_opacity: float = 0.72,
) -> Surface:
    """Create the z = x^2 + y^2 bowl surface with a blue-to-teal gradient."""
    surface = Surface(
        lambda u, v: axes.c2p(u, v, paraboloid_z(u, v)),
        u_range=u_range,
        v_range=v_range,
        resolution=resolution,
        should_make_jagged=False,
    )
    surface.set_style(
        fill_opacity=fill_opacity,
        stroke_color=CONTOUR_CYAN,
        stroke_width=0.6,
        stroke_opacity=0.35,
    )
    surface.set_fill_by_value(
        axes=axes,
        colorscale=[(SURFACE_LOW, 0.0), (SURFACE_HIGH, 10.0)],
        axis=2,
    )
    return surface


def make_colored_2d_axes(
    x_range=(-3.2, 4.2, 1),
    y_range=(-2.5, 6.8, 1),
    x_length=6.0,
    y_length=5.6,
) -> Axes:
    """Create a clean 2D XY coordinate plane with X=Red, Y=Green."""
    axes = Axes(
        x_range=x_range,
        y_range=y_range,
        x_length=x_length,
        y_length=y_length,
        axis_config={
            "include_tip": True,
            "tip_length": 0.18,
            "include_numbers": True,
            "font_size": 18,
            "stroke_width": 2.2,
        },
    )
    axes.x_axis.set_color(X_AXIS_RED)
    axes.y_axis.set_color(Y_AXIS_GREEN)
    return axes


def make_3d_contour_circle(axes: ThreeDAxes, c: float, z_level: float = 0.02, color: str = CONTOUR_CYAN):
    """Create a circular contour curve x^2 + y^2 = c on a specified z plane in 3D axes."""
    radius = math.sqrt(c)
    return axes.plot_parametric_curve(
        lambda t: [radius * math.cos(t), radius * math.sin(t), z_level],
        t_range=[0, 2 * math.pi, 0.06],
        color=color,
        stroke_width=2.2,
    )


def make_2d_contour_circle(axes: Axes, c: float, color: str = CONTOUR_CYAN, stroke_width: float = 2.0):
    """Create a circular contour curve x^2 + y^2 = c in 2D axes."""
    radius = math.sqrt(c)
    curve = axes.plot_parametric_curve(
        lambda t: [radius * math.cos(t), radius * math.sin(t), 0.0],
        t_range=[0, 2 * math.pi, 0.05],
        color=color,
        stroke_width=stroke_width,
    )
    curve.set_fill(opacity=0.0)
    return curve
