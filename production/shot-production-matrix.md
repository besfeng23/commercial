# Cut A — Shot Production and Verification Matrix

**Status:** Working matrix; no clip is marked approved until playback review  
**Master:** 1920×1080, 16:9, 24fps, approximately 49.8 seconds

This matrix separates the creative requirement from what is actually verified in the repository. Filenames and prior planning labels are not proof of shot content or usable in/out points.

| Beat | Required shot | Candidate source label | Repository evidence | Next verification |
|---|---|---|---|---|
| 0A | Three-vehicle launch-line staging plate | 2455.png | Owner conditional-pass / near-lock decision is documented; exact binary absent from audited baseline. 2456.png is unverified. | Obtain exact approved 2455.png file; hash it; perform light grade check only. |
| 0 v13 | Aerial wet-canyon chase | Beat 0 v13 | Owner says source is locked; exact media-to-filename mapping not established by this audit. | Locate exact locked source; preserve bytes; confirm source time range and placement. |
| 0B | Aerial fork split with Hilux taking shortcut | 0B | No source mapping verified. | Inspect existing clips; if absent, create a dedicated storyboard/reference before generation. |
| 1 | Banked rear slipstream | 1 v10 | Planning label only. | Inspect candidate footage and identify clean in/out. |
| 2A | Porsche cockpit | 2A v2 / huracan-cockpit files are not interchangeable | Two cockpit filenames are byte-identical, but actual content has not been reviewed. | Decode and visually identify vehicle, driver, watch, wipers and forward road. |
| 2B | Huracán cockpit | 2B v3 | Planning label only. | Confirm exact source; check driver, bull crest/props only if genuinely present, and road continuity. |
| 2C-ext | Hilux tire / wet stone attack | 2C-ext v2 | No verified matching source in the prior still-image audit. | Review all MP4s; check actual Hilux identity and terrain. Generate only if no usable source exists. |
| 2C-cab | Albert inside Hilux on shortcut | 2C-cab v3 | Planning label only; Albert identity and gesture not playback-verified. | Compare to primary identity reference; verify hands, face, wardrobe, driving posture and music source. |
| 3A | Three-vehicle summit reunion | 3A v1 | Owner approved Beat 0A / 3A staging direction; exact summit clip mapping unverified. | Inspect candidate; verify all three vehicles and location continuity. |
| 3B | Albert hammock / awning lifestyle | 3B v3 / Beat 5B alternatives | Three Beat 5B hammock MP4s have distinct Git blob SHAs; preferred master unknown. | Review all three versions; choose only after gesture, face, mug, watch and awning continuity checks. |
| 4A | Hot ube pour | 4A v2 | Planning label only. | Verify actual pour, color, steam, mug and usable clean window. |
| 4B | Euroblend end card | 4B | No approved end-card source or editable asset verified in the audit. | Confirm current logo, exact brand lockup, URL and clean master. |

## Candidate media inventory from the prior audit

The audited baseline contained 13 JPG and 12 MP4 files. All 13 JPGs were visually inspected; all 12 MP4s were fetched for blob identity only and were not decoded or watched frame-by-frame. Refer to [asset-manifest.md](asset-manifest.md) for exact paths and blob SHAs.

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
