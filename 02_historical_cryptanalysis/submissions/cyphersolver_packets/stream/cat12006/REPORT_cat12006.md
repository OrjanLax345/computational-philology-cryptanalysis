# Technical Report: NARA RG 242 T1022 Roll 380 (`ff. 60, 63–65`) — S.M.S. *Breslau* Four-Letter Wireless Log (Catalogue #12006)

- **License:** MIT License (see `LICENSE`)
- **Archive & Shelfmark:** NARA, RG 242, T1022, roll 380, frames `60, 63–64, 65` (NAID `336158224`; context frames `61, 62, 66` also inspected)
- **Date & Theater:** `4 April 1916` (`4. IV. 1916`), Black Sea (*Nordöstliches Schwarzes Meer*, *Cap Kerempeh*, *Querab von Amastra*, *Querab von Songuldak*)
- **Vessel:** S.M.S. *Breslau* / Ottoman *Midilli* (`ux` wireless callsign, `ßux` sender marker)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (underlying 1916 naval 4-letter codebook absent; zero `Bedeutung` plaintext entries appear on `ff. 60–66`; zero fabricated plaintext)
- **AI Assistance:** Google Gemini (via Google Antigravity)

## 1. Executive Summary

Full-resolution visual inspection of the 4 target NARA master TIFF frames (`T1022-0380-00060.tif`, `00063`, `00064`, `00065`, ~7880×6408 px each) — plus adjacent same-day context frames `61, 62, 66` — expands the catalogue's summary ("4 messages") into **9 distinct 4-letter wireless message blocks totaling 138 body groups / 123 unique groups / 552 characters** (plus procedural `yß` delimiters, `ßxx` callsigns, and numeric time headers).

Because no codebook or plaintext translation column (`Bedeutung`) survives on `ff. 60–66`, the honest verdict is **`TRAFFIC_CARD_ONLY`**. However, `replay_cat12006.py` (stdlib-only) establishes the complete statistical fingerprint of the **Black Sea 4-letter German naval codebook**:

1. **Full 30-letter German `F.T.` alphabet (`a–z, ä, ö, ü, ß`):** all `30/30` letters observed, **`χ² = 235.07`** (df=29), **`IC = 0.0458`** (vs. `0.0333` uniform).
2. **Severe initial-letter (`pos 0`) chapter restriction:** only **`15/30`** distinct letters appear in `pos 0` (**`χ² = 442.87`**, df=29), with **`m` alone accounting for `41/138` (29.7%)** — followed by `l` (`15`), `a` (`14`), `y` (`14`), `ä` (`10`), `f` (`9`), `t` (`8`), `g` (`7`). Positions `1, 2, 3` span `26, 28, 27` distinct letters respectively.
3. **Internal repeated-letter suppression (Morse error-avoidance):** only **`6/138`** groups contain a repeated letter (`mtää`, `äboä`×2, `füzf`, `füjf`, `aääy`) vs. **`25.9` expected uniformly** in `30⁴` (**binomial `P = 5.378e-07`**).
4. **Massive Hamming-distance-1 family clustering (`16.8×` enrichment):** **`18` HD1 pairs** occur among the 123 unique groups (vs. **`1.07` expected uniformly**), split **`[0, 1, 4, 13]`** across positions `0..3` (**`0` at `pos 0`, `13/18` at `pos 3`**), exposing hierarchical codebook stems such as **`lbj-`** (`lbji, lbjt, lbjy, lbjä`), **`äfp-`** (`äfpn, äfpq, äfpr`), **`ahb-`** (`ahbn, ahbv`), **`mvy-`** (`mvyo, mvyt`), **`mky-`** (`mkyg, mkyz`), and **`äfs-`** (`äfsm, äfst`).
5. **12 exact repeated groups & procedural framing:** `ingo` (**×4**, universal opening header/class indicator in `M2, M6, M8, M9`), `mäbo` (**×3**, early-body word in `M3, M7, M8`), `tkvn`×2, `ahbv`×2, `mfbp`×2, `agtä`×2, `mcxr`×2, `gnyf`×2, `äboä`×2 (consecutive in `M5`), `mvyt`×2, `lcoe`×2, and `mflg`×2. Framing uses **`yß`** as end-of-body delimiter and **`ß` + 2-letter station callsign** (`ßol`, `ßdä`, `ßux`, `ßfl`, `ßbg`, `ßmft`, faint `ßaz`).
6. **Zero cross-theater overlap:** direct comparison against the November 1916 Baltic *U 22* `chif` corpus (`cat12009`, 135 unique) and August 1916 North Sea *SMS B 98* `nord` corpus (`cat12012`, 30 unique) yields **`0` exact group overlaps** (`2` vs. `2.38` expected HD1 against `U 22`; `0` vs. `0.53` against *B 98*), confirming distinct theater/edition tables or rotated superencipherment keys sharing the same 30-letter `yß`/`ßxx` Imperial German Navy convention.

