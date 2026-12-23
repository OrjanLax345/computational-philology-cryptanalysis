---
license: MIT
catalogue_id: 12029
verdict: PARTIAL_BREAK
verdict_subtype: PRIOR_ART_RESOLUTION_WITH_PRIMARY_SCAN_ERRATA
---

# Catalogue 12029 — Prior-Art Resolution & Primary-Scan Forensic Audit (NARA RG 242, T1022, roll 759)

> **License:** MIT License (see `LICENSE`). All counts, tables, and statistics are emitted programmatically by `replay_cat12029.py`.

## 1. Executive Summary & Honest Prior-Art Framing

Catalogue item **#12029** (*Code telegrams from Pless to Colonel von Lossow and Marshal Liman von Sanders, Constantinople, 7 and 16 November 1915*) is **NOT a new modern break**. All three telegrams were already decoded and published by **George Lasry (November 2026)** on *The WWI Cipher Repository* (`ww1ciphers.com`) under the **Red "Falkenhayn" *Satzbuch*** (`PAGLI`, pages `303–406`, initial `1 → 3`, place-name supplement `407+`, null `30232`).

The catalogue record (`status: "No reading on the sheets viewed... Code not established"`) expressly noted that *"the site's deciphered lists were not consulted"*. Consulting those pages and independently auditing all **14 full-resolution NARA TIFF scans** (`f0615`–`f0621`, `f0690`–`f0696`, NAID `336511516`) establishes three concrete contributions:

1. **Prior-art resolution:** Links all three telegrams (**436** five-digit groups total: **74** in No. 741, **135** in No. 742, **227** in No. 9774 p; shared prefix of **53** groups between Nos. 741 and 742) to the published Red "Falkenhayn" *Satzbuch* reading.
2. **Forensic discovery of systematic `8 → 3` teleprinter misreadings in `nr 9774 p` (`f0691`–`f0694`):** On the Admiralstab *Ferndruck-Anlage* ticker tape, the digit `8` has a thin/faint upper-left loop. The published `ww1ciphers.com` transcription contains **`0` occurrences of `'8'` across all 1135 digits**, versus **23/370 (6.22%)** in typed `f.0616` and **44/675 (6.52%)** in typed `f.0618` (pooled `p('8') = 0.0641`; expected **72.8** `'8'`s; exact binomial **`P = 2.176e-33`**; positions 1–4 only: **`P = 1.142e-33`**).
   - **16** token occurrences are independently proved `3 → 8` errors by native-resolution glyph inspection plus alphabetical order (`36314 → 36814` *Punkt* ×6) or exact match to typed `f.0616`/`f.0618` (`33322` *"Flugzeug-"* → `38822` *über*, `32367` *"eigenen"* → `32867` *erobert-/erprobt-*, `30513` *"allerdings"* → `30518` *aller*, `33033` *"fahr-"* → `33083` ×4 in bigram `33071 33083`, `32043` → `32048` *dem*, `30305` → `30805` *auf* at L8, `37330` → `37830` *sein* at `40455 37830 36814`).
   - **9** further occurrences across `30305/33533/33013/33432/37330` collide with typed `f.0616`/`f.0618` under `3 → 8` and are conservatively tagged `TW_MATCH_CAND` pending the full printed codebook.
3. **Non-`'8'` primary-scan & catalogue errata:** Both Copy I (`f.0691`) and the checked *Vergleichung* Copy II (`f.0693`) clearly print `31314` (not `31414`), `32502` (not `32532`), and `395[3/8]9` (final digit `9`, not `3`). Gamma-lifting `f.0618`'s dark left crease recovers `[3]0599` (*annähernd*) for `[?]0599`. Catalogue metadata is corrected from `40493` to **`40490`** (*zur*), and sequential Pless references `nr . 17761 op` (`f.0616`) vs `nr . 17760 op` (`f.0618`) are separated.

## 2. Archival Sources & Telegram Inventory

