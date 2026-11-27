"""
Generates synchronized voice-over narration cues for all six scenes,
measures exact cue durations with ffprobe, writes Assets/Audio/timings.json,
and builds per-scene + full-video master audio tracks.
"""

from __future__ import annotations

import asyncio
import json
import subprocess
import sys
from pathlib import Path

from config import AUDIO_DIR

# Each cue maps cleanly to a visual beat in the corresponding Manim scene.
# Spoken math is written phonetically so TTS pronounces symbols naturally.
CUES: list[dict[str, object]] = [
    # --- Scene 1: Hook / Context (~35s target) ---
    {
        "id": "s1_c1",
        "scene": 1,
        "pad_after": 0.8,
        "text": (
            "Hey everyone! Welcome to Understanding the Gradient: "
            "the mathematics of steepest ascent."
        ),
    },
    {
        "id": "s1_c2",
        "scene": 1,
        "pad_after": 0.9,
        "text": (
            "Imagine you are standing on a smooth, bowl-shaped hill given by "
            "the surface z equals x squared plus y squared. "
            "From right where you stand, you want to climb upward as quickly as possible."
        ),
    },
    {
        "id": "s1_c3",
        "scene": 1,
        "pad_after": 1.0,
        "text": (
            "Which direction should you step? Straight along x? Straight along y? "
            "Or some angled path? Multivariable calculus gives us one clean tool "
            "that answers this everywhere on the surface: the gradient."
        ),
    },
    # --- Scene 2: Concept Introduction (~40s target) ---
    {
        "id": "s2_c1",
        "scene": 2,
        "pad_after": 0.8,
        "text": (
            "Let us start with a differentiable function of two variables, f of x comma y. "
            "Unlike single-variable calculus, we now have two independent input directions: x and y."
        ),
    },
    {
        "id": "s2_c2",
        "scene": 2,
        "pad_after": 0.9,
        "text": (
            "So we measure slope in two ways. The partial derivative with respect to x "
            "measures how fast f changes along x while holding y constant. "
            "And the partial derivative with respect to y measures change along y while holding x constant."
        ),
    },
    {
        "id": "s2_c3",
        "scene": 2,
        "pad_after": 1.0,
        "text": (
            "Combine both slopes into one column vector, and you get the gradient, "
            "written nabla f of x comma y. "
            "It tells us both how steep the surface is and which way climbs fastest."
        ),
    },
    # --- Scene 3: Visual Intuition (~55s target) ---
    {
        "id": "s3_c1",
        "scene": 3,
        "pad_after": 0.9,
        "text": (
            "Now let us visualize this in three dimensions. "
            "Here is our bowl-shaped paraboloid, z equals x squared plus y squared, "
            "plotted with the x-axis in red, y-axis in green, and z-axis in blue."
        ),
    },
    {
        "id": "s3_c2",
        "scene": 3,
        "pad_after": 0.9,
        "text": (
            "Pick the input point one comma two in the x-y plane. "
            "Directly above it sits the point one comma two comma five on the surface. "
            "Notice this bright orange arrow starting from one comma two: that is the gradient vector."
        ),
    },
    {
        "id": "s3_c3",
        "scene": 3,
        "pad_after": 0.9,
        "text": (
            "Beneath the surface, look at those light cyan circles on the x-y plane. "
            "Those are contour lines, where x squared plus y squared equals a constant height c."
        ),
    },
    {
        "id": "s3_c4",
        "scene": 3,
        "pad_after": 1.0,
        "text": (
            "Look closely where the orange gradient meets the contour circle through one comma two. "
            "They meet at a ninety-degree right angle! "
            "Moving along the circle keeps height flat, while moving perpendicular to it climbs the fastest."
        ),
    },
    # --- Scene 4: Worked Example (~85s target) ---
    {
        "id": "s4_c1",
        "scene": 4,
        "pad_after": 0.9,
        "text": (
            "Now let us work through the exact algebra step by step for "
            "f of x comma y equals x squared plus y squared, "
            "and watch every calculation appear on the x-y plane."
        ),
    },
    {
        "id": "s4_c2",
        "scene": 4,
        "pad_after": 0.9,
        "text": (
            "Step one: differentiate with respect to x, treating y squared like a constant. "
            "That gives partial f over partial x equals two x."
        ),
    },
    {
        "id": "s4_c3",
        "scene": 4,
        "pad_after": 0.9,
        "text": (
            "Step two: differentiate with respect to y, treating x squared like a constant. "
            "We get partial f over partial y equals two y."
        ),
    },
    {
        "id": "s4_c4",
        "scene": 4,
        "pad_after": 0.9,
        "text": (
            "Step three: stack both partial derivatives into the gradient vector, "
            "nabla f of x comma y equals two x and two y."
        ),
    },
    {
        "id": "s4_c5",
        "scene": 4,
        "pad_after": 1.0,
        "text": (
            "Step four: substitute our point P equals one comma two. "
            "Two times one is two, and two times two is four, giving the vector two comma four. "
            "On the graph, starting at one comma two, the arrow moves two units right and four units up."
        ),
    },
    {
        "id": "s4_c6",
        "scene": 4,
        "pad_after": 0.9,
        "text": (
            "Step five: find its magnitude. "
            "The square root of two squared plus four squared is square root of twenty, "
            "which simplifies to two root five, about four point four seven."
        ),
    },
    {
        "id": "s4_c7",
        "scene": 4,
        "pad_after": 1.0,
        "text": (
            "Step six: divide the vector two comma four by its magnitude two root five. "
            "That gives the unit gradient direction u max equals one over root five times one comma two, "
            "a pure length-one compass pointing uphill."
        ),
    },
    # --- Scene 5: Interpretation (~55s target) ---
    {
        "id": "s5_c1",
        "scene": 5,
        "pad_after": 0.9,
        "text": (
            "Let us bring the algebra and geometry together back on the 3D surface "
            "at one comma two comma five, directly above one comma two in the x-y plane."
        ),
    },
    {
        "id": "s5_c2",
        "scene": 5,
        "pad_after": 1.0,
        "text": (
            "First, direction: for any unit direction u, the directional derivative is the dot product "
            "nabla f dot u, which equals magnitude of nabla f times cosine theta. "
            "It peaks when theta is zero, so u max gives steepest increase."
        ),
    },
    {
        "id": "s5_c3",
        "scene": 5,
        "pad_after": 1.0,
        "text": (
            "Second, magnitude: the length two root five is the maximum directional derivative at one comma two, "
            "meaning about four point four seven units of height gained per unit horizontal step."
        ),
    },
    {
        "id": "s5_c4",
        "scene": 5,
        "pad_after": 1.0,
        "text": (
            "Third, perpendicularity: across the contour circles c equals one, four, nine, and sixteen, "
            "any nonzero gradient is perpendicular to the contour line. "
            "Indeed, two comma four dot minus two comma one equals zero, "
            "because tangent motion produces zero change in height."
        ),
    },
    # --- Scene 6: Summary & Credits (~30s target) ---
    {
        "id": "s6_c1",
        "scene": 6,
        "pad_after": 1.0,
        "text": (
            "Let us wrap up with three things to remember. "
            "One: the gradient is a vector of partial derivatives. "
            "Two: it points in the direction of steepest increase, perpendicular to contour lines. "
            "Three: its magnitude gives the maximum directional derivative."
        ),
    },
    {
        "id": "s6_c2",
        "scene": 6,
        "pad_after": 1.2,
        "text": (
            "Keep the general gradient formula in mind, "
            "and you can find steepest ascent on any smooth surface. Thank you for watching!"
        ),
    },
]


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


