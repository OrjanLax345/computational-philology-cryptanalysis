# Sortie 28 — `Cat #3995` Tommaso Bozio / Vincenzo Badalocchio → Duke of Nevers (1593, `BnF fr. 4687, fol. 89r`)

**Date:** `2026-12-21`  
**Source:** User browser-assist screenshot `source_f97_screenshot.png` (`1920×1080`, SHA-256 `92d010721dbc843236901ea9c451916beb86f33974f6a03aa47ea92c4cb80b60`) from `https://gallica.bnf.fr/ark:/12148/btv1b90075058/f97.item`.  
**Gate-1 Status:** **`CONFIRMED_UNSOLVED`** (`#1360` marks `3995` `unvetted`; Paolo Rosson's `badalocchio-1593.html` explicitly states `fr. 4687 f. 89r` has **no published reading**).

---

## 1. Archival & Sibling-Key Audit

1. **Attribution (`#1360` & Cassiani 2014):** Vincenzo Badalocchio (Nevers's Roman agent) wrote the cipher supplement; Tommaso Bozio (Oratorian in Rome) sent it to Ludovico Gonzaga, Duke of Nevers.
   - Left leaf address (`crops/left_address_2x.png`): `All'Ill.mo et Ecc.mo mio Sig.re e Pad.n Sep.re / C.mo [Col.mo?] il Duca de Nivers.`
   - Left leaf vertical endorsement: **`Tomaso Bozio 1593 / De il p.o Maggio`** (note: `#1360` cites Cassiani 2014's `20 Feb 1593` covering letter date vs `1 May 1593` endorsement).
2. **Comparison against ALL known Nevers / Gonzaga / Badalocchio keys:**
   - **Distinct from `badalocchio-1593` (`BnF fr. 4700, ff. 85r/65r/80r`):** That cipher uses digits `3–9` with `3`-digit `1xy`/`2xy` tables (`0` = null). `fr. 4687, fol. 89r` uses `00–52` (plus occasional `64/65`?) with prefix letters `s/ss/G/R/M/A/B/D/L` and superscript diacritics.
   - **Distinct from `nevers-1593` (`BnF fr. 4700, f. 72r`, 1 May 1593):** Shares `badalocchio-1593`'s digit `3–9` alphabet — NOT this cipher.
   - **Architecturally akin to (but distinct from) `gonzaga-1590` (`BnF fr. 4698 / 4702 / 4696`):** `gonzaga-1590` uses marked `2`-digit numbers `10–99` across `14` word-lists + a symbol alphabet. `fr. 4687, fol. 89r` looks like a **multi-list `2`-digit word-code + single-digit diacritic homophonic alphabet** where **capital/long-`s` prefixes (`s, ss, B, G, R, D, A, L, M`) select lists or high-frequency syllables** (e.g., `s 31, G 52, G 16, B 31, B 32, R 26, D 17, D 34^, s 50, B 30, L 2`).
   - **Note on Cassiani 2016:** Still uninspected (behind account/paywall per `#1360`); zero bypasses attempted.

---

## 2. Verbatim Italian Cleartext (`fol. 89r`)

- Top-left clipped stub (above BnF royal stamp): `[?]upp.a` | Top-right folio: `89`
- `[C1: 6 full cipher lines + 1 half line (7 lines total)]`
- `di modo che se questo è vero siamo sicuri. Egli se ne stà qui poco contento, et dice non havere parlato se non` **`[C2]`**`, e anche se ne vuole andare à casa, soggiungendo che non hà potuto fare di manco` **`[C3]`** `perche hà ritrovato` **`[C4]`** `il che hà caro ch'ella sappia, et io non hò voluto mancare di scriverle.`

---

## 3. Structural Cipher Summary (`bozio_nevers_1593_f89r_transcription.json`)

- **Preliminary token counts** (provisional at `1920×1080`, `fol. 89r ≈ 490 px` wide):
  - **`N = 284`** atomic tokens (`prefix` kept separate from `base+diacritic` so Desk 2 can test both compound and atomic segmentations!)
  - **`S = 107`** unique clean tokens (`110` raw) | **`N/S = 2.58`** | **`IC = 0.01553`**
  - **`67`** tokens carry superscript/diacritic marks (`^, =, -, +, #, *, ^2, ^3, ^4, ^5, ^7`)
  - **`14`** tokens explicitly flagged `?` where browser screenshot resolution blurs tiny strokes
- **Top prefixes & letters:** `s` (`20×`), `g` (`11×`), `B` (`9×`), `G` (`5×`), `ss` (`4×`), `y` (`3×`), `A` (`3×`), `D` (`3×`), `q` (`2×`), `ξ` (`2×`), `L` (`2×`), `ρ` (`2×`), `k` (`2×`), `R` (`2×`), `M` (`1×`), `a` (`1×`), `m` (`1×`).
- **Repeated multi-token motifs:** **`s 43 s 31`** (`C1_L1` & `C1_L7`), **`R 26 s`** (`C1_L3` & `C1_L4`), **`D 17 D 34^`** (`C2`).
- **Geometric marks:** `▽` (`2×`), `□` (`1×`), `□+` (`1×`), `≠` (`1×`).
- **High-leverage cribs around `C2, C3, C4`:**
  - `...dice non havere parlato se non` **`[C2]`**`, e anche...` → person/title/agent (`con ...`, `al Papa`, `al Cardinale ...`, `con l'ambasciatore`)! Notice **`D 17 D 34^`** inside `C2`!
  - `...non hà potuto fare di manco` **`[C3]`** `perche hà ritrovato` **`[C4]`** `il che hà caro...` → `C3` = short infinitive/clause (`di non ...`, `di venir/partire`, `di farlo`, `che ...`); `C4` = noun/clause (`che ...`).

---

## 4. Optional 4K Resolution Request (Zero CAPTCHA)

`fol. 89r` is `~490 px` wide in the browser screenshot. Base digits and capitals are legible, while tiny superscripts (`2/3/4/5/7`, `^`, `=`, `#`, `+`, `*`) and `s`/`ss`/`B`/`5`/`9`/`g`/`q` are at the resolution limit. Downloading the native **Gallica `Vue courante`** image (click the Download icon on the right toolbar → *Vue courante* → JPG) on:
- `https://gallica.bnf.fr/ark:/12148/btv1b90075058/f97.item` *(and a quick peek at `f96`/`f99` to confirm whether `f98` is a duplicate as `#1360` reports)*
will let us lock **100.0%** of every glyph and diacritic immediately!
