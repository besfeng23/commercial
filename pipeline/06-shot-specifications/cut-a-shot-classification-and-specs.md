# Cut A — Shot Classification & Category C Production Specifications

**Master Format:** `1920×1080`, `16:9`, `24/1 fps`, `1195 frames` (`49.7917s`)  
**Authority:** Reconciles decoded FFprobe/FFmpeg playback evidence of all 26 repository assets against [`production/cut-a-master-plan.md`](../../production/cut-a-master-plan.md) and [`production/continuity-bible.md`](../../production/continuity-bible.md).

---

## 1. Three-Tier Cut A Classification Summary (All 12 Beats)

### Category A — Existing Approved & Locked Footage (Retain Untouched; Never Regenerate)

| Beat | Timeline (`24fps`) | Frames / Dur | Authoritative Status | Repository Evidence & Action |
|---|---|---:|---|---|
| **`0 v13`** | `f84–f191` (`03.500–08.000s`) | `108f` (`4.5000s`) | **LOCKED** | Owner locked `Beat 0 v13` aerial wet-canyon chase. **Exact binary is not yet present/verified in repository** (`m9p72.mp4` is `736×416` treeless moorland with a prohibited white `EIVE` plate on the Huracán and must NOT be claimed as `v13`). **Action:** Ingest exact locked `v13` master file into `pipeline/02-approved-references/` (`commercial-refs-private`) via `scripts/intake_verify_asset.py v13`, verify hash, trim/conform 108 frames. **Do NOT regenerate.** |

---

### Category B — Existing Footage Requiring Editing or Finishing (Do Not Regenerate Unnecessarily)

| Beat | Timeline (`24fps`) | Frames / Dur | Selected Source File | Blob SHA | Exact Verified Source Window | Required Editorial & Finishing Operations |
|---|---|---:|---|---|---|---|
| **`1 v10`** | `f264–f378` (`11.000–15.792s`) | `115f` (`4.7917s`) | `rear-lock.mp4` (`1280×704`, `10.042s`, `241f`) | `f121eeb0ad` | `00:00:02.000–00:00:06.792` (`f48–f162`, `115f`) | Conform/upscale `1280×704` (`1.818:1`) → `1920×1080` (`16:9`, 1.52× scale w/ minimal horizontal crop). **Editorial gate:** Confirm Huracán LEFT / Porsche `EVE` RIGHT lane order matches transition out of `0 v13` & `0B`. (`Uo0vI.mp4` is a `736×416` clipped-audio alternate; keep archived.) |
| **`2A v2`** *(Fallback)* | `f379–f474` (`15.792–19.792s`) | `96f` (`4.0000s`) | `7Cs6X.mp4` (`752×416`, `6.042s`, `145f`) | `4e4d2d17af` | `00:00:01.000–00:00:05.000` (`f24–f119`, `96f`) | **Conditional Fallback Only:** Clean single-angle LHD Porsche cockpit OTS with Miami Blue side mirror, wipers, single watch on left wrist. Limitations: sub-HD `752×416`, 997/991 amber gauges, **no Huracán visible ahead**. Retain as zero-credit fallback unless owner approves Category C `CUTA-2A-UPGRADE` below. (`9Tv0D.mp4` rejected for double-watch + jump cuts; `oZPcu.mp4` rejected for red hood sliver.) |
| **`2B v3`** | `f475–f551` (`19.792–23.000s`) | `77f` (`3.2083s`) | `huracan-cockpit.mp4` (`1280×720`, `6.042s`, `145f`) | `ddac2ba42c` | `00:00:02.500–00:00:05.708` (`f60–f136`, `77f`) | Exact 16:9 Huracán interior, distinct younger rival driver (not Albert, no watch), white side mirror, active wipers at `04.2–05.7s`. Upscale `1280×720 → 1920×1080` + slate-blue cabin grade match. (`huracan-cockpit (1).mp4` is byte-identical.) |
| **`3B v3`** | `f881–f1012` (`36.708–42.208s`) | `132f` (`5.5000s`) | `beat5b-hammock.mp4` (`1280×720`, `6.042s`, `145f`) | `65b46265cc` | `00:00:00.000–00:00:05.000` (`f0–f119`, `120f`) | **Hard trim out at `f119` (`05.000s`)** before accidental lip-pucker/sip drift begins at `f124` (`05.167s`). Apply `90.91%` optical-flow retime (`120f → 132f`), track/paint out `AM4X4` rear-door decal on truck if desired, upscale `1280×720 → 1920×1080`, replace `-44.5 LUFS` scratch audio. (`v2` rejected: `4.125s` posed toast grin; `v3` rejected: `2.583s` solid-purple mug mismatch.) |
| **`4A v2`** | `f1013–f1122` (`42.208–46.792s`) | `110f` (`4.5833s`) | `beat4-pour (2).mp4` (`1280×720`, `10.042s`, `241f`) | `a2007cb721` | `00:00:02.500–00:00:07.083` (`f60–f169`, `110f`) | **Hard trim out before `f176` (`07.333s`)** where baked-in end-card cross-dissolve begins. Royal-purple hot ube pours cleanly with steam into canonical speckled mug. Upscale `1280×720 → 1920×1080`; build kettle/pour/steam foley & score over `-45.1 LUFS` scratch track. |
| **`4B`** | `f1123–f1194` (`46.792–49.792s`) | `72f` (`3.0000s`) | `beat4-pour (2).mp4` (`1280×720`, `10.042s`, `241f`) | `a2007cb721` | `00:00:08.750–00:00:10.042` (`f210–f240`, `31f`) | Mug ghosting clears completely by `f210` (`08.750s`), leaving crisp `EURO BLEND / The art of ube. / drinkeuroblend.com` lockup on wet dark slate. Extend clean static plate `31f → 72f` (`3.000s`) via frame hold/looped subtle rain tail + upscale to `1920×1080` (or re-composite official vector SVG logo lockup if provided). **Zero AI video credits required.** |

