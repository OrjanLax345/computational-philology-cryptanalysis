# Technical Report: CEHM-Carso `CDLIV.2a.1910.36.105` (Catalogue #11448)

- **License:** MIT License (see `LICENSE`)
- **Archive & Shelfmark:** CEHM-Carso, Fondo CDLIV (Colección José Y. Limantour), `CDLIV.2a.1910.36.105` (Ficha No. `283362`)
- **Date & Header:** `4 September 1913`, `MEXICO 234 38 ANGLO` *(note: printer's `O` carries a minor ink tail)*
- **Postmarks:** Page 1 `VICHY / 4 -9 / [13] / ALLIER (re-forwarded from Paris 75; PCV 1F90)`; Page 2 `VICHY / 4 -9 / 13 / ALLIER`
- **Sender / Recipient:** Manuel Zamacona ('Z', per CEHM ficha #283362) → Jose Y. Limantour ('JUSTITIA'), Thermal Palace Hotel, Vichy
- **Verdict:** **`PARTIAL_BREAK`**
- **Codebook Identified:** Limantour / Docena 'VANGLO' ('ANGLO' / 'via Anglo') private cable code (1912-1914)

## 1. Key Findings & Coverage

| Metric | Value |
|---|---|
| Telegraph header word count | 38 (re-forwarded Paris 75 → Vichy; 30 raw body tokens) |
| Split body tokens (`4` fused/affixed tokens expanded) | 30 → 34 |
| Strict codeword occurrences decoded | **6/18 (33.3%)** |
| Strict unique codewords decoded | **6/18 (33.3%)** |
| Undecoded codeword occurrences / unique stems | 12 / 12 |
| Overlaps with prior VANGLO lexicon (`102` local TSV entries) | 4 (0 contradictions) |
| New neighbor-verified VANGLO delta entries in TSV | 17 (from `CDLIV.2a.1910.36.105–36.108` & `28.22`) |

## 2. Verbatim Pixel Transcription (High-Resolution Scans)

Envelope address (`0001.jpg`):

```text
= RÉEXPÉDIÉ DE PARIS 75 =
JUSTITIA THERMAL PALACE
HOTEL VICHY =
PCV 1F90 =.
```

Message tape strips (`0002.jpg`):

```text
MEXICO 234 38 ANGLO
THRONEST TREPANGS MOST ABSOLUTE SILVIQUEAM MONTIFERING
JALABERT MEETGELD WASHINGTON VIA HABANA KEYWEST GEWONER
INNECTET GEGENPOL MONDTROM GOBONS SARACORIED STOPI THESPIAN
TURABULAME HUGONIORS INCIOUR STOP GAROUS WASHINGTON
PENSPUERAM WILLARD HOTEL = Z =
```

Fused / affixed tokens:

| Raw token | Chars | Split components |
|---|---:|---|
| `SILVIQUEAM` | 10 | `SILVIQUE + AM` |
| `MONTIFERING` | 11 | `MONTIFER + ING` |
| `STOPI` | 5 | `STOP + I` |
| `HUGONIORS` | 9 | `HUGONIOR + 'S` |

## 3. Strict Programmatic Decode vs. Editorial Context Note

**Strict programmatic decode** (only attested `VANGLO` and neighbor-verified mappings; zero fabricated words):

> [THRONEST: UNDECODED] [TREPANGS: under] most absolute [SILVIQUE: UNDECODED] am [MONTIFER: leave]+ing [JALABERT: To day] [MEETGELD: for] Washington via Habana Key West [GEWONER: UNDECODED] [INNECTET: UNDECODED] [GEGENPOL: UNDECODED] [MONDTROM: UNDECODED] [GOBONS: UNDECODED] [SARACORIED: UNDECODED]. I [THESPIAN: taken] [TURABULAME: UNDECODED] [HUGONIOR: Hugo Scherer]'s [INCIOUR: UNDECODED]. [GAROUS: UNDECODED] Washington [PENSPUERAM: UNDECODED] Willard hotel = Z [Manuel Zamacona] =

**Editorial context note (NOT counted in strict coverage):**
- [THRONEST: e.g. acting] under most absolute [SILVIQUE: e.g. secrecy] [I] am leaving today for Washington via Habana Key West [GEWONER INNECTET GEGENPOL MONDTROM GOBONS SARACORIED]. Stop. I [have] taken [TURABULAME] Hugo Scherer's [INCIOUR]. Stop. [GAROUS: e.g. address] Washington [PENSPUERAM: e.g. at] Willard Hotel. — Z [Manuel Zamacona]. Cross-checked with neighbor 36.106 (21 Sep 1913, New York): Zamacona traveled north for talks with the U.S. Government on Huerta's candidacy.
- In neighbor `CDLIV.2a.1910.36.108` p.2 (`DE MEXICO 161 12 = ANGLO`), `RETAXABO` recurs twice in contexts where `36.107` gives `power attorney` and `36.108` translates the second slot differently; `RETAXABO` is therefore omitted from `codebook_delta_11448.tsv` pending an additional witness.
- `SABADO` opening both `36.104` (postmarked Sun `31 Aug 1913`, `BOURSE / T 31 AOUT 13 / PARIS`) and `36.106` (received Sun `21 Sep 1913`) is the Spanish day-of-week dispatch tag (*Saturday*), NOT a `VANGLO` codeword; `MELYRIS` alone translates to `"American Government"` (2x on `36.106`).
- On `36.106.0002.jpg`, French Hughes telegraph tape renders `W` as digraph `VV` (`NEVVYORK` = `NEWYORK`; thus `VVISCHEN` = canonical `WISCHEN`).
- On `36.107.0002.jpg`, `SATANICO` aligns directly to `"Can you recommend"` (*sic*, `"recomend"`), separate from the following plaintext `ME`.

## 4. Strict Lexicon Applied to #11448

| Codeword | Gloss | Status | Witness Source |
|---|---|---|---|
| `TREPANGS` | under | `EXACT_VANGLO` | VANGLO lexicon (CDLIV.2a.1910.18.104_107 p.1) |
| `MONTIFER` | leave | `EXACT_VANGLO` | VANGLO lexicon (CDLIV.2a.1910.27.143 p.1) |
| `JALABERT` | To day | `EXACT_VANGLO` | VANGLO lexicon (CDLIV.2a.1910.27.147 p.2) |
| `MEETGELD` | for | `MULTI_WITNESS_VERIFIED` | VANGLO lexicon stem MEETGEL (1910.18.104_107 p.1) + CDLIV.2a.1910.36.107 p.2 verbatim MEETGELD |
| `THESPIAN` | taken | `EXACT_VANGLO` | VANGLO lexicon (CDLIV.2a.1910.18.104_107 p.1) |
| `HUGONIOR` | Hugo Scherer | `EXACT_NEIGHBOR` | CDLIV.2a.1910.28.22 p.1 ('Hugonior, Mexico') |

## 5. Commercial Codebook Elimination (All 18 Unique Stems)

| Codebook Tested | Exact Hits (#11448) | Verdict | Key Evidence |
|---|---|---|---|
| Western Union Telegraphic Code (1900) | 10/18 | `ELIMINATED_AS_PHRASEBOOK` | JALABERT='Is it thin enough?', MONTIFER='...618', THESPIAN='I', GEWONER='Petroleum of high grade' (hits: garous, gegenpol, gewoner, gobons, jalabert, meetgeld, mondtrom, montifer, thespian, trepangs) |
| ABC Telegraphic Code 5th Ed. (1901) | 6/18 | `ELIMINATED_AS_PHRASEBOOK` | Missing 12/18 #11448 stems (hits: garous, gegenpol, gewoner, jalabert, meetgeld, thespian) |
| Westinghouse Code (1902) | 1/18 | `ELIMINATED_AS_PHRASEBOOK` | Only 1/18 hit (meetgeld) |
| Bedford McNeill Mining & General Code (1908) | 0/18 | `ELIMINATED` | 0/18 exact hits |
| Lieber's Standard Telegraphic Code | 0/18 | `ELIMINATED` | 0/18 exact hits |
| Limantour/Docena VANGLO private codebook (1912-1914) | 5/18 | `CONFIRMED_MATCH` | Exact matches on TREPANGS, MONTIFER, JALABERT, THESPIAN + stem MEETGEL/verbatim MEETGELD; header explicitly carries routing tag 'ANGLO' (=VANGLO) |

## 6. Prior Work & Attribution

- No prior solve or issue found for catalogue #11448 or CDLIV.2a.1910.36.105 in live Gate-1 check.
- Reuses 4 exact entries (TREPANGS, MONTIFER, JALABERT, THESPIAN) plus stem MEETGEL from the previously reconstructed VANGLO 1912-1913 lexicon (open upstream issue #3110 covering #10756/#10758, 0 coverage of #11448/36.105; local TSV 102 entries); 0 contradictions.

## 7. Primary & Neighbor Witness Scans (SHA-256; NOT Redistributed)

Raw archive scans are strictly excluded from this repository and referenced solely by archival shelfmark and SHA-256 checksum.

### Primary Target Scans

| File | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `CDLIV.2a.1910.36.105.0001.jpg` | 1,234,317 | `a6c69871c7d0c47972a272ff4b26b4378f03cb114331f99c5a9573854f297905` | Envelope / address leaf (re-forwarded from Paris 75 to Thermal Palace Hotel Vichy; PCV 1F90; VICHY 4 -9 [13]) |
| `CDLIV.2a.1910.36.105.0002.jpg` | 1,362,879 | `c8a697d969cbdc756cc04b4d8a469c90e7911f5e30df259fc90f8d215471166a` | Telegram body leaf (MEXICO 234 38 ANGLO; VICHY 4 -9 13 ALLIER) |

### Archival Neighbor Witness Scans

| File | Shelfmark | Bytes | SHA-256 | Role |
|---|---|---|---|---|
| `36.104.0002.jpg` | `CDLIV.2a.1910.36.104` | 1,353,531 | `6ff2f3339fc1f96fda1555f0b3b1299231fa2ece8ed65b40aa15e92eb78fe806` | Coded telegram PARIS MEXICO 112 8 ANGLO (postmark 31 Aug 1913, BOURSE T 31 AOUT 13 PARIS; SABADO Saturday dispatch tag, KATVISCH='at your disposal' w/ pencil gloss) |
| `36.106.0001.jpg` | `CDLIV.2a.1910.36.106` | 1,368,619 | `f6bd9c9701f7e5379710b30bf07efe03789a8b003a40a0ab2e3071c937a78cbc` | Handwritten English translation of 36.106 (21 Sep 1913; American Governt, Huerta, Macmanus, Mexican Governt) |
| `36.106.0002.jpg` | `CDLIV.2a.1910.36.106` | 1,393,685 | `fc6b60a92ee1c01c18757b915e5bb54d7b939c648242fa8980b6b7de8470caa2` | Coded telegram NEVVYORK 574 43 = HCIAL (21 Sep 1913; Hughes VV=W digraph; TREFEDAD, MONTUOSA, MELAFORO, MELYRIS, VVISCHEN=WISCHEN, INNINGS) |
| `36.107.0002.jpg` | `CDLIV.2a.1910.36.107` | 1,401,608 | `adfd9fd6c781419f542a5c281f888d225d9f1584e9c8d1681f1baae8ed5bf636` | Coded telegram PARIS MEXICO 35 12 VANGLO (5 Jan 1914; verbatim MEETGELD='for', REPAUSAS='died', SATANICO, RETAXABO) |
| `36.108.0002.jpg` | `CDLIV.2a.1910.36.108` | 1,432,444 | `1c6d9306d80e9e11f0eeecc0ac6b97a14d4f78ecf95e8debe491e150fda3b8b4` | Coded telegram DE MEXICO 161 12 = ANGLO (7 Jan 1914; handwritten translation incl. GALALIM, GESTUDO, MILTZALF) |
| `28.22.0001.jpg` | `CDLIV.2a.1910.28.22` | 786,979 | `d3882a9acee4fab69cf3aecf9d8af67c8581d1936444fae1945a37834d7c7a34` | Sent telegram 21 June 1913 addressed 'Hugonior, Mexico' (Hugo Scherer cable alias witness) |
