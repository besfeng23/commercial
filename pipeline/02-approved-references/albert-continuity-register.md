# Albert — Character & Facial Continuity Register (Mission 02 Update)

**Status:** Active production constraint — primary and secondary facial references staged locally and SHA-256 verified  
**Privacy & Governance:** Both original photographs (`1857.jpg` and `1862.jpg`) are staged byte-for-byte in `.gitignore`-protected `pipeline/02-approved-references/`. Neither photograph may be cropped, retouched, recolored, regenerated, committed to GitHub, published, or exposed externally.

---

## 1. Staged Albert Identity & Wardrobe Reference Hierarchy

Both `1857.jpg` and `1862.jpg` **must be considered together** when establishing, prompting, and evaluating Albert's facial identity across any generated shot (specifically Beat `2C-cab` — `CUTA-2C-CAB-ALBERT`).

| Priority | Classification | Local Path / Repo Asset | Size & Format | Verified SHA-256 | Continuity Authority & Mandatory Constraints |
|---:|---|---|---|---|---|
| **1** | **PRIMARY ALBERT IDENTITY REFERENCE** | `pipeline/02-approved-references/1857.jpg` *(gitignored, local only)* | `137,590 B` · `JPEG` `1024×576` (`yuvj420p`) | `fee89d2df9b34c329380ba85649aab98e55773951efb54023dc389041966052f` | **Primary facial identity anchor.** Candid outdoor daylight photograph beside the dark grey overlanding pickup/awning setup. Establishes primary craniofacial structure, warm medium-tan complexion, short dark hair w/ silver-grey temple/sideburn flecking, natural eye crinkles, and genuine smile. Also aligns w/ the tan/ochre pullover and grey/black patterned neck gaiter seen in the commercial lifestyle footage. |
| **2** | **SECONDARY ALBERT IDENTITY REFERENCE** | `pipeline/02-approved-references/1862.jpg` *(gitignored, local only)* | `131,626 B` · `JPEG` `1024×576` (`yuvj420p`) | `f4a7e5a7227293724b9251ca6697c045d3b81414fc796a3ea6741a53e824f9ec` | **Secondary facial & expression anchor.** Candid outdoor photograph providing supplemental cross-angle facial proportions, cheek/jawline contour, brow shape, natural smile lines, and temple-grey hair distribution. **Wardrobe Exclusion:** Do **NOT** use `1862.jpg`'s bright orange zip jacket as a wardrobe specification. *(Technical note: raw pixel grid is stored 90° CCW; original bytes are preserved untouched. If a Flow upload slot does not auto-orient raw pixels, inspect Flow's preview thumbnail before clicking Generate.)* |
| **3** | **COMMERCIAL WARDROBE & GESTURE AUTHORITY** | `beat5b-hammock.mp4` *(tracked root asset, Git blob `65b46265cc1aa64fbb2e1422a87107a3d20c86f0`)* | `3,625,431 B` · `H.264` `1280×720` `24fps` (`f0–f119`) | `2268b711af6c0dd217989725cd0775ecf933677723a09f15ca3c615ac6787097` | **Authoritative commercial wardrobe & demeanor baseline.** Establishes Albert's approved on-screen outfit across continuous overland/summit/shelter scenes: **tan/ochre quarter-zip long-sleeve pullover**, **grey-and-black geometric patterned neck gaiter**, **dark charcoal/olive outdoor cargo trousers**, and **bare wrists (no wristwatch)**. |

---

## 2. Facial Consistency Acceptance Criteria (Mandatory Pass Gate)

Every generated shot depicting Albert (`CUTA-2C-CAB-ALBERT` and any future approved pickup/lifestyle insert) must pass **all 7 facial & character checks** when compared side-by-side against `1857.jpg`, `1862.jpg`, and `beat5b-hammock.mp4`:

1. **Same Recognizable Person Across All Frames:** Albert is immediately recognizable as the exact real person in `1857.jpg` + `1862.jpg` from first frame to last frame, with zero mid-shot identity drift or head-turn morphing.
2. **Craniofacial & Feature Proportions:** Preserves Albert's true forehead-to-jaw ratio, rounded-square jawline, cheekbone fullness, straight nose bridge with softly rounded tip, and natural dark eyebrow arch/density.
3. **Hairline & Temple Silvering:** Neat short-cropped dark hair on top transitioning naturally to subtle silver/grey flecking at the temples and sideburns—neither dyed jet-black nor turned uniformly white/silver.
4. **Eye & Smile Authenticity:** Natural almond eye shape with authentic outer crow's-feet crinkles and nasolabial creases when relaxed or smiling subtly; calm, self-assured driving focus rather than a frozen toothy grin.
5. **Natural Skin Appearance & Complexion:** Believable warm medium-tan Southeast Asian complexion under overcast slate-blue rain light, retaining real skin pores, subtle age lines, and natural subsurface contrast.
6. **Commercial Wardrobe Continuity:** Wears the **tan/ochre quarter-zip pullover and grey/black patterned neck gaiter** established in `beat5b-hammock.mp4` (and matching `1857.jpg`), with **no wristwatch on either wrist** and **zero orange jacket bleed** from `1862.jpg`.
7. **Anatomical & Driving Plausibility:** Coherent 5-finger hands gripping a rugged dark Toyota Hilux steering wheel at a natural driving posture; no spontaneous sipping, thumbs-up, waving, or unnatural head bobbing.

---

## 3. Prohibited Identity Alterations (Automatic Reject Triggers)

Reject any generated clip immediately—do not conform into the Cut A timeline—if any of the following occur:

- **Artificial facial beautification or airbrushing:** Plastic/waxy skin smoothing, pore removal, glamour retouching, or synthetic "advertising model" sheen.
- **Age shifting:** De-aging Albert into a younger man (e.g., erasing natural eye/smile lines or temple grey) or aging him older than `1857.jpg` / `1862.jpg`.
- **Altered facial proportions:** Jaw slimming, cheekbone exaggeration, nose narrowing, altered inter-pupillary distance, or artificial bilateral symmetry.
- **Inconsistent skin appearance:** Washed-out pale desaturation, oversaturated orange/magenta skin cast, or shifting complexion mid-clip.
- **Generic lookalike substitution or identity blending:** Replacing Albert with a generic stock driver or blending features with the Porsche/Huracán cockpit drivers (`7Cs6X.mp4`, `huracan-cockpit.mp4`).
- **Wardrobe contamination from `1862.jpg`:** Orange jacket, red camp-chair color bleed, or dog appearance transferring from `1862.jpg` into Hilux cabin or summit shots.
- **Supercar misassignment:** Assigning Albert's likeness to either the Porsche 992 or Lamborghini Huracán cockpit.
