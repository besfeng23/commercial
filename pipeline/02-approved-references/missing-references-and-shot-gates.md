# Shot Readiness Matrix & Remaining Blockers (synced after Mission 05)

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../../CHIEF_OF_STAFF.md) wins on authority, gates and rules. This file is the current per-beat status for Cut A.

**Current conform status (commit `9779033`):** **751 / 1,195 frames = 62.8%** conformed = 602 (Mission 03: 1 v10, 2A, 2B, 3B, 4A, 4B) + 72 (Beat 0B) + 77 (Beat 2C-ext). The earlier figure **674 / 1,195 = 56.4%** was the state after Beat 0B was locked and before Beat 2C-ext was conformed; it is superseded.

**Broadcast-usable conformed frames:** **655 / 1,195 = 54.8%**. The 96 frames of Beat 2A come from `7Cs6X.mp4` (752×416) upscaled 2.6×, which fails the resolution floor in `CHIEF_OF_STAFF.md` §6.4. Beat 2A is dropped from the plan until a true 1080p shot exists. Beat 4B (72 f) is conformed but is a frozen 720p AI-rendered card and must be rebuilt as a logo composite over a moving plate; Beat 3B (132 f) was retimed with frame blending and needs re-conform with motion-compensated interpolation.

---

## 1. External Reference & `c2f0bb6` Intake Verification Summary

| External Master | Status | Verified SHA-256 / Intake Path | Impact on Shot Groups |
|---|---|---|---|
| **Albert Primary & Secondary Photos (`1857.jpg`, `1862.jpg`)** | **`STAGED & VERIFIED` (Mission 02)** | `fee89d2df9b34c329380ba85649aab98e55773951efb54023dc389041966052f` / `f4a7e5a7227293724b9251ca6697c045d3b81414fc796a3ea6741a53e824f9ec` (`pipeline/02-approved-references/`, gitignored) | Needed for `Beat 2C-cab` (`120f`). Gate 1 applies. `1862.jpg` is stored rotated 90° CCW; orient before upload. |
| **High-Res 3-Vehicle Staging Master (`2456_highres_c2f0bb6.png`)** | **`VERIFIED PASS` — official plate for new generation** | `d288a93b39ad35443cdd132f74217af930e53d6511151ef882a6a8c84bc7f8c4` (blob `b2a68a22db6789923e83632ed9e1fa78a555c6b4`, `2,688,569 B`, `1672×941` PNG, gitignored) | Higher-resolution copy of the approved composition (`EVE` LEFT, white Huracán blank mount CENTER, topo-Hilux camper RIGHT). |
| **Flow Library 3-Vehicle Reference (`2456.png` = `2455.png`)** | **`PROVEN & STAGED`** | `75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9` (blob `7ab6ab2e0125887bfeffaf15ac49e24f7edb6185`, `1,012,046 B`, `1024×576` PNG, gitignored) | Same bytes under both names. Lower-resolution fallback only. |
| **`c2f0bb6` Video (`grok_video_2026-12-24-22-53-22.mp4`)** | **`HARD REJECT — WRONG FILE`** | Visually inspected (`10,580,269 B`, `1088×800`, `361f` / `15.042s`) | Not Beat `0 v13`. Beat `0 v13` (`108f`) remains hard-blocked awaiting the true locked aerial wet-canyon chase MP4. |

All staged references and generated clips are gitignored. Their external storage location is not yet recorded (`CHIEF_OF_STAFF.md` §3).

---

## 2. Complete Cut A Shot Readiness Matrix (`1,195 Frames` = `49.7917s` @ `24fps` · `751f / 62.8%` conformed · `655f / 54.8%` broadcast-usable)

