#!/usr/bin/env python3
"""Portable private Supabase Storage asset synchronizer (`pull` | `push`) for Euroblend Commercial.

- **Active CoS Production Vault:** Supabase Private Storage (`6` private buckets, `public = false`);
  Google Drive (`pipeline/ASSET_LOCATIONS.md`) serves as the owner-only cold-backup mirror.
- **DRY-RUN BY DEFAULT:** Makes zero network writes or downloads unless `--execute` is explicitly passed.
- Maps gitignored local directories to the 6 private buckets in `supabase/001_commercial_production_ledger.sql`
  and `TOOL_ROLES.md` §3:
    1. `commercial-refs-private`     <-> `pipeline/02-approved-references/` (includes `.mp4`/`.mov` for locked Beat 0 v13 + `1862_upright.jpg`)
    2. `commercial-raw-ai-takes`     <-> `pipeline/03-ai-generated-footage/`
    3. `commercial-finished-1080p24` <-> `pipeline/07-timeline-assets/finished_v2/`
    4. `commercial-audio-stems`      <-> `pipeline/08-audio/stems_48k24b/`
    5. `commercial-brand-kit`        <-> `pipeline/02-approved-references/brand-kit/` (recursive push & pull; includes `.jpg`/`.jpeg`)
    6. `commercial-final-masters`    <-> `pipeline/09-final-exports/` (includes `.srt` captions)
- Verifies SHA-256 digests against `vault-manifest.json` and `.meta.json` sidecars before `push` and immediately after `pull`.
- Refuses to push any quarantined file (`CHIEF_OF_STAFF.md` §6.2).
- Uses Python standard library `urllib.request` with `SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY`
  (never echoes or logs secret tokens; zero hardcoded workstation paths).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BUCKET_SPECS = {
    "commercial-refs-private": {
        "rel_dir": Path("pipeline/02-approved-references"),
        "extensions": {".png", ".jpg", ".jpeg", ".webp", ".mp4", ".mov"},
        "recursive": False,
    },
    "commercial-raw-ai-takes": {
        "rel_dir": Path("pipeline/03-ai-generated-footage"),
        "extensions": {".mp4", ".mov"},
        "recursive": False,
    },
    "commercial-finished-1080p24": {
        "rel_dir": Path("pipeline/07-timeline-assets/finished_v2"),
        "extensions": {".mp4", ".mov", ".png"},
        "recursive": False,
    },
    "commercial-audio-stems": {
        "rel_dir": Path("pipeline/08-audio/stems_48k24b"),
        "extensions": {".wav", ".flac"},
        "recursive": False,
    },
    "commercial-brand-kit": {
        "rel_dir": Path("pipeline/02-approved-references/brand-kit"),
        "extensions": {".svg", ".eps", ".ai", ".pdf", ".png", ".jpg", ".jpeg", ".webp", ".otf", ".ttf"},
        "recursive": True,
    },
    "commercial-final-masters": {
        "rel_dir": Path("pipeline/09-final-exports"),
        "extensions": {".mp4", ".mov", ".wav", ".srt"},
        "recursive": False,
    },
}

KNOWN_SHA256 = {
    "2455.png": "75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9",
    "2456.png": "75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9",
    "2456_highres_c2f0bb6.png": "d288a93b39ad35443cdd132f74217af930e53d6511151ef882a6a8c84bc7f8c4",
    "1857.jpg": "fee89d2df9b34c329380ba85649aab98e55773951efb54023dc389041966052f",
    "1862.jpg": "f4a7e5a7227293724b9251ca6697c045d3b81414fc796a3ea6741a53e824f9ec",
    "0B_fork-split_omni-1.2-flash_v01.mp4": "30dfd4f10e1e2b3ad65c7a76d38ff54b3c57728d1b7180b4f6275172ddbcdd82",
    "2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4": "1b78094ab252e85c2d7ff5aee309feadb66c7afa767a19ef1c6ab5d1aa672f94",
}

QUARANTINED_EXACT_NAMES = {
    "7cs6x.mp4",
    "ozpcu.mp4",
    "9tv0d.mp4",
    "uo0vi.mp4",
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
    "cuta_05_beat2a-fallback_graded_96f_1080p24.mp4",
    "guide_2a_v2_fallback_48k24b.wav",
}

QUARANTINED_PATTERNS = (
    "7cs6x",
    "beat2a-fallback",
    "2a_v2_fallback",
    "grok_video",
    "m9p72",
    "beat3-rear",
    "beat5b-hammock-v2",
    "beat5b-hammock-v3",
    "huracan-cockpit (1)",
    "huracan-cockpit_1",
    "1798467312544",
    "1798467316716",
    "1798467132590",
    "1798467276312",
    "ozpcu",
    "9tv0d",
    "uo0vi",
)


def default_repo_root() -> Path:
    env_root = os.environ.get("EUROBLEND_REPO_ROOT")
    return Path(env_root).resolve() if env_root else Path(__file__).resolve().parent.parent


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_expected_hashes(repo: Path) -> dict[str, str]:
    expected = dict(KNOWN_SHA256)
    vault_manifest = repo / "pipeline" / "01-original-footage" / "vault-manifest.json"
    if vault_manifest.is_file():
        try:
            v_data = json.loads(vault_manifest.read_text())
            for item in v_data.get("assets", []):
                if item.get("filename") and item.get("sha256"):
                    expected[item["filename"]] = item["sha256"]
        except json.JSONDecodeError:
            pass
    gen_dir = repo / "pipeline" / "03-ai-generated-footage"
    if gen_dir.is_dir():
        for meta_file in gen_dir.glob("*.meta.json"):
            try:
                data = json.loads(meta_file.read_text())
                if data.get("filename") and data.get("video_sha256"):
                    expected[data["filename"]] = data["video_sha256"]
            except json.JSONDecodeError:
                pass
    return expected


def is_quarantined_name(name: str) -> bool:
    low = name.lower()
    return (low in QUARANTINED_EXACT_NAMES) or any(tok in low for tok in QUARANTINED_PATTERNS)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("action", choices=("pull", "push"), help="Direction: 'pull' from Supabase or 'push' to Supabase")
    p.add_argument(
        "--bucket",
        action="append",
        choices=tuple(BUCKET_SPECS.keys()),
        default=[],
        help="Optional specific bucket(s) to sync (defaults to all 6 private buckets)",
    )
    p.add_argument(
        "--execute",
        action="store_true",
        help="Execute live HTTP transfers against Supabase Storage (default without --execute is DRY-RUN)",
    )
    p.add_argument("--dry-run", action="store_true", default=False, help="Explicitly request dry-run mode (already default)")
    p.add_argument("--include-quarantined-archive", action="store_true", help="Allow syncing archived fallback segment if explicitly needed")
    p.add_argument("--overwrite", action="store_true", help="Overwrite existing local files on pull or upsert on push")
    p.add_argument("--repo-root", type=Path, default=default_repo_root(), help="Repository root override")
    return p.parse_args()


def storage_request(url: str, key: str, method: str, data: bytes | None = None, headers: dict | None = None) -> bytes:
    hdrs = {
        "Authorization": f"Bearer {key}",
        "apikey": key,
    }
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(req, timeout=120) as resp:
        return resp.read()


def list_remote_objects(base_url: str, key: str, bucket: str, recursive: bool = False, prefix: str = "") -> list[str]:
    url = f"{base_url.rstrip('/')}/storage/v1/object/list/{bucket}"
    results: list[str] = []
    offset = 0
    limit = 500
    while True:
        payload = json.dumps({"prefix": prefix, "limit": limit, "offset": offset}).encode("utf-8")
        raw = storage_request(url, key, "POST", data=payload, headers={"Content-Type": "application/json"})
        items = json.loads(raw.decode("utf-8"))
        if not isinstance(items, list) or not items:
            break
        for it in items:
            if not isinstance(it, dict):
                continue
            name = (it.get("name") or "").strip("/")
            if not name or name == ".emptyFolderPlaceholder":
                continue
            full_key = f"{prefix}{name}" if prefix else name
            if it.get("id"):
                results.append(full_key)
            elif recursive:
                results.extend(list_remote_objects(base_url, key, bucket, recursive=True, prefix=f"{full_key}/"))
        if len(items) < limit:
            break
        offset += limit
    return sorted(results)


def main() -> int:
    args = parse_args()
    repo = args.repo_root.resolve()
    dry_run = (not args.execute) or args.dry_run
    buckets = args.bucket or list(BUCKET_SPECS.keys())
    expected_hashes = load_expected_hashes(repo)

    supa_url = os.environ.get("SUPABASE_URL", "").strip()
    supa_key = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "").strip()

    if not dry_run and (not supa_url or not supa_key):
        print(
            "BLOCKED: --execute requires SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY in environment.",
            file=sys.stderr,
        )
        return 2

    mode_str = "DRY-RUN (default; pass --execute for live transfer)" if dry_run else "LIVE EXECUTE"
    print(f"Supabase Active Private Vault Sync | action={args.action.upper()} | mode={mode_str}")

    errors: list[str] = []
    operations: list[dict] = []

    if args.action == "push":
        for b_name in buckets:
            spec = BUCKET_SPECS[b_name]
            local_dir = repo / spec["rel_dir"]
            if not local_dir.is_dir():
                print(f"  [SKIP] {b_name:28s} <- {spec['rel_dir']} (directory not present locally)")
                continue
            iterator = local_dir.rglob("*") if spec["recursive"] else local_dir.glob("*")
            files = sorted(
                f for f in iterator if f.is_file() and f.suffix.lower() in spec["extensions"]
            )
            for fp in files:
                rel_key = fp.relative_to(local_dir).as_posix()
                if is_quarantined_name(fp.name) and not args.include_quarantined_archive:
                    print(f"  [QUARANTINE-SKIP] {b_name}/{rel_key} (excluded by Chief of Staff §6.2)")
                    continue
                digest = sha256_file(fp)
                exp = expected_hashes.get(fp.name)
                if exp and digest != exp:
                    errors.append(f"SHA-256 mismatch before push on {fp.name}: got {digest}, expected {exp}")
                    continue
                operations.append(
                    {
                        "bucket": b_name,
                        "object_key": rel_key,
                        "local_path": str(fp.relative_to(repo)),
                        "size_bytes": fp.stat().st_size,
                        "sha256": digest,
                        "hash_verified_against_register": bool(exp),
                    }
                )
                if dry_run:
                    print(f"  [PLAN-PUSH] {b_name}/{rel_key} ({fp.stat().st_size} B, sha256={digest[:16]}...)")
                else:
                    mime = mimetypes.guess_type(fp.name)[0] or "application/octet-stream"
                    enc_key = urllib.parse.quote(rel_key, safe="/")
                    obj_url = f"{supa_url.rstrip('/')}/storage/v1/object/{b_name}/{enc_key}"
                    try:
                        storage_request(
                            obj_url,
                            supa_key,
                            "POST",
                            data=fp.read_bytes(),
                            headers={
                                "Content-Type": mime,
                                "x-upsert": "true" if args.overwrite else "false",
                            },
                        )
                        print(f"  [PUSHED]    {b_name}/{rel_key} ({fp.stat().st_size} B)")
                    except urllib.error.HTTPError as exc:
                        errors.append(f"HTTP {exc.code} pushing {b_name}/{rel_key}: {exc.reason}")

    elif args.action == "pull":
        for b_name in buckets:
            spec = BUCKET_SPECS[b_name]
            local_dir = repo / spec["rel_dir"]
            if dry_run:
                known_for_bucket = []
                if b_name == "commercial-refs-private":
                    known_for_bucket = [
                        "2456_highres_c2f0bb6.png",
                        "2455.png",
                        "2456.png",
                        "1857.jpg",
                        "1862.jpg",
                        "1862_upright.jpg (when generated)",
                        "<locked_beat0_v13_master>.mp4/.mov (when ingested)",
                    ]
                elif b_name == "commercial-raw-ai-takes":
                    known_for_bucket = ["0B_fork-split_omni-1.2-flash_v01.mp4", "2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4"]
                rec_note = "recursive" if spec["recursive"] else "top-level"
                print(
                    f"  [PLAN-PULL] {b_name:28s} -> {spec['rel_dir']}/ [{rec_note}] "
                    + (f"(targets: {', '.join(known_for_bucket)})" if known_for_bucket else "(list & SHA-verify remote objects)")
                )
                operations.append({"bucket": b_name, "target_dir": str(spec["rel_dir"]), "recursive": spec["recursive"], "registered_targets": known_for_bucket})
            else:
                try:
                    remote_names = list_remote_objects(supa_url, supa_key, b_name, recursive=bool(spec["recursive"]))
                except urllib.error.HTTPError as exc:
                    errors.append(f"HTTP {exc.code} listing {b_name}: {exc.reason}")
                    continue
                local_dir.mkdir(parents=True, exist_ok=True)
                for r_name in remote_names:
                    if Path(r_name).suffix.lower() not in spec["extensions"]:
                        continue
                    if is_quarantined_name(Path(r_name).name) and not args.include_quarantined_archive:
                        print(f"  [QUARANTINE-SKIP] {b_name}/{r_name} (excluded by Chief of Staff §6.2)")
                        continue
                    dest = local_dir / r_name
                    if dest.exists() and not args.overwrite:
                        print(f"  [EXISTS]    {dest.relative_to(repo)} (pass --overwrite to re-download)")
                        continue
                    enc_key = urllib.parse.quote(r_name, safe="/")
                    obj_url = f"{supa_url.rstrip('/')}/storage/v1/object/{b_name}/{enc_key}"
                    try:
                        raw_bytes = storage_request(obj_url, supa_key, "GET")
                    except urllib.error.HTTPError as exc:
                        errors.append(f"HTTP {exc.code} pulling {b_name}/{r_name}: {exc.reason}")
                        continue
                    digest = hashlib.sha256(raw_bytes).hexdigest()
                    exp = expected_hashes.get(Path(r_name).name)
                    if exp and digest != exp:
                        errors.append(
                            f"INTEGRITY REJECT on pull {b_name}/{r_name}: sha256 {digest} != expected {exp}"
                        )
                        continue
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(raw_bytes)
                    print(f"  [PULLED]    {dest.relative_to(repo)} ({len(raw_bytes)} B, sha256={digest[:16]}...)")

    print(f"Summary: {len(operations)} item(s) planned/processed, {len(errors)} error(s).")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
