> **HISTORICAL LOG — DO NOT GENERATE FROM THIS FILE.** Superseded by the master prompt bible [`flow-prompt-pack-cut-a.md`](flow-prompt-pack-cut-a.md). Kept only as a record of the prompt and settings used or planned at the time. Source of truth: [`CHIEF_OF_STAFF.md`](../../CHIEF_OF_STAFF.md).

# Controlled Google Flow Generation Test 01 — Studio-Grade Production Specification (Mission 04)

**Production ID:** `CUTA-0B-FORK` | **Test Version:** `v01` | **Target Export Filename:** `0B_fork-split_veo-3.1_v01.mp4`  
**Cut A Slot:** Beat `0B` · Timeline frames `192–263` (`08.0000–11.0000s`, exact cut duration `3.0000s` = `72 frames` @ `24/1 fps`)  
**Authorization Scope:** Exactly **ONE (`1`)** controlled generation (`Veo 3.1` · `Ingredients to Video` · `16:9` · `1` output · `1080p` export). Zero retries, zero variations, zero model/provider switches.  
**Mission 04 Execution Status (`2026-12-28T21:55:14Z`):** **`BLOCKED AT PRE-GENERATION RULE 1 (NO AUTHENTICATED FLOW SESSION IN REMOTE CLOUD VM) — 0 CREDITS SPENT`**

---

## 1. Mission 04 Pre-Generation Execution Check (`§4` Rules 1–6)

| Rule # | Mandatory Pre-Generation Check | Status (`2026-12-28T21:55:14Z`) | Empirical Evidence |
|---:|---|---|---|
| **1** | **Authenticated Google Flow session available in this Antigravity environment** | **`BLOCKED` (Specific Blocker)** | Navigating directly to `https://flow.google.com/` in this remote Linux cloud VM (`jetski_remote_agents_3p_devbox`) loads the unauthenticated public page (`https://flow.google.com/about`), and clicking **"Create with Google Flow"** redirects to `https://accounts.google.com`, where agent navigation is blocked and interactive user login is unavailable in remote VM conversations. |
| **2** | **Inspect actual live credit badge for this exact generation** | **`UNAVAILABLE IN REMOTE VM`** | Cannot read the live Generate-button credit badge without an authenticated Flow workspace session. Per `§4` (*"Do not generate if the credit cost is unclear... Report the specific blocker instead"*), execution halted safely. |
| **3** | **Report displayed credit cost and remaining balance** | **`UNAVAILABLE IN REMOTE VM`** | Public Google AI Pro tier allowance is `50 daily + 1,000 monthly` Flow credits, but live account balance & single-run cost must be read inside a signed-in local desktop Flow session. |
| **4** | **Confirm selected model is `Veo 3.1`** | **`LOCKED IN SPEC / UI GATED ON LOGIN`** | Strictly locked to `Veo 3.1` (switching to `Veo 3.1 Lite`, `Omni 1.2 Flash`, or another provider is prohibited). |
| **5** | **Confirm `Ingredients to Video`, `16:9`, and `1` output (`1080p` export)** | **`LOCKED IN SPEC / UI GATED ON LOGIN`** | Strictly locked to `Ingredients to Video` · `16:9` · `1` output · `1080p` export (`0B_fork-split_veo-3.1_v01.mp4`). |
| **6** | **Confirm both approved references exist unchanged & SHA-256 verified** | **`PASS` (`2/2` Byte-Exact)** | • `pipeline/02-approved-references/2455.png` — `1,012,046 B`, `sha256: 75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9` (**EXACT MATCH**)<br>• `1798467263955.jpg` — `778,508 B`, `sha256: f1d059a14099d55cd74d55659039ccade9ac86972180d1cc12467ca9bbe9cc18` (**EXACT MATCH**) |

---

## 2. Locked Studio-Grade Commercial Prompt (`CUTA-0B-FORK` · `v01`)

Engineered to meet national broadcast automotive television commercial standards (major-studio aerial cinematography, natural `180°` `24fps` motion blur, realistic wet-surface specular physics, and strict continuity adherence to `2455.png` and `1798467263955.jpg`):

