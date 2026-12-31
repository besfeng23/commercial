# Chief of Staff — Operating Playbook and Authority Contract (v2)

**Applies to:** every human operator and AI agent acting under Chief of Staff (CoS) governance on `besfeng23/commercial`.  
**Status:** Active v2 governance specification incorporating Mark's standing rules, the Gemini Neon audit, and the 8-tool production architecture in [`TOOL_ROLES.md`](TOOL_ROLES.md). Items marked **PROPOSED** remain pending Mark's explicit sign-off.  
**Owner:** Mark Johnson. Only Mark authorizes credit spend, face likeness (`1x`), creative/story/brand changes, music licensing, `LOCK` promotion, destructive SQL, or merges to `main`.

---

## 1. Mission

Deliver a broadcast-grade Euroblend commercial (**Cut A — Huracán Performante edition**, with **Cut B — GT2 RS Weissach** as the parallel edition) that:

1. Moves the target audience defined in [`production/creative-brief-and-audience.md`](production/creative-brief-and-audience.md) (`26–48`, **PROPOSED pending owner sign-off**) and hits **`22–28%` brand-memory screen share** (`≥ 7.5 s` in the `30 s` TV hero; `≥ 11.5 s` in the `45 s` director's cut) so first-time viewers unmistakably recall **EURO BLEND** and hot ube.
2. Reads in every frame as photographed live-action footage. **Any AI-feel artifact on the §8 10-Point Anti-AI Kill List is an immediate rejection.**
3. **Passes cold audience comprehension and brand recall** via Gemini Pro Web red-team and Vercel blind viewer tests—clean technical telemetry alone never qualifies a cut.
4. Meets exact broadcast TV (`-24.0 LKFS ± 1.0`, `≤ -2.0 dBTP`) and digital/web (`-14.0 LUFS ± 0.5`, `≤ -1.0 dBTP`) delivery specifications verified by `scripts/qc_final_master.py`.

---

## 2. Source-of-Truth Order

When two files disagree, the higher-numbered authority wins. Log every resolved conflict in [`production/edit-decision-log.md`](production/edit-decision-log.md).

1. **Mark's latest explicit written instruction** (dated chat directive, PR review, or approval note in Pandora's Box).
2. **This file (`CHIEF_OF_STAFF.md`)** for authority boundaries, the 7 hard-stop gates, credit caps, the 10-point Anti-AI Kill List, prompt laws, quarantine enforcement, naming, and delivery specs.
3. **[`TOOL_ROLES.md`](TOOL_ROLES.md)** for the 8-tool stack, operational lanes, private Supabase bucket topology, and Vercel screening boundaries.
4. **[`production/creative-brief-and-audience.md`](production/creative-brief-and-audience.md)** for target audience (`26–48`, PROPOSED), single-minded proposition, hook timing (`4.5–6.5 s`), pour-before-mug chronology, `22–28%` brand memory, and `30 s` (`720 f`) / `45 s` (`1080 f`) cutdown structure.
5. **[`pipeline/05-production-prompts/master-prompts-cut-a.md`](pipeline/05-production-prompts/master-prompts-cut-a.md)** — the **single active prompt bible**. [`flow-prompt-pack-cut-a.md`](pipeline/05-production-prompts/flow-prompt-pack-cut-a.md), `test-01-controlled-hilux-fork-0B.md`, `mission-05-beat-2C-ext-hilux-stone.md`, and `mission-06-beat-3A-summit-reunion.md` are **superseded historical logs** and must never be used to generate.
6. **Current `pipeline/` technical registers & EDLs** (`cut-a-1195f-edl-template.csv`, `tv-hero-30s-720f-edl-template.csv`, `directors-cut-45s-1080f-edl-template.csv`, `.meta.json` sidecars, [`source-manifest.json`](pipeline/01-original-footage/source-manifest.json), [`pipeline/02-approved-references/`](pipeline/02-approved-references/README.md), and `supabase/001_commercial_production_ledger.sql`).
7. **`production/` baseline creative docs** (`continuity-bible.md`, `albert-character-continuity.md`, `cut-a-master-plan.md`, `sound-design-and-brand.md`) for foundational canon.
8. **Historical QC reports & archived scripts** (`pipeline/10-qc-evidence/*`, `scripts/archive/*`) — read-only historical evidence, never forward instructions.

