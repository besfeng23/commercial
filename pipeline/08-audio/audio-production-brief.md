# Cut A — Audio Production Brief

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../../CHIEF_OF_STAFF.md) wins on authority, gates and rules. This brief governs audio production and loudness. Delivery containers are in [`../09-final-exports/README.md`](../09-final-exports/README.md).

**Status:** Production brief. Music rights are pending (see §6).

---

## 1. Gate 3 rules (mandatory)

- **Mute 100% of raw AI clip audio on import (−inf dB).** Every source MP4 in this repo carries generated or scratch audio. None of it goes into a delivered mix. The `guide_*_48k24b.wav` files extracted by the finishing scripts are timing references only.
- **Clean 4-stem mix only:**

| Stem | Name | Contents |
|---|---|---|
| 1 | **VO / dialogue** | Optional narration or lines. Currently none recorded. If there is no VO, deliver the stem as silence of full program length. |
| 2 | **Foley / SFX** | Engines (Porsche flat-six, Huracán V10, Hilux diesel), tire spray, wet stone, gravel, suspension, wipers, indicator, cooling ticks, hammock, mug, kettle, pour, steam. Surface-grounded and matched to the visible vehicle. |
| 3 | **Score** | Restrained music: low drone at the start, felt piano and strings toward the end. Low or muted during the chase. Includes the diegetic Hilux stereo cue where it plays (see §6). |
| 4 | **Ambience** | Continuous rain, wet-road hiss, wind, canyon and forest tone. Runs under the whole spot without gaps. |

- Zero ghosted cross-dissolves in picture; audio transitions follow the picture cuts. Use short equal-power audio crossfades only to avoid clicks, never to hide a picture dissolve.
- **Never deliver a silent cut.** A review cut sent to Mark must carry the 4-stem mix.
- Sound sources must be real recordings or original recordings with documented licences (CC0, licensed library, or commissioned). Record source, URL, licence and author for every element.

---

## 2. Delivery loudness profiles

