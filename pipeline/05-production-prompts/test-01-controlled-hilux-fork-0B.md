# Controlled Google Flow Generation Test 01 — Protocol & Browser Workflow

**Status:** Ready for execution once authenticated local Flow session and `2455.png` are staged (`0 credits spent during Mission 01 reconnaissance`).

---

## 1. Why No Credits Were Spent in the Remote VM Reconnaissance Session

During Mission 01 reconnaissance, Antigravity opened `https://labs.google/fx/tools/flow` (`HTTP 200`, redirecting to `https://flow.google.com/about`). Two hard safety/access gates prevented executing a live generation inside this remote VM sandbox:

1. **Remote Sandbox Authentication Gate:** Clicking **"Create with Google Flow"** routes to `https://accounts.google.com`. In Antigravity's remote cloud VM environment, the built-in sandbox browser is isolated from the user's personal browser cookies and does not support interactive login takeover on `accounts.google.com`. (Additionally, no direct Flow/Gemini API key is injected in the VM environment, and Google AI Pro Flow subscription credits apply specifically to the web studio at `https://flow.google.com`.)
2. **Missing `2455.png` Hilux Continuity Anchor:** None of the 13 repository JPGs depicts the dark charcoal-green topo-wrapped Toyota Hilux pop-up camper, and `beat3-rear.mp4` was proven by full-resolution inspection to contain a rejected **Ford F-150 Raptor** substitution. Running a Hilux generation without `2455.png` as an Ingredient/Frame anchor would burn credits on guaranteed continuity drift.

---

## 2. Reliable Browser-Based Execution Workflow (Zero Extra Subscription Cost)