---

### Category C — Missing or Inadequate Footage (Candidates for Google Flow Generation)

5 mandatory generation shots (`0A`, `0B`, `2C-ext`, `2C-cab`, `3A`) + 1 optional quality-upgrade shot (`2A-upgrade`).

---

## 2. Full Category C Shot Specifications

### Shot `CUTA-0A-LAUNCH` (Beat `0A` — Starting-Line Staging & Initial Roll-Off)

- **Shot ID:** `CUTA-0A-LAUNCH`
- **Narrative purpose:** Establish all three canonical vehicles together in tense pre-departure stillness on a rain-slick mountain pass before launching into the aerial chase (`0 v13`).
- **Intended duration:** `3.5000s` (`84 frames` @ `24fps`; generate `5s–6s` raw in Flow for clean editorial handles).
- **Camera movement:** Locked-off or imperceptibly slow low-angle dolly push (`0.0s–2.3s` static tension hold), followed by subtle rear squat and initial forward roll-off (`2.3s–3.5s`) without crossing camera.
- **Composition:** Wide 16:9 low rear three-quarter lineup across wet mountain asphalt: **Miami Blue Porsche 911 Turbo S (992)** on **LEFT**, **gloss white Lamborghini Huracán Performante** in **CENTER**, **dark charcoal-green topo-wrapped Toyota Hilux pop-up camper** on **RIGHT**.
- **Lighting and atmosphere:** Slate-blue storm dusk, dense mountain mist, steady rainfall, wet dark asphalt with restrained ruby/crimson taillight reflections, subtle exhaust vapor and raindrop impacts.
- **Vehicle/character continuity requirements:**
  - Porsche LEFT: Miami Blue paint, full-width red 992 lightbar, black wheels, legible `EVE` rear plate.
  - Huracán CENTER: Gloss white Performante body, rear wing, Y-shaped red taillights, **blank matte-black rear plate mount** (strictly zero text/characters).
  - Hilux RIGHT: Dark charcoal-green Toyota Hilux double-cab with **raised pop-up overland camper** and **subtle dark topographic contour wrap** — strictly NO Ford F-150 Raptor body or C-clamp Ford taillights.
  - Drivers remain obscured behind rain-beaded dark glass.
