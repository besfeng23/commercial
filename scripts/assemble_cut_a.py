#!/usr/bin/env python3
"""Assemble the Cut A working timeline from the EDL CSV (picture only, rough review output).

- Reads pipeline/07-timeline-assets/cut-a-1195f-edl-template.csv (beat order and frame counts).
- Uses the conformed 1920x1080 24fps segments in pipeline/07-timeline-assets/finished_v2/.
- Strips ALL source audio (-an). Raw AI audio is muted on import; the 4-stem mix is added
  separately (see pipeline/08-audio/audio-production-brief.md). The output is silent and is
  never a deliverable to Mark.
- Transitions: hard cuts only, except a clean fade-through-black into the 4B end card
  (0.20 s fade out, 0.10 s = 2 frames of black, 0.20 s fade in; the fades stay inside
  the existing frames, and the 2 black frames are inserted, so the output is 2 frames longer). No cross-dissolves.
- Output file names always start with TEMP_ROUGH_.
- Runs basic QC: 1920x1080, 24/1 fps, exact frame count, duration, no audio stream.
- Reports beats that fail the resolution floor (Beat 2A fallback from 7Cs6X.mp4, 752x416)
  and beats that are known rebuild tasks (Beat 4B frozen card, Beat 3B frame-blended retime).

Exit codes: 0 = assembled and QC passed; 1 = QC failed; 2 = blocked (missing inputs/tools);
3 = assembled but incomplete because some beats have no conformed segment.
"""
from __future__ import annotations

import argparse
import csv
import json
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DEFAULT_EDL = REPO / "pipeline" / "07-timeline-assets" / "cut-a-1195f-edl-template.csv"
DEFAULT_SEG_DIR = REPO / "pipeline" / "07-timeline-assets" / "finished_v2"
DEFAULT_OUT_DIR = REPO / "pipeline" / "09-final-exports"

FPS = 24
WIDTH, HEIGHT = 1920, 1080

# beat_id -> conformed segment file name (historical names kept as they exist on disk)
SEGMENTS = {
    "0B": "cutA_03_beat0B-fork_graded_72f_1080p24.mp4",
    "1_v10": "cutA_04_beat1-v10_graded_115f_1080p24.mp4",
    "2A_v2": "cutA_05_beat2A-fallback_graded_96f_1080p24.mp4",
    "2B_v3": "cutA_06_beat2B-v3_graded_77f_1080p24.mp4",
    "2C-ext_v2": "cutA_07_beat2C-ext_graded_77f_1080p24.mp4",
    "3B_v3": "cutA_10_beat3B-v3_decal-cleaned_graded_132f_1080p24.mp4",
    "4A_v2": "cutA_11_beat4A-v2_graded_110f_1080p24.mp4",
    "4B": "cutA_12_beat4B-endcard_graded_72f_1080p24.mp4",
}

# Known defects carried by existing conformed segments (reported, never hidden).
KNOWN_DEFECTS = {
    "2A_v2": "RESOLUTION FLOOR FAIL: source 7Cs6X.mp4 is 752x416, upscaled 2.6x. Dropped from the plan; needs a true 1080p Beat 2A.",
    "3B_v3": "CHECK: earlier conform used frame blending (mi_mode=blend) and a PIL smear decal paint-out. Re-run finish_and_validate_602f.py (now mi_mode=mci) and review.",
    "4B": "REBUILD REQUIRED: frozen 720p AI-rendered end card. Replace with official logo composite over a moving rain plate.",
}

FADE_OUT_F = 5   # ~0.20 s at 24 fps
BLACK_F = 2      # ~0.10 s
FADE_IN_F = 5    # ~0.20 s


def fail(msg: str, code: int = 2) -> None:
    print(f"BLOCKED: {msg}", file=sys.stderr)
    sys.exit(code)


def probe(path: Path) -> dict:
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-count_frames", "-show_streams", "-show_format", "-of", "json", str(path)
    ]).decode()
    data = json.loads(out)
    v = next((s for s in data["streams"] if s.get("codec_type") == "video"), None)
    a = [s for s in data["streams"] if s.get("codec_type") == "audio"]
    if v is None:
        raise ValueError(f"no video stream in {path}")
    return {
        "width": int(v["width"]),
        "height": int(v["height"]),
        "fps": v.get("r_frame_rate"),
        "avg_fps": v.get("avg_frame_rate"),
        "frames": int(v.get("nb_read_frames") or 0),
        "duration": float(data["format"].get("duration") or 0.0),
        "audio_streams": len(a),
    }


