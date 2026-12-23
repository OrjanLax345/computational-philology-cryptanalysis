# Cat #11656 — Sign-Cipher Postcard "Gruss aus Kiautschau" to Wojnović jun., Indija (Jan 1899)

**License:** MIT License (see `LICENSE`)  
**Verdict:** `TRAFFIC_CARD_ONLY` (unbroken pencil sign-cipher; no fabricated plaintext)  
**Analysis:** Google Gemini (via Google Antigravity)

## Provenance, Source Scans & Catalogue Date Correction

- **Catalogue / Portal:** Historical Cryptology Portal `1493`, code `pc_hcp_174`
- **Front Caption:** `Gruss aus Kiautschau.`
- **Address Side:** `Correspondenz-Karte / Postkarte` — `Hochwohlgeboren dem Herrn / Herrn [...] Wojnović jun. / Gymnasial[...] / in India b. Syrmien, Slawonien` (Indija, Syrmia, Slavonia, Austro-Hungarian Empire)
- **Catalogue Metadata Correction (Important):** The catalogue entry describes the card as *"c. 1901 (Austrian 2-heller stamp; the postmark year is not legible)"*. High-resolution 3× zoom of the stamp and cancels disproves both claims:
  - The stamp explicitly reads **`2 KREUZER`** (`KAIS. KOENIGL. OESTERR. POST`, brown 1890–1899 issue, **before** Austria's 1900 heller currency reform).
  - The departure bar-cancel (`1/1` / `11-12`) and circular arrival cancel both show January **`99`** (`2?.1.99`, possibly `22.1.99` or `27.1.99`).
- **Picture Side SHA-256 (`pc_hcp_174_pic-large.jpg`, 135,535 bytes, 1024×674):**  
  `240b763740dfbf7725e3f848c10c9d9cf45a31f539471cdd7c61c2a43d78297b`
- **Address Side SHA-256 (`pc_hcp_174_adr-large.jpg`, 119,943 bytes, 1024×674):**  
  `74e99d6463e6acccb956772d7d2a69c19e5539a92adaefe9a8f75173c914300a`
- Unconverted higher-resolution variants (`pic-orig.jpg`, `adr-orig.jpg`, `pic.jpg`, `adr.jpg`) all returned HTTP 404 on direct media probe.

## Watermark Separation & High-Resolution Transcription

Gaussian background-subtraction enhancement (3×–4× zoom, line-by-line raw+enhanced verification) separates the faint graphite sign-cipher (8 horizontal right-side lines `L1–L8`, plus a faint vertical margin line `L9` at left) from the circular portal watermark (`E–K` outer letters, radial spokes, temple icon) and the printed red umbrella/boat.

**Critical Watermark Exclusion:** Directly on the `L5` baseline (`x=460..560, y=380..405`) sits a crisp 5-glyph row (`b θ Π F ¥`-like). Cross-checking the same portal watermark on `pc_hcp_115` confirms those 5 glyphs belong to the **site logo watermark**, not the postcard's pencil cipher; they are strictly excluded from all counts and attacks.

### Glyph Alphabet (Core Watermark-Free Segments)
`1` = 1 vertical stroke on base bar (`┴`), `2` = 2 strokes on base bar (`⫫`), `3` = 3 strokes on base bar (`Ⅲ̲`), `O` = circle/oval, `D` = tall diamond (`◊`), `P` = plus (`+`), `C` = open-right curve, `U` = open-left curve, `S` = `2`-shaped reversed-S curve, `B` = backslash (`\`), `A` = caret (`∧`), `V` = V-glyph (`V̈` carries two umlaut dots in `L2`), `H` = horizontal dash (`—`), `I` = plain vertical stroke (`|`), `K` = vertical with right arm (`ㅏ`/k-hook), `R` = top-right hook (`┐`/`r`).

`cat11656_groups.tsv` logs the **10 cleanest segments (`S1–S10`, 78 tokens, 16 classes)** with exact `(x, y)` coordinates and occlusion notes.

## Statistical & Structural Findings

Full values are reproduced deterministically by `python -B replay_cat11656.py`:

- **Core Sample:** **78 tokens**, **16 distinct classes**, **IC = `0.0646`** (consistent with natural-language monoalphabetic text: German ≈ `0.076`, Croatian/Serbian ≈ `0.062`, English ≈ `0.067`).
- **Exact Long Repeat:** **`PDCOKO`** (6 symbols) repeats verbatim at the end of `L1` (`S1:1`, followed by `;`) and `L4` (`S6:8`). Sub-bigram `DC` also recurs in `L5` (`S7:11`) and `L7` (`S9:0`).
- **Other Repeats:** 3 repeated 4-grams (`PDCO`, `DCOK`, `COKO`), 5 repeated 3-grams (including `1IC` in `S5:1` and `S6:3`), and 14 repeated 2-grams (`P3`, `2S`, `SK`, `1I`, `IC`, `HA`, `1A`, `A1`, `O1`, etc.).
- **Orthographic Clue:** The `V`-glyph at `S2:1` (`L2`) carries two distinct dots above it (`V̈`), strongly suggestive of a German umlaut (`ü`, `ö`, or `ä`).
- **Stroke-Count Sub-Family:** `1`, `2`, and `3` vertical strokes mounted on a shared horizontal base bar indicate a systematically designed custom geometric sign-cipher.

## Negative-Result Cryptanalysis Battery

### Reproduced Deterministically by `replay_cat11656.py`
- Deterministic bigram-log simulated annealing (20 restarts × 2,500 iterations each) over **German** (`P` as letter, seed `7`; `P` as word space, seed `13`) and **Croatian/Serbian** (`P` as letter, seed `19`; `P` as word space, seed `23`). **No coherent plaintext recovered.**

### Additional Exploratory Sweeps (Outside `replay_cat11656.py`)
- 50-restart German/Croatian SA on an earlier expanded transcription including partial left-edge glyphs.
- Pinned-crib German SA testing `> V̈ + = FÜR` paired with `DCOKO ∈ {LIEBE, DIESE, VIELE, DEINE, SIEHE}`; outputs showed only forced fragment overfitting without coherent prose across `S3`, `S4`, `S7`, `S8`, or `S10`.

## Conclusion & Verdict

**`TRAFFIC_CARD_ONLY`.** The postcard carries a genuine, structured c. January 1899 Central European pencil sign-cipher (with a notable `PDCOKO` 6-symbol repeat and an umlaut marker `V̈`), and we document a verified stamp/date correction against the catalogue record (`2 KREUZER`, Jan `99`, not `2-heller`, c. 1901). Because ~35–40% of the ~130 estimated total signs are faint, clipped, or heavily occluded by the portal wheel watermark and illustration at 1024×674 resolution—with no word spaces and no unconverted original scan available—unseeded plaintext recovery cannot be achieved reliably without overfitting.
