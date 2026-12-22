# Technical Report: CEHM-Carso `CDLIV.2a.1910.28.13` (Catalogue #11445)

- **License:** MIT License (see `LICENSE`)
- **Archive & Shelfmark:** CEHM-Carso, Fondo CDLIV (Colección José Y. Limantour), `CDLIV.2a.1910.28.13` (Ficha No. `281079`)
- **Date & Header:** `20 June 1913`, `-+- LONDON 0120 57 20/6 11.4,=`
- **Postmarks:** Page 1 `PARIS 75 / 12 30 / 20 JU 6 / 13 / R. LA PEROUSE`; Page 2 `BOURSE / T 20 JUIN 13 / PARIS`
- **Sender / Recipient:** Hugo Scherer (London) → José Y. Limantour (Hotel Mercedes, Paris)
- **Verdict:** **`PARTIAL_BREAK`**
- **Codebook Identified:** Limantour / Docena 'VANGLO' private cable code (1912-1913, Berne Official Vocabulary words)

## 1. Key Findings & Coverage

| Metric | Value |
|---|---|
| Telegraph header word count | 57 / 57 (4 address + 53 body) |
| Forwarded encoded segment tokens (raw → split) | 40 → 45 (5 fused `<=10`-char pairs) |
| Strict codeword occurrences decoded | **11/26 (42.3%)** |
| Strict unique codewords decoded | **9/24 (37.5%)** |
| Undecoded codeword occurrences / unique stems | 15 / 15 |
| Overlaps with prior VANGLO lexicon (`CDLIV.2a.1910.18` / `27.149`) | 3 (0 contradictions) |
| New neighbor-verified VANGLO delta entries in TSV | 18 (from `CDLIV.2a.1910.28.6–28.16`) |

## 2. Verbatim Pixel Transcription (High-Resolution Scans)

Envelope address (`0001.jpg`):

```text
= LIMANTOUR HOTEL MERCEDES PARIS
```

Message tape strips (`0002.jpg`):

```text
-+- LONDON 0120 57 20/6 11.4,=
,= GRACIAS TELEGRAMA  ESTA MANANA TELEGRAFIE SCHROEDER SENTIDO
INDICADO RECIBI HOY SIGUENTE OFFULSIT ZWAARDER MATRONLY GETULOAND PERJURIO
SUCEDERA BEFORE MOLLIGO NAKLAND REPROCH BUT PENANZAQUE
ZUMBELIN HELP ZWAARDERTO INSUME SHROUD OTHERWISE MESMERIC MYSIARUM
STOP ZWAARDERS TANIPEZA MONKEYER  THAN HYDRIDAE STOP ZARPABA
TIMISTSHOY IN THIS SENSE TO JUSTICIA STOP VIERON MARUJA
GEWASCH PEDAMEN MICYLLUS RECUERDOS HUGO +
```

- Handwritten service note (left, page 2): `Indications de service (handwritten): 3. A [or S. A, uncertain reading]`
- Fused `<=10`-character telegraph-charge packing in the forwarded message:

| Raw token | Chars | Split components |
|---|---:|---|
| `GETULOAND` | 9 | `GETULO + AND` |
| `PENANZAQUE` | 10 | `PENANZA + QUE` |
| `ZWAARDERTO` | 10 | `ZWAARDER + TO` |
| `ZWAARDERS` | 9 | `ZWAARDER + 'S` |
| `TIMISTSHOY` | 10 | `TIMISTS + HOY` |

## 3. Strict Programmatic Decode vs. Editorial Context Note

**Strict programmatic decode** (only attested `VANGLO` and neighbor-verified mappings; zero fabricated words; `MESMERIC MYSIARUM` preserved as an unsplit 2-word span):

