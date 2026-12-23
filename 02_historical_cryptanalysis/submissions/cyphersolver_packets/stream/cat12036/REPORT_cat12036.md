# Catalogue 12036 — Archival Traffic Card & Structural Cryptanalysis

**Verdict:** `TRAFFIC_CARD_ONLY` (no online codebook held; zero plaintext guesses fabricated)  
**Title:** Chef des Admiralstabs to General Ludendorff, partly coded telegram on the eastern armistice terms, 17 December 1917  
**Shelfmark:** NARA, RG 242, T1022, roll 948, frames 787-789 (file 'V 1a Waffenstillstand Osten', K.Z. 75811, B 43721 B IV) (NAID `336699062`)  
**Date:** 17 December 1917  
**License:** MIT License (Copyright (c) 2026; free to use, modify, and distribute with attribution)

---

## 1. Summary

High-resolution inspection of 8 NARA T1022 roll 948 TIFF frames (`534`, `785`–`791`) confirms that no clear copy or contemporary decrypt survives among the inspected leaves. All **93 five-digit code groups (77 unique, range `00139`–`93412`)** were audited directly against `frame_00788.tif` and `frame_00789.tif`.

Programmatic analysis reveals two decisive structural signatures that rule out uniform random running-key superencipherment:

1. **Middle digit (`d2`, 3rd digit) strictly confined to `{1, 2, 3, 4, 5, 6}`** across all **93/93** occurrences (`0`, `7`, `8`, `9` never occur; upper-bound probability for any 6-digit subset on 77 unique draws: **`1.74e-15`**, exact probability for `{1..6}`: **`8.27e-18`**).
2. **Strong `(d0, d2, d3, d4)` and `(d2, d3, d4)` clustering**: 6 unique pairs agree on `(d0, d2, d3, d4)` (`λ = 0.49`, Poisson **`p = 1.23e-05`**), and 8 unique pairs lie at Hamming distance 1 (expected `2.00` in a 60,000-group space), with **6/8 differing solely in `d1`**.

This strongly indicates an un-superenciphered or statically transformed **60,000-group `XX[1-6]YY` codebook** (plausibly a digit-permuted `Verkehrsbuch`-class layout with `d2 d3 d4` = `100`–`699`, or an Admiralstab codebook encoding sub-entry/inflection variants in `d1`). Without the physical codebook, exact German word meanings cannot be recovered uniquely.

---

## 2. Diplomatic Transcription (Clear Context + Code Groups)

- **Header (`f. 788`):** `Berlin, den 17/12. 1917` | `v. A. w. B. 43721 B IV` (diagonal filing slash) | stamp `K. Z. 75811 / abgegeben den 17/12/17 / 8.45 vorm.` | printed `Noch heute! Telegramm an:` | `Vertreter im Gr. H. Qu.` | `Auf Fernspruch No 2072 vom 17. XII.` | `Bitte teilen Sie General Ludendorff als meine Stellungnahme zu seinen Fragen folgende Punkte mit:`
- **Point 1 (`f. 788`):** `1.) 32146 08629 als 43606 75318 ist durch 74472 noch so guten 07648 43100 08629, wie 22113 und 59289 zu 28393. Seine Wichtigkeit 50412 und 52572 auch 43100 24437 91529 für seine militärische Sicherung.`
- **Point 2 (`f. 788`):** `2.) [Beste?/Lasten?] 93412 der 50394 eines 91516 08629 [struck short word] 48459 32146 sehe ich in 55553 77301 79198 durch 25240. Wenn diese 43654, 48602 und 83234 36236 54351 mit 24117 unter gleichzeitiger 38675 23665 über die 55336 der 04525 48294 der 89550 durch 68643, nötigenfalls 22665 24117 25486.`
- **Point 3 (`f. 788`):** `3.) 19436 des 46419: 64544 54495 von 01159 22436 bis zu 41567 [struck 68671; bubbled 93286] 19474 / 65690 55196, von diesem [bubble] 05286 / 68671 51524 35629 und 82554 53468 / 55196 11123 15222 23436 78190; 05553`
- **Point 3 cont. (`f. 789`):** `[header: 19436 01159 — not counted]` `Zur 08611 der 08629 48294 würde eine nicht im [struck 2-char token] 53553 46419 68508 86674 auszubedingen sein, die etwa 48298 75448 außerhalb der 29629 08629 19436 verläuft. Sie ist gedacht als 62623 für 78603 00139 07429, möglichst 59296 bereits vorhandene 71381. 40100 07429 und 52429 werden 38331 an 08629`
- **Point 4 (`f. 789`):** `4.) 55336 von 24117 würde bis zum Abschluß der 52553 oder des [struck 3-digit fragment] obengenannten 54351 zu dauern haben.`
- **Closing (`f. 789`):** `Im übrigen verweise ich auf meine 12362 B 36232 vom 28. X. 1917 an den Reichskanzler, die dem Generalstab in Abschrift zugegangen ist. Ich halte sie auch jetzt noch in allen Punkten aufrecht. Der Chef des Admiralstabs. [stamp:] B I v.`

