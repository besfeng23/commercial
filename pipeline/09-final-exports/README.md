# 09 — Final Exports & Technical Delivery Gate

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../../CHIEF_OF_STAFF.md) wins on authority, gates and rules. Audio detail is in [`../08-audio/audio-production-brief.md`](../08-audio/audio-production-brief.md). Cutdown structure is PROPOSED in [`../../production/creative-brief-and-audience.md`](../../production/creative-brief-and-audience.md).

Binary exports (`.mp4`, `.mov`, `.wav`) are staged locally in `pipeline/09-final-exports/` (excluded from git by `.gitignore`). Every export stays prefixed `TEMP_ROUGH_` until Mark approves it. An export is ready for Mark only after the Call Out Bullshit review has audited the actual clips and the assembled timeline, and only with the 4-stem mix.

## 1. Picture specification (all deliveries)

| Item | Spec |
|---|---|
| Frame size | 1920×1080 progressive, square pixels, 16:9 (9:16 vertical: 1080×1920) |
| Frame rate | Constant 24/1 fps |
| Frame count | Exact for the chosen cut: 720 (30 s), 1080 (45 s), 1440 (60 s), 360 (15 s), 144 (6 s). The 1195-frame (49.7917 s) timeline is a working assembly length, not a delivery slot. |
| Archive master | ProRes 422 HQ `.mov` |
| Review / delivery file | H.264 High `.mp4`, `yuv420p`; broadcast codec and bitrate per broadcaster spec |
| Source floor | No shot sourced below 1920×1080 and upscaled |
| Transitions | Hard cuts, or clean fade-through-black into the end card |
| End card | Official logo composite over a moving plate; text exactly **EURO BLEND** / **The art of ube.** / **drinkeuroblend.com** |

## 2. Audio specification

| Profile | Integrated loudness | True peak |
|---|---|---|
| **Broadcast TV** | **−24.0 LKFS ±1.0** | **≤ −2.0 dBTP** |
| **Digital / Web** | **−14.0 LUFS** | **≤ −1.0 dBTP** |

- 48 kHz, 24-bit PCM stereo in `.mov`; AAC 48 kHz for `.mp4` review files.
- Deliver the four stems (VO/dialogue, Foley/SFX, score, ambience) plus the print master for each profile.
- Raw AI clip audio is muted on import and never present in a delivery.
- The previous −15.0 to −14.5 LUFS target is superseded.

## 3. Delivery checklist

- [ ] Resolution, fps and exact frame count verified.
- [ ] No sub-1080p upscales, frame-blended retimes or frozen end card.
- [ ] 5-item Defect Report all PASS.
- [ ] Loudness measured for the target profile.
- [ ] Music rights cleared, or cleared fallback used.
- [ ] Call Out Bullshit shot-by-shot verdict attached.
- [ ] Mark's approval recorded before removing `TEMP_ROUGH_`.

## 4. Verification commands

```bash
ffprobe -v error -select_streams v:0 -count_frames \
  -show_entries stream=codec_name,width,height,pix_fmt,r_frame_rate,avg_frame_rate,nb_read_frames \
  -of json pipeline/09-final-exports/TEMP_ROUGH_cut-a_review.mp4

ffmpeg -i pipeline/09-final-exports/TEMP_ROUGH_cut-a_review.mp4 \
  -af ebur128=peak=true -vn -f null /dev/null

# Or run the assembly QC directly:
python3 scripts/assemble_cut_a.py --help
```
