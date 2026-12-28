# Edit Decision Log

All timestamps are recorded in UTC where available. This log captures decisions evidenced in the production conversation and repository audit.

## 2026-12-28 — Cut A creative direction and repository organization

- **Decision:** Develop the approximately 49.8-second Cut A as a character-driven Euroblend lifestyle commercial, not a race film or generic automotive montage.
- **Creative premise:** “Two supercars take the road. Albert takes the adventure.”
- **Narrative:** Three-vehicle staging → existing locked aerial chase → fork split → supercar pursuit / cockpit perspectives → Hilux tire attack → Albert in Hilux cabin → summit reunion → hammock / lifestyle → hot ube pour → Euroblend end card.
- **Character:** Albert is the Hilux / overlanding protagonist. Preserve his real identity and natural manner. The owner-supplied candid outdoor selfie is the primary identity reference; the social-media ad screenshot is secondary context only and must not be reproduced with UI or advertising retouching.
- **Vehicle story:** Porsche and Huracán establish performance spectacle; Albert is not portrayed as racing or trying to beat them. The summit is a reunion, not a race result.
- **Product story:** The ube and Euroblend brand must feel like a natural continuation of the outdoor experience and own the final memory.
- **Runtime:** Target approximately 49.8 seconds, with 1195 frames / 49.7917 seconds at 24fps. The frame allocation and beat table are in `production/cut-a-master-plan.md`.
- **Opening order:** Cut A places the 0A staging hold before the unchanged locked Beat 0 v13 aerial footage, then the 0B fork. v13 source content remains locked; this is an editorial placement proposal. Reconcile against any authoritative edit timeline before assembly.
- **Launch reference:** 2455.png remains the conditional-pass / near-lock reference. 2456.png is unverified and is not a substitute. No full reroll; light local grade check only.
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
- **Finding:** 13 JPG and 12 MP4 assets are present. All JPGs were fetched and visually inspected. MP4s were inventoried by blob identity but not decoded / watched frame-by-frame.
- **Still continuity gap:** All 13 checked-in JPGs show Porsche + Huracán two-car material; none establishes the canonical Hilux support rig.
- **Approved-frame gap:** The exact approved 2455.png file is not present in the audited commit.
- **Duplicate paths:** JPG duplicate blob groups: `1798467116826.jpg`, `1798467132590.jpg`, `1798467276312.jpg`; and `1798467312544.jpg`, `1798467316716.jpg`. MP4 duplicate blob pair: `huracan-cockpit.mp4`, `huracan-cockpit (1).mp4`.
- **Action:** Preserve all paths and source media. Do not deduplicate without editorial confirmation.

## Open editorial gates

1. Obtain the exact approved 2455.png source file and record its hashes.
2. Decode and review all 12 MP4s; record technical metadata, contact sheets, selected in/out points and shot assignments.
3. Confirm which Beat 5B hammock version is the master; preserve all three.
4. Identify the five opaque-named clips and assign each to a beat only after visual review.
5. Reconcile the Cut A opening order with the authoritative edit timeline.
6. Clear both master recording and composition/synchronization rights for any commercial music.
7. Verify Albert identity and continuity against the primary reference and actual footage.
8. Confirm the Euroblend product master, approved logo and end-card assets.
9. Assemble, mix, frame-check and QC the final 1195-frame export before calling Cut A locked.