---

## 3. Catalogue Corrections & Order Comparison

| Field | Earlier Catalogue / Transcript | Verified Scan Fact |
|---|---|---|
| score_note / medium | typed | Handwritten in neat German Kurrentschrift on the printed form 'Noch heute! Telegramm an:' (frames 788-789); only form boilerplate and 'B I v.' stamp are printed. |
| Point 3 wrap order (nara242b-004) | ... 41567 93286 19474 05286 65690 55196 ... | Line-2 baseline ends '41567 [68671 struck / 93286 bubbled] 19474'; line-3 baseline reads '65690 55196, von diesem [bubble] 05286'; line-4 begins '68671 51524'. Diplomatic order is 93286 19474 65690 55196 05286 68671. |
| f. 789 top-left '19436 01159' & group count | 95 groups; variants note says '19436 01159 written again at the head of f. 789 as a catchword, not counted' | f. 788 ends '78190; 05553', not '19436 01159' (so it is a header/cross-reference echoing Point 3, not a catchword). Moreover, upstream nara242b-004.text still included '19436 01159' at positions 66-67 despite its note; true message count is 93 groups (77 unique). |
| f. 788 Point 1 clear word after 52572 | not printed in excerpt | Reads 'auch' (distinct u-bogen above u, identical to 'auch' in closing 'Ich halte sie auch'), not 'auf'. |
| f. 788 header Fernspruch date | 17.XII. (confirmed) | Confirmed 'Auf Fernspruch No 2072 vom 17. XII.' with crossbar on '7', matching stamp 'abgegeben den 17/12/17 8.45 vorm.' |

### Differences vs. Upstream `nara242b-004` (95 Listed vs. 93 Diplomatic)

First, upstream `nara242b-004` inserts the repeated `f. 789` header **`19436 01159`** at 1-based positions 66–67 (contradicting its own `variants` note that it was "not counted"). After stripping those 2 repeated header tokens, both sequences share the **exact same multiset** of 93 groups and differ solely at positions 51–54 around the encircled `68671 -> 93286` correction on `f. 788`:

| 1-based Pos | Diplomatic Baseline Order | Upstream `nara242b-004` |
|---:|---|---|
| 52 | `65690` | `05286` |
| 53 | `55196` | `65690` |
| 54 | `05286` | `55196` |

---

## 4. Statistical & Structural Findings (Programmatic)

- **Total / unique groups:** 93 / 77 (`00139`–`93412`)
- **Repeated bigrams:** 0
- **`d2` distribution (unique, n=77):** `0`: 0, `1`: 11, `2`: 10, `3`: 9, `4`: 16, `5`: 14, `6`: 17, `7`: 0, `8`: 0, `9`: 0
- **`d2` distribution (total, n=93):** `0`: 0, `1`: 16, `2`: 11, `3`: 11, `4`: 19, `5`: 14, `6`: 22, `7`: 0, `8`: 0, `9`: 0

