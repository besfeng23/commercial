# Asset Manifest

> **Source of truth:** [`CHIEF_OF_STAFF.md`](../CHIEF_OF_STAFF.md) wins on authority, gates and rules. Newer `pipeline/` evidence wins over this file on asset status, hashes, frame counts and reference identity. Status synced on branch `chore/gemini-audit-broadcast-readiness`.

**Repository:** `besfeng23/commercial`  
**Audited commit:** `a2f3643c6d0d602801bbd43ad485f321d6bcf7de`  
**Audit branch:** `chore/production-archive-audit`  
**Scope:** Inventory and visual inspection of every committed JPG; inventory and blob-identity checks for every MP4. No media files are modified, renamed, transcoded, or deleted by this audit.

**Correction (Mission 01, `pipeline/10-qc-evidence/mission-01-media-qc-report.md`):** commit `1f2c379` added `beat4-pour (2).mp4`, so the baseline is **13 JPG + 13 MP4 = 26 files**. All 13 MP4s were decoded, measured and visually inspected. The 12-MP4 / not-decoded statements below describe only the earlier `a2f3643` audit.

## Inventory summary

| Type | Files | Distinct Git blob SHAs | Review status |
|---|---:|---:|---|
| JPG | 13 | 10 | All 13 fetched and visually inspected |
| MP4 | 12 at `a2f3643`; **13** after `1f2c379` | 11 at `a2f3643`; **12** after `1f2c379` | All 13 decoded and visually inspected in Mission 01 |
| Total | 25 | — | Source assets preserved |

A matching blob SHA means Git stores identical file content at those paths. Similar-looking frames are not automatically considered duplicates unless their blob SHAs match.

## Still images

| Path | Blob SHA | Visual notes / disposition |
|---|---|---|
| `1798467116826.jpg` | `19b5264940ae712990a6fe327b5113df132026e1` | Two-car wet mountain-road rear three-quarter composition; Porsche EVE and white Huracán visible; no Hilux. |
| `1798467132590.jpg` | `19b5264940ae712990a6fe327b5113df132026e1` | Same Git blob as 1798467116826.jpg; duplicate path/content. |
| `1798467263955.jpg` | `5db2fcb39356de8b649930ae5f08c19a76504ab3` | Elevated winding-road establishing composition; two cars; no Hilux. |
| `1798467270725.jpg` | `abaded2763243efb19faf2d4e0b08107a582c320` | Rear tracking composition on wet bend; two cars; no Hilux. |
| `1798467276312.jpg` | `19b5264940ae712990a6fe327b5113df132026e1` | Same Git blob as 1798467116826.jpg; duplicate path/content. |
| `1798467283885.jpg` | `b9c2e4c60527753b5789b078ead0058635fc3429` | Wide rear tracking view; two cars; no Hilux. |
| `1798467288884.jpg` | `34a6671d749122cc83d1ff9e53861435844f1da3` | High/wide mountain-road view; two cars; no Hilux. |
| `1798467305316.jpg` | `bbdd1f1a65b9449aeb6fe35e0e77ad55fcb3fa5a` | Low rear lineup view of Porsche and Huracán; no Hilux. |
| `1798467312544.jpg` | `3dd3d93f9ea95d257634c9b05c74eafa167ba0cb` | Wide rear road composition; two cars. |
| `1798467316716.jpg` | `3dd3d93f9ea95d257634c9b05c74eafa167ba0cb` | Same Git blob as 1798467312544.jpg; duplicate path/content. |
| `1798467325794.jpg` | `66cbf56698509f9ddbefaad638947005f6fbd765` | Symmetrical rear two-car composition; no Hilux. |
| `1798467330433.jpg` | `f2c2c7de4b9eacb0e587931b183952dfad4535f5` | Distant rear two-car road composition; no Hilux. |
| `1798467338662.jpg` | `b7099420f2c6ae89fdb7923a1afc193e6cb20f1a` | Close rear two-car composition with EVE plate and Huracán blank mount; no Hilux. |

### Still-image findings

- The checked-in still-image set documents a two-car sequence: Miami Blue Porsche 911 and white Lamborghini Huracán.
- None of the 13 checked-in JPGs visibly establishes the charcoal-green topo-wrapped Toyota Hilux pop-up camper.
- Four paths resolve to two duplicated blobs: the 19b526… blob appears at three paths; the 3dd3d… blob appears at two paths.
- Do not delete or consolidate duplicates until the editor confirms that no external project, timeline, or link depends on the existing paths.
- The stills have not been renamed. Numeric filenames remain the source paths until a shot-by-shot mapping is approved.

