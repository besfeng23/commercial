# Euroblend Cut A — Creative Brief and Audience

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../CHIEF_OF_STAFF.md) wins on any conflict about authority, gates or rules. This brief governs audience, proposition, hook, payoff, brand memory and cutdown structure once Mark approves it.

**Status:** PROPOSED — needs Mark's approval. Nothing in this file changes the approved creative premise until Mark approves it.
**Scope:** Cut A (Huracán edition). Cut B follows the same audience and brand rules with its own rival car.

---

## 1. What Euroblend sells (from the brand's own site)

Checked on Dec 31, 2026 (Manila time) at https://drinkeuroblend.com and its linked pages `/products/ube-macchiato`, `/trade`, `/trade-sheet`.

| Site statement (quoted) | Where |
|---|---|
| "Café-inspired ube drink mixes for your own cup or your business. Discover eight flavors, then ask us about packs, prices and availability." | Home page |
| "Packaged drink mixes" | Home page |
| "Discover Euro Blend (Euroblend), a Filipino ube beverage collection in Parañaque, Metro Manila. Explore ube latte, macchiato, cacao and salted caramel." | Home page meta description |
| Eight flavors: "Ube Macchiato, Ube Criollo Cacao, Ube Criollo with Salted Caramel, Salted Caramel Latte, Vanilla Latte, Classic Ube Latte, Deep Ube Latte, and Ube Milk." | Home page FAQ |
| "From merienda to a favorite café moment, ube is a taste many Filipinos know." | Home page, Our story |
| "Follow the instructions on the actual product packaging. Exact water volume, temperature, serving size and hot or iced preparation have not been confirmed." | Site concierge knowledge (`/concierge-knowledge.js`) |
| Carton and sachet artwork is shown "for reference"; pack sizes must be confirmed with the team. | Product page and concierge knowledge |

**What this means for the commercial**

- Euro Blend sells **packaged, café-inspired ube drink mixes** in eight flavors, for home cups and for cafés, hotels and retailers. The wordmark on the site reads **EURO BLEND**, with **THE UBE COLLECTION**.
- The site does **not** confirm hot or iced preparation. The commercial shows **hot** ube because Mark's standing brand rule requires hot ube only. That is an owner rule, not a site claim.
- The site does not publish approved product claims, prices or preparation facts. Do not add any.
- **OPEN for Mark:** which product/category cue appears on screen (for example the Classic Ube Latte carton or sachet), and the approved packaging artwork file. No packaging artwork is in this repository. Do not generate a package from text; a generated pack would be an invented SKU.

---

## 2. Target audience — PROPOSED, pending owner sign-off