### Repeated Code Groups

| Group | Count |
|---|---:|
| `08629` | 6 |
| `24117` | 3 |
| `32146` | 2 |
| `43100` | 2 |
| `54351` | 2 |
| `55336` | 2 |
| `48294` | 2 |
| `19436` | 2 |
| `46419` | 2 |
| `55196` | 2 |
| `07429` | 2 |

### 3-Digit Subset Collisions (Unique Groups)

| Positions | Bins | Observed Dups | Expected (Uniform) | Top Repeated Keys |
|---|---:|---:|---:|---|
| `(0,1,2)` | 600 | 8 | 4.68 | `086`×2, `194`×2, `436`×2, `482`×2 |
| `(0,1,3)` | 1000 | 2 | 2.85 | `430`×2, `489`×2 |
| `(0,1,4)` | 1000 | 3 | 2.85 | `247`×2, `556`×2, `758`×2 |
| `(0,2,3)` | 600 | 11 | 4.68 | `243`×3, `555`×3, `211`×2, `266`×2 |
| `(0,2,4)` | 600 | 10 | 4.68 | `246`×3, `553`×3, `019`×2, `265`×2 |
| `(0,3,4)` | 1000 | 7 | 2.85 | `553`×3, `029`×2, `236`×2, `265`×2 |
| `(1,2,3)` | 600 | 6 | 4.68 | `555`×2, `867`×2, `829`×2, `860`×2 |
| `(1,2,4)` | 600 | 3 | 4.68 | `553`×2, `861`×2, `863`×2 |
| `(1,3,4)` | 1000 | 2 | 2.85 | `586`×2, `553`×2 |
| `(2,3,4)` | 600 | 12 | 4.68 | `553`×4, `629`×3, `436`×3, `286`×2 |

### 4-Digit Subset Pairwise Collisions (Unique Groups)

| Positions | Bins | Pairs | Poisson `λ` | `P(X ≥ obs)` | Pairs |
|---|---:|---:|---:|---:|---|
| `(0,1,2,3)` | 6000 | 1 | 0.49 | `3.86e-01` | `48294`/`48298` |
| `(0,1,2,4)` | 6000 | 0 | 0.49 | `1.00e+00` | - |
| `(0,1,3,4)` | 10000 | 0 | 0.29 | `1.00e+00` | - |
| `(0,2,3,4)` | 6000 | 6 | 0.49 | `1.23e-05` | `22436`/`23436`, `22665`/`23665`, `40100`/`43100`, `52553`/`53553`, `52553`/`55553`, `53553`/`55553` |
| `(1,2,3,4)` | 6000 | 1 | 0.49 | `3.86e-01` | `05553`/`55553` |

### Hamming-Distance-1 Pairs (`8` observed vs. `2.00` expected)

| Diff Position | Group A | Group B |
|---|---|---|
| `d0` | `05553` | `55553` |
| `d1` | `22436` | `23436` |
| `d1` | `22665` | `23665` |
| `d1` | `40100` | `43100` |
| `d4` | `48294` | `48298` |
| `d1` | `52553` | `53553` |
| `d1` | `52553` | `55553` |
| `d1` | `53553` | `55553` |

### Top 6 Digit Permutations by Sequential Gap Density (`|diff| ≤ 10`)

| Permutation `(p0,p1,p2,p3,p4)` | Gaps `≤ 10` | Gaps `≤ 50` |
|---|---:|---:|
| `(4,3,2,0,1)` | 7 | 12 |
| `(3,4,2,0,1)` | 7 | 12 |
| `(4,2,3,0,1)` | 7 | 11 |
| `(3,2,4,0,1)` | 7 | 11 |
| `(2,4,3,0,1)` | 7 | 11 |
| `(2,3,4,0,1)` | 7 | 11 |

