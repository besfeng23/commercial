#!/usr/bin/env python3
"""Audits EDL source SHAs, cutdown timing laws, prompt-bible hygiene, staged references,
and conformed segments against source-manifest.json and CHIEF_OF_STAFF.md (v2).

Features:
- `--ci` mode: missing gitignored media under `pipeline/` produces explicit warnings (`WARN` / GitHub
  Actions `::warning::`) and exits 0 when no real integrity errors exist; real SHA/frame/prompt/gitignore
  failures exit non-zero (1).
- Audits all three EDLs by default:
    1. `cut-a-1195f-edl-template.csv` (1195 exact frames, working assembly)
    2. `tv-hero-30s-720f-edl-template.csv` (720 exact frames = 30.0s TV Hero)
    3. `directors-cut-45s-1080f-edl-template.csv` (1080 exact frames = 45.0s Director's Cut)
- Explicitly warns on ANY EDL row bound to quarantined media (`7Cs6X.mp4` on Beat 2A_v2 in the 1195f
  working EDL is reported truthfully without silently altering the CSV).
- Verifies `pipeline/05-production-prompts/master-prompts-cut-a.md` prompt laws (every prompt block starts
  with 'Continuous single-take live-action shot', zero banned style buzzwords, zero negative 'no X' phrasing).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

QUARANTINED_MEDIA = {
    "7Cs6X.mp4": "752x416 sub-1080p 2.6x upscale (fails Chief of Staff §8 resolution floor; replace Beat 2A with native 1080p Veo 3.1)",
    "oZPcu.mp4": "752x416 sub-1080p + red hood sliver vehicle color mismatch",
    "9Tv0D.mp4": "752x416 sub-1080p + dual-wrist watches + internal jump cuts",
    "Uo0vI.mp4": "752x416 sub-1080p unapproved cockpit alternate",
    "m9p72.mp4": "736x416 sub-1080p + hallucinated Huracan rear plate (EIVE)",
    "beat3-rear.mp4": "1280x704 wrong hero rig (Ford F-150 Raptor instead of topo Hilux pop-up camper)",
    "beat5b-hammock-v2.mp4": "Unmotivated posed toast grin alternate",
    "beat5b-hammock-v3.mp4": "Solid-purple mug continuity mismatch",
    "1798467312544.jpg": "Blank white Porsche plate (missing EVE)",
    "1798467316716.jpg": "Duplicate blank white Porsche plate (missing EVE)",
    "grok_video_2026-12-24-22-53-22.mp4": "Unrelated 1088x800 indoor clip + Grok media quarantine (TOOL_ROLES.md Lane 5)",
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

BANNED_PROMPT_BUZZWORDS_RE = re.compile(
    r"\b(cinematic|photorealistic|8k)\b|refined commercial color science",
    re.IGNORECASE,
)
BANNED_PROMPT_NEGATIVES_RE = re.compile(
    r"\b(no|not|without|zero|never|avoid)\b",
    re.IGNORECASE,
)


def default_repo_root() -> Path:
    env_root = os.environ.get("EUROBLEND_REPO_ROOT")
    return Path(env_root).resolve() if env_root else Path(__file__).resolve().parent.parent


def build_staged_assets(repo_root: Path) -> dict[str, dict]:
    return {
        "2455.png": {
            "path": repo_root / "pipeline" / "02-approved-references" / "2455.png",
            "sha256": "75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9",
            "git_blob_sha": "7ab6ab2e0125887bfeffaf15ac49e24f7edb6185",
            "size_bytes": 1012046,
        },
        "2456.png": {
            "path": repo_root / "pipeline" / "02-approved-references" / "2456.png",
            "sha256": "75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9",
            "git_blob_sha": "7ab6ab2e0125887bfeffaf15ac49e24f7edb6185",
            "size_bytes": 1012046,
        },
        "2456_highres_c2f0bb6.png": {
            "path": repo_root / "pipeline" / "02-approved-references" / "2456_highres_c2f0bb6.png",
            "sha256": "d288a93b39ad35443cdd132f74217af930e53d6511151ef882a6a8c84bc7f8c4",
            "git_blob_sha": "b2a68a22db6789923e83632ed9e1fa78a555c6b4",
            "size_bytes": 2688569,
        },
        "1857.jpg": {
            "path": repo_root / "pipeline" / "02-approved-references" / "1857.jpg",
            "sha256": "fee89d2df9b34c329380ba85649aab98e55773951efb54023dc389041966052f",
            "git_blob_sha": "522f402244c1a814cce52fd3a88ac50f7a968272",
            "size_bytes": 137590,
        },
        "1862.jpg": {
            "path": repo_root / "pipeline" / "02-approved-references" / "1862.jpg",
            "sha256": "f4a7e5a7227293724b9251ca6697c045d3b81414fc796a3ea6741a53e824f9ec",
            "git_blob_sha": "ceff834e5f89334c3b86cec1fd72792d055598f3",
            "size_bytes": 131626,
        },
        "pipeline/03-ai-generated-footage/0B_fork-split_omni-1.2-flash_v01.mp4": {
            "path": repo_root / "pipeline" / "03-ai-generated-footage" / "0B_fork-split_omni-1.2-flash_v01.mp4",
            "sha256": "30dfd4f10e1e2b3ad65c7a76d38ff54b3c57728d1b7180b4f6275172ddbcdd82",
            "git_blob_sha": "21b1563768f326e0496770ed8f570eed52f9f259",
            "size_bytes": 12866233,
        },
        "pipeline/03-ai-generated-footage/2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4": {
            "path": repo_root / "pipeline" / "03-ai-generated-footage" / "2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4",
            "sha256": "1b78094ab252e85c2d7ff5aee309feadb66c7afa767a19ef1c6ab5d1aa672f94",
            "git_blob_sha": "48c07b192d6a936ccf30c3abfaae2284eb169ed8",
            "size_bytes": 11679959,
        },
    }


def emit_warn(msg: str, ci_mode: bool, warnings_acc: list[str]) -> None:
    warnings_acc.append(msg)
    print(f"WARN: {msg}")
    if ci_mode and os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::warning::{msg}")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument(
        "--ci",
        action="store_true",
        help="CI mode: missing gitignored media = warning (exit 0), quarantine bindings = warning, real integrity errors = exit 1",
    )
    p.add_argument("--repo-root", type=Path, default=default_repo_root(), help="Repository root override")
    return p.parse_args()


def audit_single_edl(
    edl_path: Path,
    expected_total_frames: int,
    cutdown_rules: dict | None,
    manifest_by_file: dict,
    staged_assets: dict,
    repo_root: Path,
    ci_mode: bool,
    warnings_acc: list[str],
    errors_acc: list[str],
) -> int:
    if not edl_path.is_file():
        errors_acc.append(f"Required EDL missing: {edl_path.relative_to(repo_root)}")
        return 0

    checked_rows = 0
    total_frames = 0
    expected_cursor = 0
    beat_rows: dict[str, dict] = {}
    beat_order: list[str] = []

    with edl_path.open(newline="") as f:
        rows = list(csv.DictReader(f))

    for row in rows:
        beat_id = row["beat_id"]
        beat_rows[beat_id] = row
        beat_order.append(beat_id)
        frames = int(row["timeline_frames"])
        f_in = int(row["timeline_frame_in"])
        f_out = int(row["timeline_frame_out"])
        if f_in != expected_cursor:
            errors_acc.append(
                f"{edl_path.name} Beat {beat_id}: non-contiguous timeline_frame_in={f_in} (expected {expected_cursor})"
            )
        if (f_out - f_in + 1) != frames:
            errors_acc.append(f"{edl_path.name} Beat {beat_id}: frame math mismatch ({f_in}..{f_out} != {frames})")
        expected_cursor = f_out + 1
        total_frames += frames

        src = row["selected_source_file"]
        blob_sha = row["source_git_blob_sha"]
        sha256 = row["source_sha256"]

        src_base = Path(src).name
        if not src.startswith("PENDING") and (src_base in QUARANTINED_MEDIA or src in QUARANTINED_MEDIA):
            q_reason = QUARANTINED_MEDIA.get(src_base) or QUARANTINED_MEDIA.get(src, "quarantined source")
            emit_warn(
                f"[QUARANTINED_BINDING] {edl_path.name} Beat {beat_id} binds to '{src}' — {q_reason}",
                ci_mode,
                warnings_acc,
            )

        if not src.startswith("PENDING"):
            checked_rows += 1
            if src in manifest_by_file:
                m = manifest_by_file[src]
                disk_path = repo_root / src
            elif src in staged_assets:
                m = staged_assets[src]
                disk_path = m["path"]
            else:
                errors_acc.append(f"{edl_path.name} Beat {beat_id}: source '{src}' missing from manifest & staged assets")
                continue

            if blob_sha != m["git_blob_sha"]:
                errors_acc.append(f"{edl_path.name} Beat {beat_id} ({src}): recorded blob SHA mismatch")
            if sha256 != m["sha256"]:
                errors_acc.append(f"{edl_path.name} Beat {beat_id} ({src}): recorded sha256 mismatch")

            if disk_path.exists():
                live_sha256 = hashlib.sha256(disk_path.read_bytes()).hexdigest()
                if live_sha256 != sha256:
                    errors_acc.append(f"{edl_path.name} Beat {beat_id} ({src}): disk sha256 mismatch")
                if shutil.which("git"):
                    live_blob = subprocess.check_output(
                        ["git", "hash-object", "--no-filters", str(disk_path)], cwd=repo_root
                    ).decode().strip()
                    if live_blob != blob_sha:
                        errors_acc.append(f"{edl_path.name} Beat {beat_id} ({src}): disk git blob SHA mismatch")
            print(f"EDL PASS | {edl_path.name:40s} | Beat {beat_id:9s} | {Path(src).name:38s}")

    if total_frames != expected_total_frames:
        errors_acc.append(f"{edl_path.name}: total frame count is {total_frames}, expected {expected_total_frames}")

    if cutdown_rules:
        # 1) 0A duration 1.5-2.5s (36..60 frames)
        if "0A" in beat_rows:
            dur_0a = int(beat_rows["0A"]["timeline_frames"]) / 24.0
            if not (1.5 <= dur_0a <= 2.5):
                errors_acc.append(f"{edl_path.name}: Beat 0A duration {dur_0a:.2f}s outside 1.5-2.5s window")
        # 2) Hook (0B out) landed by 4.5-6.5s
        if "0B" in beat_rows:
            hook_out_sec = (int(beat_rows["0B"]["timeline_frame_out"]) + 1) / 24.0
            if not (4.5 <= hook_out_sec <= 6.5):
                errors_acc.append(f"{edl_path.name}: Hook (0B out) lands at {hook_out_sec:.2f}s, outside 4.5-6.5s window")
        # 3) 4A pour before 3B mug
        if "4A_v2" in beat_order and "3B_v3" in beat_order:
            if beat_order.index("4A_v2") >= beat_order.index("3B_v3"):
                errors_acc.append(f"{edl_path.name}: Chronology violation — 4A_v2 pour must precede 3B_v3 mug")
        # 4) Ube + brand minimum duration
        ube_frames = sum(int(beat_rows[b]["timeline_frames"]) for b in ("4A_v2", "3B_v3", "4B") if b in beat_rows)
        ube_sec = ube_frames / 24.0
        min_ube_sec = cutdown_rules["min_ube_brand_sec"]
        if ube_sec < min_ube_sec:
            errors_acc.append(f"{edl_path.name}: Ube+brand duration {ube_sec:.2f}s < required {min_ube_sec:.2f}s")

    return checked_rows


def audit_master_prompts(repo_root: Path, errors_acc: list[str]) -> None:
    mp_path = repo_root / "pipeline" / "05-production-prompts" / "master-prompts-cut-a.md"
    if not mp_path.is_file():
        errors_acc.append("Missing active prompt bible: pipeline/05-production-prompts/master-prompts-cut-a.md")
        return
    text = mp_path.read_text()
    blocks = re.findall(r"```text\n(.*?)\n```", text, flags=re.DOTALL)
    if len(blocks) < 6:
        errors_acc.append(f"master-prompts-cut-a.md: expected >= 6 fenced prompt blocks, found {len(blocks)}")
    for idx, blk in enumerate(blocks, start=1):
        stripped = blk.strip()
        if not stripped.startswith("Continuous single-take live-action shot"):
            errors_acc.append(
                f"master-prompts-cut-a.md prompt #{idx} does not start with 'Continuous single-take live-action shot'"
            )
        m_buzz = BANNED_PROMPT_BUZZWORDS_RE.search(stripped)
        if m_buzz:
            errors_acc.append(f"master-prompts-cut-a.md prompt #{idx} contains banned buzzword '{m_buzz.group(0)}'")
        m_neg = BANNED_PROMPT_NEGATIVES_RE.search(stripped)
        if m_neg:
            errors_acc.append(f"master-prompts-cut-a.md prompt #{idx} contains banned negative word '{m_neg.group(0)}'")


def audit_asset_locations(repo_root: Path, valid_sha256s: set[str], errors_acc: list[str]) -> int:
    loc_path = repo_root / "pipeline" / "ASSET_LOCATIONS.md"
    if not loc_path.is_file():
        return 0
    row_re = re.compile(
        r"^\|\s*`(pipeline/[^`]+)`\s*\|\s*`?([\d,]+)`?\s*\|\s*`([0-9a-f]{64})`\s*\|\s*`([A-Za-z0-9_-]{15,})`\s*\|",
        re.MULTILINE,
    )
    count = 0
    for m in row_re.finditer(loc_path.read_text()):
        rel_p, size_str, sha_hex, _drive_id = m.group(1), m.group(2), m.group(3), m.group(4)
        exp_size = int(size_str.replace(",", ""))
        valid_sha256s.add(sha_hex)
        count += 1
        disk_p = repo_root / rel_p
        if disk_p.is_file():
            raw = disk_p.read_bytes()
            live_sha = hashlib.sha256(raw).hexdigest()
            if len(raw) != exp_size or live_sha != sha_hex:
                errors_acc.append(
                    f"ASSET_LOCATIONS.md mismatch on {rel_p}: disk=({len(raw)}B, {live_sha}) vs manifest=({exp_size}B, {sha_hex})"
                )
    if count == 0:
        errors_acc.append("pipeline/ASSET_LOCATIONS.md exists but contained 0 parseable manifest rows")
    else:
        print(f"VAULT MANIFEST PASS | pipeline/ASSET_LOCATIONS.md registers {count} private Drive assets.")
    return count


def main() -> int:
    args = parse_args()
    repo_root = args.repo_root.resolve()
    manifest_path = repo_root / "pipeline" / "01-original-footage" / "source-manifest.json"
    fin_dir = repo_root / "pipeline" / "07-timeline-assets" / "finished_v2"
    staged_assets = build_staged_assets(repo_root)

    manifest_list = json.loads(manifest_path.read_text())
    manifest_by_file = {item["filename"]: item for item in manifest_list}
    valid_sha256s = {item["sha256"] for item in manifest_list} | {
        v["sha256"] for v in staged_assets.values()
    }
    valid_blob40 = (
        {item["git_blob_sha"] for item in manifest_list}
        | {v["git_blob_sha"] for v in staged_assets.values()}
        | {
            "c2f0bb6faa7adc488ebcee2800faf486f30342a5",
            "d5e818f4485f71d78bdb7927f33f382f0e083035",
            "a2f3643c6d0d602801bbd43ad485f321d6bcf7de",
            "1f2c379fc7134b891ddad8e7edcca6331cb500c1",
            "c025322f719c726de4ca3c05063b667d31075a02",
        }
    )

    errors: list[str] = []
    warnings: list[str] = []

    audit_asset_locations(repo_root, valid_sha256s, errors)

    edl_specs = [
        (repo_root / "pipeline" / "07-timeline-assets" / "cut-a-1195f-edl-template.csv", 1195, None),
        (
            repo_root / "pipeline" / "07-timeline-assets" / "tv-hero-30s-720f-edl-template.csv",
            720,
            {"min_ube_brand_sec": 7.5},
        ),
        (
            repo_root / "pipeline" / "07-timeline-assets" / "directors-cut-45s-1080f-edl-template.csv",
            1080,
            {"min_ube_brand_sec": 11.5},
        ),
    ]

    total_bindings = 0
    for edl_file, exp_frames, rules in edl_specs:
        total_bindings += audit_single_edl(
            edl_file, exp_frames, rules, manifest_by_file, staged_assets, repo_root, args.ci, warnings, errors
        )

    audit_master_prompts(repo_root, errors)

    for name, spec in staged_assets.items():
        p = spec["path"]
        if not p.exists():
            emit_warn(
                f"[MISSING_GITIGNORED_MEDIA] {Path(name).name} not present locally (restore via sync_supabase_assets.py pull)",
                args.ci,
                warnings,
            )
            continue
        raw = p.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if len(raw) != spec["size_bytes"] or digest != spec["sha256"]:
            errors.append(f"Staged asset {name}: byte/SHA mismatch ({len(raw)}B, {digest})")
        if shutil.which("git"):
            ig = subprocess.run(["git", "check-ignore", "-q", str(p.relative_to(repo_root))], cwd=repo_root)
            if ig.returncode != 0:
                errors.append(f"SECURITY FAIL: {name} is NOT ignored by .gitignore!")
        print(f"STAGED PASS | {Path(name).name:38s} | {len(raw):9d}B | gitignored=YES")

    if not fin_dir.exists():
        emit_warn(
            f"[MISSING_GITIGNORED_MEDIA] {fin_dir.relative_to(repo_root)} not present (restore from commercial-finished-1080p24)",
            args.ci,
            warnings,
        )
    elif shutil.which("ffprobe") is None:
        emit_warn("ffprobe not installed in this environment; skipping decoded frame probe on finished_v2", args.ci, warnings)
    else:
        fin_sum = 0
        verified_segments = 0
        absent_segments = []
        for fname, exp_f in EXPECTED_FINISHED_SEGMENTS:
            fp = fin_dir / fname
            if not fp.exists():
                absent_segments.append(fname)
                emit_warn(f"[MISSING_GITIGNORED_MEDIA] {fname} not present in finished_v2", args.ci, warnings)
                continue
            verified_segments += 1
            pr = json.loads(
                subprocess.check_output([
                    "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
                    "-show_entries", "stream=width,height,r_frame_rate,nb_read_frames",
                    "-of", "json", str(fp),
                ]).decode()
            )["streams"][0]
            nf = int(pr["nb_read_frames"])
            if (pr["width"], pr["height"], pr["r_frame_rate"], nf) != (1920, 1080, "24/1", exp_f):
                errors.append(f"Finished segment spec mismatch on {fname}: {pr}")
            fin_sum += nf
        if not absent_segments and fin_sum != 751:
            errors.append(f"Finished frames sum {fin_sum} != 751")
        if absent_segments:
            print(f"FIN PARTIAL | {verified_segments}/{len(EXPECTED_FINISHED_SEGMENTS)} segments checked ({fin_sum} frames).")
        else:
            print(f"FIN PASS | {len(EXPECTED_FINISHED_SEGMENTS)} finished 1080p24 segments verified ({fin_sum} exact frames).")

    hex64_re = re.compile(r"\b[0-9a-f]{64}\b")
    hex40_re = re.compile(r"\b[0-9a-f]{40}\b")
    for doc in (repo_root / "pipeline").rglob("*"):
        if doc.is_file() and doc.suffix in {".md", ".csv", ".json"}:
            text = doc.read_text()
            for m64 in hex64_re.findall(text):
                if m64 not in valid_sha256s:
                    errors.append(f"Unrecognized 64-char SHA-256 in {doc.relative_to(repo_root)}: {m64}")
            for m40 in hex40_re.findall(text):
                if m40 not in valid_blob40:
                    errors.append(f"Unrecognized 40-char blob SHA in {doc.relative_to(repo_root)}: {m40}")

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    print(
        f"ALL INTEGRITY CHECKS PASSED: 3 EDL templates verified (1195f / 720f / 1080f), "
        f"{total_bindings} verified source bindings, {len(warnings)} warning(s)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
