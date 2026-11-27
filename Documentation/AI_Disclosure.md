# AI Tools Disclosure

**Project:** Understanding the Gradient — The Mathematics of Steepest Ascent  
**Subject:** Linear Algebra and Calculus (M3)  
**Student Name:** ARPIT SINGH PAWAR  
**Student ID:** E25B070505

---

## Disclosure Statement

In accordance with academic integrity and the M3 Animation Video Project guidelines, the following AI and software tools were used in creating this project:

1. **AI Coding & Educational Script Assistance:**
   - **Antigravity AI Coding Assistant (Google Gemini)** was used to:
     - Structure and write modular Manim Community Edition Python scripts (`Code/scene_1_hook.py` through `Code/scene_6_summary.py`, `Code/config.py`, `Code/main.py`).
     - Draft and refine the student-friendly voice-over narration script (`Documentation/Voiceover_Script.md`) and six-scene storyboard (`Storyboard/M3_Gradient_Storyboard.pdf`).
     - Write the automated mathematical verification script (`Code/verify_math.py`) and project documentation.

2. **Voice-Over Generation:**
   - **Microsoft Edge Neural TTS (`edge-tts`, voice `en-IN-PrabhatNeural`)** was used to synthesize clear, natural Indian-English student narration cues recorded in `Assets/Audio/audio_manifest.json`. *(If you replace the narration with your own voice recording using `Documentation/Voiceover_Script.md`, update this line accordingly and re-run `Code/main.py --skip-audio`.)*

3. **Mathematical Visualization & Media Tooling (Non-AI):**
   - **Manim Community Edition** (Python animation engine)
   - **LaTeX / dvisvgm** (mathematical typesetting)
   - **FFmpeg / FFprobe** (video concatenation, audio-video synchronization, and MP4 encoding)
   - **ReportLab / FPDF2** (PDF generation for the storyboard)

## Verification Note

All mathematical derivations, partial derivatives, gradient vectors, magnitudes, directional derivatives, and contour perpendicularity proofs were independently verified both analytically and numerically via `Code/verify_math.py` and reviewed by the student.