| Telegram | Pless Ref | Date | NARA Frames | Admiralstab Routing | Groups |
|---|---|---|---|---|---:|
| No. 741 | `17761 op` | 1915-11-07 | T1022 r.759 ff. 0616-0617 | `B 21006 III` (ZOM 1002 / Germania Etappe Nr. 551) | 74 |
| No. 742 | `17760 op` | 1915-11-07 | T1022 r.759 ff. 0618-0619 | `B 21007 III` (ZOM 1003 / Germania Etappe Nr. 552) | 135 |
| No. 9774 p | `3 b st n 542` | 1915-11-16 | T1022 r.759 ff. 0691-0695 | `B 21584 III (Ferndr. 752)` (Germania Etappe Constantinopel Nr. 621) | 227 |

Adjacent frames checked: `f.0615`, `f.0620`–`f.0621` (separate clear telegram, no draft for Nos. 741–742), `f.0690`, `f.0696` (17 Nov clear telegram to Major Schlee, no draft for No. 9774 p).

## 3. Digit-`'8'` Forensic Test (`Ferndruck` Tape vs. Typewriter)

| Telegram / Copy | Groups | Total Digits | `'8'` Count (%) | `'3'` Count (%) | Pos 1–4 `'8'` (%) |
|---|---:|---:|---:|---:|---:|
| No. 741 (`f.0616`, typed) | 74 | 370 | 23 (6.22%) | 98 (26.49%) | 23 (7.77%) |
| No. 742 (`f.0618`, typed) | 135 | 675 | 44 (6.52%) | 176 (26.07%) | 44 (8.15%) |
| No. 9774 p (`f.0691`, *ww1ciphers* transcript) | 227 | 1135 | 0 (0.00%) | 364 (32.07%) | 0 (0.00%) |

Exact binomial test against pooled typewriter `p('8') = 0.0641`: **`P(0 '8's in 1135) = 2.176e-33`** (expected **72.8** `'8'`s). Excluding leading digit position 0 (`p('8') = 0.0801`): **`P(0 in 908) = 1.142e-33`**.

## 4. Errata Summary (see `cat12029_errata.tsv`)

| ID | Location | Baseline | Verified | Occ. | Class |
|---|---|---|---|---:|---|
| `CAT_META` | catalogue_record.folio_note | `40493` | `40490` | 1 | `PROVED_SCAN` |
| `CAT_META` | catalogue_record.status | `Code not established / no reading` | `Red Falkenhayn Satzbuch (ww1ciphers.com, Nov 2026)` | 3 | `PRIOR_ART` |
| `CAT_META` | catalogue_record.folio_note (f.0616 vs f.0618) | `nr. 17760 op only noted` | `f.0616 = nr . 17761 op; f.0618 = nr . 17760 op` | 2 | `PROVED_SCAN` |
| `WW1_F0618` | f.0618 left dark margin | `[?]0599 (lost digit)` | `[3]0599 (annähernd)` | 1 | `VISUAL_GAMMA` |
| `WW1_F0691_8` | f.0691-0694 Punkt (.) | `36314` | `36814` | 6 | `VISUAL+ALPHA` |
| `WW1_F0691_8` | f.0691-0694 über | `33322 (Flugzeug-)` | `38822 (über)` | 1 | `VISUAL+TW_MATCH` |
| `WW1_F0691_8` | f.0691-0694 erobert-/erprobt- | `32367 (eigenen)` | `32867 (erobert-/erprobt-)` | 1 | `VISUAL+TW_MATCH` |
| `WW1_F0691_8` | f.0691-0694 aller | `30513 (allerdings)` | `30518 (aller)` | 1 | `VISUAL+TW_MATCH` |
| `WW1_F0691_8` | f.0691-0694 33071 33083 bigram | `33033 (fahr-)` | `33083 (Fällen)` | 4 | `VISUAL+TW_MATCH` |
| `WW1_F0691_8` | f.0691 L8 / f.0693 V2 dem | `32043 (dazu)` | `32048 (dem)` | 1 | `VISUAL+TW_MATCH` |
| `WW1_F0691_8` | f.0691 L8 / f.0693 V2 auf | `30305 (aber)` | `30805 (auf)` | 1 | `VISUAL+TW_MATCH` |
| `WW1_F0691_8` | f.0692 L2 / f.0693 V8 sein | `37330 (sagen)` | `37830 (sein)` | 1 | `VISUAL+TW_MATCH` |
| `WW1_F0691_8` | f.0691-0694 remaining 3->8 candidates | `30305/33533/33013/33432/37330` | `30805/33538/38013/38432/37830` | 9 | `TW_MATCH_CAND` |
| `WW1_F0691_N8` | f.0691 L8 / f.0693 V2 | `31414 (Besitz)` | `31314 (bekannt)` | 1 | `VISUAL_NON8` |
| `WW1_F0691_N8` | f.0691 L8 / f.0693 V3 | `32532 (einschiff-)` | `32502` | 1 | `VISUAL_NON8` |
| `WW1_F0691_N8` | f.0691 L10 / f.0693 V4 | `39533 (verständig-)` | `395[3/8]9` | 1 | `VISUAL_NON8` |

