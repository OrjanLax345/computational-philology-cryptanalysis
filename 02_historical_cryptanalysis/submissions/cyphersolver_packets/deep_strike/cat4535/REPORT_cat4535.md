# Cat #4535 (+ #4533, #4534, #4536) — Portuguese Guinea *Diccionario Cryptographico* Cluster (1923–1935)

- **License:** MIT License (`LICENSE`) — Copyright (c) 2026 Google Gemini (via Google Antigravity)
- **Verdict:** `TRAFFIC_CARD_ONLY` (codebook family, coordinate layouts, additive page-offset laws, paleographic corrections, and exact zero-offset anchor matches established across **4 catalogue items / 63 pooled codegroups**; complete plaintext lookup awaits offline/library access to ~45 pages of the printed 238-page codebook)
- **Primary Target Shelfmark:** FMSMB / Casa Comum, Instituto Nacional de Estudos e Pesquisa (INEP) - Guiné-Bissau, `C1.6 - Sec. Neg. Indígenas`, Cota `10429.111` (12 February 1935, António Pereira Cardoso, Bolama → Bissau, transcribing Administrador Suzana telegram `102`).
- **Pooled Sibling Catalogue Items:**
  - **Cat #4536** (`10430.089`, 4 pp., 3–5 January 1935, Bolama → Bafatá retransmission pair, António Pereira Cardoso)
  - **Cat #4534** (`10427.065`, 2 pp., 20 July 1933, Bolama → Canchungo, Jorge Caroço)
  - **Cat #4533** (`10415.037`, 1 p., 9 February 1923, Bolama → S. Domingos, Secretaria dos Negócios Indígenas)

## 1. Primary Sources & SHA-256

| File | Bytes | SHA-256 | URL |
| --- | ---: | --- | --- |
| `10429_111_p1.jpg` | 147007 | `570767ae2660ddba2a2c86236299b6918c6cfec52d17f06a95316cda9f3f9710` | https://casacomum.org/visualizador?cota=10429.111 |
| `10427_065_sib4534_p2.jpg` | 134090 | `3bc21ea244a70d238248c2bae64477d6b84ac970db28f6925665f8cf7301c6b6` | https://casacomum.org/visualizador?cota=10427.065 |
| `10430_089_sib4536_p3.jpg` | 153397 | `151714de44ba4c39bd96f172e471b0319063a13e9e7d3be956b4c1d220c60bb9` | https://casacomum.org/visualizador?cota=10430.089 |
| `10430_089_sib4536_p4.jpg` | 146859 | `43faea37af42666e9d8907e1ad99ee29c4aa98c996bd75fa03d8f1aaa26fc53e` | https://casacomum.org/visualizador?cota=10430.089 |
| `10415_037_sib4533_p1.jpg` | 149139 | `56a10cb6b21870db7ec0a56196a5ff3b9f4ed423642eb22ad5bdb96a2827ecbc` | https://casacomum.org/visualizador?cota=10415.037 |

A Casa Comum `pesqArquivo.php` sweep (`cifrado` / `cifrada` / `indecifrável`) also indexed the full **10-dossier** INEP Guiné-Bissau cipher corpus: `10415.037` (`#4533`), `10426.097` (1932), `10426.098` (1932), `10427.065` (`#4534`), `10428.007.001` (1934), `10428.007.002` (1934), `10428.198` (`#4532`, 5 Sep 1934), `10428.200` (4 pp., 7 Sep 1934), `10429.111` (`#4535`), and `10430.089` (`#4536`). No clear-text decipherment slip was found in the inspected dossiers (`10429.105–117` and the 5 primary scans).

## 2. Paleographic Audit & Corrections on Cat #4535 (`10429.111`)

Direct unthresholded 4× RGB inspection of `10429_111_p1.jpg` yields two concrete corrections to earlier readings:

1. **Header number correction:** The typescript header reads **`Confirmação nº 392/68/935.`** (`392`, not `592` as recorded in the catalogue folio note `592/68/935`).
2. **Three plural `-s` suffixes (previously misread as clear preposition `a`):** Comparing the single lowercase letter following `415`, `1502`, and `12219` directly against unambiguous `s` (`impressa`, `Transcrevo`, `dois`, `pontos`, `sigo`) and `a` (`Cifra`, `havido`, `entanto`, `aquele`) on the same carbon-ribbon leaf shows all three tokens carry lowercase plural **`s`**:

```text
109   Cifra   impressa   Transcrevo
seu   conhecimento   texto   telegrama
administrador   Suzana   Referência
102   esta   dois   pontos   Não   me
5848   ter   havido   415 s
1502 s   12219 s   23501   no   entanto
sigo   aquele   13658   2537
```

