# Commercial Continuity Bible

**Status:** Working production constraint register  
**Source of truth:** Owner-approved decisions stated in the production conversation. This document does not supersede later explicit owner approvals.

## Vehicle identity and screen geography

| Vehicle | Canonical identity | Staging position | Continuity markers |
|---|---|---|---|
| Porsche | Miami Blue Porsche 911 Turbo S (992) | LEFT | Rear EVE plate; full-width red rear lightbar; black wheels. |
| Lamborghini | Gloss white Lamborghini Huracán Performante | CENTER in three-vehicle lineup; alongside Porsche in two-car road coverage | Blank matte-black rear plate mount; red Y-shaped taillights; rear wing/engine-cover geometry. |
| Support rig | Dark charcoal-green Toyota Hilux pop-up camper | RIGHT in three-vehicle lineup | Raised pop-up camper; topo-wrap treatment; dark off-road stance. It must not drift into a generic F-150-style truck identity. |

For two-car moving road shots, the Porsche and Huracán are the paired lead vehicles. Preserve their established relative positions and travel direction from the approved shot reference; do not infer a lane swap from a new generation.

## Environment and grade

- Wet mountain pass / canyon road.
- Slate-blue storm dusk; overcast sky, low mountain mist, steady rain.
- Wet asphalt with restrained ruby/crimson taillight reflections.
- Maintain a natural cinematic contrast. No bright midday sun, artificial neon glow, or inconsistent weather between adjacent shots.
- 16:9 widescreen is the target master composition unless a deliverable explicitly requires another crop.
- Avoid phone gallery UI, play/pause icons, selection controls, watermarks, and unrelated overlays in exported frames.

## Locked and approved sequence decisions

### Beat 0 v13 — cold open
**Status: LOCKED.** Preserve as the cold open. Do not regenerate, replace, or silently reinterpret it.

### Beat 0A — launch-line staging
**Status: CONDITIONALLY APPROVED / NEAR-LOCK.** The owner accepted the clean 2455.png three-vehicle lineup plate as the strongest staging candidate, with a light local grade check only. The approved composition is Porsche/EVE LEFT, white Huracán CENTER, charcoal-green topo-wrapped Hilux pop-up camper RIGHT. It is a tense pre-launch hold, not a moving launch shot.

- Preserve 2455.png as the reference master.
- Do not perform a full re-roll.
- Do not treat an alternate generated grade as an automatic replacement.
- Veo image-to-video is intended to create the roll-off / initial acceleration after the staging hold.
- The exact 2455.png file is not in the audited repository commit; this is a documented external approval, not proof of repository inclusion.

### Beat 3A staging
The owner identified Beat 0A / 3A staging as the intended use after a light local grade check. Confirm exact edit placement against the timeline before relabeling or moving any source assets.

## Rejected / prohibited continuity drift

- Generic F-150-style camper substitution for the canonical Toyota Hilux.
- Missing or incorrect topo wrap / pop-up camper silhouette on the support rig.
- Swapping Porsche and Huracán screen geography without an explicit shot-specific reason.
- Text or plate characters appearing on the Huracán's blank rear mount.
- Unapproved vehicle additions, extra traffic, or altered vehicle count.
- Replacing EVE with another Porsche plate treatment.
- UI chrome or playback overlays baked into production masters.
- Regenerating a locked/approved still when a local grade correction is sufficient.

## Editorial principles

1. Treat approved frames and owner verdicts as continuity constraints, not loose inspiration.
2. Keep source media immutable. Grade, crop, stabilize, or retime only in new derivative exports.
3. Track every derivative back to its source filename and source blob SHA.
4. Keep approved masters separate from alternates and rejected candidates; never delete alternates without explicit approval.
5. If a vehicle identity, plate, screen position, or sequence beat is uncertain, mark it **UNVERIFIED** rather than guessing.
6. Do not send a clip to Veo or another generation stage until its source frame, intended motion, and continuity constraints are documented.
