# Authoritative External Asset Intake & Verification Procedure (Mission 03)

This procedure governs intake of external master assets (`2455.png` and locked `Beat 0 v13` master MP4) so zero unverified substitutes enter the timeline and zero credits are wasted.

---

## 1. Mission 03 Intake Audit Status (`2026-12-28`)

### A. `2455.png` — Beat `0A` / `3A` Three-Vehicle Staging Master
- **Workspace Upload Detected:** `/home/antigravity/upload/4f52477c-cdb9-4bd0-9e79-e063e21677b9/photo-20261229-002240-u7xfc3.png`
- **Staged Local Path (`.gitignore`-protected):** `pipeline/02-approved-references/2455.png`
- **Byte-Exact Verification (`cmp -s`):** **`PASS`** (`1,012,046 bytes`, `PNG`, `rgb24`, `1024×576` exact `16:9`)
- **Verified SHA-256:** `75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9`
- **Unfiltered Git Blob SHA:** `7ab6ab2e0125887bfeffaf15ac49e24f7edb6185`
- **Visual Acceptance Check Against `production/approved-frames.md` (`7/7 PASS`):**
  1. Clean `16:9` frame with zero phone UI, playback icon, selection overlay, mute icon, social UI, or watermark — **PASS**
  2. Miami Blue Porsche 992 Turbo S on **LEFT** with legible `EVE` rear plate — **PASS**
  3. Gloss white Lamborghini Huracán Performante in **CENTER** with blank matte-black rear plate mount — **PASS**
  4. Dark charcoal-green Toyota Hilux on **RIGHT** with `HILUX` center tailgate script, matte topographic contour wrap, raised black pop-up overland camper, snorkel, and dark off-road stance — **PASS**
  5. Slate-blue storm dusk, drifting mountain canyon mist, wet asphalt, crimson taillight reflections — **PASS**
  6. Minor corner bed-script softness on Hilux tailgate matches the exact documented tolerance in `approved-frames.md` line 22 — **PASS**
  7. Static pre-launch hold composition — **PASS**
- **Provenance Sign-Off Note:** Because the chat upload transport renamed the attached file to `photo-20261229-002240-u7xfc3.png` at `1024×576`, confirm at Test 01 review sign-off that SHA-256 `75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9` is your exact approved `2455.png` (and let us know if a higher-resolution `≥1920×1080` original PNG exists locally on your desktop for native `1080p` Beat `0A` `Frames to Video` framing).

---

### B. Locked `Beat 0 v13` Aerial Wet-Canyon Master MP4
- **Workspace Presence:** **`ABSENT`** (no `.mp4`/`.mov` uploaded in `/home/antigravity/upload/`; none of the 13 root MP4s is verified as `v13`).
- **Governance Status:** **`Beat 0 v13` (`f84–f191`, `108 frames` = `4.5000s`) REMAINS HARD-BLOCKED.**
  - Do **NOT** substitute `m9p72.mp4` (disqualified: `736×416` treeless moorland + prohibited white `EIVE` rear plate on Huracán).
  - Do **NOT** regenerate `Beat 0 v13` in Google Flow (`LOCKED` per owner directive).

---

## 2. Step-by-Step Intake & Verification Procedure for Locked `Beat 0 v13` (and Full-Res `2455.png` If Applicable)

Whenever the locked `Beat 0 v13` MP4 (or a higher-resolution desktop copy of `2455.png`) is supplied:

1. **Run Automated Read-Only Intake Verifier:**
   ```bash
   # For locked Beat 0 v13 master MP4:
   python3 scripts/intake_verify_asset.py v13 /path/to/supplied/beat0-v13.mp4

   # If replacing staged 1024x576 2455.png with a native >=1080p desktop copy:
   python3 scripts/intake_verify_asset.py 2455 /path/to/desktop/2455.png
   ```
2. **Generate Contact Sheet & Loudness QC (Video Only):**
   ```bash
   python3 scripts/qc_clip.py --file pipeline/02-approved-references/<beat0-v13.mp4> --beat 0_v13
   ```
3. **Mandatory 5-Point Verification Checklist for `Beat 0 v13` Before Timeline Assembly:**
   - [ ] Byte-exact copy confirmed in `.gitignore`-protected `pipeline/02-approved-references/` (`commercial-refs-private`; `git status` shows zero binary staged).
   - [ ] Full `SHA-256` and unfiltered Git blob SHA recorded in active [`tv-hero-30s-720f-edl-template.csv`](../07-timeline-assets/tv-hero-30s-720f-edl-template.csv) and [`directors-cut-45s-1080f-edl-template.csv`](../07-timeline-assets/directors-cut-45s-1080f-edl-template.csv) row `0_v13` (archived `1195f` workprint lives read-only at [`archive/legacy-cut-a-1195f-workprint.csv`](../07-timeline-assets/archive/legacy-cut-a-1195f-workprint.csv)).
   - [ ] Decoded frame count `≥ 108 frames` (`4.5000s` @ `24fps`) verified via `ffprobe -count_frames`.
   - [ ] Visual playback confirms aerial wet-canyon two-car chase, clean Miami Blue Porsche 992 + white Huracán Performante identities, and zero UI/watermark overlays.
   - [ ] Relative left/right vehicle geography exiting `0 v13` (`f191`) is checked against `0B` (`f192`) and `rear-lock.mp4` (`1 v10`, `f264`).
