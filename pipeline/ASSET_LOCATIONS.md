# Media Vault Asset Locations — Active Supabase Vault & Google Drive Cold-Backup Mirror

> **Storage Architecture (`TOOL_ROLES.md` §3 & `CHIEF_OF_STAFF.md` §2):**
> - **Active CoS Production Vault:** **Supabase Private Storage** (`6` private buckets, `public = false`), synced via `python3 scripts/sync_supabase_assets.py pull|push` (`--execute` for live transfers; dry-run by default).
> - **Cold-Backup Mirror:** **Google Drive** private owner-only folder `'Euroblend Commercial - Media Vault (private)'` (`ID: 1nqnn5jxLl9NfnV6FpoPJeprsdR1qwPxk`, `shared = false`, zero link-public permissions), holding byte-verified cold backups of the `39` local gitignored workspace artifacts below.
> - **Independent Hash Authority:** Every row below is cross-checked on CI by `python3 scripts/verify_edl_integrity.py --ci` against the independent committed manifest [`pipeline/01-original-footage/vault-manifest.json`](01-original-footage/vault-manifest.json) (this Markdown file never self-approves its own hashes).

---

## Cold-Backup Mirror Hierarchy (Google Drive) & Active Supabase Bucket Mapping

| Folder Path | Google Drive Folder ID | Sharing State |
|---|---|---|
| **`Euroblend Commercial - Media Vault (private)`** *(Vault Root)* | `1nqnn5jxLl9NfnV6FpoPJeprsdR1qwPxk` | **Private (`owner` only — not shared, not link-public)** |
| `pipeline/` | `1Q6fqftp1bgpp8_Z8SZohnnNIIvfCPmpc` | Inherits private owner-only ACL |
| `pipeline/02-approved-references/` | `1cmjz6ZZF9iApayEdyntw2xCKrbz8llYA` | Inherits private owner-only ACL |
| `pipeline/03-ai-generated-footage/` | `1T3z4PVgfivNOk3XoUyTXTtQmRTQrvV1L` | Inherits private owner-only ACL |
| `pipeline/04-contact-sheets/` | `1fgJ2X7vPNz_YW3SKf4Qebijlmy9KIgpq` | Inherits private owner-only ACL |
| `pipeline/07-timeline-assets/` | `1aS8iyLy-wvEMIv7TP83xkTBUmWk8zBC7` | Inherits private owner-only ACL |
| `pipeline/07-timeline-assets/finished_v2/` | `1rUyZxHX_QDHd4EiUrEKNYHSrT-fki4zP` | Inherits private owner-only ACL |
| `pipeline/08-audio/` | `1MJ8uaBYkP-74iP1CJJdSPtWlhlMpbyeP` | Inherits private owner-only ACL |
| `pipeline/08-audio/stems_48k24b/` | `1zcFr2exHuFP7cEASKPKRyiVHnStf7Cqw` | Inherits private owner-only ACL |

- **Total Backed-Up Files:** `39`
- **Total Size:** `86,857,742` bytes (`82.83 MiB`)
- **Post-Upload Round-Trip SHA-256 Verification:** `39/39` matched (`100%` byte-exact readback verified; local originals untouched)

---

## 1. Staged References (`pipeline/02-approved-references/`) — `5` files (`4,981,877` bytes)

| Pipeline Path (`filename`) | Size (Bytes) | Verified SHA-256 (Local & Post-Upload Drive Readback) | Google Drive File ID |
|---|---:|---|---|
| `pipeline/02-approved-references/1857.jpg` | `137590` | `fee89d2df9b34c329380ba85649aab98e55773951efb54023dc389041966052f` | `142E-qGP3mZa4llqB9Fv0nM1f_vti15Lj` |
| `pipeline/02-approved-references/1862.jpg` | `131626` | `f4a7e5a7227293724b9251ca6697c045d3b81414fc796a3ea6741a53e824f9ec` | `1ihCsrJgwjcn9MX6BVhUiyg_AS6xlXu5C` |
| `pipeline/02-approved-references/2455.png` | `1012046` | `75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9` | `1CZZLkJu1IXUE_96e0YxbwLsUlBM4lcXv` |
| `pipeline/02-approved-references/2456.png` | `1012046` | `75a311b46c4a798217791e526beb85093d7fc573e27e8e8b8b45041f1f1c84e9` | `1zCuA9zemltEudenVnNVsov_kvxG7x5hs` |
| `pipeline/02-approved-references/2456_highres_c2f0bb6.png` | `2688569` | `d288a93b39ad35443cdd132f74217af930e53d6511151ef882a6a8c84bc7f8c4` | `1SO-tnEUVftXvEB9lfAXHbXfTX6ZRv-w2` |

