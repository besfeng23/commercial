# Master Prompts — Euroblend Cut A (Single Active Prompt Bible)

> **Authority:** Subordinate to Mark's explicit written instructions and [`CHIEF_OF_STAFF.md`](../../CHIEF_OF_STAFF.md). Operational lane rules follow [`TOOL_ROLES.md`](../../TOOL_ROLES.md).  
> **Single Active Source:** This file (`pipeline/05-production-prompts/master-prompts-cut-a.md`) is the **sole active prompt bible** for Cut A. [`flow-prompt-pack-cut-a.md`](flow-prompt-pack-cut-a.md), [`test-01-controlled-hilux-fork-0B.md`](test-01-controlled-hilux-fork-0B.md), [`mission-05-beat-2C-ext-hilux-stone.md`](mission-05-beat-2C-ext-hilux-stone.md), and [`mission-06-beat-3A-summit-reunion.md`](mission-06-beat-3A-summit-reunion.md) are **superseded historical records** and must never be pasted into Google Flow.

---

## 1. Mandatory Prompt & Execution Laws

1. **Google Flow Desktop Controls (`TOOL_ROLES.md` Lane 2):**
   - Local signed-in desktop browser on Mark's Google Flow account only.
   - **`Flow Agent: OFF`** (manual generator bar) · **`16:9`** · **`x1` single output** · **`1080p` export** · **`≤ 3` reference attachments per run**.
   - Pre-authorized under **`CHIEF_OF_STAFF.md` Gate HS-1** (reference thumbnails shown + Pandora durable approval plan + live credit-badge balance recorded before and after; `≤ 48 credits` and `≤ 1 retry` per shot under **Gate HS-2**; blocked until **Gate HS-3** credit discrepancies reconcile).
2. **Hero Model Assignment:**
   - **`Veo 3.1`** is locked for every active hero generation (`Beat 0A`, `Beat 2A`, `Beat 2C-cab-A`, `Beat 2C-cab-B`, `Beat 3A`, and any ordered re-shoot).
   - `Omni 1.2 Flash` is restricted strictly to disposable blocking/motion tests outside delivered hero cuts (existing `0B` locked take and `2C-ext` conditional-pass take remain governed by `CHIEF_OF_STAFF.md` §8 full-screen `1080p` inspection).
3. **Strict Prompt Text Hygiene (Verified Programmatically by `verify_edl_integrity.py`):**
   - Every prompt block starts verbatim with: **`Continuous single-take live-action shot...`**
   - Zero AI style buzzwords (`cinematic`, `photorealistic`, `8k`, `refined commercial color science`).
   - Zero negative phrasing inside prompt text (`no`, `not`, `without`, `zero`, `never`, `avoid` — describe purely what the physical lens, rotary shutter, overcast storm skylight, rain, tires, suspension, and subject do; enforce all exclusions in post-download QC).
   - Zero anatomical digit-count traps (never write finger counts on hands) and zero in-prompt film-grain requests (apply one unified `35mm` film-grain pass strictly in post via `scripts/assemble_master.py --grain`).
   - Zero real-person names inside prompt text; never include the blacklisted four-digit number recorded in the owner's private rules anywhere.
4. **Audio Handling (`Gate G5`):**
   - Strip `100%` of raw Flow audio on conform (`-an` / `-inf dB`); build final audio exclusively from the 4 canonical stems (`STEM_01_ENGINES_SFX`, `STEM_02_FOLEY_AMBIENCE`, `STEM_03_MUSIC`, `STEM_04_FULL_MIX`) in [`pipeline/08-audio/audio-production-brief.md`](../08-audio/audio-production-brief.md).

---

## 2. Verified Reference Inputs & `1862_upright.jpg` Check (`≤ 3` Attachments Per Run)

