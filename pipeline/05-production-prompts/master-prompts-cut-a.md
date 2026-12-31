# Master Prompts — Euroblend Cut A (Single Active Prompt Bible)

> **Authority:** Subordinate to Mark's explicit written instructions and [`CHIEF_OF_STAFF.md`](../../CHIEF_OF_STAFF.md). Operational lane rules follow [`TOOL_ROLES.md`](../../TOOL_ROLES.md).  
> **Single Active Source:** This file (`pipeline/05-production-prompts/master-prompts-cut-a.md`) is the **sole active prompt bible** for Cut A. [`flow-prompt-pack-cut-a.md`](flow-prompt-pack-cut-a.md), [`test-01-controlled-hilux-fork-0B.md`](test-01-controlled-hilux-fork-0B.md), [`mission-05-beat-2C-ext-hilux-stone.md`](mission-05-beat-2C-ext-hilux-stone.md), and [`mission-06-beat-3A-summit-reunion.md`](mission-06-beat-3A-summit-reunion.md) are **superseded historical records** and must never be pasted into Google Flow.

---

## 1. Mandatory Prompt & Execution Laws

1. **Google Flow Desktop Controls (`TOOL_ROLES.md` Lane 2):**
   - Local signed-in desktop browser on Mark's Google Flow account only.
   - **`Flow Agent: OFF`** (manual generator bar) · **`16:9`** · **`x1` single output** · **`1080p` export**.
   - Pre-authorized under **`CHIEF_OF_STAFF.md` Gate HS-1** with live credit-badge balance recorded before and after (`≤ 48 credits` and `≤ 1 retry` per shot under **Gate HS-2**).
2. **Hero Model Assignment:**
   - **`Veo 3.1`** is locked for every active hero generation (`Beat 0A`, `Beat 2A`, `Beat 2C-cab`, `Beat 3A`, and any ordered re-shoot).
   - `Omni 1.2 Flash` is restricted strictly to disposable blocking/motion tests outside delivered hero cuts (existing `0B` locked take and `2C-ext` conditional-pass take remain governed by `CHIEF_OF_STAFF.md` §8 upscale inspection).
3. **Strict Prompt Text Hygiene (Verified Programmatically):**
   - Every prompt block starts verbatim with: **`Continuous single-take live-action shot...`**
   - Zero AI style buzzwords (`cinematic`, `photorealistic`, `8k`, `refined commercial color science`).
   - Zero negative phrasing inside prompt text (describe purely what the physical lens, rotary shutter, overcast storm skylight, rain, tires, suspension, and subject do; enforce all exclusions in post-download QC).
   - Zero real-person names inside prompt text; never include the blacklisted four-digit number recorded in the owner's private rules anywhere.
4. **Audio Handling (`Gate G5`):**
   - Strip `100%` of raw Flow audio on conform (`-an` / `-inf dB`); build final audio exclusively from the 4-stem mix in [`pipeline/08-audio/audio-production-brief.md`](../08-audio/audio-production-brief.md).

---

## 2. Verified Reference Inputs & `1862.jpg` Upright Check

