#!/usr/bin/env python3
"""Assemble any Euroblend EDL CSV (30s 720f TV Hero, 45s 1080f Director's Cut, or archived workprint).

- Reads beat order, frame counts, and exact `source_frame_in`..`source_frame_out` windows from `--edl`.
- Honors EDL `source_frame_in` / `source_frame_out` offsets without double-trimming:
    * If a resolved segment's frame count already equals EDL `timeline_frames` (and matches `.conform.json`
      `source_frame_in` when present), it is passed straight through with ZERO second trim.
    * If a resolved segment is a longer working conform (e.g. `finished_v2/` segments with known parent
      `source_frame_in` or `.conform.json` metadata) or a full-length source clip (`base_source_in = 0`),
      cuts exact relative frames `[edl_source_in - base_source_in .. + timeline_frames)`.
- Supports both delivery/archive container formats:
    * `--format prores` (`.mov`): 10-bit Apple ProRes 422 HQ (`yuv422p10le`) + 48kHz/24-bit PCM (`pcm_s24le`)
    * `--format mp4`    (`.mp4`): H.264 High@L4.1 CRF 16 (`yuv420p`) + 48kHz 320kbps stereo AAC
- Writes explicit Rec.709 (`bt709`) color primaries, transfer, and matrix metadata tags.
- Optional `--grain` applies one subtle unified post-production 35mm organic luma grain pass across the
  concatenated program so mixed cameras/models bind cleanly (`CHIEF_OF_STAFF.md` §8 #10).
- Strips 100% of raw clip audio (`-an`); optionally muxes a verified 48kHz/24-bit printmaster WAV
  (`--printmaster-wav`, i.e. `STEM_04_FULL_MIX`).
- Hard cuts throughout; optional in-budget fade-through-black into Beat `4B` adds zero extra frames.
- Blocks quarantined sources (`7Cs6X.mp4`, Grok clips, etc.) and enforces `TEMP_ROUGH_` naming unless
  `--owner-approved-release` is set. Zero hardcoded workstation paths.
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

FPS = 24
WIDTH, HEIGHT = 1920, 1080

# Active broadcast-candidate segment map (quarantined beat2A-fallback, retimed/PIL-blurred 3B,
# and frozen 4B end card intentionally excluded; 3B_v3 and 4B fail closed without native 1:1 .conform.json).
DEFAULT_SEGMENT_MAP = {
    "0A": "cutA_01_beat0A-launch_graded_84f_1080p24.mp4",
    "0_v13": "cutA_02_beat0-v13_graded_108f_1080p24.mp4",
    "0B": "cutA_03_beat0B-fork_graded_72f_1080p24.mp4",
    "1_v10": "cutA_04_beat1-v10_graded_115f_1080p24.mp4",
    "2B_v3": "cutA_06_beat2B-v3_graded_77f_1080p24.mp4",
    "2C-ext_v2": "cutA_07_beat2C-ext_graded_77f_1080p24.mp4",
    "2C-cab-A": "cutA_08a_beat2C-cab-A_graded_60f_1080p24.mp4",
    "2C-cab-B": "cutA_08b_beat2C-cab-B_graded_70f_1080p24.mp4",
    "3A_v1": "cutA_09_beat3A-summit_graded_120f_1080p24.mp4",
    "4A_v2": "cutA_11_beat4A-v2_graded_110f_1080p24.mp4",
}

# Known parent source_frame_in offsets for valid 1:1 Mission 03-05 finished_v2 working segments.
SEGMENT_BASE_SOURCE_IN = {
    "cutA_03_beat0B-fork_graded_72f_1080p24.mp4": 72,
    "cutA_04_beat1-v10_graded_115f_1080p24.mp4": 48,
    "cutA_06_beat2B-v3_graded_77f_1080p24.mp4": 60,
    "cutA_07_beat2C-ext_graded_77f_1080p24.mp4": 88,
    "cutA_11_beat4A-v2_graded_110f_1080p24.mp4": 60,
}

# Legacy retimed/PIL-blurred 3B (1.10x 120f->132f) and frozen 4B (tpad/loop) files banned from assembly.
REJECTED_LEGACY_SEGMENTS = {
    "cutA_10_beat3B-v3_decal-cleaned_graded_132f_1080p24.mp4",
    "cutA_10_beat3B-v3_132f_1080p24.mp4",
    "cutA_12_beat4B-endcard_graded_72f_1080p24.mp4",
    "cutA_12_beat4B-endcard_72f_1080p24.mp4",
}

# Beats that must fail closed unless backed by a native 1:1 .conform.json sidecar (zero retiming / zero freeze).
NATIVE_SIDECAR_REQUIRED_NORM_BEATS = {"3b", "3bv3", "4b"}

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
    "cutA_05_beat2A-fallback_graded_96f_1080p24.mp4",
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
        "codec": v.get("codec_name"),
        "pix_fmt": v.get("pix_fmt"),
        "color_space": v.get("color_space"),
        "width": int(v["width"]),
        "height": int(v["height"]),
        "fps": v.get("r_frame_rate"),
        "avg_fps": v.get("avg_frame_rate"),
        "frames": int(v.get("nb_read_frames") or 0),
        "duration": float(data.get("format", {}).get("duration") or 0.0),
        "audio_streams": len(a),
    }


def normalize_beat_token(text: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "", text.lower())
    return cleaned[4:] if cleaned.startswith("beat") else cleaned


def parse_args() -> argparse.Namespace:
    repo = default_repo_root()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument(
        "--edl",
        type=Path,
        default=repo / "pipeline" / "07-timeline-assets" / "tv-hero-30s-720f-edl-template.csv",
        help="Path to EDL CSV (30s 720f or 45s 1080f)",
    )
    p.add_argument(
        "--segments-dir",
        type=Path,
        default=Path(os.environ.get("EUROBLEND_FINISHED_DIR", str(repo / "pipeline" / "07-timeline-assets" / "finished_v2"))),
        help="Directory containing conformed 1080p24 segments (or full-length 1080p24 clips)",
    )
    p.add_argument(
        "--out-dir",
        type=Path,
        default=Path(os.environ.get("EUROBLEND_EXPORTS_DIR", str(repo / "pipeline" / "09-final-exports"))),
        help="Output directory for assembled cuts",
    )
    p.add_argument("--name", default="", help="Output filename (defaults to TEMP_ROUGH_<edl-stem>_assembly.<mp4|mov>)")
    p.add_argument(
        "--format",
        choices=("auto", "mp4", "prores"),
        default="auto",
        help="Output container/codec: 'prores' (10-bit ProRes 422 HQ .mov + 24-bit PCM) or 'mp4' (H.264 High@L4.1 CRF 16 + 320k AAC)",
    )
    p.add_argument("--printmaster-wav", type=Path, default=None, help="Optional 48kHz/24-bit STEM_04_FULL_MIX WAV to mux")
    p.add_argument("--grain", action="store_true", help="Apply one unified post-production 35mm organic luma grain pass")
    p.add_argument("--grain-strength", type=int, default=4, help="Unified luma grain strength when --grain is enabled (default: 4)")
    p.add_argument("--allow-partial", action="store_true", help="Assemble available beats when PENDING beats lack segments")
    p.add_argument("--allow-quarantined-rough", action="store_true", help="Allow quarantined source only in internal TEMP_ROUGH_ test")
    p.add_argument("--no-endcard-fade", action="store_true", help="Use hard cut into 4B instead of in-budget fade-through-black")
    p.add_argument("--owner-approved-release", action="store_true", help="Permit non-TEMP_ROUGH_ filename (Gate HS-7 owner sign-off only)")
    p.add_argument("--overwrite", action="store_true", help="Overwrite existing output file")
    p.add_argument("--dry-run", action="store_true", help="Validate EDL and segments without running FFmpeg")
    return p.parse_args()


def requires_native_conform_sidecar(beat_id: str) -> bool:
    norm = normalize_beat_token(beat_id)
    base = re.sub(r"v\d+$", "", norm)
    return norm in NATIVE_SIDECAR_REQUIRED_NORM_BEATS or base in NATIVE_SIDECAR_REQUIRED_NORM_BEATS


def load_conform_sidecar(seg_path: Path) -> dict | None:
    for candidate in (
        seg_path.with_suffix(seg_path.suffix + ".conform.json"),
        seg_path.with_suffix(".conform.json"),
    ):
        if candidate.is_file():
            try:
                meta = json.loads(candidate.read_text())
                if isinstance(meta, dict):
                    return meta
            except json.JSONDecodeError:
                return None
    return None


def validate_native_1to1_sidecar(
    beat_id: str, seg_path: Path, actual_frames: int | None = None
) -> tuple[bool, str]:
    if seg_path.name in REJECTED_LEGACY_SEGMENTS:
        return (
            False,
            f"Beat {beat_id}: legacy retimed/frozen segment '{seg_path.name}' is banned; "
            "conform a native 1:1 segment via scripts/conform_beat.py",
        )
    meta = load_conform_sidecar(seg_path)
    if meta is None:
        return (
            False,
            f"Beat {beat_id}: segment '{seg_path.name}' lacks a required .conform.json sidecar "
            "(3B_v3 and 4B fail closed without native 1:1 .conform.json)",
        )
    try:
        frames_val = int(meta["frames"])
        src_extracted = int(meta["source_frames_extracted"])
        src_in_val = int(meta["source_frame_in"])
        src_out_val = int(meta["source_frame_out"])
    except (KeyError, TypeError, ValueError) as exc:
        return (
            False,
            f"Beat {beat_id}: segment '{seg_path.name}' .conform.json missing required 1:1 frame fields ({exc})",
        )
    if frames_val <= 0 or src_extracted != frames_val or (src_out_val - src_in_val + 1) != frames_val:
        return (
            False,
            f"Beat {beat_id}: segment '{seg_path.name}' is NOT native 1:1 "
            f"(frames={frames_val}, source_frames_extracted={src_extracted}, source_window={src_in_val}..{src_out_val}); "
            "retimed 3B must never be sub-trimmed or assembled with 1:1 EDL offsets",
        )
    if meta.get("frame_blending_used") is not False or meta.get("tpad_clone_used") is not False:
        return (
            False,
            f"Beat {beat_id}: segment '{seg_path.name}' .conform.json failed "
            "frame_blending_used=false / tpad_clone_used=false check",
        )
    if actual_frames is not None and actual_frames != frames_val:
        return (
            False,
            f"Beat {beat_id}: segment '{seg_path.name}' decoded frames ({actual_frames}) "
            f"!= .conform.json frames ({frames_val})",
        )
    return True, ""


def resolve_segment(beat_id: str, selected_source: str, seg_dir: Path, target_frames: int) -> Path | None:
    if not seg_dir.is_dir():
        return None
    banned_names = QUARANTINED_SOURCES | REJECTED_LEGACY_SEGMENTS
    need_sidecar = requires_native_conform_sidecar(beat_id)

    # 0. Direct filename match inside seg_dir (supports assembling directly from 1080p24 source clips)
    src_candidate = seg_dir / Path(selected_source).name
    if selected_source and not selected_source.startswith("PENDING") and src_candidate.is_file():
        if src_candidate.name not in banned_names:
            if (not need_sidecar) or (load_conform_sidecar(src_candidate) is not None):
                return src_candidate

    norm_beat = normalize_beat_token(beat_id)
    norm_base = re.sub(r"v\d+$", "", norm_beat)
    media_files = sorted(
        p for p in seg_dir.iterdir()
        if p.is_file() and p.suffix.lower() in {".mov", ".mp4"} and p.name not in banned_names
    )

    def matches_beat(stem: str) -> bool:
        # Check tokenized parts after 'TEMP_ROUGH_' / 'cutA_XX_' or raw stem
        low = stem.lower()
        stripped = re.sub(r"^(?:temp_rough_(?:partial_)?)+", "", low)
        stripped = re.sub(r"^cuta_\d+[a-z]?_", "", stripped)
        head = re.split(r"_graded|_\d+f(?:[_-]|$)", stripped)[0]
        h_norm = normalize_beat_token(head)
        if h_norm == norm_beat:
            return True
        if norm_base and h_norm == norm_base:
            return True
        return f"beat{norm_beat}" in re.sub(r"[^a-z0-9]+", "", low)

    def sort_key(p: Path) -> tuple[int, int, str]:
        has_sc = 0 if (not need_sidecar or load_conform_sidecar(p) is not None) else 1
        is_mov = 0 if p.suffix.lower() == ".mov" else 1
        return (has_sc, is_mov, p.name)

    # 1. Exact frame-count conformed segment (.mov and .conform.json preferred when multiple exist)
    exact = [
        p for p in media_files
        if matches_beat(p.stem) and re.search(rf"(?:^|[_-]){target_frames}f(?:[_-]|$)", p.stem.lower())
    ]
    if exact:
        exact.sort(key=sort_key)
        return exact[0]

    # 2. Explicit DEFAULT_SEGMENT_MAP entry
    mapped = DEFAULT_SEGMENT_MAP.get(beat_id)
    if mapped and mapped not in banned_names and (seg_dir / mapped).is_file():
        return seg_dir / mapped

    # 3. Any matching 1080p24 segment (longer working conform to sub-trim by EDL source_frame_in/out)
    broader = [p for p in media_files if matches_beat(p.stem)]
    if broader:
        broader.sort(key=sort_key)
        return broader[0]
    return None


def load_segment_base_in(seg_path: Path) -> tuple[int | None, bool]:
    """Returns (recorded_source_frame_in, has_explicit_sidecar)."""
    meta = load_conform_sidecar(seg_path)
    if meta is not None and "source_frame_in" in meta and meta["source_frame_in"] is not None:
        try:
            return int(meta["source_frame_in"]), True
        except ValueError:
            pass
    if seg_path.name in SEGMENT_BASE_SOURCE_IN:
        return SEGMENT_BASE_SOURCE_IN[seg_path.name], True
    return None, False


def compute_trim_window(item: dict, seg_frames: int) -> tuple[bool, int, int]:
    """Compute (needs_trim, rel_start_frame, rel_end_frame_exclusive).

    Guarantees an already-trimmed segment (seg_frames == target_frames) is NEVER trimmed twice,
    while longer segments or raw source clips are cut at exact EDL source_frame_in..source_frame_out.
    """
    target_frames = item["frames"]
    edl_src_in = item["source_frame_in"]
    edl_src_out = item["source_frame_out"]
    recorded_base_in, has_meta = load_segment_base_in(item["path"])

    if edl_src_in is not None and edl_src_out is not None:
        if (edl_src_out - edl_src_in + 1) != target_frames:
            raise ValueError(
                f"Beat {item['beat']}: EDL source window {edl_src_in}..{edl_src_out} "
                f"({edl_src_out - edl_src_in + 1}f) != timeline_frames ({target_frames}f)"
            )

    # Case A: Segment on disk already has exact target_frames -> DO NOT TRIM TWICE.
    if seg_frames == target_frames:
        if has_meta and edl_src_in is not None and recorded_base_in != edl_src_in:
            raise ValueError(
                f"Beat {item['beat']}: segment '{item['path'].name}' has {seg_frames}f starting at "
                f"source_frame_in={recorded_base_in}, but EDL requests source_frame_in={edl_src_in}. "
                "Re-conform from the original source instead of reusing a mismatched trim."
            )
        return False, 0, target_frames

    if seg_frames < target_frames:
        raise ValueError(
            f"Beat {item['beat']}: segment '{item['path'].name}' has {seg_frames}f, EDL needs {target_frames}f"
        )

    # Case B: Longer working segment or full source clip (seg_frames > target_frames) -> honor EDL offset.
    base_in = recorded_base_in if recorded_base_in is not None else 0
    if edl_src_in is not None:
        rel_in = edl_src_in - base_in
    else:
        rel_in = 0
    rel_out_excl = rel_in + target_frames
    if rel_in < 0 or rel_out_excl > seg_frames:
        raise ValueError(
            f"Beat {item['beat']}: requested source frames {edl_src_in}..{edl_src_out} "
            f"(relative {rel_in}..{rel_out_excl - 1} against base_in={base_in}) exceed "
            f"'{item['path'].name}' length ({seg_frames}f)"
        )
    return True, rel_in, rel_out_excl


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
    rows.sort(key=lambda r: int(r["timeline_frame_in"]))

    if args.format == "auto":
        if args.name.lower().endswith(".mov"):
            out_fmt = "prores"
        else:
            out_fmt = "mp4"
    else:
        out_fmt = args.format

    ext = ".mov" if out_fmt == "prores" else ".mp4"
    edl_total_frames = sum(int(r["timeline_frames"]) for r in rows)
    out_name = args.name or f"TEMP_ROUGH_{edl_path.stem}_assembly{ext}"
    if out_fmt == "prores" and not out_name.lower().endswith(".mov"):
        print(f"BLOCKED: --format prores requires a .mov output filename (got '{out_name}')", file=sys.stderr)
        return 2
    if out_fmt == "mp4" and not out_name.lower().endswith(".mp4"):
        print(f"BLOCKED: --format mp4 requires a .mp4 output filename (got '{out_name}')", file=sys.stderr)
        return 2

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
    fail_closed_errors: list[str] = []

    for r in rows:
        beat = r["beat_id"]
        frames = int(r["timeline_frames"])
        src_val = r["selected_source_file"].strip()
        src_name = Path(src_val).name
        src_in_raw = (r.get("source_frame_in") or "").strip()
        src_out_raw = (r.get("source_frame_out") or "").strip()
        src_in = int(src_in_raw) if src_in_raw != "" else None
        src_out = int(src_out_raw) if src_out_raw != "" else None

        if (not src_val.startswith("PENDING")) and (src_name in QUARANTINED_SOURCES or src_val in QUARANTINED_SOURCES):
            quarantine_hits.append(f"{beat}: bound to quarantined source '{src_val}'")

        if src_val.startswith("PENDING"):
            missing.append((beat, frames, r["gate_status"]))
            continue

        seg = resolve_segment(beat, src_val, seg_dir, frames)
        if seg is None or not seg.is_file():
            if requires_native_conform_sidecar(beat):
                fail_closed_errors.append(
                    f"Beat {beat} ({frames}f): missing required native 1:1 .conform.json-backed conform segment "
                    f"in {seg_dir} (legacy retimed 3B and frozen 4B segments are rejected)"
                )
            else:
                missing.append((beat, frames, f"segment not found in {seg_dir}"))
            continue
        if seg.name in QUARANTINED_SOURCES:
            quarantine_hits.append(f"{beat}: resolved segment '{seg.name}' is quarantined")
        if requires_native_conform_sidecar(beat):
            ok_sc, sc_err = validate_native_1to1_sidecar(beat, seg)
            if not ok_sc:
                fail_closed_errors.append(sc_err)
                continue
        plan.append({
            "beat": beat,
            "frames": frames,
            "path": seg,
            "source_frame_in": src_in,
            "source_frame_out": src_out,
        })

    print(
        f"EDL: {edl_path.name} ({len(rows)} beats, {edl_total_frames} exact frames = "
        f"{edl_total_frames / FPS:.4f}s | format={out_fmt.upper()} | grain={'ON' if args.grain else 'OFF'})"
    )
    for item in plan:
        win = (
            f"src[{item['source_frame_in']}..{item['source_frame_out']}]"
            if item["source_frame_in"] is not None
            else "exact-seg"
        )
        print(f"  READY   {item['beat']:10s} {item['frames']:4d}f ({win}) <- {item['path'].name}")
    for beat, frames, reason in missing:
        print(f"  MISSING {beat:10s} {frames:4d}f ({reason})")
    for q in quarantine_hits:
        print(f"  WARN [QUARANTINED] {q}", file=sys.stderr)
    for fc_err in fail_closed_errors:
        print(f"  ERROR [FAIL-CLOSED] {fc_err}", file=sys.stderr)

    if fail_closed_errors:
        print(
            "BLOCKED [FAIL-CLOSED]: 3B_v3 and 4B require native 1:1 .conform.json-backed segments; "
            "retimed 3B and frozen 4B files are banned.",
            file=sys.stderr,
        )
        return 1

    if quarantine_hits and not args.allow_quarantined_rough:
        print(
            "BLOCKED: EDL or resolved segment contains quarantined media. Replace Beat 2A with native 1080p Veo 3.1.",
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
        if shutil.which("ffprobe"):
            for item in plan:
                info = probe_video(item["path"])
                if requires_native_conform_sidecar(item["beat"]):
                    ok_sc, sc_err = validate_native_1to1_sidecar(item["beat"], item["path"], actual_frames=info["frames"])
                    if not ok_sc:
                        print(f"DRY RUN FAIL-CLOSED: {sc_err}", file=sys.stderr)
                        return 1
                try:
                    needs_trim, r_in, r_out = compute_trim_window(item, info["frames"])
                except ValueError as exc:
                    print(f"DRY RUN OFFSET FAIL: {exc}", file=sys.stderr)
                    return 1
                mode_note = f"trim[{r_in}:{r_out}]" if needs_trim else "1:1 pass-through (no second trim)"
                print(f"  OFFSET  {item['beat']:10s} -> {mode_note}")
        print(f"DRY RUN OK: would assemble {len(plan)} segment(s) totaling {expected_frames} frames -> {out_name}")
        return 3 if partial else 0

    for tool in ("ffmpeg", "ffprobe"):
        if shutil.which(tool) is None:
            print(f"BLOCKED: required tool '{tool}' not found on PATH", file=sys.stderr)
            return 2

    trim_plan: list[tuple[bool, int, int]] = []
    for item in plan:
        info = probe_video(item["path"])
        if (info["width"], info["height"]) != (WIDTH, HEIGHT):
            print(f"SEGMENT QC FAIL: {item['beat']} is {info['width']}x{info['height']} (expected 1920x1080)", file=sys.stderr)
            return 1
        if info["fps"] != "24/1":
            print(f"SEGMENT QC FAIL: {item['beat']} fps is {info['fps']} (expected 24/1)", file=sys.stderr)
            return 1
        if requires_native_conform_sidecar(item["beat"]):
            ok_sc, sc_err = validate_native_1to1_sidecar(item["beat"], item["path"], actual_frames=info["frames"])
            if not ok_sc:
                print(f"SEGMENT FAIL-CLOSED: {sc_err}", file=sys.stderr)
                return 1
        try:
            trim_plan.append(compute_trim_window(item, info["frames"]))
        except ValueError as exc:
            print(f"SEGMENT OFFSET FAIL: {exc}", file=sys.stderr)
            return 1

    out_path = args.out_dir.resolve() / out_name
    if out_path.exists() and not args.overwrite:
        print(f"BLOCKED: output already exists: {out_path} (pass --overwrite)", file=sys.stderr)
        return 2
    args.out_dir.mkdir(parents=True, exist_ok=True)

    work_pix_fmt = "yuv422p10le" if out_fmt == "prores" else "yuv420p"
    inputs: list[str] = []
    filters: list[str] = []
    labels: list[str] = []
    beats = [i["beat"] for i in plan]
    end_idx = beats.index("4B") if ("4B" in beats and beats.index("4B") > 0 and not args.no_endcard_fade) else None

    for idx, (item, (needs_trim, rel_in, rel_out_excl)) in enumerate(zip(plan, trim_plan)):
        inputs += ["-i", str(item["path"])]
        nf = item["frames"]
        ops: list[str] = []
        if needs_trim:
            ops.append(f"trim=start_frame={rel_in}:end_frame={rel_out_excl}")
        ops.append("setpts=PTS-STARTPTS")
        ops.append(f"fps={FPS}")
        ops.append(f"format={work_pix_fmt}")
        if end_idx is not None and idx == end_idx - 1 and nf > 6:
            st = (nf - 5) / FPS
            ops.append(f"fade=t=out:st={st:.6f}:d={5 / FPS:.6f}")
        if end_idx is not None and idx == end_idx and nf > 8:
            ops.append(f"fade=t=in:st={2 / FPS:.6f}:d={5 / FPS:.6f}")
        filters.append(f"[{idx}:v]{','.join(ops)}[v{idx}]")
        labels.append(f"[v{idx}]")

    if args.grain:
        gs = max(1, min(args.grain_strength, 20))
        filters.append(f"{''.join(labels)}concat=n={len(labels)}:v=1:a=0[vcat]")
        filters.append(f"[vcat]noise=c0s={gs}:c0f=t+u,format={work_pix_fmt}[vout]")
    else:
        filters.append(f"{''.join(labels)}concat=n={len(labels)}:v=1:a=0[vout]")

    bt709_flags = [
        "-color_primaries", "bt709",
        "-color_trc", "bt709",
        "-colorspace", "bt709",
        "-color_range", "tv",
    ]
    if out_fmt == "prores":
        v_enc_flags = [
            "-c:v", "prores_ks",
            "-profile:v", "3",
            "-vendor", "apl0",
            "-pix_fmt", "yuv422p10le",
            "-r", str(FPS),
            *bt709_flags,
        ]
        a_enc_flags = ["-c:a", "pcm_s24le", "-ar", "48000", "-ac", "2"]
    else:
        v_enc_flags = [
            "-c:v", "libx264",
            "-profile:v", "high",
            "-level:v", "4.1",
            "-preset", "medium",
            "-crf", "16",
            "-pix_fmt", "yuv420p",
            "-r", str(FPS),
            *bt709_flags,
            "-movflags", "+faststart",
        ]
        a_enc_flags = ["-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2"]

    cmd = ["ffmpeg", "-y", "-v", "error", *inputs]
    if args.printmaster_wav:
        wav = args.printmaster_wav.resolve()
        if not wav.is_file():
            print(f"BLOCKED: printmaster WAV not found: {wav}", file=sys.stderr)
            return 2
        audio_idx = len(plan)
        cmd += [
            "-i", str(wav),
            "-filter_complex", ";".join(filters),
            "-map", "[vout]", "-map", f"{audio_idx}:a:0",
            *v_enc_flags,
            *a_enc_flags,
            "-shortest", str(out_path),
        ]
    else:
        cmd += [
            "-filter_complex", ";".join(filters),
            "-map", "[vout]", "-an",
            *v_enc_flags,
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
                "format": out_fmt,
                "codec": out_info["codec"],
                "pix_fmt": out_info["pix_fmt"],
                "color_space": out_info["color_space"],
                "unified_35mm_grain": args.grain,
                "edl": edl_path.name,
                "partial": partial,
                "assembled_beats": len(plan),
                "frames": out_info["frames"],
                "expected_frames": expected_frames,
                "fps": out_info["fps"],
                "audio_streams": out_info["audio_streams"],
                "trim_windows": [
                    {
                        "beat": it["beat"],
                        "segment": it["path"].name,
                        "trimmed_in_assembly": tr[0],
                        "rel_frame_in": tr[1],
                        "rel_frame_out_excl": tr[2],
                    }
                    for it, tr in zip(plan, trim_plan)
                ],
                "note": "Silent engineering cut; pair with STEM_04_FULL_MIX before Gate G7 review."
                if out_info["audio_streams"] == 0
                else "Muxed with supplied STEM_04_FULL_MIX printmaster WAV; run scripts/qc_final_master.py next.",
            },
            indent=2,
        )
    )
    return 3 if partial else 0


if __name__ == "__main__":
    sys.exit(main())
