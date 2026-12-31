# Approved Frames and Sequence Locks

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../CHIEF_OF_STAFF.md) wins on authority, gates and rules. Newer `pipeline/` evidence wins over this file on asset status, hashes, frame counts and reference identity. Status synced on branch `chore/gemini-audit-broadcast-readiness`.

This register records explicit production decisions. It is not a substitute for the edit timeline or for the actual approved media files.

| ID | Decision | Status | Evidence / handling |
|---|---|---|---|
| Beat 0 v13 | Preserve exact source footage | **LOCKED** | Owner explicitly stated the v13 footage is locked. No regeneration, replacement or reinterpretation. Cut A proposes placing 0A before it; this changes edit order, not source content. |
| Beat 0A / 3A staging | Use clean 2455.png three-vehicle lineup plate after light local grade check | **CONDITIONAL PASS / NEAR-LOCK** | Owner approved framing, slate-blue storm grade, fog, ruby wet reflections, Porsche LEFT, Huracán CENTER, Hilux RIGHT. |
| Beat 0A motion | Hold tension in still plate; create roll-off / initial acceleration in Veo I2V | **PLANNED** | Still image is not itself a moving launch. Do not claim motion is verified. |
| Cut A creative direction | Character-driven lifestyle commercial: supercars establish spectacle; Albert's Hilux shortcut establishes character; summit / hammock / ube deliver brand payoff | **APPROVED FOR DEVELOPMENT** | Owner asked to organize and update the repository after reviewing and accepting this creative direction. The edit itself is not locked. |
| Cut A runtime and frame allocation | Approximately 49.8 seconds; 1195 frames at 24fps | **WORKING EDIT TARGET** | See cut-a-master-plan.md. Exact source in/out points remain unverified. |
| Albert identity direction | `1857.jpg` (candid outdoor photo) is the primary identity reference; `1862.jpg` (candid outdoor photo, stored rotated 90° CCW) is the secondary identity reference; `beat5b-hammock.mp4` is the wardrobe authority | **APPROVED DIRECTION** | Superseded the earlier "social-media ad screenshot" description; see `pipeline/02-approved-references/albert-continuity-register.md`. Files are gitignored and private. Gate 1 applies: multiple references attached, no real name in prompts, Mark confirms faces side-by-side. |
| Launch-line filename 2456.png | Resolved: the Flow-library `2456.png` is byte-identical to `2455.png` (SHA-256 `75a311b4…`, 1024×576) | **RESOLVED — SAME FILE** | `pipeline/02-approved-references/README.md`; sidecars `0B_…meta.json` and `2C-ext_…meta.json` record `2456.png` with the `2455.png` hash. |
| High-res three-vehicle plate `2456_highres_c2f0bb6.png` | Official three-vehicle plate for new generation (1672×941, SHA-256 `d288a93b…`) | **VERIFIED PASS (Mission 05 intake)** | Higher-resolution copy of the same approved composition: EVE LEFT, white Huracán blank mount CENTER, topo Hilux camper RIGHT, no UI. Still below 1920×1080; check softness on any 0A output. |

## Beat 0A visual acceptance criteria

- Clean 16:9 image with no phone UI, playback icon, selection overlay, mute icon, social UI or watermark.
- Porsche 992 Turbo S in Miami Blue on the LEFT; EVE plate legible.
- White Lamborghini Huracán Performante in the CENTER; rear plate mount blank matte black.
- Dark charcoal-green Toyota Hilux pop-up camper on the RIGHT, with topo wrap and dark off-road stance.
- Slate-blue storm dusk, mountain mist, wet asphalt, restrained ruby/crimson taillight reflections.
- Tail-light / bed-script softness on the Hilux is acceptable at the approved 1080p/24fps target, provided truck identity remains clear.
- The frame is a pre-launch hold. Do not describe the still itself as a moving launch.

## Repository presence check

The approved 2455.png plate was not among the 13 JPG files in the audited source commit `a2f3643c6d0d602801bbd43ad485f321d6bcf7de`. It was later staged locally (gitignored) in `pipeline/02-approved-references/`. Do not fabricate a path or claim it is committed. Add it only from the exact approved source file, retaining original bytes and recording SHA-256 and Git blob SHA.

The Albert reference images `1857.jpg` and `1862.jpg` are staged locally in `pipeline/02-approved-references/` and excluded from git. Their external storage location is not yet recorded (`CHIEF_OF_STAFF.md` §3).

## Change control

Any replacement of a locked frame requires an explicit owner decision. An alternate grade is an alternate until separately approved. Keep approval status, exact filename, source hash and approval date together.
