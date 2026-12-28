# Euroblend Automotive Commercial Production Archive

This repository is the production archive for the Euroblend automotive lifestyle commercial: source media, creative direction, continuity constraints, editorial decisions and quality-control records.

## Production control documents

- [Cut A master plan](production/cut-a-master-plan.md) — complete approximately 49.8-second story, frame-accurate 24fps allocation, shot direction and finishing gates.
- [Albert character continuity](production/albert-character-continuity.md) — identity-reference hierarchy, performance direction and character continuity rules.
- [Shot production matrix](production/shot-production-matrix.md) — beat-by-beat source mapping, verification status and remaining production work.
- [Sound design and brand finish](production/sound-design-and-brand.md) — sound narrative, music-rights gate, mix requirements and Euroblend product/end-card direction.
- [Asset manifest](production/asset-manifest.md) — source-file inventory, blob identities, duplicate-path findings and media-QC limitations.
- [Continuity bible](production/continuity-bible.md) — canonical vehicle identities, screen geography, weather/grade, narrative rules and prohibited continuity drift.
- [Approved frames](production/approved-frames.md) — owner-approved frame decisions, status and acceptance criteria.
- [Edit decision log](production/edit-decision-log.md) — dated decisions, audit findings and open editorial gates.

## Creative premise

**Two supercars take the road. Albert takes the adventure.**

The Porsche and Huracán establish automotive spectacle. Albert's Hilux shortcut establishes character and a different relationship with the journey. The summit reunion resolves the three-vehicle story. The hammock, rain, hot ube and Euroblend end card deliver the emotional and brand payoff.

This is a character-driven lifestyle commercial, not a race film. Do not portray Albert as trying to beat the supercars. The brand should be the final memory.

## Current production status

- Creative direction for Cut A is approved for development; the edit itself is not locked.
- Target master: 1920×1080, 16:9, 24fps, approximately 49.8 seconds. Use the 1195-frame allocation in the Cut A master plan rather than fractional-frame endpoints.
- Beat 0 v13 source remains locked and must not be regenerated or replaced. Cut A places the 0A staging hold before the existing aerial chase; this changes timeline placement, not the source footage.
- The owner-approved 2455.png three-vehicle launch-line plate remains conditional-pass / near-lock, with a light local grade check only. The exact binary is not in the audited repository baseline. 2456.png is unverified and is not an approved substitute.
- Albert's owner-supplied candid outdoor photograph is the primary identity anchor for future Albert-led generation. The supplied social-media ad screenshot is secondary context only and must not be reproduced with its UI or retouching. Neither image has been committed to this repository.
- The previous audit baseline contained 13 JPG and 12 MP4 files. All JPGs were visually inspected; MP4s were inventoried by blob identity but not decoded or watched frame-by-frame. See the asset manifest and shot matrix.

## Source-media and approval discipline

- Existing source media is immutable. Do not overwrite, rename, delete or deduplicate source assets without explicit editorial approval.
- Create grades, crops, stabilizations, retimes and generated derivatives as new files with traceability to parent path and blob SHA.
- Filenames and planning labels are not proof of shot content, approval or usable in/out points.
- Keep approved masters, alternates and rejected candidates clearly distinguished.
- Do not mark a video reviewed until it has been decoded and watched.
- Do not use uncleared commercial music. Confirm both master recording and composition/synchronization rights.
- Do not publish or call the edit production-ready until source mapping, character/vehicle continuity, audio rights, final mix and export QC are verified.

## Repository scope

This is a media and production-control archive. No application runtime, deployment or CI workflow is implied by the presence of this repository.
