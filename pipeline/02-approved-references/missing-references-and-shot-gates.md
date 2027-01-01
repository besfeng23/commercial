# Shot Readiness Matrix & Remaining Blockers (Synced to CoS v2 & Gemini PR #3 Audit Fixes)

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../../CHIEF_OF_STAFF.md) wins on authority, gates and rules. Active delivery EDLs are [`tv-hero-30s-720f-edl-template.csv`](../07-timeline-assets/tv-hero-30s-720f-edl-template.csv) (`30.0 s` / `720 f`) and [`directors-cut-45s-1080f-edl-template.csv`](../07-timeline-assets/directors-cut-45s-1080f-edl-template.csv) (`45.0 s` / `1080 f`).

- **Active CoS Production Vault:** **Supabase Private Storage** (`6` private buckets via `scripts/sync_supabase_assets.py`); **Cold-Backup Mirror:** private Google Drive folder (`39` SHA-verified assets in [`pipeline/ASSET_LOCATIONS.md`](../ASSET_LOCATIONS.md) & [`vault-manifest.json`](../01-original-footage/vault-manifest.json)).
- **Conformed Broadcast-Candidate Segments:** `7` segments (`655` frames) in `finished_v2/` (`0B`, `1_v10`, `2B_v3`, `2C-ext_v2`, `3B_v3`, `4A_v2`, `4B`; quarantined `752×416` `7Cs6X.mp4` fallback excluded).
- **Owner Resolution Rule (`CHIEF_OF_STAFF.md` §8 #2):** Sub-`720p` upscales are banned, with **one narrow SHA-locked legacy exception** for `rear-lock.mp4` (`1280×704`, center-cropped to `16:9` before `1080p` Lanczos scale) pending Mark's `1x` **HS-5** approval. Every legacy `720p` Category B source (`huracan-cockpit.mp4`, `beat4-pour (2).mp4`, `beat5b-hammock.mp4`) also requires Mark's `1x` **HS-5** approval before broadcast master lock.

---

## 1. External Reference & Vault Verification Summary

| External Master | Status | Verified SHA-256 / Storage | Impact on Shot Groups |
|---|---|---|---|
| **Albert Photos (`1857.jpg`, `1862.jpg`, `1862_upright.jpg`)** | **`STAGED & BACKED UP`** | `fee89d2df9b34c329380ba85649aab98e55773951efb54023dc389041966052f` / `f4a7e5a7227293724b9251ca6697c045d3b81414fc796a3ea6741a53e824f9ec` (`commercial-refs-private` + Drive mirror) | Anchors `2C-cab-A` (`≤ 60 f` face cap; generate `1862_upright.jpg` before upload; **HS-4** `1x` approval). |
| **High-Res 3-Vehicle Plate (`2456_highres_c2f0bb6.png`)** | **`VERIFIED PASS` (`1672×941`)** | `d288a93b39ad35443cdd132f74217af930e53d6511151ef882a6a8c84bc7f8c4` (`commercial-refs-private` + Drive mirror) | Official 3-vehicle plate for `Veo 3.1` `0A` and `3A`. |
| **Flow Library 3-Vehicle Plate (`2455.png` = `2456.png`)** | **`PROVEN & BACKED UP` (`1024×576`)** | `75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9` (`commercial-refs-private` + Drive mirror) | Proven in locked Beat `0B`; lower-res archive copy. |
| **Beat `0 v13` Aerial Wet-Canyon Master** | **`HARD-BLOCKED — MISSING FILE`** | `c2f0bb6` `grok_video_2026-12-24-22-53-22.mp4` quarantined (`1088×800` unrelated clip + Grok media ban) | Creative source locked against regeneration, `owner_locked = false` until true v13 `.mp4`/`.mov` is ingested into `commercial-refs-private`. |

---

## 2. Active `30 s` (`720 f`) & `45 s` (`1080 f`) Shot Readiness Matrix

| Beat | `30 s` (`720 f`) | `45 s` (`1080 f`) | Model / Source | Current Gate Status |
|---|---:|---:|---|---|
| **`0A`** | `36 f` (`1.50 s`) | `48 f` (`2.00 s`) | **`Veo 3.1`** (`Frames to Video`, `0.5 s` hold + immediate roll-off) | **`PENDING`** — Gate G2 still + **HS-1** Pandora plan + **HS-3** credit reconciliation |
| **`0_v13`** | `48 f` (`2.00 s`) | `48 f` (`2.00 s`) | **Locked Master** (missing file) | **`HARD_BLOCKED`** — ingest true v13 `.mp4`/`.mov`; never regenerate |
| **`0B`** | `48 f` (`2.00 s`) | `60 f` (`2.50 s`) | `0B_fork-split_omni-1.2-flash_v01.mp4` (`src f88–135` / `f78–137`) | **`OWNER_LOCKED`** — hook lands at `5.50 s` (`30 s`) / `6.50 s` (`45 s`) |
| **`1_v10`** | `60 f` (`2.50 s`) | `114 f` (`4.75 s`) | `rear-lock.mp4` (`1280×704` narrow `16:9`-cropped exception) | **`UPSCALED_NEEDS_OWNER_1X_APPROVAL`** (**HS-5**) |
| **`2A_v2`** | `48 f` (`2.00 s`) | `108 f` (`4.50 s`) | **`Veo 3.1`** native `1080p` simplified shallow-DOF 992 OTS (`7Cs6X.mp4` quarantined) | **`PENDING`** — Gate G2 still + **HS-1** + **HS-3** |
| **`2B_v3`** | `48 f` (`2.00 s`) | `76 f` (`3.17 s`) | `huracan-cockpit.mp4` (`1280×720`) | **`UPSCALED_720P_NEEDS_OWNER_1X_APPROVAL`** (**HS-5**) |
| **`2C-ext_v2`** | `72 f` (`3.00 s`) | `76 f` (`3.17 s`) | `2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4` | **`CONDITIONAL_PASS`** — awaits owner lock sign-off |
| **`2C-cab-A`** | `48 f` (`2.00 s`) | `60 f` (`2.50 s`) | **`Veo 3.1`** (`≤ 60 f` face cap; `1857.jpg` + `1862_upright.jpg` + G2 keyframe) | **`PENDING`** — **HS-4** `1x` face approval + **HS-6** music license |
| **`2C-cab-B`** | `24 f` (`1.00 s`) | `70 f` (`2.92 s`) | **`Veo 3.1`** (`50mm` hands-on-wheel & stereo cutaway; `≤ 2` refs) | **`PENDING`** — Gate G2 still + **HS-6** music license |
| **`3A_v1`** | `96 f` (`4.00 s`) | `120 f` (`5.00 s`) | **`Veo 3.1`** summit payoff: supercars halt steaming → dry Hilux camp reveal | **`PENDING`** — Gate G2 still + **HS-1** + **HS-3** |
| **`4A_v2`** | `60 f` (`2.50 s`) | `108 f` (`4.50 s`) | `beat4-pour (2).mp4` (`1280×720`, **BEFORE `3B`** + packshot cue) | **`UPSCALED_720P_NEEDS_OWNER_1X_APPROVAL`** (**HS-5**) + brand-kit packshot |
| **`3B_v3`** | `60 f` (`2.50 s`) | `96 f` (`4.00 s`) | `beat5b-hammock.mp4` (`1280×720`, native `1:1` pre-sip frames) | **`UPSCALED_720P_AND_HS5_DECAL_NEEDS_OWNER_1X_APPROVAL`** (**HS-5**) |
| **`4B`** | `72 f` (`3.00 s`) | `96 f` (`4.00 s`) | Official 4-line vector end card over live moving rain | **`PENDING`** — brand-kit vector logo + **HS-5** `HOT UBE CRAFT LATTE` line |

---

## 3. Credit Ledger — Open Pre-Spend Block (`CHIEF_OF_STAFF.md` Gate HS-3)

| Timestamp (UTC) | Recorded Balance / Delta | Source & Status |
|---|---|---|
| `2026-12-29T00:57:00Z` | `990 → 966` (`-24` cr) | `0B_fork-split_omni-1.2-flash_v01.meta.json` — **VERIFIED** |
| *(interval `00:57Z–08:06Z`, undated)* | `966 → 804` (`-162` cr) | **OPEN_UNRECONCILED** — zero repo runs logged; blocks next spend under **HS-3** |
| `2026-12-29T08:06:14Z` | `804 → 780` (`-24` cr) | `2C-ext_hilux-stone-attack_omni-1.2-flash_v01.meta.json` — **VERIFIED** |
| `2026-12-31T08:50:00Z` *(4:50 PM Manila)* | `780 → 716` (`OPEN`, observed balance) | **OBSERVED_PENDING_AUDIT** — live Flow balance observed with open cause (not recorded as a known spend); blocks next spend under **HS-3** |
