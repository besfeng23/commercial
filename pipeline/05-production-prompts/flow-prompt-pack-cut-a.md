# Master Prompt Bible — Euroblend Cut A (Google Flow)

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../../CHIEF_OF_STAFF.md) wins on authority, gates, model policy and kill rules. [`production/creative-brief-and-audience.md`](../../production/creative-brief-and-audience.md) wins on story, hook, payoff and chronology once approved. This file is the **only** source of generation prompts for Cut A.

**Status:** Rewritten after the Gemini Neon audit of commit `9779033`. Prompts use physical camera, lens, light and motion description. Style filler words and negative phrasing ("no X", "zero X", "without X") are removed from prompt text, because naming an unwanted object can pull it into the shot.
**Historical prompt files (do not generate from them):** [`test-01-controlled-hilux-fork-0B.md`](test-01-controlled-hilux-fork-0B.md), [`mission-05-beat-2C-ext-hilux-stone.md`](mission-05-beat-2C-ext-hilux-stone.md), [`mission-06-beat-3A-summit-reunion.md`](mission-06-beat-3A-summit-reunion.md).

---

## 1. Model lock — decision for Mark

| Source | Says |
|---|---|
| `test-01-controlled-hilux-fork-0B.md` Rule 4, the previous version of this pack, and `pipeline/06-shot-specifications/cut-a-shot-classification-and-specs.md` | Veo 3.1 only; switching to Omni 1.2 Flash prohibited |
| `mission-04-test01-execution-log.md`, mission-05, mission-06, the EDL CSV, both `.meta.json` sidecars | Beat 0B and Beat 2C-ext were generated with **Omni 1.2 Flash**; 3A, 2C-cab and 0A were planned on Omni 1.2 Flash (720p render, Flow 1080p upscale) |

**Recommended default (pending Mark): Veo 3.1 for hero shots** — shots with a human face (2C-cab), the product, and the three-vehicle staging and summit (0A, 3A). Omni 1.2 Flash only for motion tests that will not enter a delivered cut. Until Mark decides, do not start a new hero generation.

Each prompt below states the model line as `MODEL: <locked model>`. Fill it with Mark's decision.

---

## 2. Rules for every run

1. **Gate 2 first.** Generate hi-res keyframe stills for the shot, put all shots' stills on one contact sheet, and get approval before animating. Animate from the approved still (Frames to Video) or with the approved still attached as an ingredient.
2. **Gate 1 for real people.** A shot showing the Hilux driver needs `1857.jpg` and `1862.jpg` on disk, hash-verified and attached. If either is missing, fail closed. Never write a real person's name in a prompt.
3. **Accounts.** Run only in Mark's signed-in Google Flow account in the browser. If signed out, stop and ask.
4. **One output per run.** Record displayed credit cost and balance before and after. Stay within the per-shot cap and retry limit in `CHIEF_OF_STAFF.md` §4.3.
5. **Export 1080p** and record the true rendered resolution before any upscale. A clip rendered below 1920×1080 and upscaled is flagged for the upscale-softness check.
6. **Audio.** Every Flow clip arrives with generated audio. **All raw AI audio is muted on import (−inf dB).** The AUDIO line in each prompt only describes the sound the edit will build from real recordings.
7. **Beat 0 v13 is locked.** Never send it to Flow.
8. **Blacklist.** Never include the blacklisted number recorded in the owner's private rules in a prompt, filename or slate.
9. **Face holds.** Never hold a generated face in close-up longer than 3.0 s unbroken; intercut a hands-on-wheel, dash or mirror insert.
10. After download, run the shot QC, inspect every frame, and open the submission with the 5-item Defect Report.

---

## 3. Reference inputs

| Ref | File | Role | Notes |
|---|---|---|---|
| Three-vehicle plate (official for new generation) | `pipeline/02-approved-references/2456_highres_c2f0bb6.png` | Porsche LEFT / white Huracán CENTER / topo Hilux camper RIGHT | 1672×941, SHA-256 `d288a93b39ad35443cdd132f74217af930e53d6511151ef882a6a8c84bc7f8c4`. Gitignored. |
| Three-vehicle plate (lower-res copy) | `2455.png` = Flow-library `2456.png` | Same composition | 1024×576, SHA-256 `75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9`. Same bytes under both names. Use only if the high-res file is unavailable. |
| Canyon environment | `1798467263955.jpg` (repo root) | Wet pine-canyon road, slate-blue storm dusk | 2720×1530 |
| Two-car rear three-quarter | `1798467116826.jpg` (repo root) | Porsche + Huracán detail | 2720×1530 |
| Hilux driver, primary face | `pipeline/02-approved-references/1857.jpg` | Identity | 1024×576, gitignored, private |
| Hilux driver, secondary face | `pipeline/02-approved-references/1862.jpg` | Identity cross-angle | 1024×576, gitignored, private. **Stored rotated 90° counter-clockwise.** Wardrobe in this photo (bright orange jacket) is not the commercial wardrobe. |
| Hilux driver, wardrobe | Frame from `beat5b-hammock.mp4` (`full_hammock_v1_3p5s.jpg`) | Tan/ochre quarter-zip, grey/black patterned neck gaiter, bare wrists | Root MP4 is tracked |