- **Reference images required:** Exact owner-approved **`2455.png`** (after light local grade check; currently external — must be staged into `pipeline/02-approved-references/2455.png` before running). Do NOT substitute `2456.png` or `beat3-rear.mp4`.
- **Generation prompt:**
  > **Flow Mode:** `Frames to Video` (First Frame = `2455.png`) | **Model:** `Veo 3.1`  
  > *"Cinematic 24fps automotive commercial shot from the exact starting frame. All three vehicles hold stationary for two seconds on the rain-soaked mountain pass in slate-blue storm dusk—steady rain falling, subtle exhaust mist pulsing from tailpipes, crimson taillights reflecting softly on wet asphalt. On the left, the Miami Blue Porsche 911 Turbo S with rear plate EVE; in the center, the gloss white Lamborghini Huracán Performante with a blank matte-black rear plate mount; on the right, the dark charcoal-green Toyota Hilux overland pickup with its pop-up camper and matte topographic wrap. At two seconds, all three vehicles smoothly begin rolling forward up the wet mountain road with realistic tire spray. Subtle, steady low camera hold, natural overcast storm lighting, photorealistic cinema lens, no UI or text overlays."*
- **Expected aspect ratio:** `16:9` (`1920×1080` target; upscale via Flow 1080p upscaler).
- **Acceptance criteria:**
  1. Zero drift in any of the three vehicle silhouettes from `2455.png`.
  2. `EVE` remains legible on Porsche; Huracán rear mount stays 100% blank matte black; Hilux retains Toyota Hilux pop-up camper + topo wrap.
  3. Holds pre-launch stillness for at least `2.0s` before clean roll-off.
  4. Slate-blue storm dusk grade and restrained ruby reflections match `rear-lock.mp4`.

---

### Shot `CUTA-0B-FORK` (Beat `0B` — Mountain Y-Junction Fork Split) — **[CONTROLLED TEST 01 TARGET]**

- **Shot ID:** `CUTA-0B-FORK`
- **Narrative purpose:** Make Albert's deliberate choice visually unmistakable: the two supercars stay on the smooth paved mountain highway while the Hilux calmly peels off onto a rugged wet gravel/rock overland shortcut.
- **Intended duration:** `3.0000s` (`72 frames` @ `24fps`; generate `5s–6s` raw clip in Flow for clean in/out handles).
- **Camera movement:** High-angle drone/crane overhead tracking forward and slightly tilting down (`~45°–55°` pitch) over a mountain Y-junction so both diverging roads read clearly in a single continuous shot.
- **Composition:** 16:9 wide Y-junction cut into a misty pine mountain ridge. The main two-lane wet asphalt highway curves **LEFT/UPHILL** with guardrails; an unpaved wet dark-gravel and rock overland trail branches **RIGHT** into pine trees. Miami Blue Porsche 992 and white Huracán Performante continue briskly up the left paved curve while the dark charcoal-green topo-wrapped Toyota Hilux pop-up camper signals/steers cleanly onto the right gravel trail.
- **Lighting and atmosphere:** Slate-blue storm dusk, drifting pine-canyon mist, steady rain, wet sheen on asphalt contrasting with muddy puddles and wet slate rock on the overland trail, restrained crimson taillight reflections.
- **Vehicle/character continuity requirements:**
  - Exact 3-vehicle count (no extra traffic).
  - Porsche (Miami Blue 992) and Huracán (gloss white Performante, rear wing, blank rear mount) remain paired on the paved left branch.
  - Hilux (dark charcoal-green Toyota Hilux with raised pop-up camper box and dark topo wrap) takes the right gravel branch smoothly and deliberately—not a reckless skid or race overtake.
- **Reference images required:**
  - **`2455.png`** (canonical 3-vehicle identity & Hilux pop-up camper anchor — required once uploaded).
  - **`1798467263955.jpg`** (blob `5db2fcb393`, canonical wet pine-canyon aerial road & slate-blue storm grade anchor).
  - **`1798467116826.jpg`** (blob `19b5264940`, Porsche + Huracán detail anchor).