## 2. Source Scans Verified (SHA-256)

Raw NARA TIFFs are archived locally and excluded from this repository mirror.

| File | Bytes | Dimensions | SHA-256 | Role |
|---|---:|---|---|---|
| `T1022-0380-00060.tif` | 50,495,870 | 7880×6408 | `6013d880b2b4383c12c24b858a382d81693296b9daac0af47811e75331f3a8a3` | Target f. 60 (`M1` *Nordöstliches Schwarzes Meer*, `M2` `0815`, `M3` `Nr. 8` `0920`) |
| `T1022-0380-00061.tif` | 50,495,870 | 7880×6408 | `67b54035991cda4718646d92a336978d36383b156d7ff33a48448d00ed426b2a` | Context f. 61 (`Nr. 6` `1030` `ux->ox`, same-day 4-letter traffic) |
| `T1022-0380-00062.tif` | 50,393,342 | 7864×6408 | `fe3586b32f1a8765d3a1b77361dcf292a9b409f98a91db95aa322e2acce6ea84` | Context f. 62 (`Nr. 7` `1100` `ux->ox`; companion 5-digit traffic begins) |
| `T1022-0380-00063.tif` | 50,267,518 | 7864×6392 | `891b41101cbab73aebdb1769fbc56b28670f40582797a24c4aba7854eedd0513` | Target f. 63 (5-digit traffic top-left; `M4` `Nr. 9` `1325` + *Cap Kerempeh*) |
| `T1022-0380-00064.tif` | 50,267,518 | 7864×6392 | `c14bf4d1ffc2c9a17b4ef702dcd6cb4f68db8f5163c5f7d7ed494bf10ea51874` | Target f. 64 (`M5` *Querab von Amastra*; `M6` `Nr. 8` `1620` `ux->ox`) |
| `T1022-0380-00065.tif` | 50,369,790 | 7880×6392 | `b4351f17edbc5c6dcd75327dadfe05754b0d621fa0d8c45bf3ca2a78bc7485b0` | Target f. 65 (`M7` *Querab von Songuldak*; `M8` `1800` `dä->ol`; `M9` `1805` `dä->ol`) |
| `T1022-0380-00066.tif` | 50,393,342 | 7864×6408 | `74dacc259cd77ffc1a2ca8f9b8cd456cfe72ddb154565b1cde2a3313bcdaeaab` | Context f. 66 (`Nr. 9` `2020` `ux->ox`; 5-digit `31011` repeat) |
| `nara_336158224.json` | 208,959 | JSON | `d42a047719890c531f3641b32747de1ebf577e70ed5ed1500cd98c30abeeb1be` | NARA Catalog proxy API metadata (`724` digitalObjects) |

## 3. Transcribed Message Inventory (4 Target Frames, `ff. 60, 63–65`)

| Message | Frame | Date / Time | Von → An | Header / Framing | Body Groups | Key Repeats |
|---|---|---|---|---|---:|---|
| `M1_f60L_0700` | `f060L` | 4 Apr 1916 (pre-07:43) | — | *Nordöstliches Schwarzes Meer*; ends `ve kk` | 27 | `mfbp`×2, `tkvn`, `ahbv`, `agtä` |
| `M2_f60R_0815` | `f060R` | 4 Apr 1916 `09:05` | `sf → au` | `0815`, `ßdä ... yß ßaz um dd` (faint pencil) | 9 | `ingo`, `mcxr` |
| `M3_f60R_0920` | `f060R` | 4 Apr 1916 `09:37` | `os → vv` | `Nr. 8`, `0920` | 13 | `mäbo` |
| `M4_f63LR_1325` | `f063L-R` | 4 Apr 1916 `13:40–13:43` | `os` | `Nr. 9`, `1325`, *Cap Kerempeh*; `ßbg acgr ar eb eb.` | 10 | `gnyf` |
| `M5_f64L_top` | `f064L` | 4 Apr 1916 Nachm. | — | *Querab von Amastra*; `yß ßfl aciu ar` | 12 | `äboä`×2 |
| `M6_f64LR_1620` | `f064L-R` | 4 Apr 1916 `16:35–16:50` | `ux → ox` | `Nr. 8`, `1620` (`ar 1600 ve`), `yß ßux ar` | 26 | `ingo`, `ahbv`, `tkvn`, `mvyt`, `lcoe`, `agtä` |
| `M7_f65L_pre0554` | `f065L` | 4 Apr 1916 (pre-05:54) | — | *Querab von Songuldak*; `yß ßmft ar von ßol` | 23 | `mäbo`, `lcoe`, `gnyf`, `mvyt` |
| `M8_f65R_1800` | `f065R` | 4 Apr 1916 `19:06` | `dä → ol` | `1800`, `ßol ... yß aipä` (faint pencil) | 7 | `ingo`, `mäbo`, `mflg` |
| `M9_f65R_1805` | `f065R` | 4 Apr 1916 `19:08` | `dä → ol` | `1805`, `ßol ... yß ßfl ve ol dd` (faint pencil) | 11 | `ingo`, `mcxr`, `mflg` |

