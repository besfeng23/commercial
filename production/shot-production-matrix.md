# Cut A — Shot Production and Verification Matrix

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../CHIEF_OF_STAFF.md) wins on authority, gates and rules. Active delivery EDLs are `tv-hero-30s-720f-edl-template.csv` (`720 f`) and `directors-cut-45s-1080f-edl-template.csv` (`1080 f`); prompts live exclusively in [`pipeline/05-production-prompts/master-prompts-cut-a.md`](../pipeline/05-production-prompts/master-prompts-cut-a.md).

**Status:** Synced to CoS v2 + Gemini PR #3 audit fixes. For authoritative per-beat gate status use [`pipeline/02-approved-references/missing-references-and-shot-gates.md`](../pipeline/02-approved-references/missing-references-and-shot-gates.md). `7` broadcast-candidate segments (`655` frames) conformed in `finished_v2/` (quarantined `752×416` `7Cs6X.mp4` fallback dropped).  
**Master:** `1920×1080`, `16:9`, `24/1 fps` (`30.0 s` / `720 f` TV Hero & `45.0 s` / `1080 f` Director's Cut)

This matrix separates the creative requirement from what is actually verified in the repository. Filenames and prior planning labels are not proof of shot content or usable in/out points.

| Beat | Required shot | Candidate source label | Repository evidence | Next verification |
|---|---|---|---|---|
| 0A | Three-vehicle launch-line `0.5 s` hold & immediate roll-off | `2456_highres_c2f0bb6.png` (`1672×941`) | High-res plate verified (active in `commercial-refs-private` + Drive mirror). | Gate G2 still → `Veo 3.1` (`36 f` in `30 s`; `48 f` in `45 s`; gated on **HS-1** & **HS-3**). |
| 0 v13 | Aerial wet-canyon chase | Beat 0 v13 | Creative content locked; true master file still missing (`owner_locked = false` until ingested). | Ingest true v13 into `commercial-refs-private`; verify hash; never regenerate. |
| 0B | Aerial fork split with Hilux taking shortcut | `0B_fork-split_omni-1.2-flash_v01.mp4` `f72–f143` | Conformed `72 f` (`48 f` in `30 s`; `60 f` in `45 s`), director-locked with Conditions A & B. | Keep; verify unified `10-bit` grade + `35mm` post grain cohesion. |
| 1_v10 | Banked rear slipstream | `rear-lock.mp4` `f48–f162` (`1280×704`) | Narrow single-clip legacy exception: center-crop to `16:9` (`1250×704`) before `1080p24` `BT.709` scale. | Requires Mark's `1x` **HS-5** approval before broadcast master lock. |
| 2A_v2 | Porsche 992 simplified shallow-DOF cockpit OTS | ~~`7Cs6X.mp4`~~ quarantined (`752×416`) | Sub-`720p` upscales are banned (`CHIEF_OF_STAFF.md` §8 #2). | Generate native `1080p` `Veo 3.1` (`master-prompts-cut-a.md` §3.2; `≤ 2` refs). |
| 2B_v3 | Huracán cockpit | `huracan-cockpit.mp4` `f60–f136` (`1280×720`) | Legacy `720p` source (`huracan-cockpit (1).mp4` duplicate quarantined). | Flagged `UPSCALED_720P_NEEDS_OWNER_1X_APPROVAL` (**HS-5**). |
| 2C-ext_v2 | Hilux tire / wet stone attack | `2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4` `f88–f164` | Conformed `77 f` (`72 f` in `30 s`; `76 f` in `45 s`), conditional pass. | Awaits owner lock sign-off. |
| 2C-cab-A / B | Albert Hilux cab face (`≤ 60 f`) + hands/stereo cutaway | `1857.jpg` + `1862_upright.jpg` + hammock wardrobe | Split into two explicit EDL rows (`48 f`+`24 f` in `30 s`; `60 f`+`70 f` in `45 s`); `≤ 3` Flow attachments. | Gate G1/G2 + **HS-4** `1x` face approval (`Veo 3.1`) + **HS-6** music license. |
| 3A_v1 | Summit payoff: supercars halt steaming → dry Hilux camp reveal | `2456_highres_c2f0bb6.png` + `1798467263955.jpg` (`beat3-rear.mp4` quarantined: F-150) | Restored payoff prompt in `master-prompts-cut-a.md` §3.4 (`96 f` in `30 s`; `120 f` in `45 s`). | Gate G2 still → `Veo 3.1` (`≤ 3` refs; gated on **HS-1** & **HS-3**). |
| 4A_v2 | Hot royal-purple ube pour + packshot cue (**BEFORE `3B`**) | `beat4-pour (2).mp4` `f60–f169` (`1280×720`) | Placed before `3B` in `30 s` (`60 f`) & `45 s` (`1080 f` → `108 f`). | Flagged for Mark's `1x` **HS-5** `720p` approval + official brand-kit packshot artwork. |
| 3B_v3 | Albert dry in hammock holding steaming ube mug | `beat5b-hammock.mp4` (`1280×720`, native `1:1` frames `< 120 f`) | Native `1:1` pre-sip trim (`60 f` in `30 s`; `96 f` in `45 s`) eliminates retime warping! | Requires Mark's `1x` **HS-5** approval on `720p` upscale & `AM4X4` decal cleanup. |
| 4B | Euro Blend 4-line vector end card over live moving rain | Official vector logo + moving rain plate | `tpad=stop_mode=clone` frozen end card banned (`CHIEF_OF_STAFF.md` §8 #3). | Composite 4-line lockup (`EURO BLEND` / `HOT UBE CRAFT LATTE` [PROPOSED] / `The art of ube.` / `drinkeuroblend.com`). |

## Candidate media inventory from the prior audit

The baseline contained 13 JPG and 13 MP4 files (12 MP4s at the earlier `a2f3643` audit). All were visually inspected in Mission 01. Refer to [asset-manifest.md](asset-manifest.md) for exact paths and blob SHAs.

### Required playback review for every MP4

Record:
- Exact path and Git blob SHA.
- Container, video codec, dimensions, frame rate and duration.
- Audio stream presence, sample rate and channel layout.
- Contact sheet / representative frames at opening, middle and ending.
- Shot description, vehicle identity, driver identity only if established, camera direction and screen geography.
- Best source in/out timecodes and selected timeline in/out.
- Continuity defects, gesture/hand defects, plate legibility, grade/weather mismatch and audio defects.
- Disposition: candidate, selected, alternate, rejected or needs reshoot.

## Source and derivative policy

- Do not rename, overwrite, delete or deduplicate originals.
- Store crops, grades, stabilizations, retimes, audio repairs and generated extensions as separate derivatives.
- Each derivative must record its parent path, parent blob SHA, tool/model, prompt/settings where applicable, operator, date and review status.
- Do not send an unverified source to image-to-video generation.
- Do not label a shot production-ready until visual and audio QC are complete.
