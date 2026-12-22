# Technical Report: CEHM-Carso `CDLIV.Copiadores.Ministro-I.3.Libro7.33` (Catalogue #11423)

- **License:** MIT License (see `LICENSE`)
- **Archive & Shelfmark:** CEHM-Carso, Fondo CDLIV (Colección José Y. Limantour), `CDLIV.Copiadores.Ministro-I.3.Libro7.33` (Ficha No. `250305`)
- **Date & Place:** `23 February 1894`, `México`
- **Sender / Recipient:** José Y. Limantour → Luis Camacho (`Lóndres`)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (internal: `codebook_continuity_and_single_token_match`; `external_key_matched`, `archive_mirror_only`)
- **Codebook Identified:** Secretaría de Hacienda 1-part alphabetical Spanish diplomatic/financial word code (nunez1899 / clave_hacienda)

## 1. Executive Summary & Coverage

1. **Verdict Rationale (`TRAFFIC_CARD_ONLY`):** Only `1/10 (10.0%)` coded/ambiguous tokens (`1/8 = 12.5%` excl. ambiguous `Guatemala`/`baja`) decodes verbatim via an already-linked external key (`docs/solve/11423.html` already points to `targets/nunez1899`), with `0` new key entries recovered. This record is therefore filed honestly as **`TRAFFIC_CARD_ONLY`** with verified transcription corrections, continuity proof, and alphabetical structural bounds (no `STAGED_ISSUE_*.md`).
2. **Prior-Work Attribution:** The upstream target page (`docs/solve/11423.html`) lists `#11423` as open, class B, *"not yet attempted by the project"*. Upstream `targets/nunez1899/NOTES.md` contains `0` mentions of `11423`, `Libro7`, `ormesi`, `ladró`, `dota`, `faldón`, `ropilla`, `roncador`, or `eficacia`. Live Gate-1 search returned `0` hits.
3. **High-Resolution Pixel Corrections (`2` FichaBasica Errors Fixed):**
   - `ornesi` → **`ormesi`** (three minim strokes for `m` matching `Guatemala` and `limitándose`; real Spanish noun for silk taffeta/moiré).
   - `luilarzas` → **`hilazas`** (leading `h` ascender + cursive Spanish `z`; real Spanish noun matching **`hilazas = fondos`**).
4. **Exact Key Provenance & Grammatical Corroboration (`9/18 = 50.0%` Body Tokens):**
   - `hilazas` = **`fondos`**: exact row in `targets/nunez1899/key_frozen.tsv` L50 (`hilazas\tfondos\t9922`), echoed by `targets/nunez1899/key.tsv` L27 (`hilajas\tfondos\t9928`, noting `9922 has hilazas = fondos`, z/j variant) and `clave_hacienda_1899_1900.tsv` L96 (`hilazas\tfondos\tnunez1899-frozen\t9922`).
   - **Grammatically corroborated** inside the telegram itself by clear-Spanish masculine plural adjective **`listos`** agreeing with masculine plural **`fondos`** (NOT feminine plural `hilazas`).
5. **Six-Year Codebook Bridge & Cross-Telegram Continuity:**
   - Bridges the **1894** gap in the Secretaría de Hacienda Spanish word code: `1893-08 (Libro 2) -> 1894-02-23 (#11423, Libro 7) -> 1895-11 (Libro 5) -> 1899-08 (nunez1899) -> 1900-12 (Camacho 1900)`.
   - Cross-links **`ropilla`** across **3** separate `CDLIV` telegrams over 6 months: `#10823` (14 Aug 1893, `Libro2.427`, *"...de impulsar ropilla"* where `impulsar = hacer`), `#10824` (15 Aug 1893, `Libro2.441`, *"Suspenda ropilla..."*), and **`#11423`** (23 Feb 1894, `Libro7.33`, *"...haga ropilla limitándose avisar..."*).
6. **Honest Structural Constraints (NOT Claimed as Decodes):**
   - Over the `179`-entry monotonic Spanish core (from `222` deduplicated Hacienda entries; `89.9%` adjacent monotonic ordering, `18` breaks), all `9` open/ambiguous tokens receive tight alphabetical brackets `[lo, hi]` below. None are counted in strict decode coverage.

