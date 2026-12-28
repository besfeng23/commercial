# 02 — Approved Reference Images & Continuity Anchors

This folder holds local continuity reference images staged for Google Flow (**Frames to Video** and **Ingredients to Video**) generation runs. `.gitignore` (`pipeline/**/*.jpg`, `pipeline/**/*.png`, etc.) blocks binary images in this directory from accidental Git commits.

## Quick Register Links

- **[Albert Character & Facial Continuity Register](albert-continuity-register.md)** — `1857.jpg` (Primary) + `1862.jpg` (Secondary) SHA-256 records, `beat5b-hammock.mp4` wardrobe continuity authority, 7-point facial consistency acceptance criteria, and prohibited identity alterations.
- **[Remaining Missing References & Shot Unblock Matrix](missing-references-and-shot-gates.md)** — Current status of `2455.png` and locked `Beat 0 v13`, detailing which Cut A beats can proceed today vs. which remain hard-blocked.

---

## 1. Staged Local-Only Personal References (Verified on Disk; Never Committed)

| File | Classification | Bytes | Verified SHA-256 | Git Status |
|---|---|---:|---|---|
| `pipeline/02-approved-references/1857.jpg` | **PRIMARY ALBERT IDENTITY REFERENCE** | `137,590` | `fee89d2df9b34c329380ba85649aab98e55773951efb54023dc389041966052f` | Ignored (`.gitignore` line 16) — **DO NOT COMMIT OR EXPOSE** |
| `pipeline/02-approved-references/1862.jpg` | **SECONDARY ALBERT IDENTITY REFERENCE** *(exclude orange jacket from wardrobe)* | `131,626` | `f4a7e5a7227293724b9251ca6697c045d3b81414fc796a3ea6741a53e824f9ec` | Ignored (`.gitignore` line 16) — **DO NOT COMMIT OR EXPOSE** |

---

## 2. Repository-Resident Reference Plates (Verified in Root)

All checked-in root JPGs are `2720×1530` (exact `16:9`) two-car plates showing the **Miami Blue Porsche 911 Turbo S (992)** on the LEFT and the **gloss white Lamborghini Huracán Performante** on the RIGHT in slate-blue storm dusk. None depicts the Toyota Hilux.

| Reference Role | Root File | Git Blob SHA | SHA-256 | Continuity Notes |
|---|---|---|---|---|
| **Primary Two-Car Rear Lineup (`EVE` crisp)** | `1798467325794.jpg` | `66cbf56698509f9ddbefaad638947005f6fbd765` | `a2c24a2efe7220ad2d7ef28189540f9a24fa2830be72b3fa1ac095978a064076` | Symmetrical low rear two-car framing; Miami Blue 992 `EVE` LEFT, white Huracán blank matte-black rear mount RIGHT, wet pine pass, restrained crimson reflections. |
| **Primary Two-Car Three-Quarter Curve** | `1798467116826.jpg` | `19b5264940ae712990a6fe327b5113df132026e1` | `1395d251acbc0b8403cd23d697fc7eac84028a57f1de65e62cfc310adf71ec7d` | Clean close rear 3/4 wet bend; `EVE` legible LEFT, Huracán blank mount RIGHT. (`1798467132590.jpg` and `1798467276312.jpg` are byte-identical duplicates.) |
| **Primary Wet-Canyon Aerial Environment Anchor** | `1798467263955.jpg` | `5db2fcb39356de8b649930ae5f08c19a76504ab3` | `f1d059a14099d55cd74d55659039ccade9ac86972180d1cc12467ca9bbe9cc18` | High winding pine-canyon S-curve in slate-blue mist and rain. Verified Ingredient 2 for Controlled Flow Test 01 (`CUTA-0B-FORK`). |
| **High-Angle Two-Car Canyon Pass** | `1798467288884.jpg` | `34a6671d749122cc83d1ff9e53861435844f1da3` | `bf2a8f2ed095001f7b2c331fee40c8cd4bc1f1bbe6616526d725498aff61735a` | Elevated rear canyon climb; legible `EVE` plate and wet crimson spray trails. |
| **Authoritative Albert Wardrobe Reference** | `beat5b-hammock.mp4` | `65b46265cc1aa64fbb2e1422a87107a3d20c86f0` | `2268b711af6c0dd217989725cd0775ecf933677723a09f15ca3c615ac6787097` | Establishes commercial wardrobe: tan/ochre quarter-zip pullover, grey/black patterned neck gaiter, dark cargo trousers, bare wrists. |
| **DO NOT USE AS PLATE ANCHOR** | `1798467312544.jpg` / `1798467316716.jpg` | `3dd3d93f9ea95d257634c9b05c74eafa167ba0cb` | `1718344c24a965768d1142520937adbffe9a0cd41ce071cada0c6145fa088aea` | **Defect:** Porsche rear plate is blank white (missing `EVE`). Use `1798467330433.jpg` (`f2c2c7de4b9eacb0e587931b183952dfad4535f5`) instead if wide framing is needed. |

---

## 3. Remaining Absent External Reference (`2455.png`)

- **`2455.png` — Beat 0A / 3A Three-Vehicle Lineup Master (`CONDITIONAL PASS / NEAR-LOCK`):** **STILL ABSENT.**
  - Stage exact original bytes locally at `pipeline/02-approved-references/2455.png` when available and record SHA-256.
  - **Strict Prohibition:** Never substitute `2456.png` (unverified) or `beat3-rear.mp4` (contains disqualified Ford F-150 Raptor substitution).
  - **Hard Gate:** Controlled Flow Test 01 (`CUTA-0B-FORK`) and exterior Hilux shots (`CUTA-0A-LAUNCH`, `CUTA-2C-EXT-STONE`, `CUTA-3A-SUMMIT`) remain **blocked from spending credits** until `2455.png` is present.