- **Generation prompt:**
  > **Flow Mode:** `Ingredients to Video` (Ingredients: `2455.png` + `1798467263955.jpg`) | **Model:** `Veo 3.1`  
  > *"High-angle cinematic drone shot over a rain-drenched mountain pass Y-junction at slate-blue storm dusk, misty pine forest canyon, steady rain, 24fps anamorphic cinema look. Three vehicles approach the fork together from the bottom of frame: a Miami Blue Porsche 911 Turbo S and a gloss white Lamborghini Huracán Performante stay on the curving wet paved two-lane highway branching left uphill, kicking up fine road spray, while a dark charcoal-green Toyota Hilux pickup with a raised pop-up overland camper and dark topographic wrap deliberately steers right onto a rugged wet gravel and rock mountain trail through the pines. Smooth, unhurried, deliberate route split—no skidding, no extra traffic, restrained red taillight reflections on wet asphalt and puddles, natural overcast storm contrast."*
- **Expected aspect ratio:** `16:9` (`1920×1080` after Flow 1080p upscale).
- **Acceptance criteria:**
  1. Both road branches (paved highway vs unpaved overland trail) and the Hilux's deliberate split read unmistakably within `3.0s` (`72 frames`).
  2. Exactly 3 vehicles: Miami Blue 992 + white Huracán on asphalt; charcoal-green topo-wrapped Hilux pop-up camper on gravel.
  3. Hilux does not morph into an American full-size truck or SUV; no extra civilian cars appear.
  4. Grade matches `1798467263955.jpg` and `rear-lock.mp4`.

---

### Shot `CUTA-2C-EXT-STONE` (Beat `2C-ext v2` — Hilux Stone-Wheel Attack)

- **Shot ID:** `CUTA-2C-EXT-STONE`
- **Narrative purpose:** Viscerally prove the Toyota Hilux's physical off-road capability and suspension composure across wet mountain rock and puddles, contrasting grounded overland traction against the supercars' tarmac speed.
- **Intended duration:** `3.2083s` (`77 frames` @ `24fps`; generate `5s–6s` raw clip in Flow).
- **Camera movement:** Low-angle gimbal lateral/three-quarter tracking alongside the Hilux's front wheel arch and lower rocker panel at tire height (`~0.4m` off ground), moving steadily forward over uneven wet rock.
- **Composition:** Tight-to-medium low three-quarter exterior framing (`16:9`): heavy all-terrain mud/rock tire and dark off-road wheel in foreground crushing through a rain-filled slate puddle and wet river stones; dark charcoal-green Hilux fender and door panel showing the **matte topographic contour wrap** and lower edge of the **pop-up camper** behind the cab.
- **Lighting and atmosphere:** Overcast slate-blue storm light filtering through wet mountain pines, crisp water splash droplets, dark wet mud and slick grey rock, steady rain.
- **Vehicle/character continuity requirements:**
  - Must read unmistakably as the **dark charcoal-green Toyota Hilux** with black off-road wheels, all-terrain tires, **matte topographic wrap**, and **pop-up overland camper overhang**—NOT a generic pickup, Jeep, or Ford Raptor.
  - Controlled, capable off-road crawl/pace (`~25–35 km/h`), not an exaggerated trophy-truck jump or reckless high-speed splash.
- **Reference images required:** **`2455.png`** (cropped/full Hilux rig reference for exact paint, topo wrap, wheel design, and camper overhang).
- **Generation prompt:**
  > **Flow Mode:** `Ingredients to Video` (Ingredient: Hilux crop + full `2455.png`) | **Model:** `Veo 3.1`  
  > *"Low-angle cinematic tracking shot at tire height alongside a dark charcoal-green Toyota Hilux overland pickup with a matte topographic contour vinyl wrap and a pop-up camper shell, driving steadily across wet jagged mountain stones and splashing through a shallow rainwater puddle on a misty pine forest trail. Heavy black off-road wheels and knobby all-terrain tires grip wet rock as the suspension articulates smoothly. Steady rain, slate-blue overcast storm dusk lighting, crisp mud and water droplets in 24fps cinema shutter, photorealistic commercial cinematography, no exaggerated speed blur, no text overlays."*
