# Catalogue 11659 — Traffic Card (Full Tape Transcription & Code-Structure Profile)

**Verdict:** `TRAFFIC_CARD_ONLY` (`UNSOLVED_CODEBOOK_STRUCTURAL_TRAFFIC_CARD`)  
**Action:** Archive-mirror only (`archive_mirror_only`). No staged upstream issue is drafted because no codebook key or plaintext reading is recovered.  
**License:** MIT (see `LICENSE`).

## 1. Document & Provenance

- **Catalogue ID:** `11659`
- **Shelfmark:** Museu da Presidência da República (Lisbon), `PT/MPR/AOC/CX081/007` (Archeevo record `98876`, representation `55742`; recto `doc007_001.tif` served at `2048×1840` px)
- **Date / Office Stamp:** `EST. G. DOS TEL. DE LISBOA / 12 AGO 27 / 1ª SECÇÃO`
- **Header Tape:** `---- s l evora 64,-126,-12,-17/25,=`
- **Signature Tape:** `civil ,= joze paias` (José Paias, civil governor of Évora)
- **Verso Address (`doc007_002.tif`):** `= exmo ministro interior Lsboa` (stamped `844`, `Porte gratuito`)
- **Upstream Notes Cited (`docs/solve/11659.html` & Issue `#2503`):**
  - `docs/solve/11659.html`: *"not yet attempted by the project"*; notes pen ticks above groups without written reading. Live Gate-1 check: `0` hits for `11659` and `0` hits for every tested repeated/suffixed group (`03850`, `44755`, `23107`, `53901`, `63901`, `34901`, `93904`, `53808`).
  - Upstream Issue `#2503` (1913 Interior Ministry / Porto police lot) notes that the **Évora/Beja/Santarém lot (catalogue `4509–4520`)** has its **4th digit in `{2..5}` for every group**. Here in `#11659` (Évora, 12 Aug 1927), the **2nd digit (`d2`)** is in `{2..5}` for **`70/70` (`100.0%`)** of groups while `d4` spans `0..9` nearly uniformly — strongly indicating a **digit-reordered or sibling edition** of the same Portuguese Interior Ministry 5-digit numerical codebook.

## 2. Verbatim Pixel Transcription (Recto `doc007_001.tif`)

> Watermark-obscured middle groups on `L02–L04` (`23665`, `53683`, `84430`, `13816`, `04938`, `34005`, `83993`, `34614`) were audited at full zoom and are unambiguous. `[::]` on `L06` marks a faint double-colon/smudge on the tape between `32949` and `04837` (not a digit).

| Line | Verbatim Printed Tape Text |
|---|---|
| `L01` | `34542 75213 pelo 03850 93391 44658 ter 13816 45067 34452 54970 84575` |
| `L02` | `23107 63466 23348 03850 44755 tendo 23665 53683 84430 s que por 53901` |
| `L03` | `nao 93904 am 63849 ponto 33032 13816 04938 ser por 73725 apenas 63445` |
| `L04` | `a muito 24652 64924 34901 es 34005 e 83993 34614 53808 s por 64968` |
| `L05` | `15145 tao 04636 23107 ponto rogo v excia 43893 83045 03850 44755 minhas` |
| `L06` | `64520 as 63901 oes por 74582 14051 23107 24614 e 85218 ponto 32949 [::] 04837` |
| `L07` | `qualquer 13783 que v excia 63755 a 54793 23533 me para 14428 14785` |
| `L08` | `esta 33344 virgula 64520 a 12923 a 73850 es 74719 s 63849 44755 virgula` |
| `L09` | `pois 53036 83331 63386 94460 03799 am se 13184 84440 s ponto governador` |

**Closing:** `civil ,= joze paias`

## 3. Structural Profile (Programmatic)

