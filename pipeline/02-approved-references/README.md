# 02 — Approved Reference Images & Continuity Anchors

This folder holds local continuity reference images staged for Google Flow (**Frames to Video** and **Ingredients to Video**) generation runs. `.gitignore` (`pipeline/**/*.jpg`, `pipeline/**/*.png`, etc.) blocks binary images in this directory from accidental Git commits.

## Quick Register Links

- **[External Asset Intake & `Beat 0 v13` Verification Procedure](../01-original-footage/v13-and-2455-intake-procedure.md)** — `2455.png` intake audit (`7/7` visual criteria pass) and step-by-step verification CLI for the remaining absent `Beat 0 v13` master MP4.
- **[Albert Character & Facial Continuity Register](albert-continuity-register.md)** — `1857.jpg` (Primary) + `1862.jpg` (Secondary) SHA-256 records, `beat5b-hammock.mp4` wardrobe continuity authority, 7-point facial consistency acceptance criteria, and prohibited identity alterations.
- **[Updated Shot Readiness Matrix & Remaining Blockers](missing-references-and-shot-gates.md)** — Mission 03 readiness state across all `1,195` Cut A frames.

---

## 1. Staged Local-Only Reference Masters (Verified Byte-Exact on Disk; Protected by `.gitignore`)

| Staged File | Classification | Bytes & Format | Verified SHA-256 | Git Status & Governance |
|---|---|---:|---|---|
| `pipeline/02-approved-references/2456_highres_c2f0bb6.png` | **HIGH-RES DESKTOP 3-VEHICLE STAGING MASTER (`VERIFIED PASS` — UNBLOCKS BEAT `0A`)** | `2,688,569 B` · `PNG` `1672×941` (`rgb24`, `1.7768:1` ~`16:9`) | `d288a93b39ad35443cdd132f74217af930e53d6511151ef882a6a8c84bc7f8c4` | Ignored (`.gitignore`). Extracted read-only from `origin/main` `c2f0bb6faa7adc488ebcee2800faf486f30342a5` (`file_00000000c844920782790190d80c31b3.png`, blob `b2a68a22db6789923e83632ed9e1fa78a555c6b4`). Visually inspected full-frame: zero UI chrome, razor-sharp `2.65×` pixel upgrade over `1024×576` copy (`EVE` plate LEFT, white Huracán blank mount CENTER, charcoal-green topo-wrapped Hilux pop-up camper RIGHT). |
| `pipeline/02-approved-references/2455.png` / `2456.png` | **FLOW PROJECT LIBRARY 3-VEHICLE STAGING REFERENCE (`PROVEN IN BEAT 0B LOCK`)** | `1,012,046 B` · `PNG` `1024×576` (`rgb24`, `16:9`) | `75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9` | Ignored (`.gitignore`). Uploaded in Google Flow Project Library as `2456.png` (blob `7ab6ab2e0125887bfeffaf15ac49e24f7edb6185`); proven rock-solid triple-vehicle & topo-Hilux lock in `0B_fork-split_omni-1.2-flash_v01.mp4`. |
| `pipeline/02-approved-references/1857.jpg` | **PRIMARY ALBERT IDENTITY REFERENCE** | `137,590 B` · `JPEG` `1024×576` (`yuvj420p`) | `fee89d2df9b34c329380ba85649aab98e55773951efb54023dc389041966052f` | Ignored (`.gitignore` line 16) — **DO NOT COMMIT OR EXPOSE** |
| `pipeline/02-approved-references/1862.jpg` | **SECONDARY ALBERT IDENTITY REFERENCE** *(exclude orange jacket from wardrobe)* | `131,626 B` · `JPEG` `1024×576` (`yuvj420p`) | `f4a7e5a7227293724b9251ca6697c045d3b81414fc796a3ea6741a53e824f9ec` | Ignored (`.gitignore` line 16) — **DO NOT COMMIT OR EXPOSE** |

---

## 2. Repository-Resident Reference Plates (Verified in Root)

All checked-in root JPGs are `2720×1530` (exact `16:9`) two-car plates showing the **Miami Blue Porsche 911 Turbo S (992)** on the LEFT and the **gloss white Lamborghini Huracán Performante** on the RIGHT in slate-blue storm dusk.

| Reference Role | Root File | Git Blob SHA | SHA-256 | Continuity Notes |
|---|---|---|---|---|
| **Primary Wet-Canyon Aerial Environment Anchor (Test 01 Ingredient 2)** | `1798467263955.jpg` | `5db2fcb39356de8b649930ae5f08c19a76504ab3` | `f1d059a14099d55cd74d55659039ccade9ac86972180d1cc12467ca9bbe9cc18` | High winding pine-canyon S-curve in slate-blue mist and rain. Verified Ingredient 2 for Controlled Flow Test 01 (`CUTA-0B-FORK`). |
| **Primary Two-Car Rear Lineup (`EVE` crisp)** | `1798467325794.jpg` | `66cbf56698509f9ddbefaad638947005f6fbd765` | `a2c24a2efe7220ad2d7ef28189540f9a24fa2830be72b3fa1ac095978a064076` | Symmetrical low rear two-car framing; Miami Blue 992 `EVE` LEFT, white Huracán blank matte-black rear mount RIGHT. |
| **Primary Two-Car Three-Quarter Curve** | `1798467116826.jpg` | `19b5264940ae712990a6fe327b5113df132026e1` | `1395d251acbc0b8403cd23d697fc7eac84028a57f1de65e62cfc310adf71ec7d` | Clean close rear 3/4 wet bend; `EVE` legible LEFT, Huracán blank mount RIGHT. |
| **High-Angle Two-Car Canyon Pass** | `1798467288884.jpg` | `34a6671d749122cc83d1ff9e53861435844f1da3` | `bf2a8f2ed095001f7b2c331fee40c8cd4bc1f1bbe6616526d725498aff61735a` | Elevated rear canyon climb; legible `EVE` plate and wet crimson spray trails. |
| **Authoritative Albert Wardrobe Reference** | `beat5b-hammock.mp4` | `65b46265cc1aa64fbb2e1422a87107a3d20c86f0` | `2268b711af6c0dd217989725cd0775ecf933677723a09f15ca3c615ac6787097` | Establishes commercial wardrobe: tan/ochre quarter-zip pullover, grey/black patterned neck gaiter, dark cargo trousers, bare wrists. |
| **DO NOT USE AS PLATE ANCHOR** | `1798467312544.jpg` / `1798467316716.jpg` | `3dd3d93f9ea95d257634c9b05c74eafa167ba0cb` | `1718344c24a965768d1142520937adbffe9a0cd41ce071cada0c6145fa088aea` | **Defect:** Porsche rear plate is blank white (missing `EVE`). |
