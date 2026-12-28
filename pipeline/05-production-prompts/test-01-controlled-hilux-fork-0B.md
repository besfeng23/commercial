# Controlled Google Flow Generation Test 01 — Final Review Configuration (Mission 03)

**Status:** **FINAL CONFIGURATION PRESENTED FOR OWNER REVIEW (`0 credits spent`)**  
**Required References:** **`2 of 2 STAGED & SHA-256 VERIFIED`** (`2455.png` + `1798467263955.jpg`)  
**Remaining Pre-Spend Gate:** Signed-in **Google Flow Desktop session** (to confirm live per-clip credit badge) + explicit owner authorization to execute the single Test 01 generation.

---

## 1. Mission 03 Pre-Generation Gate Revalidation

| Gate # | Pre-Condition | Mission 03 Status | Verified Evidence |
|---:|---|---|---|
| **1** | **Mandatory reference images staged & verified** | **`PASS (2 of 2 Verified)`** | • **Ingredient 1 (`pipeline/02-approved-references/2455.png`):** `1,012,046 B`, `PNG` `1024×576` (`16:9` `rgb24`), `sha256: 75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9`, unfiltered Git blob `7ab6ab2e0125887bfeffaf15ac49e24f7edb6185`. Passes `7/7` `approved-frames.md` visual checks (`EVE` Miami Blue 992 LEFT, white Huracán blank mount CENTER, charcoal-green `HILUX` topo-wrapped pop-up camper RIGHT).<br>• **Ingredient 2 (`1798467263955.jpg`):** `778,508 B`, `JPEG` `2720×1530` (`16:9`), `sha256: f1d059a14099d55cd74d55659039ccade9ac86972180d1cc12467ca9bbe9cc18`, Git blob `5db2fcb39356de8b649930ae5f08c19a76504ab3`. |
| **2** | **Vehicle identity & design details verified from `2455.png`** | **`PASS`** | Direct inspection of staged `2455.png` confirms exact Hilux visual markers now incorporated verbatim into the prompt: **dark charcoal-green double-cab, embossed center `HILUX` tailgate script, matte topographic contour wrap across fenders/tailgate, bed-rack-mounted black pop-up overland camper with triangular mountain side emblem, snorkel, red rear recovery shackles, and knobby all-terrain tires**. |
| **3** | **Prompt & negative constraints finalized** | **`PASS`** | Final prompt refined in §2 below with exact `2455.png` Hilux pop-up camper details and hard negative exclusions. |
| **4** | **Signed-in Flow Desktop session & live credit cost** | **`GATED ON DESKTOP SESSION + OWNER SIGN-OFF`** | • **Google AI Pro Plan Entitlement (Verified on `flow.google.com/about`):** `50 daily Google Flow credits + 1,000 monthly credits`.<br>• **Live Session State:** This workspace runs inside Antigravity's remote Linux VM (`jetski_remote_agents_3p_devbox`), which has no access to your desktop browser cookies and cannot complete interactive `accounts.google.com` sign-in. Consequently, the **live remaining credit balance** and **exact per-clip credit badge** on the Flow Generate button must be read inside your signed-in **Antigravity Desktop** (or desktop Chrome) Flow session immediately prior to clicking Generate. |

---

## 2. Final Controlled Test 01 Configuration (Presented for Review)

| Parameter | Locked Value |
|---|---|
| **Shot ID & Cut A Slot** | `CUTA-0B-FORK` — Beat `0B` (`f192–f263`, `08.0000–11.0000s`, `72 frames` = `3.0000s` @ `24fps`) |
| **Platform** | Google Flow Web Studio (`https://flow.google.com`) |
| **Generation Mode** | **`Ingredients to Video`** |
| **Model** | **`Veo 3.1`** *(primary high-consistency model; do NOT use Lite for multi-vehicle continuity test)* |
| **Aspect Ratio** | **`16:9` Widescreen** |
| **Outputs / Batch Count** | **`1` single clip** *(strictly disable 2x/4x batch generation to conserve credits)* |
| **Export / Upscale Setting** | Download native clip + run Flow **`1080p` video upscale** (included in Google AI Pro) |
| **Ingredient Input 1** | `pipeline/02-approved-references/2455.png` (`sha256: 75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9`) |
| **Ingredient Input 2** | `1798467263955.jpg` (`sha256: f1d059a14099d55cd74d55659039ccade9ac86972180d1cc12467ca9bbe9cc18`) |
| **Target Save Path** | `pipeline/03-ai-generated-footage/0B_fork-split_veo-3.1_v01.mp4` (+ `.meta.json` sidecar) |