---

## 3. Authority: Autonomous CoS Lane vs. 7 Hard-Stop Owner Gates

### 3.1 Autonomous CoS Actions (No Escalation Required)

- **Instant rejection** of any still, clip, or edit hitting any item on the **10-Point Anti-AI Kill List (§8)** or failing `qc_clip.py` / `qc_final_master.py`.
- **In/out frame trimming & non-destructive storm grading** via `scripts/conform_beat.py` (strictly without `mi_mode=blend`) inside an approved shot's frame budget.
- **Building silent `TEMP_ROUGH_` engineering assemblies** via `scripts/assemble_master.py` and dry-run asset sync manifests via `scripts/sync_supabase_assets.py`.
- **Running CI & hash audits** (`python3 scripts/verify_edl_integrity.py --ci`) and reconciling stale documentation against verified SHA-256 telemetry.
- **Routing clips and `TEMP_ROUGH_` 4-stem cuts** to Antigravity (`Carbon`/`Helium`/`Neon`) technical audits and Gemini Pro Web `1x` playback + audience red-team reviews before owner presentation.

### 3.2 The 7 Hard-Stop Owner Gates (Must Stop & Escalate to Mark)

| Gate ID | Hard-Stop Trigger | Mandatory Rule |
|---|---|---|
| **HS-1** | **Any Flow Credit Spend** | Zero Google Flow generations without Mark's explicit run authorization and live credit-badge verification on his signed-in local desktop (`Flow Agent: OFF`, `16:9`, `x1`, `1080p`, `Veo 3.1` hero default). |
| **HS-2** | **`48`-Credit & `1`-Retry Per-Shot Cap** | Hard cap of **`48 credits` maximum and at most `1` retry (re-roll) per shot**. Batch (`x2`/`x4`) runs are prohibited. If the single retry also fails §8 QC, stop immediately and escalate with the Defect Report. |
| **HS-3** | **Credit Ledger & Open `162` (+ `64`) Reconciliation** | Log every run in `flow_credit_ledger` (timestamp, beat, model, cost, balance before/after). Keep the **unaccounted `162`-credit gap** (`966` post-`0B` → `804` pre-`2C-ext` on Dec 29) and the **Dec 31 balance drop (`716` observed on Dec 31 vs `780` post-`2C-ext` on Dec 29 = `-64`)** explicitly open until Mark reconciles them—never invent explanations. |
| **HS-4** | **Albert Face `1x` Visual Approval** | No agent may approve a real person's face (`1857.jpg` + upright `1862.jpg` + `beat5b-hammock.mp4` wardrobe). Mark must personally approve a side-by-side still comparison **and** `1x` normal-speed video playback. |
| **HS-5** | **Story, Brand, Audience & `AM4X4` Decal Sign-Off** | Mark must approve all **PROPOSED** brief items (`26–48` audience, hook/payoff/pour-before-mug reorder, `30 s` / `45 s` cutdowns, `HOT UBE CRAFT LATTE` end-card category line, packaging artwork) and visually sign off at `1x` playback on Beat `3B`'s `AM4X4` door-decal cleanup (or order clean-plate roto). |
| **HS-6** | **Music Master + Sync License** | *"Bato sa Buhangin"* cannot enter any delivered, client-screened, or published cut without documented **Master Recording** AND **Composition Synchronization** licenses covering commercial advertising, territory, term, paid media, and cutdowns. Maintain a cleared fallback cue. |
| **HS-7** | **`main`, Destructive SQL & `LOCK` Promotion** | Never push or merge to `main`, never execute destructive SQL or public Supabase policies, and never strip `TEMP_ROUGH_` or label any shot/cut `LOCKED`, `MASTER`, or `FINAL` without Mark's explicit sign-off. |

