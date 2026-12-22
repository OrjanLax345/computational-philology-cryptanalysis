# Technical Report: CEHM-Carso `CDLIV.Copiadores.Ministro-I.3.Libro7.54` (Catalogue #11424)

- **License:** MIT License (see `LICENSE`)
- **Archive & Shelfmark:** CEHM-Carso, Fondo CDLIV (Colección José Y. Limantour), `CDLIV.Copiadores.Ministro-I.3.Libro7.54` (Ficha No. `250327`)
- **Date & Place:** `26 February 1894`, `México`
- **Sender / Recipient:** José Y. Limantour → Luis Camacho (`Londres`)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (internal: `stem5_continuity_traffic_card`; `external_key_matched`, `archive_mirror_only`)
- **Codebook Identified:** Secretaría de Hacienda dual-tier Spanish/English word code (nunez1899 / clave_hacienda)

## 1. Executive Summary & Coverage

1. **Verdict Rationale (`TRAFFIC_CARD_ONLY`):** With `0/8` exact verbatim matches, `2/8` (`25.0%`) stem-5 matches from an already-linked external key (`targets/nunez1899/key_frozen.tsv`), `0` new key entries recovered, and `6/8` (`75.0%`) coded tokens still undecoded (operational message unreadable), this record is filed honestly as **`TRAFFIC_CARD_ONLY`** (no `STAGED_ISSUE_*.md`), preserving all stem-5 phrase, binomial, dual-tier, and alphabetical-bracket findings.
2. **Prior-Work Attribution (Explicit):** Upstream `docs/solve/11424.html` (checked 2026-12-21) lists `#11424` as open, class B, *"not yet attempted by the project"*, and **already carries the verbatim transcription** *"Injustice tiro Italia ha supurado sigilar sestil carols estampa"*. Our blind high-resolution pixel audit independently confirms that transcript and verifies that CEHM FichaBasica `250327` contains **3 errors**: `superado` → **`supurado`** (hyphenated `supu-/rado`), `vigilar` → **`sigilar`**, and completely omitted **`sestil`**. Upstream `targets/nunez1899/NOTES.md` has `0` mentions of `11424` or `Libro7`. Live Gate-1 search returned `0` hits.
2. **Strict Stem-5 Decode (`2/8 = 25.0%` Codewords; `0/8 = 0.0%` Exact; `3/9 = 33.3%` Body Tokens):**
   - **`supurado`** (`supu-/rado`, stem `supur-` → `targets/nunez1899/key_frozen.tsv` **L89**: `supurar\tresolver\t9929`; also `clave_hacienda_1899_1900.tsv` L171 `supurante\tresolución\t10762`) → **`resuelto`** (participle `-ado` agreeing with clear auxiliary **`ha`**).
   - **`sigilar`** (stem `sigil-` → `targets/nunez1899/key_frozen.tsv` **L87**: `sigile\treduzca\t9930`) → **`reducir`** (infinitive `-ar` complementing **`ha resuelto`**).
   - Together, they form the exact 3-word consecutive Spanish verb phrase **`ha resuelto reducir`**.
3. **Statistical Significance (Conservative 5-Char Prefix Match, `K=88` Unique Prefixes in `key_frozen.tsv`):**
   - `P(≥2 hits in 8 | K=88, N=10,000)` = **`0.0020932`** (`2.093e-03`)
   - `P(≥2 hits in 8 | K=88, N=50,000)` = **`0.0000861`** (`8.610e-05`)
4. **Dual-Tier Architecture Confirmed in 1894:** Alongside Tier-1 Spanish dictionary words (`tiro`, `supurado`, `sigilar`, `sestil`, `estampa`), `#11424` uses **two English codewords** (`Injustice`, `carols`) matching the dual-tier Hacienda design later attested in `camacho1900` (`#10759–#10763`, e.g., `blotted`, `credential`, `harness`, `hassh`).

