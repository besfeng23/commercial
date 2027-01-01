# Chief of Staff — Operating Playbook and Authority Contract (v2)

**Applies to:** every human operator and AI agent acting under Chief of Staff (CoS) governance on `besfeng23/commercial`.  
**Status:** Active v2 governance specification incorporating Mark's standing rules, the Gemini PR #3 audit fixes, and the 8-tool production architecture in [`TOOL_ROLES.md`](TOOL_ROLES.md). Items marked **PROPOSED** remain pending Mark's explicit sign-off.  
**Owner:** Mark Johnson. Only Mark authorizes credit spend, face likeness (`1x`), legacy sub-`1080p` upscale inclusion (`1x`), creative/story/brand changes, music licensing, `LOCK` promotion, destructive SQL, or merges to `main`.

---

## 1. Mission

Deliver a broadcast-grade Euroblend commercial (**Cut A — Huracán Performante edition**, with **Cut B — GT2 RS Weissach** as the parallel edition) that:

1. Moves the target audience defined in [`production/creative-brief-and-audience.md`](production/creative-brief-and-audience.md) (`26–48`, **PROPOSED pending owner sign-off**) and hits **`22–28%` brand-memory screen share** (`≥ 7.5 s` in the `30 s` TV hero; `≥ 11.5 s` in the `45 s` director's cut) so first-time viewers unmistakably recall **EURO BLEND** and feel warmth/craving for a hot cup of ube.
2. Reads in every frame as photographed live-action footage bound by a **unified `10-bit` Rec.709 (`BT.709`) color grade and one subtle post-production `35mm` film-grain pass**. **Any AI-feel artifact on the §8 10-Point Anti-AI Kill List is an immediate rejection.**
3. **Passes cold audience comprehension, brand recall, and warmth/craving** via Gemini Pro Web `1x` red-team and the 5-person Vercel blind viewer gate (§7.4)—clean technical telemetry alone never qualifies a cut.
4. Meets exact broadcast TV (`-24.0 LKFS ± 1.0`, `≤ -2.0 dBTP`), EBU R128 (`-23.0 LUFS ± 0.5`, `≤ -1.0 dBTP`), and digital/web (`-14.0 LUFS ± 0.5`, `≤ -1.0 dBTP`) delivery specifications verified by [`scripts/qc_final_master.py`](scripts/qc_final_master.py).

---

## 2. Source-of-Truth Order

When two files disagree, the higher-numbered authority wins. Log every resolved conflict in [`production/edit-decision-log.md`](production/edit-decision-log.md).

1. **Mark's latest explicit written instruction** (dated chat directive, PR review, Pandora's Box durable approval record, or `OWNER_MARK` verdict row in Supabase `qc_reviews`).
2. **This file (`CHIEF_OF_STAFF.md`)** for authority boundaries, the 7 hard-stop gates, credit caps, the 10-point Anti-AI Kill List, resolution floor & legacy `1x` exception rules, prompt laws, quarantine enforcement, stem naming, delivery specs, and the 4-block owner report.
3. **[`TOOL_ROLES.md`](TOOL_ROLES.md)** for the 8-tool stack, Antigravity `Carbon` / `Helium` / `Neon` sub-lanes, Pandora HTTP `429` & `real_life` memory rules, active Supabase private vault vs. Google Drive cold-backup mirror, and Vercel screening features.
4. **[`production/creative-brief-and-audience.md`](production/creative-brief-and-audience.md)** for target audience (`26–48`, PROPOSED), single-minded proposition, hook timing (`4.5–6.5 s`), concrete summit payoff, `4A` pour-before-`3B` mug chronology, `4A` packshot cue, `22–28%` brand memory, 4 blind-test thresholds, and `30 s` (`720 f`) / `45 s` (`1080 f`) cutdown structure.
5. **[`pipeline/05-production-prompts/master-prompts-cut-a.md`](pipeline/05-production-prompts/master-prompts-cut-a.md)** — the **single active prompt bible**. [`flow-prompt-pack-cut-a.md`](pipeline/05-production-prompts/flow-prompt-pack-cut-a.md), [`test-01-controlled-hilux-fork-0B.md`](pipeline/05-production-prompts/test-01-controlled-hilux-fork-0B.md), [`mission-05-beat-2C-ext-hilux-stone.md`](pipeline/05-production-prompts/mission-05-beat-2C-ext-hilux-stone.md), and [`mission-06-beat-3A-summit-reunion.md`](pipeline/05-production-prompts/mission-06-beat-3A-summit-reunion.md) are **superseded historical logs** and must never be pasted into Google Flow.
6. **Current `pipeline/` technical registers, active EDLs, sound-spotting sheets & vault manifests** ([`tv-hero-30s-720f-edl-template.csv`](pipeline/07-timeline-assets/tv-hero-30s-720f-edl-template.csv), [`directors-cut-45s-1080f-edl-template.csv`](pipeline/07-timeline-assets/directors-cut-45s-1080f-edl-template.csv), [`tv-hero-30s-720f-sound-spotting.csv`](pipeline/08-audio/tv-hero-30s-720f-sound-spotting.csv), [`directors-cut-45s-1080f-sound-spotting.csv`](pipeline/08-audio/directors-cut-45s-1080f-sound-spotting.csv), `.meta.json` sidecars, [`source-manifest.json`](pipeline/01-original-footage/source-manifest.json), [`vault-manifest.json`](pipeline/01-original-footage/vault-manifest.json), [`ASSET_LOCATIONS.md`](pipeline/ASSET_LOCATIONS.md), [`missing-references-and-shot-gates.md`](pipeline/02-approved-references/missing-references-and-shot-gates.md), [`pipeline/02-approved-references/README.md`](pipeline/02-approved-references/README.md), and [`supabase/001_commercial_production_ledger.sql`](supabase/001_commercial_production_ledger.sql)).
7. **`production/` baseline creative docs** ([`continuity-bible.md`](production/continuity-bible.md), [`albert-character-continuity.md`](production/albert-character-continuity.md), [`cut-a-master-plan.md`](production/cut-a-master-plan.md), [`shot-production-matrix.md`](production/shot-production-matrix.md), [`approved-frames.md`](production/approved-frames.md), [`asset-manifest.md`](production/asset-manifest.md), [`sound-design-and-brand.md`](production/sound-design-and-brand.md)) for foundational canon.
8. **Historical QC reports, archived workprints & archived scripts** (`pipeline/10-qc-evidence/*`, [`pipeline/07-timeline-assets/archive/legacy-cut-a-1195f-workprint.csv`](pipeline/07-timeline-assets/archive/legacy-cut-a-1195f-workprint.csv), [`pipeline/08-audio/cut-a-sound-spotting-and-mix-cue-sheet.csv`](pipeline/08-audio/cut-a-sound-spotting-and-mix-cue-sheet.csv), `scripts/archive/*`) — read-only historical evidence, never forward instructions.