- **Expected aspect ratio:** `16:9` (`1920×1080` after Flow 1080p upscale).
- **Acceptance criteria:**
  1. Topographic wrap on dark charcoal-green Toyota Hilux body panels and black off-road wheel/all-terrain tire geometry remain physically coherent across all 77 frames.
  2. Realistic suspension compression and water/stone physics without wheel-spoke melting or backward tire rotation illusions.
  3. Pace feels confident and composed, not racing.

---

### Shot `CUTA-2C-CAB-ALBERT` (Beat `2C-cab v3` — Albert's Hilux Cabin Shortcut)

- **Shot ID:** `CUTA-2C-CAB-ALBERT`
- **Narrative purpose:** Introduce Albert as the warm, human heart of the commercial—calm, relaxed, and genuinely enjoying his rocky mountain shortcut while rain falls outside.
- **Intended duration:** `5.0000s` (`120 frames` @ `24fps`; generate `6s–8s` raw clip in Flow).
- **Camera movement:** Dashboard/A-pillar mounted interior cinema camera (passenger-side three-quarter front profile toward driver) with subtle organic cab rock/vibration matching uneven gravel terrain.
- **Composition:** Medium close-up inside the dark utilitarian Toyota Hilux cabin (`16:9`). Albert sits comfortably in the driver's seat gripping the Hilux steering wheel, looking ahead down the misty pine trail with rain streaking the windshield and side glass and active wipers.
- **Lighting and atmosphere:** Soft, natural slate-blue overcast rain light wrapping across Albert's face from the windshield and side window, subtle warm dashboard glow, rain-beaded side glass, misty pine trees passing outside at moderate overland speed.
- **Vehicle/character continuity requirements:**
  - **Albert likeness (joint `1857.jpg` + `1862.jpg` standard):** Must consider both `1857.jpg` (Primary) and `1862.jpg` (Secondary) together—preserving Albert's exact craniofacial proportions, warm medium-tan complexion, natural skin texture/smile lines, and short dark hair with silver-grey flecking at temples and sideburns. Strictly no facial beautification, airbrushing, age shifting, jaw/nose reshaping, or generic actor substitution.
  - **Commercial wardrobe authority (`beat5b-hammock.mp4`):** Tan/ochre quarter-zip pullover sweater with grey-and-black patterned neck gaiter around collar (matching `beat5b-hammock.mp4` and `1857.jpg`). **Strictly exclude `1862.jpg`'s orange zip jacket.**
  - **Watch & gesture discipline:** Bare wrists (**no wristwatch** on either wrist, matching `beat5b-hammock.mp4`), and no forced exaggerated grins, thumbs-up, sipping, or theatrical head-bobbing—only calm, attentive steering.
  - **Cabin continuity:** Utilitarian dark Toyota Hilux steering wheel and rugged dashboard (strictly no Porsche/Lamborghini sports seats or supercar gauges).
- **Reference images required (All Staged & SHA-Verified):**
  - **`pipeline/02-approved-references/1857.jpg`** — **PRIMARY ALBERT IDENTITY REFERENCE** (`sha256: fee89d2df9b34c329380ba85649aab98e55773951efb54023dc389041966052f`, local gitignored).
  - **`pipeline/02-approved-references/1862.jpg`** — **SECONDARY ALBERT IDENTITY REFERENCE** (`sha256: f4a7e5a7227293724b9251ca6697c045d3b81414fc796a3ea6741a53e824f9ec`, local gitignored; facial/expression anchor only — exclude orange jacket).
  - **Wardrobe frame from `beat5b-hammock.mp4`** (`sha256: 2268b711af6c0dd217989725cd0775ecf933677723a09f15ca3c615ac6787097` / `full_hammock_v1_3p5s.jpg`).