| Metric | Value |
|---|---:|
| Total body tokens | 9 |
| Clear Spanish tokens | 1 (`ha`) |
| Exact verbatim codeword decodes | 0/8 (0.0%) |
| Inflectional stem-5 codeword decodes | 2/8 (25.0%) |
| Open undecoded codewords | 6/8 |
| Read body tokens (clear + stem-5) | 3/9 (33.3%) |
| FichaBasica `250327` errors confirmed | 3 (`superado→supurado`, `vigilar→sigilar`, omitted `sestil`) |
| Binomial `P(≥2 stem-5 in 8 | K=88, N=10k / 50k)` | `2.093e-03` / `8.610e-05` |

## 2. Verbatim Pixel Transcription

Header (faint oval stamp upper left: `MINISTERIO DE HACIENDA / 26 FEBR 94 / MEXICO / SECRETARIA PARTICULAR`):
```text
México, Febrero 26 de 1894.
Cablegrama.
Camacho
Londres.
```

Body (9 tokens, 2 lines; `supu-/rado` hyphenated across L1–L2):
```text
Injustice tiro Italia ha supu-
rado sigilar sestil carols estampa.
```

Signature: `Limantour` *(single-sided press-copy; `.0002.jpg` returns HTTP 404; folio `54` stamped upper right)*.

## 3. Strict Programmatic Decode vs. Editorial Structural Note

**Strict programmatic decode** (distinguishing stem-5 forms honestly; zero guessed glosses):

> [Injustice: UNDECODED] [tiro: UNDECODED] [Italia: UNDECODED] ha [supurado ~ supurar: resuelto] [sigilar ~ sigile: reducir] [sestil: UNDECODED] [carols: UNDECODED] [estampa: UNDECODED].

**Editorial structural observations (NOT counted in strict coverage):**
- The `6` open codewords remain **strictly undecoded**. Their Tier-1 alphabetical brackets from the `179`-entry monotonic Spanish core (`89.9%` adjacent monotonic ordering, `18` breaks) are recorded below:
  - `sestil` lies strictly between `segregarte = recibir` and `sifon = reduccion` (consistent with an `r`-initial financial noun such as *rédito* — unattested!).
  - `estampa` lies strictly between `enojaria = Desearía` and `estorbos = dificultades` (consistent with a `d`-initial noun — unattested!).
  - `tiro` lies between `tinglar = ser` and `tornaguia = situacion`.
  - `Italia` is capitalized (either plaintext *Italia* or a Tier-1 word in `[intitularse = se impriman, jirpee = indique]`).
  - `Injustice` and `carols` are English Tier-2 candidate codewords outside the Spanish alphabetical sequence.

## 4. Complete 9-Token Table

| # | Line | Raw Ink | Canonical | Kind | Tier | Strict Reading |
|---:|---|---|---|---|---|---|
| 1 | L1 | `Injustice` | `Injustice` | `codeword_open` | Tier-2 English candidate | [Injustice: UNDECODED] |
| 2 | L1 | `tiro` | `tiro` | `codeword_open` | Tier-1 Spanish | [tiro: UNDECODED] |
| 3 | L1 | `Italia` | `Italia` | `codeword_open` | Ambiguous proper noun or Tier-1 | [Italia: UNDECODED] |
| 4 | L1 | `ha` | `ha` | `clear_spanish` | Clear Spanish | ha |
| 5 | L1-L2 | `supu- / rado` | `supurado` | `codeword_stem_decoded` | Tier-1 Spanish (stem-5) | [supurado ~ supurar: resuelto] |
| 6 | L2 | `sigilar` | `sigilar` | `codeword_stem_decoded` | Tier-1 Spanish (stem-5) | [sigilar ~ sigile: reducir] |
| 7 | L2 | `sestil` | `sestil` | `codeword_open` | Tier-1 Spanish | [sestil: UNDECODED] |
| 8 | L2 | `carols` | `carols` | `codeword_open` | Tier-2 English candidate | [carols: UNDECODED] |
| 9 | L2 | `estampa.` | `estampa` | `codeword_open` | Tier-1 Spanish | [estampa: UNDECODED] |

