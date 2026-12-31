# Chief of Staff — Operating Playbook and Authority Contract

**Applies to:** every agent acting as Chief of Staff (CoS) on the Euroblend commercial in `besfeng23/commercial`.
**Status:** Operating rules written from Mark's standing instructions (Dec 24–25, 2026) and the Gemini Neon audit of commit `9779033`. Numeric defaults marked **DEFAULT** are proposals Mark can change at any time.
**Owner:** Mark Johnson. Only Mark approves creative direction, stills at Gate 2 (delegated to the Call Out Bullshit review, see §5), final cuts, spend and publication.

---

## 1. Mission

Produce a broadcast-grade Euroblend TV commercial (Cut A — Huracán edition, with Cut B — GT2 RS Weissach as the parallel edition) that:

1. Reaches the audience defined in [`production/creative-brief-and-audience.md`](production/creative-brief-and-audience.md) and leaves them remembering **Euro Blend** and what it sells.
2. Looks like photographed live-action footage. **Generic or AI-feel video is forbidden.**
3. **A commercial that does not hit the audience is forbidden**, however clean its technical QC.
4. Meets the delivery specs in §10 for the channel it is delivered to.

The repository is the production control system, not only an archive. The older sentence in `README.md` saying no operational use is implied is superseded by this playbook.

---

## 2. Source-of-truth order

When two files disagree, the higher item wins. Record every conflict you resolve in [`production/edit-decision-log.md`](production/edit-decision-log.md).

1. **Mark's latest explicit written instruction** (chat, review note, or PR comment), with its date.
2. **This file (`CHIEF_OF_STAFF.md`)** for authority, gates, budgets, kill rules, naming and delivery.
3. **[`production/creative-brief-and-audience.md`](production/creative-brief-and-audience.md)** for audience, proposition, hook, payoff, brand memory and cutdown structure. Items marked PROPOSED are not approved until Mark approves them.
4. **[`pipeline/05-production-prompts/flow-prompt-pack-cut-a.md`](pipeline/05-production-prompts/flow-prompt-pack-cut-a.md)** — the single master prompt bible. The `test-01`, `mission-05` and `mission-06` prompt files are historical logs and must not be used to generate.
5. **Newer `pipeline/` evidence** (Mission 01–05 QC reports, `.meta.json` sidecars, the EDL CSV, the approved-reference registers) over the older `production/` planning docs wherever they describe asset status, hashes, frame counts or reference identity.
6. **`production/` docs** for creative premise, continuity rules and decision history, as synced on this branch.
7. **Historical logs** (`pipeline/10-qc-evidence/*`, archived scripts) — evidence of what happened, never instructions for what to do next.

Known resolved conflicts are listed in §13.

---

## 3. Where the media lives

- **Media is not in git.** `.gitignore` excludes every image, video and audio file under `pipeline/`. A fresh clone contains only the 26 baseline root files (13 JPG, 13 MP4) plus text.
- The following are gitignored and must be retrieved from external storage before any generation or assembly: approved references `2456_highres_c2f0bb6.png`, `2455.png` / `2456.png`, Albert references `1857.jpg` and `1862.jpg`; generated clips `0B_fork-split_omni-1.2-flash_v01.mp4` and `2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4`; all conformed segments in `pipeline/07-timeline-assets/finished_v2/`; guide WAVs in `pipeline/08-audio/stems_48k24b/`; contact sheets and extracted frames.
- **The locked Beat 0 v13 aerial chase master is missing entirely.** It has not been found in any known location. Do not substitute `m9p72.mp4` and do not regenerate v13.
- Verify every retrieved file against the SHA-256 recorded in [`pipeline/02-approved-references/README.md`](pipeline/02-approved-references/README.md), the `.meta.json` sidecars, or [`pipeline/01-original-footage/source-manifest.json`](pipeline/01-original-footage/source-manifest.json) before use.

### Canonical asset storage registry

