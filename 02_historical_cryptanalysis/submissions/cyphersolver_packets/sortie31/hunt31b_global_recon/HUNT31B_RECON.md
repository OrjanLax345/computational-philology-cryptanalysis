# Global Live-Main Cipher Recon — Track 31B

- **Generated (UTC):** 2026-12-21T18:40:44Z
- **Upstream Baseline:** `dbourdeau/cyphersolver` `main` at `85e5d6c437d0` (`2026-12-21T18:30:36Z`)
- **Catalogue Snapshot:** `7,569` entries (`status_as_of: 2026-10-21`), cross-checked against `SOLVED_CATALOGUE.md` (`1,123` precise IDs) and live space-encoded GitHub issue/PR searches
- **Filtered Non-Mexican Pools:** `735` clean open WWI-repository entries (`10` at solvability `4`), `235` clean open non-WWI online entries, `17` clean open image entries (`solv>=4`, direct open hosts)
- **Raw Downloads Policy:** All primary-source scans are stored locally under `_ia/` and **excluded from public mirroring**.

## Primary Rights & TDM Note

All #1–#3 targets below are **100% public-domain U.S. National Archives (`NARA`, RG 242, T1022)** captured German Naval Records fetched directly from `catalog.archives.gov` (`HTTP 200`, 300+ DPI TIFFs). The secondary index (`ww1ciphers.com/terms`) reserves rights in its original editorial text, annotations, translations, and TDM; **no editorial prose, annotations, or translations from that site are copied or mirrored here**. All transcriptions below were read directly from the downloaded public-domain NARA archival scans.

## #1 Recommended Primary Target — Catalogue `#3149`

- **Title:** Chef des Admiralstabes der Marine (Berlin) to GHQ, Hochseestreitkraefte, and Ostseestreitkraefte — *Eisenkreuz*, 13 September 1915
- **System:** German Imperial Navy *Verkehrsbuch (VB)*, 5-digit superenciphered codegroups (`key of 13 Sept 1915 missing`)
- **Archive:** `NARA RG 242, T1022, roll 1109, frame 0444` (`NAID 336860325`), plus enclosure `frame 0445` (warship newbuild list)
- **Scores:** `solvability=4`, `importance=4`, `difficulty=3`
- **Gate-1 Live Search (`dbourdeau/cyphersolver`):**
  - `0444 1109` → `1` raw, **`0` exact** (only unrelated PR `#1109`, Amidani 1447–48)
  - `78260 38791` → **`0` raw, `0` exact**
  - `Eisenkreuz 1915` → `1` raw, **`0` exact** (only unrelated PR `#1915`, Piccolomini `#2358`)
  - `3149 3153` → **`0` raw, `0` exact**
  - `SOLVED_CATALOGUE.md` → **`0` hits**
- **Direct Scan URLs (`HTTP 200`):**
  - `https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-1109/T1022-1109-00444.tif` (33,030,006 B)
  - `https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-1109/T1022-1109-00445.tif` (33,146,102 B, enclosure)

### Primary-Scan Transcription (`T1022-1109-00444.tif`, `4552×7256`)

```text
Eisenkreuz.  78260  38791 -  59720 ist 07714  53320
07713  01[3/5]32  90341  01[3/5]36  28205  die  09056  28173 .
Sie wird auf dem  53326  09541  02095  des  09084  28406
[struck: 09541]  29528 .  Sodann werden mit diesem  09541  02095  die
40345  79654  28450  09552  76857  06507  06838.
```