def read_edl(path: Path) -> list[dict]:
    with path.open(newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        fail(f"EDL is empty: {path}")
    rows.sort(key=lambda r: int(r["timeline_frame_in"]))
    return rows


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--edl", type=Path, default=DEFAULT_EDL, help="EDL CSV (default: pipeline/07-timeline-assets/cut-a-1195f-edl-template.csv)")
    p.add_argument("--segments-dir", type=Path, default=DEFAULT_SEG_DIR, help="Directory of conformed segments (default: pipeline/07-timeline-assets/finished_v2)")
    p.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR, help="Output directory (default: pipeline/09-final-exports)")
    p.add_argument("--name", default="TEMP_ROUGH_CutA_1195f_assembly_silent.mp4", help="Output file name; must start with TEMP_ROUGH_")
    p.add_argument("--allow-partial", action="store_true", help="Assemble the available beats in EDL order even if some beats have no conformed segment (output is marked PARTIAL)")
    p.add_argument("--no-endcard-fade", action="store_true", help="Use a hard cut into the 4B end card instead of fade-through-black")
    p.add_argument("--dry-run", action="store_true", help="Check inputs and print the assembly plan without writing video")
    p.add_argument("--overwrite", action="store_true", help="Overwrite an existing output file")
    return p.parse_args()


