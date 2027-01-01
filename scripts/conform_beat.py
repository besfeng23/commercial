#!/usr/bin/env python3
"""Portable non-destructive beat conformer for Euroblend Commercial cuts.

Conforms a verified source clip window to exact 1920x1080 24/1 fps Rec.709 (`bt709`) silent picture (-an):
- HARD BAN on frame-blending retimes (`mi_mode=blend`, `tblend`, `framerate` blend) AND frozen-frame
  tail cloning (`tpad=stop_mode=clone`, `tpad`) per CHIEF_OF_STAFF.md §8 Anti-AI Kill List #3 & #4.
- Aspect-true 16:9 center-crop (`crop='trunc(min(iw,ih*16/9)/2)*2':'trunc(min(ih,iw*9/16)/2)*2'`)
  BEFORE `scale=1920:1080:flags=lanczos` so non-16:9 sources (such as 1280x704 `rear-lock.mp4`) are
  never stretched vertically.
- Enforces the Owner resolution floor:
    * Sub-720p sources (`< 1280x720`) are HARD BANNED, with ONE narrow SHA-locked legacy exception
      solely for `rear-lock.mp4` (`1280x704`, sha256 `66767f9b...`) when `--allow-sub1080p-source`
      is passed, explicitly flagging it as `LEGACY_704P_EXCEPTION_NEEDS_OWNER_1X_APPROVAL`.
    * Every legacy 1280x720 source requires `--allow-sub1080p-source` and is explicitly flagged as
      `UPSCALED_720P_NEEDS_OWNER_1X_APPROVAL` in stderr, stdout JSON, and `.conform.json`.
- Supports both 10-bit Apple ProRes 422 HQ (`.mov`, `--format prores`) and H.264 CRF 16 (`.mp4`)
  with explicit `bt709` color primaries, transfer, and colorspace metadata.
- Strips 100% of raw source audio (-an) on picture segments; optional `--extract-timing-guide`
  extracts the exact `src_frames / 24.0` source window duration with `check=True`.
- Writes `<output>.conform.json` recording `source_frame_in` / `source_frame_out` so `assemble_master.py`
  never trims a finished segment twice. Zero hardcoded workstation paths.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

REAR_LOCK_LEGACY_EXCEPTION_NAME = "rear-lock.mp4"
REAR_LOCK_LEGACY_EXCEPTION_SHA256 = "66767f9b63dc70890b9fb0207625564f01b795465e5e8b5eb339658b9b436a3b"

BANNED_FILTER_PATTERNS = (
    re.compile(r"mi_mode\s*=\s*blend", re.IGNORECASE),
    re.compile(r"\btblend\b", re.IGNORECASE),
    re.compile(r"\bblend\s*=", re.IGNORECASE),
    re.compile(r"\bframerate\b", re.IGNORECASE),
    re.compile(r"\btpad\b", re.IGNORECASE),
    re.compile(r"stop_mode\s*=\s*clone", re.IGNORECASE),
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
    "huracan-cockpit (1).mp4",
    "grok_video_2026-12-24-22-53-22.mp4",
}


def default_repo_root() -> Path:
    env_root = os.environ.get("EUROBLEND_REPO_ROOT")
    return Path(env_root).resolve() if env_root else Path(__file__).resolve().parent.parent


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def assert_no_banned_filters(filter_expr: str, retime_mode: str) -> None:
    if retime_mode.lower() in {"blend", "clone_tail", "tpad"}:
        raise ValueError(f"ANTI-AI KILL LIST VIOLATION: retime mode '{retime_mode}' is strictly banned.")
    for pat in BANNED_FILTER_PATTERNS:
        if pat.search(filter_expr):
            raise ValueError(
                f"ANTI-AI KILL LIST VIOLATION: banned blend/clone filter matched '{pat.pattern}' in '{filter_expr}'."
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
    p.add_argument("--beat", required=True, help="Beat ID (e.g. 0A, 0B, 1_v10, 2A_v2, 2C-ext_v2, 2C-cab-A, 3A_v1)")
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
        choices=("none", "mci"),
        default="none",
        help="Retime strategy when source-frames != target-frames ('none' or 'mci' optical flow; blend & tpad clone are banned)",
    )
    p.add_argument(
        "--format",
        choices=("auto", "mp4", "prores"),
        default="auto",
        help="Output container/codec: 'mp4' (H.264 CRF 16) or 'prores' (10-bit ProRes 422 HQ .mov)",
    )
    p.add_argument("--output", default="", help="Output filename (defaults to TEMP_ROUGH_<beat>_graded_<frames>f_1080p24.<mp4|mov>)")
    p.add_argument("--out-dir", type=Path, default=default_fin, help="Output directory (or EUROBLEND_FINISHED_DIR)")
    p.add_argument("--stems-dir", type=Path, default=default_stems, help="Timing guide WAV directory (or EUROBLEND_STEMS_DIR)")
    p.add_argument("--legacy-segment-name", action="store_true", help="Allow non-TEMP_ROUGH_ filename for legacy segment slots")
    p.add_argument(
        "--allow-sub1080p-source",
        action="store_true",
        help="Allow legacy 1280x720 Category B source (plus narrow SHA-verified rear-lock.mp4 1280x704 exception), flagged for Owner 1x approval",
    )
    p.add_argument("--brightness", type=float, default=0.0, help="FFmpeg eq brightness adjustment")
    p.add_argument("--contrast", type=float, default=1.0, help="FFmpeg eq contrast adjustment")
    p.add_argument("--saturation", type=float, default=1.0, help="FFmpeg eq saturation adjustment")
    p.add_argument("--blue-tint", type=float, default=0.0, help="Storm slate-blue shadow/midtone balance (0.0 to 0.10)")
    p.add_argument("--extra-vf", default="", help="Optional additional FFmpeg video filter (checked against blend/tpad ban)")
    p.add_argument("--extract-timing-guide", action="store_true", help="Extract timing-only 48kHz/24-bit guide WAV (never used in mix)")
    p.add_argument("--dry-run", action="store_true", help="Validate inputs and print FFmpeg filter chain without encoding")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    src = args.input.resolve()
    if args.target_frames <= 0 or args.start_frame < 0:
        print("BLOCKED: --target-frames must be > 0 and --start-frame >= 0", file=sys.stderr)
        return 2

    out_fmt = (
        ("prores" if args.output.lower().endswith(".mov") else "mp4")
        if args.format == "auto"
        else args.format
    )
    ext = ".mov" if out_fmt == "prores" else ".mp4"
    src_frames = args.source_frames if args.source_frames > 0 else args.target_frames
    out_name = args.output or f"TEMP_ROUGH_{args.beat}_graded_{args.target_frames}f_1080p24{ext}"
    if not args.legacy_segment_name and not out_name.startswith("TEMP_ROUGH_"):
        print(
            f"BLOCKED: output filename '{out_name}' must start with TEMP_ROUGH_ (CHIEF_OF_STAFF.md HS-7)",
            file=sys.stderr,
        )
        return 2

    if src.name in QUARANTINED_BASENAMES or src.name.lower().startswith("grok_video"):
        print(f"BLOCKED: '{src.name}' is in the Chief of Staff §6.2 quarantine register.", file=sys.stderr)
        return 1

    try:
        assert_no_banned_filters(args.extra_vf, args.retime_mode)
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

    src_sha256 = sha256_file(src)
    probe_all = json.loads(
        subprocess.check_output([
            "ffprobe", "-v", "error", "-count_frames", "-show_streams", "-of", "json", str(src),
        ]).decode()
    )
    v_stream = next((s for s in probe_all.get("streams", []) if s.get("codec_type") == "video"), None)
    a_streams = [s for s in probe_all.get("streams", []) if s.get("codec_type") == "audio"]
    if v_stream is None:
        print(f"BLOCKED: no video stream in {src}", file=sys.stderr)
        return 1

    sw, sh = int(v_stream["width"]), int(v_stream["height"])
    total_src_frames = int(v_stream.get("nb_read_frames") or 0)
    if total_src_frames > 0 and (args.start_frame + src_frames) > total_src_frames:
        print(
            f"BLOCKED: requested source window {args.start_frame}..{args.start_frame + src_frames - 1} "
            f"exceeds total source frames ({total_src_frames})",
            file=sys.stderr,
        )
        return 1

    warnings: list[str] = []
    upscaled_needs_owner_1x = False
    is_rear_lock_704p_exception = False

    if sw < 1280 or sh < 720:
        is_exact_rear_lock = (
            src.name == REAR_LOCK_LEGACY_EXCEPTION_NAME
            and src_sha256 == REAR_LOCK_LEGACY_EXCEPTION_SHA256
            and (sw, sh) == (1280, 704)
        )
        if not is_exact_rear_lock:
            print(
                f"BLOCKED: source resolution {sw}x{sh} fails absolute 720p floor; sub-720p upscales are banned "
                "(CHIEF_OF_STAFF.md §8 Kill #2).",
                file=sys.stderr,
            )
            return 1
        if not args.allow_sub1080p_source:
            print(
                "BLOCKED: rear-lock.mp4 (1280x704) requires --allow-sub1080p-source to invoke its narrow "
                "single-clip legacy exception pending Owner 1x approval.",
                file=sys.stderr,
            )
            return 1
        is_rear_lock_704p_exception = True
        upscaled_needs_owner_1x = True
        w_msg = (
            f"LEGACY_704P_EXCEPTION_NEEDS_OWNER_1X_APPROVAL: '{src.name}' (1280x704, sha256={src_sha256[:16]}...) "
            "permitted ONLY as a narrow single-clip legacy exception (16:9 center-cropped to 1250x704 before "
            "1920x1080 Lanczos scale); requires Owner 1x HS-5 approval before entering any broadcast master."
        )
        warnings.append(w_msg)
        print(f"WARN [{w_msg}]", file=sys.stderr)
    elif sw < 1920 or sh < 1080:
        if not args.allow_sub1080p_source:
            print(
                f"BLOCKED: source resolution {sw}x{sh} is below 1920x1080 "
                "(pass --allow-sub1080p-source for legacy 720p sources subject to Owner 1x HS-5 approval).",
                file=sys.stderr,
            )
            return 1
        upscaled_needs_owner_1x = True
        w_msg = (
            f"UPSCALED_720P_NEEDS_OWNER_1X_APPROVAL: legacy source '{src.name}' ({sw}x{sh}) upscaled to "
            "1920x1080; requires Owner 1x HS-5 approval before entering any broadcast master."
        )
        warnings.append(w_msg)
        print(f"WARN [{w_msg}]", file=sys.stderr)

    # Extra input frames fed only to optical-flow mci so the last output frame never stalls, then trimmed exact.
    mci_extra = 0
    if src_frames != args.target_frames:
        if args.retime_mode == "none":
            print(
                f"BLOCKED: source-frames ({src_frames}) != target-frames ({args.target_frames}) requires --retime-mode mci "
                "(tpad=stop_mode=clone and mi_mode=blend are banned).",
                file=sys.stderr,
            )
            return 2
        if total_src_frames > 0:
            mci_extra = min(2, max(0, total_src_frames - (args.start_frame + src_frames)))

    end_excl = args.start_frame + src_frames + mci_extra
    pix_fmt = "yuv422p10le" if out_fmt == "prores" else "yuv420p"

    # Center-crop to exact even-pixel 16:9 BEFORE scaling to 1920x1080 so non-16:9 clips are never stretched.
    crop_16x9 = "crop='trunc(min(iw\\,ih*16/9)/2)*2':'trunc(min(ih\\,iw*9/16)/2)*2'"
    chain = [
        f"trim=start_frame={args.start_frame}:end_frame={end_excl}",
        "setpts=PTS-STARTPTS",
        crop_16x9,
        "scale=1920:1080:flags=lanczos",
    ]

    if src_frames != args.target_frames and args.retime_mode == "mci":
        factor = args.target_frames / float(src_frames)
        chain.append(f"setpts={factor:.8f}*PTS")
        chain.append("minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1")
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
    chain.append(f"format={pix_fmt}")

    vf_full = ",".join(chain)
    assert_no_banned_filters(vf_full, args.retime_mode)

    out_path = args.out_dir.resolve() / out_name
    if args.dry_run:
        print(
            f"DRY RUN CONFORM:\n  input={src} ({sw}x{sh})\n  output={out_path} ({out_fmt})\n"
            f"  source_window={args.start_frame}..{args.start_frame + src_frames - 1} ({src_frames}f -> {args.target_frames}f)\n"
            f"  upscaled_needs_owner_1x_approval={upscaled_needs_owner_1x}\n  vf={vf_full}"
        )
        return 0

    args.out_dir.mkdir(parents=True, exist_ok=True)
    bt709_flags = [
        "-color_primaries", "bt709",
        "-color_trc", "bt709",
        "-colorspace", "bt709",
        "-color_range", "tv",
    ]
    if out_fmt == "prores":
        enc_flags = ["-c:v", "prores_ks", "-profile:v", "3", "-vendor", "apl0", "-pix_fmt", "yuv422p10le", "-r", "24", *bt709_flags]
    else:
        enc_flags = [
            "-c:v", "libx264", "-profile:v", "high", "-level:v", "4.1",
            "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "24", *bt709_flags,
        ]

    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vf", vf_full, "-an", *enc_flags, str(out_path)],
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

    guide_wav_out = None
    if args.extract_timing_guide:
        if not a_streams:
            print(f"BLOCKED: --extract-timing-guide requested, but '{src.name}' has no audio stream.", file=sys.stderr)
            return 1
        args.stems_dir.mkdir(parents=True, exist_ok=True)
        wav_path = args.stems_dir.resolve() / f"TIMING_GUIDE_ONLY_{args.beat}_{src_frames}f_48k24b.wav"
        tc_in = args.start_frame / 24.0
        dur_sec = src_frames / 24.0
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error",
                "-ss", f"{tc_in:.6f}", "-t", f"{dur_sec:.6f}",
                "-i", str(src), "-vn", "-acodec", "pcm_s24le", "-ar", "48000", "-ac", "2", str(wav_path),
            ],
            check=True,
        )
        guide_wav_out = str(wav_path)

    conform_meta = {
        "beat": args.beat,
        "output": str(out_path),
        "format": out_fmt,
        "codec": vs_out.get("codec_name"),
        "pix_fmt": vs_out.get("pix_fmt"),
        "color_space": vs_out.get("color_space"),
        "width": 1920,
        "height": 1080,
        "fps": "24/1",
        "frames": nf,
        "source_file": src.name,
        "source_sha256": src_sha256,
        "source_resolution": f"{sw}x{sh}",
        "source_frame_in": args.start_frame,
        "source_frame_out": args.start_frame + src_frames - 1,
        "source_frames_extracted": src_frames,
        "audio_streams": 0,
        "timing_guide_wav": guide_wav_out,
        "frame_blending_used": False,
        "tpad_clone_used": False,
        "upscaled_needs_owner_1x_approval": upscaled_needs_owner_1x,
        "legacy_704p_narrow_exception": is_rear_lock_704p_exception,
        "warnings": warnings,
    }
    sidecar_path = out_path.with_suffix(out_path.suffix + ".conform.json")
    sidecar_path.write_text(json.dumps(conform_meta, indent=2) + "\n")

    print(json.dumps(conform_meta, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
