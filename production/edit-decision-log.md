# Edit Decision Log

All timestamps are recorded in UTC where available. This log captures decisions evidenced in the production conversation and repository audit.

## 2026-12-28 — Beat 0A launch-line plate

- **Decision:** 2455.png receives CONDITIONAL PASS / NEAR-LOCK for Beat 0A / 3A staging.
- **Accepted:** Clean 16:9 composition, no phone UI, slate-blue storm grade, mist, wet crimson reflections, correct three-vehicle lineup and screen geography.
- **Vehicle continuity:** Porsche/EVE LEFT; white Huracán with blank rear mount CENTER; charcoal-green topo-wrapped Toyota Hilux pop-up camper RIGHT.
- **Polish tolerance:** Minor Hilux tail-light / bed-script softness accepted at 1080p/24fps.
- **Motion:** Reads as a tense pre-launch hold. Veo I2V is responsible for roll-off / initial acceleration.
- **Handling:** Keep 2455.png as reference master. Apply only a light local grade check. No full re-roll. Do not replace the master with an unapproved alternate.

## 2026-12-28 — Beat 0 cold open

- **Decision:** Beat 0 v13 remains locked as the cold open.
- **Handling:** Preserve; no regeneration or replacement.

## 2026-12-28 — Repository audit baseline

- **Repository:** `besfeng23/commercial`
- **Default branch:** `main`
- **Audited HEAD:** `a2f3643c6d0d602801bbd43ad485f321d6bcf7de`
- **Audit branch:** `chore/production-archive-audit`
- **Finding:** 13 JPG and 12 MP4 assets are present. All JPGs were fetched and visually inspected. MP4s were inventoried by blob identity but not decoded / watched frame-by-frame.
- **Still continuity gap:** All 13 checked-in JPGs show Porsche + Huracán two-car material; none establishes the canonical Hilux support rig.
- **Approved-frame gap:** The exact approved 2455.png is not present in the audited commit.
- **Duplicate paths:** JPG duplicate blob groups: `1798467116826.jpg`, `1798467132590.jpg`, `1798467276312.jpg`; and `1798467312544.jpg`, `1798467316716.jpg`. MP4 duplicate blob pair: `huracan-cockpit.mp4`, `huracan-cockpit (1).mp4`.
- **Action:** Preserve all paths and source media. Do not deduplicate without editorial confirmation.

## Open editorial gates

1. Provide or commit the exact approved 2455.png source plate.
2. Perform frame-by-frame video QC for all 12 MP4s and record technical metadata.
3. Confirm which Beat 5B hammock version is the master; preserve all three.
4. Identify the five opaque-named clips and assign each to a beat only after visual review.
5. Confirm the exact edit placement of Beat 0A / 3A against the current timeline.
