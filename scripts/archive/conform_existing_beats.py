#!/usr/bin/env python3
# ARCHIVED 2026-12-31: superseded by scripts/finish_and_validate_602f.py (graded output in
# pipeline/07-timeline-assets/finished_v2/). This script wrote ungraded duplicates to
# pipeline/07-timeline-assets/ and retimed Beat 3B with minterpolate mi_mode=blend, which
# ghosts moving rain and faces. Kept for history only; do not run for production.
# See scripts/README.md.
"""Conforms verified Category B existing clips to 1920x1080, 24/1 fps exact frame counts.

Preserves all root-level original media untouched and writes conformed intermediate
segments to pipeline/07-timeline-assets/ (gitignored).
"""
import json
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]  # scripts/archive/ -> repo root
OUT_DIR = REPO_ROOT / "pipeline" / "07-timeline-assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

JOBS = [
    {
        "beat": "1_v10",
        "src": REPO_ROOT / "rear-lock.mp4",
        "out": OUT_DIR / "cutA_04_beat1-v10_115f_1080p24.mp4",
        "target_frames": 115,
        # 1280x704 -> center crop 1248x702 (exact 16:9) -> Lanczos 1920x1080; frames 48..162 (115f)
        "vf": "trim=start_frame=48:end_frame=163,setpts=PTS-STARTPTS,crop=1248:702:16:1,scale=1920:1080:flags=lanczos,fps=24",
    },
    {
        "beat": "2A_v2_fallback",
        "src": REPO_ROOT / "7Cs6X.mp4",
        "out": OUT_DIR / "cutA_05_beat2A-fallback_96f_1080p24.mp4",
        "target_frames": 96,
        # 752x416 -> center crop 736x414 (exact 16:9) -> Lanczos + light unsharp 1920x1080; frames 24..119 (96f)
        "vf": "trim=start_frame=24:end_frame=120,setpts=PTS-STARTPTS,crop=736:414:8:1,scale=1920:1080:flags=lanczos,unsharp=5:5:0.4:5:5:0.0,fps=24",
    },
    {
        "beat": "2B_v3",
        "src": REPO_ROOT / "huracan-cockpit.mp4",
        "out": OUT_DIR / "cutA_06_beat2B-v3_77f_1080p24.mp4",
        "target_frames": 77,
        # 1280x720 (16:9) -> frames 60..136 (77f) -> Lanczos 1920x1080
        "vf": "trim=start_frame=60:end_frame=137,setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos,fps=24",
    },
    {
        "beat": "3B_v3",
        "src": REPO_ROOT / "beat5b-hammock.mp4",
        "out": OUT_DIR / "cutA_10_beat3B-v3_132f_1080p24.mp4",
        "target_frames": 132,
        # Hard trim frames 0..119 (120f, before f124 sip drift), smooth optical-flow / blend stretch 120f -> 132f (1.10x), upscale 1920x1080
        "vf": "trim=start_frame=0:end_frame=120,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.2,setpts=1.10*(PTS-STARTPTS),minterpolate=fps=24:mi_mode=blend,scale=1920:1080:flags=lanczos,trim=start_frame=0:end_frame=132,setpts=PTS-STARTPTS",
    },
    {
        "beat": "4A_v2",
        "src": REPO_ROOT / "beat4-pour (2).mp4",
        "out": OUT_DIR / "cutA_11_beat4A-v2_110f_1080p24.mp4",
        "target_frames": 110,
        # Clean pour frames 60..169 (110f, before f176 baked dissolve) -> Lanczos 1920x1080
        "vf": "trim=start_frame=60:end_frame=170,setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos,fps=24",
    },
    {
        "beat": "4B_endcard",
        "src": REPO_ROOT / "beat4-pour (2).mp4",
        "out": OUT_DIR / "cutA_12_beat4B-endcard_72f_1080p24.mp4",
        "target_frames": 72,
        # Ghost-free clean end card frames 210..240 (31f) -> clone-pad to 72f (3.000s) -> Lanczos + crisp unsharp 1920x1080
        "vf": "trim=start_frame=210:end_frame=241,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2.0,fps=24,trim=start_frame=0:end_frame=72,setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos,unsharp=5:5:0.5:5:5:0.0",
    },
]


def main() -> None:
    for job in JOBS:
        cmd = [
            "ffmpeg", "-y", "-i", str(job["src"]),
            "-vf", job["vf"],
            "-an",
            "-c:v", "libx264", "-preset", "medium", "-crf", "16",
            "-pix_fmt", "yuv420p", "-r", "24",
            str(job["out"]),
        ]
        subprocess.run(cmd, check=True, capture_output=True)
        probe = json.loads(
            subprocess.check_output([
                "ffprobe", "-v", "error", "-select_streams", "v:0",
                "-count_frames",
                "-show_entries", "stream=width,height,r_frame_rate,avg_frame_rate,nb_read_frames",
                "-of", "json", str(job["out"])
            ]).decode()
        )["streams"][0]
        actual = int(probe["nb_read_frames"])
        assert actual == job["target_frames"], f"{job['beat']}: expected {job['target_frames']}f, got {actual}f"
        print(f"OK | {job['beat']:15s} | {job['out'].name} | {probe['width']}x{probe['height']} @ {probe['r_frame_rate']} | exact_frames={actual}")


if __name__ == "__main__":
    import argparse
    import sys
    parser = argparse.ArgumentParser(
        description="ARCHIVED duplicate conform script. Superseded by scripts/finish_and_validate_602f.py."
    )
    parser.add_argument(
        "--run-archived", action="store_true",
        help="Run the archived script anyway (historical comparison only; uses frame blending on Beat 3B)",
    )
    ns = parser.parse_args()
    if not ns.run_archived:
        print(
            "ARCHIVED: scripts/archive/conform_existing_beats.py is kept for history only. "
            "Use scripts/finish_and_validate_602f.py instead. Pass --run-archived to run it anyway.",
            file=sys.stderr,
        )
        sys.exit(2)
    main()
