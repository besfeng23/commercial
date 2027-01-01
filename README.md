# Euroblend Automotive Commercial Production Archive

> **Start here:** [`CHIEF_OF_STAFF.md`](CHIEF_OF_STAFF.md) is the operating playbook and authority contract for anyone running production from this repository. It defines the source-of-truth order, 7 hard-stop owner gates, credit rules, 10-point Anti-AI Kill List, resolution floor, 4 canonical stems, delivery specs, and 4-block Owner Report. If any file disagrees with it, `CHIEF_OF_STAFF.md` wins.

This repository holds the production controls for the Euroblend stormy-dusk commercial (**Cut A — Huracán Performante edition**): governance, tool lanes, creative brief, master prompts, active `30 s` (`720 f`) and `45 s` (`1080 f`) EDLs and sound-spotting cue sheets, declarative Supabase ledger SQL, portable Python finishing/QC scripts, and GitHub Actions CI.

## Operating documents

- [Chief of Staff playbook](CHIEF_OF_STAFF.md) — authority order, autonomous vs. 7 hard-stop gates (**HS-1..HS-7**), 10-point Anti-AI Kill List, quarantine register, brand memory (`22–28%`), 5-person blind-test thresholds, and 4-block Owner Report.
- [Tool roles & 8-tool stack](TOOL_ROLES.md) — Pandora's Box, Google Flow, Antigravity (`Carbon` / `Helium` / `Neon`), Gemini Pro Web, Grok (media quarantined), GitHub, Supabase (active private vault & ledger), and Vercel (private screening room).
- [Creative brief and audience](production/creative-brief-and-audience.md) — `26–48` audience (PROPOSED), proposition, `4.5–6.5 s` hook, concrete summit arrival → dry Hilux camp payoff, `4A` pour-before-`3B` mug chronology, `4A` packshot cue, and `30 s` / `45 s` cutdowns.
- [Master prompt bible](pipeline/05-production-prompts/master-prompts-cut-a.md) — **the single active source of generation prompts** (`Veo 3.1` hero default, `≤ 3` attachments). Older prompt files in `pipeline/05-production-prompts/` are superseded historical logs.
- [Audio production brief](pipeline/08-audio/audio-production-brief.md) — 4 canonical stems (`STEM_01_ENGINES_SFX`, `STEM_02_FOLEY_AMBIENCE`, `STEM_03_MUSIC`, `STEM_04_FULL_MIX`), active `30 s` & `45 s` sound-spotting CSVs, `tv` / `ebu` / `web` loudness profiles, and **HS-6** music-rights gate.
- [Delivery specs](pipeline/09-final-exports/README.md) — `10-bit` ProRes 422 HQ `.mov` (`BT.709`, `24-bit` PCM), `H.264 High@L4.1` `.mp4`, unified `35mm` post grain, textless master, and `.srt` captions.
- [Media vault & backup locations](pipeline/ASSET_LOCATIONS.md) — active Supabase Private Storage (`6` buckets) + owner-only Google Drive cold-backup mirror (`39` SHA-verified assets cross-checked against [`vault-manifest.json`](pipeline/01-original-footage/vault-manifest.json)).
- [Scripts guide](scripts/README.md) — portable finishing, assembly, QC, storage-sync, and CI verification scripts.

## Production control documents