- **Generation prompt:**
  > **Flow Mode:** `Ingredients to Video` (Ingredients: `1857.jpg` + `1862.jpg` + wardrobe frame from `beat5b-hammock.mp4`) | **Model:** `Veo 3.1`  
  > *"Interior medium close-up from the passenger A-pillar inside a rugged dark Toyota Hilux 4x4 pickup cabin driving calmly along a wet, bumpy pine-mountain trail in steady rain. The exact mature Southeast Asian man shown in the primary and secondary facial reference photos—preserving his exact craniofacial proportions, warm medium-tan complexion, natural skin texture and eye smile lines, and short dark hair with subtle silver-grey at the temples, with no facial beautification or age change—wears the tan/ochre quarter-zip long-sleeve pullover and grey-and-black patterned neck gaiter from the wardrobe reference (no orange jacket, no wristwatch). He steers smoothly and attentively with relaxed 5-finger hands on the rugged dark Toyota steering wheel. Gentle cab motion over wet gravel, windshield wipers sweeping rain, misty slate-blue pine trees passing outside at a comfortable overland pace. Calm, authentic, unposed enjoyment—no exaggerated grin, no forced hand gestures, photorealistic 24fps cinema lens."*
- **Expected aspect ratio:** `16:9` (`1920×1080` after Flow 1080p upscale).
- **Acceptance criteria:**
  1. Passes all 7 checks in [`albert-continuity-register.md`](../02-approved-references/albert-continuity-register.md) against `1857.jpg` + `1862.jpg` across all 120 frames (zero mid-clip face morphing, beautification, or age shift).
  2. Wardrobe matches `beat5b-hammock.mp4` (tan/ochre quarter-zip + grey/black patterned neck gaiter; zero orange jacket bleed from `1862.jpg`); coherent 5-finger hands on steering wheel; no wristwatch.
  3. Cabin reads as a rugged dark Toyota Hilux interior moving at moderate off-road speed in rain.

---

### Shot `CUTA-3A-SUMMIT` (Beat `3A v1` — Three-Vehicle Summit Reunion)

- **Shot ID:** `CUTA-3A-SUMMIT`
- **Narrative purpose:** Resolve the three-vehicle journey at a misty mountain summit overlook—not as a race finish, but as three distinct machines reunited in quiet storm atmosphere before transitioning under the Hilux's shelter. (Replaces `beat3-rear.mp4`, which is disqualified due to its Ford F-150 Raptor substitution.)
- **Intended duration:** `5.5000s` (`132 frames` @ `24fps`; generate `6s–8s` raw clip in Flow).
- **Camera movement:** Slow, restrained, dignified gimbal push-in (`~1.5m` total travel over `5.5s`) toward the parked three-vehicle rear three-quarter lineup facing a cloud-filled mountain summit overlook.
- **Composition:** Wide 16:9 rear lineup on wet dark summit tarmac/gravel overlook facing layered misty mountain peaks: **Miami Blue Porsche 992 Turbo S (`EVE`)** parked on **LEFT**, **gloss white Lamborghini Huracán Performante (blank matte-black plate mount)** parked in **CENTER**, **dark charcoal-green topo-wrapped Toyota Hilux pop-up camper** parked on **RIGHT**.
- **Lighting and atmosphere:** Slate-blue storm dusk settling into quiet summit mist; light steady rain, idling/cooling heat shimmer, soft crimson parking-taillight reflections on wet ground, low clouds drifting across distant peaks.
- **Vehicle/character continuity requirements:**
  - All three vehicles stationary/parked (engines cooling/idling down, zero forward rolling).
  - Exact vehicle geography and specs from `2455.png`: Porsche `EVE` LEFT, white Huracán blank mount CENTER, **canonical dark charcoal-green Toyota Hilux pop-up camper with topo wrap** RIGHT (zero F-150 Raptor drift).
  - No synthetic human figures standing outside vehicles unless anchored by an approved reference frame.
