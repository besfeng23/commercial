# Edit Decision Log

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../CHIEF_OF_STAFF.md) wins on authority, gates and rules. Newer `pipeline/` evidence wins over this file on asset status, hashes, frame counts and reference identity. Status synced on branch `chore/gemini-audit-broadcast-readiness`.

All timestamps are recorded in UTC where available. This log captures decisions evidenced in the production conversation and repository audit.

## 2026-12-28 — Cut A creative direction and repository organization

- **Decision:** Develop the approximately 49.8-second Cut A as a character-driven Euroblend lifestyle commercial, not a race film or generic automotive montage.
- **Creative premise:** “Two supercars take the road. Albert takes the adventure.”
- **Narrative:** Three-vehicle staging → existing locked aerial chase → fork split → supercar pursuit / cockpit perspectives → Hilux tire attack → Albert in Hilux cabin → summit reunion → hammock / lifestyle → hot ube pour → Euroblend end card.
- **Character:** Albert is the Hilux / overlanding protagonist. Preserve his real identity and natural manner. The owner-supplied candid outdoor selfie is the primary identity reference; the social-media ad screenshot is secondary context only and must not be reproduced with UI or advertising retouching. *(Superseded: the secondary reference is now `1862.jpg`, a candid outdoor photo; see the 2026-12-31 entry.)*
- **Vehicle story:** Porsche and Huracán establish performance spectacle; Albert is not portrayed as racing or trying to beat them. The summit is a reunion, not a race result.
- **Product story:** The ube and Euroblend brand must feel like a natural continuation of the outdoor experience and own the final memory.
- **Runtime:** Target approximately 49.8 seconds, with 1195 frames / 49.7917 seconds at 24fps. The frame allocation and beat table are in `production/cut-a-master-plan.md`.
- **Opening order:** Cut A places the 0A staging hold before the unchanged locked Beat 0 v13 aerial footage, then the 0B fork. v13 source content remains locked; this is an editorial placement proposal. Reconcile against any authoritative edit timeline before assembly.
- **Launch reference:** 2455.png remains the conditional-pass / near-lock reference. 2456.png is unverified and is not a substitute. No full reroll; light local grade check only. *(Superseded: `2456.png` was later shown to be byte-identical to `2455.png`; see the 2026-12-31 entry.)*
- **Albert references:** The supplied photos have not been committed. No repository redistribution without a separate asset-inclusion decision.
- **Audio:** “Bato sa Buhangin” is a creative diegetic-music proposal only. Master recording and composition/synchronization rights must both be cleared before commercial publication.
- **Scope:** Documentation and production controls only. No media bytes modified, uploaded, renamed, deleted or transcoded. No edit assembled, Veo run, music licensed, mix measured or final export produced by this documentation update.

## 2026-12-28 — Beat 0A launch-line plate

- **Decision:** 2455.png receives CONDITIONAL PASS / NEAR-LOCK for Beat 0A / 3A staging.
- **Accepted:** Clean 16:9 composition, no phone UI, slate-blue storm grade, mist, wet crimson reflections, correct three-vehicle lineup and screen geography.
- **Vehicle continuity:** Porsche/EVE LEFT; white Huracán with blank rear mount CENTER; charcoal-green topo-wrapped Toyota Hilux pop-up camper RIGHT.
- **Polish tolerance:** Minor Hilux tail-light / bed-script softness accepted at 1080p/24fps.
- **Motion:** Reads as a tense pre-launch hold. Veo I2V is responsible for roll-off / initial acceleration.
- **Handling:** Keep 2455.png as reference master. Apply only a light local grade check. No full reroll. Do not replace the master with an unapproved alternate.

## 2026-12-28 — Beat 0 v13 source footage

- **Decision:** Beat 0 v13 remains locked.
- **Handling:** Preserve source footage; no regeneration, replacement or reinterpretation. Cut A's placement after 0A is an editorial order proposal only.

## 2026-12-28 — Repository audit baseline