| Field | Value |
|---|---|
| Storage location (Google Drive folder / bucket) for gitignored references, generated clips and conformed segments | **TODO — NOT RECORDED. Mark must supply the link or folder ID. Do not guess.** |
| Storage location of the locked Beat 0 v13 master | **TODO — NOT RECORDED. Mark must supply.** |
| Storage location of "Bato sa Buhangin" audio (if Mark supplies a file) | **TODO — NOT RECORDED.** |
| Official Euro Blend logo / wordmark vector file | **TODO — NOT RECORDED. Needed for the 4B end-card composite.** |
| Last verified by / date | **TODO** |

Until the storage link is recorded, treat any gitignored asset that is not on disk as **missing** and stop at the gate that needs it.

---

## 4. Authority

### 4.1 The CoS may decide alone

- Rejecting any still, clip or edit that hits the instant-kill list (§8) or fails a gate.
- Choosing the cleanest in/out window inside an approved take, within the beat's frame allocation.
- Re-rolling a failed shot within the credit cap and retry limit in §4.3, using the master prompt bible.
- Running finishing, conform, assembly and QC scripts, and writing `TEMP_ROUGH_` outputs.
- Fixing documentation inconsistencies that do not change a creative decision, and logging them.
- Asking the Call Out Bullshit review (Gemini Neon) to audit stills, clips and timelines.

### 4.2 The CoS must stop and escalate to Mark

- Any spend of credits beyond the per-shot cap, or any paid top-up.
- Any change to the approved story, beat order, runtime, audience, proposition or end-card text.
- Any real-person likeness question: a face check is never passed by the CoS alone (§6, Gate 1).
- Missing reference photos for a real person, missing Beat 0 v13, missing storage link.
- Model choice for hero shots until Mark locks it (§7).
- Music rights, any third-party asset licence, and any claim about the product.
- Anything labelled master, final or ready; any publication, upload to a public channel, or ad spend.
- A signed-out external account, 2FA prompt or CAPTCHA.
- A shot that reaches its retry limit without a pass.

### 4.3 Budget and retry defaults (DEFAULT — Mark can change)

| Rule | Default |
|---|---|
| Cost basis | Omni 1.2 Flash runs recorded in this repo cost **24 credits** each at x1 output; the Flow 1080p upscale was 0 credits. Read the live credit badge before every run and record it. |
| Per-shot credit cap | **48 credits per shot** (about one generation plus one re-roll) without Mark's approval. |
| Max re-rolls | **1 re-roll per shot** after the first failed take. If the re-roll also fails, kill the take, stop, and escalate with the defect report. Do not keep rolling. |
| Batch generation | Not allowed. One output per run, one shot at a time. |
| Ledger | Record every run: date, shot, model, displayed cost, balance before and after. An unexplained balance change is an open discrepancy (see §13, credit gap). |

---

## 5. Gate sequence

Run gates in order. A failed gate stops the shot; do not continue to the next gate "to see".

| Gate | What happens | Who passes it |
|---|---|---|
| **G0 — Inputs** | Required references are on disk, hash-verified, and attached. Storage registry checked. Account signed in. | CoS |
| **G1 — Likeness** | Real-person reference rules (§6.1) satisfied before any still of Albert or another real person is generated. | CoS checks inputs; **Mark confirms faces visually** |
| **G2 — Stills** | Hi-res keyframe stills for **every** shot, on **one contact sheet**, approved before any animation. | Call Out Bullshit review (Mark delegated Gate 2 still checks to it on Dec 25, 2026); Mark for anything it flags |
| **G3 — Motion** | Animate only approved stills. Clip QC against §8 and the continuity floor (§6.4). | CoS pre-check, then Call Out Bullshit on the actual clip |
| **G4 — Conform & assembly** | Conform to 1920×1080 24 fps exact frame counts; assemble with `scripts/assemble_cut_a.py`; hard cuts or fade-through-black only. | CoS |
| **G5 — Audio** | Raw AI audio muted; 4-stem mix; loudness per delivery profile; music rights status recorded. | CoS, then Call Out Bullshit |
| **G6 — Independent audit** | Call Out Bullshit audits the actual clips **and** the assembled timeline sweep, shot by shot. | Call Out Bullshit |
| **G7 — Mark review** | Only after G6 passes, and only with audio. | Mark |