### 3.1 Mandatory pre-upload orientation check for `1862.jpg`

1. Read the stored orientation: `python3 -c "from PIL import Image; im=Image.open('pipeline/02-approved-references/1862.jpg'); print(im.size, im.getexif().get(274))"`
2. Make an upright derivative **without touching the original**: `python3 -c "from PIL import Image, ImageOps; ImageOps.exif_transpose(Image.open('pipeline/02-approved-references/1862.jpg')).rotate(-90, expand=True).save('pipeline/02-approved-references/1862_upright_upload.jpg', quality=95)"` — if the file already displays upright through its EXIF orientation tag, use `ImageOps.exif_transpose` only.
3. Look at the derivative before upload and confirm the face is upright.
4. Upload the upright derivative, never a sideways image. Check the Flow ingredient thumbnail shows the face upright before generating.
5. Keep the derivative gitignored and private, like the original.

---

## 4. Shot prompts

Each block is copy-pasteable. Attach the listed inputs in the listed order.

### 4.1 Beat 0A — Starting-line hold and roll-off (`CUTA-0A-LAUNCH`, 84 f)

- **Mode:** Frames to Video (first frame = approved 0A keyframe still derived from `2456_highres_c2f0bb6.png`)
- **MODEL:** `<locked model>` | **Aspect:** 16:9 | **Export:** 1080p
- **Inputs:** approved 0A keyframe still
- **Prompt:**
  ```text
  Continuous single-take live-action shot from the exact first frame, 35mm anamorphic prime at 24fps with natural 180-degree shutter blur and subtle organic film grain. Cold mountain rain beads across rough dark wet asphalt while low mist drifts past the pine ridge behind the three parked vehicles. Exhaust vapor curls naturally from the twin tips of the left Miami Blue Porsche 911 Turbo S (EVE plate), center white Lamborghini Huracán Performante (blank matte-black mount), and right dark charcoal-green topographic-wrapped Toyota Hilux pop-up camper; wet taillights cast soft broken reflections on uneven tarmac. After a quiet 2-second hold where only falling rain, wind-blown mist, and idling exhaust move, brake lights release in staggered beats—the Porsche and Huracán creep forward first, tires parting standing water, followed a half-second later by the Hilux rolling forward with heavy suspension settle. Locked low tripod height, flat overcast dusk exposure, real shadow texture in the wet shoulders.
  ```
- **AUDIO (built in the edit; raw AI audio muted on import):** three distinct idles panned left/center/right, steady rain, tire-water break as each car rolls.
- **Accept only if:** all three vehicles keep their identity and LEFT/CENTER/RIGHT order; EVE legible; Huracán mount blank; Hilux keeps topo wrap and pop-up camper; wheels rotate with travel; rain and mist keep moving during the hold.

### 4.2 Beat 0B — Fork split (`CUTA-0B-FORK`, 72 f) — existing locked take

The existing Omni 1.2 Flash take (`0B_fork-split_omni-1.2-flash_v01.mp4`, source f72–f143) is locked by the director. Use this prompt only if Mark orders a re-generation.

- **Mode:** Ingredients to Video
- **MODEL:** `<locked model>` | **Aspect:** 16:9 | **Export:** 1080p
- **Inputs:** 1) `2456_highres_c2f0bb6.png` 2) `1798467263955.jpg`
- **Prompt:**
  ```text
  Continuous unbroken high-angle aerial tracking shot from a gyro-stabilized chase camera descending through damp pine mist, 40mm spherical cinema lens at 24fps with natural shutter blur and fine rain streaks crossing foreground air. Three vehicles approach a rain-slick mountain Y-junction cut into dark wet granite and dripping conifers: the Miami Blue Porsche 911 Turbo S and gloss white Lamborghini Huracán Performante hold brisk pace along the banking left asphalt highway, throwing fine misty wake off rear tires, while the dark charcoal-green topographic-wrapped Toyota Hilux pop-up camper slows with a brief amber turn-signal flash and turns deliberately right onto a rutted wet slate-and-mud forest track. Mist drifts steadily across the canopy below, puddles ripple under steady rain, headlights and red taillights reflect unevenly on wet stone and tarmac, muted slate-blue overcast storm dusk.
  ```