| Metric | Value | Notes |
|---|---|---|
| Printed tape lines | `9` | Plus closing signature tape |
| Total tokens | `120` | `70` five-digit code groups, `49` clear Portuguese tokens, `1` tape mark (`[::]`) |
| Unique code groups | `61` | `6` repeated types: `03850` (3×), `23107` (3×), `44755` (3×), `13816` (2×), `63849` (2×), `64520` (2×) |
| Pen ticks above groups | `61` ticked / `9` unticked | Unticked: `L01` `34542, 75213, 03850, 93391, 44658, 45067`; `L05` `15145`; `L08` `63849, 44755` (`03850`, `63849`, and `44755` are ticked on other lines) |
| `d2 ∈ {2,3,4,5}` | `70/70` (`100.0%`) | Binomial `p = 1.394e-28` vs uniform `0.4` |
| `d2d3` span & gap | `29..52` (`20` distinct) | Block 1 (`29–40`): `39` occ; Block 2 (`44–52`): `31` occ; **missing `{ 32, 41, 42, 43 }`** (`0/70` in `41–43`, `p = 8.721e-05`) |
| Repeated `d3d4d5` tails (unique) | `4` shared tails | `614` (24614/34614), `755` (44755/63755), `850` (03850/73850), `901` (34901/53901/63901) |
| Clear suffixes after groups | `9` occurrences | `84430 s` (L02), `93904 am` (L03), `34901 es` (L04), `53808 s` (L04), `63901 oes` (L06), `73850 es` (L08), `74719 s` (L08), `03799 am` (L09), `84440 s` (L09) |

- **Digit distributions:** `d1` = `{'0': 7, '1': 9, '2': 8, '3': 8, '4': 6, '5': 6, '6': 11, '7': 5, '8': 7, '9': 3}`; `d2` = `{'2': 2, '3': 35, '4': 29, '5': 4}`; `d3` = `{'0': 6, '1': 5, '2': 2, '3': 5, '4': 7, '5': 6, '6': 7, '7': 10, '8': 11, '9': 11}`; `d4` = `{'0': 9, '1': 7, '2': 6, '3': 8, '4': 10, '5': 12, '6': 5, '7': 2, '8': 6, '9': 5}`; `d5` = `{'0': 10, '1': 6, '2': 5, '3': 8, '4': 6, '5': 12, '6': 6, '7': 5, '8': 7, '9': 5}`.
- **Key structural takeaway:** The sharp bimodal `d2d3` split (`29..40` vs. `44..52`, zero in `41–43`), uniform `d1`/`d4`/`d5`, repeated `03850 44755` bigram (`2×`: `L02` before `tendo`, `L05` before `minhas`), and shared `d3d4d5` tails (`901` appearing in `53901`, `34901 es`, `63901 oes`) establish a tightly constrained **5-digit codebook structure** ready for cross-matching once additional 1926–1927 Portuguese Interior Ministry telegrams with plaintext drafts surface.

## 4. Neighbor Sweep (`PT/MPR/AOC/CX081/005–009`)

- `98874` (`CX081/005`, undated): Petition copy (Justino de Montalvão Coelho → Foreign Minister, clear).
- `98875` (`CX081/006`, 1927-08-21): Telegram from Eduardo Cotching to President Carmona (clear).
- `98876` (`CX081/007`, 1927-08-12): **Target coded telegram** (Évora → Interior).
- `98877` (`CX081/008`, undated): Telegram from Associação de Lojistas da Covilhã (clear).
- `98878` (`CX081/009`, 1926-05): Telegram from Modesto Coelho Barreto (clear).

No companion coded telegram or plaintext copy is present in `CX081/005–009`.

## 5. Local Archive Sources & SHA-256 Digests

| Local File (not mirrored) | Label | Role | Bytes | SHA-256 |
|---|---|---|---|---|
| `mpr_98876_p2_289059.jpg` | doc007_001.tif (recto telegram) | primary_recto_scan | 569821 | `6f355dddeefa7d5c053e8946d534a10f1bc3d928719331505d78abddc80416d6` |
| `mpr_98876_p1_289058.jpg` | doc007_002.tif (verso address) | primary_verso_scan | 470957 | `40d9b46ddf7161cb346b414629e219642e5abd7c10b7cd441fb762faaad914df` |
| `desc_98876.json` | PT/MPR/AOC/CX081/007 | archeevo_description_json | 5008 | `c32bbda3ccde52c2e1c8d1cee6f1e4caa4b44e3cfd20221a0a85874f5d394f8a` |
| `rep_55742.json` | Representation 55742 | archeevo_representation_json | 739 | `6c93f972a31beaac4ca494f4fa5487337e4cd7835090ed7c38537b068d9965eb` |

*(All image and API JSON files remain local only and are excluded from mirroring.)*
