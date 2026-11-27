"""
Master build pipeline for the M3 Gradient Animation project:
  1. Verifies all mathematical formulas (verify_math.py).
  2. Generates voice-over audio cues and exact timing manifest (generate_audio.py).
  3. Renders all six Manim scenes in 1080p (1920x1080, 16:9) or preview quality.
  4. Concatenates the six rendered scenes and muxes master_voiceover.wav into
     Video/M3_Gradient_Animation.mp4.
  5. Generates Storyboard/M3_Gradient_Storyboard.pdf.
  6. Probes final MP4 resolution, aspect ratio, duration, and audio streams.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from config import AUDIO_DIR, CODE_DIR, PROJECT_ROOT

SCENE_SPECS = [
    ("scene_1_hook.py", "Scene1Hook", 1),
    ("scene_2_introduction.py", "Scene2Introduction", 2),
    ("scene_3_visual_intuition.py", "Scene3VisualIntuition", 3),
    ("scene_4_worked_example.py", "Scene4WorkedExample", 4),
    ("scene_5_interpretation.py", "Scene5Interpretation", 5),
    ("scene_6_summary.py", "Scene6Summary", 6),
]


def run_step(cmd: list[str], cwd: Path | None = None) -> None:
    print(f"\n>>> Running: {' '.join(cmd)}")
    subprocess.run(cmd, cwd=str(cwd or CODE_DIR), check=True)


def find_rendered_video(media_dir: Path, module_stem: str, class_name: str, quality_dir: str) -> Path:
    candidate = media_dir / "videos" / module_stem / quality_dir / f"{class_name}.mp4"
    if candidate.exists():
        return candidate
    matches = list(media_dir.glob(f"videos/{module_stem}/**/{class_name}.mp4"))
    if not matches:
        raise FileNotFoundError(f"Could not find rendered MP4 for {class_name} under {media_dir}")
    return matches[0]


def main() -> None:
    parser = argparse.ArgumentParser(description="Build complete M3 Gradient Animation project")
    parser.add_argument(
        "--quality",
        choices=["l", "m", "h"],
        default="h",
        help="Manim quality flag: l (480p15), m (720p30), h (1080p60). Default: h (1920x1080).",
    )
    parser.add_argument(
        "--fps",
        type=int,
        default=30,
        help="Target FPS for 1080p render (default 30 for crisp, fast 1920x1080).",
    )
    parser.add_argument(
        "--say",
        action="store_true",
        help="Use offline macOS 'say' voice instead of edge-tts.",
    )
    parser.add_argument(
        "--skip-audio",
        action="store_true",
        help="Reuse existing Assets/Audio/master_voiceover.wav and timings.json.",
    )
    args = parser.parse_args()

    # 1. Verify math
    run_step([sys.executable, "verify_math.py"])

    # 2. Generate voiceover audio + timings.json
    if not args.skip_audio:
        audio_cmd = [sys.executable, "generate_audio.py"]
        if args.say:
            audio_cmd.append("--say")
        run_step(audio_cmd)

    # 3. Render all 6 Manim scenes
    media_dir = CODE_DIR / "media"
    quality_flag = f"-q{args.quality}"
    rendered_clips: list[Path] = []
    quality_folder_map = {"l": "480p15", "m": "720p30", "h": f"1080p{args.fps}"}

    for filename, class_name, _ in SCENE_SPECS:
        cmd = [
            sys.executable,
            "-m",
            "manim",
            quality_flag,
            "--fps",
            str(args.fps),
            "--media_dir",
            str(media_dir),
            filename,
            class_name,
        ]
        run_step(cmd)
        clip = find_rendered_video(
            media_dir,
            Path(filename).stem,
            class_name,
            quality_folder_map[args.quality],
        )
        rendered_clips.append(clip)
        print(f"    Rendered: {clip}")

    # 4. Concatenate silent video clips & mux synchronized voiceover
    video_dir = PROJECT_ROOT / "Video"
    video_dir.mkdir(parents=True, exist_ok=True)
    concat_file = media_dir / "scenes_concat.txt"
    concat_file.write_text(
        "\n".join(f"file '{p.resolve()}'" for p in rendered_clips) + "\n",
        encoding="utf-8",
    )

    silent_mp4 = media_dir / "M3_Gradient_Silent.mp4"
    run_step(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(concat_file),
            "-c",
            "copy",
            str(silent_mp4),
        ]
    )

    master_wav = AUDIO_DIR / "master_voiceover.wav"
    final_mp4 = video_dir / "M3_Gradient_Animation.mp4"
    run_step(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(silent_mp4),
            "-i",
            str(master_wav),
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-preset",
            "medium",
            "-crf",
            "18",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-movflags",
            "+faststart",
            "-shortest",
            str(final_mp4),
        ]
    )

    # 5. Build Storyboard PDF
    run_step([sys.executable, "generate_storyboard.py"])

    # 6. Probe and report final video properties
    probe_json = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_format",
            "-show_streams",
            "-of",
            "json",
            str(final_mp4),
        ],
        text=True,
    )
    info = json.loads(probe_json)
    v_stream = next(s for s in info["streams"] if s["codec_type"] == "video")
    a_stream = next(s for s in info["streams"] if s["codec_type"] == "audio")
    dur = float(info["format"]["duration"])

    print("\n=== Final Deliverable Verification ===")
    print(f"Video Path : {final_mp4}")
    print(f"Resolution : {v_stream['width']}x{v_stream['height']}")
    print(f"Aspect     : {v_stream.get('display_aspect_ratio', '16:9')}")
    print(f"Duration   : {dur:.2f}s ({int(dur // 60)}:{dur % 60:05.2f})")
    print(f"Video Codec: {v_stream['codec_name']} @ {v_stream['r_frame_rate']} fps")
    print(f"Audio Codec: {a_stream['codec_name']} @ {a_stream['sample_rate']} Hz")

    if dur > 420.0:
        raise RuntimeError(f"Video duration {dur:.2f}s exceeds 7-minute (420s) limit!")


if __name__ == "__main__":
    main()
