# Cut A — Sound Design, Music Rights and Brand Finish

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../CHIEF_OF_STAFF.md) wins on authority, gates and rules. Newer `pipeline/` evidence wins over this file on asset status, hashes, frame counts and reference identity.

**Status:** Creative direction approved; rights and final mix unverified.

## 1. Sound narrative

The soundtrack should evolve with the story rather than remain a constant action score.

| Sequence | Sound world | Editorial intent |
|---|---|---|
| Starting line | Three distinct engine idles, rain, distant storm, restrained low drone | Tension before movement |
| Aerial chase / paved road | Porsche flat-six and Huracán V10, wet-road spray, canyon air | Scale and performance |
| Fork / shortcut | Supercars recede toward the paved route; Hilux diesel, gravel and suspension | Make the route split audible as well as visible |
| Supercar cabins | Cabin-muffled engines, wipers and restrained interior detail | Immersive contrast |
| Hilux tires / cabin | Diesel, wet stone, gravel, cabin rumble and rain | Physical capability and comfort |
| Summit | Mechanical sound falls away; cooling ticks and open rain | Release and arrival |
| Hammock | Awning rain, hammock creak, mug settle, gentle piano | Warmth and calm |
| Ube pour | Kettle, liquid pour, steam / micro-foam detail, restrained strings | Sensory product appeal |
| End card | Resolving chord and controlled ambience tail | Brand recall |

## 2. Diegetic music in Albert's Hilux

The proposed use of “Bato sa Buhangin” is a creative direction, not a cleared asset.

Before commercial use, obtain and document:
- Master recording / sound recording rights for the exact recording or stem.
- Composition and synchronization rights for the underlying musical work.
- Any required publisher, label, performer or territory/platform permissions.
- Approved edit duration, territory, platforms, paid-media use, term and cutdown rights.

A supplied or purchased stem does not by itself establish all required commercial synchronization rights. Until clearance is documented, use a licensed placeholder or original commissioned music; do not publish the uncleared recording.

## 3. Canonical 4-Stem Mix and Loudness Profiles

- **4 Canonical `48 kHz / 24-bit` Stereo PCM Stems (`0%` raw AI audio, zero VO):** `STEM_01_ENGINES_SFX`, `STEM_02_FOLEY_AMBIENCE`, `STEM_03_MUSIC`, `STEM_04_FULL_MIX` (see [`pipeline/08-audio/audio-production-brief.md`](../pipeline/08-audio/audio-production-brief.md) and active spotting sheets [`tv-hero-30s-720f-sound-spotting.csv`](../pipeline/08-audio/tv-hero-30s-720f-sound-spotting.csv) & [`directors-cut-45s-1080f-sound-spotting.csv`](../pipeline/08-audio/directors-cut-45s-1080f-sound-spotting.csv)).
- **3 Delivery Loudness Profiles (`scripts/qc_final_master.py` with `-vn`):**
  - **Broadcast TV (`--profile tv`):** **`-24.0 LKFS ± 1.0`** / **`≤ -2.0 dBTP`**
  - **EBU Broadcast (`--profile ebu`):** **`-23.0 LUFS ± 0.5`** / **`≤ -1.0 dBTP`**
  - **Digital / Web (`--profile web`):** **`-14.0 LUFS ± 0.5`** / **`≤ -1.0 dBTP`**
- Check mono compatibility, left/right perspective translation, phone-speaker intelligibility and headphone balance.
- Match engine SFX strictly to the visible car (992 flat-six, Huracán V10, Hilux turbo-diesel).

## 4. Brand transition (`4A` pour before `3B` mug)

Motivated story progression in the active `30 s` (`720 f`) and `45 s` (`1080 f`) cuts:

Adventure → shortcut → summit arrival (`3A`: supercars halt steaming & reveal Hilux awning + kettle already dry) → **`4A` hot royal-purple ube pour (+ approved Euro Blend packshot beside mug)** → **`3B` Albert dry in hammock holding that steaming mug** → **`4B` Euro Blend end card**.

## 5. Product and 4-line end-card direction

- Preserve a believable royal-purple ube tone; no neon or oversaturated artificial color; hot preparation only (zero ice/cold-cup cues).
- Stage real approved Euro Blend carton/sachet artwork beside the speckled stoneware mug in Beat `4A` once supplied in `commercial-brand-kit` (never AI-invented).
- **4-Line Official Vector End-Card Lockup (`Beat 4B` over live moving rain plate):**
  - **`EURO BLEND`**
  - **`HOT UBE CRAFT LATTE`** *(PROPOSED category line — pending Mark's **HS-5** approval)*
  - **`The art of ube.`**
  - **`drinkeuroblend.com`**
- Verify typography inside SMPTE `80%` title-safe / `90%` action-safe overlays and at `360 px` mobile width (`qc_final_master.py --proofs-dir`).

**Current status:** Sound cue sheets spotted for `30 s` (`720 f`) and `45 s` (`1080 f`). Music clearance (**HS-6**), final 4-stem mix measurements, brand-kit vector/packshot artwork, and **HS-5** category-line approval remain open owner gates.
