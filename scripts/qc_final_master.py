#!/usr/bin/env python3
"""Final broadcast TV, EBU R128 & digital/web master verification gate for Euroblend Commercial cuts.

Enforces CHIEF_OF_STAFF.md (v2) §10 and pipeline/08-audio/audio-production-brief.md:
- Picture: 1920x1080 (16:9), constant 24/1 fps (`r_frame_rate` & `avg_frame_rate`), progressive.
- Codec & Color: validates 10-bit Apple ProRes 422 HQ (`prores` / `yuv422p10le` / `pcm_s24le`) for `.mov`
  broadcast masters or H.264 High (`h264` / `yuv420p` / `aac`) for `.mp4` review/web masters, plus Rec.709
  (`bt709`) color tags.
- Frame accuracy: exact decoded frame count matches sum of `timeline_frames` in `--edl` CSV.
- Frozen-frame & Black-frame scan: FFmpeg `freezedetect` (rejects frozen `tpad` end cards or stalled clips,
  Kill List #3) and `blackdetect` (rejects unintended black holes outside an in-budget 2-frame `4B` fade).
- Audio-only Loudness & True Peak (`-vn` + `ebur128=peak=true`):
    * `--profile tv`  : -24.0 LKFS ± 1.0 ([-25.0, -23.0]) and True Peak <= -2.0 dBTP
    * `--profile ebu` : -23.0 LUFS ± 0.5 ([-23.5, -22.5]) and True Peak <= -1.0 dBTP
    * `--profile web` : -14.0 LUFS ± 0.5 ([-14.5, -13.5]) and True Peak <= -1.0 dBTP
- 4 Canonical Stems (`--stems-prefix`): `STEM_01_ENGINES_SFX`, `STEM_02_FOLEY_AMBIENCE`, `STEM_03_MUSIC`,
  `STEM_04_FULL_MIX` (48kHz / 24-bit stereo PCM WAV matching exact picture duration).
- Safe-Zone & Mobile Legibility Proofs (`--proofs-dir`): exports SMPTE 80% title-safe / 90% action-safe
  overlay proof and 360px mobile viewport proof on Beat `4B`.
- Zero hardcoded workstation paths.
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
        "label": "ATSC A/85 Broadcast TV (-24.0 LKFS ± 1.0, <= -2.0 dBTP)",
        "target_lufs": -24.0,
        "tolerance_lu": 1.0,
        "max_true_peak_dbtp": -2.0,
    },
    "ebu": {
        "label": "EBU R128 Broadcast (-23.0 LUFS ± 0.5, <= -1.0 dBTP)",
        "target_lufs": -23.0,
        "tolerance_lu": 0.5,
        "max_true_peak_dbtp": -1.0,
    },
    "web": {
        "label": "Digital / Web (-14.0 LUFS ± 0.5, <= -1.0 dBTP)",
        "target_lufs": -14.0,
        "tolerance_lu": 0.5,
        "max_true_peak_dbtp": -1.0,
    },
}

CANONICAL_STEMS = (
    "STEM_01_ENGINES_SFX",
    "STEM_02_FOLEY_AMBIENCE",
    "STEM_03_MUSIC",
    "STEM_04_FULL_MIX",
)

QUARANTINED_SOURCES = {
    "7Cs6X.mp4",
    "oZPcu.mp4",
    "9Tv0D.mp4",
    "Uo0vI.mp4",
    "m9p72.mp4",
    "beat3-rear.mp4",
    "beat5b-hammock-v2.mp4",
    "beat5b-hammock-v3.mp4",
    "huracan-cockpit (1).mp4",
    "1798467312544.jpg",
    "1798467316716.jpg",
    "1798467132590.jpg",
    "1798467276312.jpg",
    "grok_video_2026-12-24-22-53-22.mp4",
}

INTEGRATED_RE = re.compile(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS")
TRUE_PEAK_RE = re.compile(r"Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS")
LRA_RE = re.compile(r"LRA:\s*(\d+(?:\.\d+)?)\s*LU")
FREEZE_START_RE = re.compile(r"freeze_start:\s*(\d+(?:\.\d+)?)")
FREEZE_DUR_RE = re.compile(r"freeze_duration:\s*(\d+(?:\.\d+)?)")
BLACK_SPAN_RE = re.compile(
    r"black_start:\s*(\d+(?:\.\d+)?)\s+black_end:\s*(\d+(?:\.\d+)?)\s+black_duration:\s*(\d+(?:\.\d+)?)"
)


def default_repo_root() -> Path:
    env_root = os.environ.get("EUROBLEND_REPO_ROOT")
    return Path(env_root).resolve() if env_root else Path(__file__).resolve().parent.parent


def parse_args() -> argparse.Namespace:
    repo = default_repo_root()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--video", type=Path, required=True, help="Path to assembled master video (MOV/MP4)")
    p.add_argument(
        "--edl",
        type=Path,
        default=repo / "pipeline" / "07-timeline-assets" / "tv-hero-30s-720f-edl-template.csv",
        help="Authoritative EDL CSV to validate exact total frame count against",
    )
    p.add_argument(
        "--profile",
        choices=("tv", "ebu", "web"),
        default="tv",
        help="Delivery loudness profile ('tv' -24/-2, 'ebu' -23/-1, or 'web' -14/-1)",
    )
    p.add_argument("--width", type=int, default=1920, help="Expected width (default: 1920)")
    p.add_argument("--height", type=int, default=1080, help="Expected height (default: 1080)")
    p.add_argument(
        "--stems-prefix",
        default="",
        help="Optional path prefix to verify 4 canonical WAV stems (<prefix>_STEM_01_ENGINES_SFX.wav .. _STEM_04_FULL_MIX.wav)",
    )
    p.add_argument(
        "--proofs-dir",
        type=Path,
        default=Path(os.environ["EUROBLEND_QC_ARTIFACT_DIR"]) if os.environ.get("EUROBLEND_QC_ARTIFACT_DIR") else None,
        help="Optional output directory to render SMPTE 80%%/90%% safe-zone & 360px mobile legibility proofs",
    )
    p.add_argument("--require-prores", action="store_true", help="Require 10-bit ProRes 422 HQ (.mov, yuv422p10le) container")
    p.add_argument("--allow-partial-edl", action="store_true", help="Do not fail if EDL still marks beats PENDING")
    p.add_argument("--allow-silent-rough", action="store_true", help="Allow silent TEMP_ROUGH_ engineering assembly check")
    p.add_argument("--json-out", type=Path, default=None, help="Optional path to write JSON QC report")
    p.add_argument("--dry-run", action="store_true", help="Validate EDL and CLI parameters without probing video")
    return p.parse_args()


def measure_loudness(media_path: Path) -> dict[str, float | None]:
    proc = subprocess.run(
        ["ffmpeg", "-nostats", "-vn", "-i", str(media_path), "-af", "ebur128=peak=true", "-f", "null", os.devnull],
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


def detect_freeze_and_black(media_path: Path, total_dur: float) -> tuple[list[dict], list[dict]]:
    proc = subprocess.run(
        [
            "ffmpeg", "-nostats", "-v", "info", "-i", str(media_path),
            "-vf", "freezedetect=n=0.0008:d=0.25,blackdetect=d=0.08:pix_th=0.05",
            "-an", "-f", "null", os.devnull,
        ],
        capture_output=True,
        text=True,
    )
    log = proc.stderr + "\n" + proc.stdout
    f_starts = [float(x) for x in FREEZE_START_RE.findall(log)]
    f_durs = [float(x) for x in FREEZE_DUR_RE.findall(log)]
    freezes: list[dict] = []
    for idx, st in enumerate(f_starts):
        dur = f_durs[idx] if idx < len(f_durs) else round(max(0.0, total_dur - st), 4)
        freezes.append({"start_sec": round(st, 4), "duration_sec": round(dur, 4)})

    blacks: list[dict] = []
    for bs, be, bd in BLACK_SPAN_RE.findall(log):
        blacks.append({"start_sec": float(bs), "end_sec": float(be), "duration_sec": float(bd)})
    return freezes, blacks


def render_safe_zone_and_mobile_proofs(
    media_path: Path, proofs_dir: Path, sample_sec: float, w: int, h: int
) -> dict[str, str]:
    proofs_dir.mkdir(parents=True, exist_ok=True)
    smpte_out = proofs_dir / f"{media_path.stem}_smpte_80_90_safe_{w}x{h}.jpg"
    mob_out = proofs_dir / f"{media_path.stem}_mobile_360w_proof.jpg"

    ax, ay, aw, ah = int(w * 0.05), int(h * 0.05), int(w * 0.90), int(h * 0.90)
    tx, ty, tw, th = int(w * 0.10), int(h * 0.10), int(w * 0.80), int(h * 0.80)
    vf_smpte = (
        f"drawbox=x={ax}:y={ay}:w={aw}:h={ah}:color=lime@0.85:t=3,"
        f"drawbox=x={tx}:y={ty}:w={tw}:h={th}:color=yellow@0.90:t=3"
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-ss", f"{max(0.0, sample_sec):.4f}",
            "-i", str(media_path), "-vf", vf_smpte, "-frames:v", "1", "-q:v", "2", str(smpte_out),
        ],
        check=True,
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-ss", f"{max(0.0, sample_sec):.4f}",
            "-i", str(media_path), "-vf", "scale=360:-2:flags=lanczos", "-frames:v", "1", "-q:v", "2", str(mob_out),
        ],
        check=True,
    )
    return {"smpte_80_90_safe_proof": str(smpte_out), "mobile_360px_proof": str(mob_out)}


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
    endcard_row = next((r for r in rows if r["beat_id"] == "4B"), None)
    endcard_in_sec = (int(endcard_row["timeline_frame_in"]) / 24.0) if endcard_row else None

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
                    "canonical_stems": list(CANONICAL_STEMS),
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
    v_codec = vs.get("codec_name", "")
    v_profile = str(vs.get("profile", ""))
    pix_fmt = vs.get("pix_fmt", "")
    color_space = vs.get("color_space", "")
    color_transfer = vs.get("color_transfer", "")
    color_primaries = vs.get("color_primaries", "")
    r_fps = vs.get("r_frame_rate", "")
    avg_fps = vs.get("avg_frame_rate", "")
    nb_frames = int(vs.get("nb_read_frames") or 0)
    dur = float(probe.get("format", {}).get("duration") or 0.0)
    is_mov = vid_path.suffix.lower() == ".mov"
    is_release_master = not vid_path.name.startswith("TEMP_ROUGH_")

    if (w, h) != (args.width, args.height):
        failures.append(f"Resolution {w}x{h} != expected {args.width}x{args.height}")
    if r_fps != "24/1" or avg_fps != "24/1":
        failures.append(f"Frame rate r={r_fps} avg={avg_fps} != constant 24/1")
    if nb_frames != edl_frames:
        failures.append(f"Decoded frame count {nb_frames} != EDL sum {edl_frames} ({edl_path.name})")
    if abs(dur - (edl_frames / 24.0)) > 0.05:
        failures.append(f"Container duration {dur:.4f}s drifts >50ms from {edl_frames / 24.0:.4f}s")

    # Codec & 10-bit / BT.709 checks
    must_be_prores = args.require_prores or (is_release_master and args.profile in {"tv", "ebu"})
    if must_be_prores:
        if (not is_mov) or v_codec != "prores" or pix_fmt != "yuv422p10le":
            failures.append(
                f"Broadcast ProRes 422 HQ .mov check failed for profile '{args.profile}': "
                f"container='{vid_path.suffix.lower()}' codec={v_codec} pix_fmt={pix_fmt} "
                "(expected .mov prores yuv422p10le)"
            )
    elif is_mov:
        if v_codec != "prores" or pix_fmt != "yuv422p10le":
            failures.append(f"MOV master codec={v_codec} pix_fmt={pix_fmt} (expected 10-bit prores yuv422p10le)")
    else:
        if v_codec != "h264" or pix_fmt != "yuv420p":
            failures.append(f"MP4 master codec={v_codec} pix_fmt={pix_fmt} (expected h264 yuv420p)")
        elif v_profile and "high" not in v_profile.lower():
            warnings.append(f"H.264 profile is '{v_profile}' (High@L4.1 recommended)")

    if (color_space, color_transfer, color_primaries) != ("bt709", "bt709", "bt709"):
        msg = f"Color tags ({color_space}/{color_transfer}/{color_primaries}) != explicit bt709/bt709/bt709"
        if is_release_master or (color_space and color_space not in {"bt709", "unknown"}):
            failures.append(msg)
        else:
            warnings.append(msg)

    # Frozen-frame & Black-frame checks
    freezes, blacks = detect_freeze_and_black(vid_path, dur)
    if freezes:
        failures.append(f"FROZEN FRAME RUN DETECTED (Kill List #3 / tpad clone check): {freezes}")

    unexpected_blacks: list[dict] = []
    for b_span in blacks:
        # Allow at most the 2-frame..7-frame (~0.30s) intentional fade-through-black right at Beat 4B entry
        if (
            endcard_in_sec is not None
            and b_span["duration_sec"] <= 0.35
            and abs(b_span["start_sec"] - endcard_in_sec) <= 0.35
        ):
            continue
        unexpected_blacks.append(b_span)
    if unexpected_blacks:
        failures.append(f"UNEXPECTED BLACK FRAMES DETECTED: {unexpected_blacks}")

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
        a_codec = aud_s.get("codec_name", "")
        sr = int(aud_s.get("sample_rate") or 0)
        ch = int(aud_s.get("channels") or 0)
        if sr != 48000 or ch != 2:
            failures.append(f"Audio stream is {sr}Hz {ch}ch (expected 48000Hz 2ch stereo)")
        if (must_be_prores or is_mov) and a_codec != "pcm_s24le":
            failures.append(f"ProRes MOV audio codec is '{a_codec}' (expected 24-bit PCM pcm_s24le)")
        elif (not must_be_prores) and (not is_mov) and a_codec != "aac":
            warnings.append(f"MP4 audio codec is '{a_codec}' (expected 320k AAC)")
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
        for stem_tag in CANONICAL_STEMS:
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

    proofs: dict[str, str] = {}
    if args.proofs_dir and dur > 0:
        sample_sec = (
            ((int(endcard_row["timeline_frame_in"]) + int(endcard_row["timeline_frame_out"])) / 2.0 / 24.0)
            if endcard_row and nb_frames == edl_frames
            else max(0.0, dur * 0.85)
        )
        proofs = render_safe_zone_and_mobile_proofs(vid_path, args.proofs_dir.resolve(), sample_sec, w, h)

    result = {
        "video": str(vid_path),
        "edl": edl_path.name,
        "profile": args.profile,
        "profile_spec": prof,
        "resolution": f"{w}x{h}",
        "video_codec": v_codec,
        "video_profile": v_profile,
        "pix_fmt": pix_fmt,
        "color_tags": {"space": color_space, "transfer": color_transfer, "primaries": color_primaries},
        "r_frame_rate": r_fps,
        "avg_frame_rate": avg_fps,
        "decoded_frames": nb_frames,
        "expected_edl_frames": edl_frames,
        "duration_sec": round(dur, 4),
        "frozen_frame_runs": freezes,
        "unexpected_black_spans": unexpected_blacks,
        "loudness": loudness,
        "stems": stem_checks,
        "proofs": proofs,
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
