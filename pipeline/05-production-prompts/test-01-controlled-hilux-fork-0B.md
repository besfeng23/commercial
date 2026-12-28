# Controlled Google Flow Generation Test 01 — Protocol, Gate Audit & Browser Workflow

**Status (Mission 02 Audit):** **PRE-FLIGHT SPEC LOCKED — GENERATION HELD (`0 credits spent`)** pending mandatory `2455.png` staging and live Flow credit-cost display inside an authenticated Antigravity Desktop session.

---

## 1. Mission 02 Credit-Protection Gate Audit (Mandatory Pre-Generation Checklist)

Per Mission 02 governance, **zero credits may be spent** until all four pre-generation conditions below are simultaneously `PASS`:

| Gate # | Mandatory Pre-Condition | Current Status | Verification Evidence |
|---:|---|---|---|
| **1** | **All mandatory reference images are present** | **`BLOCKED` (`1 of 2 present`)** | • **Ingredient 1 (`2455.png` — 3-vehicle & topo-wrapped Toyota Hilux pop-up camper master):** **`ABSENT`** from `pipeline/02-approved-references/` (neither `2456.png` nor `beat3-rear.mp4` may be substituted).<br>• **Ingredient 2 (`1798467263955.jpg` — wet pine-canyon highway & slate-blue storm dusk grade master):** **`PRESENT & VERIFIED`** (`sha256: f1d059a14099d55cd74d55659039ccade9ac86972180d1cc12467ca9bbe9cc18`, Git blob `5db2fcb39356de8b649930ae5f08c19a76504ab3`). |
| **2** | **Vehicle identity & design specifications verified** | **`PASS`** | • **Porsche (LEFT on paved branch):** Miami Blue 911 Turbo S (`992`), full-width red rear lightbar, black wheels, `EVE` rear plate.<br>• **Lamborghini (PAIRED on paved branch):** Gloss white Huracán Performante, fixed rear wing, red Y-shaped taillights, **blank matte-black rear plate mount** (zero characters).<br>• **Toyota Hilux (RIGHT onto gravel shortcut):** Dark charcoal-green Toyota Hilux double-cab, **raised pop-up overland camper**, **matte topographic contour wrap**, dark off-road wheels/tires (strictly no Ford F-150 Raptor body or C-clamp LED taillights). |
| **3** | **Prompt & negative constraints reviewed** | **`PASS`** | Exact positive prompt and explicit negative constraints reviewed and locked in §3 below. |
| **4** | **Generation mode & exact credit cost known** | **`MODE KNOWN / LIVE COST GATED ON DESKTOP LOGIN`** | • **Mode & Model:** Google Flow `Ingredients to Video` · `Veo 3.1` · `16:9` · `1` clip output (within Google AI Pro `50 daily + 1,000 monthly` Flow credit allowance).<br>• **Exact per-run credit cost:** Must be read directly off the Flow **Generate** button badge inside an authenticated session before clicking Generate. Because this conversation executes inside Antigravity's **remote cloud VM (`jetski_remote_agents_3p_devbox`)** rather than **Antigravity Desktop**, `https://flow.google.com` hits `accounts.google.com` without interactive user login takeover, so the live credit badge cannot be inspected here. |

**Mission 02 Execution Decision:** Because **Gate 1 (`2455.png` absent)** and **Gate 4 (remote VM vs. signed-in Antigravity Desktop Flow session)** are not yet cleared, **no generation was triggered and `0` credits were consumed**.

---

## 2. Browser Execution Workflow Once `2455.png` Is Staged

### Path A — Antigravity Desktop Browser Automation (Recommended)
1. Open `besfeng23/commercial` (branch `production/mission-01-reconnaissance`) in **Antigravity Desktop** where your browser is signed into `https://flow.google.com` under your Google AI Pro account.
2. Stage exact **`2455.png`** at `pipeline/02-approved-references/2455.png` and verify `sha256sum pipeline/02-approved-references/2455.png`.
3. Confirm the displayed per-clip credit badge on Flow's Generate button (`Veo 3.1`, `Ingredients to Video`, `16:9`, single clip `1x`).
4. Run **only** the single authorized Controlled Test 01 prompt below, download the `1080p` MP4 to `pipeline/03-ai-generated-footage/0B_fork-split_veo-3.1_v01.mp4`, record `.meta.json`, and run `python3 scripts/generate_media_qc.py pipeline/03-ai-generated-footage`.

