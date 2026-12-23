> **STAGED ARCHIVE-ONLY** — Do **not** submit upstream without explicit maintainer/user authorization.

# Prior-art resolution & errata: catalogue 12029 — Pless to Lossow / Liman von Sanders, Nov 1915 (Red Falkenhayn Satzbuch)

**License:** MIT License (see `LICENSE`). All counts and statistics below are computed deterministically by `replay_cat12029.py`.

## Status: Already Decoded (Prior Art) + Primary-Scan Errata

Catalogue **#12029** (`NARA, RG 242, T1022, roll 759, ff. 0616–0619, 0691–0695`; NAID `336511516`) is **already decoded and published** by **George Lasry (November 2026)** on *The WWI Cipher Repository* (`ww1ciphers.com`) under the **Red "Falkenhayn" *Satzbuch*** (`PAGLI`, pages `303–406`, initial `1 → 3`, null `30232`). We make **no novelty claim** to breaking the codebook or the three telegrams.

However, an independent audit of all **14 full-resolution NARA TIFF scans** (`f0615`–`f0621`, `f0690`–`f0696`) surfaces three concrete catalogue & transcription corrections:

1. **Systematic `8 → 3` teleprinter misreading in `nr 9774 p` (`ff. 0691–0694`) on `ww1ciphers.com`:** The published transcript contains **`0` occurrences of `'8'` across 1135 digits** (227 five-digit groups), versus **23/370 (6.22%)** in typed `f.0616` and **44/675 (6.52%)** in typed `f.0618` (exact binomial **`P = 2.176e-33`**, expected **72.8** `'8'`s; positions 1–4: **`P = 1.142e-33`**).
   - Notable proved corrections (visual + alphabetical / typed-frame match):
     - `36314` → **`36814`** (*Punkt (.)*, ×6; `363-14` violates alphabetical order between *noch* and *Oberst*).
     - `33322` (*"Flugzeug-"*) → **`38822`** (*über*, ×1; matches typed `f.0618`).
     - `32367` (*"eigenen"*) → **`32867`** (*erobert-/erprobt-*, ×1; matches typed `f.0616`/`f.0618`).
     - `30513` (*"allerdings"*) → **`30518`** (*aller*, ×1; matches typed `f.0618`).
     - `33033` (*"fahr-"*) → **`33083`** (×4, in repeated bigram `33071 33083` matching typed `f.0616`).
     - `32043` → **`32048`** (*dem*, ×1 at `f.0691` L8 / `f.0693` V2).
     - `30305` → **`30805`** (*auf*, ×1 proved at `f.0691` L8 / `f.0693` V2; 4 further occurrences flagged as candidates).
     - `37330` → **`37830`** (*sein*, ×1 proved in `40455 37830 36814` matching `f.0618`; 1 further occurrence flagged as candidate).
   - **9** additional occurrences (`30305`, `33533`, `33013`, `33432`, `37330`) collide with `f.0616`/`f.0618` under `3 → 8` and are conservatively tagged `TW_MATCH_CAND`.
2. **Three non-`'8'` digit corrections on `nr 9774 p` (confirmed on both Copy I `f.0691` and *Vergleichung* Copy II `f.0693`) + margin recovery on `f.0618`:**
   - `f.0691` L8 / `f.0693` V2: `31414` (*Besitz*) → **`31314`** (*bekannt*).
   - `f.0691` L8 / `f.0693` V3: `32532` (*einschiff-*) → **`32502`** (open-top `0` in `d4`).
   - `f.0691` L10 / `f.0693` V4: `39533` (*verständig-*) → **`395[3/8]9`** (final digit `9`, not `3`).
   - `f.0618` left margin: `[?]0599` → **`[3]0599`** (*annähernd*; gamma-lifted `3` aligned under `37829`).
3. **Catalogue metadata corrections:** `folio_note` `40493` → **`40490`** (*zur*); `f.0616` ends `nr . 17761 op` (No. 741) whereas `f.0618` ends `nr . 17760 op` (No. 742).

## Primary Scan Digests (key frames)

- `f0616.tif` (35922638 B, NARA `336512132`): `b8b1563c39461c480015d3e8971f4476590e1f213bd34bab6e86835c8fdcc7df`
- `f0618.tif` (33677502 B, NARA `336512134`): `3c51eafd7877e9d11aa91e788ebb6623fc1930681acbd46823171a1a53f638f7`
- `f0691.tif` (36176718 B, NARA `336512207`): `6e2cd78982ad57b70143eff35b6a226f3a0c21e62240bb26e6e777b6d7986c54`
- `f0692.tif` (36371662 B, NARA `336512208`): `53d8234c8109e985e1bc42ee32706595701818fdc5b3e7577b48606b2501c834`
- `f0693.tif` (36259406 B, NARA `336512209`): `59fd79411dc67db9a06904b018b4019591aff8bade5fa1bbe77caed44f40f4b7`
- `f0694.tif` (36259406 B, NARA `336512210`): `eeec66eb400c03a792fa34cb205a324f463b62cf611c313dc15bf9affd1d6301`

## References

- `https://ww1ciphers.com/chapter/satzbuch-falkenhayn`
- `https://ww1ciphers.com/message/nara-rg242-t1022-r759-0616-unidentified`
- `https://ww1ciphers.com/message/nara-rg242-t1022-r759-0618-unidentified`
- `https://ww1ciphers.com/message/nara-rg242-t1022-r759-0691-unidentified`
