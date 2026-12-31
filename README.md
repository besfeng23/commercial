# Euroblend Automotive Commercial Production Archive

> **Start here:** [`CHIEF_OF_STAFF.md`](CHIEF_OF_STAFF.md) is the operating playbook and authority contract for anyone running production from this repository. It defines the source-of-truth order, gates, budget defaults, kill rules and delivery specs. If any file disagrees with it, `CHIEF_OF_STAFF.md` wins.

This repository holds the production controls for the Euroblend stormy-dusk commercial: creative direction, continuity constraints, prompts, editorial decisions, QC records and finishing scripts. It is the working system a Chief of Staff uses to take Cut A to broadcast delivery.

## Operating documents

- [Chief of Staff playbook](CHIEF_OF_STAFF.md) — authority, gates, budgets, kill list, storage registry, definition of done.
- [Creative brief and audience](production/creative-brief-and-audience.md) — audience (PROPOSED), proposition, hook, payoff, 3B/4A chronology fix, brand memory, broadcast cutdowns.
- [Master prompt bible](pipeline/05-production-prompts/flow-prompt-pack-cut-a.md) — the only source of generation prompts. Older prompt files in the same folder are historical logs.
- [Audio production brief](pipeline/08-audio/audio-production-brief.md) — 4-stem spec, loudness profiles, sound narrative, music-rights gate.
- [Delivery specs](pipeline/09-final-exports/README.md) — picture and audio delivery requirements per channel.
- [Scripts guide](scripts/README.md) — finishing, QC and assembly scripts.

## Production control documents

- [Cut A master plan](production/cut-a-master-plan.md) — the 1195-frame (49.8 s) working timeline, shot direction and finishing gates. This is a working assembly length, not a delivery slot; delivery lengths are in the creative brief.
- [Albert character continuity](production/albert-character-continuity.md) — identity-reference hierarchy, performance direction and character continuity rules.
- [Shot production matrix](production/shot-production-matrix.md) — beat-by-beat source mapping, verification status and remaining production work.
- [Sound design and brand finish](production/sound-design-and-brand.md) — sound narrative, music-rights gate and end-card direction.
- [Asset manifest](production/asset-manifest.md) — source-file inventory, blob identities and duplicate-path findings.
- [Continuity bible](production/continuity-bible.md) — vehicle identities, screen geography, Condition B overtake bridge, rival drivers, weather/grade and narrative rules.
- [Approved frames](production/approved-frames.md) — owner-approved frame decisions, status and acceptance criteria.
- [Edit decision log](production/edit-decision-log.md) — dated decisions, audit findings and open editorial gates.
- [Pipeline](pipeline/) — staged folders 01–10: original footage, approved references, generated footage, contact sheets, prompts, shot specs, timeline/EDL, audio, exports, QC evidence.

## Creative premise

**Two supercars take the road. Albert takes the adventure.**

The Porsche and Huracán establish automotive spectacle. Albert's Hilux shortcut establishes character and a different relationship with the journey. The summit reunion resolves the three-vehicle story. The hammock, rain, hot ube and Euroblend end card deliver the emotional and brand payoff.

This is a character-driven lifestyle commercial, not a race film. Do not portray Albert as trying to beat the supercars. The brand should be the final memory. Generic or AI-feel video is forbidden, and a commercial that does not hit the audience is forbidden.

## Current production status (synced to commit `9779033` and later pipeline evidence)

- Creative direction for Cut A is approved for development; the edit is not locked. Audience, hook, payoff and cutdown structure are PROPOSED in the creative brief and await Mark's approval.
- Working timeline: 1920×1080, 16:9, 24 fps, 1195 frames (49.7917 s). Proposed primary broadcast cut: 30 s TV hero.
- **Conformed: 751 / 1195 frames (62.8%)** = 602 (Mission 03) + 72 (Beat 0B) + 77 (Beat 2C-ext). Of these, the 96 frames of Beat 2A come from `7Cs6X.mp4` (752×416) upscaled 2.6×, which fails the resolution floor. **Broadcast-usable conformed frames: 655 / 1195 (54.8%).** Beat 2A needs a true 1080p shot.
- Beat 0 v13 source remains locked and must not be regenerated or replaced. The true v13 master file is still missing.
- Three-vehicle staging plate: `2455.png` and the Flow-library `2456.png` are the same bytes (SHA-256 `75a311b4…`, 1024×576). The official plate for new generation is the higher-resolution `2456_highres_c2f0bb6.png` (SHA-256 `d288a93b…`, 1672×941). Both are gitignored.
- Albert's references: `1857.jpg` (primary candid outdoor photo) and `1862.jpg` (secondary candid outdoor photo), both gitignored; wardrobe authority is `beat5b-hammock.mp4`.
- The baseline contains 13 JPG and 13 MP4 files. All 13 MP4s were decoded and visually inspected in Mission 01 (`pipeline/10-qc-evidence/mission-01-media-qc-report.md`).
- **Media is not in git** beyond the root baseline files. The external storage location is not yet recorded; see the storage registry in `CHIEF_OF_STAFF.md` §3.
- Generation model: docs conflict between Veo 3.1 (rule) and Omni 1.2 Flash (actually used). Decision for Mark; recommended default Veo 3.1 for hero shots.

## Source-media and approval discipline

- Existing source media is immutable. Do not overwrite, rename, delete or deduplicate source assets without explicit editorial approval.
- Create grades, crops, stabilizations, retimes and generated derivatives as new files with traceability to parent path and blob SHA.
- Filenames and planning labels are not proof of shot content, approval or usable in/out points. Unapproved edits carry the `TEMP_ROUGH_` prefix.
- Keep approved masters, alternates and rejected candidates clearly distinguished.
- Do not mark a video reviewed until it has been decoded and watched.
- Do not use uncleared commercial music. Confirm both master recording and composition/synchronization rights.
- Do not publish or call the edit production-ready until source mapping, character/vehicle continuity, audio rights, final mix and export QC are verified and Mark has approved it.
