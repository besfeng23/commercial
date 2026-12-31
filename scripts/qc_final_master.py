#!/usr/bin/env python3
"""Final broadcast TV & digital/web master verification gate for Euroblend Commercial cuts.

Enforces CHIEF_OF_STAFF.md (v2) §10 and pipeline/08-audio/audio-production-brief.md:
- Picture: 1920x1080 (16:9), constant 24/1 fps (r_frame_rate & avg_frame_rate), progressive.
- Frame accuracy: exact decoded frame count matches sum of `timeline_frames` in `--edl` CSV.
- EDL readiness: checks for any remaining PENDING beats or quarantined sources (`7Cs6X.mp4`, Grok clips, etc.).
- Loudness & True Peak via FFmpeg `ebur128=peak=true`:
    * `--profile tv`  : -24.0 LKFS ± 1.0 ([-25.0, -23.0]) and True Peak <= -2.0 dBTP
    * `--profile web` : -14.0 LUFS ± 0.5 ([-14.5, -13.5]) and True Peak <= -1.0 dBTP
- Audio policy: rejects silent cuts unless `--allow-silent-rough` is explicitly passed for engineering picture checks;
  optionally verifies the 4 discrete 48kHz/24-bit stereo WAV stems via `--stems-prefix`.
- Zero hardcoded workstation paths.

Exit codes:
  0 = all checks passed for selected delivery profile
  1 = one or more broadcast/loudness/frame-count checks failed
  2 = missing input file or required CLI tool
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

PROFILES = {
    "tv": {
        "label": "Broadcast TV (-24.0 LKFS ± 1.0, <= -2.0 dBTP)",
        "target_lufs": -24.0,
        "tolerance_lu": 1.0,
        "max_true_peak_dbtp": -2.0,
    },
    "web": {
        "label": "Digital / Web (-14.0 LUFS ± 0.5, <= -1.0 dBTP)",
        "target_lufs": -14.0,
        "tolerance_lu": 0.5,
        "max_true_peak_dbtp": -1.0,
    },
}

QUARANTINED_SOURCES = {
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

INTEGRATED_RE = re.compile(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS")
TRUE_PEAK_RE = re.compile(r"Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS")
LRA_RE = re.compile(r"LRA:\s*(\d+(?:\.\d+)?)\s*LU")


def default_repo_root() -> Path:
    env_root = os.environ.get("EUROBLEND_REPO_ROOT")
    return Path(env_root).resolve() if env_root else Path(__file__).resolve().parent.parent


def parse_args() -> argparse.Namespace:
    repo = default_repo_root()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--video", type=Path, required=True, help="Path to assembled master video (MP4/MOV)")
    p.add_argument(
        "--edl",
        type=Path,
        default=repo / "pipeline" / "07-timeline-assets" / "tv-hero-30s-720f-edl-template.csv",
        help="Authoritative EDL CSV to validate exact total frame count against",
    )
    p.add_argument("--profile", choices=("tv", "web"), default="tv", help="Delivery loudness profile ('tv' or 'web')")
    p.add_argument("--width", type=int, default=1920, help="Expected width (default: 1920)")
    p.add_argument("--height", type=int, default=1080, help="Expected height (default: 1080)")
    p.add_argument(
        "--stems-prefix",
        default="",
        help="Optional path prefix to verify 4 discrete WAV stems (<prefix>_STEM1_VO.wav .. _STEM4_AMBIENCE.wav)",
    )
    p.add_argument("--allow-partial-edl", action="store_true", help="Do not fail if EDL still marks beats PENDING")
    p.add_argument("--allow-silent-rough", action="store_true", help="Allow silent TEMP_ROUGH_ engineering assembly check")
    p.add_argument("--json-out", type=Path, default=None, help="Optional path to write JSON QC report")
    p.add_argument("--dry-run", action="store_true", help="Validate EDL and CLI parameters without probing video")
    return p.parse_args()


def measure_loudness(media_path: Path) -> dict[str, float | None]:
    proc = subprocess.run(
        ["ffmpeg", "-nostats", "-i", str(media_path), "-af", "ebur128=peak=true", "-f", "null", os.devnull],
        capture_output=True,
        text=True,
    )
    log = proc.stderr + "\n" + proc.stdout
    i_matches = INTEGRATED_RE.findall(log)
    tp_matches = TRUE_PEAK_RE.findall(log)
    lra_matches = LRA_RE.findall(log)
    return {
        "integrated_lufs": float(i_matches[-1]) if i_matches else None,
        "true_peak_dbtp": float(tp_matches[-1]) if tp_matches else None,
        "lra_lu": float(lra_matches[-1]) if lra_matches else None,
    }


def main() -> int:
    args = parse_args()
    edl_path = args.edl.resolve()
    if not edl_path.is_file():
        print(f"BLOCKED: EDL CSV not found: {edl_path}", file=sys.stderr)
        return 2

    with edl_path.open(newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        print(f"BLOCKED: EDL CSV is empty: {edl_path}", file=sys.stderr)
        return 2

    edl_frames = sum(int(r["timeline_frames"]) for r in rows)
    pending_beats = [r["beat_id"] for r in rows if r["selected_source_file"].startswith("PENDING")]
    quarantined_beats = [
        f"{r['beat_id']} ({r['selected_source_file']})"
        for r in rows
        if (not r["selected_source_file"].startswith("PENDING"))
        and (Path(r["selected_source_file"]).name in QUARANTINED_SOURCES or r["selected_source_file"] in QUARANTINED_SOURCES)
    ]
    prof = PROFILES[args.profile]

    if args.dry_run:
        print(
            json.dumps(
                {
                    "dry_run": True,
                    "edl": edl_path.name,
                    "expected_frames": edl_frames,
                    "expected_duration_sec": round(edl_frames / 24.0, 4),
                    "profile": args.profile,
                    "profile_spec": prof,
                    "pending_beats": pending_beats,
                    "quarantined_beats": quarantined_beats,
                },
                indent=2,
            )
        )
        return 0

    vid_path = args.video.resolve()
    if not vid_path.is_file():
        print(f"BLOCKED: video file not found: {vid_path}", file=sys.stderr)
        return 2
    for tool in ("ffmpeg", "ffprobe"):
        if shutil.which(tool) is None:
            print(f"BLOCKED: required tool '{tool}' not found on PATH", file=sys.stderr)
            return 2

    probe = json.loads(
        subprocess.check_output([
            "ffprobe", "-v", "error", "-count_frames", "-show_streams", "-show_format", "-of", "json", str(vid_path),
        ]).decode()
    )
    vs = next((s for s in probe.get("streams", []) if s.get("codec_type") == "video"), None)
    aud_s = next((s for s in probe.get("streams", []) if s.get("codec_type") == "audio"), None)
    if vs is None:
        print(f"QC FAIL: no video stream in {vid_path}", file=sys.stderr)
        return 1

    failures: list[str] = []
    warnings: list[str] = []

    w, h = int(vs.get("width", 0)), int(vs.get("height", 0))
    r_fps = vs.get("r_frame_rate", "")
    avg_fps = vs.get("avg_frame_rate", "")
    nb_frames = int(vs.get("nb_read_frames") or 0)
    dur = float(probe.get("format", {}).get("duration") or 0.0)

    if (w, h) != (args.width, args.height):
        failures.append(f"Resolution {w}x{h} != expected {args.width}x{args.height}")
    if r_fps != "24/1" or avg_fps != "24/1":
        failures.append(f"Frame rate r={r_fps} avg={avg_fps} != constant 24/1")
    if nb_frames != edl_frames:
        failures.append(f"Decoded frame count {nb_frames} != EDL sum {edl_frames} ({edl_path.name})")
    if abs(dur - (edl_frames / 24.0)) > 0.05:
        failures.append(f"Container duration {dur:.4f}s drifts >50ms from {edl_frames / 24.0:.4f}s")

    if quarantined_beats:
        failures.append(f"Quarantined source(s) bound in EDL: {', '.join(quarantined_beats)}")
    if pending_beats and not args.allow_partial_edl:
        failures.append(f"EDL still has PENDING beat(s): {', '.join(pending_beats)}")

    loudness = {"integrated_lufs": None, "true_peak_dbtp": None, "lra_lu": None}
    if aud_s is None:
        if args.allow_silent_rough and vid_path.name.startswith("TEMP_ROUGH_"):
            warnings.append("Silent TEMP_ROUGH_ assembly permitted by --allow-silent-rough (never send silent cut to owner).")
        else:
            failures.append("SILENT CUT FORBIDDEN: no audio stream present (CHIEF_OF_STAFF.md Gate G5 / §8 #10).")
    else:
        sr = int(aud_s.get("sample_rate") or 0)
        ch = int(aud_s.get("channels") or 0)
        if sr != 48000 or ch != 2:
            failures.append(f"Audio stream is {sr}Hz {ch}ch (expected 48000Hz 2ch stereo)")
        loudness = measure_loudness(vid_path)
        i_lufs = loudness["integrated_lufs"]
        tp = loudness["true_peak_dbtp"]
        lo = prof["target_lufs"] - prof["tolerance_lu"]
        hi = prof["target_lufs"] + prof["tolerance_lu"]
        if i_lufs is None or not (lo <= i_lufs <= hi):
            failures.append(
                f"Integrated loudness {i_lufs} LUFS outside {args.profile.upper()} target [{lo:.1f}, {hi:.1f}]"
            )
        if tp is None or tp > prof["max_true_peak_dbtp"]:
            failures.append(
                f"True peak {tp} dBTP exceeds {args.profile.upper()} ceiling {prof['max_true_peak_dbtp']:.1f} dBTP"
            )

    stem_checks: dict[str, str] = {}
    if args.stems_prefix:
        for stem_tag in ("STEM1_VO", "STEM2_FOLEY_SFX", "STEM3_SCORE", "STEM4_AMBIENCE"):
            sp = Path(f"{args.stems_prefix}_{stem_tag}.wav")
            if not sp.is_file():
                failures.append(f"Missing required 48kHz/24-bit stem: {sp}")
                stem_checks[stem_tag] = "MISSING"
                continue
            s_probe = json.loads(
                subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(sp)]).decode()
            )
            sa = next((s for s in s_probe.get("streams", []) if s.get("codec_type") == "audio"), {})
            s_dur = float(s_probe.get("format", {}).get("duration") or 0.0)
            if (sa.get("codec_name"), int(sa.get("sample_rate", 0)), int(sa.get("channels", 0))) != ("pcm_s24le", 48000, 2):
                failures.append(f"Stem {sp.name} is not 48kHz 24-bit stereo PCM ({sa})")
                stem_checks[stem_tag] = "SPEC_FAIL"
            elif abs(s_dur - (edl_frames / 24.0)) > 0.05:
                failures.append(f"Stem {sp.name} duration {s_dur:.4f}s != picture {edl_frames / 24.0:.4f}s")
                stem_checks[stem_tag] = "DURATION_FAIL"
            else:
                stem_checks[stem_tag] = "PASS"

    result = {
        "video": str(vid_path),
        "edl": edl_path.name,
        "profile": args.profile,
        "profile_spec": prof,
        "resolution": f"{w}x{h}",
        "r_frame_rate": r_fps,
        "avg_frame_rate": avg_fps,
        "decoded_frames": nb_frames,
        "expected_edl_frames": edl_frames,
        "duration_sec": round(dur, 4),
        "loudness": loudness,
        "stems": stem_checks,
        "warnings": warnings,
        "failures": failures,
        "verdict": "FAIL" if failures else "PASS",
    }

    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(result, indent=2) + "\n")

    print(json.dumps(result, indent=2))
    if failures:
        for err in failures:
            print(f"MASTER QC FAIL: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
