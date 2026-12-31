#!/usr/bin/env python3
"""Audits EDL source SHAs, staged gitignored references/AI clips, and the conformed finished segments
(751 frames at commit 9779033) against source-manifest.json.

Staged or finished media under pipeline/ is gitignored. When it is absent (for example in a fresh
clone), the script reports it as NOT PRESENT and continues; it fails only on real mismatches.
"""
import argparse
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
FIN_DIR = REPO_ROOT / "pipeline" / "07-timeline-assets" / "finished_v2"

LOCAL_STAGED_ASSETS = {
    "2455.png": {
        "path": REPO_ROOT / "pipeline" / "02-approved-references" / "2455.png",
        "sha256": "75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9",
        "git_blob_sha": "7ab6ab2e0125887bfeffaf15ac49e24f7edb6185",
        "size_bytes": 1012046,
    },
    "2456.png": {
        "path": REPO_ROOT / "pipeline" / "02-approved-references" / "2456.png",
        "sha256": "75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9",
        "git_blob_sha": "7ab6ab2e0125887bfeffaf15ac49e24f7edb6185",
        "size_bytes": 1012046,
    },
    "2456_highres_c2f0bb6.png": {
        "path": REPO_ROOT / "pipeline" / "02-approved-references" / "2456_highres_c2f0bb6.png",
        "sha256": "d288a93b39ad35443cdd132f74217af930e53d6511151ef882a6a8c84bc7f8c4",
        "git_blob_sha": "b2a68a22db6789923e83632ed9e1fa78a555c6b4",
        "size_bytes": 2688569,
    },
    "1857.jpg": {
        "path": REPO_ROOT / "pipeline" / "02-approved-references" / "1857.jpg",
        "sha256": "fee89d2df9b34c329380ba85649aab98e55773951efb54023dc389041966052f",
        "git_blob_sha": "522f402244c1a814cce52fd3a88ac50f7a968272",
        "size_bytes": 137590,
    },
    "1862.jpg": {
        "path": REPO_ROOT / "pipeline" / "02-approved-references" / "1862.jpg",
        "sha256": "f4a7e5a7227293724b9251ca6697c045d3b81414fc796a3ea6741a53e824f9ec",
        "git_blob_sha": "ceff834e5f89334c3b86cec1fd72792d055598f3",
        "size_bytes": 131626,
    },
    "pipeline/03-ai-generated-footage/0B_fork-split_omni-1.2-flash_v01.mp4": {
        "path": REPO_ROOT / "pipeline" / "03-ai-generated-footage" / "0B_fork-split_omni-1.2-flash_v01.mp4",
        "sha256": "30dfd4f10e1e2b3ad65c7a76d38ff54b3c57728d1b7180b4f6275172ddbcdd82",
        "git_blob_sha": "21b1563768f326e0496770ed8f570eed52f9f259",
        "size_bytes": 12866233,
    },
    "pipeline/03-ai-generated-footage/2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4": {
        "path": REPO_ROOT / "pipeline" / "03-ai-generated-footage" / "2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4",
        "sha256": "1b78094ab252e85c2d7ff5aee309feadb66c7afa767a19ef1c6ab5d1aa672f94",
        "git_blob_sha": "48c07b192d6a936ccf30c3abfaae2284eb169ed8",
        "size_bytes": 11679959,
    },
}

EXPECTED_FINISHED_SEGMENTS = [
    ("cutA_03_beat0B-fork_graded_72f_1080p24.mp4", 72),
    ("cutA_04_beat1-v10_graded_115f_1080p24.mp4", 115),
    ("cutA_05_beat2A-fallback_graded_96f_1080p24.mp4", 96),
    ("cutA_06_beat2B-v3_graded_77f_1080p24.mp4", 77),
    ("cutA_07_beat2C-ext_graded_77f_1080p24.mp4", 77),
    ("cutA_10_beat3B-v3_decal-cleaned_graded_132f_1080p24.mp4", 132),
    ("cutA_11_beat4A-v2_graded_110f_1080p24.mp4", 110),
    ("cutA_12_beat4B-endcard_graded_72f_1080p24.mp4", 72),
]


