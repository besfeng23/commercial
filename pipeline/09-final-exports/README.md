# 09 — Final Exports & Technical Delivery Gate

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../../CHIEF_OF_STAFF.md) §10 wins on authority, gates and rules. Audio detail is in [`../08-audio/audio-production-brief.md`](../08-audio/audio-production-brief.md). Cutdown structure is in [`../../production/creative-brief-and-audience.md`](../../production/creative-brief-and-audience.md).

Binary exports (`.mov`, `.mp4`, `.wav`) are staged locally in `pipeline/09-final-exports/` (gitignored and synced to private Supabase bucket `commercial-final-masters`). Every export stays prefixed `TEMP_ROUGH_` until Mark approves it under **Gate HS-7** (Pandora durable plan). No cut goes to Mark or Vercel without the 4-stem mix.

## 1. Picture & Color Specification

| Item | Spec |
|---|---|
| Frame size | `1920×1080` progressive, square pixels, `16:9` (`9:16` vertical social: `1080×1920`) |
| Frame rate | Constant `24/1 fps` (`r_frame_rate` & `avg_frame_rate`) |
| Exact frame counts | **`720`** (`30.0 s` TV Hero), **`1080`** (`45.0 s` Director's Cut), `360` (`15.0 s`), `144` (`6.0 s`) |
| Broadcast / Archive master | **`10-bit` Apple ProRes 422 HQ `.mov`** (`prores_ks -profile:v 3`, `yuv422p10le`, explicit `BT.709` color primaries/TRC/colorspace) + `48 kHz / 24-bit` PCM audio |
| Digital / Web review master | **`H.264 High@L4.1` `.mp4`** (`CRF 16`, `yuv420p`, explicit `BT.709` tags) + `320 kbps` `48 kHz` stereo AAC |
| Texture cohesion | Unified `10-bit` Rec.709 storm-dusk grade + **one subtle post-production `35mm` film-grain pass** (`assemble_master.py --grain`) |
| Source resolution rule | **Sub-`720p` upscales banned** (`< 1280×720`, except the single narrow `16:9`-cropped `rear-lock.mp4` `1280×704` legacy exception pending Mark's `1x` **HS-5** approval). Every legacy sub-`1080p` (`720p` / `704p`) clip requires Mark's `1x` approval before broadcast release. |
| Transitions | Hard cuts (`mi_mode=blend` and `tpad=stop_mode=clone` banned); optional in-budget fade-through-black into `4B` (`0` added frames) |
| End card (`4B`) | Official vector composite over live moving rain: **`EURO BLEND`** / **`HOT UBE CRAFT LATTE`** *[PROPOSED]* / **`The art of ube.`** / **`drinkeuroblend.com`** (SMPTE `80%/90%` & `360 px` proofs verified) |
| Companion masters | **Textless Master** (clean moving rain plate without `4B` typography) + **`.srt` closed-caption sidecar** |

## 2. Audio & Loudness Profiles (`scripts/qc_final_master.py`)

| Profile | Integrated Loudness | Max True Peak |
|---|---|---|
| **Broadcast TV (`--profile tv`)** | **`-24.0 LKFS ± 1.0`** | **`≤ -2.0 dBTP`** |
| **EBU Broadcast (`--profile ebu`)** | **`-23.0 LUFS ± 0.5`** | **`≤ -1.0 dBTP`** |
| **Digital / Web (`--profile web`)** | **`-14.0 LUFS ± 0.5`** | **`≤ -1.0 dBTP`** |

- **4 Canonical `48 kHz / 24-bit` WAV Stems:** `STEM_01_ENGINES_SFX`, `STEM_02_FOLEY_AMBIENCE`, `STEM_03_MUSIC`, `STEM_04_FULL_MIX` (`0%` raw AI audio; zero VO).

## 3. Verification Commands

```bash
# Assemble 10-bit ProRes 422 HQ broadcast candidate with unified 35mm post grain:
python3 scripts/assemble_master.py \
  --edl pipeline/07-timeline-assets/tv-hero-30s-720f-edl-template.csv \
  --format prores --grain --printmaster-wav <STEM_04_FULL_MIX.wav>

# Run full broadcast QC (frames, codec, BT.709, freeze/black detect, -vn loudness, SMPTE & 360px proofs):
python3 scripts/qc_final_master.py \
  --video pipeline/09-final-exports/TEMP_ROUGH_tv-hero-30s-720f-edl-template_assembly.mov \
  --edl pipeline/07-timeline-assets/tv-hero-30s-720f-edl-template.csv \
  --profile tv --proofs-dir pipeline/10-qc-evidence/master-proofs
```