| Ref ID | Path | SHA-256 | Role |
|---|---|---|---|
| **REF-3CAR-HI** | `pipeline/02-approved-references/2456_highres_c2f0bb6.png` | `d288a93b39ad35443cdd132f74217af930e53d6511151ef882a6a8c84bc7f8c4` | Official `1672×941` three-vehicle plate: Miami Blue 992 `EVE` LEFT, white Huracán Performante blank mount CENTER, dark charcoal-green topo Hilux pop-up camper RIGHT (gitignored). |
| **REF-ENV-PASS** | `1798467263955.jpg` | `f1d059a14099d55cd74d55659039ccade9ac86972180d1cc12467ca9bbe9cc18` | `2720×1530` wet pine-canyon highway & slate-blue storm-dusk environment anchor. |
| **REF-2CAR-3Q** | `1798467116826.jpg` | `1395d251acbc0b8403cd23d697fc7eac84028a57f1de65e62cfc310adf71ec7d` | Canonical `2720×1530` Porsche 992 + Huracán Performante rear three-quarter wet-curve reference (never substitute quarantined duplicate paths `1798467132590.jpg` or `1798467276312.jpg`). |
| **REF-FACE-1** | `pipeline/02-approved-references/1857.jpg` | `fee89d2df9b34c329380ba85649aab98e55773951efb54023dc389041966052f` | Primary candid facial identity anchor (gitignored, private). |
| **REF-FACE-2-UP** | `pipeline/02-approved-references/1862_upright.jpg` *(upright derivative of `1862.jpg`)* | Parent `1862.jpg`: `f4a7e5a7227293724b9251ca6697c045d3b81414fc796a3ea6741a53e824f9ec` | Secondary candid facial/expression cross-angle (gitignored, private; `1862.jpg` is stored rotated `90°` CCW — generate gitignored upright derivative **`1862_upright.jpg`** via lossless/high-quality `rotate(-90, expand=True)` and verify face is upright before attaching; ignore orange jacket). |
| **REF-WARDROBE** | Frame from `beat5b-hammock.mp4` (`src 03.50 s`) | `2268b711af6c0dd217989725cd0775ecf933677723a09f15ca3c615ac6787097` | Authoritative commercial wardrobe: weathered tan-ochre quarter-zip pullover, grey-black patterned neck gaiter, bare wrists (baked into Gate G2 `2C-cab-A` keyframe still so Flow receives `≤ 3` ingredients). |

---

## 3. Active Hero Generation Prompts (`Veo 3.1`)