- **AUDIO (built in the edit; raw AI audio muted on import):** supercars pan toward the left paved road; Hilux diesel and wet gravel pull right; indicator click.
- **Accept only if:** exactly three vehicles; the split reads within 3 s; mist and clouds move; Hilux stays a Toyota Hilux with camper and topo wrap.

### 4.3 Beat 2A — Porsche 992 cockpit, true 1080p (`CUTA-2A-UPGRADE`, 96 f) — required replacement

`7Cs6X.mp4` (752×416) is **dropped from the plan**. Its 2.6× upscale to 1080p fails the resolution floor. Beat 2A needs a new shot rendered at 1080p (or cut from a native 1080p-or-higher source).

- **Mode:** Ingredients to Video, from an approved 2A keyframe still
- **MODEL:** `<locked model>` | **Aspect:** 16:9 | **Export:** 1080p native
- **Inputs:** 1) approved 2A keyframe still 2) `1798467116826.jpg`
- **Prompt:**
  ```text
  Continuous single-take interior shot from the rear passenger side of a left-hand-drive Miami Blue Porsche 911 Turbo S (992) climbing a wet mountain highway in steady rain, 35mm cinema prime at 24fps with natural shutter blur and fine film grain. The driver is seen from behind the right shoulder in a dark plain jacket, left hand steady on the 992 GT Sport steering wheel, the centered Sport Chrono clock and five-pod instrument cluster with central analog tachometer visible on the dash. Rain runs across the windshield while the wipers sweep in a steady rhythm, and the Miami Blue driver-side mirror shows rain streaks outside the left window. Through the wet glass ahead, the gloss white Lamborghini Huracán Performante with fixed rear wing and red Y-shaped taillights follows the curve through fine road spray. Muted slate-blue overcast dusk light, soft reflections on dark leather, gentle body movement over the wet road.
  ```
- **AUDIO (built in the edit; raw AI audio muted on import):** cabin-muffled flat-six, wiper sweeps on the blade reversals, rain on glass.
- **Rival-driver continuity:** the Porsche driver is not the Hilux driver. Keep the driver anonymous from behind unless Mark approves a driver reference. See `production/continuity-bible.md`.
- **Accept only if:** native 1080p; 992 cockpit (not an older amber-gauge dash); Miami Blue mirror; Huracán visible ahead; driver is not the Hilux driver; wipers and rain move.

### 4.4 Beat 2C-ext — Hilux stone crawl (`CUTA-2C-EXT-STONE`, 77 f) — existing conditional-pass take

The existing Omni 1.2 Flash take is conformed and awaits director sign-off. Use this prompt only for an ordered re-generation.

- **Mode:** Ingredients to Video
- **MODEL:** `<locked model>` | **Aspect:** 16:9 | **Export:** 1080p
- **Inputs:** 1) `2456_highres_c2f0bb6.png` 2) `1798467263955.jpg`
- **Prompt:**
  ```text
  Continuous single-take low tracking shot filmed from a damp track-side camera arm two feet above wet slate rocks, 50mm anamorphic lens at 24fps with natural 180-degree shutter blur and subtle mechanical micro-vibration from the uneven trail. Isolate only the dark charcoal-green Toyota Hilux double-cab overland pickup from the right side of the first reference image—keeping its matte topographic contour wrap, black bed-rack pop-up camper box, right-side snorkel, and black alloys—moving through the rain-drenched slate-blue pine forest light of the second reference image. Framed tight on the front-left three-quarter wheel arch and suspension as the truck climbs at a measured trail crawl over slick dark mountain shale and drops into a muddy rainwater hollow. Tire sidewalls compress visibly over rock edges, coil suspension rebounds with heavy real-world damping, cold muddy water shears off the deep knobby tread in sharp asymmetrical droplets, warm low beams cut softly through falling rain, and heavy raindrops streak the dark tinted windshield.
  ```
- **AUDIO (built in the edit; raw AI audio muted on import):** low diesel torque, tire-on-wet-stone crunch, suspension, puddle splash.
- **Accept only if:** Hilux identity, topo wrap, camper and snorkel hold; only the Hilux is on the trail; tires grip and rotate with travel; suspension reacts to rocks.

### 4.5 Beat 2C-cab — Hilux driver on the shortcut (`CUTA-2C-CAB-ALBERT`, 120 f)

