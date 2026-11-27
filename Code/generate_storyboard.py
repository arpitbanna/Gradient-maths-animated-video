"""
Generates the official 6-scene Storyboard PDF (Storyboard/M3_Gradient_Storyboard.pdf)
matching all Section 7 requirements using ReportLab.
"""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from config import PROJECT_ROOT, STUDENT_ID, STUDENT_NAME, VIDEO_SUBTITLE, VIDEO_TITLE

SCENES = [
    {
        "number": "Scene 1",
        "title": "Hook / Context",
        "duration": "0:00 - 0:35 (~35s)",
        "purpose": "Motivate the gradient geometrically as the steepest-climb direction on a 3D surface.",
        "visual": (
            "Opens on a deep-navy title card displaying 'UNDERSTANDING THE GRADIENT', "
            "subtitle 'The Mathematics of Steepest Ascent', topic, and student info. "
            "Transitions to a 3D paraboloid bowl z = x^2 + y^2 rendered with a blue-to-teal gradient "
            "over RGB axes (X=Red, Y=Green, Z=Blue). A yellow point slides across the surface and pauses "
            "with candidate directional arrows fanning outward, highlighting the steepest uphill path."
        ),
        "math": "Surface z = f(x, y) = x^2 + y^2; intuitive comparison of ascent rates in multiple directions.",
        "narration": (
            "Introduces the video title, invites the viewer to imagine standing on the bowl-shaped surface "
            "z = x^2 + y^2, poses the steepest-ascent question, and introduces the gradient as calculus's answer."
        ),
        "transitions": "Title fade-out -> smooth 3D axes & surface Draw/Create -> ambient camera orbit -> cross-fade.",
    },
    {
        "number": "Scene 2",
        "title": "Concept Introduction",
        "duration": "0:35 - 1:15 (~40s)",
        "purpose": "Define the gradient vector from partial derivatives for a two-variable differentiable function.",
        "visual": (
            "Clean 2D coordinate plane with X (red) and Y (green) direction arrows. "
            "Introduces f(x, y) at top, reveals partial derivative df/dx along the X direction, "
            "reveals partial derivative df/dy along the Y direction, and combines them into the "
            "column vector grad f(x, y) = [df/dx, df/dy]^T (and inline (df/dx, df/dy))."
        ),
        "math": "grad f(x, y) = [df/dx, df/dy]^T = (df/dx, df/dy); physical meaning of holding one variable constant.",
        "narration": (
            "Explains why two input variables require two partial derivatives, defines each partial derivative "
            "plainly, and shows how packing both slopes into one vector forms the gradient."
        ),
        "transitions": "Clean 2D axes FadeIn -> step-by-step TransformMatchingTex equation assembly -> SurroundingRectangle highlight.",
    },
    {
        "number": "Scene 3",
        "title": "Visual Intuition",
        "duration": "1:15 - 2:10 (~55s)",
        "purpose": "Build geometric intuition linking the 3D surface z = x^2 + y^2, point (1, 2, 5), gradient arrow, and contour circles.",
        "visual": (
            "Full 3D coordinate system (X=Red, Y=Green, Z=Blue) with smooth slow camera rotation around "
            "z = x^2 + y^2. Marks P = (1, 2) in the XY-plane, vertical dashed projection up to P_3 = (1, 2, 5) "
            "on the surface, and a bright orange gradient arrow from (1, 2). Light cyan contour circles "
            "x^2 + y^2 = c appear on the XY-plane with a 90-degree right-angle marker showing perpendicularity."
        ),
        "math": "z = x^2 + y^2; P = (1, 2); P_3 = (1, 2, 5); contours x^2 + y^2 = c (c = 1, 4, 5, 9, 16); right angle at P.",
        "narration": (
            "Guides the viewer around the paraboloid, connects (1, 2) to (1, 2, 5), points out the orange "
            "gradient arrow and cyan contour rings, and explains why perpendicularity yields fastest climb."
        ),
        "transitions": "Smooth 3D camera orbit (move_camera) -> vertical drop-line trace -> top-down tilt to highlight 90-deg angle.",
    },
    {
        "number": "Scene 4",
        "title": "Worked Example",
        "duration": "2:10 - 3:35 (~85s)",
        "purpose": "Derive the exact gradient, magnitude, and unit direction at P = (1, 2) while connecting algebra to the 2D graph.",
        "visual": (
            "Split-screen layout: left side shows a structured dark panel revealing Steps 1-6 one by one; "
            "right side displays a live XY-plane plotting P = (1, 2), horizontal dx = 2 and vertical dy = 4 "
            "component dashed guides, the bright orange gradient vector (2, 4), and the yellow unit vector u_max."
        ),
        "math": (
            "df/dx = 2x; df/dy = 2y; grad f(x,y) = [2x, 2y]^T; grad f(1,2) = [2, 4]^T; "
            "||grad f(1,2)|| = sqrt(2^2 + 4^2) = sqrt(20) = 2*sqrt(5); u_max = (1/sqrt(5), 2/sqrt(5))."
        ),
        "narration": (
            "Walks step-by-step through differentiating f(x,y) = x^2 + y^2, substituting (1, 2), "
            "visualizing the (2, 4) arrow components, computing magnitude 2*sqrt(5), and normalizing to u_max."
        ),
        "transitions": "Sequential Write/FadeIn of each algebraic step synchronized with vector & component brace animations.",
    },
    {
        "number": "Scene 5",
        "title": "Interpretation",
        "duration": "3:35 - 4:30 (~55s)",
        "purpose": "Unify direction, magnitude, and contour perpendicularity geometrically and algebraically.",
        "visual": (
            "Returns to the 3D surface showing P_3 = (1, 2, 5) above P = (1, 2), the orange gradient (2, 4), "
            "yellow unit vector u_max, and concentric cyan contours c = 1, 4, 9, 16 (plus c = 5 through P). "
            "Displays a rotating test unit vector u sweeping through angle theta to illustrate D_u f = grad f . u, "
            "and shows the tangent vector (-2, 1) orthogonal to (2, 4)."
        ),
        "math": (
            "D_u f = grad f . u = ||grad f|| cos(theta) <= ||grad f|| = 2*sqrt(5); "
            "x^2 + y^2 = c for c = 1, 4, 9, 16; (2, 4) . (-2, 1) = 0."
        ),
        "narration": (
            "Explains the three core takeaways at (1, 2): why u_max maximizes the directional derivative, "
            "what magnitude 2*sqrt(5) means physically, and why nonzero gradients are perpendicular to contours."
        ),
        "transitions": "3D surface & contour reveal -> HUD callout panels for Direction, Magnitude, and Perpendicularity.",
    },
    {
        "number": "Scene 6",
        "title": "Summary & Credits",
        "duration": "4:30 - 5:00 (~30s)",
        "purpose": "Reinforce the three key takeaways and present assessment credits, references, and AI disclosure.",
        "visual": (
            "Clean summary card titled 'THREE THINGS TO REMEMBER' listing the three takeaways alongside "
            "the general gradient formula grad f(x, y) = [df/dx, df/dy]^T. Transitions smoothly to the closing "
            "credits & AI disclosure frame ending with 'Thank You!'."
        ),
        "math": "grad f(x, y) = [df/dx, df/dy]^T; D_u f max = ||grad f||.",
        "narration": (
            "Recaps the three essential facts about the gradient, reminds viewers of the general formula, "
            "and thanks the audience."
        ),
        "transitions": "Staggered bullet reveal -> clean fade to structured Credits & AI Disclosure card -> Thank You! hold.",
    },
]