| Ref ID | Path | SHA-256 | Role |
|---|---|---|---|
| **REF-3CAR-HI** | `pipeline/02-approved-references/2456_highres_c2f0bb6.png` | `d288a93b39ad35443cdd132f74217af930e53d6511151ef882a6a8c84bc7f8c4` | Official `1672×941` three-vehicle plate: Miami Blue 992 `EVE` LEFT, white Huracán Performante blank mount CENTER, dark charcoal-green topo Hilux pop-up camper RIGHT (gitignored). |
| **REF-ENV-PASS** | `1798467263955.jpg` | `f1d059a14099d55cd74d55659039ccade9ac86972180d1cc12467ca9bbe9cc18` | `2720×1530` wet pine-canyon highway & slate-blue storm-dusk environment anchor. |
| **REF-2CAR-3Q** | `1798467116826.jpg` | `1395d251acbc0b8403cd23d697fc7eac84028a57f1de65e62cfc310adf71ec7d` | `2720×1530` Porsche 992 + Huracán Performante rear three-quarter wet-curve reference. |
| **REF-FACE-1** | `pipeline/02-approved-references/1857.jpg` | `fee89d2df9b34c329380ba85649aab98e55773951efb54023dc389041966052f` | Primary candid facial identity anchor (gitignored, private). |
| **REF-FACE-2** | `pipeline/02-approved-references/1862.jpg` *(create upright upload copy first)* | `f4a7e5a7227293724b9251ca6697c045d3b81414fc796a3ea6741a53e824f9ec` | Secondary candid facial/expression cross-angle (gitignored, private; stored rotated `90°` CCW — generate gitignored upright derivative `1862_upright_upload.jpg` via `ImageOps.exif_transpose` / `rotate(-90, expand=True)` and verify face is upright before attaching; ignore orange jacket). |
| **REF-WARDROBE** | Frame from `beat5b-hammock.mp4` (`src 03.50 s`) | `2268b711af6c0dd217989725cd0775ecf933677723a09f15ca3c615ac6787097` | Authoritative commercial wardrobe: weathered tan-ochre quarter-zip pullover, grey-black patterned neck gaiter, bare wrists. |

---

## 3. Active Hero Generation Prompts (`Veo 3.1`)

