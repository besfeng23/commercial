# Cut A — Shot Production and Verification Matrix

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../CHIEF_OF_STAFF.md) wins on authority, gates and rules. Newer `pipeline/` evidence wins over this file on asset status, hashes, frame counts and reference identity. Status synced on branch `chore/gemini-audit-broadcast-readiness`.

**Status:** Synced to Mission 05 pipeline evidence. For the authoritative per-beat gate status use [`pipeline/02-approved-references/missing-references-and-shot-gates.md`](../pipeline/02-approved-references/missing-references-and-shot-gates.md). Conformed 751 / 1195 frames (62.8%); broadcast-usable 655 / 1195 (54.8%) because Beat 2A is a sub-1080p upscale.  
**Master:** 1920×1080, 16:9, 24fps, approximately 49.8 seconds

This matrix separates the creative requirement from what is actually verified in the repository. Filenames and prior planning labels are not proof of shot content or usable in/out points.

| Beat | Required shot | Candidate source label | Repository evidence | Next verification |
|---|---|---|---|---|
| 0A | Three-vehicle launch-line staging plate | `2456_highres_c2f0bb6.png` (1672×941) | High-res plate verified in Mission 05; `2455.png` = `2456.png` (1024×576) is the same composition. Gitignored. | Queued. Gate 2 still first. Model per Mark's lock. |
| 0 v13 | Aerial wet-canyon chase | Beat 0 v13 | Locked by owner; true master file still missing. The `c2f0bb6` upload was the wrong file and was rejected. | Ingest true v13; verify hash; never regenerate. |
| 0B | Aerial fork split with Hilux taking shortcut | `0B_fork-split_omni-1.2-flash_v01.mp4` f72–f143 | Generated (Omni 1.2 Flash), conformed 72 f, director-locked with Conditions A and B. | Keep. Re-check upscale softness at full screen. |
| 1 | Banked rear slipstream | `rear-lock.mp4` f48–f162 | Conformed 115 f. Condition B overtake bridge from 0B approved. | Keep. |
| 2A | Porsche cockpit | ~~`7Cs6X.mp4` f24–f119~~ dropped | `7Cs6X.mp4` is 752×416; its 1080p version is a 2.6× upscale and fails the resolution floor. | Produce a true 1080p Beat 2A (prompt bible §4.3). |
| 2B | Huracán cockpit | `huracan-cockpit.mp4` f60–f136 | Conformed 77 f; 1280×720 source. Younger rival driver, bare wrists. | Keep; check softness. |
| 2C-ext | Hilux tire / wet stone attack | `2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4` f88–f164 | Generated (Omni 1.2 Flash), conformed 77 f, conditional pass. | Director sign-off. |
| 2C-cab | Albert inside Hilux on shortcut | To generate | References `1857.jpg` + `1862.jpg` + hammock wardrobe staged (gitignored). | Gate 1, then Gate 2 stills. Face hold ≤ 3.0 s. Music rights gate. |
| 3A | Three-vehicle summit reunion | To generate (`beat3-rear.mp4` rejected: Ford F-150) | Prompt in master prompt bible. | Next generation after model lock. Payoff turn proposed in creative brief. |
| 3B | Albert hammock / awning lifestyle | `beat5b-hammock.mp4` f0–f119 | Selected in Mission 01; conformed 132 f. Existing conform used frame blending and a PIL smear decal paint-out. | Re-conform with motion-compensated interpolation; review decal clean-up; chronology reorder proposed. |
| 4A | Hot ube pour | `beat4-pour (2).mp4` f60–f169 | Conformed 110 f. | Keep; move before 3B if chronology fix approved. |
| 4B | Euroblend end card | `beat4-pour (2).mp4` f210–f240 | Conformed 72 f by cloning a 720p AI-rendered card (frozen). | Rebuild as official logo composite over a moving rain plate. |

## Candidate media inventory from the prior audit

The baseline contained 13 JPG and 13 MP4 files (12 MP4s at the earlier `a2f3643` audit). All were visually inspected in Mission 01. Refer to [asset-manifest.md](asset-manifest.md) for exact paths and blob SHAs.

### Required playback review for every MP4

Record:
- Exact path and Git blob SHA.
- Container, video codec, dimensions, frame rate and duration.
- Audio stream presence, sample rate and channel layout.
- Contact sheet / representative frames at opening, middle and ending.
- Shot description, vehicle identity, driver identity only if established, camera direction and screen geography.
- Best source in/out timecodes and selected timeline in/out.
- Continuity defects, gesture/hand defects, plate legibility, grade/weather mismatch and audio defects.
- Disposition: candidate, selected, alternate, rejected or needs reshoot.

## Source and derivative policy

- Do not rename, overwrite, delete or deduplicate originals.
- Store crops, grades, stabilizations, retimes, audio repairs and generated extensions as separate derivatives.
- Each derivative must record its parent path, parent blob SHA, tool/model, prompt/settings where applicable, operator, date and review status.
- Do not send an unverified source to image-to-video generation.
- Do not label a shot production-ready until visual and audio QC are complete.