---

## 3. Authority: Autonomous CoS Lane vs. 7 Hard-Stop Owner Gates

### 3.1 Autonomous CoS Actions (No Escalation Required)

- **Instant rejection** of any still, clip, or edit hitting any item on the **10-Point Anti-AI Kill List (§8)** or failing `qc_clip.py` / `qc_final_master.py`.
- **In/out frame trimming, `16:9` aspect-safe center-cropping & non-destructive `BT.709` storm grading** via `scripts/conform_beat.py` (strictly without `mi_mode=blend` or `tpad=stop_mode=clone`) inside an approved shot's frame budget.
- **Building `TEMP_ROUGH_` engineering assemblies** (`10-bit` ProRes 422 HQ `.mov` or `H.264` `.mp4` with optional unified `35mm` post grain) via `scripts/assemble_master.py` and dry-run asset sync plans via `scripts/sync_supabase_assets.py`.
- **Running CI & independent hash audits** (`python3 scripts/verify_edl_integrity.py --ci`) and reconciling stale documentation against verified SHA-256 telemetry.
- **Routing clips and `TEMP_ROUGH_` 4-stem cuts** to Antigravity (`Carbon` / `Helium` / `Neon`) technical audits and Gemini Pro Web `1x` playback + audience red-team reviews before owner presentation.

### 3.2 The 7 Hard-Stop Owner Gates (Must Stop & Escalate to Mark)