def main() -> int:
    args = parse_args()

    for tool in ("ffmpeg", "ffprobe"):
        if shutil.which(tool) is None:
            fail(f"required tool not found on PATH: {tool}")
    if not args.edl.is_file():
        fail(f"EDL not found: {args.edl}")
    if not args.name.startswith("TEMP_ROUGH_"):
        fail(f"output name must start with TEMP_ROUGH_ (unapproved edits are never labelled master/final/ready): {args.name}")
    if not args.name.endswith(".mp4"):
        fail(f"output name must end with .mp4: {args.name}")

    rows = read_edl(args.edl)
    plan, missing = [], []
    for r in rows:
        beat = r["beat_id"]
        frames = int(r["timeline_frames"])
        seg_name = SEGMENTS.get(beat)
        seg = args.segments_dir / seg_name if seg_name else None
        if seg is None or not seg.is_file():
            missing.append((beat, frames, r["gate_status"]))
            continue
        plan.append({"beat": beat, "frames": frames, "path": seg})

    print(f"EDL: {args.edl}")
    print(f"Segments dir: {args.segments_dir}")
    for item in plan:
        print(f"  USE     {item['beat']:10s} {item['frames']:4d}f  {item['path'].name}")
    for beat, frames, status in missing:
        print(f"  MISSING {beat:10s} {frames:4d}f  ({status})")

    if not args.segments_dir.is_dir():
        fail(
            f"segments directory not found: {args.segments_dir}\n"
            "Conformed segments are gitignored. Restore them from external storage "
            "(CHIEF_OF_STAFF.md section 3) or rebuild them with scripts/finish_and_validate_602f.py."
        )
    if not plan:
        fail("no conformed segments found; nothing to assemble.")
    if missing and not args.allow_partial:
        fail(
            f"{len(missing)} beat(s) have no conformed segment: {', '.join(b for b, _, _ in missing)}. "
            "Finish them first, or pass --allow-partial to build a clearly marked partial rough assembly."
        )

    # Validate each segment.
    problems = []
    for item in plan:
        info = probe(item["path"])
        item["info"] = info
        if (info["width"], info["height"]) != (WIDTH, HEIGHT):
            problems.append(f"{item['beat']}: {info['width']}x{info['height']} (expected 1920x1080)")
        if info["fps"] != "24/1":
            problems.append(f"{item['beat']}: fps {info['fps']} (expected 24/1)")
        if info["frames"] != item["frames"]:
            problems.append(f"{item['beat']}: {info['frames']} frames (EDL expects {item['frames']})")
    if problems:
        for m in problems:
            print(f"SEGMENT QC FAIL: {m}", file=sys.stderr)
        return 1

    expected_frames = sum(i["frames"] for i in plan)
    partial = bool(missing)
    name = args.name
    if partial and "PARTIAL" not in name:
        name = name.replace("TEMP_ROUGH_", "TEMP_ROUGH_PARTIAL_", 1)
    out_path = args.out_dir / name

    print(f"Plan: {len(plan)} beats, {expected_frames} frames ({expected_frames / FPS:.4f}s)"
          + (" [PARTIAL]" if partial else ""))
    for item in plan:
        if item["beat"] in KNOWN_DEFECTS:
            print(f"  DEFECT  {item['beat']}: {KNOWN_DEFECTS[item['beat']]}")
    if args.dry_run:
        print("DRY RUN: no output written.")
        return 3 if partial else 0
    if out_path.exists() and not args.overwrite:
        fail(f"output exists: {out_path} (pass --overwrite to replace)")
    args.out_dir.mkdir(parents=True, exist_ok=True)

    # Build filter graph.
    inputs, filters, labels = [], [], []
    beats = [i["beat"] for i in plan]
    endcard_idx = beats.index("4B") if ("4B" in beats and beats.index("4B") > 0 and not args.no_endcard_fade) else None
    for n, item in enumerate(plan):
        inputs += ["-i", str(item["path"])]
        chain = f"[{n}:v]setpts=PTS-STARTPTS,fps={FPS},format=yuv420p"
        if endcard_idx is not None and n == endcard_idx - 1:
            st = max(item["frames"] - FADE_OUT_F, 0) / FPS
            chain += f",fade=t=out:st={st:.6f}:d={FADE_OUT_F / FPS:.6f}"
        if endcard_idx is not None and n == endcard_idx:
            chain += f",fade=t=in:st=0:d={FADE_IN_F / FPS:.6f}"
        filters.append(chain + f"[v{n}]")
        labels.append(f"[v{n}]")
        if endcard_idx is not None and n == endcard_idx - 1:
            filters.append(
                f"color=c=black:s={WIDTH}x{HEIGHT}:r={FPS},trim=start_frame=0:end_frame={BLACK_F},"
                f"setpts=PTS-STARTPTS,format=yuv420p[blk]"
            )
            labels.append("[blk]")
            expected_frames += BLACK_F
    filters.append(f"{''.join(labels)}concat=n={len(labels)}:v=1:a=0[vout]")

    cmd = ["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(filters),
           "-map", "[vout]", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "16",
           "-pix_fmt", "yuv420p", "-r", str(FPS), str(out_path)]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"FFMPEG FAILED: {res.stderr.strip()}", file=sys.stderr)
        return 1

    info = probe(out_path)
    checks = {
        "resolution 1920x1080": (info["width"], info["height"]) == (WIDTH, HEIGHT),
        "fps 24/1": info["fps"] == "24/1" and info["avg_fps"] == "24/1",
        f"frame count {expected_frames}": info["frames"] == expected_frames,
        "duration matches frames": abs(info["duration"] - expected_frames / FPS) < 0.05,
        "no audio stream (all source audio stripped)": info["audio_streams"] == 0,
        "TEMP_ROUGH_ prefix": out_path.name.startswith("TEMP_ROUGH_"),
    }
    print(f"OUTPUT: {out_path}")
    print(f"  {info['width']}x{info['height']} fps={info['fps']} frames={info['frames']} duration={info['duration']:.4f}s audio_streams={info['audio_streams']}")
    ok = True
    for label, passed in checks.items():
        print(f"  QC {'PASS' if passed else 'FAIL'}: {label}")
        ok &= passed
    if endcard_idx is not None:
        print(f"  Transition into 4B: fade-through-black ({FADE_OUT_F}f out, {BLACK_F}f black, {FADE_IN_F}f in). Adds {BLACK_F} frames.")
    print("  Audio: none. Add the 4-stem mix before any review; never send Mark a silent cut.")
    if not ok:
        return 1
    return 3 if partial else 0


if __name__ == "__main__":
    sys.exit(main())