def build_storyboard_pdf(output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=1.6 * cm,
        rightMargin=1.6 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm,
        title=f"{VIDEO_TITLE} - Storyboard",
        author=STUDENT_NAME,
    )

    styles = getSampleStyleSheet()
    navy = colors.HexColor("#0B1021")
    accent_blue = colors.HexColor("#1B4F72")
    accent_teal = colors.HexColor("#148F77")
    soft_bg = colors.HexColor("#F4F7FB")
    border_col = colors.HexColor("#CBD5E1")

    title_style = ParagraphStyle(
        "SBTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=20,
        textColor=navy,
        spaceAfter=4,
        alignment=0,
    )
    subtitle_style = ParagraphStyle(
        "SBSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=12,
        textColor=accent_teal,
        spaceAfter=12,
    )
    scene_header_style = ParagraphStyle(
        "SceneHeader",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=13,
        textColor=colors.white,
        spaceAfter=0,
    )
    label_style = ParagraphStyle(
        "Label",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9.5,
        textColor=accent_blue,
        leading=13,
    )
    body_style = ParagraphStyle(
        "Body",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9.5,
        textColor=colors.HexColor("#1E293B"),
        leading=13,
    )

    story = []
    story.append(Paragraph(escape(f"{VIDEO_TITLE} — Six-Scene Storyboard"), title_style))
    story.append(Paragraph(escape(VIDEO_SUBTITLE), subtitle_style))

    meta_table = Table(
        [
            [Paragraph("<b>Subject</b>", label_style), Paragraph("Linear Algebra and Calculus (M3)", body_style),
             Paragraph("<b>Topic</b>", label_style), Paragraph("Gradient (f(x, y) = x^2 + y^2)", body_style)],
            [Paragraph("<b>Student Name</b>", label_style), Paragraph(escape(STUDENT_NAME), body_style),
             Paragraph("<b>Student ID</b>", label_style), Paragraph(escape(STUDENT_ID), body_style)],
            [Paragraph("<b>Format</b>", label_style), Paragraph("1920 x 1080 MP4 (16:9 Landscape)", body_style),
             Paragraph("<b>Target Length</b>", label_style), Paragraph("~5:00 minutes (6 scenes)", body_style)],
        ],
        colWidths=[2.8 * cm, 6.0 * cm, 2.8 * cm, 6.2 * cm],
    )
    meta_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), soft_bg),
                ("BOX", (0, 0), (-1, -1), 0.8, border_col),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, border_col),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    story.append(meta_table)
    story.append(Spacer(1, 14))

    for idx, sc in enumerate(SCENES):
        if idx in (2, 4):
            story.append(PageBreak())

        header_banner = Table(
            [[
                Paragraph(escape(f"{sc['number']}: {sc['title']}"), scene_header_style),
                Paragraph(escape(sc["duration"]), ParagraphStyle(
                    "Dur", parent=scene_header_style, alignment=2, fontSize=10.5
                )),
            ]],
            colWidths=[12.5 * cm, 5.3 * cm],
        )
        header_banner.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), navy),
                    ("TOPPADDING", (0, 0), (-1, -1), 7),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                    ("LEFTPADDING", (0, 0), (-1, -1), 9),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                ]
            )
        )
        story.append(header_banner)

        rows = [
            [Paragraph("Purpose", label_style), Paragraph(escape(sc["purpose"]), body_style)],
            [Paragraph("Visual Description", label_style), Paragraph(escape(sc["visual"]), body_style)],
            [Paragraph("Mathematical Content", label_style), Paragraph(escape(sc["math"]), body_style)],
            [Paragraph("Voice-Over Narration", label_style), Paragraph(escape(sc["narration"]), body_style)],
            [Paragraph("Animation Transitions", label_style), Paragraph(escape(sc["transitions"]), body_style)],
        ]
        detail_table = Table(rows, colWidths=[3.8 * cm, 14.0 * cm])
        detail_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (0, -1), soft_bg),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("BOX", (0, 0), (-1, -1), 0.7, border_col),
                    ("INNERGRID", (0, 0), (-1, -1), 0.5, border_col),
                    ("TOPPADDING", (0, 0), (-1, -1), 6),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                    ("LEFTPADDING", (0, 0), (-1, -1), 7),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ]
            )
        )
        story.append(detail_table)
        story.append(Spacer(1, 12))

    doc.build(story)
    print(f"Generated storyboard PDF: {output_path}")


if __name__ == "__main__":
    build_storyboard_pdf(PROJECT_ROOT / "Storyboard" / "M3_Gradient_Storyboard.pdf")
