# Google Flow Production Prompt Pack — Euroblend Cut A

**Target Platform:** Google Flow (`https://flow.google.com`) under Google AI Pro subscription (`50 daily + 1,000 monthly credits`)  
**Recommended Primary Video Model:** `Veo 3.1` (`16:9` widescreen, `1080p` upscale enabled on export)  
**Credit Discipline:** Do NOT batch-generate variations. Execute **Test 01 (`CUTA-0B-FORK`)** first using [`test-01-controlled-hilux-fork-0B.md`](test-01-controlled-hilux-fork-0B.md), score continuity, and proceed sequentially only after passing the continuity rubric.

---

## Pre-Flight Reference Checklist (Before Any Generation)

1. Verify exact **`2455.png`** is staged locally at `pipeline/02-approved-references/2455.png` (do NOT substitute `2456.png` or `beat3-rear.mp4`).
2. For Beat `2C-cab`, verify staged local references **`1857.jpg`** (Primary) and **`1862.jpg`** (Secondary, excluding orange jacket) in `pipeline/02-approved-references/` alongside `beat5b-hammock.mp4` (`full_hammock_v1_3p5s.jpg`) for commercial wardrobe continuity.
3. Confirm **`Beat 0 v13`** is NEVER entered into Flow — it is **LOCKED**.

---

## Generation Order & Prompt Queue

### Run 1 (Controlled Test 01) — Beat `0B` Fork Split (`CUTA-0B-FORK`)
- **Mode:** `Ingredients to Video`
- **Model:** `Veo 3.1` | **Aspect Ratio:** `16:9` | **Cut A Duration Needed:** `3.0000s` (`72 frames`)
- **Ingredients to Upload:**
  1. `2455.png` (three-vehicle canonical identity anchor, especially the dark charcoal-green topo-wrapped Hilux pop-up camper)
  2. `1798467263955.jpg` (wet pine-canyon highway & slate-blue storm dusk environment anchor)
- **Prompt:**
  ```text
  High-angle cinematic drone shot over a rain-drenched mountain pass Y-junction at slate-blue storm dusk, misty pine forest canyon, steady rain, 24fps anamorphic cinema look. Three vehicles approach the fork together from the bottom of frame: a Miami Blue Porsche 911 Turbo S and a gloss white Lamborghini Huracán Performante stay on the curving wet paved two-lane highway branching left uphill, kicking up fine road spray, while a dark charcoal-green Toyota Hilux pickup with a raised pop-up overland camper and dark topographic wrap deliberately steers right onto a rugged wet gravel and rock mountain trail through the pines. Smooth, unhurried, deliberate route split—no skidding, no extra traffic, restrained red taillight reflections on wet asphalt and puddles, natural overcast storm contrast.
  ```

---

### Run 2 — Beat `0A` Starting-Line Hold & Roll-Off (`CUTA-0A-LAUNCH`)
- **Mode:** `Frames to Video` (First Frame = light-grade-checked `2455.png`)
- **Model:** `Veo 3.1` | **Aspect Ratio:** `16:9` | **Cut A Duration Needed:** `3.5000s` (`84 frames`)
- **First Frame Input:** `2455.png`
- **Prompt:**
  ```text
  Cinematic 24fps automotive commercial shot from the exact starting frame. All three vehicles hold stationary for two seconds on the rain-soaked mountain pass in slate-blue storm dusk—steady rain falling, subtle exhaust mist pulsing from tailpipes, crimson taillights reflecting softly on wet asphalt. On the left, the Miami Blue Porsche 911 Turbo S with rear plate EVE; in the center, the gloss white Lamborghini Huracán Performante with a blank matte-black rear plate mount; on the right, the dark charcoal-green Toyota Hilux overland pickup with its pop-up camper and matte topographic wrap. At two seconds, all three vehicles smoothly begin rolling forward up the wet mountain road with realistic tire spray. Subtle, steady low camera hold, natural overcast storm lighting, photorealistic cinema lens, no UI or text overlays.
  ```

---

### Run 3 — Beat `3A` Three-Vehicle Summit Reunion (`CUTA-3A-SUMMIT`)
- **Mode:** `Ingredients to Video` (or `Frames to Video` if using an approved summit-parked still derived from `2455.png`)
- **Model:** `Veo 3.1` | **Aspect Ratio:** `16:9` | **Cut A Duration Needed:** `5.5000s` (`132 frames`)
- **Ingredients to Upload:** `2455.png`
- **Prompt:**
  ```text
  Slow, restrained cinematic dolly push-in toward three parked vehicles reunited side by side at a rain-wet mountain summit overlook in slate-blue storm dusk, facing a sea of drifting mountain mist and pine ridges. On the left, a parked Miami Blue Porsche 911 Turbo S (992) with rear license plate EVE; in the center, a parked gloss white Lamborghini Huracán Performante with a blank matte-black rear plate mount; on the right, a parked dark charcoal-green Toyota Hilux overland pickup with a raised pop-up camper and matte topographic wrap. All three vehicles remain completely stationary as gentle rain falls, faint warm exhaust vapor dissipates, and soft crimson taillights reflect on the wet dark ground. Quiet, atmospheric arrival, 24fps cinema lens, zero vehicle morphing.
  ```