| Profile | Integrated loudness | True peak | Use |
|---|---|---|---|
| **Broadcast TV** | **−24.0 LKFS ±1.0** (ATSC A/85; EBU R128 is −23.0 LUFS ±0.5 — confirm the broadcaster's spec) | **≤ −2.0 dBTP** | TV delivery masters |
| **Digital / Web** | **−14.0 LUFS** | **≤ −1.0 dBTP** | Online, social, web review |

- Make a separate print master per profile from the same stem mix. Do not deliver the web mix to TV.
- Measure the full program after limiting with `ffmpeg -i <file> -af ebur128=peak=true -f null -` and record integrated loudness, loudness range and true peak in the QC notes.
- The earlier target of −15.0 to −14.5 LUFS in `pipeline/08-audio/README.md` and `pipeline/09-final-exports/README.md` is superseded by these two profiles.
- Format: 48 kHz, 24-bit PCM, stereo. Check mono compatibility and phone-speaker intelligibility.

---

## 3. Stem delivery spec

For each delivery cut and each loudness profile:

| File | Content |
|---|---|
| `TEMP_ROUGH_<cut>_<profile>_STEM1_VO.wav` | Stem 1 (silence if no VO) |
| `TEMP_ROUGH_<cut>_<profile>_STEM2_FOLEY_SFX.wav` | Stem 2 |
| `TEMP_ROUGH_<cut>_<profile>_STEM3_SCORE.wav` | Stem 3 |
| `TEMP_ROUGH_<cut>_<profile>_STEM4_AMBIENCE.wav` | Stem 4 |
| `TEMP_ROUGH_<cut>_<profile>_PRINTMASTER.wav` | Full mix |

- All stems start at the first frame of picture, have identical length, and are 48 kHz / 24-bit stereo.
- Broadcast deliveries may also need M&E (music and effects without VO) — confirm with the broadcaster.
- Drop the `TEMP_ROUGH_` prefix only after Mark approves the cut.

---

## 4. Sound narrative per beat (working 1195-frame timeline)

Spotting detail is in [`cut-a-sound-spotting-and-mix-cue-sheet.csv`](cut-a-sound-spotting-and-mix-cue-sheet.csv). If the creative brief's chronology change (pour before hammock) or cutdowns are approved, re-spot to the new order.

| Beat | Story moment | Stem 2 Foley/SFX | Stem 3 Score | Stem 4 Ambience |
|---|---|---|---|---|
| 0A | Three vehicles waiting | Three idles: flat-six left, V10 center, diesel right | Low restrained drone | Rain begins before picture |
| 0 v13 | Aerial chase | Flat-six and V10, wet spray | Low or muted | Canyon wind, rain |
| 0B | Fork split | Supercars recede left; Hilux diesel and gravel pull right; indicator | Low | Rain |
| 1 v10 | Banked pursuit | Condition B overtake pass across f263→f264; V10 left, flat-six right; tire hiss | Low or muted | Wet-road hiss |
| 2A | Porsche cockpit | Cabin-muffled flat-six, wipers | Low | Rain on glass, muffled |
| 2B | Huracán cockpit | Enclosed V10, downshift, wipers | Low | Cabin rain |
| 2C-ext | Hilux rock crawl | Diesel torque, tire on wet stone, suspension, puddle splash | Low | Forest rain |
| 2C-cab | Albert driving, calm | Soft diesel hum, wipers, cab rattle | Diegetic stereo cue "Bato sa Buhangin" (rights pending) or cleared fallback, EQ'd like a car stereo | Rain on cab roof |
| 3A | Summit reunion / payoff | Engines settle, cooling ticks | Drone fades | Open summit rain, wind |
| 4A | Hot ube pour (proposed before 3B) | Kettle, pour, steam, mug | Felt piano enters, restrained strings | Awning rain |
| 3B | Hammock with hot mug | Hammock rope, mug settle | Piano continues | Awning rain |
| 4B | End card | — | Resolving chord | Rain tail fades out |

Stem 1 (VO) is reserved across all beats; no VO is recorded.

---

## 5. Mix notes

- Keep the ambience continuous across cuts so the storm feels like one place.
- Engine sounds must match the visible car: flat-six for the Porsche, V10 for the Huracán, diesel for the Hilux.
- The pour and steam should be clearly audible; they carry the product moment.
- Duck score under the diegetic stereo cue and under any VO.

---

## 6. Music-rights gate

**Requested cue:** "Bato sa Buhangin" (Cinderella, 1989, Vicor Music), played diegetically from the stereo in Albert's Hilux cab (Beat 2C-cab).

- Mark wants this cue and has said licensing will be handled later.
- **Status: RIGHTS PENDING.** Both the **master recording** licence and the **synchronization** licence (composition) are required, plus territory, term, media (TV, digital, social), paid-media and cutdown rights.
- Until written clearance is recorded here, the cue must not appear in any delivered or published cut. Internal `TEMP_ROUGH_` timing tests may use it only if Mark supplies the file, and must be labelled as rights-pending.
- **Cleared fallback requirement:** a fallback cue must be ready so the spot is never unairable. The fallback must be original commissioned music or a library track whose licence explicitly covers commercial advertising use, synchronization, the delivery territories and paid media. Record its source and licence here.
- **No fallback track is named as cleared.** None has been verified.
- The fallback should match the role of the cue: a Filipino song or warm acoustic cue that can plausibly play from a car stereo, subject to Mark's approval.

| Item | Status |
|---|---|
| "Bato sa Buhangin" master licence | PENDING |
| "Bato sa Buhangin" sync licence | PENDING |
| Audio file supplied by Mark | NOT RECORDED |
| Cleared fallback cue | NOT SELECTED |
| Fallback licence record | NONE |

---

## 7. Audio QC checklist

- [ ] All raw AI audio muted on import.
- [ ] Four stems present, same length, 48 kHz / 24-bit.
- [ ] Loudness and true peak measured for the correct profile.
- [ ] Music rights status recorded; fallback used if the requested cue is not cleared.
- [ ] No clipping, clicks or dropouts at cuts.
- [ ] Call Out Bullshit has reviewed the cut with sound before it goes to Mark.
