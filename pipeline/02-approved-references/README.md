# 02 — Approved Reference Images & Continuity Anchors

This folder holds local continuity reference images staged for Google Flow (**Frames to Video** and **Ingredients to Video**) generation runs. `.gitignore` blocks binary images in this directory from accidental Git commits.

## 1. Repository-Resident Reference Plates (Verified in Root)

All checked-in root JPGs are `2720×1530` (exact 16:9) two-car plates showing the **Miami Blue Porsche 911 Turbo S (992)** on the LEFT and the **gloss white Lamborghini Huracán Performante** on the RIGHT in slate-blue storm dusk. None depicts the Toyota Hilux.

| Reference Role | Root File | Git Blob SHA | SHA-256 (prefix) | Continuity Notes |
|---|---|---|---|---|
| **Primary Two-Car Rear Lineup (`EVE` crisp)** | `1798467325794.jpg` (or `1798467338662.jpg`) | `66cbf56698` / `b7099420f2` | `a2c24a2efe` / `3039c705a8` | Symmetrical low rear two-car framing; Miami Blue 992 `EVE` LEFT, white Huracán blank matte-black rear mount RIGHT, wet pine pass, restrained crimson reflections. |
| **Primary Two-Car Three-Quarter Curve** | `1798467116826.jpg` | `19b5264940` | `1395d251ac` | Clean close rear 3/4 wet bend; `EVE` legible LEFT, Huracán blank mount RIGHT. (`1798467132590.jpg` and `1798467276312.jpg` are byte-identical duplicates.) |
| **Primary Wet-Canyon Aerial Environment Anchor** | `1798467263955.jpg` | `5db2fcb393` | `f1d059a140` | High winding pine-canyon S-curve in slate-blue mist and rain. Use as environment/grade anchor for Beat `0B` fork split. |
| **High-Angle Two-Car Canyon Pass** | `1798467288884.jpg` | `34a6671d74` | `bf2a8f2ed0` | Elevated rear canyon climb; legible `EVE` plate and wet crimson spray trails. |
| **DO NOT USE AS PLATE ANCHOR** | `1798467312544.jpg` / `1798467316716.jpg` | `3dd3d93f9e` | `1718344c24` | **Defect:** Porsche rear plate is blank white (missing `EVE`). Use `1798467330433.jpg` (`f2c2c7de4b`) instead if that wide framing is needed. |

## 2. Required External Reference Files (Stage Locally Before Flow Generation)

The following owner-approved references are **absent from the repository** and must NOT be fabricated or substituted:

1. **`2455.png` — Beat 0A / 3A Three-Vehicle Lineup Master (`CONDITIONAL PASS / NEAR-LOCK`)**
   - Drop exact original file at `pipeline/02-approved-references/2455.png`.
   - **Rule:** Do NOT substitute `2456.png` (unverified) or `beat3-rear.mp4` (contains rejected Ford F-150 Raptor substitution).
   - Required before generating **Beat `0A`**, **Beat `0B`**, **Beat `2C-ext`**, or **Beat `3A`** so Google Flow maintains the exact dark charcoal-green topo-wrapped Toyota Hilux pop-up camper silhouette.

2. **`albert-primary-candid-selfie.<ext>` — Primary Albert Identity Anchor (`APPROVED DIRECTION`)**
   - Drop owner's candid outdoor selfie locally at `pipeline/02-approved-references/` for local Flow **Ingredients to Video** use on **Beat `2C-cab`**.
   - **Rule:** Never commit or redistribute personal reference photographs to GitHub without separate explicit owner authorization.
   - Pair with wardrobe reference extracted from `beat5b-hammock.mp4` (tan/ochre quarter-zip pullover + dark patterned neck gaiter) so Albert's clothing matches between Beat `2C-cab` and Beat `3B`.