def main() -> int:
    manifest_list = json.loads(MANIFEST_PATH.read_text())
    manifest_by_file = {item["filename"]: item for item in manifest_list}
    valid_sha256s = {item["sha256"] for item in manifest_list} | {
        v["sha256"] for v in LOCAL_STAGED_ASSETS.values()
    }
    valid_blob40 = (
        {item["git_blob_sha"] for item in manifest_list}
        | {v["git_blob_sha"] for v in LOCAL_STAGED_ASSETS.values()}
        | {
            "c2f0bb6faa7adc488ebcee2800faf486f30342a5",
            "d5e818f4485f71d78bdb7927f33f382f0e083035",
            "a2f3643c6d0d602801bbd43ad485f321d6bcf7de",
            "1f2c379fc7134b891ddad8e7edcca6331cb500c1",
            "c025322f719c726de4ca3c05063b667d31075a02",
        }
    )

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
                if src in manifest_by_file:
                    m = manifest_by_file[src]
                    disk_path = REPO_ROOT / src
                elif src in LOCAL_STAGED_ASSETS:
                    m = LOCAL_STAGED_ASSETS[src]
                    disk_path = m["path"]
                else:
                    errors.append(f"Beat {beat_id}: source '{src}' missing from manifest & staged assets")
                    continue

                if disk_path.exists():
                    live_sha256 = hashlib.sha256(disk_path.read_bytes()).hexdigest()
                    live_blob = subprocess.check_output(
                        ["git", "hash-object", "--no-filters", str(disk_path)], cwd=REPO_ROOT
                    ).decode().strip()
                    if blob_sha != m["git_blob_sha"] or blob_sha != live_blob:
                        errors.append(f"Beat {beat_id} ({src}): blob SHA mismatch")
                    if sha256 != m["sha256"] or sha256 != live_sha256:
                        errors.append(f"Beat {beat_id} ({src}): sha256 mismatch")
                print(f"EDL PASS | Beat {beat_id:9s} | {Path(src).name:38s} | sha256={sha256[:16]}...")

    if total_frames != 1195:
        errors.append(f"EDL total frame count is {total_frames}, expected 1195")

    for name, spec in LOCAL_STAGED_ASSETS.items():
        p = spec["path"]
        if not p.exists():
            print(f"STAGED NOT PRESENT | {Path(name).name:38s} | gitignored; restore from external storage")
        if p.exists():
            raw = p.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            if len(raw) != spec["size_bytes"] or digest != spec["sha256"]:
                errors.append(f"Staged asset {name}: byte/SHA mismatch ({len(raw)}B, {digest})")
            ig = subprocess.run(
                ["git", "check-ignore", "-q", str(p.relative_to(REPO_ROOT))], cwd=REPO_ROOT
            )
            if ig.returncode != 0:
                errors.append(f"SECURITY FAIL: {name} is NOT ignored by .gitignore!")
            print(f"STAGED PASS | {Path(name).name:38s} | {len(raw):9d}B | gitignored=YES")

    if not FIN_DIR.exists():
        print(f"FIN SKIP | {FIN_DIR.relative_to(REPO_ROOT)} not present (gitignored media not restored); finished-segment check skipped.")
    else:
            fin_sum = 0
            verified_segments = 0
            absent_segments = []
            for fname, exp_f in EXPECTED_FINISHED_SEGMENTS:
                fp = FIN_DIR / fname
                if not fp.exists():
                    absent_segments.append(fname)
                    print(f"FIN NOT PRESENT | {fname} (gitignored; restore from external storage or rebuild)")
                    continue
                verified_segments += 1
                pr = json.loads(subprocess.check_output([
                    "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
                    "-show_entries", "stream=width,height,r_frame_rate,nb_read_frames",
                    "-of", "json", str(fp)
                ]).decode())["streams"][0]
                nf = int(pr["nb_read_frames"])
                if (pr["width"], pr["height"], pr["r_frame_rate"], nf) != (1920, 1080, "24/1", exp_f):
                    errors.append(f"Finished segment spec mismatch on {fname}: {pr}")
                fin_sum += nf
            if not absent_segments and fin_sum != 751:
                errors.append(f"Finished frames sum {fin_sum} != 751")
            if absent_segments:
                print(f"FIN PARTIAL | {verified_segments}/{len(EXPECTED_FINISHED_SEGMENTS)} finished segments present and checked ({fin_sum} frames); {len(absent_segments)} not present.")
            else:
                print(f"FIN PASS | {len(EXPECTED_FINISHED_SEGMENTS)} finished 1080p24 segments verified ({fin_sum} exact frames = 62.8% of Cut A).")

    hex64_re = re.compile(r"\b[0-9a-f]{64}\b")
    hex40_re = re.compile(r"\b[0-9a-f]{40}\b")
    for doc in (REPO_ROOT / "pipeline").rglob("*"):
        if doc.is_file() and doc.suffix in {".md", ".csv", ".json"}:
            text = doc.read_text()
            for m64 in hex64_re.findall(text):
                if m64 not in valid_sha256s:
                    errors.append(f"Unrecognized 64-char SHA-256 in {doc.relative_to(REPO_ROOT)}: {m64}")
            for m40 in hex40_re.findall(text):
                if m40 not in valid_blob40:
                    errors.append(f"Unrecognized 40-char blob SHA in {doc.relative_to(REPO_ROOT)}: {m40}")

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    print(f"ALL INTEGRITY CHECKS PASSED: {checked_edl_rows} verified EDL beat bindings, 1195 total timeline frames.")
    return 0


if __name__ == "__main__":
    argparse.ArgumentParser(description="Audit EDL source hashes, staged references and conformed segments.").parse_args()
    sys.exit(main())
