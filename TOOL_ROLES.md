# Tool Roles & Operational Lanes — Euroblend Commercial Production

> **Authority:** Subordinate only to Mark's explicit written instructions and [`CHIEF_OF_STAFF.md`](CHIEF_OF_STAFF.md). Every human operator and AI agent working on `besfeng23/commercial` must stay strictly inside the 8 tool lanes defined below.

---

## 1. The 8-Tool Production Stack

| # | Tool | Primary Lane & Responsibility | Hard Operational Constraints |
|---:|---|---|---|
| 1 | **Pandora's Box** | **Governance, Durable Approvals & Memory** — Chief of Staff orchestration, durable approval plans for credit spend (**HS-1**) and master lock/`main` merges (**HS-7**), hard-stop escalations, canon conflict resolution, and persistent decision memory. | Never bypassed by worker sessions. Only Mark's explicit approval unlocks the 7 hard-stop gates in [`CHIEF_OF_STAFF.md`](CHIEF_OF_STAFF.md) **§3.2**. **HTTP `429` Rule:** On any `429` rate-limit response, **stop immediately and report** (never retry-storm, loop, or bypass). **Pandora Memory Rule:** Store durable production decisions and owner preferences strictly in the **`real_life`** namespace; **never** store raw binary media, base64 blobs, or personal reference photos in memory. |
| 2 | **Google Flow** | **Hero Video Generation** — Keyframe-anchored `Frames to Video` and `Ingredients to Video` generation (`≤ 3` attachments per run) on Mark's subscription. | **Local signed-in desktop browser only** (never cloud-sandbox login attempts, never store credentials). Mandatory manual controls: **`Flow Agent: OFF`**, **`16:9`**, **`x1` single output**, **`1080p` export**. **`Veo 3.1` is the hero default** (`0A`, `2A`, `2C-cab-A`, `2C-cab-B`, `3A`); **`Omni 1.2 Flash` is restricted to disposable blocking/motion tests only** unless Mark explicitly waives for an already-locked clip. Blocked under **HS-3** until credit discrepancies reconcile. |
| 3 | **Antigravity (`Carbon` / `Helium` / `Neon`)** | **Three Specialized Engineering Sub-Lanes:**<br>• **`Carbon`:** Deep architectural/code/SQL design, prompt-bible engineering, multi-doc canon audits, and Gate `G2`/`G6` Defect Gate cross-audits.<br>• **`Helium`:** Executing media conform (`conform_beat.py`), timeline/ProRes/grain assembly (`assemble_master.py`), loudness/freeze/safe-zone measurement (`qc_final_master.py`), and storage sync (`sync_supabase_assets.py`).<br>• **`Neon`:** Fast deterministic EDL frame math, SHA-256 & vault-manifest verification (`verify_edl_integrity.py --ci`), contact-sheet generation (`qc_clip.py`), and PR/CI checks. | Never spends Flow credits autonomously, never generates broadcast media using agent quota, never uses `mi_mode=blend` or `tpad=stop_mode=clone`, never upscales sub-`720p` clips (outside the single narrow `rear-lock.mp4` `1280×704` `16:9`-cropped exception pending Mark's `1x` approval), never commits binary media or personal photos, and never hardcodes `/home` workstation paths. |
| 4 | **Gemini Pro Web** | **`1x` Real-Time Video QC & Audience Red-Team** — Normal-speed (`1x`, `24fps`) full-screen motion playback inspection plus cold first-time-viewer red-team critique against [`production/creative-brief-and-audience.md`](production/creative-brief-and-audience.md). | Evaluates whether a cold `26–48` target viewer recalls **(a)** the route-choice & summit payoff turn, **(b)** hot ube drink category, **(c)** **Euro Blend**, and **(d)** emotional warmth/craving after one viewing, while flagging any item on the 10-point Anti-AI Kill List (`CHIEF_OF_STAFF.md` §8). |
| 5 | **Grok** | **Ideation & Critique Only (Media Quarantined)** — Early narrative brainstorming, punch-up critique, and adversarial copy stress-testing only. | **ALL Grok-generated images and videos are QUARANTINED from broadcast timeline assembly.** Never conform, grade, or ship Grok media into any Cut A or Cut B EDL (e.g., `grok_video_2026-12-24-22-53-22.mp4` is permanently quarantined). |
| 6 | **GitHub (`besfeng23/commercial`)** | **Text, Code, EDLs, Sound Cue Sheets & CI Only** — Source control for governance docs, [`master-prompts-cut-a.md`](pipeline/05-production-prompts/master-prompts-cut-a.md), active `30 s` / `45 s` EDL & sound-spotting CSVs, `.meta.json` & [`vault-manifest.json`](pipeline/01-original-footage/vault-manifest.json) SHA-256 manifests, portable Python scripts, declarative SQL migrations, and GitHub Actions CI (`.github/workflows/edl-integrity.yml`). | **Zero binary media or personal reference photos** under `pipeline/**` (`.gitignore`-enforced + `git ls-files pipeline/` CI leak check). No direct pushes or merges to `main` without an approved Pandora durable plan and Mark's explicit authorization (**HS-7**). |
| 7 | **Supabase** *(Active CoS Vault)* | **Active Private Media Vault & Production Ledger** — 6 private Storage buckets for gitignored production assets plus 5 RLS-locked Postgres ledger tables ([`supabase/001_commercial_production_ledger.sql`](supabase/001_commercial_production_ledger.sql), including `qc_reviews` and `blind_audience_tests`). *(Mark's private Google Drive folder recorded in [`pipeline/ASSET_LOCATIONS.md`](pipeline/ASSET_LOCATIONS.md) serves strictly as the **cold-backup mirror**; Supabase is the **active CoS operational vault**.)* | **All 6 buckets are strictly `public = false`**; all 5 tables have **RLS enabled and forced with zero public/anon policies**. Access via `SUPABASE_SERVICE_ROLE_KEY` in [`scripts/sync_supabase_assets.py`](scripts/sync_supabase_assets.py) (dry-run by default). Destructive SQL requires an approved Pandora durable plan + Mark's approval (**HS-7**). |
| 8 | **Vercel** | **Private Screening Room & 5-Person Blind Audience Tests** — Auth-protected review portal featuring:<br>• **`360 px` mobile legibility viewport toggle**<br>• **SMPTE `80%` title-safe / `90%` action-safe overlay toggle**<br>• **Frame-synced A/B take comparison player**<br>• **Structured 5-person blind first-time-viewer test capture** (`≥ 4/5` Euro Blend recall, `5/5` hot ube drink, `0/5` AI spotted, `≥ 4/5` warmth/craving → writes to `blind_audience_tests`). | Never public-indexed (`noindex`, deployment protection enabled). Never hosts silent cuts, unprefixed masters prior to Gate `G7` approval, or uncleared commercial music outside internal `TEMP_ROUGH_` timing checks (**HS-6**). |

---

## 2. Cross-Tool Production Flow

```mermaid
flowchart LR
    PB["1. Pandora's Box\n(Governance, Durable Plans, real_life Memory & 7 Gates)"] --> GH["6. GitHub\n(Text, Master Prompts, 30s/45s EDLs & CI)"]
    PB --> GF["2. Google Flow\n(Local Desktop · Agent OFF · 16:9 · x1 · 1080p · <=3 Refs\nVeo 3.1 Hero / Omni 1.2 Flash Test Only)"]
    GH --> AG["3. Antigravity (Carbon / Helium / Neon)\n(qc_clip · conform_beat · assemble_master · qc_final_master)"]
    GF --> SB["7. Supabase Active Private Vault & Ledger\n(6 Private Buckets + 5 RLS Tables; Drive = Cold Mirror)"]
    SB <--> AG
    AG --> GP["4. Gemini Pro Web\n(1x Playback QC + 26-48 Audience Red-Team)"]
    GK["5. Grok\n(Ideation/Critique Only — Media QUARANTINED)"] -. "Text critique only\n(Zero media in pipeline)" .-> PB
    AG --> VC["8. Vercel Private Screening Room\n(360px · SMPTE 80/90% · A/B Player · 5-Person Blind Test)"]
    GP --> PB
    VC --> SB
```

---

## 3. Supabase Private Bucket Map (Active CoS Vault — Synced via `scripts/sync_supabase_assets.py`)

> **Storage Hierarchy:** Supabase Storage (`6` private buckets below) is the **active CoS production vault** used by `scripts/sync_supabase_assets.py pull|push` and Vercel signed screening URLs. Private Google Drive folder `Euroblend Commercial - Media Vault (private)` (`ID: 1nqnn5jxLl9NfnV6FpoPJeprsdR1qwPxk`, cataloged in [`pipeline/ASSET_LOCATIONS.md`](pipeline/ASSET_LOCATIONS.md) and verified against [`pipeline/01-original-footage/vault-manifest.json`](pipeline/01-original-footage/vault-manifest.json)) is the **owner-only cold-backup mirror**.

| Private Bucket (`public = false`) | Local Gitignored Workspace Directory | Allowed Contents |
|---|---|---|
| `commercial-refs-private` | `pipeline/02-approved-references/` | Approved vehicle plates (`2456_highres_c2f0bb6.png`, `2455.png`, `2456.png`), private candid real-person references (`1857.jpg`, `1862.jpg`, **`1862_upright.jpg`**), and the **locked Beat `0 v13` master video** (`.mp4`/`.mov`) once ingested. |
| `commercial-raw-ai-takes` | `pipeline/03-ai-generated-footage/` | Untouched byte-exact `1080p` `.mp4`/`.mov` downloads from Google Flow matching committed `.meta.json` SHA-256 sidecars. |
| `commercial-finished-1080p24` | `pipeline/07-timeline-assets/finished_v2/` | Non-destructively graded, `16:9` aspect-true, `BT.709` frame-accurate `1920×1080` `24/1 fps` silent picture segments (`-an`, `.mp4`/`.mov`). |
| `commercial-audio-stems` | `pipeline/08-audio/stems_48k24b/` | `48 kHz / 24-bit` stereo WAV/FLAC stems (**`STEM_01_ENGINES_SFX`**, **`STEM_02_FOLEY_AMBIENCE`**, **`STEM_03_MUSIC`**, **`STEM_04_FULL_MIX`**), profile printmasters, and timing-only `guide_*` WAVs. |
| `commercial-brand-kit` | `pipeline/02-approved-references/brand-kit/` | Official **EURO BLEND** vector wordmark/logo (`.svg`/`.eps`/`.ai`/`.pdf`), approved carton/sachet packaging artwork & high-res pack photos (`.png`/`.jpg`/`.jpeg`), and cleared fonts (`.otf`/`.ttf`), synced recursively across subfolders. |
| `commercial-final-masters` | `pipeline/09-final-exports/` | `TEMP_ROUGH_` 4-stem screening cuts and, after Mark's Gate `G7` (**HS-7**) sign-off, `10-bit` ProRes 422 HQ broadcast/EBU masters (`.mov`), `H.264 High@L4.1` web masters (`.mp4`), textless masters, and `.srt` captions. |

---

## 4. Forbidden Cross-Lane Actions

1. **No Grok, quarantined, or sub-`720p` upscaled clips in broadcast cuts:** Quarantined assets (`grok_video_2026-12-24-22-53-22.mp4`, `7Cs6X.mp4`, `oZPcu.mp4`, `9Tv0D.mp4`, `Uo0vI.mp4`, `m9p72.mp4`, `beat3-rear.mp4`, `beat5b-hammock-v2.mp4`, `beat5b-hammock-v3.mp4`, `huracan-cockpit (1).mp4`, `1798467312544.jpg`, `1798467316716.jpg`, `1798467132590.jpg`, `1798467276312.jpg`) are barred from active `30 s` / `45 s` EDLs. Existing sub-`1080p` legacy clips (`720p` + narrow `rear-lock.mp4` `1280×704` `16:9`-cropped exception) require Mark's `1x` approval (**HS-5**).
2. **No cloud-VM browser sign-in hacks for Google Flow:** Never paste, store, or automate Google credentials in remote sandboxes; Flow runs exclusively on Mark's signed-in local desktop session.
3. **No binary bloat or PII leaks in GitHub or Pandora Memory:** Personal photographs (`1857.jpg`, `1862.jpg`, `1862_upright.jpg`) and rendered media live only on local gitignored disk, in `commercial-refs-private` / private Supabase buckets, and in Mark's private Drive cold-backup mirror—never in Git history or Pandora `real_life` memory.
4. **No silent cuts on Vercel or to Mark:** Picture-only assemblies from `assemble_master.py` are intermediate engineering artifacts until paired with the 4 canonical stems (`STEM_01_ENGINES_SFX` .. `STEM_04_FULL_MIX`) and validated by `qc_final_master.py`.
5. **No blacklisted number:** Never write the blacklisted four-digit number recorded in the owner's private rules in any tool, prompt, bucket key, SQL seed, filename, or commit message.

---

## 5. Portable Environment Variables (Zero Hardcoded `/home` Paths)

All scripts resolve paths relative to the repository root (`Path(__file__).resolve().parent.parent`) and accept environment overrides:

- `EUROBLEND_REPO_ROOT` — Optional override for repository root path.
- `EUROBLEND_FINISHED_DIR` — Optional override for conformed `1080p24` segments directory.
- `EUROBLEND_STEMS_DIR` — Optional override for `48 kHz / 24-bit` audio stems directory.
- `EUROBLEND_EXPORTS_DIR` — Optional override for assembled exports directory.
- `EUROBLEND_QC_ARTIFACT_DIR` — Optional directory for contact sheets, SMPTE `80%/90%` safe-zone proofs, `360 px` mobile proofs, and visual QC triptychs.
- `SUPABASE_URL` — Project URL for `scripts/sync_supabase_assets.py` (never committed).
- `SUPABASE_SERVICE_ROLE_KEY` — Server-side key for private bucket sync (never printed or committed).