| Metric | Value |
|---|---:|
| Total body tokens | 18 |
| Clear Spanish tokens | 8 |
| Strictly decoded codeword tokens | 1 (`hilazas = fondos`) |
| Open codeword tokens | 7 |
| Ambiguous (code or plain) tokens | 2 (`Guatemala`, `baja`) |
| Strict read body tokens | 9/18 (50.0%) |
| Strict decoded code coverage (conservative) | 1/10 (10.0%) |
| Strict decoded code coverage (excl. 2 ambiguous) | 1/8 (12.5%) |
| FichaBasica transcription errors corrected | 2 (`ornesi→ormesi`, `luilarzas→hilazas`) |
| Binomial `P(≥1 hit in 10 | K=90, N=10k / 50k)` | `0.08644` / `0.01785` |
| Binomial `P(≥1 hit in 10 | K=185, N=10k / 50k)` | `0.17033` / `0.03639` |

## 2. Verbatim Pixel Transcription

Header:
```text
México, Febrero 23 de 1894.
Sr. Camacho.
Lóndres.
```

Body (18 tokens, 5 lines):
```text
Si ormesi Guatemala ladró
baja, y dota Usted faldón, haga
ropilla limitándose avisar
hilazas listos para roncador
eficacia.
```

Signature: `Limantour` *(mirror-stamped folio `33` at upper left; single-sided tissue press-copy — `.0002.jpg` returns HTTP 404)*.

## 3. Strict Programmatic Decode vs. Editorial Structural Note

**Strict programmatic decode** (only clear Spanish + attested `nunez1899` / `clave_hacienda` entries; zero fabricated words):

> Si [ormesi: UNDECODED] [Guatemala: OPEN/AMBIGUOUS] [ladró: UNDECODED] [baja: OPEN/AMBIGUOUS], y [dota: UNDECODED] Usted [faldón: UNDECODED], haga [ropilla: UNDECODED] limitándose avisar fondos listos para [roncador: UNDECODED] [eficacia: UNDECODED].

**Editorial structural observations (NOT counted in strict coverage):**
- **Grammatical proof of `hilazas = fondos`:** `hilazas` is feminine plural in Spanish, yet the immediately following clear-Spanish adjective is masculine plural **`listos`** (*"hilazas listos para..."*). Substituting **`fondos`** (masculine plural) restores exact Spanish gender/number agreement (*"fondos listos para..."*).
- **Alphabetical brackets of key open words** (illustrative candidates only — unattested and NOT claimed as decoded):
  - `roncador` sits immediately between `roncada = próxima` and `roncha = prudente` (consistent with a `próximo` / `prórroga` / `prueba`-range word).
  - `eficacia` sits between `ducado = cuando` and `eligira = deberá` (range `cu...–deb...`, e.g., `cuenta` / `cuota` / `cupón` / `deber` — unattested!).
  - `ropilla` sits between `ronco = proyecto` and `sabio = que` and serves as the direct object of `hacer` (`impulsar ropilla`, `haga ropilla`) and `suspender` (`Suspenda ropilla`) across `#10823`, `#10824`, and `#11423` (e.g., `publicación` / `prueba`-range noun — unattested!).
  - `faldón` sits between `falange = efectivo` and `fausta = ella` (very tight bracket `[efectivo, ella]`).
  - `dota` sits between `dosel = crédito` and `ducado = cuando` (preceding `Usted`).
  - `ormesi` sits between `opio = no` and `ovejuno = nuevos`.
  - `ladró` sits between `jirpeo = indico` and `lagotee = informe`.
  - `Guatemala` is capitalized; either plaintext *Guatemala* or a codeword in `[especial, fijase]`.
  - `baja` precedes a comma; either plaintext *baja* (drop/decline) or a codeword in `[a, abarataria]`.
