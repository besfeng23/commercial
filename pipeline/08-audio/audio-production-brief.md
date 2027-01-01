# Cut A — Audio Production Brief

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../../CHIEF_OF_STAFF.md) wins on authority, gates and rules. This brief governs audio production, the 4 canonical stems, and delivery loudness. Delivery containers are in [`../09-final-exports/README.md`](../09-final-exports/README.md).

**Status:** Active production brief. Music rights remain gated under **HS-6** (§6).

---

## 1. Gate `G5` Rules & 4 Canonical Stems (No Voiceover)

- **Mute `100%` of raw AI clip audio on import (`-an` / `-inf dB`).** Every source MP4 in this repository carries generated or scratch audio; none of it enters a delivered mix. The `guide_*_48k24b.wav` files extracted by `conform_beat.py --extract-timing-guide` are timing references only.
- **This commercial has zero voiceover (`VO`).** Deliver the mix exclusively in the **4 canonical `48 kHz / 24-bit` stereo PCM WAV stems** enforced by [`CHIEF_OF_STAFF.md`](../../CHIEF_OF_STAFF.md) §10 and [`scripts/qc_final_master.py`](../../scripts/qc_final_master.py):

| Stem ID | Filename Suffix | Contents |
|---|---|---|
| 1 | **`STEM_01_ENGINES_SFX`** | Distinct vehicle engines & mechanicals: Porsche 992 flat-six, Huracán Performante V10 (including the Condition B overtake downshift/pass bridge), Hilux turbo-diesel, tire-water parting, wet shale crunch, coil suspension damping, indicator click, and summit exhaust cooling ticks. |
| 2 | **`STEM_02_FOLEY_AMBIENCE`** | Continuous storm-dusk mountain rain, canyon wind, wet-tarmac hiss, rhythmic windshield wipers, leather steering grip, taut Hilux canvas awning raindrop patter, hammock rope creak, stainless kettle tilt, rich viscous hot ube pour, rising steam shimmer, and stoneware mug settle. |
| 3 | **`STEM_03_MUSIC`** | Restrained low `42 Hz` opening storm drone, diegetic Hilux car-stereo cue in `2C-cab-A`/`2C-cab-B` (**HS-6** cleared *"Bato sa Buhangin"* or cleared fallback track), intimate felt piano entering on `4A` hot ube pour, warm chamber strings on `3B`, and resolving tonic chord on `4B`. |
| 4 | **`STEM_04_FULL_MIX`** | Sample-aligned `48 kHz / 24-bit` printmaster summing `STEM_01` + `STEM_02` + `STEM_03`, mastered separately for each target loudness profile (`tv`, `ebu`, `web`). |

- Zero ghosted cross-dissolves in picture; audio transitions follow picture cuts with short equal-power click-prevention crossfades (plus the intentional `10–12 f` pre-cut V10 overtake bridge across `0B → 1_v10`).
- **Never deliver a silent cut** to Mark or Vercel.
- Sound elements must come from original or commercially licensed recordings (CC0, licensed library, or commissioned) with documented provenance.

---

## 2. Three Delivery Loudness Profiles (`scripts/qc_final_master.py --profile {tv,ebu,web}`)

| Profile Flag | Standard | Integrated Loudness | Max True Peak | Primary Use |
|---|---|---|---|---|
| **`--profile tv`** | ATSC A/85 Broadcast TV | **`-24.0 LKFS ± 1.0`** (`-25.0` to `-23.0`) | **`≤ -2.0 dBTP`** | Philippine / ATSC broadcast TV `10-bit` ProRes 422 HQ `.mov` (`30 s` `720 f`) |
| **`--profile ebu`** | EBU R128 Broadcast | **`-23.0 LUFS ± 0.5`** (`-23.5` to `-22.5`) | **`≤ -1.0 dBTP`** | EBU R128 broadcast / regional network ProRes 422 HQ `.mov` |
| **`--profile web`** | Digital / Connected-TV / Web | **`-14.0 LUFS ± 0.5`** (`-14.5` to `-13.5`) | **`≤ -1.0 dBTP`** | Online, YouTube/CTV, social & Vercel private screening (`45 s` `1080 f`, `30 s` `720 f`) |

- Master a dedicated `STEM_04_FULL_MIX` printmaster per loudness profile; never ship a `-14 LUFS` web mix to broadcast TV.
- Measure audio-only loudness cleanly with `ffmpeg -nostats -vn -i <master> -af ebur128=peak=true -f null -` (automated in `scripts/qc_final_master.py`).

---

## 3. Stem Naming Convention

For each cut (`30s_720f`, `45s_1080f`) and profile (`tv`, `ebu`, `web`):

- `TEMP_ROUGH_<cut>_<profile>_STEM_01_ENGINES_SFX.wav`
- `TEMP_ROUGH_<cut>_<profile>_STEM_02_FOLEY_AMBIENCE.wav`
- `TEMP_ROUGH_<cut>_<profile>_STEM_03_MUSIC.wav`
- `TEMP_ROUGH_<cut>_<profile>_STEM_04_FULL_MIX.wav`

All four WAV files start at picture frame `0`, match exact EDL duration (`30.0000 s` or `45.0000 s`), and encode `pcm_s24le` `48000 Hz` `2 ch`. Strip `TEMP_ROUGH_` only after Mark's Gate `G7` (**HS-7**) approval.

---

## 4. Active Sound-Spotting Cue Sheets (`4A` Pour Before `3B` Mug)

- **Active `30 s` (`720 f`) TV Hero Spotting:** [`tv-hero-30s-720f-sound-spotting.csv`](tv-hero-30s-720f-sound-spotting.csv) (`13` cues `SND30-01`..`SND30-13`, `4A` before `3B`, `2C-cab-A`/`2C-cab-B` split).
- **Active `45 s` (`1080 f`) Director's Cut Spotting:** [`directors-cut-45s-1080f-sound-spotting.csv`](directors-cut-45s-1080f-sound-spotting.csv) (`13` cues `SND45-01`..`SND45-13`, `3A` `120 f` summit payoff, `4A` before `3B`).
- **Historical Archive Only:** [`cut-a-sound-spotting-and-mix-cue-sheet.csv`](cut-a-sound-spotting-and-mix-cue-sheet.csv) reflects the superseded `1195 f` workprint order (`3B` before `4A`) and is retained strictly for historical audit traceability.

---

## 5. Music-Rights Gate (`CHIEF_OF_STAFF.md` HS-6)

**Requested diegetic cue:** *"Bato sa Buhangin"* (Cinderella, Vicor Music), heard through the Hilux dashboard stereo across `2C-cab-A` and `2C-cab-B`.

| Item | Status |
|---|---|
| *"Bato sa Buhangin"* Master Recording License | **PENDING (HS-6 Hard Gate)** |
| *"Bato sa Buhangin"* Composition Synchronization License | **PENDING (HS-6 Hard Gate)** |
| Source audio file supplied by Mark | **NOT RECORDED** |
| Cleared commercial fallback cue (Filipino/warm acoustic car-stereo cue) | **REQUIRED BEFORE ANY EXTERNAL/CLIENT DELIVERY** |