async def synth_edge_tts(text: str, mp3_path: Path, voice: str = "en-IN-PrabhatNeural") -> None:
    import edge_tts

    last_exc: Exception | None = None
    for attempt in range(4):
        try:
            communicate = edge_tts.Communicate(text, voice=voice, rate="+4%")
            await communicate.save(str(mp3_path))
            if mp3_path.exists() and mp3_path.stat().st_size > 1000:
                return
        except Exception as exc:
            last_exc = exc
        await asyncio.sleep(1.2 * (attempt + 1))
    raise RuntimeError(f"edge-tts failed after retries: {last_exc}")


def synth_macos_say(text: str, wav_path: Path, voice: str = "Aman") -> None:
    aiff_path = wav_path.with_suffix(".aiff")
    subprocess.run(["say", "-v", voice, "-r", "178", "-o", str(aiff_path), text], check=True)
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(aiff_path), "-ar", "48000", "-ac", "2", str(wav_path)],
        check=True,
    )
    aiff_path.unlink(missing_ok=True)


def convert_to_wav(src: Path, dst_wav: Path) -> None:
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(src),
            "-ar",
            "48000",
            "-ac",
            "2",
            "-af",
            "loudnorm=I=-16:TP=-1.5:LRA=11",
            str(dst_wav),
        ],
        check=True,
    )


def build_padded_wav(src_wav: Path, padded_wav: Path, target_duration: float) -> None:
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(src_wav),
            "-af",
            f"apad=whole_dur={target_duration:.3f}",
            "-t",
            f"{target_duration:.3f}",
            "-ar",
            "48000",
            "-ac",
            "2",
            str(padded_wav),
        ],
        check=True,
    )


