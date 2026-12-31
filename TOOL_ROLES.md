# Tool Roles & Operational Lanes — Euroblend Commercial Production

> **Authority:** Subordinate only to Mark's explicit written instructions and [`CHIEF_OF_STAFF.md`](CHIEF_OF_STAFF.md). Every human operator and AI agent working on `besfeng23/commercial` must stay strictly inside the 8 tool lanes defined below.

---

## 1. The 8-Tool Production Stack

| # | Tool | Primary Lane & Responsibility | Hard Operational Constraints |
|---:|---|---|---|
| 1 | **Pandora's Box** | **Governance, Owner Approvals & Memory** — Chief of Staff orchestration, cross-session decision memory, hard-stop escalations, credit-spend pre-authorization, and canon conflict resolution. | Never bypassed by worker sessions. Only Mark's explicit approval recorded through governance unlocks the 7 hard-stop gates in [`CHIEF_OF_STAFF.md`](CHIEF_OF_STAFF.md) §4.2. |
| 2 | **Google Flow** | **Hero Video Generation** — Keyframe-anchored `Frames to Video` and `Ingredients to Video` generation on Mark's subscription. | **Local signed-in desktop browser only** (never cloud-sandbox login attempts, never store credentials). Mandatory manual controls: **`Flow Agent: OFF`**, **`16:9`**, **`x1` single output**, **`1080p` export**. **`Veo 3.1` is the hero default** (human faces, product, 3-vehicle staging & summit); **`Omni 1.2 Flash` is restricted to blocking/motion tests only** unless Mark explicitly waives for an already-locked clip. |
| 3 | **Antigravity (`Carbon` / `Helium` / `Neon`)** | **Engineering, Finishing, Conform & Technical Audit** — FFmpeg/FFprobe telemetry, non-destructive color/grade/conform scripting, EDL & SHA-256 verification, SQL/CI scaffolding, and multi-tier cross-audit (`Carbon` / `Helium` / `Neon`, including delegated Gate 2/Gate 6 technical Defect Gate audits). | Never spends Flow credits autonomously, never generates media using agent quota, never uses `mi_mode=blend`, never commits binary media or personal photos, and never hardcodes `/home` workstation paths. |
| 4 | **Gemini Pro Web** | **`1x` Real-Time Video QC & Audience Red-Team** — Normal-speed (`1x`, `24fps`) full-screen motion playback inspection plus cold first-time-viewer red-team critique against [`production/creative-brief-and-audience.md`](production/creative-brief-and-audience.md). | Evaluates whether a cold `26–48` target viewer recalls **(a)** the story turn, **(b)** hot ube drink category, and **(c)** **Euro Blend** after one viewing, and flags any item on the 10-point Anti-AI Kill List. |
| 5 | **Grok** | **Ideation & Critique Only (Media Quarantined)** — Early narrative brainstorming, punch-up critique, and adversarial copy stress-testing only. | **ALL Grok-generated images and videos are QUARANTINED from broadcast timeline assembly.** Never conform, grade, or ship Grok media into any Cut A or Cut B EDL (e.g., `grok_video_2026-12-24-22-53-22.mp4` is permanently quarantined). |
| 6 | **GitHub (`besfeng23/commercial`)** | **Text, Code, EDLs & CI Only** — Source control for governance docs, [`master-prompts-cut-a.md`](pipeline/05-production-prompts/master-prompts-cut-a.md), EDL CSVs, `.meta.json` SHA-256 sidecars, portable Python scripts, declarative SQL migrations, and GitHub Actions CI (`.github/workflows/edl-integrity.yml`). | **Zero binary media or personal reference photos** under `pipeline/**` (`.gitignore`-enforced). No direct pushes or merges to `main` without Mark's explicit authorization. |
| 7 | **Supabase** | **Private Media Vault & Production Ledger** — 6 private Storage buckets for gitignored assets plus 5 RLS-locked Postgres ledger tables (`supabase/001_commercial_production_ledger.sql`). | **All 6 buckets are strictly `public = false`**; all 5 tables have **RLS enabled and forced with zero public/anon policies**. Access via `SUPABASE_SERVICE_ROLE_KEY` in `scripts/sync_supabase_assets.py` (dry-run by default). Destructive SQL requires Mark's approval. |
| 8 | **Vercel** | **Private Screening Room & Blind Audience Tests** — Password/auth-protected review portal for `TEMP_ROUGH_` cuts (always with 4-stem audio) and structured blind first-time-viewer brand-memory testing (`22–28%` brand-memory verification). | Never public-indexed (`noindex`, deployment protection enabled). Never hosts silent cuts, unwatermarked/unprefixed masters prior to Gate 7 approval, or uncleared commercial music outside internal `TEMP_ROUGH_` timing checks. |

---

## 2. Cross-Tool Production Flow