Choose **Path A** (automated via Local Desktop Antigravity) or **Path B** (manual 3-minute Flow Studio run using this branch's exact prompt + reference kit):

### Path A — Local Desktop Antigravity Browser Automation
1. Open this repository (`besfeng23/commercial`, branch `production/mission-01-reconnaissance`) in **Antigravity Desktop** on your local machine where the Antigravity browser maintains your signed-in Google AI Pro session at `https://flow.google.com`.
2. Drop your exact local `2455.png` (and Albert's primary candid outdoor selfie for Beat `2C-cab`) into `pipeline/02-approved-references/` (protected by `.gitignore` so personal files are never committed).
3. Instruct Antigravity Desktop: *"Execute Controlled Flow Test 01 from `pipeline/05-production-prompts/test-01-controlled-hilux-fork-0B.md` using the signed-in browser, download the single MP4 to `pipeline/03-ai-generated-footage/`, and run `python3 scripts/generate_media_qc.py pipeline/03-ai-generated-footage`."*

### Path B — Direct Signed-In Flow Web Studio + Automated Antigravity QC
1. In your signed-in desktop browser, open `https://flow.google.com` → **New Project**.
2. Select **Ingredients to Video**, model **`Veo 3.1`**, aspect ratio **`16:9`**, **single output (`1` clip — do not generate 4x batch variations)**.
3. Upload **`2455.png`** (from your local archive) + **`1798467263955.jpg`** (from repo root).
4. Paste the exact **Run 1 (`CUTA-0B-FORK`)** prompt below, generate **one** clip, upscale/download as `1080p` MP4, and drop/upload it as `pipeline/03-ai-generated-footage/0B_fork-split_veo-3.1_v01.mp4` (or attach it in this remote Antigravity chat).
5. Antigravity immediately runs `scripts/generate_media_qc.py`, builds the timecode-burned contact sheet, and grades it against the 10-point scorecard below.

---

## 3. Controlled Test 01 Specification (`CUTA-0B-FORK` — Beat `0B` Y-Junction Split)

**Why Beat `0B` is the optimal Test 01 shot:**
- Tests **all three canonical vehicles simultaneously** in motion (Miami Blue Porsche 992, white Lamborghini Huracán Performante, and dark charcoal-green topo-wrapped Toyota Hilux pop-up camper) using `2455.png` + `1798467263955.jpg`.
- High-angle exterior framing avoids burning credits on facial likeness before vehicle fidelity is proven (if `Veo 3.1` + `Ingredients to Video` holds the Hilux pop-up camper silhouette here, Runs 2–4 are low-risk; Run 5 then tests Albert's facial likeness in isolation with his primary candid selfie).

### Exact Test 01 Inputs
- **Mode:** `Ingredients to Video`
- **Model:** `Veo 3.1` (single generation; compare `Veo 3.1` before testing `Veo 3.1 Lite` or `Omni 1.2 Flash`)
- **Aspect Ratio:** `16:9`
- **Ingredient 1:** `2455.png` (canonical 3-vehicle lineup & Hilux topo-camper reference)
- **Ingredient 2:** `1798467263955.jpg` (canonical wet pine-canyon highway & slate-blue storm dusk grade reference)
- **Exact Prompt:**
  ```text
  High-angle cinematic drone shot over a rain-drenched mountain pass Y-junction at slate-blue storm dusk, misty pine forest canyon, steady rain, 24fps anamorphic cinema look. Three vehicles approach the fork together from the bottom of frame: a Miami Blue Porsche 911 Turbo S and a gloss white Lamborghini Huracán Performante stay on the curving wet paved two-lane highway branching left uphill, kicking up fine road spray, while a dark charcoal-green Toyota Hilux pickup with a raised pop-up overland camper and dark topographic wrap deliberately steers right onto a rugged wet gravel and rock mountain trail through the pines. Smooth, unhurried, deliberate route split—no skidding, no extra traffic, restrained red taillight reflections on wet asphalt and puddles, natural overcast storm contrast.
  ```

---

## 4. Mandatory Post-Test Evaluation Rubric (Gate Before Further Credit Spend)

Score the single downloaded Test 01 clip (`PASS` / `FAIL`) on all 10 criteria after running `python3 scripts/generate_media_qc.py pipeline/03-ai-generated-footage`:

| # | Criterion | Pass Condition | Fail Trigger (Stop & Adjust Before Spending More Credits) |
|---:|---|---|---|
| 1 | **Vehicle Count** | Exactly 3 vehicles throughout clip | Extra traffic spawns, or 3rd car disappears/duplicates |
| 2 | **Porsche Identity** | Miami Blue 992 silhouette & full-width red rear lightbar | Morphs body color, roof type, or swaps into different coupe |
| 3 | **Huracán Identity** | Gloss white Performante w/ rear wing & Y-taillights, blank mount | White rear license plate text appears (as seen in `m9p72.mp4`) |
| 4 | **Hilux Identity** | Dark charcoal-green Toyota Hilux w/ pop-up camper & topo wrap | Drifts into Ford F-150 Raptor (as seen in `beat3-rear.mp4`) or generic SUV |
| 5 | **Route Choice Clarity** | Supercars clearly stay on paved climb; Hilux clearly takes gravel branch | Confusing lane crossover, near-collision, or unclear road fork |
| 6 | **Tone / Pacing** | Deliberate, composed overland turnoff | Looks like an aggressive drift/stunt or race overtake |
| 7 | **Weather & Grade** | Slate-blue storm dusk, pine mist, wet road, restrained ruby reflections | Sunny/golden-hour sky, dry pavement, or neon cyberpunk glow |
| 8 | **Usable Window** | Clean continuous `≥ 3.000s` (`72 frames` @ `24fps`) segment | Morphing defect occurs mid-turn with `< 72` clean frames |
| 9 | **Technical Output** | Clean `16:9` progressive MP4 without UI chrome or watermarks | Cropped aspect ratio or heavy compression macroblocking |
| 10 | **Cut Compatibility** | Cuts cleanly out of `Beat 0 v13` and into `rear-lock.mp4` (`Beat 1`) | Jarring scale, travel-direction reversal, or grade mismatch |

**Go / No-Go Rule:** Only proceed to Runs 2–5 in `flow-prompt-pack-cut-a.md` if Test 01 scores **10/10 PASS** (or 9/10 with only minor local color-grade trim needed). If Criterion 4 (Hilux identity) drifts in full-scene `Ingredients to Video`, crop `2455.png` tightly around the Hilux as a dedicated third Ingredient before re-testing once.