> [OFFULSIT: quite satisfactory] [ZWAARDER: Banco Central] [MATRONLY: so far] [GETULO: UNDECODED] and [PERJURIO: UNDECODED] sucedera before [MOLLIGO: UNDECODED] [NAKLAND: UNDECODED] [REPROCH: UNDECODED] but [PENANZA: think is quite necessary] que [ZUMBELIN: UNDECODED] help [ZWAARDER: Banco Central] to [INSUME: UNDECODED] [SHROUD: UNDECODED] otherwise [MESMERIC MYSIARUM: will have to go into liquidation]. [ZWAARDER: Banco Central]'s [TANIPEZA: situation] [MONKEYER: UNDECODED] than [HYDRIDAE: UNDECODED]. [ZARPABA: Elguero] [TIMISTS: UNDECODED] hoy in this sense to Justicia. [VIERON: Simon] [MARUJA: UNDECODED] [GEWASCH: UNDECODED] [PEDAMEN: UNDECODED] [MICYLLUS: UNDECODED]

**Framing Spanish text (plaintext):**
- Opening: `GRACIAS TELEGRAMA ESTA MANANA TELEGRAFIE SCHROEDER SENTIDO INDICADO RECIBI HOY SIGUENTE` (*sic*, *siguiente*; "Thank you [for your] telegram. This morning I telegraphed Schroeder in the sense indicated; I received today the following:")
- Closing: `RECUERDOS HUGO` ("Regards, Hugo")

**Editorial context note (NOT counted in strict coverage):**
- Thank you for your telegram. This morning I telegraphed Schroeder in the sense indicated; I received today the following: '[quite satisfactory] Banco Central so far [GETULO] and [PERJURIO] will happen before [MOLLIGO NAKLAND REPROCH] but think is quite necessary that [ZUMBELIN] help Banco Central to [INSUME SHROUD] otherwise will have to go into liquidation. Banco Central's situation [MONKEYER: likely comparative] than [HYDRIDAE]. Elguero [TIMISTS: editorial candidate 'telegraphed', cf. 28.21p1] today in this sense to Justicia. Simon [MARUJA GEWASCH PEDAMEN MICYLLUS].' Regards, Hugo.
- In particular, `TIMISTS` is left `UNDECODED` in the strict lexicon; comparing `CDLIV.2a.1910.28.21` p.1 ("Luis Elguero have telegraphed hoy justicia") and `28.6` (`TIMIDOUS` = "have received telegram from") strongly suggests a telegraph-verb stem, but no exact 1-to-1 gloss leaf is attested for `TIMISTS`.
- `MARUJA` resembles a Spanish proper name/nickname, but is conservatively kept `UNDECODED` because the `VANGLO` codebook routinely uses real Spanish words as cover codewords (e.g., `VIERON` = `Simon`).
- `PEDAMEN` recurs in `CDLIV.2a.1910.28.14` p.2 (sent the same morning, 20 June 1913, `11.5`).

## 4. Strict Lexicon Applied to #11445

| Codeword | Gloss | Status | Witness Source |
|---|---|---|---|
| `OFFULSIT` | quite satisfactory | `AMBIGUOUS_SPAN_VANGLO` | VANGLO lexicon (CDLIV.2a.1910.27.149 p.2) |
| `ZWAARDER` | Banco Central | `EXACT_NEIGHBOR` | CDLIV.2a.1910.28.9 p.2 + CDLIV.2a.1910.28.16 p.1 |
| `MATRONLY` | so far | `MULTI_WITNESS_VANGLO` | VANGLO lexicon (CDLIV.2a.1910.27.149 p.2, 2x) |
| `PENANZA` | think is quite necessary | `EXACT_VANGLO` | VANGLO lexicon (CDLIV.2a.1910.18.104_107 p.1) |
| `MESMERIC` | will have to go into liquidation [span: MESMERIC MYSIARUM] | `AMBIGUOUS_SPAN_NEIGHBOR` | CDLIV.2a.1910.28.9 p.2 + CDLIV.2a.1910.28.16 p.1 |
| `MYSIARUM` | will have to go into liquidation [span: MESMERIC MYSIARUM] | `AMBIGUOUS_SPAN_NEIGHBOR` | CDLIV.2a.1910.28.9 p.2 + CDLIV.2a.1910.28.16 p.1 |
| `TANIPEZA` | situation | `EXACT_NEIGHBOR` | CDLIV.2a.1910.28.9 p.2 + CDLIV.2a.1910.28.16 p.1 |
| `ZARPABA` | Elguero | `EXACT_NEIGHBOR` | CDLIV.2a.1910.28.11 p.2 + CDLIV.2a.1910.28.12 p.1 (2x) |
| `VIERON` | Simon | `EXACT_NEIGHBOR` | CDLIV.2a.1910.28.10 p.2 (interlinear pencil decode) |