- **Gate 1:** `1857.jpg` and `1862.jpg` must be on disk, hash-verified and attached; `1862.jpg` passes the §3.1 orientation check. Otherwise fail closed.
- **Gate 2:** approved keyframe still of the driver in the cab, checked side-by-side against both photos.
- **Mode:** Ingredients to Video / Frames to Video from the approved still
- **MODEL:** `<locked model>` (recommended Veo 3.1) | **Aspect:** 16:9 | **Export:** 1080p
- **Inputs:** 1) `1857.jpg` 2) upright `1862` derivative 3) wardrobe frame from `beat5b-hammock.mp4` 4) approved keyframe still
- **Prompt:**
  ```text
  Continuous single-take documentary-style interior shot mounted inside the passenger door pillar of a dark utilitarian Toyota Hilux pickup moving slowly along a bumpy wet mountain trail, 35mm cinema prime at 24fps, soft overcast window light and gentle vehicle jolt over gravel. The exact real man from the facial references—natural skin pores, subtle crow's-feet, weathered warm tan complexion, short dark hair graying slightly at the temples—wears the weathered tan-ochre quarter-zip pullover and charcoal-patterned neck gaiter from the wardrobe reference, bare wrists resting naturally on the dark textured Toyota steering wheel. Rain beads and streaks down the side glass as wipers thump steadily across the windshield, casting shifting damp shadows across his cheek and shoulder while dark wet pines pass outside. His eyes scan the muddy trail ahead with quiet ease, a slight natural relaxation at the corners of his mouth as the cab gently pitches over stone; faint warm dashboard glow on his sleeves, authentic 35mm film grain, natural overcast light.
  ```
- **AUDIO (built in the edit; raw AI audio muted on import):** rain on the cab roof, soft diesel hum, wipers; diegetic stereo music only per the audio brief's rights gate.
- **Edit rule:** the face close-up is on screen no longer than 2.5–3.0 s unbroken; intercut a hands-on-wheel or dash/stereo insert.
- **Accept only if:** Mark confirms the side-by-side likeness; wardrobe matches the hammock footage; wrists bare; hands and wheel coherent; no identity drift across the clip.

### 4.6 Beat 3A — Summit reunion (`CUTA-3A-SUMMIT`, 132 f)

The creative brief proposes a payoff turn (the Hilux driver already settled under the awning when the supercars arrive). If Mark approves that, a new keyframe still and a prompt revision are required before this prompt is used. The prompt below is the current three-vehicle summit reunion.

- **Mode:** Ingredients to Video, from an approved 3A keyframe still
- **MODEL:** `<locked model>` | **Aspect:** 16:9 | **Export:** 1080p
- **Inputs:** 1) `2456_highres_c2f0bb6.png` 2) `1798467263955.jpg`
- **Prompt:**
  ```text
  Continuous single-take wide-to-medium slow dolly push-in across wet dark summit gravel, 50mm anamorphic prime at 24fps, real falling mountain rain and a drifting cloud bank opening onto distant misty pine ridges. Parked side by side facing the cloud valley in the exact left-to-right order of the first reference image: left, the Miami Blue Porsche 911 Turbo S (992) with full-width red lightbar and crisp EVE rear plate; center, the gloss white Lamborghini Huracán Performante with fixed carbon wing and matte-black blank rear recess; right, the dark charcoal-green topographic-wrapped Toyota Hilux double-cab with raised black pop-up camper box, snorkel, and red rear shackles. Engines have just shut off—thin ribbons of warm exhaust vapor curl upward and dissolve in the damp dusk air, water drips off carbon diffusers and mudflaps into dark gravel puddles, taillights dim smoothly from brake glow to soft parking shimmer as low fog rolls steadily across the cliff edge beyond the hoods. Muted slate-blue storm dusk, natural shadow grain.
  ```
- **AUDIO (built in the edit; raw AI audio muted on import):** engines settle, cooling ticks, open summit rain, soft wind.
- **Accept only if:** three vehicles in LEFT/CENTER/RIGHT order; Hilux identity; fog and rain move throughout; plates stable; push-in steady.

### 4.7 Beats covered by existing footage (no generation planned)

| Beat | Source | Note |
|---|---|---|
| 0 v13 | Locked master, missing | Never regenerate |
| 1 v10 | `rear-lock.mp4` | Conform only |
| 2B | `huracan-cockpit.mp4` | Conform only; 1280×720 source, 1.5× upscale — check softness at full screen |
| 3B | `beat5b-hammock.mp4` | Conform only; chronology change proposed in the creative brief |
| 4A | `beat4-pour (2).mp4` | Conform only; hot royal-purple ube |
| 4B | Official logo composite over moving rain plate | Post-production task; not a generation |

---

## 5. Prompt writing rules

- Describe what the camera sees: lens, frame rate, shutter, light direction, weather, surfaces, weight and motion.
- Keep exclusions out of the prompt text. Put them in the acceptance checks, where a reviewer applies them.
- One camera move and one story beat per clip.
- Never include real people's names.
- Never include the blacklisted number recorded in the owner's private rules.
