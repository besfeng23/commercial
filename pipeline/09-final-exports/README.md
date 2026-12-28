# 09 — Final Exports & Technical Delivery Gate

Binary master exports (`.mp4`, `.mov`) are staged locally in `pipeline/09-final-exports/` (excluded from Git commits by `.gitignore`) and must pass every automated check below before editorial lock or client review.

## Cut A Master Technical Specification

- **Dimensions & Aspect Ratio:** `1920×1080` progressive (`1:1` SAR, `16:9` DAR)
- **Frame Rate & Cadence:** Constant `24/1 fps` (`r_frame_rate = 24/1`, `avg_frame_rate = 24/1`)
- **Exact Frame Count:** `1195 frames` (`49.791667s` — zero fractional trailing frame)
- **Video Mastering:** ProRes 422 HQ (`.mov` archive master) + H.264 High@L4.1 `yuv420p` CRF 16–18 (`.mp4` review/delivery master)
- **Audio Mastering:** `48000 Hz`, `2ch` stereo PCM 24-bit (`.mov`) / AAC-LC 320 kbps (`.mp4`), measured **`-15.0` to `-14.5 LUFS` integrated** and **`≤ -1.0 dBTP` true peak**

## Automated Export Verification Command

```bash
ffprobe -v error -select_streams v:0 -count_frames \
  -show_entries stream=codec_name,width,height,pix_fmt,r_frame_rate,avg_frame_rate,nb_read_frames \
  -of json pipeline/09-final-exports/euroblend_cut-a_master.mp4

ffmpeg -i pipeline/09-final-exports/euroblend_cut-a_master.mp4 \
  -af ebur128=peak=true -vn -f null /dev/null
```
