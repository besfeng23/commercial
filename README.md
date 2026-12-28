# Automotive Commercial Production Archive

This repository is the source archive for the automotive commercial's approved stills, video clips, continuity references, and editorial decisions.

## Production control documents

- [Asset manifest](production/asset-manifest.md) — complete source-file inventory, blob identities, duplicate-path findings, and media-QC limitations.
- [Continuity bible](production/continuity-bible.md) — canonical vehicle identities, screen geography, weather/grade, locked beats, and prohibited continuity drift.
- [Approved frames](production/approved-frames.md) — owner-approved frame decisions, status, and acceptance criteria.
- [Edit decision log](production/edit-decision-log.md) — dated decisions, audit findings, and open editorial gates.

## Source-media handling

- Existing source media is immutable. Do not overwrite, rename, delete, or deduplicate source assets without explicit editorial approval.
- Create grades, crops, stabilizations, retimes, and other derivatives as new files with traceability to the original path and blob SHA.
- Treat filenames as source identifiers, not proof of beat assignment or approval status.
- Keep approved masters, alternates, and rejected candidates clearly distinguished.
- Do not mark a video as reviewed until it has been decoded and watched; file presence and blob identity alone are not visual QC.

## Current audit baseline

- Audited source commit: `a2f3643c6d0d602801bbd43ad485f321d6bcf7de`
- Baseline inventory: 13 JPG files and 12 MP4 files.
- All 13 JPGs were fetched and visually inspected. The checked-in stills show the Porsche and Huracán two-car sequence; none establishes the canonical Hilux support rig.
- All 12 MP4s were fetched for blob identity and duplicate checks. Frame-by-frame review, technical metadata extraction, and shot assignment remain outstanding.
- The owner-approved 2455.png Beat 0A staging plate and locked Beat 0 v13 are documented as production decisions; the exact 2455.png file is not present in the audited source commit.

## Approval discipline

The owner-approved Beat 0 v13 remains locked as the cold open. The clean 2455.png three-vehicle frame is a conditional pass / near-lock for Beat 0A / 3A staging, with only a light local grade check. It is a pre-launch hold; Veo I2V is intended to provide the subsequent roll-off. See the control documents for full constraints.

## Repository scope

This is a media and production-control archive. No application runtime, deployment, or CI workflow is implied by the presence of this repository.