| Gate ID | Hard-Stop Trigger | Mandatory Rule |
|---|---|---|
| **HS-1** | **Any Flow Credit Spend** | Zero Google Flow generations unless **(a)** exact attached **reference thumbnails** (`≤ 3` attachments) are shown to Mark before spend, **(b)** the run is routed through an approved **Pandora's Box durable approval plan**, and **(c)** the live credit badge is verified on Mark's signed-in local desktop (`Flow Agent: OFF`, `16:9`, `x1`, `1080p`, `Veo 3.1` hero default). |
| **HS-2** | **`48`-Credit & `1`-Retry Per-Shot Cap** | Hard cap of **`48 credits` maximum and at most `1` retry (re-roll) per shot**. Batch (`x2`/`x4`) runs are prohibited. If the single retry also fails §8 QC, stop immediately and escalate with the Defect Report. |
| **HS-3** | **Credit Ledger & Pre-Spend Reconciliation Block** | Log every run in `flow_credit_ledger` (timestamp, beat, model, cost, balance before/after). **HARD-BLOCK the next Google Flow credit spend** until both the **unaccounted `162`-credit gap** (`966` post-`0B` → `804` pre-`2C-ext` on Dec 29) and the **Dec 31 observed balance of `716`** (`16:50` Manila / `08:50 UTC` vs `780` on Dec 29 — recorded strictly as an observed balance with open cause, never invented as a known spend) are reconciled or explicitly waived by Mark in Pandora's Box. |
| **HS-4** | **Albert Face `1x` Visual Approval** | No agent may approve a real person's face (`1857.jpg` + `1862_upright.jpg` + `beat5b-hammock.mp4` wardrobe). Mark must personally approve a side-by-side still comparison **and** `1x` normal-speed video playback. Every generated face shot is mechanically capped at **`≤ 60 frames` (`2.50 s`)** unbroken in the EDL (`2C-cab-A` + `2C-cab-B` cutaway). |
| **HS-5** | **Story, Brand, Legacy Sub-`1080p` & `AM4X4` Decal Sign-Off** | Mark must approve all **PROPOSED** brief items (`26–48` audience, hook/summit payoff/pour-before-mug reorder, `30 s` / `45 s` cutdowns, `HOT UBE CRAFT LATTE` end-card category line, Beat `4A` packshot artwork), grant **`1x` full-screen approval for every upscaled legacy sub-`1080p` Category B source** (`huracan-cockpit.mp4`, `beat5b-hammock.mp4`, `beat4-pour (2).mp4` at `720p`, plus the narrow single-clip `1280×704` `16:9`-cropped exception `rear-lock.mp4`), and sign off at `1x` playback on Beat `3B`'s `AM4X4` door-decal cleanup (or order planar-tracked clean-plate roto). |
| **HS-6** | **Music Master + Sync License** | *"Bato sa Buhangin"* cannot enter any delivered, client-screened, or published cut without documented **Master Recording** AND **Composition Synchronization** licenses covering commercial advertising, territory, term, paid media, and cutdowns. Maintain a cleared fallback cue. |
| **HS-7** | **`main`, Destructive SQL & `LOCK` Promotion** | Require an approved **Pandora's Box durable plan** and Mark's explicit sign-off before pushing or merging to `main`, executing any destructive SQL or public Supabase policy, stripping `TEMP_ROUGH_`, or promoting any shot/cut to `LOCKED`, `MASTER`, or `FINAL`. |

---

## 4. Shot & Timeline Gate Sequence (`G0` → `G7`)

