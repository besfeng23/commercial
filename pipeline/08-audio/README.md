# 08 — Audio Stems, Sound-Spotting Cue Sheets & Music Rights Gate

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../../CHIEF_OF_STAFF.md) and [`audio-production-brief.md`](audio-production-brief.md). All embedded MP4 audio listed below is raw AI/scratch audio and is **muted on import (`-an` / `-inf dB`)**.

## 1. Active Sound-Spotting Cue Sheets & 4 Canonical Stems

- **Active `30 s` (`720 f`) TV Hero Cue Sheet:** [`tv-hero-30s-720f-sound-spotting.csv`](tv-hero-30s-720f-sound-spotting.csv) (`4A` hot ube pour before `3B` hammock mug).
- **Active `45 s` (`1080 f`) Director's Cut Cue Sheet:** [`directors-cut-45s-1080f-sound-spotting.csv`](directors-cut-45s-1080f-sound-spotting.csv) (`3A` `120 f` summit payoff, `4A` before `3B`).
- **Historical Archive (`1195 f` workprint order):** [`cut-a-sound-spotting-and-mix-cue-sheet.csv`](cut-a-sound-spotting-and-mix-cue-sheet.csv) *(historical only — superseded by `30 s` and `45 s` cue sheets)*.
- **4 Canonical `48 kHz / 24-bit` WAV Stems:** `STEM_01_ENGINES_SFX`, `STEM_02_FOLEY_AMBIENCE`, `STEM_03_MUSIC`, `STEM_04_FULL_MIX` (synced via `commercial-audio-stems` private Supabase bucket).
- **3 Loudness Profiles (`qc_final_master.py`):** Broadcast TV (`--profile tv`: `-24.0 LKFS ± 1.0`, `≤ -2.0 dBTP`), EBU R128 (`--profile ebu`: `-23.0 LUFS ± 0.5`, `≤ -1.0 dBTP`), and Digital/Web (`--profile web`: `-14.0 LUFS ± 0.5`, `≤ -1.0 dBTP`).

## 2. Baseline Source Clip Embedded Audio Telemetry (Mission 01 Audit — Muted on Conform)

| Source Clip | Sample Rate | Integrated Loudness (`I`) | True Peak (`dBTP`) | Audio Assessment |
|---|---:|---:|---:|---|
| `rear-lock.mp4` | `32000 Hz` 2ch | `-15.8 LUFS` | `-0.6 dBFS` | Raw scratch audio; extracted to timing-only `guide_1_v10_48k24b.wav`, muted in picture conform. |
| `huracan-cockpit.mp4` (`+ (1)`) | `48000 Hz` 2ch | `-19.8 LUFS` | `-8.2 dBFS` | Raw scratch audio (`huracan-cockpit (1).mp4` duplicate quarantined); timing-only guide extracted. |
| `7Cs6X.mp4` | `48000 Hz` 2ch | `-18.5 LUFS` | `-7.0 dBFS` | Quarantined `752×416` clip. |
| `oZPcu.mp4` | `48000 Hz` 2ch | `-13.9 LUFS` | `-3.9 dBFS` | Quarantined `752×416` clip. |
| `9Tv0D.mp4` | `48000 Hz` 2ch | `-19.5 LUFS` | `-8.1 dBFS` | Quarantined `752×416` clip. |
| `Uo0vI.mp4` | `32000 Hz` 2ch | `-12.6 LUFS` | **`+3.5 dBFS`** | **Quarantined `736×416` two-car wet-bend rear chase with `+3.5 dBTP` clipped audio.** |
| `m9p72.mp4` | `32000 Hz` 2ch | `-10.2 LUFS` | **`+0.2 dBFS`** | Quarantined `736×416` clip (`EIVE` plate defect + `+0.2 dBTP` clipping). |
| `beat3-rear.mp4` | `32000 Hz` 2ch | `-19.2 LUFS` | `-3.4 dBFS` | Quarantined `1280×704` Ford F-150 clip. |
| `beat5b-hammock.mp4` | `48000 Hz` 2ch | `-44.5 LUFS` | `-28.3 dBFS` | Near-silent floor; replaced by `STEM_02_FOLEY_AMBIENCE` + `STEM_03_MUSIC`. |
| `beat5b-hammock-v2.mp4` | `32000 Hz` 2ch | `-39.4 LUFS` | `-7.2 dBFS` | Quarantined alternate. |
| `beat5b-hammock-v3.mp4` | `32000 Hz` 2ch | `-36.7 LUFS` | `-9.3 dBFS` | Quarantined alternate. |
| `beat4-pour (2).mp4` | `48000 Hz` 2ch | `-45.1 LUFS` | `-25.4 dBFS` | Near-silent floor; replaced by tactile hot pour/steam foley & felt piano in `STEM_02` + `STEM_03`. |