- **Active codegroups:** `26` (+ `1` struck-through duplicate `09541`)
- **Paleographic check:** Digit 3 of `01[3/5]32` and `01[3/5]36` should be tested as both `3` and `5`. Handwritten marginal note dated `14.3.16`, initialed `Boy-Ed 15/3` (Captain Karl Boy-Ed).
- **Structural Attack Vectors:**
  1. **Repeated bigram:** `09541 02095` occurs twice (`auf dem 53326 09541 02095 des` / `mit diesem 09541 02095 die`) — strong masculine/neuter singular noun-phrase grammar crib.
  2. **Dense prefix clusters:** `09xxx` (`09056`, `09084`, `09541`, `09552`), `28xxx` (`28173`, `28205`, `28406`, `28450`), `077xx` (`07713`, `07714` consecutive), `533xx` (`53320`, `53326`), `06xxx` (`06507`, `06838`), `01xxx` (`01[3/5]32`, `01[3/5]36`).
  3. **Enclosure crib:** `frame 0445` lists Imperial Navy newbuilds (*Wörth*, *Bayern*, *Lützow*, *Ers. Hertha*, *Elbing*, *Wiesbaden*, *Frankfurt*, *Ers. Gazelle–Cöln*, *Kbt. Meteor*, *Minendampfer C/D*, *Ers. Hohenzollern*) with seasonal groupings (*Frühjahr/Sommer/Herbst/Winter*).
  4. **Public-domain sibling NARA VB rolls:** `NAID 336948569` (roll `1210`, `768` frames), `336328948` (roll `579`, `1,147` frames), `336403798` (roll `656`, `1,173` frames), `336553277` (roll `800`, `1,018` frames), `336946977` (roll `1208`, `625` frames) all hit `Verkehrsbuch` in NARA's OCR index.

## Verified Backups (All `0` Exact GitHub Hits, `0` `SOLVED_CATALOGUE` Hits)

| Rank | Cat ID | Target | System | Groups | Source Status | Exact GH Hits |
|---|---|---|---|---:|---|---:|
| 2 | `#3153` | *Aus dem Felde* → Admiral Berlin / Konstantinopel (`K.Z. 54795` / unclipped repeat `K.Z. 55844`, 12 Aug 1918, Caucasus / von Kress / Novorossiysk) | VB 5-digit | `32` (`9/10/8/5`) | Public-domain NARA `T1022-0708-00284/00287/00289.tif` (`HTTP 200`) | `0` |
| 3 | `#3152` | Bülow (GHQ) → Admiralstab Berlin (`Nr. 2101`, 28 Jun 1916, censorship inquiry; `87036 - 53537` ×2) | VB 5-digit | `6` | Public-domain NARA `T1022-1109-00916.tif` (`HTTP 200`) | `0` |
| 4 | `#3141` (+ `#3142`) | `PAAA, RAV Genua 68, p. 45` (12 Sep 1908) & `p. 51` (19 Nov 1908) | Pre-VB 10-letter | `22` (+ `4`) | Secondary page `HTTP 200` (no public-domain PAAA scan yet) | `0` |

### `#3153` Unclipped Transcription (`T1022-0708-00289.tif`, `K.Z. 55844`, 16 Aug 1918)

- Block 1 (9): `88763 23467 28791 96869 51324 28529 23663 43580 81732`
- Block 2 (10): `71521 47810 24436 82211 13123 68769 32512 19466 86583 51613`
- Block 3 (8): `45180 80331 21122 23678 83023 67423 92532 31213`
- Block 4 (5): `12944 99213 94429 88277 41030`

### `#3152` Transcription (`T1022-1109-00916.tif`, 28 Jun 1916)

```text
Chef des Marinekabinetts bittet um Auskunft, wie im Falle der
97223 des 71797 87036 - 53537 Zensur gehandhabt worden
ist Punkt Sie hat die Zensur passiert laut Mitteilung von
87036 - 53537 .  Bülow.
```

## Excluded High-Score Candidates (32 Audited)

