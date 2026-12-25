# Report: Catalogue #12212 — Richelieu to the Baron du Tour (1 March 1617)

- **Verdict:** `TRAFFIC_CARD_ONLY` (clean closure; `nominate: false` — short 42-token homophonic nomenclator below unicity distance without companion 1617 du Tour letters or key).
- **Archive & Shelfmark:** BnF, *Français 20651*, f. `101v` (original; Gallica IIIF returned HTTP `403`, not bypassed); printed in Avenel, *Lettres, instructions diplomatiques et papiers d'État du cardinal de Richelieu*, vol. VII (`1874`), no. `XXVIII`, pp. `355–357`.
- **Date & Correspondents:** Paris → London, `1 March 1617` — Armand-Jean du Plessis, bishop of Luçon (Richelieu) to Charles Cauchon de Maupas, baron du Tour (ambassador in England).
- **Language:** French (clear diplomatic letter enclosing two lines of figures).
- **Attribution:** Analysis and transcription assisted by Google Gemini (via Google Antigravity). License: MIT.

---

## 1. Document Context & Verbatim Transcription

In this letter of his first ministry (just weeks before Concini's fall), Richelieu instructs du Tour regarding English King James I's posture toward French internal disputes. Between clear French sentences (*"Et sera bon, si vous pouvés,"* and *"Au reste nous vous attendrons..."*), Avenel VII p. `356` (`avenel7_n363.jpg`) prints **`42` integers** (`2..64`) with footnote 3: *"Je n'ai point trouvé le chiffre de Richelieu avec le baron du Tour."*

Verified digit-for-digit against the cropped 1874 print (`n363_figures_crop.png`):

```
Line 1 (19): 10 59  2 44 61 64 13 16 31 63 42 28 40  3  8 28 16 64  8
Line 2 (20): 30 47  4 10 28 13 16 38 44 19 10 13 54 13 47 11  8 64  4 13
Line 3  (3): 44 63 54
```

Total: **`42` tokens**, **`22` unique values**: `[2, 3, 4, 8, 10, 11, 13, 16, 19, 28, 30, 31, 38, 40, 42, 44, 47, 54, 59, 61, 63, 64]`.

---

## 2. Statistical Profile (`replay_cat12212.py`)

| Metric | Observed | Null / Reference Calibration (`seed = 42`) |
| --- | ---: | --- |
| Length / Unique | `42` / `22` (`2..64`) | Unif `2..64` (20k MC): `p(uniq <= 22) < 5e-5`; French 1-gram: `p(uniq >= 22) = 0.00005` |
| Index of Coincidence (`IC`) | **`0.03717`** | Unif `2..64`: `p = 0.00020`; French 1-gram: `p(IC <=) = 0.00005` |
| Repeated bigrams | `(13, 16) × 2` (`pos 6, 24`) | — |
| Even / odd integer parity | `27` even / `15` odd (`64.3%`) | Two-sided binomial `p = 0.08843` (suggestive only) |
| Longest interior gap | `8` (`20..27` empty) | Unif `2..64` (20k MC): `p = 0.09265` (null) |
| Period `p = 2` vocab overlap | `6 / 22` (`13` = `5/5` even; `44,28` = `3/3` odd) | Permutation (20k): `p = 0.22080` (null) |

### Look-Elsewhere-Corrected Periodic IC (`p = 2..8`, `5,000` shuffles)

| Period | Mean IC | Raw perm `p` | Bonferroni `×7` `p` |
| ---: | ---: | ---: | ---: |
| `2` | `0.0524` | `0.0310` | `0.2170` |
| `3` | `0.0476` | `0.1696` | `1.0000` |
| `4` | `0.0692` | `0.0098` | `0.0686` |
| `5` | `0.0056` | `0.9990` | `1.0000` |
| `6` | `0.0794` | `0.0166` | `0.1162` |
| `7` | `0.0286` | `0.7772` | `1.0000` |
| `8` | `0.0833` | `0.0236` | `0.1652` |

The observed `IC = 0.03717` decisively rejects **both** uniform random integers (`p = 0.00020`) and plain French monoalphabetic (`p = 0.00005`), placing this passage squarely in the **early-17th-century French homophonic nomenclator** regime. Although even periods (`p = 2, 4, 6, 8`) show higher IC than odd periods, none passes Bonferroni correction at `α = 0.05` (minimum `Bonf ×7 p = 0.0686`) and are reported strictly as suggestive.

---

## 3. Five Escalation Checks

1. **Check 1 — Companion Volume Sweep (`RUN`):** Downloaded Avenel VII pp. `355–357` (`n362–n364`), pp. `391–393` (`n398–n400`), and the full `3.19 MB` OCR (`avenel7_djvu.txt`). Checked all `27` `"chiffre"`, `5` `"déchiffre"`, and `25` baron du Tour references: Avenel's later May 1617 Déageant letter (`pp. 391–393`) uses a completely different 3-digit nomenclator (`158` = Luynes, `148` = Rucellaï, `CXIIII` = la reine mère). Gallica IIIF for the original manuscript `BnF fr. 20651 f. 101v` returned HTTP `403` and was not bypassed.
2. **Check 2 — Numeric Digit Permutations (`NOT_APPLICABLE`):** Variable-width integers `2..64`, not fixed-width 5-digit groups.
3. **Check 3 — Route Transposition (`RUN`):** Swept `8` rectangular/block grids on the 22-letter canonical mapping against French; top score `0.2341` is non-French.
4. **Check 4 — Sibling & Literature Lookup (`RUN`):** No 1617 Richelieu–du Tour key exists in `dbourdeau/cyphersolver`. Cryptiana's published du Tour keys (`BnF fr. 15972`, `fr. 15975`) date to Henri IV (`1602–1603`) and rely on graphic symbols rather than integers `2..64`.
5. **Check 5 — Unicity & Full Corpus (`RUN`):** `3/3` Avenel letter pages reviewed and `42/42` printed tokens verified. Without companion early-1617 du Tour letters or a surviving key sheet, a 42-token homophonic cipher over 22 unique values cannot be uniquely solved.

---

## 4. Source Artifacts & SHA-256 Checksums

- `avenel7_n362.jpg` (`767,684` B) — `f19e31ea016e0bc4d70c969a848a9a6f8eb070a0525458dbea4d84f159afecb5`
- `avenel7_n363.jpg` (`831,441` B) — `2552cb94368a65cb1d4faa5824804066e76ab41f3c49e11ac3dba8f95f2f02fe`
- `avenel7_n364.jpg` (`846,382` B) — `51473b6811bfbf7f40f71edaf6149d05e42e2f914a781ce48f0076f91124e29c`
- `avenel7_n398.jpg` (`778,333` B) — `eb1512db94653a7df5c84dc9b2bca09600e51166bf20d406b1165b6fc6cf3020`
- `avenel7_n399.jpg` (`964,366` B) — `34307edf1602e012b57b26b53d13b9847bb401b31d1832c0398bb06836938607`
- `avenel7_n400.jpg` (`811,427` B) — `e75cb0c30a5e4eaeed78f6f766060c757fc34ac565528fdb79691d9112c73176`
- `avenel7_djvu.txt` (`3,190,160` B) — `8e81a69df57d024d3d5a76fa526d05cc78eeef28b23ec7caac23dd40fe004bb1`
