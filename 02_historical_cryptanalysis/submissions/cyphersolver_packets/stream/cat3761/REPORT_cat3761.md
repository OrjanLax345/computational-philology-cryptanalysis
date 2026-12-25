# Report: Catalogue #3761 — Cipher Notes in RIA MS 1243 (23 Q 6), pp. 45 and 50 (1565–1566)

- **Verdict:** `TRAFFIC_CARD_ONLY` (held for comparative triage: `nominate: true`, `priority: MEDIUM`, `hook_type: structural_law`).
- **Archive & Shelfmark:** Royal Irish Academy, Dublin — MS `1243` (`23 Q 6`), section D, pp. `45` and `50` (Irish Script on Screen canvases `51.tif` and `56.tif`).
- **Date & Scribe Circle:** `1565–1566`, Baile Órlaith (Co. Clare) — Domhnall Ó Duibhdábhoireann's law school (scribes Domhnall and Séamus).
- **Language:** Early Modern Irish.
- **Attribution:** Analysis and transcription assisted by Google Gemini (via Google Antigravity). License: MIT.

---

## 1. Visual Inspection & Paleographic Corrections

Both target canvases (`p45_51_1800.jpg`, `p50_56_1800.jpg`), four flanking leaves (`pp. 44, 46, 49, 51`), and native-resolution IIIF region crops (`1600–2200 px` wide) were inspected directly alongside the full RIA catalogue HTML (`RIA_MS_23_Q_6.html`).

### Page 50, col. 2 (below Domhnall's 1566 colophon)
Immediately following Domhnall's clear Irish note (*"... gurab do na cethre sabha sibh"*), the RIA catalogue prints:
> `"?ft? btín mp dscn irc ré hbn?strift? a s in ggggg sp facbisc misi Semus i n thi ar caid ⁊ ni leigfed uch um fisigh dia léth a Dabí i únd."`

Native-resolution inspection corrects several letter shapes where insular terminal `s` resembles `g`/`ȝ` (as in the clear signature `Semus` at the end of the same line):
- **Cipher run (tentative diplomatic reading):** `dftg btm mp dremf ra hbmgstriftg din sssss sp` (`32` letters excluding the 5-stroke mark; `37` including `sssss`).
- **5-stroke repeat:** Written as five tightly grouped curved diagonal `s`/`∫`-like strokes under a horizontal stroke (printed `"ggggg"` by the Academy cataloguer), analogous to Ogham five-stroke marks.
- **Following clear text:** `facbisc` (cf. Early Modern Irish *fácbais* / *fágbais*, "left") followed immediately by `misi Semus` ("I [am] Séamus").

### Page 45, col. 1 foot (below `Misi Domnall.`)
The RIA catalogue notes *"a puzzling cypher which cannot be reproduced in type"*. Native-resolution zoom (`p45_cipher_zoom.jpg`) shows a compact **two-line interlinear layout** tucked directly beneath `misi . Dō.` and above the continuation of the main legal column:
- **Upper line:** `agb . ta e m o c i n . do g t` (with suspension bars over `e/m` and `c/i/n` and terminal `g/s` glyphs matching those on p. 50)
- **Lower line:** `ra li ri  ce n re` (aligned beneath `emocin` and `dogt`)

---

## 2. Statistical Structural Law on p. 50 (`replay_cat3761.py`)

Comparing the `32` non-repeat characters of the p. 50 cipher run directly against the **`135`-letter clear Early Modern Irish colophon immediately above it in the exact same column** (*"Finit eir sin ó Domnull Ó Dubhdaboirann..."*):

| Metric | p. 50 Cipher (`n = 32`) | Same-Col Clear Irish (`n = 135`) | Exact Binomial Test |
| --- | ---: | ---: | ---: |
| Vowels (`a, e, i, o, u`) | **`4 / 32` (`12.5%`)** | `58 / 135` (`43.0%`) | **`p = 0.000220`** (vs `0.41`: `p = 0.000479`; vs `0.35`: `p = 0.004082`) |
| `{b, f, p}` (`a+1, e+1, o+1`) | **`7 / 32` (`21.9%`)** | `6 / 135` (`4.4%`) | **`p = 0.000431`** (Bonferroni `×5`: `p = 0.002156`) |
| Unique letters | `14` (`abdefghimnprst`) | — | `o = 0`, `u = 0`, `c = 0`, `l = 0` |
| Index of Coincidence (`IC`) | `0.05645` (`0.07207` w/ `sssss`) | — | — |

