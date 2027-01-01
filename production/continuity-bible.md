# Commercial Continuity Bible

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../CHIEF_OF_STAFF.md) wins on authority, gates and rules. Newer `pipeline/` evidence wins over this file on asset status, hashes, frame counts and reference identity. Status synced on branch `chore/gemini-audit-broadcast-readiness`.

**Status:** Working production constraint register  
**Source of truth:** Owner-approved decisions stated in the production conversation and recorded in the approval register. This document does not supersede later explicit owner approvals.

## Creative premise and narrative

**Two supercars take the road. Albert takes the adventure.**

This is a character-driven Euroblend lifestyle commercial, not a race film. The Porsche and Huracán establish spectacle and performance. Albert's Hilux shortcut establishes personality and a different relationship with the journey. The summit reunion resolves the three-vehicle story. The hammock, rain, hot ube and Euroblend end card deliver the emotional and brand payoff.

- Albert is the protagonist of the Hilux / overlanding story, not a supercar rival.
- Do not imply that Albert is trying to beat the Porsche or Lamborghini.
- The fork must make the deliberate route choice unmistakable.
- The summit reunion is a shared destination, not a race result.
- The product transition must feel motivated by the outdoor experience: adventure → shortcut → summit → shelter → hammock → warm ube → Euroblend.

## Vehicle identity and screen geography

| Vehicle | Canonical identity | Staging position | Continuity markers |
|---|---|---|---|
| Porsche | Miami Blue Porsche 911 Turbo S (992) | LEFT | Rear EVE plate; full-width red rear lightbar; black wheels. |
| Lamborghini | Gloss white Lamborghini Huracán Performante | CENTER in three-vehicle lineup; paired with Porsche in two-car road coverage | Blank matte-black rear plate mount; red Y-shaped taillights; rear wing / engine-cover geometry. |
| Support rig | Dark charcoal-green Toyota Hilux pop-up camper | RIGHT in three-vehicle lineup | Raised pop-up camper; topo-wrap treatment; dark off-road stance. It must not drift into a generic F-150-style truck identity. |

For two-car moving road shots, the Porsche and Huracán are the paired lead vehicles. Preserve their established relative positions and travel direction from the approved shot reference; do not infer a lane swap from a new generation. Do not assign Albert to either supercar cockpit unless the source footage explicitly establishes that identity.

## Environment and grade

- Wet mountain pass / canyon road for the automotive sequence.
- Slate-blue storm dusk; overcast sky, low mountain mist, steady rain.
- Wet asphalt with restrained ruby/crimson taillight reflections.
- Maintain natural cinematic contrast. No bright midday sun, artificial neon glow or inconsistent weather between adjacent shots.
- Lifestyle transition may become warmer and more intimate under the Hilux awning; preserve believable continuity of location, weather and time.
- 16:9 widescreen is the target master composition unless a deliverable explicitly requires another crop.
- Avoid phone gallery UI, play/pause icons, selection controls, social-media chrome, watermarks and unrelated overlays in exported frames.

## Albert character continuity

- Albert is the recognizable real person shown in the owner's candid outdoor selfie near the overlanding setup. That image is the primary identity anchor for any future Albert-led generation.
- The secondary identity reference is `1862.jpg`, a candid outdoor photograph (stored rotated 90° counter-clockwise; generate gitignored upright derivative `1862_upright.jpg` before upload). Use it for facial cross-angle only; its bright orange jacket is not the commercial wardrobe. This replaces the earlier description of a social-media advertisement screenshot.
- Preserve Albert's recognizable facial structure, complexion, age presentation, hair and natural smile. Do not de-age, beautify, reshape or replace him with a generic lookalike.
- Actual selected footage takes precedence over generated interpretations for expression, wardrobe, posture, watch, driving position and gestures.
- Keep wardrobe consistent within continuous scenes. Do not impose a wardrobe based solely on a still reference if actual footage shows otherwise.
- Preserve a watch only where verified source footage shows it; do not invent or move it between wrists.
- Do not manufacture a nod, smile, sip or hand gesture. Retain only what is present in the selected take or explicitly directed and approved.
- Albert's role is the Hilux driver / overlanding protagonist (`2C-cab-A` face hold mechanically capped at `≤ 60 f` / `2.50 s` + `2C-cab-B` hands/stereo cutaway). Do not assign him to Porsche or Huracán cockpit scenes without source evidence.
- The reference photographs `1857.jpg`, `1862.jpg`, and `1862_upright.jpg` are staged locally in `pipeline/02-approved-references/` (gitignored), synced via active private Supabase bucket `commercial-refs-private` (`TOOL_ROLES.md` §3), and cold-mirrored in private Google Drive (`pipeline/ASSET_LOCATIONS.md`). Gate G1 / **HS-4** (`CHIEF_OF_STAFF.md` §3.2) applies.

See [Albert character continuity](albert-character-continuity.md) for the full identity hierarchy and performance checklist.

## Locked and approved sequence decisions

### Beat 0 v13 — locked source footage
**Status: LOCKED CREATIVE SOURCE (`HARD_BLOCKED` pending master file ingest).** Preserve the exact source footage (`owner_locked = false` in ledger until the missing MP4 is ingested into `commercial-refs-private` and SHA-verified). Do not regenerate, replace or silently reinterpret it.

