# 01 — Original Footage Index & Immutable Archive Rules

All 26 baseline source media files (13 JPG stills and 13 MP4 video clips) remain **untouched at their original root paths** in the repository to preserve Git blob identity and prevent broken path references.

## Governance Rules

1. **Zero mutation:** Never overwrite, rename, transcode in-place, or delete any root-level source `.mp4` or `.jpg`.
2. **Machine-verified manifest:** Exact SHA-256 digests, Git blob SHAs, FFprobe video/audio stream metadata, exact decoded frame counts, and EBU R128 loudness measurements for all 26 root files are recorded in [`source-manifest.json`](source-manifest.json).
3. **Incoming original footage (local staging only):**
   - When the locked **`Beat 0 v13`** aerial wet-canyon master is supplied from the owner's archive, stage it locally into `pipeline/02-approved-references/` via `python3 scripts/intake_verify_asset.py v13 <file>` (mapped to private Supabase bucket `commercial-refs-private`) and inspect via `python3 scripts/qc_clip.py --file pipeline/02-approved-references/<file> --beat 0_v13`.
   - Binary media inside `pipeline/` is excluded from Git commits by `.gitignore` unless the owner explicitly authorizes repository inclusion.