1. **`G0` Inputs:** Required references on disk, SHA-256 verified against [`vault-manifest.json`](pipeline/01-original-footage/vault-manifest.json), `1862_upright.jpg` orientation verified (§6.1), private Supabase vault registry checked, local desktop Flow signed in, and **HS-3** credit reconciliation cleared.
2. **`G1` Likeness:** Multi-angle candid references attached (`1857.jpg` + `1862_upright.jpg` + keyframe locking `beat5b-hammock.mp4` wardrobe, `≤ 3` Flow ingredients); **HS-4** owner face check required.
3. **`G2` Stills First:** High-res keyframe stills for every generated beat placed on one contact sheet with reference thumbnails and audited via Pandora durable plan (**HS-1**) before spending video credits.
4. **`G3` Hero Motion:** Generate on **`Veo 3.1`** (`Omni 1.2 Flash` restricted to disposable blocking tests only); mute raw AI audio (`-an` / `-inf dB`) on import; run `scripts/qc_clip.py` + Gemini Pro Web `1x` playback check.
5. **`G4` Conform & Assembly:** Conform to `1920×1080` `24/1 fps` `BT.709` exact frames via `scripts/conform_beat.py` (`16:9` center-crop before Lanczos scale; `mi_mode=blend` and `tpad=stop_mode=clone` banned); assemble `TEMP_ROUGH_` cut honoring exact EDL `source_frame_in..source_frame_out` offsets and unified post-production `35mm` grain via `scripts/assemble_master.py`.
6. **`G5` 4-Stem Audio & Loudness:** Pair picture with the 4 canonical `48 kHz / 24-bit` stems (`STEM_01_ENGINES_SFX`, `STEM_02_FOLEY_AMBIENCE`, `STEM_03_MUSIC`, `STEM_04_FULL_MIX`); verify TV (`-24.0 LKFS ± 1.0`, `≤ -2.0 dBTP`), EBU (`-23.0 LUFS ± 0.5`, `≤ -1.0 dBTP`), and Web (`-14.0 LUFS ± 0.5`, `≤ -1.0 dBTP`), frozen/black frames, codecs, and SMPTE `80%/90%` + `360 px` proofs via `scripts/qc_final_master.py`.
7. **`G6` Independent Red-Team & Blind Recall:** Antigravity `Carbon`/`Neon` technical sweep + Gemini Pro Web `1x` audience red-team + 5-person Vercel private screening room blind audience test (§7.4).
8. **`G7` Owner Final Sign-Off:** Submit to Mark with 4-stem sound and Pandora durable plan (**HS-7**) using the mandatory **4-Block Owner Report (§11)**.

---

## 5. Prompt Laws (Enforced Programmatically in `master-prompts-cut-a.md`)

1. **Mandatory Opening Phrase:** Every generation prompt begins verbatim with:  
   `Continuous single-take live-action shot...`
2. **Banned AI Filler Vocabulary:** Zero occurrences of `cinematic`, `photorealistic`, `8k`, `refined commercial color science`, `hyper-realistic`, `commercial-grade`, or generic buzzwords.
3. **Zero Negative Phrasing Inside Prompts:** Never write `no X`, `not X`, `without X`, `zero X`, `never X`, or `avoid X` inside prompt text (naming unwanted objects primes video transformers to render them). Place all exclusions strictly in human/script `Acceptance Criteria`.
4. **Ban Anatomical Digit-Count Traps & In-Model Film Grain:** Never write `"5-finger hands"`, `"five-finger hands"`, or digit counts on hands (which trigger mutated-finger artifacts), and never prompt `"film grain"` or `"35mm film grain"` inside Veo/Flow (leave grain strictly to one unified post-production `35mm` pass in `assemble_master.py --grain`).
5. **Physical Cinematography & `≤ 3` Attachments Only:** Keep Flow ingredient attachments to **`3` or fewer** per run. Specify physical camera mount, focal length (`35mm` / `40mm` / `50mm`), `24fps`, `180-degree` shutter blur, overcast storm-dusk skylight direction, raindrop physics, wet surface reflections, tire/suspension load, and grounded human micro-movement—avoiding multi-gauge dashboard overload in single cockpit shots.
6. **No Real-Person Names & No Blacklisted Digits:** Never include real actor/protagonist names in prompts (bind via `"the exact real man from the first and second attached facial reference photographs"`), and **never write the blacklisted four-digit number recorded in the owner's private rules** anywhere in prompts, filenames, slates, SQL, or code.
7. **Explicit Model Binding:** Lock model per shot in [`master-prompts-cut-a.md`](pipeline/05-production-prompts/master-prompts-cut-a.md) (**`Veo 3.1`** for `0A`, `2A`, `2C-cab-A`, `2C-cab-B`, `3A`, and any future hero re-shoot).

---

## 6. Continuity Canon & Quarantine Register

### 6.1 Locked Continuity Anchors

