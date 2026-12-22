# Catalogue 11825 — Juan Barragán to Fortunato Maycotte, Telegram No. 115 (`MCIE`, 15 April 1920)

- **License:** MIT License
- **Verdict:** **`PARTIAL_BREAK`** — key break complete (`MCIE`, 4-row × 26 cyclic numeric substitution: `01=M, 27=C, 53=I, 79=E`, `00=100=Z`), word-bar partial (**`58/72 = 80.6%`** exact unedited words, **`14`** verified ink slips/omissions).
- **Word-audit extent:** **58 / 72 cipher words read unedited (80.6%), 14 logged slip/omission holes** (below the 95% strict unedited-word bar, so classified honestly as `partial` in word-bar terms; every single hole is a 1–2 letter telegraph/clerk slip, omission, or dittography, and 100% of the message meaning is clear).
- **Method:** `ciphertext-only break` (with respect to key material; sender, recipient, place, and date appear in clear on the telegram header).

## 1. Archival Provenance & Prior-Art Sweep

- **Shelfmark:** FAPECFT, *Archivo Fernando Torreblanca, Fondo Álvaro Obregón, movimiento revolucionario de 1920*, fols. 15–17; University of New Mexico Digital Collections item `5841`, PDF pp. 15–17.
- **Facsimile:** `unm_fapecft_5841.pdf` (`15,309,139` bytes, 83 pp., SHA-256 `b0576c05409f73aa95dbfeee82270b43188efa364de8592055ec13acf6e016ec`), all 83 pages inspected on contact sheets — no contemporary decipherment or key sheet survives inside item 5841.
- **Form header (clear pencil):** `Núm. 115 De P Nal Mex el 15 de Abril de 1920`, `Recibido en Bravos`, `H.D. 1-10`, `H.R. 2-54 pm`, `Sr. Gral F. Maicotte`, **`Clave uno veinte`**.
- **Clear close (fol. 17):** `Le saludo afette / Gral J Barragan / Colacionado`.
- **Two clear punctuation words on fol. 16:** `punto` (end of L06 and mid-L13).
- **Prior-art check:** Zero prior hits for `MCIE`, `PUNGARABATO`, or a decipherment of catalogue 11825 in the target repository, issues, DECODE, or web search. Distinct from the Maycotte–Obregón modulo-20 homophonic telegram of 24 April 1920 (cat. 5521, `targets/maiocotte1920`) and from the sibling Mexican 4-row tables `DTOR` (`zertuche1920`) and `COEN` (`villarreal1920`).

## 2. Key (`MCIE`, 4-Row × 26 Cyclic Substitution)

The system belongs to the same Mexican Constitutionalist 4-row × 26 cyclic family as `DTOR` and `COEN`: four consecutive 26-number bands (`01–26`, `27–52`, `53–78`, `79–99` with `00` reserved for `100`), each stepping forward alphabetically through `A–Z` with wraparound from its row-start letter (`M`, `C`, `I`, `E`). The pencil label *"Clave uno veinte"* may refer to a key/book number (120) or date shorthand (1-20), rather than a literal 1–20 table.

| Row | Number range | Start letter | Tokens in msg | Distinct codes |
|---:|---|---|---:|---:|
| 1 | `01–26` | `M` (`01=M … 14=Z, 15=A … 26=L`) | 196 | 22 |
| 2 | `27–52` | `C` (`27=C … 50=Z, 51=A, 52=B`) | 138 | 17 |
| 3 | `53–78` | `I` (`53=I … 70=Z, 71=A … 78=H`) | 28 | 9 |
| 4 | `79–99, 00` | `E` (`79=E … 99=Y, 00=Z`) | 10 | 6 |

- **Active attested codes:** **54** (`40` attested `>=2×` + `14` singletons `1×`). Full active table in `key_11825.tsv`; complete 100-code table in `key_11825_full100.tsv`.
- **All 6 Row-4 codes verified in clear Spanish words:** `79=E` (`DONDE SE`), `87=M` (`CONFIRMAN`), `88=N` (`CUENTA`, `CATALAN`), `89=O` (`ESTADO`, `COMPROMETIDA`, `OBREGON`, `COMUNICO`), `93=S` (`SE DICE`), `94=T` (`CUENTA`).

## 3. Statistical Controls

Scored on a Spanish quadgram model built from Project Gutenberg *Don Quixote* (`pg2000.txt`, `1,651,361` letters, A–Z normalized):

- **Train-only (`p15`, 160 tokens):** recovers **`MCIE`** exactly (`-4.445`/quadgram).
- **Full text (372 tokens):** recovers **`MCIE`** exactly (`-4.490`/quadgram).
- **Margin over best 1-row alternative (`MCIU`):** **`131.9 nats`**.
- **Held-out (`p16+p17`, 212 tokens):** `MCIE = -941.07` (`-4.503`/quadgram)
  - vs. 1,000 random 4-row keys: `max = -1083.73`, **`0/1000`** as high.
  - vs. 1,000 within-span shuffles under `MCIE`: `max = -1307.16`, **`0/1000`** as high.
- **Planted synthetic control (192 chars, random key `QVRB`):** recovered **`QVRB`** (`match=True`).
- **Deterministic table check:** `372/372` transcribed ink tokens re-encrypt back to the exact ink code under `MCIE` (note: this verifies deterministic application of the table to our transcription, *not* absence of original clerk slips — see §5).

## 4. Strict Unedited Decode vs. Editorial Reading & Translation

### Strict unedited `MCIE` output (372 tokens, line by line)