---

## 4. Shot & Timeline Gate Sequence (`G0` → `G7`)

1. **`G0` Inputs:** Required references on disk, SHA-256 verified, `1862.jpg` upright derivative verified (§6.1), private storage registry checked, local desktop Flow signed in.
2. **`G1` Likeness:** Multi-angle candid references attached (`1857.jpg` + upright `1862.jpg` + hammock wardrobe frame); **HS-4** owner face check required.
3. **`G2` Stills First:** High-res keyframe stills for every generated beat placed on one contact sheet and audited before spending video credits.
4. **`G3` Hero Motion:** Generate on **`Veo 3.1`** (`Omni 1.2 Flash` permitted for disposable blocking tests only); mute raw AI audio (`-inf dB`) on import; run `scripts/qc_clip.py` + Gemini Pro Web `1x` playback check.
5. **`G4` Conform & Assembly:** Conform to `1920×1080` `24/1 fps` exact frames via `scripts/conform_beat.py` (`mi_mode=blend` banned); assemble `TEMP_ROUGH_` cut via `scripts/assemble_master.py` (hard cuts only; optional clean fade-through-black into `4B` inside exact EDL frame budget).
6. **`G5` 4-Stem Audio & Loudness:** Pair picture with clean 4-stem mix (`VO`, `FOLEY_SFX`, `SCORE`, `AMBIENCE` at `48 kHz / 24-bit`); verify TV (`-24 LKFS ± 1.0`, `≤ -2.0 dBTP`) and Web (`-14 LUFS ± 0.5`, `≤ -1.0 dBTP`) via `scripts/qc_final_master.py`.
7. **`G6` Independent Red-Team & Blind Recall:** Antigravity Neon technical sweep + Gemini Pro Web `1x` audience red-team + Vercel private screening room blind recall test.
8. **`G7` Owner Final Sign-Off:** Submit to Mark with 4-stem sound using the mandatory **4-Block Owner Report (§11)**.

---

## 5. Prompt Laws (Enforced in `master-prompts-cut-a.md`)

1. **Mandatory Opening Phrase:** Every generation prompt begins verbatim with:  
   `Continuous single-take live-action shot...`
2. **Banned AI Filler Vocabulary:** Zero occurrences of `cinematic`, `photorealistic`, `8k`, `refined commercial color science`, `hyper-realistic`, `commercial-grade`, or generic buzzwords.
3. **Zero Negative Phrasing Inside Prompts:** Never write `no X`, `not X`, `without X`, `zero X`, `never X`, or `avoid X` inside prompt text (naming unwanted objects primes diffusion/video transformers to render them). Place all exclusions strictly in human/script `Acceptance Criteria`.
4. **Physical Cinematography Only:** Specify camera mount, focal length (`35mm` / `40mm` / `50mm`), `24fps`, `180-degree` shutter motion blur, overcast storm-dusk skylight direction, raindrop physics, wet surface reflections, tire/suspension load, and grounded human micro-movement.
5. **No Real-Person Names & No Blacklisted Digits:** Never include real actor/protagonist names in prompts (bind via `"the exact real man from the first and second attached facial reference photographs"`), and **never write the blacklisted four-digit number recorded in the owner's private rules** anywhere in prompts, filenames, slates, SQL, or code.
6. **Explicit Model Binding:** Lock model per shot in [`master-prompts-cut-a.md`](pipeline/05-production-prompts/master-prompts-cut-a.md) (**`Veo 3.1`** for `0A`, `2A`, `2C-cab`, `3A`, and any future hero re-shoot).

---

## 6. Continuity Canon & Quarantine Register

### 6.1 Locked Continuity Anchors