---

## 5. Archival Scans Verified (SHA-256)

Raw TIFF scans are archived locally and excluded from this repository mirror.

| Local File | Bytes | SHA-256 | Frame Content |
|---|---:|---|---|
| `frame_00534.tif` | 39,113,894 | `e57142861b14adaf6df6fee1986afcb63cc4c2973d64e40a8f073a457d7bad73` | Ganz geheim, Berlin 18 Nov 1917 (B 37671 B I (v.)); cites B 36232 I (28 Oct 1917) referencing A 22291 IV of 29 Oct 1915 (Thronbericht). |
| `frame_00785.tif` | 62,328,150 | `6f4b7669c5d7ae79bff6f2cfffd42483024ccf75a7872d89b736459cf5dfcc52` | French text of Brest-Litovsk armistice draft (Articles 4-5, Riga/Constantza commissions, pp. 6-7). |
| `frame_00786.tif` | 40,292,910 | `d2b4857a2d6fd8431d0bcc18e7258da62175beca07ae446cdd9728b791b852ca` | Full powers from Hindenburg & Holtzendorff to Prince Leopold of Bavaria (Gr. H. Qu., blank date 1917; marginal note 24/11). |
| `frame_00787.tif` | 40,292,910 | `970df1b4e71a5f368b041c6850914deb552ef8dbad09c3094f202d4eab06328e` | Frame 788 partially overlaid by clear telegram K.Z. 73390 (8.12.17, 4.00 V, adm bln Nr 2977, Haas) on extending armistice to Black Sea. |
| `frame_00788.tif` | 40,202,670 | `a922722e518eb0eb2b4ac032f6dbc8e4cabcef1a332df855df16d69626746a43` | Primary target p. 1: handwritten Kurrentschrift draft on printed 'Noch heute! Telegramm an:' form, K.Z. 75811, 17/12/17 8.45 vorm., B. 43721 B IV (pts. 1-3 through 05553). |
| `frame_00789.tif` | 63,098,590 | `9ce92f6c119a30a7ba534c9c9911a1d1ca83f3b3b71937248f63e35d772d1d94` | Primary target p. 2 (left): header '19436 01159', continuation of pt. 3, pt. 4, closing ref to 12362 B 36232 (28. X. 1917); right: Fremde Heere Nr. 4779 (1 Jan 1918). |
| `frame_00790.tif` | 63,326,174 | `fd3990e3f5ddd6a4fb2c22fc85a6b4303739541c5e22fe3c55c95bd0e828510b` | Fremde Heere Nr. 4779 pp. 2-3 (Russian army condition, late Dec 1917; no clear copy of 12036). |
| `frame_00791.tif` | 63,212,382 | `8c7056f39ed305df50dec6fca5b7a560c0605739e402f865f0f388108b0775a5` | Fremde Heere Nr. 4779 pp. 4-5 (table of Russian armies; no clear copy of 12036). |

---

## 6. Recommended Follow-Up (Physical Archives)

1. **TNA Kew `ADM 137/4374` & `ADM 137/4703`:** Check whether the 1908 *Verkehrsbuch* or a 1917 Admiralstab revision maps directly to `XX[1-6]YY` (or `d2 d3 d4` = `100`–`699`).
2. **BA-MA `RM 5` (Admiralstab / Seekriegsleitung):** Locate any clean draft or cipher copy of `K.Z. 75811` / `B 43721 B IV` (17 Dec 1917) or `Fernspruch 2072`.
3. **PAAA / BA-MA `RM 5`:** Retrieve `B 36232` (28 Oct 1917, to the Reichskanzler), whose noun slot is `12362` (and which `f. 534` shows cites `A 22291 IV` of 29 Oct 1915).