## 2. Raw Google Flow Exports (`pipeline/03-ai-generated-footage/`) — `2` files (`24,546,192` bytes)

| Pipeline Path (`filename`) | Size (Bytes) | Verified SHA-256 (Local & Post-Upload Drive Readback) | Google Drive File ID |
|---|---:|---|---|
| `pipeline/03-ai-generated-footage/0B_fork-split_omni-1.2-flash_v01.mp4` | `12866233` | `30dfd4f10e1e2b3ad65c7a76d38ff54b3c57728d1b7180b4f6275172ddbcdd82` | `1LS7l8fYU4EPp8x4BSIu5xrFgYlKNqR4H` |
| `pipeline/03-ai-generated-footage/2C-ext_hilux-stone-attack_omni-1.2-flash_v01.mp4` | `11679959` | `1b78094ab252e85c2d7ff5aee309feadb66c7afa767a19ef1c6ab5d1aa672f94` | `1N7YJFeQxsDO25m9y7L5Agtb-TNdfNa0F` |

## 3. Conformed `1080p24` Timeline Segments (`pipeline/07-timeline-assets/finished_v2/`) — `8` files (`42,064,278` bytes)

| Pipeline Path (`filename`) | Size (Bytes) | Verified SHA-256 (Local & Post-Upload Drive Readback) | Google Drive File ID |
|---|---:|---|---|
| `pipeline/07-timeline-assets/finished_v2/cutA_03_beat0B-fork_graded_72f_1080p24.mp4` | `6538325` | `52dd6c0e6b8a146083130205f9b0b8012c055af8d74c55da92019d6dae10970f` | `1QdLSO7KJt6BfIyuenk49MMGV8dYqceM2` |
| `pipeline/07-timeline-assets/finished_v2/cutA_04_beat1-v10_graded_115f_1080p24.mp4` | `6441706` | `cd62f0ba6f64da4ce9a6bc392c249d1736d567e6606e4e78c040109c383db8a2` | `1Ylju0Zw9UhhC6iQ4RPnnQWKGfTimMb1y` |
| `pipeline/07-timeline-assets/finished_v2/cutA_05_beat2A-fallback_graded_96f_1080p24.mp4` | `5030626` | `75cce8fcdbf303c32d9690b6954fa4e6523845e7f6db383a397f4962565a496b` | `1Ac8vSJOn2PjHpP2RlbKOUMt6M0XITbYx` |
| `pipeline/07-timeline-assets/finished_v2/cutA_06_beat2B-v3_graded_77f_1080p24.mp4` | `3706772` | `47a5ea1a2419473fd82085e1941fbc24a8bb7f01376a50148e2bfacdb9dae59b` | `11FVbkxec6jRQ3X9RhiojqxDf74pXdhC1` |
| `pipeline/07-timeline-assets/finished_v2/cutA_07_beat2C-ext_graded_77f_1080p24.mp4` | `5991453` | `bc2253f6c3d90549eaeaf77f5f504ae390bb3fcc3737f3e367f56dd7b74cb32a` | `1KjHuPqrSw1-o4ZPqpdVRpG1z7uQ50qDC` |
| `pipeline/07-timeline-assets/finished_v2/cutA_10_beat3B-v3_decal-cleaned_graded_132f_1080p24.mp4` | `6937238` | `f105b5be0af951c2da04d0318f0a5c5431123047a5d34e533254595a9b208b08` | `1-4gJ-tN_ciIG3rEokEzmVgGydM7HBEER` |
| `pipeline/07-timeline-assets/finished_v2/cutA_11_beat4A-v2_graded_110f_1080p24.mp4` | `4909775` | `8a4fe7938d0824e0049c82a17b0a8b6c6aac8641308bf7e85eeab04c512848c9` | `1yfi60uBJePSYTF4e8Z9EKZpC3NiOK-he` |
| `pipeline/07-timeline-assets/finished_v2/cutA_12_beat4B-endcard_graded_72f_1080p24.mp4` | `2508383` | `4e019625d9000158c2517214a1c8b730c008dc4f78663da0255dafa783f4b78a` | `13EIvbqO4urXxRRceYuQlmN0FI8_mtYuZ` |

