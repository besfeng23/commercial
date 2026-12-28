# 07 — Timeline Assets & 1,195-Frame Assembly Standard

- **Authoritative EDL:** [`cut-a-1195f-edl-template.csv`](cut-a-1195f-edl-template.csv) maps every frame (`0..1194`, `1195` total frames = `49.7917s` @ `24/1 fps`) to its verified source clip, exact source frame in/out, source timecode in/out, or pending Flow generation slot.
- **Intermediate Conformed Plates:** Store conformed `1920×1080` `24fps` intermediate clips (`beat_01_1v10_conformed.mov`, `beat_06_2Bv3_conformed.mov`, `beat_10_3Bv3_conformed.mov`, `beat_11_4Av2_conformed.mov`, `beat_12_4B_conformed.mov`) locally in this folder. `.gitignore` prevents binary intermediates from bloating Git history.
- **End-Card Vector Overlay Slot:** If official vector brand assets (`EURO BLEND` logo mark + serif/sans lockup) are supplied, stage `.svg`/`.png` plates locally here for pixel-sharp `1920×1080` compositing over the clean wet-slate tail of `beat4-pour (2).mp4` (`f210–f240`).