- **Repository:** `besfeng23/commercial`
- **Default branch:** `main`
- **Audited HEAD:** `a2f3643c6d0d602801bbd43ad485f321d6bcf7de`
- **Audit branch:** `chore/production-archive-audit`
- **Finding:** 13 JPG and 12 MP4 assets are present. All JPGs were fetched and visually inspected. MP4s were inventoried by blob identity but not decoded / watched frame-by-frame. *(Superseded: 13 MP4s after `1f2c379`, all decoded in Mission 01.)*
- **Still continuity gap:** All 13 checked-in JPGs show Porsche + Huracán two-car material; none establishes the canonical Hilux support rig.
- **Approved-frame gap:** The exact approved 2455.png file is not present in the audited commit.
- **Duplicate paths:** JPG duplicate blob groups: `1798467116826.jpg`, `1798467132590.jpg`, `1798467276312.jpg`; and `1798467312544.jpg`, `1798467316716.jpg`. MP4 duplicate blob pair: `huracan-cockpit.mp4`, `huracan-cockpit (1).mp4`.
- **Action:** Preserve all paths and source media. Do not deduplicate without editorial confirmation.

## 2026-12-31 — Sync with pipeline evidence (Gemini audit fixes)

- **Three-vehicle plate:** `2455.png` and the Flow-library `2456.png` are the same bytes (SHA-256 `75a311b4…`, 1024×576). Official plate for new generation: `2456_highres_c2f0bb6.png` (SHA-256 `d288a93b…`, 1672×941), chosen because it is the higher-resolution copy of the same approved composition and passed Mission 05 intake.
- **Albert references:** primary `1857.jpg`, secondary `1862.jpg` (candid outdoor photo, stored rotated 90° CCW). The "social-media ad screenshot" description is retired.
- **Media count:** 13 JPG + 13 MP4; all MP4s decoded and inspected in Mission 01.
- **Conformed frames:** 751 / 1195 (62.8%). The earlier 674 figure was the state after Beat 0B and before Beat 2C-ext. Beat 2A (96 f) is a 752×416 upscale and is dropped from the plan; broadcast-usable conformed frames are 655 / 1195 (54.8%).
- **Condition B:** the 0B → 1 v10 left/right change is an approved off-screen overtake with a sound bridge; `rear-lock.mp4` is not flipped.
- **Model conflict:** Veo 3.1 rule vs Omni 1.2 Flash actually used. Decision for Mark; recommended default Veo 3.1 for hero shots.
- **Credit ledger:** 162 credits unaccounted for between the 0B balance (966) and the 2C-ext balance (780 after a 24-credit run). Open discrepancy.
- **Delivery:** 49.7917 s is a working length. Proposed delivery structure is in `production/creative-brief-and-audience.md` (PROPOSED).

## 2026-12-31 — Chief of Staff v2 Scaffolding & Gemini PR #3 Audit Fixes