## 4. `48 kHz / 24-bit` WAV Timing Stems (`pipeline/08-audio/stems_48k24b/`) — `8` files (`9,012,944` bytes)

| Pipeline Path (`filename`) | Size (Bytes) | Verified SHA-256 (Local & Post-Upload Drive Readback) | Google Drive File ID |
|---|---:|---|---|
| `pipeline/08-audio/stems_48k24b/guide_0B_fork_48k24b.wav` | `864102` | `18e5cd776a07a24528e807b9f2b058526fa28feb82992acb9a0b0108b27bc024` | `1ul-pZfEcyG3Jx4ZxhXJvnr3N8AyusCHl` |
| `pipeline/08-audio/stems_48k24b/guide_1_v10_48k24b.wav` | `1380102` | `a3fee3cb09296f4021960ac96534f2a6ffebdce2d0c3e6b90757b9d8817459b9` | `1WhgzABBn2Ur7IFf3cIq3qjvIbXhjP0zw` |
| `pipeline/08-audio/stems_48k24b/guide_2A_v2_fallback_48k24b.wav` | `1152230` | `4960e1073445e0e5438445435f4a5cd1a034c9fa31e58e5fa8e55df4a34d511b` | `1iBkXf_pplId8ph_WhdXtS-HCHCM7GKCo` |
| `pipeline/08-audio/stems_48k24b/guide_2B_v3_48k24b.wav` | `924102` | `2d9219f86b3511bb20066acc1fb86f40517251ef77d7ff3ae0bdcae43ef62988` | `1zHUVV874g4D2Rc9XdGlvN9VxzBPsHh9-` |
| `pipeline/08-audio/stems_48k24b/guide_2C_ext_48k24b.wav` | `924102` | `3e07d552a9fb63080f3f2de989ff63851e590cdfea0606269a15c41e694f531a` | `1zqniwmEgtwq9mKkLLE9hMF-gyLsAYTiD` |
| `pipeline/08-audio/stems_48k24b/guide_3B_v3_cleaned_48k24b.wav` | `1584102` | `ef08084c751a4e51a1aee093799347abef71cff329bd51770f22aee6852c3460` | `1RXnx3ZQWxM9rGZ_8nY_1CKqF4XqUWrze` |
| `pipeline/08-audio/stems_48k24b/guide_4A_v2_48k24b.wav` | `1320102` | `786140ce088ff4fc8fcb7c8d007796785ec2b8aff1b8c6fb3eb7e9079cecb021` | `1FWgGnJFZYz2QGLaNmA9zJXjJVel1seCc` |
| `pipeline/08-audio/stems_48k24b/guide_4B_endcard_48k24b.wav` | `864102` | `42001b7585f2c9131be34daa810fb3863d4730808dd4b2f37516d5e615481a17` | `1_Px-HePlLXzWW_67Rx1OwnOkfhHqinTm` |

## 5. Media QC Contact Sheets (`pipeline/04-contact-sheets/`) — `16` files (`6,252,451` bytes)

