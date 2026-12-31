# 08 — Audio Stems, Measured Source Loudness & Music Rights Gate

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../../CHIEF_OF_STAFF.md). Loudness targets and the music-rights gate are governed by [`audio-production-brief.md`](audio-production-brief.md). The −15.0 to −14.5 LUFS target below is superseded by two profiles: Broadcast TV −24.0 LKFS ±1.0 / ≤ −2.0 dBTP, and Digital/Web −14.0 LUFS / ≤ −1.0 dBTP. All embedded MP4 audio listed below is raw AI/scratch audio and is muted on import.

**Standalone Audio Files in Baseline Repository:** `0` (no `.wav`, `.mp3`, `.flac`, or `.m4a` stems are committed in `main`).  
**Embedded MP4 Audio Streams:** All 13 baseline `.mp4` files carry stereo AAC audio streams (`48000 Hz` or `32000 Hz`), measured via FFmpeg `volumedetect` and `ebur128=peak=true` during Mission 01:

| Source Clip | Sample Rate | Integrated Loudness (`I`) | True Peak (`dBTP`) | Audio Assessment |
|---|---:|---:|---:|---|
| `rear-lock.mp4` | `32000 Hz` 2ch | `-15.8 LUFS` | `-0.6 dBFS` | Strong AI-generated wet-road + engine ambience; usable guide/layer, replace/augment w/ authentic flat-six + V10 stems. |
| `huracan-cockpit.mp4` | `48000 Hz` 2ch | `-19.8 LUFS` | `-8.2 dBFS` | Clean cabin engine rumble; usable interior bed layer for Beat `2B`. |
| `7Cs6X.mp4` | `48000 Hz` 2ch | `-18.5 LUFS` | `-7.0 dBFS` | Cabin rain/engine guide bed (`2A` fallback). |
| `oZPcu.mp4` | `48000 Hz` 2ch | `-13.9 LUFS` | `-3.9 dBFS` | Alternate cabin engine guide bed. |
| `9Tv0D.mp4` | `48000 Hz` 2ch | `-19.5 LUFS` | `-8.1 dBFS` | Rejected visual take. |
| `Uo0vI.mp4` | `32000 Hz` 2ch | `-12.6 LUFS` | **`+3.5 dBFS`** | **CLIPPING (`max_volume: 0.0 dB`, `+3.5 dBTP`).** Do not use raw audio track. |
| `m9p72.mp4` | `32000 Hz` 2ch | `-10.2 LUFS` | **`+0.2 dBFS`** | Hot/clipped (`+0.2 dBTP`); rejected visual take. |
| `beat3-rear.mp4` | `32000 Hz` 2ch | `-19.2 LUFS` | `-3.4 dBFS` | Rejected F-150 visual take; rain/idle guide only. |
| `beat5b-hammock.mp4` | `48000 Hz` 2ch | `-44.5 LUFS` | `-28.3 dBFS` | Near-silent ambient floor; requires full awning rain, hammock creak, mug foley, and gentle piano entry. |
| `beat5b-hammock-v2.mp4` | `32000 Hz` 2ch | `-39.4 LUFS` | `-7.2 dBFS` | Near-silent floor w/ transient pop. |
| `beat5b-hammock-v3.mp4` | `32000 Hz` 2ch | `-36.7 LUFS` | `-9.3 dBFS` | Near-silent floor. |
| `beat4-pour (2).mp4` | `48000 Hz` 2ch | `-45.1 LUFS` | `-25.4 dBFS` | Near-silent ambient floor; requires dedicated kettle, hot liquid pour, micro-foam/steam foley, and piano/strings resolution. |

## Master Mix & Rights Gates

1. **Diegetic Hilux Music Gate (*"Bato sa Buhangin"*):** Unverified/uncleared. Do **not** include any commercial recording in exported masters unless both **master recording** and **musical composition synchronization** licenses are documented. Use an original commissioned cue or cleared royalty-free stem until signed documentation is staged.
2. **Delivery Loudness Target:** Mix full 49.7917s (`1195-frame`) stem assembly to **`-15.0` to `-14.5 LUFS` integrated** and **`≤ -1.0 dBTP` true peak**, verified via `ffmpeg -i master.mp4 -af ebur128=peak=true -f null -`.
