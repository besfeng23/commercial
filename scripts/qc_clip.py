#!/usr/bin/env python3
"""Portable per-shot technical & Anti-AI pre-QC inspector for Euroblend Commercial cuts.

Validates any candidate or Google Flow exported clip against CHIEF_OF_STAFF.md (v2):
- Quarantined filename / duplicate blocklist check (with accurate Mission 01 telemetry descriptions).
- Resolution policy:
    * Hero/Flow takes default to >= 1920x1080 (`--min-width 1920 --min-height 1080`).
    * With `--allow-legacy-sub1080p`, sub-720p clips remain HARD BANNED except the single SHA-locked
      `rear-lock.mp4` (`1280x704`) legacy exception, and every sub-1080p clip is explicitly flagged
      `UPSCALED_NEEDS_OWNER_1X_APPROVAL`.
- Signal telemetry via FFmpeg signalstats + blackdetect: YAVG/YMIN/YMAX/UAVG/VAVG/SATAVG, YDIF jump-cut
  detector (>22.0), frozen-frame detector (internal YDIF < 0.08 runs >= 6f), black-frame detector, and TOUT.
- Generates optional 4x4 timecode contact sheet, 0.5s full-resolution inspection frames burning TRUE source
  frame numbers (`drawtext` evaluated BEFORE `select='not(mod(n,step))'`), optional SMPTE 80%/90% + 360px
  mobile proofs (`--smpte-proof`), and `.meta.json` provenance sidecar.
- `--dry-run` executes before requiring `ffmpeg`/`ffprobe` on PATH so CI runners without FFmpeg succeed.
- Zero hardcoded workstation paths.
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
from datetime import datetime, timezone
from pathlib import Path

REAR_LOCK_LEGACY_EXCEPTION_NAME = "rear-lock.mp4"
REAR_LOCK_LEGACY_EXCEPTION_SHA256 = "66767f9b63dc70890b9fb0207625564f01b795465e5e8b5eb339658b9b436a3b"

QUARANTINED_FILES = {
    "7Cs6X.mp4": "752x416 sub-720p 2.6x upscale (violates Chief of Staff §8 Kill #2 resolution floor)",
    "oZPcu.mp4": "752x416 sub-720p + red hood sliver vehicle color mismatch",
    "9Tv0D.mp4": "752x416 sub-720p + dual-wrist watches + internal jump cuts",
    "Uo0vI.mp4": "736x416 sub-720p low-res two-car wet-bend rear chase (precursor to rear-lock.mp4) with +3.5 dBTP clipped audio",
    "m9p72.mp4": "736x416 sub-720p + hallucinated Huracan rear plate (EIVE) + +0.2 dBTP clipped audio",
    "beat3-rear.mp4": "1280x704 wrong truck identity (Ford F-150 Raptor instead of topo Hilux camper) + sub-720p height",
    "beat5b-hammock-v2.mp4": "Unmotivated posed toast grin alternate (superseded by beat5b-hammock.mp4)",
    "beat5b-hammock-v3.mp4": "Solid-purple mug continuity mismatch",
    "huracan-cockpit (1).mp4": "Byte-identical duplicate blob of huracan-cockpit.mp4 (quarantined from timeline binding)",
    "1798467312544.jpg": "Blank white Porsche rear plate (missing EVE)",
    "1798467316716.jpg": "Duplicate blank white Porsche rear plate (missing EVE)",
    "1798467132590.jpg": "Byte-identical duplicate blob of 1798467116826.jpg (use canonical path only)",
    "1798467276312.jpg": "Byte-identical duplicate blob of 1798467116826.jpg (use canonical path only)",
    "grok_video_2026-12-24-22-53-22.mp4": "Unrelated 1088x800 indoor clip + Grok media quarantine (TOOL_ROLES.md Lane 5)",
}

BENCHMARK_STORM = {"YAVG": 57.50, "UAVG": 136.50, "VAVG": 120.50}
BLACK_SPAN_RE = re.compile(
    r"black_start:\s*(\d+(?:\.\d+)?)\s+black_end:\s*(\d+(?:\.\d+)?)\s+black_duration:\s*(\d+(?:\.\d+)?)"
)


def default_repo_root() -> Path:
    env_root = os.environ.get("EUROBLEND_REPO_ROOT")
    return Path(env_root).resolve() if env_root else Path(__file__).resolve().parent.parent


def find_monospace_font() -> str | None:
    candidates = [
        os.environ.get("EUROBLEND_FONT_PATH", ""),
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/System/Library/Fonts/Menlo.ttc",
    ]
    for c in candidates:
        if c and Path(c).is_file():
            return c
    return None


def parse_args() -> argparse.Namespace:
    repo = default_repo_root()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--file", type=Path, required=True, help="Path to input video clip (MP4/MOV)")
    p.add_argument("--beat", required=True, help="Beat ID (e.g. 0A, 0B, 1_v10, 2A_v2, 2C-ext_v2, 2C-cab-A, 3A_v1)")
    p.add_argument("--production-id", default="", help="Production shot code (e.g. CUTA-3A-SUMMIT)")
    p.add_argument("--stage-as", default="", help="Optional canonical filename to stage under pipeline/03-ai-generated-footage/")
    p.add_argument("--model", default="Veo 3.1", help="Generation model used (default: Veo 3.1)")
    p.add_argument("--workflow", default="Video -> Ingredients", help="Flow workflow mode")
    p.add_argument("--rendered-res", default="1920x1080", help="Native pre-upscale rendered resolution (e.g. 1920x1080 or 1280x720)")
    p.add_argument("--credit-cost", type=int, default=0, help="Displayed Flow credit cost for this run")
    p.add_argument("--balance-before", type=int, default=-1, help="Displayed Flow credit balance before run")
    p.add_argument("--balance-after", type=int, default=-1, help="Displayed Flow credit balance after run")
    p.add_argument("--ref", action="append", default=[], metavar="FILE[:SHA256]", help="Reference image attached (repeatable)")
    p.add_argument("--min-width", type=int, default=1920, help="Minimum required width for new clips (default: 1920)")
    p.add_argument("--min-height", type=int, default=1080, help="Minimum required height for new clips (default: 1080)")
    p.add_argument(
        "--allow-legacy-sub1080p",
        action="store_true",
        help="Apply Owner legacy Category B rule (>=1280x720 + narrow SHA-verified rear-lock.mp4 1280x704 exception, flagged for Owner 1x)",
    )
    p.add_argument("--fps", default="24/1", help="Expected constant frame rate rational string (default: 24/1)")
    p.add_argument("--extract-step", type=int, default=12, help="Frame interval for full-res still extraction (default: 12 = 0.5s)")
    p.add_argument("--no-stills", action="store_true", help="Skip contact-sheet and frame extraction")
    p.add_argument("--smpte-proof", action="store_true", help="Export SMPTE 80%%/90%% safe-zone & 360px mobile legibility proofs")
    p.add_argument("--write-meta", action="store_true", help="Write .meta.json provenance sidecar next to target clip")
    p.add_argument(
        "--artifact-dir",
        type=Path,
        default=Path(os.environ["EUROBLEND_QC_ARTIFACT_DIR"]) if os.environ.get("EUROBLEND_QC_ARTIFACT_DIR") else None,
        help="Optional directory to mirror contact sheet & proofs for review (or set EUROBLEND_QC_ARTIFACT_DIR)",
    )
    p.add_argument("--repo-root", type=Path, default=repo, help="Repository root override")
    p.add_argument("--dry-run", action="store_true", help="Validate paths, quarantine & arguments without requiring FFmpeg")
    return p.parse_args()


def git_blob_sha(path: Path, cwd: Path) -> str:
    if shutil.which("git") is None:
        return "GIT_UNAVAILABLE"
    res = subprocess.run(
        ["git", "hash-object", "--no-filters", str(path)],
        cwd=cwd,
        capture_output=True,
        text=True,
    )
    return res.stdout.strip() if res.returncode == 0 else "GIT_HASH_UNAVAILABLE"


def main() -> int:
    args = parse_args()
    repo = args.repo_root.resolve()
    src = args.file.resolve()

    if not src.is_file():
        print(f"BLOCKED: clip not found: {src}", file=sys.stderr)
        return 2

    failures: list[str] = []
    warnings: list[str] = []

    if src.name in QUARANTINED_FILES or src.name.lower().startswith("grok_video"):
        reason = QUARANTINED_FILES.get(src.name, "Grok media output is quarantined by TOOL_ROLES.md Lane 5")
        failures.append(f"QUARANTINED SOURCE: {src.name} — {reason}")

    if args.credit_cost > 48:
        failures.append(f"GATE HS-2 VIOLATION: single-shot credit cost {args.credit_cost} exceeds 48-credit cap")
    if len(args.ref) > 3:
        warnings.append(f"ATTACHMENT CAP WARNING: {len(args.ref)} references passed (master-prompts-cut-a.md caps Flow runs at <= 3)")

    # Dry-run exits BEFORE checking ffmpeg/ffprobe so bare CI environments without FFmpeg work cleanly.
    if args.dry_run:
        print(
            json.dumps(
                {
                    "dry_run": True,
                    "clip": str(src),
                    "beat": args.beat,
                    "model": args.model,
                    "stage_as": args.stage_as or None,
                    "warnings": warnings,
                    "failures": failures,
                },
                indent=2,
            )
        )
        return 1 if failures else 0

    for tool in ("ffmpeg", "ffprobe"):
        if shutil.which(tool) is None:
            print(f"BLOCKED: required tool '{tool}' not found on PATH", file=sys.stderr)
            return 2

    target = src
    gen_dir = repo / "pipeline" / "03-ai-generated-footage"
    if args.stage_as:
        gen_dir.mkdir(parents=True, exist_ok=True)
        target = (gen_dir / args.stage_as).resolve()
        if src != target:
            shutil.copy2(src, target)
            if src.read_bytes() != target.read_bytes():
                print("BLOCKED: byte-exact staging copy verification failed", file=sys.stderr)
                return 2

    raw = target.read_bytes()
    sha256 = hashlib.sha256(raw).hexdigest()
    blob_sha = git_blob_sha(target, repo)

    probe = json.loads(
        subprocess.check_output([
            "ffprobe", "-v", "error", "-count_frames", "-show_format", "-show_streams", "-of", "json", str(target)
        ]).decode()
    )
    vs = next((s for s in probe.get("streams", []) if s.get("codec_type") == "video"), None)
    if vs is None:
        print(f"QC FAIL: no video stream in {target}", file=sys.stderr)
        return 1
    aud_streams = [s for s in probe.get("streams", []) if s.get("codec_type") == "audio"]

    width = int(vs.get("width", 0))
    height = int(vs.get("height", 0))
    r_fps = vs.get("r_frame_rate", "")
    avg_fps = vs.get("avg_frame_rate", "")
    nb_frames = int(vs.get("nb_read_frames") or vs.get("nb_frames") or 0)
    duration = float(probe.get("format", {}).get("duration") or 0.0)
    upscaled_needs_owner_1x = False

    if args.allow_legacy_sub1080p:
        if width < 1280 or height < 720:
            if (
                target.name == REAR_LOCK_LEGACY_EXCEPTION_NAME
                and sha256 == REAR_LOCK_LEGACY_EXCEPTION_SHA256
                and (width, height) == (1280, 704)
            ):
                upscaled_needs_owner_1x = True
                warnings.append(
                    "LEGACY_704P_EXCEPTION_NEEDS_OWNER_1X_APPROVAL: rear-lock.mp4 (1280x704) narrow single-clip "
                    "legacy exception; must be 16:9 center-cropped before 1080p scale and approved 1x by Owner (HS-5)."
                )
            else:
                failures.append(f"RESOLUTION FLOOR FAIL: {width}x{height} < 1280x720 (sub-720p upscales are banned)")
        elif width < 1920 or height < 1080:
            upscaled_needs_owner_1x = True
            warnings.append(
                f"UPSCALED_720P_NEEDS_OWNER_1X_APPROVAL: legacy {width}x{height} source requires Owner 1x HS-5 approval."
            )
    else:
        if width < args.min_width or height < args.min_height:
            failures.append(f"RESOLUTION FLOOR FAIL: {width}x{height} < {args.min_width}x{args.min_height}")

    if r_fps != args.fps or avg_fps != args.fps:
        failures.append(f"FRAME RATE FAIL: r_frame_rate={r_fps} avg_frame_rate={avg_fps} (expected {args.fps})")

    try:
        rw, rh = (int(x) for x in args.rendered_res.lower().split("x", 1))
        if rw < 1920 or rh < 1080:
            upscaled_needs_owner_1x = True
            warnings.append(
                f"UPSCALE SOFTNESS AUDIT REQUIRED: native render {rw}x{rh} upscaled to {width}x{height}; "
                "must pass full-screen 1080p sharpness inspection & Owner 1x HS-5 sign-off."
            )
    except ValueError:
        warnings.append(f"Could not parse --rendered-res '{args.rendered_res}'")

    if "omni" in args.model.lower():
        warnings.append(
            f"MODEL POLICY NOTE: '{args.model}' is restricted to motion/blocking tests under TOOL_ROLES.md Lane 2 "
            "(Veo 3.1 is hero default)."
        )

    p_stats = subprocess.run(
        [
            "ffmpeg", "-nostats", "-v", "info", "-i", str(target),
            "-vf", "format=yuv420p,blackdetect=d=0.08:pix_th=0.05,signalstats=stat=tout+vrep+brng,metadata=print:file=-",
            "-an", "-f", "null", os.devnull,
        ],
        capture_output=True,
        text=True,
    )
    keys = ("YAVG", "YMIN", "YMAX", "UAVG", "VAVG", "SATAVG", "YDIF", "TOUT")
    series: dict[str, list[float]] = {k: [] for k in keys}
    for line in p_stats.stdout.splitlines():
        for k in keys:
            tag = f"lavfi.signalstats.{k}="
            if tag in line:
                series[k].append(float(line.split(tag)[-1].strip()))

    black_spans = [
        {"start_sec": float(bs), "end_sec": float(be), "duration_sec": float(bd)}
        for bs, be, bd in BLACK_SPAN_RE.findall(p_stats.stderr + "\n" + p_stats.stdout)
    ]
    jump_cuts = [{"frame": i, "ydif": round(v, 2)} for i, v in enumerate(series["YDIF"]) if v > 22.0]
    frozen_runs = 0
    cur_frozen = 0
    for v in series["YDIF"][1:]:
        if v < 0.08:
            cur_frozen += 1
            if cur_frozen >= 6:
                frozen_runs += 1
        else:
            cur_frozen = 0

    if jump_cuts:
        failures.append(f"AUTO-EDIT JUMP CUT DETECTED at frames: {jump_cuts}")
    if frozen_runs > 0:
        failures.append(f"FROZEN FRAME RUN DETECTED ({frozen_runs} frames with YDIF < 0.08; Kill List #3)")
    if black_spans:
        failures.append(f"BLACK FRAMES DETECTED: {black_spans}")

    telemetry = {
        "YAVG_mean": round(sum(series["YAVG"]) / len(series["YAVG"]), 2) if series["YAVG"] else None,
        "YMIN_lowest": round(min(series["YMIN"]), 2) if series["YMIN"] else None,
        "YMAX_highest": round(max(series["YMAX"]), 2) if series["YMAX"] else None,
        "UAVG_mean": round(sum(series["UAVG"]) / len(series["UAVG"]), 2) if series["UAVG"] else None,
        "VAVG_mean": round(sum(series["VAVG"]) / len(series["VAVG"]), 2) if series["VAVG"] else None,
        "SATAVG_mean": round(sum(series["SATAVG"]) / len(series["SATAVG"]), 2) if series["SATAVG"] else None,
        "YDIF_mean": round(sum(series["YDIF"]) / len(series["YDIF"]), 2) if series["YDIF"] else None,
        "YDIF_max_spike": round(max(series["YDIF"]), 2) if series["YDIF"] else None,
        "potential_jump_cut_frames": jump_cuts,
        "frozen_frame_violations": frozen_runs,
        "black_frame_spans": black_spans,
        "TOUT_outlier_max": round(max(series["TOUT"]), 4) if series["TOUT"] else None,
        "delta_vs_storm_benchmark": {
            "dYAVG": round((sum(series["YAVG"]) / len(series["YAVG"])) - BENCHMARK_STORM["YAVG"], 2) if series["YAVG"] else None,
            "dUAVG": round((sum(series["UAVG"]) / len(series["UAVG"])) - BENCHMARK_STORM["UAVG"], 2) if series["UAVG"] else None,
            "dVAVG": round((sum(series["VAVG"]) / len(series["VAVG"])) - BENCHMARK_STORM["VAVG"], 2) if series["VAVG"] else None,
        },
    }

    cs_rel = None
    frames_rel = None
    proofs: dict[str, str] = {}
    step = max(args.extract_step, 1)

    if not args.no_stills:
        cs_dir = repo / "pipeline" / "04-contact-sheets"
        frames_dir = repo / "pipeline" / "10-qc-evidence" / "extracted-frames" / target.stem
        cs_dir.mkdir(parents=True, exist_ok=True)
        frames_dir.mkdir(parents=True, exist_ok=True)
        cs_out = cs_dir / f"cs_{target.stem}_4x4.jpg"
        step_sec = max(duration / 16.0, 0.1)
        font = find_monospace_font()
        draw_cs = (
            f"drawtext=fontfile='{font}':text='src_f%{{n}} t=%{{pts\\:hms}}':x=16:y=16:fontsize=36:fontcolor=yellow:box=1:boxcolor=black@0.8,"
            if font else ""
        )
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-i", str(target),
                "-vf", f"{draw_cs}fps=1/{step_sec:.4f},scale=480:-2,tile=4x4:padding=6:margin=6:color=0x111111",
                "-frames:v", "1", "-q:v", "2", str(cs_out),
            ],
            check=True,
        )
        # Evaluate drawtext BEFORE select='not(mod(n,step))' so %{n} burns true source frame indices (0, 12, 24...).
        f_draw_before = (
            f"drawtext=fontfile='{font}':text='src_f%{{n}} t=%{{pts\\:hms}}':x=16:y=16:fontsize=28:fontcolor=cyan:box=1:boxcolor=black@0.75,"
            if font else ""
        )
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-i", str(target),
                "-vf", f"{f_draw_before}select='not(mod(n\\,{step}))'",
                "-vsync", "vfr", "-q:v", "2", str(frames_dir / "step_%03d.jpg"),
            ],
            check=True,
        )
        cs_rel = str(cs_out.relative_to(repo)) if cs_out.is_relative_to(repo) else str(cs_out)
        frames_rel = str(frames_dir.relative_to(repo)) if frames_dir.is_relative_to(repo) else str(frames_dir)
        if args.artifact_dir:
            args.artifact_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(cs_out, args.artifact_dir / cs_out.name)

    if args.smpte_proof and duration > 0:
        p_dir = (args.artifact_dir or (repo / "pipeline" / "10-qc-evidence" / "safe-zone-proofs")).resolve()
        p_dir.mkdir(parents=True, exist_ok=True)
        smpte_out = p_dir / f"{target.stem}_smpte_80_90_safe.jpg"
        mob_out = p_dir / f"{target.stem}_mobile_360w_proof.jpg"
        ax, ay, aw, ah = int(width * 0.05), int(height * 0.05), int(width * 0.90), int(height * 0.90)
        tx, ty, tw, th = int(width * 0.10), int(height * 0.10), int(width * 0.80), int(height * 0.80)
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-ss", f"{duration * 0.5:.4f}", "-i", str(target),
                "-vf", f"drawbox=x={ax}:y={ay}:w={aw}:h={ah}:color=lime@0.85:t=3,drawbox=x={tx}:y={ty}:w={tw}:h={th}:color=yellow@0.90:t=3",
                "-frames:v", "1", "-q:v", "2", str(smpte_out),
            ],
            check=True,
        )
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-ss", f"{duration * 0.5:.4f}", "-i", str(target),
                "-vf", "scale=360:-2:flags=lanczos", "-frames:v", "1", "-q:v", "2", str(mob_out),
            ],
            check=True,
        )
        proofs = {"smpte_80_90_safe": str(smpte_out), "mobile_360px": str(mob_out)}

    refs_parsed = []
    for r in args.ref:
        if ":" in r:
            fn, sh = r.split(":", 1)
            refs_parsed.append({"filename": fn, "sha256": sh})
        else:
            p_ref = Path(r)
            sh = hashlib.sha256(p_ref.read_bytes()).hexdigest() if p_ref.is_file() else "UNVERIFIED"
            refs_parsed.append({"filename": p_ref.name, "sha256": sh})

    report = {
        "production_id": args.production_id or f"CUTA-{args.beat}",
        "beat": args.beat,
        "filename": target.name,
        "size_bytes": len(raw),
        "video_sha256": sha256,
        "git_blob_sha_unfiltered": blob_sha,
        "inspected_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "model": args.model,
        "workflow": args.workflow,
        "native_rendered_resolution": args.rendered_res,
        "export_resolution": f"{width}x{height}",
        "upscaled_needs_owner_1x_approval": upscaled_needs_owner_1x,
        "codec": vs.get("codec_name"),
        "pix_fmt": vs.get("pix_fmt"),
        "r_frame_rate": r_fps,
        "avg_frame_rate": avg_fps,
        "duration_sec": duration,
        "exact_frame_count": nb_frames,
        "raw_audio_streams_present": len(aud_streams),
        "raw_audio_policy": "MUTE_ON_IMPORT (-an / -inf dB per CHIEF_OF_STAFF.md Gate G5)",
        "credit_ledger": {
            "credit_cost": args.credit_cost,
            "balance_before": args.balance_before if args.balance_before >= 0 else None,
            "balance_after": args.balance_after if args.balance_after >= 0 else None,
        },
        "source_references": refs_parsed,
        "signal_telemetry": telemetry,
        "contact_sheet": cs_rel,
        "extracted_frames_dir": frames_rel,
        "safe_zone_and_mobile_proofs": proofs,
        "warnings": warnings,
        "failures": failures,
        "technical_precheck_status": "FAIL" if failures else "TECHNICAL_PRECHECK_PASS_AWAITING_1X_VISUAL_QC",
    }

    if args.write_meta:
        meta_path = target.with_suffix(".meta.json")
        meta_path.write_text(json.dumps(report, indent=2) + "\n")

    print(json.dumps(report, indent=2))
    if warnings:
        for w in warnings:
            print(f"WARN: {w}", file=sys.stderr)
    if failures:
        for f_msg in failures:
            print(f"QC FAIL: {f_msg}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