The repository baseline did not lock an audience demographic. The following proposal is grounded in the approved narrative (stormy mountain drive, Albert's overland Hilux, hammock shelter, hot ube) and the brand site's framing of ube as a familiar Filipino taste *"from merienda to a favorite café moment"* — **PROPOSED, pending Mark's explicit sign-off**:

**Primary audience (PROPOSED — pending owner sign-off):** Adults aged **26–48** living in Metro Manila and major Philippine urban centers, who drink specialty coffee or craft lattes regularly, buy café-quality beverages for home or weekend trips, and gravitate toward outdoor, road-trip, and overlanding culture. They know ube from Filipino merienda heritage and embrace it as an elevated modern hot craft latte.

**Secondary audience (PROPOSED — pending owner sign-off):** Café, hotel, and specialty retail buyers evaluating packaged beverage programs (`drinkeuroblend.com` addresses *"cafés, hotels, retailers and resellers"*). The broadcast spot targets the `26–48` consumer audience while reinforcing premium brand stature for trade screenings.

**What should move them (PROPOSED):** Earned calm over status noise. The supercars deliver speed and spectacle; Albert chooses his own mountain trail and arrives at shelter, rain on canvas, and a steaming stoneware cup. Viewers connect that warm pause directly to **EURO BLEND**.

**Where they will see it (PROPOSED):** Philippine broadcast TV (`30 s` / `720 f` hero), digital/connected-TV (`45 s` / `1080 f` director's cut), and social cutdowns (`15 s`, `6 s`, `9:16`).

**How to judge "hits the audience" (Gemini Pro Web red-team + Vercel blind recall gate):** A cold first-time `26–48` viewer with zero prior Euro Blend exposure must answer after a single `1x` viewing: **(a)** what happened (the Hilux took the rough shortcut trail for the camp pause rather than racing), **(b)** what the product is (a hot ube craft latte / ube drink), and **(c)** the brand name (**Euro Blend**). Any cut failing **(b)** or **(c)** fails regardless of technical QC.

---

## 3. Single-minded proposition (proposed)

**Euro Blend: the warm pause at the end of the adventure. The art of ube.**

One message only: after the road, the reward is a hot cup of ube, and that cup is Euro Blend. The cars and the shortcut exist to set up that pause.

Premise kept from the approved direction: *"Two supercars take the road. Albert takes the adventure."* Not a race film. Albert is not trying to beat the supercars.

---

## 4. Problems in the current 49.8 s working timeline

| Problem | Evidence | Fix in this brief |
|---|---|---|
| The first 8 s read as a generic car ad: 3.5 s of three stationary car rears (0A), then 4.5 s of the aerial chase (0 v13). | `production/cut-a-master-plan.md` timeline | §5 hook |
| No payoff at the summit: 3A shows three parked cars with nobody visible, so Albert's route choice has no consequence. | Master plan 3A; mission-06 prompt | §6 payoff |
| Chronology break: 3B shows Albert in the hammock already holding a full steaming mug, then 4A pours the ube. | Master plan 3B/4A; `beat5b-hammock.mp4` QC notes a speckled mug with ube steam | §7 chronology |
| Euro Blend is on screen for 3.0 s of 49.8 s (6%); the pour is 4.58 s (9%); supercars take about half the runtime. | Master plan frame table | §8 brand memory |
| A first-time viewer is not told what Euro Blend sells. | End card text only | §8 brand memory |
| 49.7917 s fits no standard TV slot. | Master plan | §9 cutdowns |

---

## 5. Early staging & route-choice hook (`4.5–6.5 s`, PROPOSED)

- **`0A` launch hold & roll-off:** **`1.5–2.5 s`** (`36–60` frames) — crisp establishment of the three-vehicle lineup and staggered roll-off without dragging like a static car showcase.
- **Hook landed by `4.5–6.5 s`** (`108–156` frames): Following the brief wet-canyon climb (`0 v13`), the **`0B` mountain fork split** completes by **`5.5 s`** in the `30 s` TV hero (`f131`) and by **`6.5 s`** in the `45 s` director's cut (`f155`), making the Hilux's deliberate overland shortcut unmistakable within the opening hook window.

---

## 6. Emotional arc and summit payoff (PROPOSED)

| Stage | Beats | Viewer feeling |
|---|---|---|
| Hook (`0.0–6.5 s`) | `0A` roll-off + `0 v13` climb + `0B` fork | Immediate intrigue: why did the overland Hilux turn off the highway? |
| Contrast | `1 v10`, `2A`, `2B` supercar tarmac drive vs `2C-ext` stone crawl & `2C-cab` calm Hilux cab | High-strung speed vs grounded ease |
| Payoff | `3A` summit camp reunion | Earned recognition: the shortcut led to shelter and camp |
| Warmth | `4A` hot ube pour → `3B` hammock holding the steaming mug | Appetite, dry shelter under rain, tactile comfort |
| Brand | `4B` 4-line vector end card over moving rain | Clear recall: **EURO BLEND** + hot ube craft latte |

---

## 7. Chronology fix: `4A` pour before `3B` mug (PROPOSED)

Both delivery cutdowns enforce **`3A` summit → `4A` hot royal-purple ube pour into speckled stoneware mug → `3B` Albert in hammock holding that freshly poured steaming mug → `4B` end card**, eliminating the legacy `1195 f` working-timeline continuity break where the full mug appeared prior to pouring.

---

## 8. Brand-memory requirements (`22–28%` target, PROPOSED)

1. **Dedicated ube + brand memory target:** **`22–28%`** of runtime allocated to unmistakable product + brand beats (`4A` hot ube pour + `3B` hot ube mug moment + `4B` end card):
   - **`30 s` TV Hero (`720 f`):** **`≥ 7.5 s` (`≥ 180 f`)** mandatory floor — EDL template allocates **`8.0 s` (`192 f` = `26.7%`)**.
   - **`45 s` Director's Cut (`1080 f`):** **`≥ 11.5 s` (`≥ 276 f`)** mandatory floor — EDL template allocates **`12.0 s` (`288 f` = `26.7%`)**.
2. **4-Line End-Card Lockup (`Beat 4B` — official vector composite over live moving rain plate):**
   - Line 1: **`EURO BLEND`**
   - Line 2: **`HOT UBE CRAFT LATTE`** *(category clarifier line — **PROPOSED pending Mark's approval**)*
   - Line 3: **`The art of ube.`**
   - Line 4: **`drinkeuroblend.com`**
3. **Supercar share ceiling:** Supercar-only highway/cockpit shots stay at or below **`35%`** of the `30 s` TV hero (`28.3%` in the `720 f` template).
4. **Approved packaging cue:** Still **OPEN** pending official carton/sachet vector artwork from Mark; never generate synthetic packaging from text.

---

## 9. Authoritative Cutdown Templates (`24 fps`, exact frame sums)

Machine-verifiable CSV templates live in `pipeline/07-timeline-assets/` and are audited by `python3 scripts/verify_edl_integrity.py --ci`:

### 9.1 `30 s` TV Hero — [`tv-hero-30s-720f-edl-template.csv`](../pipeline/07-timeline-assets/tv-hero-30s-720f-edl-template.csv) (`720` frames = `30.0000 s`)

| Order | Beat | Frames | Seconds | Cumulative Out | Notes |
|---:|---|---:|---:|---:|---|
| 1 | `0A` | `36` | `1.50` | `1.50 s` | `1.5–2.5 s` rule (`PENDING` Veo 3.1 from `2456_highres_c2f0bb6.png`) |
| 2 | `0_v13` | `48` | `2.00` | `3.50 s` | Locked aerial chase (`PENDING` true v13 master ingest) |
| 3 | `0B` | `48` | `2.00` | **`5.50 s`** | **Hook landed at `5.50 s` (`4.5–6.5 s` window)** |
| 4 | `1_v10` | `60` | `2.50` | `8.00 s` | Banked wet pursuit (`rear-lock.mp4`) |
| 5 | `2A_v2` | `48` | `2.00` | `10.00 s` | Native `1080p` Porsche 992 cockpit (`PENDING` Veo 3.1) |
| 6 | `2B_v3` | `48` | `2.00` | `12.00 s` | Huracán rival cockpit (`huracan-cockpit.mp4`) |
| 7 | `2C-ext_v2` | `72` | `3.00` | `15.00 s` | Hilux stone crawl & puddle splash |
| 8 | `2C-cab_v3` | `72` | `3.00` | `18.00 s` | Hilux cab (`≤ 2.5 s` face + wheel insert; `PENDING` Veo 3.1) |
| 9 | `3A_v1` | `96` | `4.00` | `22.00 s` | Summit reunion / camp shelter (`PENDING` Veo 3.1) |
| 10 | `4A_v2` | `60` | `2.50` | `24.50 s` | **Hot ube pour (`4A` before `3B` mug)** |
| 11 | `3B_v3` | `60` | `2.50` | `27.00 s` | Albert hammock holding steaming mug |
| 12 | `4B` | `72` | `3.00` | `30.00 s` | 4-line vector end card over live rain (`PENDING` brand kit) |
| | **Total** | **`720`** | **`30.00`** | | **Ube + Brand (`4A+3B+4B`) = `192 f` = `8.00 s` (`26.7%`, `≥ 7.5 s`)** |

### 9.2 `45 s` Director's Cut — [`directors-cut-45s-1080f-edl-template.csv`](../pipeline/07-timeline-assets/directors-cut-45s-1080f-edl-template.csv) (`1080` frames = `45.0000 s`)

| Order | Beat | Frames | Seconds | Cumulative Out | Notes |
|---:|---|---:|---:|---:|---|
| 1 | `0A` | `48` | `2.00` | `2.00 s` | `1.5–2.5 s` rule (`PENDING` Veo 3.1) |
| 2 | `0_v13` | `60` | `2.50` | `4.50 s` | Locked aerial chase (`PENDING` true v13 master ingest) |
| 3 | `0B` | `48` | `2.00` | **`6.50 s`** | **Hook landed at `6.50 s` (`4.5–6.5 s` window)** |
| 4 | `1_v10` | `108` | `4.50` | `11.00 s` | Banked wet pursuit (`rear-lock.mp4`) |
| 5 | `2A_v2` | `96` | `4.00` | `15.00 s` | Native `1080p` Porsche 992 cockpit (`PENDING` Veo 3.1) |
| 6 | `2B_v3` | `72` | `3.00` | `18.00 s` | Huracán rival cockpit (`huracan-cockpit.mp4`) |
| 7 | `2C-ext_v2` | `72` | `3.00` | `21.00 s` | Hilux stone crawl & puddle splash |
| 8 | `2C-cab_v3` | `120` | `5.00` | `26.00 s` | Hilux cab (`≤ 2.5 s` face + wheel/stereo insert; `PENDING` Veo 3.1) |
| 9 | `3A_v1` | `168` | `7.00` | `33.00 s` | Summit reunion / camp shelter (`PENDING` Veo 3.1) |
| 10 | `4A_v2` | `102` | `4.25` | `37.25 s` | **Hot ube pour (`4A` before `3B` mug)** |
| 11 | `3B_v3` | `90` | `3.75` | `41.00 s` | Albert hammock holding steaming mug (native `1:1` frames) |
| 12 | `4B` | `96` | `4.00` | `45.00 s` | 4-line vector end card over live rain (`PENDING` brand kit) |
| | **Total** | **`1080`** | **`45.00`** | | **Ube + Brand (`4A+3B+4B`) = `288 f` = `12.00 s` (`26.7%`, `≥ 11.5 s`)** |

### 9.3 `15 s` (`360 f`), `6 s` (`144 f`) & `9:16` Vertical Social Derivatives

- **`15 s` (`360 f`):** `0B` (`48 f`) → `2C-ext` (`36 f`) → `2C-cab` (`48 f`) → `3A` (`48 f`) → `4A` pour (`60 f`) → `3B` mug (`48 f`) → `4B` end card (`72 f`) = `360 f` (`180 f` / `50%` ube + brand).
- **`6 s` (`144 f`):** `4A` pour (`48 f`) → `3B` mug (`36 f`) → `4B` end card (`60 f`) = `144 f`.
- **`9:16` (`1080×1920`):** Reframe strictly from native `≥ 1080p` sources or dedicated Gate 2 vertical keyframes, keeping faces, mug, pour stream, and 4-line end card clear of top `250 px`, bottom `420 px`, and right `150 px` platform UI zones.

---

## 10. Open Owner Sign-Off Items (Gated Under `CHIEF_OF_STAFF.md` HS-5)

1. Sign off on **PROPOSED `26–48` primary target audience** (§2), proposition (§3), `4.5–6.5 s` hook (§5), summit payoff (§6), and `4A → 3B` pour-before-mug chronology (§7).
2. Sign off on the **PROPOSED end-card category line `HOT UBE CRAFT LATTE`** (§8) and supply official **EURO BLEND** vector logo + packaging artwork for `commercial-brand-kit`.
3. Confirm **`30 s` (`720 f`) TV Hero + `45 s` (`1080 f`) Director's Cut** as active delivery masters alongside the legacy `1195 f` working assembly.