- **Active vault vs. cold-backup mirror:** **Supabase Private Storage** (`6` private buckets, `scripts/sync_supabase_assets.py`) is the active CoS production vault; Mark's private owner-only **Google Drive** folder `'Euroblend Commercial - Media Vault (private)'` (`39` SHA-verified files in `pipeline/ASSET_LOCATIONS.md`, cross-checked against `pipeline/01-original-footage/vault-manifest.json`) is the cold-backup mirror.
- **Model & prompt lock:** **`Veo 3.1`** is locked as the hero default in `TOOL_ROLES.md` and `pipeline/05-production-prompts/master-prompts-cut-a.md` (`≤ 3` attachments per run, zero finger-count traps, zero baked-in film grain, `1862_upright.jpg`).
- **Resolution rule (`CHIEF_OF_STAFF.md` §8 #2):** Sub-`720p` upscales (`752×416` `7Cs6X.mp4`, `736×416` `Uo0vI.mp4`, etc.) are hard-banned, with **one narrow SHA-locked legacy exception** for `rear-lock.mp4` (`1280×704`, center-cropped to `16:9` before `1080p` Lanczos scale) pending Mark's `1x` **HS-5** approval. Every legacy `720p` Category B clip (`huracan-cockpit.mp4`, `beat4-pour (2).mp4`, `beat5b-hammock.mp4`) is flagged `UPSCALED_720P_NEEDS_OWNER_1X_APPROVAL`.
- **Active `30 s` (`720 f`) & `45 s` (`1080 f`) EDLs + sound cue sheets:** `cut-a-1195f-edl-template.csv` moved to `pipeline/07-timeline-assets/archive/legacy-cut-a-1195f-workprint.csv` (`7Cs6X.mp4` unbound). Both active EDLs split `2C-cab-A` (`≤ 60 f` mechanical face cap) + `2C-cab-B` (cutaway), restore the `3A` summit arrival → dry Hilux camp reveal payoff (`96 f` in `30 s`; `120 f` in `45 s`), place `4A` hot ube pour (+ packshot cue) before `3B` hammock mug (`26.67%` / `27.78%` ube+brand), and pair with dedicated sound-spotting sheets (`tv-hero-30s-720f-sound-spotting.csv`, `directors-cut-45s-1080f-sound-spotting.csv`) mapped to `STEM_01_ENGINES_SFX`, `STEM_02_FOLEY_AMBIENCE`, `STEM_03_MUSIC`, `STEM_04_FULL_MIX`.
- **Credit ledger & Gate HS-3 pre-spend block:** Google Flow displayed `716` credits on Dec 31, 2026 at `4:50 PM` Manila (`08:50 UTC`) vs `780` on Dec 29; recorded in `supabase/001_commercial_production_ledger.sql` strictly as an observed balance with open cause (`credits_delta = null`, zero invented timestamps), alongside the open Dec 29 `-162` gap (`966 → 804`). Both remain open and block the next Flow spend under **HS-3** until reconciled or waived by Mark in Pandora's Box.

## Open editorial gates (Gated on Owner under `CHIEF_OF_STAFF.md` §3.2)

1. ~~Obtain the exact approved 2455.png source file and record its hashes.~~ Staged locally (gitignored), backed up in private Drive mirror, and mapped to `commercial-refs-private` (`2456_highres_c2f0bb6.png` `1672×941` official plate).
2. ~~Decode and review all 13 MP4s and identify the five opaque-named clips.~~ Completed in Mission 01.
3. **HS-3 Credit reconciliation:** Reconcile the Dec 29 `162`-credit gap (`966 → 804`) and Dec 31 `08:50 UTC` observed `716` balance before next Flow spend.
4. **HS-5 Creative brief, legacy sub-`1080p` `1x` check & brand kit:** Sign off on `26–48` audience, `30 s`/`45 s` cutdowns, `HOT UBE CRAFT LATTE` end-card line, `1x` playback of the four legacy sub-`1080p` Category B clips + Beat `3B` `AM4X4` decal cleanup, and supply official **EURO BLEND** vector logo + packshot artwork.
5. **Beat `0 v13` master ingest:** Supply the true locked Beat `0 v13` aerial wet-canyon MP4 (`owner_locked = false` until SHA-verified).
6. **HS-1 + HS-4 `Veo 3.1` hero generations:** Approve Gate G2 stills + Pandora durable plan for `0A`, `2A`, `2C-cab-A`/`B` (`1x` face check), and `3A`.
7. **HS-6 Music clearance & Gate G5 4-stem mix:** Clear *"Bato sa Buhangin"* Master + Sync rights (or approve cleared fallback) and build `STEM_01_ENGINES_SFX` .. `STEM_04_FULL_MIX` to `tv` (`-24 LKFS`), `ebu` (`-23 LUFS`), and `web` (`-14 LUFS`) profiles.
8. **Gate G6/G7 5-person blind test & final sign-off:** Clear all 4 blind-test thresholds (`≥ 4/5` Euro Blend, `5/5` hot ube, `0/5` AI spotted, `≥ 4/5` warmth/craving) before Pandora **HS-7** release sign-off.
