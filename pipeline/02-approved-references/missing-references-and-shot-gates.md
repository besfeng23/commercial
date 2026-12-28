# Remaining Missing-Reference Register & Cut A Shot Unblock Matrix (Mission 02)

**Updated:** `2026-12-28` (after staging and SHA-verifying `1857.jpg` and `1862.jpg`)

---

## 1. Remaining Missing Authoritative Assets

Only **two** external master assets remain absent from the workspace. Per governance rules, no unverified images or videos may be substituted.

| Missing Asset | Authoritative Role | Prohibited Substitutes | Target Local Staging Path | Impacted Cut A Beats |
|---|---|---|---|---|
| **`2455.png`** | Owner-approved (`CONDITIONAL PASS / NEAR-LOCK`) three-vehicle rear 3/4 staging master establishing exact **dark charcoal-green topo-wrapped Toyota Hilux pop-up camper** alongside Miami Blue Porsche 992 (`EVE`) and white Huracán Performante. | Do **NOT** substitute `2456.png` (unverified) or `beat3-rear.mp4` (disqualified Ford F-150 Raptor). | `pipeline/02-approved-references/2455.png` *(gitignored)* | **Hard-blocks 4 exterior Hilux AI generation shots:** `0A` (`84f`), `0B` / Test 01 (`72f`), `2C-ext` (`77f`), and `3A` (`132f`) = `365 frames`. |
| **Locked `Beat 0 v13` Master MP4** | Owner-locked aerial wet-canyon two-supercar chase (`03.500–08.000s`, `108 frames`). Must be retained untouched and never regenerated. | Do **NOT** substitute `m9p72.mp4` (`736×416` treeless moorland w/ prohibited `EIVE` white plate on Huracán) or regenerate via AI. | `pipeline/01-original-footage/<exact-v13-filename>.mp4` *(gitignored)* | **Hard-blocks 1 locked timeline slot:** `0 v13` (`108 frames`), plus final opening-order / lane-transition verification into `0B` and `1 v10`. |

---

## 2. Shot-by-Shot Readiness Assessment (What Can Proceed vs. What Remains Blocked)

### Group 1 — Can Proceed Immediately Without `2455.png` or `Beat 0 v13` (`602 / 1195 frames` = `50.4%`)
All 6 existing Category B segments have SHA-verified repository sources and are conformed to `1920×1080`, `24/1 fps` in `pipeline/07-timeline-assets/`:

1. **`Beat 1 v10` (`115f`, `rear-lock.mp4` `f48–f162`):** Conformed (`cutA_04_beat1-v10_115f_1080p24.mp4`). Ready for color-grade & engine-SFX stem layering; final cut-transition lane check (`Huracán LEFT / Porsche RIGHT`) completes once `0 v13` and `0B` are placed.
2. **`Beat 2A v2` Fallback (`96f`, `7Cs6X.mp4` `f24–f119`):** Conformed (`cutA_05_beat2A-fallback_96f_1080p24.mp4`). Zero-credit fallback ready. *(Optional Flow upgrade `CUTA-2A-UPGRADE` uses repo-resident `1798467116826.jpg`, so it does not depend on `2455.png`, **but remains held** per Mission 02 rule: "Do not generate optional shots.")*
3. **`Beat 2B v3` (`77f`, `huracan-cockpit.mp4` `f60–f136`):** Conformed (`cutA_06_beat2B-v3_77f_1080p24.mp4`). Ready for grade & V10 cabin sound design.
4. **`Beat 3B v3` (`132f`, `beat5b-hammock.mp4` `f0–f119` retimed `90.91%`):** Conformed (`cutA_10_beat3B-v3_132f_1080p24.mp4`). Ready for awning-rain/mug/piano sound design and optional `AM4X4` door-decal paint-out.
5. **`Beat 4A v2` (`110f`, `beat4-pour (2).mp4` `f60–f169`):** EDL blob SHA corrected (`a2007cb721666d2b7dda1bfe77f75d9117e88445`); conformed (`cutA_11_beat4A-v2_110f_1080p24.mp4`). Ready for kettle/pour/steam foley & score.
6. **`Beat 4B` (`72f`, `beat4-pour (2).mp4` `f210–f240` extended to `3.000s`):** EDL blob SHA corrected; conformed (`cutA_12_beat4B-endcard_72f_1080p24.mp4`). Ghost-free `EURO BLEND / The art of ube. / drinkeuroblend.com` end card ready.

---

### Group 2 — Reference-Complete Without `2455.png` or `0 v13`, Gated Only on Flow Session & Authorization (`120 / 1195 frames` = `10.0%`)

- **`Beat 2C-cab v3` (`CUTA-2C-CAB-ALBERT`, `120f` = `5.000s` — Albert Inside Hilux Cabin Shortcut):**
  - **Reference Readiness:** **100% COMPLETE.** Staging `1857.jpg` (Primary facial reference) + `1862.jpg` (Secondary facial/expression reference) alongside `beat5b-hammock.mp4` (commercial wardrobe reference: tan/ochre quarter-zip + patterned neck gaiter, bare wrists) supplies every visual reference needed for this **interior** cabin shot (the exterior rear pop-up camper and exterior body topo wrap from `2455.png` are outside the passenger-A-pillar interior framing).
  - **Remaining Execution Gates (Why Not Generated in Mission 02):**
    1. Requires a signed-in Google Flow workspace session (`flow.google.com`) with visible credit cost (unavailable in the remote cloud VM sandbox).
    2. Mission 02 authorizes **only** single Controlled Flow Test 01 (`CUTA-0B-FORK`) once all mandatory Test 01 references are present.

---

### Group 3 — Hard-Blocked Until `2455.png` or Locked `Beat 0 v13` Is Supplied (`473 / 1195 frames` = `39.6%`)

| Beat | Shot ID | Frames | Blocking Missing Reference | Why Generation / Assembly Must Not Proceed Yet |
|---|---|---:|---|---|
| **`0A`** | `CUTA-0A-LAUNCH` | `84f` | **`2455.png`** | `2455.png` is the literal starting frame for `Frames to Video` (`2.0s` hold → initial roll-off). |
| **`0 v13`** | `LOCKED-0-V13` | `108f` | **Locked `Beat 0 v13` MP4** | Locked original master; regeneration is strictly prohibited. |
| **`0B`** *(Test 01)* | `CUTA-0B-FORK` | `72f` | **`2455.png`** | Controlled Test 01 specifically tests whether Flow maintains all 3 canonical vehicles—including the dark charcoal-green topo-wrapped Hilux pop-up camper—at the Y-junction. Running without `2455.png` violates the mandatory-reference credit gate. |
| **`2C-ext`** | `CUTA-2C-EXT-STONE` | `77f` | **`2455.png`** | Exterior wheel/fender tracking shot must match `2455.png`'s exact Hilux body, black off-road wheels, matte topo wrap, and pop-up camper overhang. |
| **`3A`** | `CUTA-3A-SUMMIT` | `132f` | **`2455.png`** | Replaces disqualified `beat3-rear.mp4` (F-150 Raptor); requires `2455.png` as the owner-approved 3-vehicle summit continuity master. |