| Beat | Timeline (`24fps`) | Frames | Category | Reference / Source Assets | Picture / Finishing State | Current Gate Status |
|---|---|---:|---|---|---|---|
| **`0A`** | `f0–f83` (`00.000–03.500s`) | `84f` | **C (Flow)** | `2456_highres_c2f0bb6.png` (`1672×941`) | High-res source gate cleared | **`QUEUED`** — Gate 2 still first; model per Mark's lock |
| **`0 v13`** | `f84–f191` (`03.500–08.000s`) | `108f` | **A (Locked)** | **`MISSING TRUE MASTER MP4`** | Regeneration prohibited | **`HARD-BLOCKED ON TRUE V13 INGEST`** |
| **`0B`** | `f192–f263` (`08.000–11.000s`) | `72f` | **C (Flow)** | `0B_fork-split_omni-1.2-flash_v01.mp4` (`f72–f143`) | Conformed `1920×1080` `24fps` | **`LOCKED`** (Conditions A & B approved) |
| **`1 v10`** | `f264–f378` (`11.000–15.792s`) | `115f` | **B (Edit)** | `rear-lock.mp4` `f48–f162` | Conformed `1920×1080` `24fps` | **`CONFORMED`** (Condition B bridge from 0B) |
| **`2A v2`** | `f379–f474` (`15.792–19.792s`) | `96f` | **C (Replacement required)** | ~~`7Cs6X.mp4` `f24–f119`~~ dropped (752×416) | Existing conform is a 2.6× upscale | **`FAIL — NEEDS TRUE 1080p BEAT 2A`** |
| **`2B v3`** | `f475–f551` (`19.792–23.000s`) | `77f` | **B (Edit)** | `huracan-cockpit.mp4` `f60–f136` | Conformed `1920×1080` `24fps` (from 1280×720) | **`CONFORMED`** — check upscale softness |
| **`2C-ext`** | `f552–f628` (`23.000–26.208s`) | `77f` | **C (Flow)** | `2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4` (`f88–f164`) | Conformed `1920×1080` `24fps` | **`CONDITIONAL PASS — CONFORMED`**, awaiting director sign-off |
| **`2C-cab`** | `f629–f748` (`26.208–31.208s`) | `120f` | **C (Flow)** | `1857.jpg` + `1862.jpg` + `beat5b-hammock.mp4` wardrobe | Not generated | **`QUEUED`** — Gate 1 + Gate 2; music rights gate for diegetic cue |
| **`3A v1`** | `f749–f880` (`31.208–36.708s`) | `132f` | **C (Flow)** | `2456_highres_c2f0bb6.png` + `1798467263955.jpg` | Not generated | **`NEXT GENERATION`** after model lock; payoff turn PROPOSED in creative brief |
| **`3B v3`** | `f881–f1012` (`36.708–42.208s`) | `132f` | **B (Edit)** | `beat5b-hammock.mp4` `f0–f119` | Conformed, but retimed with `minterpolate mi_mode=blend`; decal removed with PIL smear | **`RE-CONFORM REQUIRED`** (motion-compensated interpolation); chronology reorder PROPOSED |
| **`4A v2`** | `f1013–f1122` (`42.208–46.792s`) | `110f` | **B (Edit)** | `beat4-pour (2).mp4` `f60–f169` | Conformed `1920×1080` `24fps` | **`CONFORMED`** — move before 3B if chronology fix approved |
| **`4B`** | `f1123–f1194` (`46.792–49.792s`) | `72f` | **B (Edit)** | `beat4-pour (2).mp4` `f210–f240` | 720p AI-rendered card, clone-padded to 72 f (frozen) | **`REBUILD REQUIRED`** — official logo composite over moving rain plate |

---

## 3. Remaining Blockers Before Cut A Can Be Assembled for Review

1. **True locked `Beat 0 v13` aerial wet-canyon master MP4 (`108 frames`, `f84–f191`).** Do not substitute `m9p72.mp4`; do not regenerate.
2. **True 1080p Beat 2A** to replace the dropped `7Cs6X.mp4` upscale.
3. **Generation model lock** (Veo 3.1 rule vs Omni 1.2 Flash actually used) — decision for Mark.
4. **Gate 2 stills** for every shot still to be generated (`0A`, `2A`, `2C-cab`, `3A`), on one contact sheet, approved before animation.
5. **Re-conform Beat 3B** and **rebuild Beat 4B**.
6. **Storage location** for gitignored media recorded in `CHIEF_OF_STAFF.md` §3.
7. **Music rights** for "Bato sa Buhangin" (master + sync), with a cleared fallback (`pipeline/08-audio/audio-production-brief.md`).
8. **4-stem mix** and delivery loudness per channel.

Generation order is set by `CHIEF_OF_STAFF.md` and the creative brief once approved. Earlier sequencing notes that named Omni 1.2 Flash as the authorized model are superseded by the model decision.

---

## 4. Credit ledger — open discrepancy

| Point | Recorded balance / cost | Source |
|---|---|---|
| After Beat 0B run | `966` remaining; cost `24` | `pipeline/03-ai-generated-footage/0B_fork-split_omni-1.2-flash_v01.meta.json` |
| Beat 2C-ext planned | `966 → 942` expected after a `24`-credit run | `pipeline/05-production-prompts/mission-05-beat-2C-ext-hilux-stone.md` (historical) |
| After Beat 2C-ext run | `780` remaining; cost `24` | `pipeline/03-ai-generated-footage/2C-ext_hilux-stone-attack_omni-1.2-flash_v01.meta.json` |

`942 − 780 = 162` credits are unaccounted for between the two recorded balances. **OPEN discrepancy.** No explanation is recorded in the repository; do not invent one. Ask Mark, or check the Flow account activity, and record the finding in `production/edit-decision-log.md`.