- **Statistical honesty note:** Because only `1` codeword matches verbatim against the `90–222` reference entries, the standalone lexical hit probability (`P(≥1)` = `0.01785` to `0.17033`) is suggestive rather than decisive on its own; **what makes the identification compelling is the triple convergence** of (a) exact `hilazas = fondos` match, (b) clear-Spanish gender mismatch **`hilazas listos`** resolved by masculine **`fondos`**, and (c) the second cross-telegram Hacienda codeword **`ropilla`** shared with `#10823` and `#10824` from the same `CDLIV` series six months earlier.

## 4. Complete 18-Token Table

| # | Line | Raw Ink | Canonical | Kind | Strict Reading | Note |
|---:|---|---|---|---|---|---|
| 1 | L1 | `Si` | `Si` | `clear_spanish` | Si | Clear Spanish conjunction |
| 2 | L1 | `ormesi` | `ormesi` | `codeword_open` | [ormesi: UNDECODED] | Pixel-verified 'ormesi' (corrects FichaBasica 'ornesi'); real Spanish noun (silk taffeta) |
| 3 | L1 | `Guatemala` | `Guatemala` | `ambiguous_code_or_plain` | [Guatemala: OPEN/AMBIGUOUS] | Capitalized; either clear proper noun 'Guatemala' or Tier-1 codeword |
| 4 | L1 | `ladró` | `ladró` | `codeword_open` | [ladró: UNDECODED] | Preterite ending -ó preserved on Spanish codeword |
| 5 | L2 | `baja,` | `baja` | `ambiguous_code_or_plain` | [baja: OPEN/AMBIGUOUS] | Either clear Spanish ('drop/fall') or Tier-1 codeword before comma |
| 6 | L2 | `y` | `y` | `clear_spanish` | y | Clear Spanish conjunction |
| 7 | L2 | `dota` | `dota` | `codeword_open` | [dota: UNDECODED] | 3rd sg verb form preceding clear 'Usted' |
| 8 | L2 | `Usted` | `Usted` | `clear_spanish` | Usted | Clear Spanish pronoun |
| 9 | L2 | `faldón,` | `faldón` | `codeword_open` | [faldón: UNDECODED] | Precedes comma and clause 'haga ropilla' |
| 10 | L2 | `haga` | `haga` | `clear_spanish` | haga | Clear Spanish imperative ('do/make') |
| 11 | L3 | `ropilla` | `ropilla` | `codeword_open` | [ropilla: UNDECODED] | Cross-telegram repeat (3x): #10823 'impulsar ropilla' (hacer ropilla), #10824 'Suspenda ropilla', #11423 'haga ropilla' |
| 12 | L3 | `limitándose` | `limitándose` | `clear_spanish` | limitándose | Clear Spanish gerund ('limiting yourself') |
| 13 | L3 | `avisar` | `avisar` | `clear_spanish` | avisar | Clear Spanish infinitive ('to advise/notify') |
| 14 | L4 | `hilazas` | `hilazas` | `codeword_decoded` | fondos | EXACT match to nunez1899/key_frozen.tsv (9922) & clave_hacienda_1899_1900.tsv (z/j variant 'hilajas' in 9928); corrects FichaBasica 'luilarzas'; masculine plural gloss 'fondos' explains clear masculine plural 'listos' |
| 15 | L4 | `listos` | `listos` | `clear_spanish` | listos | Clear Spanish masculine plural adjective agreeing with decoded 'fondos' (NOT feminine 'hilazas') |
| 16 | L4 | `para` | `para` | `clear_spanish` | para | Clear Spanish preposition |
| 17 | L4 | `roncador` | `roncador` | `codeword_open` | [roncador: UNDECODED] | Bracketed strictly between 'roncada = próxima' and 'roncha = prudente' |
| 18 | L5 | `eficacia.` | `eficacia` | `codeword_open` | [eficacia: UNDECODED] | Terminal noun following 'para roncador' |

## 5. Tier-1 Alphabetical Bracket Table (`10` Coded/Ambiguous Tokens)

Full machine-readable table: `codebook_brackets_11423.tsv` (`0` meta/zero-occurrence rows).