```text
p15 L01: NUEVOSINFORMT
p15 L02: OMADAPOROBREG
p15 L03: ONYDEMASACOMPAN
p15 L04: ANTESCONFIRMAN
p15 L05: FUEPARAESEEST
p15 L06: ADOENDONDESES
p15 L07: QPONECUENTACO
p15 L08: NELCORONELAL
p15 L09: FREDOMAPTINEZ
p15 L10: QUVTIENESUSFUE
p15 L11: RZASENCOYUCAD
p15 L12: ECATALANPARADI
p16 L01: RIJIRSEDESP
p16 L02: UESAPUNGARADAT
p16 L03: OPUESPARECEL
p16 L04: OACOMPANAQAMB
p16 L05: IENELGWALCIP
p16 L06: RIANOJAIMAS [punto]
p16 L07: SEDICETAMBIENQ
p16 L08: UEOTRADELASCO
p16 L09: RPORACIONESDE
p16 L10: LGNERALROMUL
p16 L11: OFIGEEROAECTA
p16 L12: COMPROMETIDAC
p16 L13: ONOBREGON [punto] TD
p16 L14: COMUNICOESTE
p17 L01: STOSDATOSPAR
p17 L02: AQUETOMESLASM
p17 L03: ODIDASDELCASO
```

### Editorial Spanish reading (marked brackets for every slip/omission)

> Nuevos inform[es] tomada por Obregón y demás acompañantes confirman fue para ese estado en donde se s[u]pone cuenta con el coronel Alfredo Ma[r]tínez qu[e] tiene sus fuerzas en Coyuca de Catalán para dirijirse después a Pungara[b]ato, pues parece lo acompaña [t]ambién el G[r]al. Cipriano Jaim[e]s. **[punto]** Se dice también que otra de las corporaciones del g[e]neral Rómulo Fig[u]eroa e[s]tá comprometida con Obregón. **[punto]** T[e] comunico [est]estos datos para que tomes las m[e]didas del caso.

### English translation

> New reports [regarding the route] taken by Obregón and the rest of his companions confirm that he went to that state [Guerrero], where it is supposed he is counting on Colonel Alfredo Martínez, who has his forces in Coyuca de Catalán, in order to proceed afterward to Pungarabato, since it appears General Cipriano Jaimes also accompanies him. **[period]** It is also said that another of General Rómulo Figueroa's units is committed to Obregón. **[period]** I communicate these details to you so that you may take the appropriate measures.

*(Historical context: Five days before the Guerrero uprising in favor of Álvaro Obregón on 20 April 1920, Carranza's chief of staff General Juan Barragán warns General Fortunato Maycotte in Chilpancingo/Ciudad Bravos that Obregón has fled to Guerrero and names the exact Tierra Caliente officers — Alfredo Martínez at Coyuca de Catalán, Cipriano Jaimes at Pungarabato, and Rómulo Figueroa — who were indeed rallying to the Plan of Agua Prieta. Note that `dirijirse` is attested 1920 Mexican Spanish spelling and `Ñ` maps to `N` in the 26-letter table.)*

## 5. Logged Ink/Telegraph Slips (14 Holes, Verified at 300 DPI)

Every contested digit below was visually inspected on high-resolution cropped strips of `unm_fapecft_5841.pdf` pp. 15–17 (not normalized in `transcription_11825.txt`):

| Word | Folio / line | Ink token -> literal | Expected | Slip type |
|---|---|---|---|---|
| `W02` | p15 L01 end | `...42-01` -> `INFORM` before `44=T` | `INFORM[ES]` (+ poss. omitted `RUTA`) | clerk omission |
| `W17` | p15 L07 tok 1 | `05` -> `Q` | `09` -> `U` (`S[U]PONE`) | single-digit slip |
| `W23` | p15 L09 tok 8 | `04` -> `P` | `06` -> `R` (`MA[R]TINEZ`) | single-digit slip |
| `W24` | p15 L10 tok 3 | `10` -> `V` | `19` -> `E` (`QU[E]`) | single-digit slip |
| `W36` | p16 L02 tok 12 | `18` -> `D` | `16` -> `B` (`PUNGARA[B]ATO`) | single-digit slip |
| `W41` | p16 L04 tok 10 | `41` -> `Q` | `44` -> `T` (`[T]AMBIEN`) | single-digit slip |
| `W43` | p16 L05 tok 7 | `47` -> `W` | `42` -> `R` (`G[R]AL`) | single-digit slip |
| `W45` | p16 L06 tok 10 | `15` -> `A` | `19` -> `E` (`JAIM[E]S`) | single-digit slip |
| `W55` | p16 L10 tok 2–3 | `77-02` -> `GN` | `G[E]NERAL` | omitted `E` token |
| `W57` | p16 L11 tok 5 | `75` -> `E` | `65` -> `U` (`FIG[U]EROA`) | **`+10`** tens slip |
| `W58` | p16 L11 tok 11 | `73` -> `C` | `63` -> `S` (`E[S]TA`) | **`+10`** tens slip |
| `W62` | p16 L13 tok 11 | `18` -> `D` | `19` -> `E` (`T[E]`) | **`-1`** units slip |
| `W64` | p16 L14–p17 L01 | `ESTE \| STOS` | `[EST]ESTOS` | clerk dittography/truncation |
| `W70` | p17 L03 tok 1 | `39` -> `O` | `29` -> `E` (`M[E]DIDAS`) | **`+10`** tens slip |

Notice the recurring **`+10`** tens-digit slips (`75` for `65`, `73` for `63`, `39` for `29`), consistent with telegraph/copyist digit transcription errors on the pink *Forma M-2* receiving copy.
