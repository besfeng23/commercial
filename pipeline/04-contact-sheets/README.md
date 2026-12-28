# 04 — Contact Sheets

This directory holds generated 4×3 timecode-burned video contact sheets (`cs_<clip>.jpg`) and the 13-image master still contact sheet (`cs_all_13_stills.jpg`). Binary JPEGs in this directory are excluded from Git via `.gitignore` so the repository stays lean while local media QC remains complete.

## Generated Contact Sheets (Mission 01 Baseline)

- `cs_all_13_stills.jpg` — Master 4×4 grid of all 13 root `.jpg` files with burned-in filenames.
- `cs_7Cs6X.jpg` — Decoded `7Cs6X.mp4` (`752×416`, `6.042s`, Porsche cockpit OTS w/ Miami Blue mirror).
- `cs_9Tv0D.jpg` — Decoded `9Tv0D.mp4` (`752×416`, `6.042s`, Porsche cockpit multi-angle w/ double-watch defect).
- `cs_oZPcu.jpg` — Decoded `oZPcu.mp4` (`752×416`, `6.042s`, Porsche 992 cockpit close OTS w/ red hood sliver defect).
- `cs_Uo0vI.jpg` — Decoded `Uo0vI.mp4` (`736×416`, `5.042s`, two-car wet bend rear chase, Huracán LEFT / Porsche RIGHT).
- `cs_m9p72.jpg` — Decoded `m9p72.mp4` (`736×416`, `15.042s`, ridge aerial-to-rear chase w/ Huracán `EIVE` plate defect).
- `cs_rear-lock.jpg` — Decoded `rear-lock.mp4` (`1280×704`, `10.042s`, Beat 1 banked wet-bend rear slipstream).
- `cs_huracan-cockpit.jpg` / `cs_huracan-cockpit_1.jpg` — Decoded `huracan-cockpit.mp4` (`1280×720`, `6.042s`, Beat 2B Huracán interior).
- `cs_beat3-rear.jpg` — Decoded `beat3-rear.mp4` (`1280×704`, `6.042s`, 3-vehicle rear lineup w/ rejected Ford F-150 Raptor substitution).
- `cs_beat5b-hammock.jpg` — Decoded `beat5b-hammock.mp4` (`1280×720`, `6.042s`, Beat 3B recommended hammock master; trim at `05.000s` / frame `119`).
- `cs_beat5b-hammock-v2.jpg` — Decoded `beat5b-hammock-v2.mp4` (`1280×704`, `4.125s`, alternate hammock w/ posed mug-raise grin).
- `cs_beat5b-hammock-v3.jpg` — Decoded `beat5b-hammock-v3.mp4` (`1280×704`, `2.583s`, rejected short hammock w/ solid purple mug mismatch).
- `cs_beat4-pour_2.jpg` — Decoded `beat4-pour (2).mp4` (`1280×720`, `10.042s`, Beat 4A royal-purple ube pour + baked dissolve + Beat 4B Euroblend end card).

To regenerate all baseline contact sheets at any time:

```bash
python3 scripts/generate_media_qc.py
```
