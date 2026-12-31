# Scripts — Finishing, QC and Assembly

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../CHIEF_OF_STAFF.md). All outputs are unapproved until Mark approves them and must keep the `TEMP_ROUGH_` prefix when they are edits.

All scripts resolve paths relative to the repository root (`Path(__file__)`), so they run from any clone. None depends on the old cloud-VM paths. Optional QC proof copies can be redirected with `--artifact-dir` or the `EUROBLEND_QC_ARTIFACT_DIR` environment variable.

Requirements: Python 3.10+, FFmpeg/FFprobe (tested with 7.1), Pillow, and `git` on PATH.

## Media availability

The 26 baseline files in the repository root are tracked. Everything under `pipeline/` that is an image, video or audio file is gitignored, including approved references, generated clips, conformed segments and guide WAVs. When those files are absent, the scripts stop with a `BLOCKED:` message (exit code 2) or report `NOT PRESENT`, rather than a stack trace. Restore them from external storage; the storage location is still to be recorded in `CHIEF_OF_STAFF.md` §3.

## Scripts

| Script | Purpose | Notes |
|---|---|---|
| `qc_clip.py` | Generic per-shot technical & Anti-AI pre-QC inspector. | Checks quarantine blocklist, `>= 1920×1080` floor (warns on upscaled native `< 1080p` renders), constant `24/1 fps`, `YDIF` jump-cut spikes and frozen-frame runs, optional `4×4` contact sheet, `0.5 s` stills, and `.meta.json` sidecar. |
| `conform_beat.py` | Generic non-destructive `1080p24` beat conformer. | **Hard-bans `mi_mode=blend` / `tblend` frame blending** (Kill List #4). Strips raw AI audio (`-an`), enforces `TEMP_ROUGH_` prefix by default, blocks quarantined sources, and optionally extracts timing-only `48 kHz / 24-bit` guide WAVs. |
| `assemble_master.py` | Generic EDL-driven timeline & printmaster assembler (`720 f` TV Hero, `1080 f` Director's Cut, or `1195 f` working EDL). | Sub-trims conformed segments to exact EDL `timeline_frames`, keeps optional `4B` fade-through-black inside the exact EDL frame budget (`0` added frames), strips raw clip audio, and optionally muxes `--printmaster-wav`. |
| `qc_final_master.py` | Broadcast TV & Digital/Web printmaster QC gate. | Verifies `1920×1080`, constant `24/1 fps`, exact frame count vs `--edl` CSV, `--profile tv` (`-24.0 LKFS ± 1.0`, `<= -2.0 dBTP`) or `--profile web` (`-14.0 LUFS ± 0.5`, `<= -1.0 dBTP`), and optional 4-stem WAV check. |
| `sync_supabase_assets.py` | Private 6-bucket Supabase Storage sync (`pull` \| `push`). | **Dry-run by default** (pass `--execute` for live HTTP transfers via `SUPABASE_URL` + `SUPABASE_SERVICE_ROLE_KEY`). Verifies SHA-256 pre-push and post-pull; skips quarantined files. |
| `verify_edl_integrity.py` | Audits all 3 EDLs (`1195 f`, `720 f`, `1080 f`), prompt laws in `master-prompts-cut-a.md`, staged hashes, and finished segments. | `--ci` treats missing gitignored media as warnings (`exit 0`) while failing (`exit 1`) on real hash/frame/prompt errors, and explicitly warns on quarantined EDL bindings (`7Cs6X.mp4` on legacy Beat `2A_v2`). |
| `assemble_cut_a.py` | Legacy Cut A `1195 f` working-timeline rough assembler. | Preserved from PR #2; `assemble_master.py` generalizes assembly across all EDLs. |
| `finish_and_validate_602f.py` | Legacy Mission 03 six-segment (`602 f`) Category B finisher (`mi_mode=mci`). | Preserved for reproducibility of the existing `finished_v2/` segments. |
| `conform_test01_0B.py`, `conform_beat2C_ext.py` | Shot-specific Mission 04B/05 conformers (`0B`, `2C-ext`). | Superseded for future beats by `conform_beat.py`. |
| `qc_test01_0B_fork.py`, `qc_beat2C_ext.py` | Shot-specific Mission 04B/05 QC scripts. | Superseded for future beats by `qc_clip.py`. |
| `generate_media_qc.py`, `intake_verify_asset.py` | Baseline media manifest generator & `2455` / `v13` intake checker. | Preserved from Missions 01–03. |
| `archive/conform_existing_beats.py` | **Archived.** Historical script kept for audit history only. | Refuses to run unless `--run-archived` is passed. |

## Known production tasks not solved by these scripts

1. **Beat 4B end card:** replace the frozen 720p AI-rendered card with the official Euro Blend logo (vector) composited over a moving rain plate. Needs the official logo file. Not faked here.
2. **Beat 2A:** produce a true 1080p Porsche cockpit shot to replace the `7Cs6X.mp4` upscale.
3. **Beat 3B decal paint-out:** the PIL vertical-smear clean-up should be replaced by proper roto/clean-plate work if the decal area is visible.
4. **Unified grain/grade pass** across all shots to reduce mixed-model texture differences, after each shot passes.
5. **Audio:** the 4-stem mix is not built by these scripts.
6. **Motion-compensated retime check:** `mi_mode=mci` can still produce warping around fast motion; inspect Beat 3B frame by frame after re-conform. If artifacts appear, use the trim alternative (shorten the beat) instead of blending.

## Quick checks

```bash
python3 -m py_compile scripts/*.py scripts/archive/*.py
for s in scripts/*.py scripts/archive/*.py; do python3 "$s" --help >/dev/null || echo "help failed: $s"; done
python3 scripts/verify_edl_integrity.py
python3 scripts/finish_and_validate_602f.py --check
python3 scripts/assemble_cut_a.py --dry-run --allow-partial
```