```mermaid
flowchart LR
    PB["1. Pandora's Box\n(Governance & 7 Hard-Stop Gates)"] --> GH["6. GitHub\n(Text, Master Prompts, EDL CSVs & CI)"]
    PB --> GF["2. Google Flow\n(Local Desktop · Agent OFF · 16:9 · x1 · 1080p\nVeo 3.1 Hero / Omni 1.2 Flash Test Only)"]
    GH --> AG["3. Antigravity (Carbon / Helium / Neon)\n(qc_clip · conform_beat · assemble_master · qc_final_master)"]
    GF --> SB["7. Supabase Private Vault & Ledger\n(6 Private Buckets + 5 RLS Ledger Tables)"]
    SB <--> AG
    AG --> GP["4. Gemini Pro Web\n(1x Playback QC + 26-48 Audience Red-Team)"]
    GK["5. Grok\n(Ideation/Critique Only — Media QUARANTINED)"] -. "Text critique only\n(Zero media in pipeline)" .-> PB
    AG --> VC["8. Vercel Private Screening Room\n(TEMP_ROUGH_ 4-Stem Cuts + Blind Recall Tests)"]
    GP --> PB
    VC --> SB
```

---

## 3. Supabase Private Bucket Map (Synced via `scripts/sync_supabase_assets.py`)

| Private Bucket (`public = false`) | Local Gitignored Workspace Directory | Allowed Contents |
|---|---|---|
| `commercial-refs-private` | `pipeline/02-approved-references/` | Approved vehicle plates (`2456_highres_c2f0bb6.png`, `2455.png`, `2456.png`) and private candid real-person references (`1857.jpg`, `1862.jpg`, upright derivatives). |
| `commercial-raw-ai-takes` | `pipeline/03-ai-generated-footage/` | Untouched byte-exact `1080p` MP4 downloads from Google Flow matching committed `.meta.json` SHA-256 sidecars. |
| `commercial-finished-1080p24` | `pipeline/07-timeline-assets/finished_v2/` | Non-destructively graded, frame-accurate `1920×1080` `24/1 fps` silent picture segments (`-an`). |
| `commercial-audio-stems` | `pipeline/08-audio/stems_48k24b/` | `48 kHz / 24-bit` stereo stems (`VO`, `FOLEY_SFX`, `SCORE`, `AMBIENCE`), printmasters, and timing-only guide WAVs. |
| `commercial-brand-kit` | `pipeline/02-approved-references/brand-kit/` | Official **EURO BLEND** vector wordmark/logo, approved carton/sachet packaging artwork, and cleared font/lockup assets. |
| `commercial-final-masters` | `pipeline/09-final-exports/` | `TEMP_ROUGH_` 4-stem screening cuts and, after Mark's Gate 7 sign-off, broadcast (`-24 LKFS`) and web (`-14 LUFS`) release masters. |

---

## 4. Forbidden Cross-Lane Actions

1. **No Grok or sub-`1080p` upscaled clips in broadcast cuts:** Quarantined assets (`grok_video_2026-12-24-22-53-22.mp4`, `7Cs6X.mp4`, `oZPcu.mp4`, `9Tv0D.mp4`, `Uo0vI.mp4`, `m9p72.mp4`, `beat3-rear.mp4`) must never be promoted as broadcast masters.
2. **No cloud-VM browser sign-in hacks for Google Flow:** Never paste, store, or automate Google credentials in remote sandboxes; Flow runs exclusively on Mark's signed-in local desktop session.
3. **No binary bloat or PII leaks in GitHub:** Personal photographs (`1857.jpg`, `1862.jpg`) and rendered media live only on local disk and in `commercial-refs-private` / private Supabase buckets.
4. **No silent cuts on Vercel or to Mark:** Picture-only assemblies from `assemble_master.py` are intermediate engineering artifacts until paired with the 4-stem mix and validated by `qc_final_master.py`.
5. **No blacklisted number:** Never write the blacklisted four-digit number recorded in the owner's private rules in any tool, prompt, bucket key, SQL seed, filename, or commit message.

---

## 5. Portable Environment Variables (Zero Hardcoded `/home` Paths)

All scripts resolve paths relative to the repository root (`Path(__file__).resolve().parent.parent`) and accept environment overrides:

- `EUROBLEND_REPO_ROOT` — Optional override for repository root path.
- `EUROBLEND_FINISHED_DIR` — Optional override for conformed `1080p24` segments directory.
- `EUROBLEND_STEMS_DIR` — Optional override for `48 kHz / 24-bit` audio stems directory.
- `EUROBLEND_EXPORTS_DIR` — Optional override for assembled exports directory.
- `EUROBLEND_QC_ARTIFACT_DIR` — Optional directory for contact sheets and visual QC proof triptychs.
- `SUPABASE_URL` — Project URL for `scripts/sync_supabase_assets.py` (never committed).
- `SUPABASE_SERVICE_ROLE_KEY` — Server-side key for private bucket sync (never printed or committed).