## Video clips

All paths below were fetched through the GitHub file provider. Blob identity and approximate base64 payload length were recorded. At the time of this audit the videos were **not** decoded or watched frame-by-frame. Mission 01 later decoded and inspected all 13 MP4s; see the per-clip verdicts in `pipeline/10-qc-evidence/mission-01-media-qc-report.md` §2.

| Path | Blob SHA | Base64 payload characters (approx.) |
|---|---|---:|
| `7Cs6X.mp4` | `4e4d2d17afcd5a2641a3b9c3e8bb110457a611c8` | 2,072,916 |
| `9Tv0D.mp4` | `4f41a9496eb0f2e6b82502e2fbe5bcfc0701b724` | 2,242,596 |
| `Uo0vI.mp4` | `b787c2b6419208c07561660d66b2e223f250a4a2` | 1,373,848 |
| `beat3-rear.mp4` | `479399b78025a8c96f2d0295b3a2119819934a7b` | 3,731,048 |
| `beat5b-hammock-v2.mp4` | `9d25bb7ba46b2871d469900f732d3f96079bf414` | 1,840,284 |
| `beat5b-hammock-v3.mp4` | `e86e1f730fbfc310196519e3da43536c4c098403` | 955,656 |
| `beat5b-hammock.mp4` | `65b46265cc1aa64fbb2e1422a87107a3d20c86f0` | 4,833,908 |
| `huracan-cockpit (1).mp4` | `ddac2ba42ce78805d65a8654e37fd80600203402` | 5,045,204 |
| `huracan-cockpit.mp4` | `ddac2ba42ce78805d65a8654e37fd80600203402` | 5,045,204 |
| `m9p72.mp4` | `c60f01de3dcbfb129afe70482ff343efee7077c8` | 3,429,180 |
| `oZPcu.mp4` | `99b86e1ddaeedc0ff907a202f3daea4ce9d81991` | 1,999,276 |
| `rear-lock.mp4` | `f121eeb0ad75ff510bad540a63afbf917b86ceec` | 8,835,128 |

### Video identity findings

- `huracan-cockpit.mp4` and `huracan-cockpit (1).mp4` have the same Git blob SHA and are byte-identical copies.
- The three Beat 5B hammock paths have distinct blob SHAs. Their version order and preferred master cannot be inferred from filenames alone.
- Short opaque filenames (`7Cs6X.mp4`, `9Tv0D.mp4`, `Uo0vI.mp4`, `m9p72.mp4`, `oZPcu.mp4`) need editorial identification before they can be assigned to beats.
- No clip is marked approved/rejected based solely on its filename.

## Follow-up required for full media QC

1. Decode each MP4 in a media-capable environment and record duration, dimensions, frame rate, codec, audio presence, and SHA-256.
2. Generate contact sheets and review opening, middle, and closing frames for every clip.
3. Review each clip for vehicle identity, lane position, plate legibility, rain/grade continuity, camera direction, and cut compatibility.
4. Confirm the intended Beat 5B master and document the decision; retain all alternates.
5. ~~Add the approved 2455 launch-line plate only after its exact source file is supplied or committed.~~ Done in Mission 03/05 as gitignored local files: `2455.png` (= Flow-library `2456.png`, SHA-256 `75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9`, 1024×576) and the higher-resolution `2456_highres_c2f0bb6.png` (SHA-256 `d288a93b39ad35443cdd132f74217af930e53d6511151ef882a6a8c84bc7f8c4`, 1672×941), which is the official plate for new generation.
6. Albert references `1857.jpg` (primary) and `1862.jpg` (`+ 1862_upright.jpg`, secondary) are staged locally and gitignored; see `pipeline/02-approved-references/albert-continuity-register.md`.
7. Duplicate baseline paths (`huracan-cockpit (1).mp4`, `1798467132590.jpg`, `1798467276312.jpg`, `1798467312544.jpg`, `1798467316716.jpg`) are preserved untouched in Git per root-immutability rules and quarantined from timeline/prompt binding in `CHIEF_OF_STAFF.md` §6.2.
8. Gitignored media under `pipeline/` is actively managed in **Supabase Private Storage** (`6` private buckets via `scripts/sync_supabase_assets.py`) and cold-mirrored in private **Google Drive** ([`pipeline/ASSET_LOCATIONS.md`](../pipeline/ASSET_LOCATIONS.md), verified against [`pipeline/01-original-footage/vault-manifest.json`](../pipeline/01-original-footage/vault-manifest.json)).