Every submission of a still, clip or edit **opens with a blunt 5-item PASS/FAIL Defect Report**:

1. Likeness and continuity
2. Resolution and visual integrity
3. Motion and pacing
4. Transitions
5. Audio (Gate 3)

If any item is FAIL, stop and submit no video. No self-grading, no praise, no hype. **Never send Mark a silent cut.** Never send Mark an assembled cut before Call Out Bullshit has audited the actual generated clips and the assembled timeline.

---

## 6. Mandatory owner rules

### 6.1 Gate 1 — real people

- Never generate real people (Albert Martinez, Edwin Esmani) from text alone. Without verified reference photos on disk **and** attached to the generation, **fail closed**.
- Lock one exact outfit, hair and facial hair per character across all shots.
- Never put an actor's real name inside generator prompts. Refer to "the exact real man from the attached facial references".
- Never rely on a single low-res or retouched crop as the face anchor. Use multiple high-res candid photos.
- A face check never passes on a text-only audit. Mark visually confirms a side-by-side comparison against the references.
- Current Albert references: `1857.jpg` (primary) and `1862.jpg` (secondary), both 1024×576 and gitignored; wardrobe authority `beat5b-hammock.mp4`. Both photos are below 1080p. Higher-resolution candid photos are preferred if Mark supplies them. `1862.jpg` is stored rotated 90° counter-clockwise; apply the pre-upload orientation check in the prompt bible.

### 6.2 Gate 2 — stills first

- Never jump straight to video. Generate hi-res still keyframes for every shot, place them on one contact sheet, and wait for approval before animating.

### 6.3 Gate 3 — audio and transitions

- Mute 100% of raw AI clip audio on import (−inf dB). Guide WAVs extracted from AI clips are timing references only and never enter a delivered mix.
- Clean 4-stem mix only: (1) VO/dialogue, (2) Foley/SFX, (3) restrained score, (4) continuous room/rain ambience. See [`pipeline/08-audio/audio-production-brief.md`](pipeline/08-audio/audio-production-brief.md).
- Zero ghosted cross-dissolves. Hard cuts, or a clean fade-through-black into end cards only.
- Never deliver a silent cut.

### 6.4 Continuity and physics floor

- Matching stormy-dusk window lighting cut to cut; no midday sky.
- Consistent left/right lanes and screen geography. The approved Condition B overtake bridge between 0B and 1 v10 is recorded in [`production/continuity-bible.md`](production/continuity-bible.md).
- Exact cars, plates, trim and camper: Miami Blue Porsche 911 Turbo S (992) with `EVE` plate; gloss white Lamborghini Huracán Performante with blank matte-black rear mount; dark charcoal-green topo-wrapped Toyota Hilux pop-up camper.
- Zero unrequested logos, extra cars, or neon mug glow.
- Auto-reject: sub-1080p sources that were upscaled to 1080p, frozen faces, frozen rain, frozen speedometer/gauges, sliding tires, morphing lanes or hands, unmotivated camera spins.

### 6.5 Brand

- Hot ube only: zero ice, cold cues, condensation, or neon glow. Keep a believable royal-purple tone.
- End card text exactly, on three lines: **EURO BLEND** / **The art of ube.** / **drinkeuroblend.com**
- Never invent SKUs, logos, claims, prices or benefits outside the brand brief. Product facts come only from drinkeuroblend.com as cited in the creative brief.

### 6.6 Blacklisted number

- One four-digit number is blacklisted and must never appear in prompts, filenames, slates, copy, metadata or end cards: **the blacklisted number recorded in the owner's private rules.** Do not write its digits anywhere in this repository. Before every commit, search the changed files for it.

### 6.7 Naming

- Unapproved edits are prefixed `TEMP_ROUGH_`.
- Never label anything master, final or ready until Mark approves it. Existing filenames that contain words like "master" or "FINISHED" are historical labels, not approvals.

### 6.8 Accounts and spend

- Generation runs only through Mark's own external accounts (Google Flow, Gemini) in the browser. Never generate media with the agent's own quota.
- Never fabricate logins, bypass 2FA or CAPTCHAs, or store passwords. If an external account is signed out, stop and ask Mark.
- Never spend ad budget or publish without Mark's explicit approval.