Cut A places the 0A launch hold & roll-off before the existing v13 aerial chase, then proceeds to the 0B fork.

### Beat 0A — launch-line staging & immediate roll-off
**Status: CONDITIONALLY APPROVED / NEAR-LOCK.** The owner accepted the clean three-vehicle lineup plate (`2456_highres_c2f0bb6.png`, `1672×941`) as the official staging master: Porsche/EVE LEFT, white Huracán CENTER, charcoal-green topo-wrapped Hilux pop-up camper RIGHT.

- Preserve `2455.png` (`= 2456.png`, `1024×576`) and official high-res `2456_highres_c2f0bb6.png` (`1672×941`).
- In [`master-prompts-cut-a.md`](../pipeline/05-production-prompts/master-prompts-cut-a.md), `Veo 3.1` (`Frames to Video`) performs a brief `0.5 s` (`12 f`) pressurized rain/exhaust hold followed immediately (`0.5–0.9 s`) by staggered forward roll-off so motion lands cleanly inside the `1.50 s` (`36 f`) `30 s` TV Hero opening.
- The plate files are gitignored locally, active in private Supabase bucket `commercial-refs-private`, and cold-mirrored in private Google Drive (`pipeline/ASSET_LOCATIONS.md`).

### Beat 3A — summit payoff (`96 f` in `30 s` / `120 f` in `45 s`)
At the wet summit overlook, the Porsche (`EVE`, LEFT) and white Huracán (blank mount, CENTER) roll to a halt steaming and ticking after pushing hard on tarmac as the camera reveals the topo-wrapped Hilux pop-up camper (RIGHT) **already parked dry with its side canvas awning pitched and camp kettle steaming**—motivating the direct cut to `4A` hot ube pour + `3B` Albert already dry in the hammock.

## Screen-geography bridge: Condition B (0B → 1 v10)

- In Beat 0B (locked, source f72–f143) the Porsche `EVE` is on the **LEFT** and the white Huracán is on the **RIGHT**, matching the three-vehicle plate.
- In `rear-lock.mp4` (Beat 1 v10) the Huracán is on the **LEFT** and the Porsche `EVE` is on the **RIGHT**.
- **Approved resolution (Condition B, recorded in `pipeline/03-ai-generated-footage/0B_fork-split_omni-1.2-flash_v01.meta.json`):** treat the change as an off-screen overtake across the cut f263→f264, bridged by a downshift/pass sound cue (SND-03/SND-04 in the sound cue sheet). `rear-lock.mp4` is **not** flipped, because mirroring would reverse the `EVE` plate.
- This is the only approved exception to the rule against swapping Porsche/Huracán left-right positions. Any other swap needs an explicit shot reason approved by Mark.

## Rival-driver continuity (Beats 2A and 2B)

Neither supercar driver is Albert. Keep each rival driver consistent within the cut.

| Beat | Source | Driver as inspected (Mission 01) | Lock |
|---|---|---|---|
| 2A Porsche cockpit | `7Cs6X.mp4` (752×416, dropped from the plan) | Older man in a black cap and glasses, single watch on the left wrist | Superseded when the true 1080p Beat 2A is made. The new 2A driver is shown from behind, anonymous, unless Mark approves a driver reference. If the face is visible, it must match whatever driver Mark approves. |
| 2B Huracán cockpit | `huracan-cockpit.mp4` | Younger man in a black jacket, bare wrists, no cap or glasses | Keep this driver. Do not add a cap, glasses or watch. |

- The two rival drivers are different people; do not blend them.
- Do not assign Albert's likeness to either supercar.
- `9Tv0D.mp4` (watches on both wrists, jump cuts) and `oZPcu.mp4` (red hood line) stay rejected.

## Rejected / prohibited continuity drift

- Generic F-150-style camper substitution for the canonical Toyota Hilux.
- Missing or incorrect topo wrap / pop-up camper silhouette on the support rig.
- Swapping Porsche and Huracán screen geography without an explicit shot-specific reason.
- Text or plate characters appearing on the Huracán's blank rear mount.
- Unapproved vehicle additions, extra traffic or altered vehicle count.
- Replacing EVE with another Porsche plate treatment.
- UI chrome or playback overlays baked into production masters.
- Regenerating a locked / approved still when a local grade correction is sufficient.
- Turning the commercial into a race narrative or portraying Albert as trying to beat the supercars.
- Generic, exaggerated or identity-drifting depictions of Albert.

## Editorial principles

1. Treat approved frames and owner verdicts as continuity constraints, not loose inspiration.
2. Keep source media immutable. Grade, crop, stabilize, retime or generate only as new derivatives.
3. Track every derivative back to its source filename and source blob SHA.
4. Keep approved masters, alternates and rejected candidates separate; never delete alternates without explicit approval.
5. If a vehicle identity, plate, screen position, Albert identity or sequence beat is uncertain, mark it **UNVERIFIED** rather than guessing.
6. Do not send a clip to Veo or another generation stage until its source frame, intended motion and continuity constraints are documented.