## 5. Tier-1 Alphabetical Bracket Table (`8` Coded Tokens)

Full machine-readable table: `codebook_brackets_11424.tsv` (`0` meta/zero-occurrence rows).

| Codeword | Status | Strict Gloss | Tier-1 Lower Anchor | Tier-1 Upper Anchor | Witness |
|---|---|---|---|---|---|
| `Injustice` | `OPEN_UNDECODED` | UNDECODED | `indice` = *Hoy* | `insuden` = *importen* | none |
| `tiro` | `OPEN_UNDECODED` | UNDECODED | `tinglar` = *ser* | `tornaguia` = *situacion* | none |
| `Italia` | `OPEN_UNDECODED` | UNDECODED | `intitularse` = *se impriman* | `jirpee` = *indique* | none |
| `supurado` | `DECODED_STEM5` | resuelto (stem: supurar = resolver) | `sosegarlo` = *renovarlo* | `supurante` = *resolución* | targets/nunez1899/key_frozen.tsv L89 (9929); clave_hacienda_1899_1900.tsv L171 (10762) |
| `sigilar` | `DECODED_STEM5` | reducir (stem: sigile = reduzca) | `sifon` = *reduccion* | `sigile` = *reduzca* | targets/nunez1899/key_frozen.tsv L87 (9930) |
| `sestil` | `OPEN_UNDECODED` | UNDECODED | `segregarte` = *recibir* | `sifon` = *reduccion* | none |
| `carols` | `OPEN_UNDECODED` | UNDECODED | `cardo` = *adelanto* | `cebador` = *Agente* | none |
| `estampa` | `OPEN_UNDECODED` | UNDECODED | `enojaria` = *Desearía* | `estorbos` = *dificultades* | none |

## 6. Commercial Codebook Screening (Negative Check)

| Source | Exact Hits (of 8) | Matched Tokens | Verdict |
|---|---:|---|---|
| `WesternUnionTelegraphicCode (1901)` | 3 | `injustice`, `tiro`, `italia` | `NEGATIVE_LEXICAL_OVERLAP_ONLY` |
| `Slater (1888, telegraphiccodet00slatuoft)` | 1 | `injustice` | `NEGATIVE` |
| `Anglo-American (1891, angloamericante00yorkgoog)` | 1 | `tiro` | `NEGATIVE` |
| `Moreing (1888, telegraphicminin00morerich)` | 1 | `injustice` | `NEGATIVE` |
| `ABC 4th Ed. (1881, abcuniversalco00clau)` | 0 | — | `NEGATIVE` |
| `ABC 5th Ed. (1901, abcuniversalcom00clau)` | 0 | — | `NEGATIVE` |
| `Lieber's (1896, liebers01)` | 0 | — | `NEGATIVE` |
| `McNeill (1895, mcneillscodearra00mcnerich)` | 0 | — | `NEGATIVE` |

## 7. Archival Neighbor Sweep & Source Scan SHA-256 (NOT Redistributed)

- Probed `CDLIV.Copiadores.Ministro-I.3.Libro7` folios `50–58` (all HTTP 200) and FichaBasica records `250324–250331` (same-day correspondence of 26 February 1894; no aligned translation leaf filed adjacent to `250327`).
- Raw scan is strictly excluded from this repository and referenced solely by archival shelfmark and SHA-256 digest:

| File | Shelfmark | Bytes | SHA-256 | Role |
|---|---|---:|---|---|
| `CDLIV.Copiadores.Ministro-I.3.Libro7.54.0001.jpg` | `CDLIV.Copiadores.Ministro-I.3.Libro7.54` | 1999455 | `eaeac58cb0bf6ed181fac99bcbc07f7bb2d73bf65b9439d363a987cc3770643e` | Primary press-copy cablegram leaf |

## 8. Reproducibility

- `python -B replay_11424.py` (read-only by default; stdlib only; `EXIT 0`)
- `python -B verify_11424.py` (standalone verifier with `STATIC_WHITELIST` fallback; `EXIT 0`)