### Final Reviewed Positive Prompt (Updated with Verified `2455.png` Hilux Markers)
```text
High-angle cinematic drone shot over a rain-drenched mountain pass Y-junction at slate-blue storm dusk, misty pine forest canyon, steady rain, 24fps anamorphic cinema look. Three vehicles approach the fork together from the bottom of frame matching the reference vehicles: a Miami Blue Porsche 911 Turbo S (992) with full-width red rear lightbar and EVE rear plate, and a gloss white Lamborghini Huracán Performante with fixed rear wing, red Y-taillights, and blank matte-black rear plate mount stay together on the curving wet paved two-lane highway branching left uphill through fine road spray. Meanwhile, the dark charcoal-green Toyota Hilux double-cab overland pickup—featuring its matte dark topographic contour wrap, bed-rack-mounted black pop-up camper tent box, snorkel, and knobby all-terrain tires—deliberately and smoothly steers right onto a rugged wet gravel and rock mountain trail through the pines. Composed, unhurried route choice—no skidding, no racing, no extra traffic, restrained ruby taillight reflections on wet asphalt and puddles, natural overcast storm contrast, clean 16:9 cinema frame with no text or UI overlays.
```

### Final Negative Constraints / Disqualification Triggers
- No Ford F-150 Raptor body, no square C-clamp Ford taillights, no missing black pop-up camper box, and no missing matte topographic wrap on the Toyota Hilux.
- No white rear license plate or characters (`EIVE`/`EVE`) on the white Huracán Performante's blank matte-black mount.
- Strictly 3 vehicles total (no civilian traffic, no vehicle duplication or disappearance).
- No aggressive drift/stunt overtake, no sunny/golden-hour sky, no neon cyberpunk saturation, no watermarks or UI chrome.

---

## 3. Exact Execution & Post-Generation QC Steps Upon Approval

1. In your signed-in **Antigravity Desktop** or desktop browser session at `https://flow.google.com`, confirm the displayed single-clip `Veo 3.1` credit cost against your Google AI Pro allowance (`50 daily + 1,000 monthly`).
2. Upload `2455.png` + `1798467263955.jpg`, set **`Ingredients to Video` · `Veo 3.1` · `16:9` · `1` clip**, paste the final prompt above, and generate **one** clip.
3. Download as `1080p` MP4 to `pipeline/03-ai-generated-footage/0B_fork-split_veo-3.1_v01.mp4` (or attach in chat) and run:
   ```bash
   python3 scripts/generate_media_qc.py pipeline/03-ai-generated-footage
   ```
4. Score all 10 criteria below (`PASS`/`FAIL`) before spending any further credits on Runs 2–5:

| # | Criterion | Pass Condition |
|---:|---|---|
| 1 | **Vehicle Count** | Exactly 3 vehicles throughout clip |
| 2 | **Porsche Identity** | Miami Blue 992 silhouette, full-width red rear lightbar, `EVE` rear plate |
| 3 | **Huracán Identity** | Gloss white Performante w/ rear wing, Y-taillights, blank matte-black rear mount |
| 4 | **Hilux Identity** | Dark charcoal-green Toyota Hilux w/ black pop-up camper box, snorkel & matte topo wrap |
| 5 | **Route Choice Clarity** | Supercars clearly stay on left paved climb; Hilux clearly takes right gravel shortcut |
| 6 | **Tone / Pacing** | Deliberate, composed overland turnoff (not a race or drift stunt) |
| 7 | **Weather & Grade** | Slate-blue storm dusk, pine mist, wet road, restrained ruby reflections (`YAVG ~58–62`) |
| 8 | **Usable Window** | Clean continuous `≥ 3.000s` (`72 frames` @ `24fps`) segment |
| 9 | **Technical Output** | Clean `16:9` (`1920×1080`) `24fps` progressive MP4 without UI chrome or watermarks |
| 10 | **Cut Compatibility** | Cuts cleanly out of `Beat 0 v13` and into `rear-lock.mp4` (`Beat 1 v10`) |
