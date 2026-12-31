> **HISTORICAL LOG — DO NOT GENERATE FROM THIS FILE.** Superseded by the master prompt bible [`flow-prompt-pack-cut-a.md`](flow-prompt-pack-cut-a.md). Kept only as a record of the prompt and settings used or planned at the time. Source of truth: [`CHIEF_OF_STAFF.md`](../../CHIEF_OF_STAFF.md).

# Mission 06 (Queued Next on `2C-ext` QC Pass) — Beat `3A` (`CUTA-3A-SUMMIT v01`)

**Production ID:** `CUTA-3A-SUMMIT`  
**Beat:** `3A` (Three-Vehicle Summit Reunion — Replacing Disqualified F-150 `beat3-rear.mp4`)  
**Cut A Placement:** Frames `749–880` (`132 frames` = `5.5000s` @ `24/1 fps`, `31.2083s–36.7083s`)  
**Immediately Follows:** `Beat 2C-cab v3` (Albert Hilux interior shortcut)  
**Immediately Precedes:** `Beat 3B v3` (Albert hammock under Hilux awning, `cutA_10_beat3B-v3_decal-cleaned_graded_132f_1080p24.mp4`)  
**Gate Status:** **QUEUED — DO NOT EXECUTE UNTIL `2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4` PASSES 10-POINT VISUAL QC**  
**Planned Model & Cost:** `Omni 1.2 Flash` · `Video → Ingredients` · `16:9` · `x1` output (`24 credits` + `0`-credit `1080p` upscale; `780 → 756` credits remaining)  
**Target Export Filename:** `3A_summit-reunion_omni-1.2-flash_v01.mp4`

---

## 1. Pre-Flight Configuration Checklist

| Parameter | Required Setting | Verification Rule |
|---|---|---|
| **Flow Agent** | **`OFF`** | Direct manual video generator bar active |
| **Mode** | **`Video → Ingredients`** | Differentiates summit overlook arrival from Beat `0A`'s highway double-yellow starting line |
| **Aspect Ratio / Duration** | **`16:9` (`720p, 8 Sec` → `1080p` Upscale)** | Yields `192` frames so the cleanest `132`-frame (`5.5000s`) push-in window can be conformed |
| **Model** | **`Omni 1.2 Flash`** | Verify `24` credit badge (`780 → 756` remaining) |
| **Output Count** | **`x1` (Single Output Only)** | Zero retries without Director review |
| **Ingredient 1 (First Attached)** | **`2456.png`** *(or high-res `file_00000000c844920782790190d80c31b3.png` if uploaded to Flow Library)* | Anchors all 3 canonical vehicles in exact LEFT / CENTER / RIGHT geography (`EVE` 992 LEFT, blank-mount white Huracán CENTER, charcoal-green topo-wrapped Hilux pop-up camper RIGHT) |
| **Ingredient 2 (Second Attached)** | **`1798467263955.jpg`** *(already in Flow Project Library)* | Anchors slate-blue misty pine-ridge summit sea-of-clouds atmosphere |

---

## 2. Prepared Studio Prompt (`Omni 1.2 Flash` Single-Take Triple-Vehicle Summit Lock)

```text
Continuous, unbroken single-take slow dolly push-in shot in a single scene with no scene cuts. Use the exact three vehicles and left-to-right staging order from the first reference image, parked side by side facing away from the camera at an open rain-drenched gravel and dark-stone mountain summit overlook above a sea of drifting slate-blue clouds and misty pine ridges from the second reference image—do not place them on a painted double-yellow highway. On the left is the parked Miami Blue Porsche 911 Turbo S (992) with full-width red rear lightbar, black wheels, and crisp rear license plate reading EVE; in the center is the parked gloss white Lamborghini Huracán Performante with fixed carbon rear wing, glowing red Y-shaped taillights, and a completely blank matte-black rear license plate mount with zero characters; on the right is the parked dark charcoal-green Toyota Hilux double-cab overland pickup with matte dark topographic contour vinyl wrap, bed-rack-mounted black pop-up camper tent box, snorkel, red rear shackles, and HILUX tailgate script (no Ford Raptor). All three vehicles hold completely stationary with engines settling after arrival as steady mountain rain falls, faint warm exhaust vapor dissipates into the cold air, and restrained ruby-red taillight reflections shimmer across wet dark summit gravel and shallow puddles. Smooth, unhurried 50mm anamorphic cinema dolly push-in at 24fps, natural overcast slate-blue storm dusk lighting, photorealistic commercial cinematography, no people walking outside, no extra vehicles, no text or UI overlays.
```