The simultaneous collapse of plain vowels (`12.5%`, `p = 0.000220`) and surge in `{b, f, p}` (`21.9%`, `p = 0.000431`) matches the medieval Irish **next-letter vowel-substitution cipher** (`a→b`, `e→f`, `o→p`, turning `mo → mp` and `so → sp`), documented in the *In Lebor Ogaim* tradition and discussed in Dr. Chantal Kobel's 2023 OG(H)AM study (*"Ogam script and cryptography in the Irish legal manuscript tradition"*). Applying `b→a, f→e, p→o` yields `detg atm mo dreme ra hamgstrietg din sssss so` (before resolving `i`, `u`, and insular `s`/`g`/`t` ambiguities).

---

## 3. Five Escalation Checks

1. **Check 1 — Companion Sweep (`RUN`):** Downloaded both target canvases (`p. 45` / `51.tif`, `p. 50` / `56.tif`), four flanking leaves (`pp. 44, 46, 49, 51`), and the full `RIA_MS_23_Q_6.html` catalogue. No expanded reading or key table appears anywhere in the manuscript metadata.
2. **Check 2 — Numeric Digit Permutations (`NOT_APPLICABLE`):** Alphabetic/Gaelic manuscript cipher (`0` digits).
3. **Check 3 — Route Transposition (`RUN`):** Ran `route-transposition` on the `37`-character p. 50 string (prime length, `0` non-trivial rectangular grids) and tested alternating interleaving on p. 45.
4. **Check 4 — Sibling & Literature Lookup (`RUN`):** `0` hits on `dbourdeau/cyphersolver` for `23Q6`, `Baile`, `ogham`, or `Duibhdabh`. Literature identified Chantal Kobel (2023, OG(H)AM project) and the parallel Ó Duibhdábhoireann manuscript **BL MS Egerton 88**.
5. **Check 5 — Key Sweep & Full Corpus (`RUN`):** Transcribed `2/2` cipher pages. Tested `18`-, `19`-, `20`-, and `26`-letter Gaelic Caesar shifts, affine maps preserving `p→o`, Atbash, consonant-only shifts, reversals, and `14` medieval Irish vowel-substitution keys (`b, f, {k,l,j,h,m,n,g,c}, p, {x,v,u,t,s,g}`). Short corpus length (`32` non-repeat characters) and insular `g/s/c/e/t` ambiguities leave full plaintext unrecovered pending comparison with **BL MS Egerton 88** and *In Lebor Ogaim* vowel-cipher specimens.

---

## 4. Source Artifacts & SHA-256 Checksums

- `RIA_MS_23_Q_6.html` (`59,309` B) — `8a03a881198a2fb05d561823b73cc11ed6888b7eed128ed55293261c20e3dd0b`
- `p45_51_1800.jpg` (`1,524,218` B) — `93c6150ce768218608ed28ef040395ff84ffef548f85985d81e678109a54dcd4`
- `p50_56_1800.jpg` (`1,499,761` B) — `4d70c2480cd1c3529c532eddf7307f43104b3aa9c8bc41dfab5f128fdfc5a86a`
- `p44_50_1200.jpg` (`684,890` B) — `9de6f3969b32c1e57731089dbc046e8316b97d580431a95d1dd75ee9354cd052`
- `p46_52_1200.jpg` (`658,776` B) — `812565070e532db19e0fabec040907d06c5467feeb633b07ffff7ecc08532f23`
- `p49_55_1200.jpg` (`678,144` B) — `c2fdb8aea3d1d04491b535ff34d15c854745a078a192e8411d3123e29372ebce`
- `p51_57_1200.jpg` (`690,967` B) — `620c71e045b7a3321b622dd9d09d6d543c25b07ca687ae49c01948a334e9b211`
