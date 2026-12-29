# Euroblend Commercial — Mission 04B Controlled Test 01 Full Studio QC Report

**Production ID:** `CUTA-0B-FORK` · **Beat:** `0B` (`f192–f263`, `08.0000–11.0000s`, `72 frames` = `3.0000s` @ `24/1 fps`)  
**QC Verdict:** **`CONDITIONAL PASS` (`8.8 / 10` — Approved for `f72–f143` [`03.000–05.958s`] conform pending 2 director sign-off notes below; `0` retry credits spent)**

---

## 1. Provenance, Credit & Technical Delivery Record (`§6`)

| Field | Verified Evidence |
|---|---|
| **Generation Timestamp (UTC)** | `2026-12-29T00:57:00Z` (Drive export created `2026-12-29T01:11:02.957Z`) |
| **Google Flow Account** | `Mark Johnson (PRO)` (`Flow Agent: OFF` — Direct Manual Video Generator) |
| **Model & Workflow** | **`Omni 1.2 Flash`** · `Video → Ingredients · 16:9` · **`x1`** (`1` single output, `0` retries) |
| **Actual Credit Cost** | **`24` credits** (generation) + **`0` credits** (`1080p` Flow upscale free on Pro) |
| **Remaining Credit Balance** | **`966` Google Flow credits** (resets `Jan 1 at 11:05 PM`) |
| **Original Flow Export File** | `Vehicles_driving_on_mountain_pass_b4b7cbda_1080p.mp4` (`12,866,233 bytes`, preserved byte-exact) |
| **Staged Production Filename** | `pipeline/03-ai-generated-footage/0B_fork-split_omni-1.2-flash_v01.mp4` *(gitignored)* |
| **Video SHA-256** | `30dfd4f10e1e2b3ad65c7a76d38ff54b3c57728d1b7180b4f6275172ddbcdd82` |
| **Unfiltered Git Blob SHA** | `21b1563768f326e0496770ed8f570eed52f9f259` |
| **Export Resolution & Codec** | `1920×1080` (`16:9`) · `H.264 High` · `yuv420p` |
| **Frame Rate & Raw Duration** | `24/1 fps` (`r_frame_rate` & `avg_frame_rate`) · **`192` exact frames (`8.0000s`)** |
| **Embedded Audio Stream** | Stereo AAC (`-14.5 LUFS` integrated, `-0.3 dBFS` peak; extracted `3.0s` `48kHz/24b` WAV guide) |
| **Source Reference 1 (Vehicles)** | `2456.png` — `sha256: 75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9` |
| **Source Reference 2 (Canyon)** | `1798467263955.jpg` — `sha256: f1d059a14099d55cd74d55659039ccade9ac86972180d1cc12467ca9bbe9cc18` |
| **Selected 72-Frame Cut Window** | **Source frames `72–143` (`00:00:03.000` – `00:00:05.958` = `72` exact frames / `3.0000s`)** |
| **Conformed Graded Master** | `pipeline/07-timeline-assets/finished_v2/cutA_03_beat0B-fork_graded_72f_1080p24.mp4` |

---

## 2. 10-Point Studio Quality Control Evaluation (`§5`)

1. **Vehicle Identity & Geometry (`9.5 / 10 — PASS` in `f72–f143`):**
   - **Porsche 911 Turbo S (992):** Exact Miami Blue body, full-width red rear lightbar, black wheels, quad exhausts, and **crisp `EVE` rear plate** across `f0–f143` (`00.000–05.958s`). *(Micro-defect caught after `f144` [`06.000s+`]: distant third character softens toward `EVC`; hard-trimming out at `f143` completely removes this.)*
   - **Lamborghini Huracán Performante:** Exact gloss white body, fixed carbon rear wing, louvered decklid, red Y-taillights, and **100% blank matte-black rear plate mount** across all `192` frames (zero `EIVE` text hallucination).
   - **Toyota Hilux Support Rig:** Preserves `2456.png` with remarkable fidelity—dark charcoal-green double-cab, **matte dark topographic contour wrap**, **bed-rack-mounted black pop-up camper tent box** (with white triangular mountain side emblem), snorkel, red recovery shackles, and `HILUX` center tailgate script (zero Ford F-150 Raptor drift).
