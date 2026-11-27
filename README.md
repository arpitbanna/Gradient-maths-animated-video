# M3 Gradient Animation Video Project

**Video Title:** Understanding the Gradient — The Mathematics of Steepest Ascent  
**Subject:** Linear Algebra and Calculus (M3)  
**Topic:** Gradient ($f(x, y) = x^2 + y^2$)  
**Recommended GitHub Repository Name:** `M3_AnimationVideo_Gradient_[STUDENT_ID]` (Public)

---

## Project Structure

```text
M3_Gradient_Animation/
├── README.md
├── Video/
│   └── M3_Gradient_Animation.mp4
├── Code/
│   ├── main.py
│   ├── config.py
│   ├── scene_1_hook.py
│   ├── scene_2_introduction.py
│   ├── scene_3_visual_intuition.py
│   ├── scene_4_worked_example.py
│   ├── scene_5_interpretation.py
│   ├── scene_6_summary.py
│   ├── generate_audio.py
│   ├── generate_storyboard.py
│   ├── verify_math.py
│   └── requirements.txt
├── Storyboard/
│   └── M3_Gradient_Storyboard.pdf
├── Documentation/
│   ├── Voiceover_Script.md
│   ├── Mathematical_Verification.md
│   └── AI_Disclosure.md
└── Assets/
    └── Audio/
```

---

## Personalizing Student Information Before Submission

Open `Code/config.py` and replace the placeholders:

```python
STUDENT_NAME = "[STUDENT NAME]"
STUDENT_ID = "[STUDENT ID]"
```

Also update `Documentation/AI_Disclosure.md` if you replace the automated voice-over with your own recorded narration, then re-run `python main.py`.

---

## Environment Setup & Re-Rendering

### System Requirements (macOS)

- Python 3.12+
- FFmpeg & FFprobe
- Cairo, Pango, pkg-config
- LaTeX + `dvisvgm` (for Manim `MathTex`)

On macOS with Homebrew:

```bash
brew install python@3.12 uv ffmpeg cairo pango pkgconf dvisvgm
```

### Python Virtual Environment

```bash
cd "M3_Gradient_Animation"
uv venv .venv --python python3.12
source .venv/bin/activate
uv pip install -r Code/requirements.txt
```

### Build Everything (Verify Math + Audio + 1080p Render + Storyboard PDF)

```bash
cd "M3_Gradient_Animation/Code"
../.venv/bin/python main.py --quality h --fps 30
```

Useful options:
- Fast 480p preview: `../.venv/bin/python main.py --quality l --fps 15`
- Offline macOS voice (`say -v Aman`): `../.venv/bin/python main.py --quality h --fps 30 --say`
- Render a single scene manually:
  `../.venv/bin/manim -qh --fps 30 scene_3_visual_intuition.py Scene3VisualIntuition`

### Mathematical Verification Only

```bash
../.venv/bin/python verify_math.py
```

---

## Scene Breakdown

1. **Scene 1 — Hook / Context (0:00–0:35):** Opening assessment frame, 3D paraboloid $z = x^2 + y^2$, steepest-ascent motivating question.
2. **Scene 2 — Concept Introduction (0:35–1:15):** Partial derivatives $\partial f/\partial x$, $\partial f/\partial y$, and gradient vector definition $\nabla f(x, y)$.
3. **Scene 3 — Visual Intuition (1:15–2:10):** 3D surface $z = x^2 + y^2$, point $P=(1,2)$ & $P_3=(1,2,5)$, orange gradient arrow, cyan contours $x^2+y^2=c$, and $90^\circ$ perpendicularity.
4. **Scene 4 — Worked Example (2:10–3:35):** Step-by-step derivation of $\nabla f(1,2) = (2,4)$, $\|\nabla f(1,2)\| = 2\sqrt{5}$, and $\mathbf{u}_{\max} = \frac{1}{\sqrt{5}}(1,2)$ synced to the 2D graph.
5. **Scene 5 — Interpretation (3:35–4:30):** Geometric meaning of direction ($D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u}$), magnitude ($2\sqrt{5}$), and perpendicularity ($(2,4)\cdot(-2,1)=0$).
6. **Scene 6 — Summary & Credits (4:30–5:00):** "Three Things to Remember", general formula, credits, AI disclosure, and closing frame.