- **Reference images required:** **`2455.png`** (owner-approved Beat 0A/3A conditional-pass master, staged locally in `pipeline/02-approved-references/2455.png`).
- **Generation prompt:**
  > **Flow Mode:** `Frames to Video` / `Ingredients to Video` (Anchored to `2455.png`) | **Model:** `Veo 3.1`  
  > *"Slow, restrained cinematic dolly push-in toward three parked vehicles reunited side by side at a rain-wet mountain summit overlook in slate-blue storm dusk, facing a sea of drifting mountain mist and pine ridges. On the left, a parked Miami Blue Porsche 911 Turbo S (992) with rear license plate EVE; in the center, a parked gloss white Lamborghini Huracán Performante with a blank matte-black rear plate mount; on the right, a parked dark charcoal-green Toyota Hilux overland pickup with a raised pop-up camper and matte topographic wrap. All three vehicles remain completely stationary as gentle rain falls, faint warm exhaust vapor dissipates, and soft crimson taillights reflect on the wet dark ground. Quiet, atmospheric arrival, 24fps cinema lens, zero vehicle morphing."*
- **Expected aspect ratio:** `16:9` (`1920×1080` after Flow 1080p upscale).
- **Acceptance criteria:**
  1. Right-hand vehicle is 100% the canonical topo-wrapped Toyota Hilux pop-up camper (eliminating `beat3-rear.mp4`'s Ford F-150 Raptor error).
  2. Porsche `EVE` plate legible LEFT; Huracán blank rear mount CENTER; all three vehicles stationary throughout 132 frames.
  3. Smooth, restrained push-in visually bridges into Beat `3B` (Albert relaxing under the Hilux awning).

---

### Optional Upgrade Candidate: Shot `CUTA-2A-UPGRADE` (Beat `2A v2` — Porsche 992 Cockpit w/ Huracán Ahead)

> **Credit-Conservation Policy:** Only generate this clip after the 5 mandatory Category C shots above pass QC, and only if the director decides `7Cs6X.mp4` (`752×416`, no Huracán ahead) is insufficient after upscaling.

- **Shot ID:** `CUTA-2A-UPGRADE`
- **Narrative purpose:** Deliver crisp `1920×1080` Porsche 992 Turbo S over-the-shoulder cockpit immersion showing wipers sweeping rain and the **white Huracán Performante visible ahead** on the misty canyon curve, without assigning Albert to the Porsche.
- **Intended duration:** `4.0000s` (`96 frames` @ `24fps`).
- **Camera movement:** Subtle handheld/hard-mounted rear-passenger OTS camera inside LHD Porsche 992 cabin tracking smoothly into a wet mountain bend.
- **Composition:** Over-the-shoulder from right-rear behind a dark-helmeted or anonymously dark-jacketed driver (face not featured; NOT Albert), Miami Blue driver-side mirror visible out left window, modern 992 Turbo S steering wheel & Sport Chrono dash, wipers sweeping rain, gloss white Lamborghini Huracán Performante with glowing Y-taillights carving the curve `~25m` ahead in road spray.
- **Lighting and atmosphere:** Cool slate-blue overcast mountain storm light outside, subdued dark leather cockpit contrast, amber/white 992 instrument glow, red Huracán taillight spray ahead.
- **Vehicle/character continuity requirements:** Miami Blue 992 Turbo S interior/mirror; anonymous driver (no Albert likeness); white Huracán Performante ahead with blank rear mount.
- **Reference images required:** `1798467116826.jpg` (two-car wet mountain road & Huracán rear appearance anchor).
- **Generation prompt:**
  > **Flow Mode:** `Ingredients to Video` (Ingredient: `1798467116826.jpg`) | **Model:** `Veo 3.1`  
  > *"Over-the-shoulder interior cockpit shot inside a left-hand-drive Miami Blue Porsche 911 Turbo S (992) driving briskly up a rain-soaked misty mountain canyon highway at slate-blue storm dusk. Miami Blue side mirror visible outside the left window, modern Porsche 992 steering wheel and Sport Chrono dash clock, windshield wipers sweeping heavy rain. Through the wet windshield, a gloss white Lamborghini Huracán Performante with glowing red Y-shaped taillights and rear wing carves into the mountain curve ahead through fine tire spray. Anonymous driver seen only from behind the shoulder in a dark jacket, natural interior cabin contrast, 24fps photorealistic automotive commercial cinematography."*
- **Expected aspect ratio:** `16:9` (`1920×1080`).
- **Acceptance criteria:** Native HD clarity, 992 cockpit + Miami Blue mirror, white Huracán visible ahead through windshield wipers, zero Albert likeness in supercar seat.