All `138` body tokens (with explicit faint-pencil / alternate-letter flags on `21` strokes, never silently repaired) are stored in `cat12006_tokens.tsv` and `cat12006_messages.tsv`.

## 4. Reproducible Cryptanalytic Findings (`replay_cat12006.py`, stdlib-only)

| Metric | Value | Uniform 30⁴ Expectation |
|---|---:|---:|
| Messages / Body groups / Unique | `9 / 138 / 123` | — |
| Total characters / Alphabet | `552 / 30 of 30` | `30` (`a–z, ä, ö, ü, ß`) |
| Letter `χ²` (df=29) / `IC` | **`235.07 / 0.0458`** | `29.0 / 0.0333` |
| Distinct letters by pos `[0,1,2,3]` | **`[15, 26, 28, 27]`** | `~29.7` each |
| `pos 0` `χ²` (df=29) / `pos 0 == 'm'` | **`442.87 / 41 (29.7%)`** | `29.0 / 4.6 (3.3%)` |
| Internal repeated-letter groups | **`6 / 138`** | `25.9` (`P = 5.378e-07`) |
| Exact repeated 4-letter groups | **`12`** (`ingo`×4, `mäbo`×3, 10×2) | `< 0.02` |
| Hamming-distance-1 pairs | **`18`** (**`16.8×`**) | `1.07` |
| HD1 differing position `[0,1,2,3]` | **`[0, 1, 4, 13]`** | `[4.5, 4.5, 4.5, 4.5]` |

### Repeated Procedural & Early-Body Tokens

| Token | Count | Messages | Role / Evidence |
|---|---:|---|---|
| `ingo` | 4 | `M2, M6, M8, M9` | Opening indicator directly after `ßdä`/`ßol` (or 2nd group in `M6`) |
| `mäbo` | 3 | `M3, M7, M8` | Early-body word (line 1–2) |
| `mcxr` | 2 | `M2, M9` | Directly follows `ingo` in both `0815` (`sf→au`) and `1805` (`dä→ol`) |
| `mflg` | 2 | `M8, M9` | Shared between `1800` and `1805` (`dä→ol`) |
| `mvyt`, `lcoe` | 2 ea | `M6, M7` | Shared across `ux→ox` `1620` and Songuldak |
| `tkvn`, `ahbv`, `agtä` | 2 ea | `M1, M6` | Shared across `f060L` and `1620` |
| `gnyf` | 2 | `M4, M7` | Shared across `1325` and Songuldak |
| `mfbp`, `äboä` | 2 ea | `M1` / `M5` | Intra-message repeats (`äboä` consecutive) |

### Additional Context Checks (Outside Stdlib Replay)

- **Context frames `f. 61, 62, 66`:** contain additional same-day 4-letter blocks (`Nr. 6` `1030`, `Nr. 7` `1100`, `Nr. 9` `2020`) reusing core *Breslau* groups (`mfbp`, `mcxr`, `meaä`, `ygom`, `yüxf`, `mpfo`, `mnay`, `mvyo`, `miew`, `tkvn`, `ahbn`, `lbjy`, `jtur`, `lakv`, `noid`, `ingo`, `mäbo`).
- **Companion 5-digit (*Verkehrsbuch*-style) traffic:** appears on `f. 62R–f. 63L` (`17155..19854`) and `f. 66R` (`11:10 aü→sf 2255 ßsf: 31011, 20633, 24162, 18364, 32846`), sharing exact repeat `31011`.
- **Cross-vessel comparison:** `0` exact group overlaps against `cat12009` (*U 22* Baltic, Nov 1916, 135 unique) and `cat12012` (*SMS B 98* North Sea, Aug 1916, 30 unique).
- **Monoalphabetic/transposition tests ruled out:** `15/30` `pos 0` restriction (`m = 29.7%`), `18` HD1 pairs concentrated at `pos 3` (`13/18`), and `6/138` internal repeated-letter suppression prove a hierarchical 4-letter word/phrase codebook rather than a letter cipher.

## 5. Honest Assessment & Next Leads

`cat12006` is **not decoded to plaintext** (`TRAFFIC_CARD_ONLY`) because no April 1916 Black Sea codebook survives in `T1022 r380 ff. 60–66`. However, expanding transcription across the full April–May 1916 *Breslau/Midilli* `F.T.-Buch` on `T1022 r380` — and cross-checking against the *Breslau* *Kriegstagebuch* or British Room 40 Mediterranean/Black Sea decrypts (`ADM 137` / `HW 7`) for **4 April 1916** (*Cap Kerempeh* / *Amastra* / *Songuldak* patrol) — provides a direct path to cribbing `ingo`, `mäbo`, `mcxr`, and the `lbj-` / `äfp-` codebook stems.