### 3.1 Beat `0A` — Starting-Line Hold & Staggered Roll-Off (`CUTA-0A-LAUNCH`)
- **Model:** `Veo 3.1` | **Workflow:** `Frames to Video` (First Frame = Gate G2 approved `0A` keyframe derived from `2456_highres_c2f0bb6.png`) | **Format:** `16:9` · `x1` · `1080p`
- **Timeline Budgets:** `36 f` (`1.50 s` in `30 s` TV Hero) · `48 f` (`2.00 s` in `45 s` Director's Cut) · `84 f` (`3.50 s` in `1195 f` working EDL)
- **Prompt:**
```text
Continuous single-take live-action shot starting from the exact first frame, 35mm anamorphic prime at 24fps with natural 180-degree rotary shutter blur and subtle organic 35mm film grain. Steady cold mountain rain beads across dark rough wet asphalt while low grey fog drifts past the conifer ridge behind the three idling vehicles. Thin warm exhaust vapor curls from the tailpipes of the left Miami Blue Porsche 911 Turbo S with crisp rear plate EVE, the center gloss white Lamborghini Huracán Performante with a blank matte-black rear plate mount, and the right dark charcoal-green topographic-wrapped Toyota Hilux double-cab with its raised black pop-up camper tent box; red taillights cast soft broken reflections across standing rainwater. After a tense two-second stationary hold where falling rain, drifting canyon mist, and pulsing exhaust plumes carry the motion, red brake lights release in staggered beats—the Porsche and Huracán ease forward first, tires parting surface water, followed half a second later by the heavy Hilux rolling forward with damped suspension settle. Locked low tripod elevation, flat slate-blue overcast storm-dusk skylight, rich wet shadow texture along the gravel road shoulders.
```
- **Acceptance Criteria (`qc_clip.py` + `1x` Playback):** Exact LEFT/CENTER/RIGHT vehicle order preserved; `EVE` plate crisp; Huracán rear mount completely blank; Hilux keeps topo wrap and pop-up camper; rain and mist move continuously during the stationary hold; wheels rotate locked to forward travel.

---

### 3.2 Beat `2A` — Porsche 992 Turbo S Cockpit OTS (`CUTA-2A-UPGRADE`)
- **Model:** `Veo 3.1` | **Workflow:** `Ingredients to Video` (anchored to Gate G2 approved `2A` keyframe + `1798467116826.jpg`) | **Format:** `16:9` · `x1` · `1080p` native
- **Timeline Budgets:** `48 f` (`2.00 s` in `30 s` TV Hero) · `96 f` (`4.00 s` in `45 s` Director's Cut & `1195 f` working EDL) — *replaces quarantined `752×416` `7Cs6X.mp4`*
- **Attachments (in order):** `1.` Approved `2A` keyframe still · `2.` `1798467116826.jpg`
- **Prompt:**
```text
Continuous single-take live-action shot mounted at the rear passenger headrest inside a left-hand-drive Miami Blue Porsche 911 Turbo S (992) climbing a rain-swept mountain canyon highway, 35mm spherical prime at 24fps with 180-degree shutter blur and fine organic grain. Seen strictly from behind the right shoulder in a plain charcoal driving jacket, the driver holds a steady grip on the dark leather 992 GT Sport steering wheel while the centered Sport Chrono dash clock and five-circle instrument binnacle glow softly in the dim cabin. Heavy raindrops bead and race across the curved windshield as dual wiper blades sweep in a measured rhythm, and the Miami Blue left exterior mirror shell catches cold overcast sky light outside the rain-streaked side glass. Through the cleared arc of the wet windshield ahead, the gloss white Lamborghini Huracán Performante with its fixed carbon rear wing and glowing red Y-shaped taillights carves smoothly into an uphill bend through fine tire mist. Cool slate-blue storm-dusk window illumination wraps naturally across dark stitched leather and brushed metal trim as the chassis tracks firmly over damp tarmac.
```
- **Acceptance Criteria (`qc_clip.py` + `1x` Playback):** Native `1920×1080` clarity; authentic modern 992 dash and Sport Chrono clock; Miami Blue side mirror; white Huracán Performante ahead with blank rear mount; anonymous driver seen only from behind shoulder (distinct from Hilux protagonist); active wipers and rain.

---

### 3.3 Beat `2C-cab` — Hilux Driver Cabin Shortcut (`CUTA-2C-CAB-DRIVER`) + Wheel/Stereo Insert
- **Model:** `Veo 3.1` | **Workflow:** `Ingredients to Video` (with Gate G1/G2 approved driver keyframe) | **Format:** `16:9` · `x1` · `1080p`
- **Hard Gates Before Running:** **Gate G1 / HS-4** (`1857.jpg` + upright `1862_upright_upload.jpg` hash-verified on disk, face upright confirmed, keyframe still visually approved side-by-side by Mark). Keep unbroken face close-up `≤ 2.5–3.0 s` in the edit by intercutting the hands/stereo insert below.
- **Timeline Budgets:** `72 f` (`3.00 s` in `30 s` TV Hero) · `120 f` (`5.00 s` in `45 s` Director's Cut & `1195 f` working EDL)
- **Attachments (in order):** `1.` `1857.jpg` · `2.` `1862_upright_upload.jpg` · `3.` Hammock wardrobe frame (`beat5b-hammock.mp4` `src 03.50 s`) · `4.` Approved `2C-cab` keyframe still
- **Primary Cabin Prompt:**
```text
Continuous single-take live-action shot mounted inside the front passenger A-pillar of a dark utilitarian Toyota Hilux 4x4 cabin moving at an unhurried overland crawl along a bumpy wet pine-forest trail, 35mm spherical prime at 24fps with 180-degree shutter blur and gentle body roll over wet stone. Behind the dark textured Toyota steering wheel sits the exact real man from the first and second attached facial reference photographs—retaining his natural facial bone structure, authentic skin pores, subtle eye smile lines, weathered warm medium-tan complexion, and short dark hair graying lightly at the temples—wearing the weathered tan-ochre quarter-zip pullover and grey-black patterned neck gaiter from the third wardrobe reference frame, with bare wrists and relaxed five-finger hands steering smoothly. Steady mountain rain streaks down the side window while windshield wipers sweep rhythmically, casting shifting damp shadows across his cheek and shoulder as misty slate-blue conifers pass outside. His eyes track the rocky trail ahead with quiet self-assured calm and a subtle natural ease around the mouth, lit by flat overcast storm window light and a faint warm dashboard instrument glow.
```
- **Companion Hands & Stereo Cutaway Prompt (`Veo 3.1`, to break face holds `> 2.5 s`):**
```text
Continuous single-take live-action shot framed close from the center console inside a dark utilitarian Toyota Hilux 4x4 cabin creeping over wet mountain trail stones in steady rain, 50mm spherical prime at 24fps with 180-degree shutter blur and subtle cab pitch. Bare wrists and weathered tan-ochre quarter-zip sleeves from the attached wardrobe reference rest calmly at the nine-and-three positions on the dark grained Toyota steering wheel, fingers making small unhurried steering corrections as the front tires climb wet rock. In soft background focus across the matte-black dashboard, warm amber-white car-stereo dial illumination glows gently while windshield wipers sweep heavy rain across misty slate-blue pine trees outside. Diffused overcast storm window light from frame left, tactile fabric weave and worn leather grain, grounded documentary camera stability.
```
- **Acceptance Criteria (`qc_clip.py` + Mark `1x` Gate HS-4):** Owner side-by-side likeness approval; natural skin texture free of plastic smoothing; exact hammock pullover + gaiter wardrobe (zero orange jacket carry-over); bare wrists; anatomically solid five-finger hands locked to wheel rotation.

---

### 3.4 Beat `3A` — Three-Vehicle Summit Camp Reunion (`CUTA-3A-SUMMIT`)
- **Model:** `Veo 3.1` | **Workflow:** `Ingredients to Video` (anchored to Gate G2 approved `3A` summit keyframe) | **Format:** `16:9` · `x1` · `1080p`
- **Timeline Budgets:** `96 f` (`4.00 s` in `30 s` TV Hero) · `168 f` (`7.00 s` in `45 s` Director's Cut) · `132 f` (`5.50 s` in `1195 f` working EDL) — *replaces quarantined Ford F-150 `beat3-rear.mp4`*
- **Attachments (in order):** `1.` `2456_highres_c2f0bb6.png` · `2.` `1798467263955.jpg` · `3.` Approved `3A` summit keyframe still
- **Prompt:**
```text
Continuous single-take live-action shot pushing slowly forward on a level dolly track across wet dark summit gravel, 50mm anamorphic prime at 24fps with 180-degree shutter blur, steady falling mountain rain, and low grey cloud banks drifting past distant pine ridges. Parked side by side facing the misty valley overlook in the exact left-to-right order of the first reference image: on the left sits the Miami Blue Porsche 911 Turbo S (992) with full-width red rear lightbar, black wheels, and crisp rear license plate EVE; in the center sits the gloss white Lamborghini Huracán Performante with fixed carbon wing, red Y-taillights, and a blank matte-black rear plate recess; on the right sits the dark charcoal-green topographic-wrapped Toyota Hilux double-cab with its raised black pop-up camper tent box, side awning deployed toward camp shelter, snorkel, red rear recovery shackles, and HILUX tailgate script. Engines have settled at rest—thin wisps of warm exhaust vapor rise and dissipate into cold damp dusk air, rainwater drips from rear diffusers and mudflaps into shimmering dark gravel puddles, and restrained crimson taillight reflections ripple under falling raindrops in flat slate-blue storm dusk.
```
- **Acceptance Criteria (`qc_clip.py` + `1x` Playback):** All three canonical vehicles stationary on unpaved dark summit overlook gravel in exact LEFT/CENTER/RIGHT geography; `EVE` legible; Huracán rear mount blank; Toyota Hilux topo-camper silhouette intact; continuous rain, mist, and exhaust vapor motion throughout.

---

## 4. Contingency Re-Shoot Prompts (`Veo 3.1` — Only If Owner Orders Re-Generation)

### 4.1 Beat `0B` — Mountain Y-Junction Fork Split (`CUTA-0B-FORK`)
- **Current Status:** `0B_fork-split_omni-1.2-flash_v01.mp4` (`src f72–f143`) is **owner-locked**. Use this `Veo 3.1` prompt only if Mark explicitly orders a native `Veo 3.1` upgrade.
- **Model:** `Veo 3.1` | **Workflow:** `Ingredients to Video` (`1.` `2456_highres_c2f0bb6.png`, `2.` `1798467263955.jpg`) | **Format:** `16:9` · `x1` · `1080p`
- **Prompt:**
```text
Continuous single-take live-action shot from a high gyro-stabilized aerial chase mount descending gently through damp pine canyon mist, 40mm spherical prime lens at 24fps with 180-degree shutter motion blur and fine rain streaks crossing foreground air. Three vehicles approach a rain-slick mountain Y-junction carved into wet dark granite and dripping evergreens, matching the exact three vehicles from the first reference image and the stormy pine pass of the second reference image: the Miami Blue Porsche 911 Turbo S and gloss white Lamborghini Huracán Performante maintain brisk highway momentum along the banking left wet asphalt climb, throwing fine grey road spray from rear tires, while the dark charcoal-green topographic-wrapped Toyota Hilux double-cab with its black bed-rack pop-up camper signals briefly in amber and steers deliberately right onto a rugged wet slate-and-mud forest shortcut track. Low clouds drift steadily across the canopy below, puddles ripple under continuous rain, headlights and ruby taillights reflect unevenly across wet stone and dark tarmac under flat slate-blue storm-dusk overcast light.
```

### 4.2 Beat `2C-ext` — Hilux Stone-Wheel Attack (`CUTA-2C-EXT-STONE`)
- **Current Status:** `2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4` (`src f88–f164`) is conformed (`CONDITIONAL_PASS`) awaiting owner lock sign-off. Use this `Veo 3.1` prompt only if Mark orders a re-shoot.
- **Model:** `Veo 3.1` | **Workflow:** `Ingredients to Video` (`1.` `2456_highres_c2f0bb6.png`, `2.` `1798467263955.jpg`) | **Format:** `16:9` · `x1` · `1080p`
- **Prompt:**
```text
Continuous single-take live-action shot filmed from a low damp camera arm two feet above jagged wet slate trail stones, 50mm anamorphic prime at 24fps with natural 180-degree shutter blur and subtle mechanical trail vibration. Depict solely the dark charcoal-green Toyota Hilux double-cab overland pickup from the right side of the first reference image—retaining its matte topographic contour vinyl wrap, black bed-rack pop-up camper box with white mountain emblem, right-side raised air snorkel, and dark multi-spoke off-road alloy wheels—moving alone through the rain-drenched misty pine forest light of the second reference image. Framed tight on the front-left three-quarter wheel arch and coil suspension as the truck crawls at a composed overland pace across slick dark mountain shale and drops firmly into a shallow muddy rainwater hollow. Deep knobby tire sidewalls flex under real vehicle weight over wet rock edges, front suspension compresses and rebounds with heavy hydraulic damping, cold muddy water shears off the rotating treads in sharp asymmetrical droplets, warm halogen low beams cut softly through falling rain, and dark rain-beaded windshield glass reflects overhead pines.
```

---

## 5. Non-Generated Beats (Locked / Conform / Post-Composite Only)

| Beat | Authoritative Handling | Model |
|---|---|---|
| `0_v13` | **LOCKED Master** — ingest untouched aerial wet-canyon MP4 via `scripts/intake_verify_asset.py v13`; **never enter into Google Flow**. | None (Live/Locked Master) |
| `1_v10` | Existing `rear-lock.mp4` (`src f48–f162`) conformed via `scripts/conform_beat.py`. | None (Conform Only) |
| `2B_v3` | Existing `huracan-cockpit.mp4` (`src f60–f136`) conformed via `scripts/conform_beat.py` (subject to full-screen `1080p` sharpness check). | None (Conform Only) |
| `4A_v2` | Existing `beat4-pour (2).mp4` (`src f60–f169`) hot royal-purple ube pour conformed via `scripts/conform_beat.py`; placed **before `3B`** in `30 s` and `45 s` cutdowns. | None (Conform Only) |
| `3B_v3` | Existing `beat5b-hammock.mp4` (`src f0–f119`) conformed without `mi_mode=blend`; `AM4X4` door-decal cleanup subject to **Gate HS-5** owner sign-off. | None (Conform Only) |
| `4B` | Post-production vector composite over moving rain plate (`EURO BLEND` / `HOT UBE CRAFT LATTE` *[PROPOSED]* / `The art of ube.` / `drinkeuroblend.com`). | None (2D Vector Composite) |
