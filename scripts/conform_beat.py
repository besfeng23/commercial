#!/usr/bin/env python3
"""Portable non-destructive beat conformer for Euroblend Commercial cuts.

Conforms a verified source clip window to exact 1920x1080 24/1 fps silent picture (-an):
- HARD BAN on frame-blending retimes (`mi_mode=blend`, `tblend`, `framerate` blend) per
  CHIEF_OF_STAFF.md §8 Anti-AI Kill List #4.
- Blocks quarantined and sub-1080p sources unless `--allow-sub1080p-source` is explicitly set
  (for example 1280x720 legacy Category B clips subject to 1.5x sharpness audit; 752x416 remains quarantined).
- Strips 100% of raw source audio (-an) on picture segments; optional `--extract-timing-guide`
  writes a timing-only 48kHz/24-bit WAV reference that never enters a delivered mix.
- Enforces `TEMP_ROUGH_` output prefix unless `--legacy-segment-name` is passed.
- Zero hardcoded workstation paths; configured via argparse and EUROBLEND_* env vars.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

BANNED_BLEND_PATTERNS = (
    re.compile(r"mi_mode\s*=\s*blend", re.IGNORECASE),
    re.compile(r"\btblend\b", re.IGNORECASE),
    re.compile(r"\bblend\s*=", re.IGNORECASE),
    re.compile(r"\bframerate\b", re.IGNORECASE),
)

QUARANTINED_BASENAMES = {
    "7Cs6X.mp4",
    "oZPcu.mp4",
    "9Tv0D.mp4",
    "Uo0vI.mp4",
    "m9p72.mp4",
    "beat3-rear.mp4",
    "beat5b-hammock-v2.mp4",
    "beat5b-hammock-v3.mp4",
    "grok_video_2026-12-24-22-53-22.mp4",
}


def default_repo_root() -> Path:
    env_root = os.environ.get("EUROBLEND_REPO_ROOT")
    return Path(env_root).resolve() if env_root else Path(__file__).resolve().parent.parent


def assert_no_frame_blending(filter_expr: str, retime_mode: str) -> None:
    if retime_mode.lower() == "blend":
        raise ValueError("ANTI-AI KILL LIST VIOLATION: retime mode 'blend' (mi_mode=blend) is strictly banned.")
    for pat in BANNED_BLEND_PATTERNS:
        if pat.search(filter_expr):
            raise ValueError(
                f"ANTI-AI KILL LIST VIOLATION: banned frame-blending filter matched '{pat.pattern}' in '{filter_expr}'."
            )


def parse_args() -> argparse.Namespace:
    repo = default_repo_root()
    default_fin = Path(
        os.environ.get("EUROBLEND_FINISHED_DIR", str(repo / "pipeline" / "07-timeline-assets" / "finished_v2"))
    )
    default_stems = Path(
        os.environ.get("EUROBLEND_STEMS_DIR", str(repo / "pipeline" / "08-audio" / "stems_48k24b"))
    )

    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--input", type=Path, required=True, help="Source video file (immutable)")
    p.add_argument("--beat", required=True, help="Beat ID (e.g. 0A, 0B, 1_v10, 2A_v2, 2C-ext_v2, 3A_v1)")
    p.add_argument("--start-frame", type=int, required=True, help="0-indexed inclusive source start frame")
    p.add_argument("--target-frames", type=int, required=True, help="Exact required output frame count at 24fps")
    p.add_argument(
        "--source-frames",
        type=int,
        default=0,
        help="Source window frame length before retime (defaults to --target-frames for 1:1 native trim)",
    )
    p.add_argument(
        "--retime-mode",
        choices=("none", "mci", "clone_tail"),
        default="none",
        help="Retime strategy when source-frames != target-frames ('none', 'mci' optical flow, or 'clone_tail'; blend is banned)",
    )
    p.add_argument("--output", default="", help="Output MP4 filename (defaults to TEMP_ROUGH_<beat>_<frames>f_1080p24.mp4)")
    p.add_argument("--out-dir", type=Path, default=default_fin, help="Output directory (or EUROBLEND_FINISHED_DIR)")
    p.add_argument("--stems-dir", type=Path, default=default_stems, help="Timing guide WAV directory (or EUROBLEND_STEMS_DIR)")
    p.add_argument("--legacy-segment-name", action="store_true", help="Allow non-TEMP_ROUGH_ filename for legacy segment slots")
    p.add_argument("--allow-sub1080p-source", action="store_true", help="Allow >=1280x720 legacy Category B source (never quarantined 416p)")
    p.add_argument("--brightness", type=float, default=0.0, help="FFmpeg eq brightness adjustment")
    p.add_argument("--contrast", type=float, default=1.0, help="FFmpeg eq contrast adjustment")
    p.add_argument("--saturation", type=float, default=1.0, help="FFmpeg eq saturation adjustment")
    p.add_argument("--blue-tint", type=float, default=0.0, help="Storm slate-blue shadow/midtone balance (0.0 to 0.10)")
    p.add_argument("--extra-vf", default="", help="Optional additional FFmpeg video filter (checked against blend ban)")
    p.add_argument("--extract-timing-guide", action="store_true", help="Extract timing-only 48kHz/24-bit guide WAV (never used in mix)")
    p.add_argument("--dry-run", action="store_true", help="Validate inputs and print FFmpeg filter chain without encoding")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    src = args.input.resolve()
    if args.target_frames <= 0 or args.start_frame < 0:
        print("BLOCKED: --target-frames must be > 0 and --start-frame >= 0", file=sys.stderr)
        return 2

    src_frames = args.source_frames if args.source_frames > 0 else args.target_frames
    out_name = args.output or f"TEMP_ROUGH_{args.beat}_graded_{args.target_frames}f_1080p24.mp4"
    if not args.legacy_segment_name and not out_name.startswith("TEMP_ROUGH_"):
        print(
            f"BLOCKED: output filename '{out_name}' must start with TEMP_ROUGH_ (CHIEF_OF_STAFF.md §6.7)",
            file=sys.stderr,
        )
        return 2

    if src.name in QUARANTINED_BASENAMES or src.name.lower().startswith("grok_video"):
        print(f"BLOCKED: '{src.name}' is in the Chief of Staff §6.2 quarantine register.", file=sys.stderr)
        return 1

    try:
        assert_no_frame_blending(args.extra_vf, args.retime_mode)
    except ValueError as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 1

    if not src.is_file():
        print(f"BLOCKED: source clip not found: {src}", file=sys.stderr)
        return 2
    for tool in ("ffmpeg", "ffprobe"):
        if shutil.which(tool) is None:
            print(f"BLOCKED: required tool '{tool}' not found on PATH", file=sys.stderr)
            return 2

    probe = json.loads(
        subprocess.check_output([
            "ffprobe", "-v", "error", "-select_streams", "v:0",
            "-show_entries", "stream=width,height,r_frame_rate", "-of", "json", str(src),
        ]).decode()
    )["streams"][0]
    sw, sh = int(probe["width"]), int(probe["height"])
    if (sw < 1920 or sh < 1080) and not args.allow_sub1080p_source:
        print(
            f"BLOCKED: source resolution {sw}x{sh} is below 1920x1080 (pass --allow-sub1080p-source only for >=720p legacy B shots)",
            file=sys.stderr,
        )
        return 1
    if sw < 1280 or sh < 720:
        print(f"BLOCKED: source resolution {sw}x{sh} fails absolute 720p floor; sub-720p upscales are banned.", file=sys.stderr)
        return 1

    end_excl = args.start_frame + src_frames
    chain = [
        f"trim=start_frame={args.start_frame}:end_frame={end_excl}",
        "setpts=PTS-STARTPTS",
        "scale=1920:1080:flags=lanczos",
    ]

    if src_frames != args.target_frames:
        if args.retime_mode == "none":
            print(
                f"BLOCKED: source-frames ({src_frames}) != target-frames ({args.target_frames}) requires --retime-mode mci or clone_tail",
                file=sys.stderr,
            )
            return 2
        if args.retime_mode == "mci":
            factor = args.target_frames / float(src_frames)
            chain.append(f"setpts={factor:.8f}*PTS")
            chain.append("minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1")
            chain.append(f"trim=start_frame=0:end_frame={args.target_frames}")
            chain.append("setpts=PTS-STARTPTS")
        elif args.retime_mode == "clone_tail":
            if args.target_frames < src_frames:
                chain.append(f"trim=start_frame=0:end_frame={args.target_frames}")
                chain.append("setpts=PTS-STARTPTS")
            else:
                pad_sec = (args.target_frames - src_frames + 12) / 24.0
                chain.append(f"tpad=stop_mode=clone:stop_duration={pad_sec:.4f}")
                chain.append(f"trim=start_frame=0:end_frame={args.target_frames}")
                chain.append("setpts=PTS-STARTPTS")

    if any([args.brightness != 0.0, args.contrast != 1.0, args.saturation != 1.0]):
        chain.append(
            f"eq=brightness={args.brightness:.4f}:contrast={args.contrast:.4f}:saturation={args.saturation:.4f}"
        )
    if args.blue_tint != 0.0:
        b = args.blue_tint
        chain.append(f"colorbalance=bs={b:.3f}:bm={b:.3f}:bh={b * 0.5:.3f}:rs={-b * 0.4:.3f}:rm={-b * 0.4:.3f}")
    if args.extra_vf:
        chain.append(args.extra_vf)
    chain.append("fps=24")
    chain.append("format=yuv420p")

    vf_full = ",".join(chain)
    assert_no_frame_blending(vf_full, args.retime_mode)

    out_path = args.out_dir.resolve() / out_name
    if args.dry_run:
        print(f"DRY RUN CONFORM:\n  input={src}\n  output={out_path}\n  vf={vf_full}")
        return 0

    args.out_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-i", str(src),
            "-vf", vf_full, "-an",
            "-c:v", "libx264", "-preset", "medium", "-crf", "16",
            "-pix_fmt", "yuv420p", "-r", "24", str(out_path),
        ],
        check=True,
    )

    v_out = json.loads(
        subprocess.check_output([
            "ffprobe", "-v", "error", "-count_frames", "-show_streams", "-of", "json", str(out_path),
        ]).decode()
    )
    vs_out = next(s for s in v_out["streams"] if s.get("codec_type") == "video")
    aud_out = [s for s in v_out["streams"] if s.get("codec_type") == "audio"]
    nf = int(vs_out.get("nb_read_frames") or 0)
    if (int(vs_out["width"]), int(vs_out["height"]), vs_out["r_frame_rate"], nf, len(aud_out)) != (
        1920, 1080, "24/1", args.target_frames, 0
    ):
        print(f"CONFORM QC FAIL: unexpected output stream parameters: {vs_out}", file=sys.stderr)
        return 1

    if args.extract_timing_guide:
        args.stems_dir.mkdir(parents=True, exist_ok=True)
        wav_path = args.stems_dir.resolve() / f"TIMING_GUIDE_ONLY_{args.beat}_{args.target_frames}f_48k24b.wav"
        tc_in = args.start_frame / 24.0
        dur_sec = args.target_frames / 24.0
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-ss", f"{tc_in:.4f}", "-t", f"{dur_sec:.6f}",
                "-i", str(src), "-vn", "-acodec", "pcm_s24le", "-ar", "48000", "-ac", "2", str(wav_path),
            ],
            check=False,
        )

    print(
        json.dumps(
            {
                "beat": args.beat,
                "output": str(out_path),
                "width": 1920,
                "height": 1080,
                "fps": "24/1",
                "frames": nf,
                "audio_streams": 0,
                "frame_blending_used": False,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