---

### Run 4 — Beat `2C-ext` Hilux Stone-Wheel Attack (`CUTA-2C-EXT-STONE`)
- **Mode:** `Ingredients to Video`
- **Model:** `Veo 3.1` | **Aspect Ratio:** `16:9` | **Cut A Duration Needed:** `3.2083s` (`77 frames`)
- **Ingredients to Upload:** `2455.png` + cropped Hilux detail from `2455.png`
- **Prompt:**
  ```text
  Low-angle cinematic tracking shot at tire height alongside a dark charcoal-green Toyota Hilux overland pickup with a matte topographic contour vinyl wrap and a pop-up camper shell, driving steadily across wet jagged mountain stones and splashing through a shallow rainwater puddle on a misty pine forest trail. Heavy black off-road wheels and knobby all-terrain tires grip wet rock as the suspension articulates smoothly. Steady rain, slate-blue overcast storm dusk lighting, crisp mud and water droplets in 24fps cinema shutter, photorealistic commercial cinematography, no exaggerated speed blur, no text overlays.
  ```

---

### Run 5 — Beat `2C-cab` Albert Hilux Cabin Shortcut (`CUTA-2C-CAB-ALBERT`)
- **Mode:** `Ingredients to Video`
- **Model:** `Veo 3.1` | **Aspect Ratio:** `16:9` | **Cut A Duration Needed:** `5.0000s` (`120 frames`)
- **Ingredients to Upload (Staged & SHA-Verified in `pipeline/02-approved-references/`):**
  1. `1857.jpg` — **PRIMARY ALBERT IDENTITY REFERENCE** (`sha256: fee89d2df9b34c329380ba85649aab98e55773951efb54023dc389041966052f`)
  2. `1862.jpg` — **SECONDARY ALBERT IDENTITY REFERENCE** (`sha256: f4a7e5a7227293724b9251ca6697c045d3b81414fc796a3ea6741a53e824f9ec` — facial/expression cross-reference only; **do NOT adopt its orange jacket**)
  3. Wardrobe frame from `beat5b-hammock.mp4` (`full_hammock_v1_3p5s.jpg` — authoritative commercial wardrobe: tan/ochre quarter-zip pullover + grey/black patterned neck gaiter, bare wrists)
- **Prompt:**
  ```text
  Interior medium close-up from the passenger A-pillar inside a rugged dark Toyota Hilux 4x4 pickup cabin driving calmly along a wet, bumpy pine-mountain trail in steady rain. The exact mature Southeast Asian man shown in the primary and secondary facial reference photos—preserving his exact craniofacial proportions, warm medium-tan complexion, natural skin texture and eye smile lines, and short dark hair with subtle silver-grey at the temples, with no facial beautification or age change—wears the tan/ochre quarter-zip long-sleeve pullover and grey-and-black patterned neck gaiter from the wardrobe reference (no orange jacket, no wristwatch). He steers smoothly and attentively with relaxed 5-finger hands on the rugged dark Toyota steering wheel. Gentle cab motion over wet gravel, windshield wipers sweeping rain, misty slate-blue pine trees passing outside at a comfortable overland pace. Calm, authentic, unposed enjoyment—no exaggerated grin, no forced hand gestures, photorealistic 24fps cinema lens.
  ```

---

### Optional Run 6 (Only If `7Cs6X.mp4` Fallback Is Declined) — Beat `2A` Porsche 992 Cockpit (`CUTA-2A-UPGRADE`)
- **Mode:** `Ingredients to Video`
- **Model:** `Veo 3.1` | **Aspect Ratio:** `16:9` | **Cut A Duration Needed:** `4.0000s` (`96 frames`)
- **Ingredients to Upload:** `1798467116826.jpg`
- **Prompt:**
  ```text
  Over-the-shoulder interior cockpit shot inside a left-hand-drive Miami Blue Porsche 911 Turbo S (992) driving briskly up a rain-soaked misty mountain canyon highway at slate-blue storm dusk. Miami Blue side mirror visible outside the left window, modern Porsche 992 steering wheel and Sport Chrono dash clock, windshield wipers sweeping heavy rain. Through the wet windshield, a gloss white Lamborghini Huracán Performante with glowing red Y-shaped taillights and rear wing carves into the mountain curve ahead through fine tire spray. Anonymous driver seen only from behind the shoulder in a dark jacket, natural interior cabin contrast, 24fps photorealistic automotive commercial cinematography.
  ```
