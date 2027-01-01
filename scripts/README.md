# Scripts — Finishing, QC, Storage Sync & Assembly

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../CHIEF_OF_STAFF.md) and [`TOOL_ROLES.md`](../TOOL_ROLES.md). All outputs remain prefixed `TEMP_ROUGH_` until Mark approves them under **Gate HS-7**.

All scripts resolve paths relative to the repository root (`Path(__file__).resolve().parent.parent`) and accept `EUROBLEND_*` environment variable overrides—zero hardcoded `/home` paths.

Requirements: Python 3.10+, FFmpeg/FFprobe (7.x for local media encoding/probing; `--help`, `--dry-run`, and `--ci` work on bare Python CI runners without FFmpeg), optional Pillow (`finish_and_validate_602f.py`), and `git`.

## Media availability & storage hierarchy

The `26` baseline files (`13 JPG + 13 MP4`) in the repository root are tracked and immutable. Binary media and personal reference photographs under `pipeline/` are `.gitignore`-protected (and guarded in CI by `git ls-files pipeline/`):

- **Active CoS Production Vault:** **Supabase Private Storage** (`6` private buckets), synced via `python3 scripts/sync_supabase_assets.py pull|push` (dry-run by default; pass `--execute` with `SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY`).
- **Cold-Backup Mirror:** Private owner-only Google Drive folder (`39` SHA-verified files cataloged in [`pipeline/ASSET_LOCATIONS.md`](../pipeline/ASSET_LOCATIONS.md) and cross-verified against [`pipeline/01-original-footage/vault-manifest.json`](../pipeline/01-original-footage/vault-manifest.json)).

## Active Pipeline Scripts

| Script | Purpose | Key Guarantees |
|---|---|---|
| [`qc_clip.py`](qc_clip.py) | Per-shot technical & Anti-AI pre-QC inspector. | `--dry-run` works without FFmpeg; checks quarantine blocklist, resolution floor (`--allow-legacy-sub1080p` flags legacy `720p` + narrow `rear-lock.mp4` `1280×704` exception for Owner `1x` approval), `24/1 fps`, `YDIF` jump cuts, frozen frames, black frames, true source frame numbers (`drawtext` before `select`), `4×4` contact sheet, optional `--smpte-proof`, and `.meta.json` sidecar. |
| [`conform_beat.py`](conform_beat.py) | Non-destructive `1080p24` `BT.709` beat conformer. | **Hard-bans `mi_mode=blend` and `tpad=stop_mode=clone`**. Center-crops to `16:9` before Lanczos `1920×1080` scale (zero vertical stretch on `1280×704` `rear-lock.mp4`), bans sub-`720p` upscales outside the single SHA-locked `rear-lock.mp4` exception, flags all legacy `720p` upscales for Owner `1x` approval, writes `BT.709` tags + `.conform.json` offsets, supports `--format {mp4,prores}`, and extracts exact `src_frames/24.0` guide WAVs (`check=True`). |
| [`assemble_master.py`](assemble_master.py) | EDL-driven timeline & printmaster assembler (`30 s` `720 f` or `45 s` `1080 f`). | Honors EDL `source_frame_in..source_frame_out` offsets while **never double-trimming** an already-trimmed segment; excludes quarantined `beat2A-fallback`; supports **`10-bit` ProRes 422 HQ `.mov` + `24-bit` PCM (`--format prores`)** and `H.264 High@L4.1` `.mp4`; writes `BT.709` tags; optional **`--grain`** unified post-production `35mm` luma grain pass; optional in-budget `4B` fade (`0` extra frames). |
| [`qc_final_master.py`](qc_final_master.py) | Broadcast TV, EBU R128 & Web master QC gate. | Audio-only `-vn` `ebur128=peak=true` measurement across `--profile tv` (`-24.0 LKFS ± 1.0`, `≤ -2.0 dBTP`), `--profile ebu` (`-23.0 LUFS ± 0.5`, `≤ -1.0 dBTP`), and `--profile web` (`-14.0 LUFS ± 0.5`, `≤ -1.0 dBTP`); checks frame count vs EDL, ProRes/H.264 codecs & `BT.709`, `freezedetect` & `blackdetect`, canonical stems `STEM_01_ENGINES_SFX`..`STEM_04_FULL_MIX`, and `--proofs-dir` SMPTE `80%/90%` + `360 px` mobile proofs. |
| [`sync_supabase_assets.py`](sync_supabase_assets.py) | Active 6-bucket private Supabase Storage sync (`pull` \| `push`). | **Dry-run by default**; allows `.mp4`/`.mov` in `commercial-refs-private` (for Beat `0 v13`), `.jpg`/`.jpeg` + recursive folder traversal in `commercial-brand-kit`, `1862_upright.jpg`, and full §6.2 quarantine filtering. |
| [`verify_edl_integrity.py`](verify_edl_integrity.py) | Master CI & local integrity verifier (`--ci`). | Fails CI (`exit 1`) on quarantined bindings in active `30 s` / `45 s` EDLs, cross-checks `ASSET_LOCATIONS.md` against independent `vault-manifest.json`, enforces `≤ 60 f` `2C-cab-A` face cap & `30 s`/`45 s` sound-cue alignment, detects `five-finger` / baked-grain prompt traps, and detects committed binaries via `git ls-files pipeline/`. |
| [`generate_media_qc.py`](generate_media_qc.py), [`intake_verify_asset.py`](intake_verify_asset.py) | Baseline media manifest generator & `2455` / `v13` intake checker. | Full `argparse` `--help` CLI support verified in CI. |
| `assemble_cut_a.py`, `finish_and_validate_602f.py`, `conform_test01_0B.py`, `conform_beat2C_ext.py`, `qc_test01_0B_fork.py`, `qc_beat2C_ext.py` | Legacy Missions 03–05 scripts. | Preserved for reproducibility (`assemble_cut_a.py` points to `archive/legacy-cut-a-1195f-workprint.csv` without `beat2A-fallback`). |
| [`archive/conform_existing_beats.py`](archive/conform_existing_beats.py) | Archived historical script. | Refuses to run unless `--run-archived` is passed. |

## Quick Verification Suite

```bash
python3 -m py_compile scripts/*.py scripts/archive/*.py
for s in scripts/*.py scripts/archive/*.py; do python3 "$s" --help >/dev/null; done
python3 scripts/verify_edl_integrity.py --ci
```