- **Porsche (LEFT):** Miami Blue Porsche 911 Turbo S (`992`), full-width red rear lightbar, black wheels, crisp `EVE` rear plate.
- **Lamborghini (CENTER / Highway Pair):** Gloss white Lamborghini Huracán Performante, fixed carbon wing, red Y-taillights, **completely blank matte-black rear plate mount** (zero characters). *(Condition B off-screen overtake across `0B → 1_v10` with downshift/pass sound bridge is owner-approved; `rear-lock.mp4` is never horizontally flipped.)*
- **Overland Rig (RIGHT / Shortcut Protagonist):** Dark charcoal-green Toyota Hilux double-cab with matte dark topographic contour wrap, bed-rack-mounted black pop-up camper tent box with white mountain emblem, side canvas awning, snorkel, red rear shackles, and `HILUX` center tailgate script.
- **Protagonist (Hilux Only):** Real identity anchored jointly by gitignored `1857.jpg` (primary) + gitignored upright derivative **`1862_upright.jpg`** (rotated from `90°` CCW `1862.jpg`; secondary face/expression only; exclude its orange jacket), wearing `beat5b-hammock.mp4` wardrobe (tan/ochre quarter-zip pullover, grey/black patterned neck gaiter, dark cargo trousers, bare wrists). Generated face holds must never exceed `60 frames` (`2.50 s`, hard ceiling `3.0 s`) unbroken.
- **Summit Payoff, Atmosphere & Product:** Wet mountain pass in slate-blue storm dusk → at `3A` summit overlook, the Porsche and Huracán pull up steaming and ticking after pushing hard on tarmac, revealing the Hilux already parked with its side awning pitched dry and hot kettle steaming → **`4A` hot royal-purple ube pour** (with approved Euro Blend packshot beside the speckled stoneware mug once artwork is supplied) **precedes `3B` Albert in hammock holding that steaming mug** → `4B` 4-line vector end card over live moving rain.

### 6.2 Quarantined & Disqualified Media Register (Hard Error in Active Broadcast EDLs)

`scripts/verify_edl_integrity.py` **fails CI (`exit 1`)** if any active delivery EDL (`30 s` / `45 s`) binds to a quarantined file (warning only on archived historical workprints). Do **not** delete any root baseline files from git; quarantine is enforced by manifest & script gates:

| Quarantined File | Location | Quarantine Reason |
|---|---|---|
| `7Cs6X.mp4` | Repo root | `752×416` sub-`720p` source (`2.6×` upscale to `1080p`); violates §8 Kill Rule #2. Replaced in active EDLs by native `1080p` `Veo 3.1` Beat `2A`. |
| `oZPcu.mp4` | Repo root | `752×416` sub-`720p` + red hood sliver vehicle color mismatch. |
| `9Tv0D.mp4` | Repo root | `752×416` sub-`720p` + wristwatches on both wrists + internal jump cuts. |
| `Uo0vI.mp4` | Repo root | `736×416` sub-`720p` low-res two-car wet-bend rear chase (precursor to `rear-lock.mp4`) with **`+3.5 dBTP` clipped audio**. |
| `m9p72.mp4` | Repo root | `736×416` sub-`720p` + hallucinated Huracán rear plate (`EIVE`) + `+0.2 dBTP` clipped audio. Never substitute for Beat `0 v13`. |
| `beat3-rear.mp4` | Repo root | `1280×704` wrong truck identity (Ford F-150 Raptor instead of topo-wrapped Toyota Hilux pop-up camper) + sub-`720p` height outside the single `rear-lock.mp4` exception. |
| `beat5b-hammock-v2.mp4` | Repo root | Unmotivated posed toast grin (`4.125 s`); superseded by `beat5b-hammock.mp4` (`f0–f119`). |
| `beat5b-hammock-v3.mp4` | Repo root | Solid-purple mug prop mismatch (`2.583 s`). |
| `huracan-cockpit (1).mp4` | Repo root | Byte-identical duplicate blob (`ddac2ba4…`) of `huracan-cockpit.mp4`; quarantined from EDL binding so all conforms trace exclusively to canonical `huracan-cockpit.mp4`. |
| `1798467312544.jpg` / `1798467316716.jpg` | Repo root | Duplicate stills (`3dd3d93f…`) with blank white Porsche rear plate (missing `EVE`). |
| `1798467132590.jpg` / `1798467276312.jpg` | Repo root | Byte-identical duplicate blobs (`19b52649…`) of `1798467116826.jpg`; quarantined from reference attachment lists so prompts bind exclusively to canonical `1798467116826.jpg`. |
| `grok_video_2026-12-24-22-53-22.mp4` | `origin/main` (`c2f0bb6`) | Unrelated `1088×800` indoor banknote-counting clip + **Grok media quarantine** (`TOOL_ROLES.md` Lane 5). |