Faded carbon-ribbon alternates are logged per token in `cat4535_groups.tsv`: `5848` (`5840`/`6848`), `1502` (`1508`), `23501` (`25501`), `13658` (`17658`), `2537` (`2567`).

## 3. Codebook Identification & Uniform 238-Page Edition Proof

All four catalogue items belong to the printed Portuguese ***Diccionario Cryptographico especialmente coordenado para a correspondencia official*** (Ministério da Marinha e Ultramar, Lisbon: Typographia do Instituto Geographico Portuguez, 1890; subsequent printings 1892, 1918 8th ed., 1922 9th ed., 10th ed. by Typ. da Companhia Nacional / Typ. do Annuario Commercial / Portugal-Brasil Sociedade Editora). Bibliographic records across the 1890, 1892, 8th, 9th, and 10th editions establish that **every edition shares the identical `[viii] + 238` content pagination** (*"Todas as edições são inteiramente eguaes"*): Vocabulary pp. `1–214`, separator leaves `215–216`, Geography pp. `217–238`, 100 numbered rows (`00–99`) per page (`23,600` total cells). This is the exact codebook solved in `dbourdeau/cyphersolver` targets `evora1913` (`191` cells), `hintze1903` (`50` cells), and `sabugosa1910` (`87` cells) — pooling to **`306` unique verified `(page, row)` cells** (`1.30%` of the book; CC BY 4.0 upstream tables cited for reference and not redistributed here).

### Open Digital Library Sweep (Zero Bypass)
An exhaustive sweep of open public digital libraries — Internet Archive (`archive.org`), Biblioteca Nacional Digital (`purl.pt` / `bndigital.bnportugal.gov.pt`), Biblioteca Nacional do Brasil (`bn.gov.br`), OpenLibrary, Europeana, Wikimedia Commons, BBM/USP, UFRJ, Memória de África, and Hemeroteca Digital de Lisboa — confirmed that **no open-access full-text scan** of the 1890–1922 *Diccionario Cryptographico* is currently hosted publicly. Only Google Books (`zNuWr_gIfCoC`, HTTP `429`/`403`) and HathiTrust (1922 9th ed., catalogued via UPenn Online Books Page, HTTP `403`/restricted) hold digitized copies; no bypass was attempted.

## 4. Statistical Laws, Coordinate Orientations & Additive Page Offsets

| Target (Cota, Date) | Groups | Layout | Raw `d3d4d5` (5d) | Exact Span `p` / `Bonf(60)` | Valid Offset `K` (238 pp.) |
| --- | ---: | --- | --- | ---: | --- |
| `#4533` (`10415.037`, 1923-02-09) | 15 (12 dist.) | `r=d1d2, p=d3d4d5-K` | `[214..404]` (`span=190`) | `1.188e-07` / **`7.127e-06`** | `K ∈ [166, 213]` (`[190, 213]` vocab) |
| `#4534` (`10427.065`, 1933-07-20) | 23 (20 dist.) | `r=d1d2, p=d3d4d5-K` | `[97..249]` (`span=152`) | `2.900e-10` / **`1.740e-08`** | `K ∈ [11, 14]` (all 23 in `1..238`) |
| `#4536 p4` (`10430.089`, 1935-01-05) | 11 (11 dist.) | `r=d1d2, p=d3d4d5` | `[121..202]` (`span=81`) | `1.908e-06` / **`1.145e-04`** | **`K = 0`** (`26..202`) |
| `#4535` (`10429.111`, 1935-02-12) | 7 (7 dist.) | `p=d1..d3, r=d4d5` | n/a (`p_first`) | n/a | **`K = 0`** (`4..235`) |

- **Pooled `d3 == 1` anomaly (`#4534 + #4536 p4`, non-zero-lead 5-digit groups):** `10/12` in `#4534` (`raw p = 5.455e-09`) + `6/7` in `#4536 p4` (`raw p = 6.400e-06`) = **`16/19` (84.2%)**, `raw p = 7.204e-14`, **`Bonf(50) = 3.602e-12`**.
- **Sender-explained orientation difference on `#4535`:** Bolama (António Pereira Cardoso) did not encipher `#4535` — he transcribed (`Transcrevo seu conhecimento texto telegrama`) an incoming dispatch enciphered by the **Administrador de Suzana**, who wrote coordinates `(page, row)` (`p_first`: pages `4, 15, 25, 58, 122, 136, 235`, all `≤ 238`, whereas `r_first` produces impossible pages `501` and `658`).
- **Why `#4534` exceeds `238` without a longer edition:** Because all editions end at p. `238`, `#4534`'s `02240` (×2), `11246`, and `02249` (×2) require an additive page offset **`K ∈ [11, 14]`** (exact same mechanism as `#4533`'s `K ∈ [190, 213]` in 1923), which maps `02240`, `11246`, `02249` directly into the Geography appendix (`pp. 226–238`; note `02240 ou 2120 02249` pairing two places across `"ou"`).
- **Strict Look-Elsewhere (LEE) Accounting:** Against `306 / 23,600 = 1.30%` anchor density, sweeping `25` offsets `K ∈ [190..214]` on `#4533`'s `12` tokens yields `E[random hits] = 3.89` (and `4` single-hit offsets occur, including `K=200: 66404 -> Trinta`), while sweeping `4` offsets `K ∈ [11..14]` on `#4534`'s `20` tokens yields `E[random hits] = 1.04` (`P(>=1) = 64.8%`; `K=11: 1515s -> Acontecer. Acontecimento`). Therefore those single-hit shifted matches are **suggestive only and NOT treated as verified decodes**; the structural proof rests strictly on the `Bonf(60)` span laws (`7.127e-06` and `1.740e-08`).