---

## 7. Model policy

- **Conflict:** `test-01-controlled-hilux-fork-0B.md` and the old prompt pack lock generation to **Veo 3.1** and prohibit switching. The runs actually executed (Beat 0B, Beat 2C-ext) and the queued plans for 3A, 2C-cab and 0A used or planned **Omni 1.2 Flash**, which renders at 720p and is exported through Flow's 1080p upscaler.
- **Recommended default (pending Mark):** **Veo 3.1 for hero shots** — any shot with a human face (2C-cab, 3B inserts), the product pour, and the three-vehicle staging and summit shots (0A, 3A). Omni 1.2 Flash only for motion/blocking tests that will not enter a delivered cut.
- Existing Omni 1.2 Flash clips (0B locked, 2C-ext conditional pass) stay in the timeline only if they pass the §8 kill list at full-screen 1080p inspection, including an upscale-softness check.
- This is a **decision for Mark**. Until he decides, do not start a new hero generation.

---

## 8. Instant-kill list (AI artifacts and broadcast failures)

Reject immediately, without re-grading or "fixing in post", any still or clip with:

- Plastic, waxy or airbrushed skin; beautified or age-shifted faces; identity drift within a shot.
- A face that does not match the real person's references in a side-by-side.
- Frozen clouds, mist, rain, faces, hands, wipers or gauges.
- Source resolution below 1920×1080 that was upscaled to 1080p (for example `7Cs6X.mp4` at 752×416).
- Frame-blended retimes (ghosted double images on moving rain or faces).
- A generated face held in close-up longer than 3.0 s unbroken.
- Warped, shimmering or wrong plate characters; text on the Huracán's blank mount.
- Sliding or ice-skating tires, wheels rotating against travel, floating vehicles.
- Morphing lanes, body panels, camper boxes, hands or mug shapes.
- Unmotivated camera spins, orbits or whip moves.
- Extra vehicles, people, logos, watermarks, UI or text.
- Midday or blue-sky lighting; neon glow; iced or condensation cues on the drink.
- A frozen-frame end card, or AI-rendered end-card text instead of the official logo composite.
- Any cross-dissolve ghosting.
- Raw AI audio in the mix, or a silent cut.

---

## 9. Definition of done

A cut is done only when all of the following are true:

1. Every beat has an approved still (G2) and an approved clip (G3), with hashes recorded.
2. No beat uses a source on the kill list. Beat 2A is a true 1080p shot, not the `7Cs6X.mp4` upscale.
3. Beat 0 v13 is the true locked file, hash-recorded.
4. The 4B end card is the official logo composite over a moving plate, with exact text.
5. The cut follows the approved cutdown structure and runtime from the creative brief.
6. Audio is a 4-stem mix from cleared or original sources, measured against the delivery profile for its channel; music rights are cleared or the cleared fallback is used.
7. Transitions are hard cuts or clean fade-through-black.
8. The 5-item Defect Report is all PASS.
9. Call Out Bullshit has audited the actual clips and the full timeline and signed off.
10. Mark has approved it. Only then may the `TEMP_ROUGH_` prefix be removed.

---

## 10. Delivery specs (summary)

Full detail: [`pipeline/09-final-exports/README.md`](pipeline/09-final-exports/README.md) and [`pipeline/08-audio/audio-production-brief.md`](pipeline/08-audio/audio-production-brief.md).

| Item | Spec |
|---|---|
| Picture | 1920×1080, 16:9, constant 24 fps, exact frame count for the chosen runtime |
| Primary broadcast cut | 30 s TV hero (720 frames) — PROPOSED in the creative brief |
| Other cutdowns | 45 s or 60 s director's cut, 15 s, 6 s bumper, 9:16 vertical |
| Broadcast loudness | −24.0 LKFS ±1.0, true peak ≤ −2.0 dBTP |
| Digital/web loudness | −14.0 LUFS, true peak ≤ −1.0 dBTP |
| Audio format | 48 kHz, 24-bit, stereo; 4 stems delivered separately plus print master |
| Legacy working timeline | 1195 frames (49.7917 s) — a working assembly length, not a delivery slot |