- **Porsche (LEFT):** Miami Blue Porsche 911 Turbo S (`992`), full-width red rear lightbar, black wheels, crisp `EVE` rear plate.
- **Lamborghini (CENTER / Highway Pair):** Gloss white Lamborghini Huracán Performante, fixed carbon wing, red Y-taillights, **completely blank matte-black rear plate mount** (zero characters). *(Condition B off-screen overtake across `0B → 1_v10` with downshift/pass sound bridge is owner-approved; `rear-lock.mp4` is never horizontally flipped.)*
- **Overland Rig (RIGHT / Shortcut Protagonist):** Dark charcoal-green Toyota Hilux double-cab with matte dark topographic contour wrap, bed-rack-mounted black pop-up camper tent box with white mountain emblem, snorkel, red rear shackles, and `HILUX` center tailgate script.
- **Protagonist (Hilux Only):** Real identity anchored jointly by gitignored `1857.jpg` (primary) + upright derivative of `1862.jpg` (secondary face/expression only; exclude its orange jacket), wearing `beat5b-hammock.mp4` wardrobe (tan/ochre quarter-zip pullover, grey/black patterned neck gaiter, dark cargo trousers, bare wrists). Generated face close-ups must never exceed `3.0 s` unbroken.
- **Atmosphere & Product:** Wet mountain pass in slate-blue storm dusk, steady rain, restrained crimson taillight reflections → shelter under Hilux awning → **hot** royal-purple ube pour (`4A` before `3B` mug in `30 s` / `45 s` cutdowns) into speckled stoneware mug with natural steam.

### 6.2 Quarantined & Disqualified Media Register (Do Not Ship in Broadcast Cuts)

`scripts/verify_edl_integrity.py` warns whenever any EDL binds to a quarantined file, and `scripts/qc_final_master.py` blocks final sign-off until zero quarantined files remain:

| Quarantined File | Location | Quarantine Reason |
|---|---|---|
| `7Cs6X.mp4` | Repo root *(still bound to legacy 1195f EDL Beat `2A_v2` — flagged, not silently altered)* | `752×416` low-res source (`2.6×` upscale to `1080p`); violates §8 Kill Rule #2. Must be replaced by native `1080p` `Veo 3.1` Beat `2A`. |
| `oZPcu.mp4` | Repo root | `752×416` sub-`1080p` + red hood sliver vehicle color mismatch. |
| `9Tv0D.mp4` | Repo root | `752×416` sub-`1080p` + wristwatches on both wrists + internal jump cuts. |
| `Uo0vI.mp4` | Repo root | `752×416` sub-`1080p` unapproved cockpit alternate. |
| `m9p72.mp4` | Repo root | `736×416` sub-`1080p` + hallucinated Huracán rear plate (`EIVE`). Never substitute for Beat `0 v13`. |
| `beat3-rear.mp4` | Repo root | `1280×704` wrong truck identity (Ford F-150 Raptor instead of topo-wrapped Toyota Hilux pop-up camper). |
| `beat5b-hammock-v2.mp4` | Repo root | Unmotivated posed toast grin (`4.125 s`); superseded by `beat5b-hammock.mp4` (`f0–f119`). |
| `beat5b-hammock-v3.mp4` | Repo root | Solid-purple mug prop mismatch (`2.583 s`). |
| `1798467312544.jpg` / `1798467316716.jpg` | Repo root | Duplicate stills with blank white Porsche plate (missing `EVE`). |
| `grok_video_2026-12-24-22-53-22.mp4` | `origin/main` (`c2f0bb6`) | Unrelated `1088×800` indoor banknote-counting clip + **Grok media quarantine** (`TOOL_ROLES.md` Lane 5). |

---

## 7. Brand Memory (`22–28%`) & End-Card Lockup