---

## 7. Brand Memory (`22–28%`), Packshot Cue, End Card & Blind Audience Gate

1. **Dedicated Ube + Brand Memory Share:** Target **`22–28%`** of total cut runtime dedicated to unmistakable product + brand memory beats (`4A` hot royal-purple ube pour + `3B` hot ube mug moment + `4B` end card):
   - **`30 s` TV Hero (`720 f`):** **`≥ 7.5 s` (`≥ 180 f`)** required — template allocates **`8.00 s` (`192 f` = `26.67%`)**.
   - **`45 s` Director's Cut (`1080 f`):** **`≥ 11.5 s` (`≥ 276 f`)** required — template allocates **`12.50 s` (`300 f` = `27.78%`)**.
2. **Chronology, Hook & Approved Packshot Cue:**
   - `0A` staging hold & immediate roll-off: **`1.5–2.5 s`** (`36–60 f`), with motion starting inside the first `1.50 s` window.
   - Route-split hook (`0B` fork): **landed by `4.5–6.5 s`** (`108–156 f`).
   - **`4A` hot ube pour precedes `3B` hammock mug**, incorporating an **approved Euro Blend carton/sachet packshot cue** resting naturally on the dry camp table beside the speckled stoneware mug once Mark supplies official packaging artwork in `commercial-brand-kit` (never AI-invented from text).
3. **4-Line End-Card Lockup (`Beat 4B` — Official Vector Logo Composite Over Moving Rain Plate):**
   ```text
   EURO BLEND
   HOT UBE CRAFT LATTE          [PROPOSED category line — pending Mark's HS-5 approval]
   The art of ube.
   drinkeuroblend.com
   ```
   - Never ship AI-generated text or a `tpad` frozen-frame card; composite official vector artwork from `commercial-brand-kit` inside SMPTE `80%` title-safe bounds over live moving rain and verify `360 px` mobile legibility.
4. **5-Person Blind Audience Test Thresholds (Vercel Private Screening Room → `blind_audience_tests`):**
   Before Gate `G7` release sign-off, a 5-person cold target-demo (`26–48`, zero prior project context) screening must simultaneously pass all four numeric thresholds:
   - **`≥ 4 / 5`** unaided **Euro Blend / Euroblend** brand-name recall
   - **`5 / 5`** identify the product as a **hot ube drink / hot ube craft latte**
   - **`0 / 5`** spot AI-generated video artifacts
   - **`≥ 4 / 5`** report **emotional warmth / craving** to try a hot cup

---

## 8. The 10-Point Anti-AI Kill List (Immediate Rejection, Zero "Fix in Post" Excuses)

Reject on sight any still, generated clip, or conformed cut exhibiting any of these 10 defects:

1. **Uncanny / Drifting Human Likeness:** Plastic, waxy, or airbrushed skin; facial beautification or age shift; side-by-side mismatch against `1857.jpg` + `1862_upright.jpg`; identity drift across frames; or an unbroken generated face close-up held longer than **`3.0 s`** (`≤ 60 f` / `2.50 s` EDL cap).
2. **Banned Sub-`720p` Upscales & Unapproved Sub-`1080p` Softness:** **Sub-`720p` upscales (`< 1280×720`) are strictly banned** (e.g., `752×416` `7Cs6X.mp4` and `736×416` `Uo0vI.mp4`), with **one narrow SHA-locked legacy exception** solely for `rear-lock.mp4` (`1280×704`, SHA-256 `66767f9b…`, center-cropped to `16:9` before `1080p` Lanczos scale) pending Mark's `1x` approval. **Every existing sub-`1080p` (`720p` / `rear-lock.mp4` `704p`) legacy source is flagged `UPSCALED_NEEDS_OWNER_1X_APPROVAL`** (**HS-5**) and rejected if soft or smeared at full-screen `1080p`.
3. **Frozen World Elements or `tpad=stop_mode=clone` Holds:** Stationary rain streaks, frozen mountain mist/clouds, frozen wipers, dead instrument gauges, frozen hands, any `tpad=stop_mode=clone` tail padding, or a static frozen-frame end card.
4. **Frame-Blended Retimes or Dissolve Ghosting:** Any `minterpolate` `mi_mode=blend` / `tblend` / `framerate` double-image ghosting on rain, wipers, or faces, or any cross-dissolve ghosting.
5. **Broken Vehicle Physics:** Ice-skating/sliding tires, wheels spinning backward or unlocked from ground travel, floating chassis, or weightless suspension.
6. **Geometry, Hand & Prop Morphing:** Warping body panels, melting wheel spokes, shifting highway lanes, morphing pop-up camper tent geometry, extra/fusing/mutated fingers, or deforming stoneware mug edges.
7. **Plate, Badge & Trim Corruption:** Shimmering/illegible license glyphs, missing `EVE` plate on the 992, any character on the Huracán's blank matte-black rear mount, or Hilux drift toward a Ford F-150 Raptor grille/taillights.
8. **`PIL GaussianBlur` / Vertical-Smear Decal Paint-Outs:** Any visible `PIL GaussianBlur` patch, vertical pixel smear, or swimming blur box in `1x` motion (Beat `3B`'s `AM4X4` door-decal area requires Mark's `1x` **HS-5** approval or clean planar-tracked roto).
9. **Weather, Hot-Drink & AI Camera Gimmick Violations:** Midday sun or blue sky breaking storm-dusk continuity, radioactive neon-magenta ube glow, any ice/condensation/cold-cup cue, or unmotivated AI camera orbits, whip-pans, speed-ramps, and fake lens-flare washes.
10. **Mixed-Camera Patchwork Jumps, Hallucinated Overlays & Bad Audio:** Visible `8-bit` mixed-model texture/contrast jumps lacking a **unified `10-bit` Rec.709 (`BT.709`) color grade + one subtle post-production `35mm` film-grain pass**, generated watermarks/UI chrome/fake packaging text, Grok or §6.2 quarantined media, unmuted raw AI audio (`> -inf dB`), or silent review cuts.

---

## 9. Credit Ledger Snapshot (Seeded in `supabase/001_commercial_production_ledger.sql`)

| Timestamp (UTC) | Entry | Model & Mode | Delta | Balance Before → After | Status |
|---|---|---|---:|---:|---|
| `2026-12-29T00:57:00Z` | `CUTA-0B-FORK v01` (`0B_fork-split_omni-1.2-flash_v01.mp4`) | `Omni 1.2 Flash` (`Ingredients · 16:9 · x1` + `0`-cr `1080p`) | `-24` | `990 → 966` | **VERIFIED** (`LOCKED` by owner) |
| *(interval `00:57Z–08:06Z`, no synthetic timestamp)* | **Unreconciled `162`-credit gap** | Unknown (zero repo runs logged in interval) | `-162` | `966 → 804` | **`OPEN_UNRECONCILED`** (**blocks next spend under HS-3**) |
| `2026-12-29T08:06:14Z` | `CUTA-2C-EXT-STONE v01` (`2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4`) | `Omni 1.2 Flash` (`Ingredients · 16:9 · x1` + `0`-cr `1080p`) | `-24` | `804 → 780` | **VERIFIED** (`CONDITIONAL_PASS`) |
| `2026-12-31T08:50:00Z` *(4:50 PM Manila)* | **Dec 31 live Flow balance observation (`716` vs Dec 29 `780`)** | Observed balance only; open cause (not a known spend) | `OPEN` (`null`) | `780 → 716` | **`OBSERVED_PENDING_AUDIT`** (**blocks next spend under HS-3**) |

---

## 10. Delivery & Technical Specifications

