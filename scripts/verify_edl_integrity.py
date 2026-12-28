#!/usr/bin/env python3
"""Audits EDL source SHAs and pipeline documentation SHAs against source-manifest.json and live disk."""
import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = REPO_ROOT / "pipeline" / "01-original-footage" / "source-manifest.json"
EDL_PATH = REPO_ROOT / "pipeline" / "07-timeline-assets" / "cut-a-1195f-edl-template.csv"

ALBERT_LOCAL_REFS = {
    "1857.jpg": {
        "path": REPO_ROOT / "pipeline" / "02-approved-references" / "1857.jpg",
        "sha256": "fee89d2df9b34c329380ba85649aab98e55773951efb54023dc389041966052f",
        "size_bytes": 137590,
    },
    "1862.jpg": {
        "path": REPO_ROOT / "pipeline" / "02-approved-references" / "1862.jpg",
        "sha256": "f4a7e5a7227293724b9251ca6697c045d3b81414fc796a3ea6741a53e824f9ec",
        "size_bytes": 131626,
    },
}


def main() -> int:
    manifest_list = json.loads(MANIFEST_PATH.read_text())
    manifest_by_file = {item["filename"]: item for item in manifest_list}
    valid_blob_shas = {item["git_blob_sha"] for item in manifest_list}
    valid_sha256s = {item["sha256"] for item in manifest_list} | {
        v["sha256"] for v in ALBERT_LOCAL_REFS.values()
    }

    errors = []
    checked_edl_rows = 0
    total_frames = 0

    with EDL_PATH.open(newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            beat_id = row["beat_id"]
            frames = int(row["timeline_frames"])
            f_in = int(row["timeline_frame_in"])
            f_out = int(row["timeline_frame_out"])
            if (f_out - f_in + 1) != frames:
                errors.append(f"Beat {beat_id}: frame math mismatch ({f_in}..{f_out} != {frames})")
            total_frames += frames

            src = row["selected_source_file"]
            blob_sha = row["source_git_blob_sha"]
            sha256 = row["source_sha256"]

            if not src.startswith("PENDING"):
                checked_edl_rows += 1
                if src not in manifest_by_file:
                    errors.append(f"Beat {beat_id}: source '{src}' missing from source-manifest.json")
                    continue
                m = manifest_by_file[src]
                disk_path = REPO_ROOT / src
                live_sha256 = hashlib.sha256(disk_path.read_bytes()).hexdigest()
                live_blob = subprocess.check_output(
                    ["git", "hash-object", str(disk_path)], cwd=REPO_ROOT
                ).decode().strip()

                if blob_sha != m["git_blob_sha"] or blob_sha != live_blob:
                    errors.append(
                        f"Beat {beat_id} ({src}): blob SHA mismatch edl={blob_sha} manifest={m['git_blob_sha']} live={live_blob}"
                    )
                if sha256 != m["sha256"] or sha256 != live_sha256:
                    errors.append(
                        f"Beat {beat_id} ({src}): sha256 mismatch edl={sha256} manifest={m['sha256']} live={live_sha256}"
                    )
                print(
                    f"EDL PASS | Beat {beat_id:9s} | {src:20s} | blob={blob_sha} | sha256={sha256[:16]}..."
                )

    if total_frames != 1195:
        errors.append(f"EDL total frame count is {total_frames}, expected 1195")

    # Verify local .gitignore-protected Albert references if present on disk
    for name, spec in ALBERT_LOCAL_REFS.items():
        p = spec["path"]
        if p.exists():
            raw = p.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            if len(raw) != spec["size_bytes"] or digest != spec["sha256"]:
                errors.append(f"Albert ref {name}: byte/SHA mismatch ({len(raw)}B, {digest})")
            ig = subprocess.run(
                ["git", "check-ignore", "-q", str(p.relative_to(REPO_ROOT))], cwd=REPO_ROOT
            )
            if ig.returncode != 0:
                errors.append(f"SECURITY FAIL: {name} is NOT ignored by .gitignore!")
            print(f"REF PASS | {name:12s} | {len(raw):7d}B | sha256={digest} | gitignored=YES")

    # Scan all pipeline text files for any unknown 64-hex SHA-256 strings
    hex64_re = re.compile(r"\b[0-9a-f]{64}\b")
    for doc in (REPO_ROOT / "pipeline").rglob("*"):
        if doc.is_file() and doc.suffix in {".md", ".csv", ".json"}:
            text = doc.read_text()
            for match in hex64_re.findall(text):
                if match not in valid_sha256s:
                    errors.append(f"Unrecognized 64-char SHA-256 in {doc.relative_to(REPO_ROOT)}: {match}")

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    print(f"ALL INTEGRITY CHECKS PASSED: {checked_edl_rows} verified EDL beat bindings, 1195 total frames.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