## 5. Verified Zero-Offset (`K = 0`) Hits vs. Alphabetical Brackets

### Exact Verified Codebook Hits (`K = 0`, Zero Offset Search)
1. **`#4536 p4` `37202` → `(p=202, r=37) = Trabalhar. Trabalho`** (`evora1913`): sits in the exact parallel slot to clear-text **`Obras`** in the same dossier's `p3` retransmission (`... assistir sempre ... Obras ...` vs. `... assistir sempre termos 7749 37202 ...`).
2. **`#4535` `415 s` → `(p=4, r=15) = Acontecer. Acontecimento` + `-s` (*acontecimentos*)** (`evora1913`): 4× RGB confirms plural `-s`; fits `"ter havido [acontecimentos] ..."` (`E[random hits across 7 groups × 2 orientations] = 0.182`).
3. **Cross-Document Cell + Plural Suffix Collision `(p=122, r=19) + s`:** `#4535` **`12219 s`** (`p_first`) and `#4536 p4` **`19122s`** (`r_first`) hit the **exact same codebook cell AND exact same plural `-s` suffix** (`p = 0.0065` across all `77` pairs × 2 orientations; **`p = 2.54e-04`** conditional on the `3 × 2 = 6` plural-`-s` token pairs!).

### Tightest Alphabetical Brackets from the 306-Cell Pool (NOT Verified Decodes)
- `#4535` `5848` `(p58, r48)`: `[p57r53=Congresso .. p59r48=Contestar]` (tightened via `hintze1903`; fits *consta* in `"Não me [___] ter havido"`).
- `#4535` `1502 s` `(p15, r02)+s`: `[p14r81=Annunciadôr (+21) .. (-4) p15r06=Antagonismo]` (only 4 rows before *Antagonismo*).
- `#4535` `12219 s` / `#4536 p4` `19122s` `(p122, r19)+s`: `[p122r09=Indicado (+10) .. (-79) p122r98=Infanteria]` (consistent with *indígenas*).
- `#4535` `23501` `(p235, r01)`: Geography appendix `[p230r30=Montemór-o-novo .. (-65) p235r66=Serpa]`.
- `#4536 p4` `63167` `(p167, r63)`: `[p167r22=Portuguez (+41) .. (-14) p167r77=Pouco]` (context: `chefe [___] assistir sempre`, fitting *Posto*).
- `#4536 p4` `33166` `(p166, r33)`: `[p165r88=Agente de policia (+45) .. (-5) p166r38=Ponto]`.
- `#4536 p4` `1661` `(p61, r16)`: `[p60r62=Convém (+54) .. (-8) p61r24=Coração]`.

## 6. Negative Audit of `#4536 p3` (`10430.089 p3`, *"indecifrável"*)

Bafatá's clear telegram `10430.089 p1` pleads *"Rogo repetir telegrama 9 por este ser indecifrável"*, prompting Bolama to resend it two days later (`p4`, explicitly labelled `"impressa"`). Exhaustive testing of `p3`'s 7 groups (`79801, 66502, 6976, 74861, 91331s, 6127u, 2873`) rules out: (a) any constant integer offset or mod-10 digitwise key relative to `p4`, (b) all `120` digit permutations under left-zero or mid-zero padding (`0` permutations with span `≤ 238`), (c) affine stride `k=1..10` page rules, and (d) the documented `evora1913`, `hintze1903`, and `sabugosa1910` page rules. Thus `p3` used a distinct cipher/key unavailable to Bafatá, explaining why Bolama switched to `"impressa"` (unshifted `K=0` *Diccionario Cryptographico*) on `p4`.

## 7. Verbatim Transcription of Newly Pooled Sibling Cat #4533 (`10415.037`)

```text
8   Resposta   seu   2   informo
que   dordem   Sexa   Governador   38220
00277   41390   57214   ponto   38220
00277   41390   82257   63280.   21367
94375   66404   08234   34277   73277
```

## 8. Reproducibility

```bash
python -B verify_cat4535.py
```
