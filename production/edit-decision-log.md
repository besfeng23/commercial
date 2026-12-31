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

## Open editorial gates

1. ~~Obtain the exact approved 2455.png source file and record its hashes.~~ Staged locally (gitignored) with hashes recorded. Still open: record the external storage location.
2. ~~Decode and review all 12 MP4s~~ Done for all 13 MP4s in Mission 01.
3. Confirm which Beat 5B hammock version is the master; preserve all three.
4. ~~Identify the five opaque-named clips~~ Done in Mission 01.
5. Reconcile the Cut A opening order with the authoritative edit timeline.
6. Clear both master recording and composition/synchronization rights for any commercial music.
7. Verify Albert identity and continuity against the primary reference and actual footage.
8. Confirm the Euroblend product master, approved logo and end-card assets.
9. Assemble, mix, frame-check and QC the final 1195-frame export before calling Cut A locked.
10. Ingest the true locked Beat 0 v13 master.
11. Produce a true 1080p Beat 2A to replace the `7Cs6X.mp4` upscale.
12. Rebuild Beat 4B as the official logo composite over a moving rain plate.
13. Mark's decisions: audience/brief approval, model lock, product cue, storage link, music rights, credit gap.