def main() -> None:
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    cues_dir = AUDIO_DIR / "cues"
    cues_dir.mkdir(parents=True, exist_ok=True)

    # Prefer natural Indian-English neural voice via edge-tts; fall back cleanly to macOS `say`.
    use_edge_tts = "--say" not in sys.argv
    engine_used = "edge-tts (en-IN-PrabhatNeural)"

    if use_edge_tts:
        try:
            test_mp3 = cues_dir / "_probe.mp3"
            asyncio.run(synth_edge_tts("Testing voice synthesis.", test_mp3))
            if not test_mp3.exists() or test_mp3.stat().st_size < 1000:
                raise RuntimeError("edge-tts produced empty audio")
            test_mp3.unlink(missing_ok=True)
        except Exception as exc:
            print(f"edge-tts unavailable ({exc}); falling back to macOS 'say' (Aman en_IN).")
            use_edge_tts = False
            engine_used = "macOS say (Aman en_IN)"
    else:
        engine_used = "macOS say (Aman en_IN)"

    timings: dict[str, dict[str, float]] = {}
    scene_cues: dict[int, list[Path]] = {i: [] for i in range(1, 7)}
    scene_durations: dict[int, float] = {i: 0.0 for i in range(1, 7)}

    for cue in CUES:
        cue_id = str(cue["id"])
        scene_num = int(cue["scene"])
        pad_after = float(cue["pad_after"])
        text = str(cue["text"])

        raw_wav = cues_dir / f"{cue_id}_raw.wav"
        padded_wav = cues_dir / f"{cue_id}.wav"

        if use_edge_tts:
            try:
                tmp_mp3 = cues_dir / f"{cue_id}.mp3"
                asyncio.run(synth_edge_tts(text, tmp_mp3))
                convert_to_wav(tmp_mp3, raw_wav)
                tmp_mp3.unlink(missing_ok=True)
            except Exception as exc:
                print(f"edge-tts failed on {cue_id} ({exc}); switching to macOS 'say' (Aman en_IN) for all cues.")
                subprocess.run([sys.executable, str(Path(__file__).resolve()), "--say"], check=True)
                return
        else:
            synth_macos_say(text, raw_wav)

        speech_dur = probe_duration(raw_wav)
        padded_dur = round(speech_dur + pad_after, 3)
        build_padded_wav(raw_wav, padded_wav, padded_dur)
        raw_wav.unlink(missing_ok=True)

        timings[cue_id] = {
            "scene": scene_num,
            "duration": round(speech_dur, 3),
            "padded_duration": padded_dur,
        }
        scene_cues[scene_num].append(padded_wav)
        scene_durations[scene_num] = round(scene_durations[scene_num] + padded_dur, 3)
        print(f"  {cue_id}: speech={speech_dur:.2f}s -> slot={padded_dur:.2f}s")

    # Concatenate per-scene tracks and full master audio track
    all_scene_wavs: list[Path] = []
    for scene_num in range(1, 7):
        concat_txt = cues_dir / f"scene_{scene_num}_list.txt"
        concat_txt.write_text(
            "\n".join(f"file '{p.resolve()}'" for p in scene_cues[scene_num]) + "\n",
            encoding="utf-8",
        )
        scene_wav = AUDIO_DIR / f"scene_{scene_num}_audio.wav"
        subprocess.run(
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
                str(concat_txt),
                "-c",
                "copy",
                str(scene_wav),
            ],
            check=True,
        )
        all_scene_wavs.append(scene_wav)

    master_txt = AUDIO_DIR / "master_list.txt"
    master_txt.write_text(
        "\n".join(f"file '{p.resolve()}'" for p in all_scene_wavs) + "\n",
        encoding="utf-8",
    )
    master_wav = AUDIO_DIR / "master_voiceover.wav"
    subprocess.run(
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
            str(master_txt),
            "-c",
            "copy",
            str(master_wav),
        ],
        check=True,
    )

    total_duration = round(sum(scene_durations.values()), 3)
    manifest = {
        "engine": engine_used,
        "total_duration": total_duration,
        "scene_durations": {str(k): v for k, v in scene_durations.items()},
        "cues": timings,
    }
    (AUDIO_DIR / "timings.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    (AUDIO_DIR / "audio_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    print(f"\nAudio engine: {engine_used}")
    print(f"Scene durations: {scene_durations}")
    print(f"Total audio duration: {total_duration:.2f}s ({total_duration/60:.2f} min)")


if __name__ == "__main__":
    main()