```text
Photorealistic live-action automotive television commercial shot on an ARRI Alexa 35 with anamorphic master prime lens from a stabilized helicopter gimbal at 24fps, natural 180-degree shutter cadence. High-angle establishing view looking down a rain-soaked mountain pass Y-junction in slate-blue storm dusk surrounded by misty pine canyon slopes and steady rainfall. Entering smoothly from lower frame are the three exact reference vehicles: on the left paved lane, the Miami Blue Porsche 911 Turbo S (992) with full-width red rear lightbar, black wheels, and EVE rear plate alongside the gloss white Lamborghini Huracán Performante with fixed carbon rear wing, red Y-taillights, and blank matte-black rear plate mount; both supercars continue smoothly together up the curving wet asphalt highway branching left with fine realistic tire mist. On the right, the dark charcoal-green Toyota Hilux double-cab pickup—with matte dark topographic contour wrap, bed-rack-mounted black pop-up camper tent box, snorkel, and all-terrain tires—smoothly and deliberately steers right onto an unpaved wet dark-gravel and slate-rock mountain trail entering the pines. Natural overcast sky illumination, authentic wet-surface specular reflections and restrained crimson taillight sheen, composed physical suspension and steering geometry, refined commercial color science, zero extra vehicles, zero text or UI overlays.
```

### Non-Negotiable Studio Rejection Criteria (`§1` & `§5`)
- **Reject immediately (and do NOT auto-regenerate without new authorization)** if any frame exhibits:
  1. Plastic/CG-looking paint or terrain textures, artificial glow, fake lens flares, oversaturated neon crimson, or crushed shadow detail.
  2. Warped wheels, deformed A/B/C pillars, undulating body panels, melting roof-tent geometry, or Ford F-150 Raptor drift on the Hilux.
  3. Any license plate characters (`EIVE`/`EVE`) appearing on the white Huracán Performante's blank matte-black rear mount.
  4. Floating tires, impossible turning radii, sliding/ice-skating lateral physics, unmotivated slow motion, or erratic unstabilized camera drift.
  5. Any extra vehicles, people, logos, text, watermarks, or stock-footage visual gimmicks.

---

## 3. Exact Single-Run Desktop Execution & Automated 10-Point Studio QC Procedure

To execute this single authorized generation in an environment with an authenticated Google Flow session:

1. **Open in Local Antigravity Desktop (or Signed-In Desktop Browser at `https://flow.google.com`):**
   - Load workflow **`Ingredients to Video`**, model **`Veo 3.1`**, aspect ratio **`16:9`**, outputs **`1`**.
   - Upload unchanged **`pipeline/02-approved-references/2455.png`** (`75a311b4...`) and **`1798467263955.jpg`** (`f1d059a1...`).
   - Paste the exact §2 prompt above.
   - Verify and record the **displayed credit cost badge** and **remaining credit balance** before clicking Generate **once**.
   - Export at **`1080p`** using exact filename **`0B_fork-split_veo-3.1_v01.mp4`** into `pipeline/03-ai-generated-footage/0B_fork-split_veo-3.1_v01.mp4` (or attach the exported file in this workspace).
2. **Run Automated Technical & Frame-by-Frame Studio QC:**
   ```bash
   python3 scripts/qc_test01_0B_fork.py \
     --credit-cost <displayed_cost> \
     --remaining-credits <remaining_balance> \
     --generated-at "<YYYY-MM-DDTHH:MM:SSZ>"
   ```
   This script preserves `0B_fork-split_veo-3.1_v01.mp4` untouched, records its SHA-256 and `.meta.json` provenance sidecar, extracts dense frame-by-frame inspection sheets, measures exposure/highlight retention (`YAVG`, `YMIN`, `YMAX`), color continuity (`UAVG`, `VAVG`, `SATAVG` vs. `Beat 1 v10`), and frame-to-frame temporal consistency across every decoded frame for the 10-point `PASS` / `CONDITIONAL PASS` / `FAIL` director review.