## 5. Primary-Scan SHA-256 Digests (NARA T1022 roll 759, NAID `336511516`)

| Frame | Bytes | NARA Object ID | SHA-256 |
|---|---:|---|---|
| `f0615.tif` | 33789758 | `336512131` | `23e4571f0455764f687fadd285704d9c079026144b9d45ac4d8c0c47c0f52e5f` |
| `f0616.tif` | 35922638 | `336512132` | `b8b1563c39461c480015d3e8971f4476590e1f213bd34bab6e86835c8fdcc7df` |
| `f0617.tif` | 33565246 | `336512133` | `177e4dfe164344e99a8b872ef55fedf491792868adaaf027bd93d6616a824a33` |
| `f0618.tif` | 33677502 | `336512134` | `3c51eafd7877e9d11aa91e788ebb6623fc1930681acbd46823171a1a53f638f7` |
| `f0619.tif` | 33565246 | `336512135` | `009d3f1d614695718cf7059931bdf7ecaef0166a87613829cbaa82f77880b106` |
| `f0620.tif` | 33452990 | `336512136` | `12d3e378586cdcf8c0e2c25d70a2ec8782e2baa14a98c3e395cc1a82c9d16137` |
| `f0621.tif` | 31738286 | `336512137` | `f10a5ce3adeb61d0569c88ea86ba4845fd8d7546697e900d9f64776e959181e5` |
| `f0690.tif` | 34608710 | `336512206` | `2388d20737850544d5acba1ca317c2c6cc37e147144ece9fee4eff21920a6d25` |
| `f0691.tif` | 36176718 | `336512207` | `6e2cd78982ad57b70143eff35b6a226f3a0c21e62240bb26e6e777b6d7986c54` |
| `f0692.tif` | 36371662 | `336512208` | `53d8234c8109e985e1bc42ee32706595701818fdc5b3e7577b48606b2501c834` |
| `f0693.tif` | 36259406 | `336512209` | `59fd79411dc67db9a06904b018b4019591aff8bade5fa1bbe77caed44f40f4b7` |
| `f0694.tif` | 36259406 | `336512210` | `eeec66eb400c03a792fa34cb205a324f463b62cf611c313dc15bf9affd1d6301` |
| `f0695.tif` | 36147150 | `336512211` | `023430afec30be482b67c43fec5d9d77ac01643a4c865fc0f0e13cce8efeb135` |
| `f0696.tif` | 36259406 | `336512212` | `4d049823598f22f2438ccd00eb6a1c3016bbde832657718205489aa60dc962f4` |

## 6. Prior-Art Citations

- George Lasry, *The Red "Falkenhayn" Satzbuch*, The WWI Cipher Repository (`ww1ciphers.com`, November 2026): `/chapter/satzbuch-falkenhayn`, `/messages/sb-falkenhayn/x-pless-constantinople-gallipoli-1915`, and individual message pages for frames `0616`, `0618`, and `0691`.
- Historical background noted there: Givierge (December 1915 study of Falkenhayn–Sofia/Constantinople traffic); Liman von Sanders, *Fünf Jahre Türkei* (1920, pp. 125–126).