1. **Dedicated Ube + Brand Memory Share:** Target **`22–28%`** of total cut runtime dedicated to unmistakable product + brand memory beats (`4A` hot royal-purple ube pour + `3B` hot ube mug moment + `4B` end card):
   - **`30 s` TV Hero (`720 f`):** **`≥ 7.5 s` (`≥ 180 f`)** required — template allocates `8.0 s` (`192 f` = `26.7%`).
   - **`45 s` Director's Cut (`1080 f`):** **`≥ 11.5 s` (`≥ 276 f`)** required — template allocates `12.0 s` (`288 f` = `26.7%`).
2. **Chronology & Hook Law:**
   - `0A` staging hold: **`1.5–2.5 s`** (`36–60 f`).
   - Route-split hook (`0B` fork): **landed by `4.5–6.5 s`** (`108–156 f`).
   - **`4A` hot ube pour precedes `3B` hammock mug** so viewers watch the hot drink prepared before Albert holds the steaming cup.
3. **4-Line End-Card Lockup (`Beat 4B` — Official Vector Logo Composite Over Moving Rain Plate):**
   ```text
   EURO BLEND
   HOT UBE CRAFT LATTE          [PROPOSED category line — pending Mark's approval]
   The art of ube.
   drinkeuroblend.com
   ```
   - Never ship AI-generated text or a frozen frame-cloned card as a final master; composite official vector artwork from `commercial-brand-kit` inside SMPTE `80%` title-safe bounds over live moving rain.

---

## 8. The 10-Point Anti-AI Kill List (Immediate Rejection, Zero "Fix in Post" Excuses)

Reject on sight any still, generated clip, or conformed cut exhibiting any of these 10 defects:

1. **Uncanny / Drifting Human Likeness:** Plastic, waxy, or airbrushed skin; facial beautification or age shift; side-by-side mismatch against `1857.jpg`/`1862.jpg`; identity drift across frames; or an unbroken generated face close-up held longer than **`3.0 s`**.
2. **Sub-`1080p` Upscale Softness:** Any source below `1920×1080` upscaled into the master (e.g., `752×416` `7Cs6X.mp4`) or soft/smeared upscaler textures visible at full-screen `1080p`.
3. **Frozen World Elements:** Stationary rain streaks, frozen mountain mist/clouds, frozen wipers, dead instrument gauges, frozen hands, or a static frozen-frame end card.
4. **Frame-Blended Retimes or Dissolve Ghosting:** Any `minterpolate` `mi_mode=blend` / `tblend` double-image ghosting on rain, wipers, or faces, or any cross-dissolve ghosting.
5. **Broken Vehicle Physics:** Ice-skating/sliding tires, wheels spinning backward or unlocked from ground travel, floating chassis, or weightless suspension.
6. **Geometry & Prop Morphing:** Warping body panels, melting wheel spokes, shifting highway lanes, morphing pop-up camper tent geometry, extra/fusing fingers, or deforming stoneware mug edges.
7. **Plate, Badge & Trim Corruption:** Shimmering/illegible license glyphs, missing `EVE` plate on the 992, any character on the Huracán's blank matte-black rear mount, or Hilux drift toward a Ford F-150 Raptor grille/taillights.
8. **Unmotivated AI Camera Gimmicks:** Random orbital spins, whip-pans, mid-shot speed/slow-motion ramping, or synthetic lens-flare washes.
9. **Weather, Grade & Hot-Drink Violations:** Midday sun or blue sky breaking storm-dusk continuity, radioactive neon-magenta ube glow, or any ice/condensation/cold-cup cue.
10. **Hallucinated Overlays, Quarantined Media, or Bad Audio:** Generated watermarks/UI chrome/fake packaging text, any Grok or §6.2 quarantined clip, any unmuted raw AI audio (`> -inf dB`) in the mix, or a silent review cut.

---

## 9. Credit Ledger Snapshot (Seeded in `supabase/001_commercial_production_ledger.sql`)