### 3.1 Beat `0A` — Starting-Line Hold & Immediate Staggered Roll-Off (`CUTA-0A-LAUNCH`)
- **Model:** `Veo 3.1` | **Workflow:** `Frames to Video` (`1` attachment: First Frame = Gate G2 approved `0A` keyframe derived from `2456_highres_c2f0bb6.png`) | **Format:** `16:9` · `x1` · `1080p`
- **Timeline Budgets:** `36 f` (`1.50 s` in `30 s` TV Hero) · `48 f` (`2.00 s` in `45 s` Director's Cut) — *roll-off begins at `0.5 s` (`f12`) so both `1.50 s` and `2.00 s` cuts capture hold + visible departure motion from frame `0`!*
- **Prompt:**
```text
Continuous single-take live-action shot starting from the exact first frame, 35mm anamorphic prime at 24fps with natural 180-degree rotary shutter blur. Steady cold mountain rain beads across dark rough wet asphalt while low grey fog drifts past the conifer ridge behind the three idling vehicles. Thin warm exhaust vapor curls from the tailpipes of the left Miami Blue Porsche 911 Turbo S with crisp rear plate EVE, the center gloss white Lamborghini Huracán Performante with a blank matte-black rear plate mount, and the right dark charcoal-green topographic-wrapped Toyota Hilux double-cab with its raised black pop-up camper tent box; red taillights cast soft broken reflections across standing rainwater. After a brief half-second pressurized hold where falling rain, drifting canyon mist, and pulsing exhaust plumes establish tension, red brake lights release at the half-second mark—the Porsche and Huracán launch briskly forward first, tires parting surface water in fine grey spray, followed immediately before the one-second mark by the heavy Hilux rolling smoothly ahead with damped suspension settle. Locked low tripod elevation, flat slate-blue overcast storm-dusk skylight, rich wet shadow detail along the gravel road shoulders.
```
- **Acceptance Criteria (`qc_clip.py` + `1x` Playback):** Exact LEFT/CENTER/RIGHT vehicle order preserved; `EVE` plate crisp; Huracán rear mount completely blank; Hilux keeps topo wrap and pop-up camper; all three vehicles visibly roll forward within the first `1.50 s` (`36` frames); wheels rotate locked to ground travel.

---

### 3.2 Beat `2A` — Porsche 992 Turbo S Simplified Cockpit OTS (`CUTA-2A-UPGRADE`)
- **Model:** `Veo 3.1` | **Workflow:** `Ingredients to Video` | **Format:** `16:9` · `x1` · `1080p` native
- **Timeline Budgets:** `48 f` (`2.00 s` in `30 s` TV Hero) · `108 f` (`4.50 s` in `45 s` Director's Cut) — *replaces quarantined `752×416` `7Cs6X.mp4`*
- **Attachments (`2` of `3` max, in order):** `1.` Approved `2A` keyframe still · `2.` `1798467116826.jpg`
- **Prompt:**
```text
Continuous single-take live-action shot mounted behind the driver headrest inside a left-hand-drive Miami Blue Porsche 911 Turbo S climbing a rain-swept mountain canyon highway, 40mm spherical prime at f/2.8 and 24fps with 180-degree shutter blur. Framed tight over the anonymous driver right shoulder in a plain charcoal driving jacket, shallow interior focus lets the dark stitched dashboard and steering rim fall softly out of focus while holding sharp optical clarity on the rain-beaded windshield, rhythmic dual wiper blades, and the Miami Blue left exterior mirror shell outside the wet side glass. Through the cleared arc of the windshield ahead, the gloss white Lamborghini Huracán Performante with its fixed carbon rear wing and glowing red Y-shaped taillights carves smoothly into an uphill wet asphalt bend through fine tire spray. Cool slate-blue storm-dusk skylight wraps naturally across the dark cabin upholstery as the chassis tracks firmly up the mountain pass.
```
- **Acceptance Criteria (`qc_clip.py` + `1x` Playback):** Native `1920×1080` clarity; soft out-of-focus foreground dash free of warped gauge numerals; Miami Blue left side mirror; white Huracán Performante ahead with blank rear mount; anonymous driver seen strictly from behind shoulder (distinct from Hilux protagonist); active wipers and rain.

---

### 3.3 Beat `2C-cab-A` & `2C-cab-B` — Hilux Cabin Driver (`≤ 60 f` Cap) + Hands/Stereo Cutaway
- **Model:** `Veo 3.1` | **Workflow:** `Ingredients to Video` | **Format:** `16:9` · `x1` · `1080p`
- **Hard Gates Before Running:** **Gate G1 / HS-4** (`1857.jpg` + upright `1862_upright.jpg` hash-verified on disk, face upright confirmed, Gate G2 keyframe still locking `beat5b-hammock.mp4` tan-ochre pullover + grey-black gaiter visually approved side-by-side by Mark). Both active EDLs split this beat into two separate rows (**`2C-cab-A` face `≤ 60 f`** + **`2C-cab-B` cutaway**) so unbroken generated face time never exceeds `2.50 s`.
- **Timeline Budgets:**
  - `30 s` TV Hero (`72 f` total): `2C-cab-A` = **`48 f` (`2.00 s`)** + `2C-cab-B` = **`24 f` (`1.00 s`)**
  - `45 s` Director's Cut (`130 f` total): `2C-cab-A` = **`60 f` (`2.50 s`)** + `2C-cab-B` = **`70 f` (`2.92 s`)**
- **`2C-cab-A` Attachments (`3` of `3` max, in order):** `1.` `1857.jpg` · `2.` `1862_upright.jpg` · `3.` Approved `2C-cab-A` driver keyframe still (incorporating `beat5b-hammock.mp4` tan-ochre pullover + grey-black neck gaiter wardrobe)
- **`2C-cab-A` Driver Face Prompt (`≤ 60 f` in edit):**
```text
Continuous single-take live-action shot mounted inside the front passenger A-pillar of a dark utilitarian Toyota Hilux 4x4 cabin moving at an unhurried overland crawl along a bumpy wet pine-forest trail, 35mm spherical prime at 24fps with 180-degree shutter blur and gentle body roll over wet stone. Behind the dark textured Toyota steering wheel sits the exact real man from the first and second attached facial reference photographs—retaining his natural facial bone structure, authentic skin pores, subtle eye smile lines, weathered warm medium-tan complexion, and short dark hair graying lightly at the temples—wearing the weathered tan-ochre quarter-zip pullover and grey-black patterned neck gaiter shown in the third keyframe reference, with bare wrists and steady hands resting naturally on the wheel rim. Steady mountain rain streaks down the side window while windshield wipers sweep rhythmically, casting shifting damp shadows across his cheek and shoulder as misty slate-blue conifers pass outside. His eyes track the rocky trail ahead with quiet self-assured calm and a subtle natural ease around the mouth, lit by flat overcast storm window light and a faint warm dashboard glow.
```
- **`2C-cab-B` Attachments (`2` of `3` max, in order):** `1.` Hammock wardrobe frame (`beat5b-hammock.mp4` `src 03.50 s`) · `2.` Approved `2C-cab-B` hands/console keyframe still
- **`2C-cab-B` Hands & Stereo Cutaway Prompt:**
```text
Continuous single-take live-action shot framed close from the center console inside a dark utilitarian Toyota Hilux 4x4 cabin creeping over wet mountain trail stones in steady rain, 50mm spherical prime at 24fps with 180-degree shutter blur and subtle cab pitch. Bare wrists and weathered tan-ochre quarter-zip sleeves from the attached wardrobe reference rest calmly at the nine-and-three positions on the dark grained Toyota steering wheel, making small unhurried steering corrections as the front tires climb wet rock. In soft background focus across the matte-black dashboard, warm amber-white car-stereo dial illumination glows gently while windshield wipers sweep heavy rain across misty slate-blue pine trees outside. Diffused overcast storm window light from frame left, tactile fabric weave and worn steering-wheel grain, grounded documentary camera stability.
```
- **Acceptance Criteria (`qc_clip.py` + Mark `1x` Gate HS-4):** Owner side-by-side likeness approval; natural skin texture free of plastic smoothing; exact hammock pullover + gaiter wardrobe (zero orange jacket carry-over); bare wrists; anatomically coherent hands locked to wheel rotation; `2C-cab-A` face trim strictly `≤ 60` frames.

---

### 3.4 Beat `3A` — Summit Reunion & Dry Hilux Camp Reveal (`CUTA-3A-SUMMIT`)
- **Model:** `Veo 3.1` | **Workflow:** `Ingredients to Video` | **Format:** `16:9` · `x1` · `1080p`
- **Timeline Budgets:** `96 f` (`4.00 s` in `30 s` TV Hero) · `120 f` (`5.00 s` in `45 s` Director's Cut) — *replaces quarantined Ford F-150 `beat3-rear.mp4` and restores the concrete summit payoff*
- **Attachments (`3` of `3` max, in order):** `1.` `2456_highres_c2f0bb6.png` · `2.` `1798467263955.jpg` · `3.` Approved `3A` summit camp keyframe still
- **Prompt:**
```text
Continuous single-take live-action shot tracking gently forward and panning slightly right on a level dolly across wet dark summit overlook gravel, 40mm anamorphic prime at 24fps with 180-degree shutter blur, steady falling mountain rain, and low grey cloud banks drifting past pine ridges. On the left and center of the wet gravel overlook, the Miami Blue Porsche 911 Turbo S with full-width red rear lightbar and crisp rear plate EVE alongside the gloss white Lamborghini Huracán Performante with fixed carbon wing and blank matte-black rear plate recess roll to a gentle halt from the paved pass, red brake lights easing to warm running tail lamps as thin wisps of steam rise from hot rear diffusers into the cold rain. As the camera settles rightward to complete the three-vehicle lineup from the first reference image, the dark charcoal-green topographic-wrapped Toyota Hilux double-cab stands already parked on the right with its black pop-up camper tent raised, side canvas awning pitched taut shedding rainwater, warm amber camp-lantern light glowing beneath dry shelter, and a hot stainless camp kettle steaming quietly beside a stoneware mug on a compact camp table. Flat slate-blue storm-dusk skylight with restrained crimson and warm amber reflections across wet summit puddles.
```
- **Acceptance Criteria (`qc_clip.py` + `1x` Playback):** Concrete narrative payoff reads in `4.0–5.0 s` — supercars just pulling to a halt steaming on left/center while Hilux camp awning and steaming kettle are already set up dry on right; exact LEFT/CENTER/RIGHT geography; `EVE` legible; Huracán rear mount blank; Toyota Hilux topo-camper silhouette intact.

---

## 4. Contingency Re-Shoot Prompts (`Veo 3.1` — Only If Owner Orders Re-Generation)

### 4.1 Beat `0B` — Mountain Y-Junction Fork Split (`CUTA-0B-FORK`)
- **Current Status:** `0B_fork-split_omni-1.2-flash_v01.mp4` (`src f72–f143`) is **owner-locked**. Use this `Veo 3.1` prompt only if Mark explicitly orders a native `Veo 3.1` upgrade.
- **Model:** `Veo 3.1` | **Workflow:** `Ingredients to Video` (`2` of `3` max: `1.` `2456_highres_c2f0bb6.png`, `2.` `1798467263955.jpg`) | **Format:** `16:9` · `x1` · `1080p`
- **Prompt:**
```text
Continuous single-take live-action shot from a high gyro-stabilized aerial chase mount descending gently through damp pine canyon mist, 40mm spherical prime lens at 24fps with 180-degree shutter motion blur and fine rain streaks crossing foreground air. Three vehicles approach a rain-slick mountain Y-junction carved into wet dark granite and dripping evergreens, matching the exact three vehicles from the first reference image and the stormy pine pass of the second reference image: the Miami Blue Porsche 911 Turbo S and gloss white Lamborghini Huracán Performante maintain brisk highway momentum along the banking left wet asphalt climb, throwing fine grey road spray from rear tires, while the dark charcoal-green topographic-wrapped Toyota Hilux double-cab with its black bed-rack pop-up camper signals briefly in amber and steers deliberately right onto a rugged wet slate-and-mud forest shortcut track. Low clouds drift steadily across the canopy below, puddles ripple under continuous rain, headlights and ruby taillights reflect unevenly across wet stone and dark tarmac under flat slate-blue storm-dusk overcast light.
```

### 4.2 Beat `2C-ext` — Hilux Stone-Wheel Attack (`CUTA-2C-EXT-STONE`)
- **Current Status:** `2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4` (`src f88–f164`) is conformed (`CONDITIONAL_PASS`) awaiting owner lock sign-off. Use this `Veo 3.1` prompt only if Mark orders a re-shoot.
- **Model:** `Veo 3.1` | **Workflow:** `Ingredients to Video` (`2` of `3` max: `1.` `2456_highres_c2f0bb6.png`, `2.` `1798467263955.jpg`) | **Format:** `16:9` · `x1` · `1080p`
- **Prompt:**
```text
Continuous single-take live-action shot filmed from a low damp camera arm two feet above jagged wet slate trail stones, 50mm anamorphic prime at 24fps with natural 180-degree shutter blur and subtle mechanical trail vibration. Depict solely the dark charcoal-green Toyota Hilux double-cab overland pickup from the right side of the first reference image—retaining its matte topographic contour vinyl wrap, black bed-rack pop-up camper box with white mountain emblem, right-side raised air snorkel, and dark multi-spoke off-road alloy wheels—moving alone through the rain-drenched misty pine forest light of the second reference image. Framed tight on the front-left three-quarter wheel arch and coil suspension as the truck crawls at a composed overland pace across slick dark mountain shale and drops firmly into a shallow muddy rainwater hollow. Deep knobby tire sidewalls flex under real vehicle weight over wet rock edges, front suspension compresses and rebounds with heavy hydraulic damping, cold muddy water shears off the rotating treads in sharp asymmetrical droplets, warm halogen low beams cut softly through falling rain, and dark rain-beaded windshield glass reflects overhead pines.
```

---

## 5. Non-Generated Beats (Locked / Conform / Post-Composite Only)

| Beat | Authoritative Handling | Model |
|---|---|---|
| `0_v13` | **LOCKED Creative Master** — ingest untouched aerial wet-canyon `.mp4`/`.mov` into `commercial-refs-private` via `scripts/intake_verify_asset.py v13`; **never enter into Google Flow** (`owner_locked = false` in ledger until verified file arrives). | None (Locked Source) |
| `1_v10` | Existing `rear-lock.mp4` (`1280×704`, narrow single-clip legacy exception) center-cropped to `16:9` before `1080p24` `BT.709` Lanczos conform via `scripts/conform_beat.py`; flagged for Mark's `1x` **HS-5** approval. | None (Conform Only) |
| `2B_v3` | Existing `huracan-cockpit.mp4` (`1280×720`) conformed to `1080p24` `BT.709` via `scripts/conform_beat.py`; flagged `UPSCALED_NEEDS_OWNER_1X_APPROVAL` (**HS-5**). | None (Conform Only) |
| `4A_v2` | Existing `beat4-pour (2).mp4` (`1280×720`) hot royal-purple ube pour conformed to `1080p24` `BT.709` (`4A` placed **before `3B`** in `30 s` & `45 s` cuts; composite/insert approved Euro Blend packshot beside mug once official artwork is staged in `commercial-brand-kit`); flagged for Mark's `1x` **HS-5** approval. | None (Conform / Packshot Composite) |
| `3B_v3` | Existing `beat5b-hammock.mp4` (`1280×720`, native `1:1` pre-sip frames `f0–f119`) conformed without `mi_mode=blend` or `tpad`; `AM4X4` door-decal cleanup and `720p` upscale gated on Mark's `1x` **HS-5** sign-off. | None (Conform Only) |
| `4B` | Post-production 2D vector composite over live moving rain plate (`EURO BLEND` / `HOT UBE CRAFT LATTE` *[PROPOSED]* / `The art of ube.` / `drinkeuroblend.com`), verified with SMPTE `80%/90%` & `360 px` proofs. | None (2D Vector Composite) |