| Pipeline Path (`filename`) | Size (Bytes) | Verified SHA-256 (Local & Post-Upload Drive Readback) | Google Drive File ID |
|---|---:|---|---|
| `pipeline/04-contact-sheets/cs_0B_fork-split_omni-1.2-flash_v01_4x4.jpg` | `590624` | `732b869180634be5d476e228de0527376dc3dfbe6c8cf2509410b6c958c5c590` | `1a_-sVfMTuwy-Djx1xdO08V5YWYwaDOV-` |
| `pipeline/04-contact-sheets/cs_2C-ext_hilux-stone-attack_omni-1.2-flash_v01_4x4.jpg` | `651185` | `627544c88ecb25bd5c08df1172dfa81268c72a071d5700b287f25dd0ecbdb78d` | `10cSCsHXQHxlU5u5XvDJlaBlzWmsc5-r2` |
| `pipeline/04-contact-sheets/cs_7Cs6X.jpg` | `351680` | `c10d81e00d2eda014146438b7e51df6a8bd3059a8777977c6d60a36a7990ffd0` | `1LW46RMzJmHPfirnYvPUkkAyc6FVbAHz6` |
| `pipeline/04-contact-sheets/cs_9Tv0D.jpg` | `341928` | `a387d304e9361bd39af4ed7019366ffb2a852a9847be29a965eba3ecc98f1320` | `15vgWmimoxFAiKhQX-j5CjWLoBzkM0ncC` |
| `pipeline/04-contact-sheets/cs_Uo0vI.jpg` | `270588` | `de4735ed1c4a0554133e489a84794f45690a3c65b1d273336752f9d4bd3e7c00` | `1uv6Bb6XuAdTVg-eHDsvUxS2sjq6vTeTX` |
| `pipeline/04-contact-sheets/cs_all_13_stills.jpg` | `465531` | `9cad5406c738cfa0fc9e5acea7bc2e612614a49f6c228b34fa243d0927f8b4a2` | `1i20HQyutuNQghXdmUe_-pQPRxPO_dJkC` |
| `pipeline/04-contact-sheets/cs_beat3-rear.jpg` | `313880` | `8524a951fafccba921fe6ce4152d169791d0c9ed9435c8d8d308e2a9b7f51ea9` | `1rThk65YrZheUdZnHY0HK2QQyjWNBaOm5` |
| `pipeline/04-contact-sheets/cs_beat4-pour_2.jpg` | `327895` | `11e5b9f34cd679d88a5e76aca53af3c854b1b29fd80ef47f2c2535448d65818c` | `1L75XVSw-50KPQlzsIOjhNv-uL4RwJAFC` |
| `pipeline/04-contact-sheets/cs_beat5b-hammock-v2.jpg` | `406275` | `b10ae34507febc42639ce91519a4e84ec8a4b33d3c221a36861543f0fc96460a` | `1N2lywTfJGseBxjBUVgRFITN0HSaimC0e` |
| `pipeline/04-contact-sheets/cs_beat5b-hammock-v3.jpg` | `384116` | `1af38d22927374cda0cad02bb6f2cc00a8475d7797ffb272b79da74f62544d72` | `1fgwzwNQycadaT1cEFRA49uFj2EMYYtAK` |
| `pipeline/04-contact-sheets/cs_beat5b-hammock.jpg` | `407123` | `ab0e7958c8541c6d8abdf628890e9b675b7c78632a32c18a04f29ba16ad39fa5` | `1VlSkFGwV2g-yVdQ5LOSIphogikPe564X` |
| `pipeline/04-contact-sheets/cs_huracan-cockpit.jpg` | `447809` | `5bf76cb1bae0efef7b476de7272405e502bbc0da9b605ddea562c4f7afa2f6aa` | `1p0oTEOLN7eu4XgPu5RlPUOfzfhuf85j_` |
| `pipeline/04-contact-sheets/cs_huracan-cockpit_1.jpg` | `447809` | `5bf76cb1bae0efef7b476de7272405e502bbc0da9b605ddea562c4f7afa2f6aa` | `1bX5xTjGnGIDYWbXBvoSk6OAyEocXu98c` |
| `pipeline/04-contact-sheets/cs_m9p72.jpg` | `229190` | `50a3a81890e3eba68e2bfdb79eb362b43de59672da7c0892fb143e6d0a8f8ed5` | `1hNoznvtfi3hPhKuY6Bxckyj_j2-Bl0p4` |
| `pipeline/04-contact-sheets/cs_oZPcu.jpg` | `347321` | `54fe6a8fbf421b0b706a9e5fcb4519802ddccd74140a7e5df82af23da4197078` | `1bmqp_0yYz70AZ_qhC8NutwWkaSzmYdiX` |
| `pipeline/04-contact-sheets/cs_rear-lock.jpg` | `269497` | `be537999b0603d80e7729a49f7288a357e244b9376918ea3e8ac89a923c4dd51` | `10262yBR6zFzeWB2__BEdntfasz94Qgq0` |

---

## Restore Procedure (Clean Clone / Fresh Workstation)

```bash
# 1. Dry-run active CoS vault restore plan across all 6 private Supabase buckets:
python3 scripts/sync_supabase_assets.py pull

# 2. Execute live pull from active Supabase Private Storage (requires SUPABASE_URL + SUPABASE_SERVICE_ROLE_KEY):
python3 scripts/sync_supabase_assets.py pull --execute

# 3. Verify all restored hashes against source-manifest.json & vault-manifest.json:
python3 scripts/verify_edl_integrity.py
```