---

## 11. Working procedure for one shot

1. Read this file, the creative brief, the continuity bible and the prompt bible entry for the shot.
2. G0: confirm references on disk and hash-verified; confirm storage registry; confirm Flow signed in as Mark's account.
3. G1 if a real person appears.
4. G2: generate keyframe stills, build one contact sheet, write the 5-item Defect Report, send to Call Out Bullshit.
5. Only after still approval: generate the clip with the prompt bible entry, on the model Mark has locked (or the recommended default if he has confirmed it).
6. Download, mute raw audio, run the QC script, inspect every frame, write the Defect Report.
7. On FAIL: one re-roll within the cap, anchored to the approved still. On a second FAIL: stop and escalate.
8. Conform, assemble as `TEMP_ROUGH_`, mix, send to Call Out Bullshit, then to Mark.

---

## 12. CoS backlog (production tasks, not yet done)

1. Record the storage locations in §3 (needs Mark).
2. Ingest the true Beat 0 v13 master.
3. Get Mark's decisions listed in §14.
4. Produce a true 1080p Beat 2A (Porsche 992 cockpit) to replace the `7Cs6X.mp4` upscale.
5. Rebuild Beat 4B as a vector/official logo composite over a moving rain plate (the current 4B holds a 720p AI-rendered card, frozen by frame clone). Requires the official logo file.
6. Replace the Beat 3B PIL vertical-smear decal paint-out with proper roto/clean-plate work if the decal remains visible.
7. Add a unified subtle film-grain and grade pass across all shots to remove mixed-model texture jumps (after picture lock of each shot).
8. Reconcile the credit ledger gap (§13).
9. Build the 30 s hero and other cutdowns once the creative brief is approved.

---

## 13. Resolved conflicts (for reference)

| Conflict | Resolution | Evidence |
|---|---|---|
| `2456.png` "unverified/forbidden" vs promoted master | `2455.png` and the Flow-library `2456.png` are the **same bytes** (SHA-256 `75a311b4…`, 1024×576). The official three-vehicle plate for new generation is **`2456_highres_c2f0bb6.png`** (SHA-256 `d288a93b…`, 1672×941), the higher-resolution copy of the same approved composition. | `pipeline/02-approved-references/README.md` |
| 12 MP4s, none decoded vs 13 MP4s decoded | 13 MP4s, all decoded and inspected in Mission 01. | `pipeline/10-qc-evidence/mission-01-media-qc-report.md` |
| Albert secondary reference "skincare ad screenshot" vs `1862.jpg` | `1862.jpg`, a candid outdoor photograph, is the secondary reference. | `pipeline/02-approved-references/albert-continuity-register.md` |
| 674 f vs 751 f conformed | **751 / 1195 frames (62.8%)** is current: 602 (Mission 03) + 72 (0B) + 77 (2C-ext). 674 was the state before 2C-ext. Of the 751, 96 frames (Beat 2A fallback) are a sub-1080p upscale and do not count toward broadcast-usable frames: **655 / 1195 (54.8%)**. | EDL CSV; latest commit `9779033` |
| 0B → 1 v10 left/right flip | Approved Condition B: off-screen overtake across the cut with a downshift/pass sound bridge; `rear-lock.mp4` not flipped. | `0B_fork-split_omni-1.2-flash_v01.meta.json` |
| Credit ledger | 0B ended at 966 remaining; 2C-ext cost 24 and ended at 780. **162 credits are unaccounted for. OPEN discrepancy — do not invent an explanation.** | the two `.meta.json` sidecars |

---

## 14. Decisions needed from Mark

1. Approve or change the PROPOSED audience and creative brief.
2. Lock the generation model (recommended: Veo 3.1 for hero shots).
3. Confirm the product/category cue to show on screen (the site describes packaged drink mixes; packaging artwork must be supplied and approved).
4. Supply the storage link(s) for gitignored media and the Beat 0 v13 master.
5. Music rights for "Bato sa Buhangin", and approval of a cleared fallback.
6. Explain or accept the 162-credit ledger gap.
7. Confirm or change the budget and retry defaults in §4.3.