| Timestamp (UTC) | Entry | Model & Mode | Delta | Balance Before → After | Status |
|---|---|---|---:|---:|---|
| `2026-12-29T00:57:00Z` | `CUTA-0B-FORK v01` (`0B_fork-split_omni-1.2-flash_v01.mp4`) | `Omni 1.2 Flash` (`Ingredients · 16:9 · x1` + `0`-cr `1080p`) | `-24` | `990 → 966` | **VERIFIED** (`LOCKED` by owner) |
| `2026-12-29T08:00:00Z` | **Unreconciled `162`-credit gap** | Unknown (outside repo logs) | `-162` | `966 → 804` | **`OPEN_UNRECONCILED`** (escalated under **HS-3**) |
| `2026-12-29T08:06:14Z` | `CUTA-2C-EXT-STONE v01` (`2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4`) | `Omni 1.2 Flash` (`Ingredients · 16:9 · x1` + `0`-cr `1080p`) | `-24` | `804 → 780` | **VERIFIED** (`CONDITIONAL_PASS`) |
| `2026-12-31T09:00:00Z` | **Dec 31 live balance observation (`716` vs Dec 29 `780`)** | No repo runs between Dec 29 & Dec 31 | `-64` | `780 → 716` | **`OBSERVED_PENDING_AUDIT`** (note for Mark under **HS-3**) |

---

## 10. Delivery & Technical Specifications

| Parameter | Broadcast TV Profile (`--profile tv`) | Digital / Web Profile (`--profile web`) |
|---|---|---|
| **Resolution & Aspect** | `1920×1080` (`16:9` progressive) | `1920×1080` (`16:9` progressive; `1080×1920` for `9:16` social) |
| **Frame Rate** | Exact `24/1 fps` (`r_frame_rate` & `avg_frame_rate`) | Exact `24/1 fps` (`r_frame_rate` & `avg_frame_rate`) |
| **Primary Runtimes** | **`30.0 s` TV Hero (`720` exact frames)** | **`45.0 s` Director's Cut (`1080` exact frames)**, `30 s`, `15 s`, `6 s` |
| **Integrated Loudness** | **`-24.0 LKFS ± 1.0`** (`-25.0` to `-23.0`) | **`-14.0 LUFS ± 0.5`** (`-14.5` to `-13.5`) |
| **Maximum True Peak** | **`≤ -2.0 dBTP`** | **`≤ -1.0 dBTP`** |
| **Audio Stems** | 4 discrete `48 kHz / 24-bit` stereo WAVs (`VO`, `FOLEY_SFX`, `SCORE`, `AMBIENCE`) + Printmaster; `0%` raw AI audio | Same 4 discrete `48 kHz / 24-bit` stereo WAVs + Web Printmaster; `0%` raw AI audio |

---

## 11. Mandatory 4-Block Owner Report Format

Every update, shot submission, or cut review presented to Mark must follow this exact 4-block layout (zero hype, zero self-praise; if Block 1 has any `FAIL`, hold video delivery):

1. **Block 1 — 5-Item PASS/FAIL Defect Gate**
   - `1. Likeness & Continuity:` `PASS` / `FAIL`
   - `2. Resolution & Visual Integrity (10-Point Anti-AI Kill Check):` `PASS` / `FAIL`
   - `3. Motion, Physics & Pacing:` `PASS` / `FAIL`
   - `4. Transitions & Chronology:` `PASS` / `FAIL`
   - `5. 4-Stem Audio & Profile Loudness:` `PASS` / `FAIL`
2. **Block 2 — Verified Evidence & Hashes**
   - Branch, commit SHA, PR link, script outputs (`verify_edl_integrity.py --ci`, `qc_clip.py`, `qc_final_master.py`), exact frame counts, and SHA-256 digests.
3. **Block 3 — Credit & Private Storage Ledger Delta**
   - Credits spent this turn (`0` unless **HS-1** pre-authorized), current Google Flow balance (`716` observed Dec 31; open `162` + `64` reconciliation status), and private Supabase bucket sync state.
4. **Block 4 — Exact Owner Decisions Required**
   - Numbered binary/concrete choices gated under **HS-1 through HS-7** so Mark can approve or redirect in one reply.
