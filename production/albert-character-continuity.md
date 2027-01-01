# Albert — Character and Performance Continuity

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../CHIEF_OF_STAFF.md) wins on authority, gates and rules. Newer `pipeline/` evidence wins over this file on asset status, hashes, frame counts and reference identity. Status synced on branch `chore/gemini-audit-broadcast-readiness`.

**Status:** Character direction approved; reference assets `1857.jpg` and `1862.jpg` staged locally and gitignored (not committed)  
**Use:** All Albert-led Hilux, shortcut, summit and lifestyle scenes in Euroblend Cut A.

## 1. Character principle

Albert is the protagonist and the human point of view of the commercial. He is an authentic overlanding enthusiast enjoying the journey, not a generic automotive model, action hero or supercar rival.

The performance should feel candid, relaxed and self-assured. The audience should see a real person having a good day outdoors.

## 2. Reference hierarchy

1. **Primary identity anchor:** `1857.jpg`, the candid outdoor photograph supplied by the owner, showing Albert near an overlanding vehicle and campsite equipment (SHA-256 `fee89d2df9b34c329380ba85649aab98e55773951efb54023dc389041966052f`, 1024×576), staged at `pipeline/02-approved-references/1857.jpg`. Use it together with `1862.jpg`.
2. **Secondary identity reference:** `1862.jpg`, a candid outdoor photograph (SHA-256 `f4a7e5a7227293724b9251ca6697c045d3b81414fc796a3ea6741a53e824f9ec`, 1024×576), staged at `pipeline/02-approved-references/1862.jpg`. It gives a cross-angle view of facial proportions, cheek/jaw contour, brow and temple-grey distribution. Its bright orange jacket, red camp chair and dog are not commercial wardrobe or props. The raw pixels are stored rotated 90° counter-clockwise; generate gitignored upright derivative **`1862_upright.jpg`** per [`pipeline/05-production-prompts/master-prompts-cut-a.md`](../pipeline/05-production-prompts/master-prompts-cut-a.md) §2 before upload.
3. **Actual production footage:** Once inspected, real footage of Albert takes precedence over generated interpretations for expression, wardrobe, posture, watch, driving position and gestures.

The reference photographs are gitignored locally, stored actively in private Supabase bucket `commercial-refs-private` (`TOOL_ROLES.md` §3), and cold-mirrored in private Google Drive ([`pipeline/ASSET_LOCATIONS.md`](../pipeline/ASSET_LOCATIONS.md)). Do not commit or redistribute them.

**Gate G1 / HS-4 (mandatory):** never generate Albert from text alone; keep Google Flow attachments `≤ 3` (`1.` `1857.jpg`, `2.` `1862_upright.jpg`, `3.` Gate G2 keyframe locking `beat5b-hammock.mp4` tan/ochre quarter-zip + grey/black patterned neck gaiter wardrobe). Never put Albert's real name or finger counts in a generator prompt. Mark personally confirms side-by-side still likeness and `1x` playback (**HS-4**), and active EDLs mechanically cap generated face holds at **`≤ 60 frames` (`2.50 s`)** (`2C-cab-A` + `2C-cab-B` hands/stereo cutaway).

## 3. Appearance and identity constraints

- Preserve Albert's recognizable facial structure, complexion, hairline, age presentation and natural smile from the primary identity anchor.
- Do not beautify, de-age, age-shift, slim, reshape or otherwise transform his face.
- Do not replace him with a generic lookalike or blend facial details from unrelated people.
- Keep skin texture and natural proportions believable; avoid plastic skin, excessive sharpening and artificial facial symmetry.
- Keep wardrobe consistent across all shots. The locked commercial wardrobe is the tan/ochre quarter-zip pullover and grey/black patterned neck gaiter from `beat5b-hammock.mp4`, with bare wrists.
- Preserve a watch only where the verified source footage shows it. Do not invent, move or swap a watch between wrists.
- Do not invent hand gestures, sipping, nodding or smiling. Retain only gestures actually present in the selected take or explicitly directed and approved.

## 4. Role and vehicle assignment

- Albert's story role is the Hilux driver / overlanding protagonist.
- Do not assign Albert to the Porsche or Huracán cockpit shots unless the source footage explicitly establishes that identity.
- The Hilux must remain the canonical dark charcoal-green Toyota Hilux pop-up camper with topo wrap and dark off-road stance. Do not substitute a generic F-150-style pickup.
- Match the same vehicle configuration, camper silhouette, wrap pattern and visible accessories across exterior and cabin shots.

## 5. Performance direction by beat

| Beat | Direction |
|---|---|
| 0A / starting line | Albert need not be visible. Establish the three-vehicle story cleanly. |
| 0B / fork | Make the Hilux's deliberate route choice clear. Avoid an unsafe-looking stunt or a confusing lane change. |
| 2C-ext / stone attack | The vehicle demonstrates capability; do not rely on an exaggerated speed effect. |
| 2C-cab / shortcut | Calm, attentive driving. A natural smile or nod is optional only if supported by the take. No exaggerated action-hero expression. |
| 3A / summit | Albert may be present only if the selected source supports it; do not add a synthetic person to a vehicle plate. |
| 3B / hammock | Relaxed, unposed enjoyment under the awning. Keep mug handling and hands physically coherent. |
| 4A / ube | Product-focused shot. Albert need not appear; prioritize credible preparation and appetizing texture. |

## 6. Continuity QC checklist

- [ ] Same recognizable Albert across all generated or selected Albert-led shots.
- [ ] No face morphing, identity blending or age shift.
- [ ] Wardrobe consistent within each continuous scene.
- [ ] Watch and wrist placement match source footage.
- [ ] Driving posture, steering position and seat orientation are physically plausible.
- [ ] Hands and fingers remain coherent; no unexplained gesture or sip.
- [ ] Hilux cabin and exterior clearly belong to the same vehicle.
- [ ] No Albert identity is assigned to the supercar drivers without evidence.

**Generation rule:** Use the primary owner-supplied candid photo as an identity reference only when generating Albert. Do not treat generated frames as proof of real events or real footage.