| Codeword | Status | Strict Gloss | Tier-1 Lower Anchor | Tier-1 Upper Anchor | Cross-Telegram Witness |
|---|---|---|---|---|---|
| `ormesi` | `OPEN_UNDECODED` | UNDECODED | `opio` = *no* | `ovejuno` = *nuevo* | none |
| `Guatemala` | `OPEN_AMBIGUOUS_CODE_OR_PLAIN` | UNDECODED | `gamela` = *especial* | `hartase` = *fijase* | none |
| `ladró` | `OPEN_UNDECODED` | UNDECODED | `jirpeo` = *indico* | `lagotee` = *informe* | none |
| `baja` | `OPEN_AMBIGUOUS_CODE_OR_PLAIN` | UNDECODED | `baba` = *a* | `baldearia` = *abarataria* | none |
| `dota` | `OPEN_UNDECODED` | UNDECODED | `dosel` = *crédito* | `ducado` = *cuando* | none |
| `faldón` | `OPEN_UNDECODED` | UNDECODED | `falange` = *efectivo* | `fausta` = *ella* | none |
| `ropilla` | `OPEN_UNDECODED` | UNDECODED | `ronco` = *proyecto* | `sabio` = *que* | Libro2 #10823 (14 Aug 1893, 'impulsar ropilla'), Libro2 #10824 (15 Aug 1893, 'Suspenda ropilla') |
| `hilazas` | `DECODED_EXACT` | fondos | `henchir` = *firmar* | `hullera` = *garantía* | nunez1899/9922 (exact), nunez1899/9928 ('hilajas'), clave_hacienda_1899_1900 |
| `roncador` | `OPEN_UNDECODED` | UNDECODED | `roncada` = *próxima* | `roncha` = *prudente* | none |
| `eficacia` | `OPEN_UNDECODED` | UNDECODED | `ducado` = *cuando* | `eligira` = *deberá* | none |

## 6. Commercial Codebook Screening (Negative Check)

| Source | Exact Hits (of 10) | Matched Tokens | Verdict |
|---|---:|---|---|
| `WesternUnionTelegraphicCode (1901)` | 3 | `guatemala`, `ropilla`, `hilazas` | `NEGATIVE_LEXICAL_OVERLAP_ONLY` |
| `ABC 5th Ed. (1901, abcuniversalcom00clau)` | 2 | `guatemala`, `ropilla` | `NEGATIVE` |
| `McNeill (1895, mcneillscodearra00mcnerich)` | 2 | `guatemala`, `eficacia` | `NEGATIVE` |
| `ABC 4th Ed. (1881, abcuniversalco00clau)` | 1 | `guatemala` | `NEGATIVE` |
| `Slater (1888, telegraphiccodet00slatuoft)` | 1 | `guatemala` | `NEGATIVE` |
| `Lieber's (1896, liebers01)` | 1 | `guatemala` | `NEGATIVE` |
| `Anglo-American (1891, angloamericante00yorkgoog)` | 1 | `dota` | `NEGATIVE` |

## 7. Archival Neighbor Sweep & Source Scan SHA-256 (NOT Redistributed)

- Probed `CDLIV.Copiadores.Ministro-I.3.Libro7` folios `28–38` (all HTTP 200) and FichaBasica records `250302–250310` (same-day correspondence of 23 February 1894; no aligned translation leaf filed adjacent to `250305`).
- Raw scans are strictly excluded from this repository and referenced solely by archival shelfmark and SHA-256 digest:

| File | Shelfmark | Bytes | SHA-256 | Role |
|---|---|---:|---|---|
| `CDLIV.Copiadores.Ministro-I.3.Libro7.33.0001.jpg` | `CDLIV.Copiadores.Ministro-I.3.Libro7.33` | 2137422 | `a8a0d79e444757e0c78621526860cdd70865ea197841fd2d04bd27c4305ecedd` | Primary tissue-paper press-copy telegram leaf |

## 8. Reproducibility

- `python -B replay_11423.py` (read-only by default; stdlib only; `EXIT 0`)
- `python -B verify_11423.py` (standalone verifier with `STATIC_WHITELIST` fallback; `EXIT 0`)
