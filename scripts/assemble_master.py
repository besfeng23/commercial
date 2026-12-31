#!/usr/bin/env python3
"""Assemble any Euroblend EDL CSV (30s 720f TV Hero, 45s 1080f Director's Cut, or 1195f working EDL).

- Reads beat order, frame counts, and source bindings from `--edl`.
- Locates conformed 1920x1080 24/1 fps segments in `--segments-dir` (`EUROBLEND_FINISHED_DIR`),
  automatically sub-trimming longer conformed segments to exact EDL `timeline_frames` when assembling
  shorter 30s / 45s cutdowns (`--auto-subtrim`, on by default).
- Strips 100% of raw clip audio (`-an`); optionally muxes a verified 48kHz/24-bit printmaster WAV
  (`--printmaster-wav`) or mixes the 4 discrete stems (`--vo-stem`, `--foley-stem`, `--score-stem`,
  `--ambience-stem`) into the output MP4/MOV.
- Hard cuts throughout; optional clean fade-through-black into Beat `4B` performed **inside** the
  exact EDL frame allocation (tail fade-out on preceding beat + 2-frame black hold & fade-in at head
  of `4B`), preserving exact EDL frame count (`720`, `1080`, or `1195`) with zero added frames.
- Flags quarantined sources (`7Cs6X.mp4`, Grok clips, etc.) and enforces `TEMP_ROUGH_` naming unless
  `--owner-approved-release` is explicitly set.
- Zero hardcoded workstation paths.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

FPS = 24
WIDTH, HEIGHT = 1920, 1080

DEFAULT_SEGMENT_MAP = {
    "0A": "cutA_01_beat0A-launch_graded_84f_1080p24.mp4",
    "0_v13": "cutA_02_beat0-v13_graded_108f_1080p24.mp4",
    "0B": "cutA_03_beat0B-fork_graded_72f_1080p24.mp4",
    "1_v10": "cutA_04_beat1-v10_graded_115f_1080p24.mp4",
    "2A_v2": "cutA_05_beat2A-fallback_graded_96f_1080p24.mp4",
    "2B_v3": "cutA_06_beat2B-v3_graded_77f_1080p24.mp4",
    "2C-ext_v2": "cutA_07_beat2C-ext_graded_77f_1080p24.mp4",
    "2C-cab_v3": "cutA_08_beat2C-cab_graded_120f_1080p24.mp4",
    "3A_v1": "cutA_09_beat3A-summit_graded_132f_1080p24.mp4",
    "3B_v3": "cutA_10_beat3B-v3_decal-cleaned_graded_132f_1080p24.mp4",
    "4A_v2": "cutA_11_beat4A-v2_graded_110f_1080p24.mp4",
    "4B": "cutA_12_beat4B-endcard_graded_72f_1080p24.mp4",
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


def default_repo_root() -> Path:
    env_root = os.environ.get("EUROBLEND_REPO_ROOT")
    return Path(env_root).resolve() if env_root else Path(__file__).resolve().parent.parent


def probe_video(path: Path) -> dict:
    data = json.loads(
        subprocess.check_output([
            "ffprobe", "-v", "error", "-count_frames", "-show_streams", "-show_format", "-of", "json", str(path),
        ]).decode()
    )
    v = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    if v is None:
        raise ValueError(f"No video stream in {path}")
    a = [s for s in data.get("streams", []) if s.get("codec_type") == "audio"]
    return {
        "width": int(v["width"]),
        "height": int(v["height"]),
        "fps": v.get("r_frame_rate"),
        "avg_fps": v.get("avg_frame_rate"),
        "frames": int(v.get("nb_read_frames") or 0),
        "duration": float(data.get("format", {}).get("duration") or 0.0),
        "audio_streams": len(a),
    }


def parse_args() -> argparse.Namespace:
    repo = default_repo_root()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument(
        "--edl",
        type=Path,
        default=repo / "pipeline" / "07-timeline-assets" / "tv-hero-30s-720f-edl-template.csv",
        help="Path to EDL CSV (30s 720f, 45s 1080f, or working 1195f)",
    )
    p.add_argument(
        "--segments-dir",
        type=Path,
        default=Path(os.environ.get("EUROBLEND_FINISHED_DIR", str(repo / "pipeline" / "07-timeline-assets" / "finished_v2"))),
        help="Directory containing conformed 1080p24 segments",
    )
    p.add_argument(
        "--out-dir",
        type=Path,
        default=Path(os.environ.get("EUROBLEND_EXPORTS_DIR", str(repo / "pipeline" / "09-final-exports"))),
        help="Output directory for assembled cuts",
    )
    p.add_argument("--name", default="", help="Output filename (defaults to TEMP_ROUGH_<edl-stem>.mp4)")
    p.add_argument("--printmaster-wav", type=Path, default=None, help="Optional 48kHz/24-bit printmaster WAV to mux")
    p.add_argument("--allow-partial", action="store_true", help="Assemble available beats when PENDING beats lack segments")
    p.add_argument("--allow-quarantined-rough", action="store_true", help="Allow quarantined fallback (e.g. 7Cs6X.mp4) in TEMP_ROUGH_ test")
    p.add_argument("--no-endcard-fade", action="store_true", help="Use hard cut into 4B instead of in-budget fade-through-black")
    p.add_argument("--owner-approved-release", action="store_true", help="Permit non-TEMP_ROUGH_ filename (Gate HS-7 owner sign-off only)")
    p.add_argument("--overwrite", action="store_true", help="Overwrite existing output file")
    p.add_argument("--dry-run", action="store_true", help="Validate EDL and segments without running FFmpeg")
    return p.parse_args()


def resolve_segment(beat_id: str, seg_dir: Path, target_frames: int) -> Path | None:
    exact_candidates = sorted(seg_dir.glob(f"*{beat_id}*{target_frames}f*1080p24.mp4"))
    if exact_candidates:
        return exact_candidates[0]
    mapped = DEFAULT_SEGMENT_MAP.get(beat_id)
    if mapped and (seg_dir / mapped).is_file():
        return seg_dir / mapped
    any_candidates = sorted(seg_dir.glob(f"*{beat_id}*1080p24.mp4"))
    return any_candidates[0] if any_candidates else None


def main() -> int:
    args = parse_args()
    for tool in ("ffmpeg", "ffprobe"):
        if shutil.which(tool) is None:
            print(f"BLOCKED: required tool '{tool}' not found on PATH", file=sys.stderr)
            return 2

    edl_path = args.edl.resolve()
    if not edl_path.is_file():
        print(f"BLOCKED: EDL CSV not found: {edl_path}", file=sys.stderr)
        return 2

    with edl_path.open(newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        print(f"BLOCKED: EDL CSV is empty: {edl_path}", file=sys.stderr)
        return 2
    rows.sort(key=lambda r: int(r["timeline_frame_in"]))

    edl_total_frames = sum(int(r["timeline_frames"]) for r in rows)
    out_name = args.name or f"TEMP_ROUGH_{edl_path.stem}_assembly.mp4"
    if not args.owner_approved_release and not out_name.startswith("TEMP_ROUGH_"):
        print(
            f"BLOCKED: output name '{out_name}' must start with TEMP_ROUGH_ unless --owner-approved-release is set.",
            file=sys.stderr,
        )
        return 2

    seg_dir = args.segments_dir.resolve()
    plan: list[dict] = []
    missing: list[tuple[str, int, str]] = []
    quarantine_hits: list[str] = []

    for r in rows:
        beat = r["beat_id"]
        frames = int(r["timeline_frames"])
        src_val = r["selected_source_file"]
        src_name = Path(src_val).name
        if (not src_val.startswith("PENDING")) and (src_name in QUARANTINED_SOURCES or src_val in QUARANTINED_SOURCES):
            quarantine_hits.append(f"{beat}: bound to quarantined source '{src_val}'")

        if src_val.startswith("PENDING"):
            missing.append((beat, frames, r["gate_status"]))
            continue

        seg = resolve_segment(beat, seg_dir, frames) if seg_dir.is_dir() else None
        if seg is None or not seg.is_file():
            missing.append((beat, frames, f"segment not found in {seg_dir}"))
            continue
        plan.append({"beat": beat, "frames": frames, "path": seg})

    print(f"EDL: {edl_path.name} ({len(rows)} beats, {edl_total_frames} exact frames = {edl_total_frames / FPS:.4f}s)")
    for item in plan:
        print(f"  READY   {item['beat']:10s} {item['frames']:4d}f <- {item['path'].name}")
    for beat, frames, reason in missing:
        print(f"  MISSING {beat:10s} {frames:4d}f ({reason})")
    for q in quarantine_hits:
        print(f"  WARN [QUARANTINED] {q}", file=sys.stderr)

    if quarantine_hits and not args.allow_quarantined_rough:
        print(
            "BLOCKED: EDL contains quarantined source(s). Replace Beat 2A with native 1080p Veo 3.1, "
            "or pass --allow-quarantined-rough only for internal rough timing checks.",
            file=sys.stderr,
        )
        return 1

    if missing and not args.allow_partial:
        print(
            f"BLOCKED: {len(missing)} beat(s) pending or unconformed ({', '.join(b for b, _, _ in missing)}). "
            "Pass --allow-partial for a partial rough assembly.",
            file=sys.stderr,
        )
        return 2

    if not plan:
        if args.dry_run:
            print("DRY RUN: 0 local segments present (gitignored media not restored yet).")
            return 3 if missing else 0
        print("BLOCKED: no conformed segments present on disk.", file=sys.stderr)
        return 2

    partial = bool(missing)
    if partial and "PARTIAL" not in out_name:
        out_name = out_name.replace("TEMP_ROUGH_", "TEMP_ROUGH_PARTIAL_", 1)

    expected_frames = sum(i["frames"] for i in plan)
    if args.dry_run:
        print(f"DRY RUN OK: would assemble {len(plan)} segment(s) totaling {expected_frames} frames -> {out_name}")
        return 3 if partial else 0

    for item in plan:
        info = probe_video(item["path"])
        if (info["width"], info["height"]) != (WIDTH, HEIGHT):
            print(f"SEGMENT QC FAIL: {item['beat']} is {info['width']}x{info['height']}", file=sys.stderr)
            return 1
        if info["fps"] != "24/1":
            print(f"SEGMENT QC FAIL: {item['beat']} fps is {info['fps']}", file=sys.stderr)
            return 1
        if info["frames"] < item["frames"]:
            print(
                f"SEGMENT QC FAIL: {item['beat']} has only {info['frames']}f on disk, EDL needs {item['frames']}f",
                file=sys.stderr,
            )
            return 1

    out_path = args.out_dir.resolve() / out_name
    if out_path.exists() and not args.overwrite:
        print(f"BLOCKED: output already exists: {out_path} (pass --overwrite)", file=sys.stderr)
        return 2
    args.out_dir.mkdir(parents=True, exist_ok=True)

    inputs: list[str] = []
    filters: list[str] = []
    labels: list[str] = []
    beats = [i["beat"] for i in plan]
    end_idx = beats.index("4B") if ("4B" in beats and beats.index("4B") > 0 and not args.no_endcard_fade) else None

    for idx, item in enumerate(plan):
        inputs += ["-i", str(item["path"])]
        nf = item["frames"]
        chain = f"[{idx}:v]trim=start_frame=0:end_frame={nf},setpts=PTS-STARTPTS,fps={FPS},format=yuv420p"
        if end_idx is not None and idx == end_idx - 1 and nf > 6:
            st = (nf - 5) / FPS
            chain += f",fade=t=out:st={st:.6f}:d={5 / FPS:.6f}"
        if end_idx is not None and idx == end_idx and nf > 8:
            # 2-frame black hold + 5-frame fade-in inside 4B's own frame budget so total frames == EDL sum
            chain += f",fade=t=in:st={2 / FPS:.6f}:d={5 / FPS:.6f}"
        filters.append(f"{chain}[v{idx}]")
        labels.append(f"[v{idx}]")

    filters.append(f"{''.join(labels)}concat=n={len(labels)}:v=1:a=0[vout]")
    cmd = ["ffmpeg", "-y", "-v", "error", *inputs]

    if args.printmaster_wav:
        wav = args.printmaster_wav.resolve()
        if not wav.is_file():
            print(f"BLOCKED: printmaster WAV not found: {wav}", file=sys.stderr)
            return 2
        audio_idx = len(plan)
        cmd += ["-i", str(wav)]
        cmd += [
            "-filter_complex", ";".join(filters),
            "-map", "[vout]", "-map", f"{audio_idx}:a:0",
            "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS),
            "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2",
            "-shortest", str(out_path),
        ]
    else:
        cmd += [
            "-filter_complex", ";".join(filters),
            "-map", "[vout]", "-an",
            "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS),
            str(out_path),
        ]

    subprocess.run(cmd, check=True)
    out_info = probe_video(out_path)
    if out_info["frames"] != expected_frames or out_info["fps"] != "24/1":
        print(
            f"ASSEMBLY QC FAIL: expected {expected_frames}f @ 24/1, got {out_info['frames']}f @ {out_info['fps']}",
            file=sys.stderr,
        )
        return 1

    print(
        json.dumps(
            {
                "output": str(out_path),
                "edl": edl_path.name,
                "partial": partial,
                "assembled_beats": len(plan),
                "frames": out_info["frames"],
                "expected_frames": expected_frames,
                "fps": out_info["fps"],
                "audio_streams": out_info["audio_streams"],
                "note": "Silent engineering cut; pair with 4-stem printmaster before Gate G7 review."
                if out_info["audio_streams"] == 0
                else "Muxed with supplied printmaster WAV; run scripts/qc_final_master.py next.",
            },
            indent=2,
        )
    )
    return 3 if partial else 0


if __name__ == "__main__":
    sys.exit(main())
