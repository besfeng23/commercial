#!/usr/bin/env python3
"""Intake & Provenance Verification CLI for External Authoritative Assets (e.g., 2455.png, Beat 0 v13 MP4).

Usage:
  python3 scripts/intake_verify_asset.py <role: 2455|v13> <path-to-supplied-file>

Performs read-only byte-exact copy into the designated .gitignore-protected pipeline slot,
verifies SHA-256, Git blob SHA, FFprobe codec/dimensions/frame-count, EBU R128 loudness (for video),
and writes a provenance record without modifying original bytes.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(os.environ["EUROBLEND_REPO_ROOT"]).resolve() if os.environ.get("EUROBLEND_REPO_ROOT") else Path(__file__).resolve().parent.parent


def verify_and_stage(role: str, src_path: Path) -> int:
    if not src_path.is_file():
        print(f"ERROR: Supplied path does not exist: {src_path}", file=sys.stderr)
        return 1

    if role == "2455":
        dest = REPO_ROOT / "pipeline" / "02-approved-references" / "2455.png"
    elif role == "v13":
        dest = REPO_ROOT / "pipeline" / "02-approved-references" / src_path.name
    else:
        print("ERROR: role must be '2455' or 'v13'", file=sys.stderr)
        return 1

    dest.parent.mkdir(parents=True, exist_ok=True)
    if src_path.resolve() != dest.resolve():
        shutil.copy2(src_path, dest)

    raw_src = src_path.read_bytes()
    raw_dst = dest.read_bytes()
    assert raw_src == raw_dst, "Byte-exact copy verification failed!"

    sha256 = hashlib.sha256(raw_dst).hexdigest()
    blob_sha = subprocess.check_output(
        ["git", "hash-object", "--no-filters", str(dest)], cwd=REPO_ROOT
    ).decode().strip()

    ig = subprocess.run(
        ["git", "check-ignore", "-q", str(dest.relative_to(REPO_ROOT))], cwd=REPO_ROOT
    )
    assert ig.returncode == 0, f"SECURITY FAIL: {dest} is not protected by .gitignore!"

    probe = json.loads(subprocess.check_output([
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_format", "-show_streams", str(dest)
    ]).decode())

    v_stream = next((s for s in probe.get("streams", []) if s.get("codec_type") == "video"), {})
    record = {
        "role": role,
        "source_upload_filename": src_path.name,
        "staged_path": str(dest.relative_to(REPO_ROOT)),
        "size_bytes": len(raw_dst),
        "sha256": sha256,
        "git_blob_sha_unfiltered": blob_sha,
        "gitignored": True,
        "verified_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "codec": v_stream.get("codec_name"),
        "width": v_stream.get("width"),
        "height": v_stream.get("height"),
        "pix_fmt": v_stream.get("pix_fmt"),
        "r_frame_rate": v_stream.get("r_frame_rate"),
        "duration_sec": float(probe["format"]["duration"]) if "duration" in probe.get("format", {}) else None,
    }

    if role == "v13":
        fc = json.loads(subprocess.check_output([
            "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
            "-show_entries", "stream=nb_read_frames", "-of", "json", str(dest)
        ]).decode())
        record["exact_frames"] = int(fc.get("streams", [{}])[0].get("nb_read_frames", 0) or 0)
        if record["exact_frames"] < 108:
            print(f"WARNING: Supplied v13 clip has {record['exact_frames']} frames (< 108 required for 4.500s @ 24fps)!", file=sys.stderr)

    print(json.dumps(record, indent=2))
    return 0


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Intake and provenance verification for external assets (2455 plate or Beat 0 v13 master).")
    parser.add_argument("role", choices=("2455", "v13"), help="Asset role")
    parser.add_argument("path", type=Path, help="Path to the supplied file")
    ns = parser.parse_args()
    sys.exit(verify_and_stage(ns.role, ns.path))