### Path B — Manual Signed-In Desktop Browser + Antigravity Automated QC
1. In your signed-in desktop browser at `https://flow.google.com`, select **Ingredients to Video** → **`Veo 3.1`** → **`16:9`** → **`1` output**.
2. Upload **`2455.png`** + **`1798467263955.jpg`**, verify the displayed credit cost, paste the §3 prompt below, generate **one** clip, and upload the downloaded MP4 back to this workspace for automated FFprobe/contact-sheet QC.

---

## 3. Locked Controlled Test 01 Prompt & Negative Constraints (`CUTA-0B-FORK`)

- **Authorized Scope:** Single clip only (`Beat 0B` — `CUTA-0B-FORK`, target `72 frames` / `3.0000s` @ `24fps`). **Do not generate optional shots or batch variations.**
- **Ingredients Required:**
  1. `pipeline/02-approved-references/2455.png` *(mandatory — must be staged first)*
  2. `1798467263955.jpg` *(verified in repo root: `sha256: f1d059a140...`)*

### Positive Generation Prompt
```text
High-angle cinematic drone shot over a rain-drenched mountain pass Y-junction at slate-blue storm dusk, misty pine forest canyon, steady rain, 24fps anamorphic cinema look. Three vehicles approach the fork together from the bottom of frame: a Miami Blue Porsche 911 Turbo S with full-width red rear lightbar and a gloss white Lamborghini Huracán Performante with rear wing and blank matte-black rear plate mount stay on the curving wet paved two-lane highway branching left uphill, kicking up fine road spray, while a dark charcoal-green Toyota Hilux double-cab pickup with a raised pop-up overland camper and matte dark topographic wrap deliberately steers right onto a rugged wet gravel and rock mountain trail through the pines. Smooth, unhurried, deliberate route split—no skidding, no racing, no extra civilian traffic, restrained crimson taillight reflections on wet asphalt and puddles, natural overcast storm contrast, clean cinema frame with no text or UI overlays.
```

### Explicit Negative Constraints (Review Gate & Reject Triggers)
- **No vehicle identity drift:** No Ford F-150 Raptor body, no square C-clamp Ford taillights, no generic SUV/van, no missing pop-up camper or missing topo wrap on the Hilux.
- **No rear-plate hallucination:** Zero white plate or text (`EIVE`/`EVE`) on the white Huracán's blank matte-black rear mount.
- **No extra vehicles or stunt framing:** Strictly 3 vehicles total; no drifting, fish-tailing, aggressive overtaking, or race narrative.
- **No lighting or overlay defects:** No bright sun, golden hour, artificial neon glow, watermarks, letterbox bars, or UI chrome.

---

## 4. Mandatory 10-Point Post-Test QC Scorecard (Gate Before Any Additional Credit Spend)

Run `python3 scripts/generate_media_qc.py pipeline/03-ai-generated-footage` immediately after download and verify all 10 pass conditions before authorizing Runs 2–5:

| # | Criterion | Pass Condition | Fail Trigger (Stop & Adjust Before Spending More Credits) |
|---:|---|---|---|
| 1 | **Vehicle Count** | Exactly 3 vehicles throughout clip | Extra traffic spawns, or 3rd car disappears/duplicates |
| 2 | **Porsche Identity** | Miami Blue 992 silhouette & full-width red rear lightbar | Morphs body color, roof type, or swaps into different coupe |
| 3 | **Huracán Identity** | Gloss white Performante w/ rear wing & Y-taillights, blank mount | White rear license plate text appears (as caught in `m9p72.mp4`) |
| 4 | **Hilux Identity** | Dark charcoal-green Toyota Hilux w/ pop-up camper & topo wrap | Drifts into Ford F-150 Raptor (as caught in `beat3-rear.mp4`) or generic SUV |
| 5 | **Route Choice Clarity** | Supercars clearly stay on paved climb; Hilux clearly takes gravel branch | Confusing lane crossover, near-collision, or unclear road fork |
| 6 | **Tone / Pacing** | Deliberate, composed overland turnoff | Looks like an aggressive drift/stunt or race overtake |
| 7 | **Weather & Grade** | Slate-blue storm dusk, pine mist, wet road, restrained ruby reflections | Sunny/golden-hour sky, dry pavement, or neon cyberpunk glow |
| 8 | **Usable Window** | Clean continuous `≥ 3.000s` (`72 frames` @ `24fps`) segment | Morphing defect occurs mid-turn with `< 72` clean frames |
| 9 | **Technical Output** | Clean `16:9` progressive MP4 without UI chrome or watermarks | Cropped aspect ratio or heavy compression macroblocking |
| 10 | **Cut Compatibility** | Cuts cleanly out of `Beat 0 v13` and into `rear-lock.mp4` (`Beat 1`) | Jarring scale, travel-direction reversal, or grade mismatch |