## 5. Commercial Codebook Elimination

| Codebook Tested | Exact Hits (#11445) | Verdict | Key Evidence |
|---|---|---|---|
| Western Union Telegraphic Code (1900) | 9/24 | `ELIMINATED_AS_PHRASEBOOK` | KLASSE='Water level from surface is', TANZEN='1 1/8 x 9 3/4', VIGNAGE='RM/', OFFULSIT='Henderson Bridge Co. 1st sk fd g 6e 1931' (hits: gewasch, insume, matronly, mesmeric, molligo, mysiarum, offulsit, pedamen, vieron) |
| Westinghouse Code (1902) | 7/24 | `ELIMINATED_AS_PHRASEBOOK` | Shared Berne Official Vocabulary words only; commercial/industrial phrase mismatch (hits: maruja, matronly, micyllus, molligo, mysiarum, pedamen, shroud) |
| ABC Telegraphic Code 5th Ed. (1901) | 6/24 | `ELIMINATED_AS_PHRASEBOOK` | Missing 18/24 #11445 stems; Z* bank/person assignments absent (hits: maruja, matronly, offulsit, pedamen, penanza, perjurio) |
| Bedford McNeill Mining & General Code (1908) | 5/24 | `ELIMINATED_AS_PHRASEBOOK` | ZWAARDER/ZARPABA/TANIPEZA appear only inside blank Berne cipher-word tables (hits: micyllus, shroud, tanipeza, zarpaba, zwaarder) |
| Lieber's Standard Telegraphic Code | 0/24 | `ELIMINATED` | 0/24 exact hits on #11445 stems |
| Limantour/Docena VANGLO private codebook (1912-1913) | 3/24 | `CONFIRMED_MATCH` | Exact match on OFFULSIT, MATRONLY, PENANZA in #11445 plus 9 more overlaps across CDLIV.2a.1910.28 (ZWAARD, NADEGUDO, MELLACEIL, MELLACEIS, UNKISSED, PROMOVER, ZAROLHO, SYCHAEUS, GALBUIS) |

The phrase mismatches prove that this correspondence uses the **private Limantour/Docena `VANGLO` codebook (1912–1913)** built from Berne Official Vocabulary (1894) word stocks, with systematic proper-name/bank assignments in the `Z*` block (`ZWAARD` = Banco Nacional, `ZWAARDER` = Banco Central, `ZWAAIEN` = Banco de Londres, `ZARPABA` = Luis Elguero, `ZIMBELLO` = Lazard Brothers, `ZUCCATO` = Speyer & Co).

## 6. Prior Work & Attribution

- No prior solve or issue found for catalogue #11445 or CDLIV.2a.1910.28.13 in live Gate-1 check.
- Reuses 3 attested entries (OFFULSIT, MATRONLY, PENANZA) from previously reconstructed VANGLO 1912-1913 lexicon (open upstream issue #3110 covering #10756/#10758, 0 coverage of #11445/28.13; local TSV 102 entries); 0 contradictions.

## 7. Primary & Neighbor Witness Scans (SHA-256; NOT Redistributed)

Raw archive scans are strictly excluded from this repository and referenced solely by archival shelfmark and SHA-256 checksum.

### Primary Target Scans

| File | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `CDLIV.2a.1910.28.13.0001.jpg` | 1,361,666 | `c6a4055f0c816f1741e282c290594651e12ca0f65370bfc98d4ed037def2ed4e` | Envelope / address leaf (Paris 75, R. La Perouse, 20 June 1913 12:30) |
| `CDLIV.2a.1910.28.13.0002.jpg` | 1,462,752 | `90622a195f7fdfe157a635ccadc7bf407428d9391b22ac1f7743e3e758af6a88` | Telegram body leaf (LONDON 0120 57 20/6 11.4, BOURSE T 20 JUIN 13 PARIS) |

### Archival Neighbor Witness Scans

| File | Shelfmark | Bytes | SHA-256 | Role |
|---|---|---|---|---|
| `28.6.0002.jpg` | `CDLIV.2a.1910.28.6` | 938,462 | `e829618a6bd78dc4fa45a83e6f180b78c1984902c60d6a2e5f811db73ea971e7` | Coded telegram 23 June 1913 (ZIMBELLO, ZWAAIEN, TIMIDOUS, MEERTON, MELLACEI, TANZORT, NADEGUDO) |
| `28.6.0003.jpg` | `CDLIV.2a.1910.28.6` | 2,124,926 | `263d103c1f3c99d7148ecb240725e2e7faf07e2c89a2972676eb7898e1236eaa` | Handwritten English decode of 28.6 (Laz. Br. / Bco de Londres / Government / loan) |
| `28.9.0002.jpg` | `CDLIV.2a.1910.28.9` | 1,653,472 | `5f574f657ac91aaf6510ed7789446017149af2cbf5e169dde76667a0edb4572b` | Coded telegram 19 June 1913 (ZWAARD, ZWAARDER, TANIPEZA, MESMERIC, MYSIARUM, MELLACEI, TANZORT, NADEGUDO) |
| `28.10.0002.jpg` | `CDLIV.2a.1910.28.10` | 1,337,392 | `522a1ca07e564f2cc611b0715f5ea81b5abff3b18a9da9b5dcebcbdf812fad7d` | Coded telegram 24 June 1913 with interlinear pencil decodes (ZWAARD=B.N., VIERON=Simon, TANZEN=so that, TENIFUGO=subscribe to new bonds) |
| `28.11.0002.jpg` | `CDLIV.2a.1910.28.11` | 1,475,112 | `fd5a467e805531ccd5c2d548694d26874aae5a116d9371d0146a32c9224b528c` | Coded telegram 26 June 1913 (ZARPABA, ZARPARON, ZARPAIS, ZARPADA, TANZEN, TENIFUGO, KLASSE) |
| `28.12.0001.jpg` | `CDLIV.2a.1910.28.12` | 940,611 | `688eefcb90aa51b62b3b70f84295e2c718a0a8d0ecd0792a2c6b757d8f3523d5` | Handwritten English decode of 28.11 (ZARPABA=Elguero, SEEMSHOY=seems today) |
| `28.14.0002.jpg` | `CDLIV.2a.1910.28.14` | 1,490,151 | `c53c688127c7b0be7d33cf0972294b40afe1319404b3574c6e2c3512a77eda2e` | Second coded telegram 20 June 1913 11:05 (shares PEDAMEN with #11445) |
| `28.16.0001.jpg` | `CDLIV.2a.1910.28.16` | 1,839,604 | `1394625cb0b9cd14c0591ad9548ed14505daa2882d26cd6f1a3b43af7711d4ce` | Handwritten English decode p.1 of 28.9 (refer to tel 18th; Bco Central liquidation; situation) |
| `28.16.0002.jpg` | `CDLIV.2a.1910.28.16` | 1,615,333 | `7828ed8189f3b467b20aa40024ddca62abdcdbfbbcd17aea228f858841130e61` | Handwritten English decode p.2 of 28.9 (750,000 real values) |
| `28.21.0001.jpg` | `CDLIV.2a.1910.28.21` | 1,677,408 | `2a2847201b6f37ffc7c404d2511c5140b28a39e1c047310024cd82e65fb9e34e` | Schroeder telegram notes 21 June 1913 (context for Elguero telegraphing 'hoy justicia') |
| `28.22.0001.jpg` | `CDLIV.2a.1910.28.22` | 786,979 | `d3882a9acee4fab69cf3aecf9d8af67c8581d1936444fae1945a37834d7c7a34` | Sent telegram 21 June 1913 to Hugonior, Mexico (mentions Justitia and Zarpada) |
