# Scripts — Finishing, QC and Assembly

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../CHIEF_OF_STAFF.md). All outputs are unapproved until Mark approves them and must keep the `TEMP_ROUGH_` prefix when they are edits.

All scripts resolve paths relative to the repository root (`Path(__file__)`), so they run from any clone. None depends on the old cloud-VM paths. Optional QC proof copies can be redirected with `--artifact-dir` or the `EUROBLEND_QC_ARTIFACT_DIR` environment variable.

Requirements: Python 3.10+, FFmpeg/FFprobe (tested with 7.1), Pillow, and `git` on PATH.

## Media availability

The 26 baseline files in the repository root are tracked. Everything under `pipeline/` that is an image, video or audio file is gitignored, including approved references, generated clips, conformed segments and guide WAVs. When those files are absent, the scripts stop with a `BLOCKED:` message (exit code 2) or report `NOT PRESENT`, rather than a stack trace. Restore them from external storage; the storage location is still to be recorded in `CHIEF_OF_STAFF.md` §3.

## Scripts

| Script | Purpose | Notes |
|---|---|---|
| `assemble_cut_a.py` | Builds the Cut A working timeline from `pipeline/07-timeline-assets/cut-a-1195f-edl-template.csv` using the conformed segments in `pipeline/07-timeline-assets/finished_v2/`. | Strips all source audio (`-an`). Hard cuts only, plus a fade-through-black into the 4B end card (5 frames out, 2 black frames inserted, 5 frames in). Output name must start with `TEMP_ROUGH_`; partial assemblies are named `TEMP_ROUGH_PARTIAL_…`. QC checks resolution, fps, frame count, duration and absence of audio. Reports known defects (Beat 2A sub-1080p upscale, Beat 3B, Beat 4B). `--dry-run`, `--allow-partial`, `--no-endcard-fade`, `--overwrite`. Exit codes: 0 ok, 1 QC fail, 2 blocked, 3 partial. The output is silent; add the 4-stem mix before any review. |
| `finish_and_validate_602f.py` | Finishes the six Category B segments (602 frames): grade match, Beat 3B decal paint-out and retime, 4B end card, guide WAVs, QC proofs. | Beat 3B retime now uses `minterpolate mi_mode=mci` (motion-compensated) instead of `mi_mode=blend` (frame blending ghosted rain and faces). Beat 4B guide audio now starts at 08.750 s, the same window as the 4B video (it previously started at 07.000 s). The 4B hold now uses split/loop/concat because `tpad=stop_mode=clone` left the output at 31 frames on FFmpeg 7.1. `--check` runs preflight only. Guide WAVs are timing references only; raw AI audio never enters a delivered mix. It still writes the Beat 2A fallback from `7Cs6X.mp4` (752×416); that segment is dropped from the plan and is reported as a resolution-floor failure by `assemble_cut_a.py`. |
| `conform_test01_0B.py` | Conforms Beat 0B source frames 72–143 to 72 frames at 1080p24. | Needs the gitignored generated clip. |
| `conform_beat2C_ext.py` | Conforms a chosen 77-frame Beat 2C-ext window. | `--start-frame` required. Needs the gitignored generated clip. |
| `verify_edl_integrity.py` | Checks EDL source hashes, staged reference hashes and conformed segment specs. | Reports gitignored files that are not present instead of failing. The finished-segment list was renamed from `EXPECTED_FINISHED_674` to `EXPECTED_FINISHED_SEGMENTS` (it checks 751 frames). |
| `generate_media_qc.py` | Inventory, hashes, loudness, contact sheets. | Optional target directory argument. Running it on the repo root rewrites `source-manifest.json`. |
| `intake_verify_asset.py` | Intake check for the 2455 plate or the Beat 0 v13 master. | `python3 scripts/intake_verify_asset.py <2455|v13> <file>` |
| `qc_test01_0B_fork.py`, `qc_beat2C_ext.py` | Per-shot technical QC and provenance sidecars. | Need the generated clips. |
| `archive/conform_existing_beats.py` | **Archived.** Duplicate of the finishing script that wrote ungraded copies and used frame blending on Beat 3B. | Refuses to run unless `--run-archived` is passed. Kept for history only. |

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