- [Shot readiness & remaining blockers](pipeline/02-approved-references/missing-references-and-shot-gates.md) — authoritative per-beat gate status and credit reconciliation ledger.
- [Cut A master plan](production/cut-a-master-plan.md) — foundational `1195`-frame (`49.8 s`) narrative plan (archived workprint CSV at [`pipeline/07-timeline-assets/archive/legacy-cut-a-1195f-workprint.csv`](pipeline/07-timeline-assets/archive/legacy-cut-a-1195f-workprint.csv); active broadcast/digital EDLs are [`tv-hero-30s-720f-edl-template.csv`](pipeline/07-timeline-assets/tv-hero-30s-720f-edl-template.csv) and [`directors-cut-45s-1080f-edl-template.csv`](pipeline/07-timeline-assets/directors-cut-45s-1080f-edl-template.csv)).
- [Albert character continuity](production/albert-character-continuity.md) — `1857.jpg` + `1862_upright.jpg` identity hierarchy, `beat5b-hammock.mp4` wardrobe lock, and `≤ 60 f` (`2.50 s`) mechanical face-hold cap.
- [Shot production matrix](production/shot-production-matrix.md) — beat-by-beat source mapping and verification status.
- [Sound design and brand finish](production/sound-design-and-brand.md) — sound narrative, **HS-6** music-rights gate, and 4-line end-card lockup.
- [Asset manifest](production/asset-manifest.md) — baseline `13 JPG + 13 MP4` inventory, blob SHAs, and duplicate-path quarantine notes.
- [Continuity bible](production/continuity-bible.md) — vehicle identities, Condition B overtake sound bridge, rival drivers, and storm-dusk rules.
- [Approved frames](production/approved-frames.md) — owner-approved frame decisions and acceptance criteria.
- [Edit decision log](production/edit-decision-log.md) — dated editorial decisions, audit resolutions, and open owner gates.

## Creative premise

**Two supercars take the road. Albert takes the adventure.**

The Miami Blue Porsche 992 Turbo S (`EVE`) and gloss white Huracán Performante establish wet-canyon speed and spectacle. Albert's topo-wrapped Toyota Hilux pop-up camper peels off onto the rugged mountain trail and is **already parked dry with its awning pitched and kettle steaming** when the supercars pull up ticking at the summit—leading directly into the hot royal-purple ube pour (`4A`), Albert relaxing dry in the hammock with the steaming mug (`3B`), and the **EURO BLEND** end card (`4B`).

## Current production status

- **Active Delivery EDLs (`24/1 fps`):** `30.0 s` TV Hero (`720` exact frames, `26.67%` ube+brand) and `45.0 s` Director's Cut (`1080` exact frames, `27.78%` ube+brand), both splitting `2C-cab-A` (`≤ 60 f` face) + `2C-cab-B` (cutaway), trimming `3A` summit payoff to `96 f` / `120 f`, and placing `4A` pour before `3B` mug.
- **Broadcast-candidate conformed segments:** `7` segments (`655` frames) in `finished_v2/` (`0B`, `1_v10`, `2B_v3`, `2C-ext_v2`, `3B_v3`, `4A_v2`, `4B`; quarantined `752×416` `7Cs6X.mp4` fallback excluded).
- **Resolution Rule (`CHIEF_OF_STAFF.md` §8 #2):** Sub-`720p` upscales are banned (with a single narrow SHA-locked `16:9`-cropped legacy exception for `rear-lock.mp4` `1280×704`); all four legacy sub-`1080p` Category B sources require Mark's `1x` **HS-5** approval before entering a broadcast master.
- **Hero Generation Model:** **`Veo 3.1`** locked for all pending hero beats (`0A`, `2A`, `2C-cab-A`, `2C-cab-B`, `3A`). Next credit spend is gated under **HS-1** (Pandora durable plan + reference thumbnails) and **HS-3** (reconciliation of the `162`-credit Dec 29 gap and observed Dec 31 `716` Flow balance).
- **Private Media Vault:** **Supabase Private Storage** (`6` private buckets via `scripts/sync_supabase_assets.py`) is the active operational vault; Mark's private Google Drive folder (`39` SHA-verified files in [`pipeline/ASSET_LOCATIONS.md`](pipeline/ASSET_LOCATIONS.md)) is the cold-backup mirror.

## Source-media and approval discipline

- Existing root baseline media (`13 JPG + 13 MP4`) is immutable—never overwrite, rename, or delete originals; quarantine is enforced via manifest and script gates.
- Unapproved edits always carry the `TEMP_ROUGH_` prefix until Mark approves under **Gate HS-7**.
- Never deliver a silent cut or unmuted raw AI clip audio; pair picture with the 4 canonical `48 kHz / 24-bit` stems (`STEM_01_ENGINES_SFX` .. `STEM_04_FULL_MIX`).