2. **Reference-Image Fidelity (`8.8 / 10 — CONDITIONAL PASS`):**
   - Fuses `2456.png`'s three vehicles seamlessly into `1798467263955.jpg`'s misty pine mountain canyon.
   - **Condition Note A (Upper-Background Switchback Geometry):** Because `1798467263955.jpg` has an upper paved switchback climbing the right hillside, that upper highway ribbon remains visible in the distant background above the gravel fork neck while the Hilux drives along the muddy/rocky unpaved cliffside trail on the far right (`x = 1200..1920`) and the supercars bank down-left along the guarded highway. At `3.0s` playback speed, the foreground Y-split reads clearly, though the distant upper switchback appears visually separate behind the gravel neck.
3. **Physical Realism (`8.2 / 10 — PASS`):**
   - Grounded tire contact patches, coherent wheel rotation, believable wet-asphalt spray and muddy puddle reflections behind the Hilux (`04.5–05.96s`). Cruising speed is composed/moderate (`~40 km/h`), and distant upper-left canyon mist clouds move minimally over the `3.0s` cut.
4. **Camera Movement & Stability (`9.3 / 10 — PASS`):**
   - Smooth, locked-horizon elevated chase/crane tracking (`YDIF_mean = 4.78`, `YDIF_max_spike = 7.17`, **`0` scene cuts** across all `192` frames).
5. **Lighting & Reflections (`9.2 / 10 — PASS`):**
   - Natural diffused storm top-light; authentic wet-tarmac and muddy-puddle taillight reflections; zero fake lens flares or plastic CG surfaces.
6. **Exposure & Highlight Retention (`9.4 / 10 — PASS`):**
   - Raw `YAVG = 68.14`, `YMIN = 0.0`, `YMAX = 254.0` (`TOUT = 0.0034`). After non-destructive colorist storm grade (`cutA_03_beat0B-fork_graded_72f_1080p24.mp4`), broadcast-legal `YMAX` rolls off cleanly with full shadow detail retained in the dark Hilux wrap.
7. **Color Continuity with Existing Commercial (`9.4 / 10 — PASS`):**
   - Storm grade match brings Beat `0B` (`YAVG ≈ 58.2`, `UAVG ≈ 136.5`, `VAVG ≈ 121.6`) within **`< 0.5` YAVG units** of `Beat 1 v10` (`YAVG = 58.63`, `UAVG = 139.06`, `VAVG = 119.49`).
8. **Composition, Visual Hierarchy & Cut Continuity (`8.3 / 10 — CONDITIONAL PASS`):**
   - Unmistakable visual story: supercars carve left on paved highway; Hilux commits right onto muddy rock/gravel trail.
   - **Condition Note B (Supercar Lane-Order Flip into `Beat 1 v10`):** In `Beat 0B` (`f192–f263`), Porsche `EVE` is on the **LEFT** and white Huracán is on the **RIGHT** (matching `2456.png` and all 13 repo JPGs), whereas existing `rear-lock.mp4` (`Beat 1 v10`, `f264–f378`) has Huracán **LEFT** and Porsche `EVE` **RIGHT**. Confirm editorial acceptance of this overtake/lane transition across the cut (note: horizontally flopping `rear-lock.mp4` is **not** recommended without masking because it would mirror the `EVE` license plate).
9. **Frame-to-Frame Consistency (`9.3 / 10 — PASS` in `f72–f143`):**
   - Zero temporal flicker, zero panel/roof-tent warping, and consistent `EVE` legibility across all `72` selected frames.
10. **Overall Studio Commercial Value (`8.8 / 10 — CONDITIONAL PASS`):**
    - Proves **`Omni 1.2 Flash` (`Video → Ingredients`, `24 credits`)** reliably maintains all three canonical Euroblend vehicles—especially the complex topo-wrapped Hilux pop-up camper—at `1080p` `24fps` broadcast quality. With Beat `0B` conformed (`72f`), **`674 / 1,195 frames` (`56.4%` of Cut A)** are now finished at `1920×1080` `24fps`.