| Cat ID | Exclusion Reason |
|---|---|
| `#3096` | Already modern-decrypted (Mark Allan, Dec 2026) despite catalogue status lag. |
| `#3143` | Already 84% (42/50) decrypted (George Lasry, 2021) despite catalogue status lag. |
| `#3144` | Already 61% (14/23) decrypted (George Lasry, 2021) despite catalogue status lag. |
| `#3148` | Already 69% (9/13) decrypted (Dec 2026) with 4 groups clipped by binding. |
| `#3150` | Already documented decryption walkthrough (Default slider x624x). |
| `#2911` | Active open PRs #2614 & #2986 (Machiavelli V/134). |
| `#4981` | Already solved/open: #2693, #2536, #1643 (Wessel 24 Mar 1771). |
| `#4375` | 27 GH hits incl. #2302, #1794 (Castillo 1527). |
| `#1563` | GH hits #2198, #2724 (Manrique 1554). |
| `#1565` | GH hits #497, #226 (Camillo Capilupi 1545-46). |
| `#2570` | GH hits #2174, #1679, #1680 (Chemnitz 1631). |
| `#11176` | 19 GH hits for Kopp/Bronski incl. open PR #2928, #2888, #2770. |
| `#2839` | 10 GH hits incl. open #2999 & open PR #2496 (Hautefort 1584). |
| `#1338` | Open PR #2540 & issues #2538, #2541 (Biglia 1565). |
| `#1555` | GH hits #491, #242 (Capilupi 1544). |
| `#4707` | Wikisource URL HTTP 404; CORSAR HTTP 500. |
| `#11319` | DECODE R4945 requires authentication ('Access mode: Authenticated'). |
| `#11321` | DECODE R4944 requires authentication ('Access mode: Authenticated'). |
| `#655` | Present in SOLVED_CATALOGUE.md. |
| `#693` | Present in SOLVED_CATALOGUE.md. |
| `#706` | Present in SOLVED_CATALOGUE.md. |
| `#707` | Present in SOLVED_CATALOGUE.md. |
| `#433` | Present in SOLVED_CATALOGUE.md. |
| `#4734` | PR #1647 / issue #1648 already in catalogue prose. |
| `#1945` | Issue #542 already in catalogue prose. |
| `#1639` | PR #524 already in catalogue prose. |
| `#4937` | Open PR #2988 & closed #2165/#2458/#2712/#2786 (Piasecki). |
| `#4679` | Closed #2165/#2458 (Chomentowski). |
| `#4751` | Closed #2492 (Sturdza/Bratianu). |
| `#1265` | Closed #228; BDH HTTP 403. |
| `#425` | Closed #1237 (Zablocki). |
| `#428` | Closed #428 (Hennig). |

## Local `_ia/` SHA-256 Manifest (Excluded from Public Mirror)

| File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `_ia/T1022-1109-00444.tif` | primary | 33,030,006 | `fc891a18fd34247a39996ea4e56dbf288083d7f6365bb63594cd567994bd11a8` |
| `_ia/T1022-1109-00445.tif` | enclosure_ship_list | 33,146,102 | `3511477ef46a50ec45cdbe1dd4ace848589f33683482589aad5a22d961d4b991` |
| `_ia/T1022-1109-00916.tif` | backup_2 | 34,375,422 | `0c656d422bc9193c3d8457b8c57503bdecf2343acc1e823ae7baaabdd9f2bd2a` |
| `_ia/T1022-0708-00284.tif` | backup_1_clear_copy | 29,617,438 | `504edda69091d73e7c08b47f76c90a358b975b73f798ddeee1ac82e3c15a4bb2` |
| `_ia/T1022-0708-00287.tif` | backup_1_primary_cipher | 30,119,262 | `fac7f6a2ec9a0c3a4f258a40eda0c21a8557e96b7d40e46e673b80972e99c3c8` |
| `_ia/T1022-0708-00289.tif` | backup_1_unclipped_repeat | 30,154,654 | `b3770ba1542f425073206d04c5e97b0c83940ee87b7436d714d63ba9429ca4fa` |
| `_ia/T1022-1109-00444_cipher_crop.png` | inspection_crop | 1,333,431 | `91110ce86621d400af0746c87f00f79b5c23396b910e001627b30a8cd0edd123` |
| `_ia/T1022-1109-00444_preview.png` | inspection_preview | 773,903 | `373f8dde9ce39fedfae563e962c9045b65d8ada837aadd7d09dc81f07b59d01e` |
| `_ia/T1022-1109-00445_preview.png` | inspection_preview | 798,840 | `4221f9252e2cbc4a98bccd4a6c9a8c5cc39e2d9f775f9b96982b10ee735d37f4` |
| `_ia/T1022-1109-00916_preview.png` | inspection_preview | 758,133 | `a507a8711730168c8c6c45b5275dc525737abe711c95da23ebaaae8eab89b1d9` |
| `_ia/T1022-0708-00284_preview.png` | inspection_preview | 831,410 | `3d0e69420ed05f00c845eb8d5fbe74260651ecbe96751c5810964fb59085e26f` |
| `_ia/T1022-0708-00287_preview.png` | inspection_preview | 769,026 | `36f47a1ab1c7fb3d2f3a4bdd8c77e9da1e17eb04f96a6df9b611cadd76303758` |
| `_ia/T1022-0708-00289_preview.png` | inspection_preview | 719,703 | `cc5be5540440d51a6c07cf9641526c6b761675e65e3e1947ace821f12d537d33` |
