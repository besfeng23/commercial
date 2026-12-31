> **HISTORICAL LOG — DO NOT GENERATE FROM THIS FILE.** Superseded by the master prompt bible [`flow-prompt-pack-cut-a.md`](flow-prompt-pack-cut-a.md). Kept only as a record of the prompt and settings used or planned at the time. Source of truth: [`CHIEF_OF_STAFF.md`](../../CHIEF_OF_STAFF.md).

# Mission 05 — Authorized Single Flow Execution: Beat `2C-ext` (`CUTA-2C-EXT-STONE v01`)

**Production ID:** `CUTA-2C-EXT-STONE`  
**Beat:** `2C-ext` (Hilux Stone-Wheel Attack — Tactical Overland Shortcut Contrast)  
**Cut A Placement:** Frames `552–628` (`77 frames` = `3.2083s` @ `24/1 fps`, `23.0000s–26.2083s`)  
**Immediately Follows:** `Beat 2B v3` (`huracan-cockpit.mp4`, enclosed high-RPM Huracán V10 on wet tarmac)  
**Immediately Precedes:** `Beat 2C-cab v3` (Albert calm interior cabin close-up on the wet pine trail)  
**Authorized Model & Cost:** `Omni 1.2 Flash` · `Video → Ingredients` · `16:9` · `x1` output (`24 credits` + `0`-credit `1080p` upscale; `966 → 942` credits remaining)  
**Target Export Filename:** `2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4`

---

## 1. Pre-Flight Configuration Checklist (Hard Stop If Any Setting Differs)

| Parameter | Required Setting | Verification Rule |
|---|---|---|
| **Flow Agent** | **`OFF`** | Direct manual video generator bar active |
| **Mode** | **`Video → Ingredients`** | Do **NOT** use `Frames to Video` (shot must open directly on the pine-forest rock trail, not on the 3-car highway plate) |
| **Aspect Ratio / Duration** | **`16:9` (`720p, 8 Sec` → `1080p` Upscale)** | Free `0`-credit `1080p` upscale (`1920×1080`, `24/1 fps`, `192f`) |
| **Model** | **`Omni 1.2 Flash`** | Verify `24` credit badge before clicking Start |
| **Output Count** | **`x1` (Single Output Only)** | Zero retries or multi-output batches without new Director sign-off |
| **Ingredient 1 (First Attached)** | **`2456.png`** *(already in Flow Project Library)* | SHA-256 `75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9` (or `2456_highres_c2f0bb6.png`, SHA-256 `d288a93b39ad35443cdd132f74217af930e53d6511151ef882a6a8c84bc7f8c4`) — anchors exact dark charcoal-green topo-wrapped Toyota Hilux + black pop-up camper + snorkel |
| **Ingredient 2 (Second Attached)** | **`1798467263955.jpg`** *(already in Flow Project Library)* | SHA-256 `f1d059a14099d55cd74d55659039ccade9ac86972180d1cc12467ca9bbe9cc18` — anchors slate-blue storm dusk lighting, mist, and wet pine-mountain atmosphere |

---

## 2. Locked Studio Prompt (`Omni 1.2 Flash` Natural-Language Reference Binding)

> **Why this structure:** Prepending `"Continuous, unbroken single-take ... in a single scene with no scene cuts."` suppressed `Omni 1.2 Flash` auto-editing completely in Test 01 (`0` cuts across `192` frames, `YDIF_max = 7.17`). Explicit natural-language binding (`first reference image`, `second reference image`) isolates **only** the Toyota Hilux from the 3-car plate while keeping the windshield dark/rain-beaded so no unanchored driver face appears before Albert's `2C-cab` close-up.

```text
Continuous, unbroken single-take low-angle automotive tracking shot in a single scene with no scene cuts. Use only the dark charcoal-green Toyota Hilux double-cab overland pickup on the right side of the first reference image—preserving its exact matte dark topographic contour vinyl wrap, bed-rack-mounted black pop-up camper tent box with white mountain emblem, right-side raised air-intake snorkel, black off-road alloy wheels, and knobby all-terrain tires—and match the slate-blue storm dusk overcast lighting, drifting pine-forest mist, and steady mountain rain from the second reference image; do not include the blue Porsche or white Lamborghini, and do not begin on a paved highway. Framed from a stabilized low Russian-Arm cinema camera at tire-and-fender height on a 50mm anamorphic prime lens, tracking backward and slightly alongside the Hilux's front-left three-quarter profile as it crawls deliberately at a composed overland trail pace across wet jagged dark slate rocks and splashes cleanly through a shallow muddy rainwater puddle on a narrow misty pine-forest mountain shortcut trail. Heavy knobby tires flex realistically as they grip wet stone, front coil suspension compresses and rebounds with authentic mechanical weight, and crisp cold water and mud droplets kick off the treads at natural 24fps 180-degree cinema shutter. Wet sheen on the dark charcoal-green topographic body panels, warm low-beam headlights cutting softly through rain mist, dark rain-beaded windshield reflecting pine trees so the driver remains silhouetted inside the cab, natural overcast storm contrast, zero slow-motion ramping, no Ford Raptor grille, no text, logos, or UI overlays.
```

---

## 3. 10-Point Studio QC Acceptance Rubric (`scripts/qc_beat2C_ext.py`)

1. **Toyota Hilux Identity & Anti-Raptor Check:** Unmistakable Toyota Hilux double-cab front/side geometry, matte dark charcoal-green topographic contour wrap, raised snorkel, and black bed-rack pop-up camper tent box; **zero** drift to Ford F-150 Raptor grille/amber marker lights.
2. **Solo Vehicle Isolation:** Zero stray Porsche, Lamborghini, or traffic vehicles on the forest trail.
3. **Tire & Suspension Physics:** Realistic sidewall load, wheel rotation locked to ground speed (no ice-skating or backward spin), believable coil compression over wet slate rock and puddle splash.
4. **Composed Overland Pace (Narrative Restraint):** Deliberate, capable trail crawl (`~15–25 km/h`), **not** an aggressive trophy-truck jump or race stunt.
5. **Driver Silhouette Continuity:** Dark rain-beaded windshield reflection with no conflicting close-up face prior to Albert's `Beat 2C-cab` cut.
6. **Single-Take Integrity:** Zero internal `Omni 1.2 Flash` auto-edits (`YDIF < 22.0` across the selected `77-frame` / `3.2083s` window).
7. **Camera Stability:** Grounded low-angle gimbal / Russian-Arm tracking without erratic handheld shake or unmotivated zoom.
8. **Storm Color & Exposure Continuity:** Slate-blue overcast storm dusk matching `Beat 2B` (`YAVG=57.14`) and `Beat 3B` (`YAVG=56.38`) within conformable range (`target YAVG ~57–59`, `UAVG ~135–139`).
9. **Broadcast Technical Spec:** Exported at `1920×1080` (`16:9`), `24/1 fps`, `yuv420p`, free of UI chrome or watermarks.
10. **77-Frame (`3.2083s`) Clean Cut Window:** At least `77` contiguous artifact-free frames containing crisp rock compression + puddle splash to sync directly with sound cue `SND-07`.