| Parameter | Broadcast TV (`--profile tv`) | EBU Broadcast (`--profile ebu`) | Digital / Web (`--profile web`) |
|---|---|---|---|
| **Resolution & Aspect** | `1920×1080` (`16:9` progressive) | `1920×1080` (`16:9` progressive) | `1920×1080` (`16:9`; `1080×1920` for `9:16` social) |
| **Frame Rate** | Constant `24/1 fps` (`r_frame_rate` & `avg_frame_rate`) | Constant `24/1 fps` (`r_frame_rate` & `avg_frame_rate`) | Constant `24/1 fps` (`r_frame_rate` & `avg_frame_rate`) |
| **Primary Runtimes** | **`30.0 s` TV Hero (`720` exact frames)** | **`30.0 s` (`720 f`) / `45.0 s` (`1080 f`)** | **`45.0 s` Director's Cut (`1080` exact frames)**, `30 s`, `15 s`, `6 s` |
| **Master Video Codec & Color** | **`10-bit` Apple ProRes 422 HQ `.mov`** (`yuv422p10le`, `BT.709`, unified `35mm` post grain) | **`10-bit` Apple ProRes 422 HQ `.mov`** (`yuv422p10le`, `BT.709`, unified `35mm` post grain) | **`H.264 High@L4.1` `.mp4`** (`CRF 16`, `yuv420p`, `BT.709`, unified `35mm` post grain) + ProRes 422 HQ archive `.mov` |
| **Container Audio Codec** | `48 kHz / 24-bit` uncompressed PCM stereo (`pcm_s24le`) | `48 kHz / 24-bit` uncompressed PCM stereo (`pcm_s24le`) | `320 kbps` `48 kHz` stereo AAC (`pcm_s24le` in archive `.mov`) |
| **Integrated Loudness** | **`-24.0 LKFS ± 1.0`** (`-25.0` to `-23.0`) | **`-23.0 LUFS ± 0.5`** (`-23.5` to `-22.5`) | **`-14.0 LUFS ± 0.5`** (`-14.5` to `-13.5`) |
| **Maximum True Peak** | **`≤ -2.0 dBTP`** | **`≤ -1.0 dBTP`** | **`≤ -1.0 dBTP`** |
| **4 Canonical Audio Stems** | `STEM_01_ENGINES_SFX`, `STEM_02_FOLEY_AMBIENCE`, `STEM_03_MUSIC`, `STEM_04_FULL_MIX` (`48 kHz / 24-bit` WAV; `0%` raw AI audio; no VO) | Same 4 canonical `48 kHz / 24-bit` WAV stems (`0%` raw AI audio) | Same 4 canonical `48 kHz / 24-bit` WAV stems (`0%` raw AI audio) |
| **Companion Deliverables** | **Textless Master** (moving rain plate without `4B` typography), **`.srt` captions**, SMPTE `80%/90%` & `360 px` proofs | **Textless Master**, **`.srt` captions**, SMPTE `80%/90%` & `360 px` proofs | **Textless Master**, **`.srt` captions**, SMPTE `80%/90%` & `360 px` mobile legibility proofs |

---

## 11. Mandatory 4-Block Owner Report Format

Every update, shot submission, or cut review presented to Mark must follow this exact 4-block structure (zero hype, zero self-praise; hold video delivery if any 5-item Defect Gate check — `1. Likeness & Continuity`, `2. Resolution & 10-Point Anti-AI Kill Check`, `3. Motion, Physics & Pacing`, `4. Transitions & Chronology`, `5. 4-Stem Audio & Profile Loudness` — fails):

1. **Block 1 — `Verified Done`**
   - Concrete deliverables completed and verified: branch, commit hashes, PR/CI status, exact decoded frame counts, SHA-256 digests, loudness/codec telemetry, and the 5-item `PASS`/`FAIL` Defect Gate results.
2. **Block 2 — `Defects Killed / Risks Caught`**
   - Specific 10-Point Anti-AI Kill List hits rejected, quarantined/sub-`720p` clips blocked, legacy sub-`1080p` upscales flagged for `1x` review, prompt traps eliminated, or conform/audio defects caught before reaching Mark.
3. **Block 3 — `Blocked on Owner`**
   - Numbered hard-stop items gated under **HS-1 through HS-7** (Pandora durable plan approvals, **HS-3** `162`-credit + Dec 31 `716` balance reconciliation, **HS-4** `1x` face check, **HS-5** brief/end-card/legacy-upscale/`AM4X4`-decal sign-offs, **HS-6** music licenses, missing Beat `0 v13` master).
4. **Block 4 — `Next Single Action`**
   - Exactly **one** highest-leverage next executable step naming: **(a) exact tool lane**, **(b) exact credit or dollar cost**, and **(c) exact expected deliverable**.
