# Catalogue #11732 — Full Decipherment Report

- **Target:** Catalogue `#11732` — Lourenço Marques telegraph service to its Lisbon office, coded telegram cable no. 97 of 18 January 1917
- **Archival source:** Museu da Presidência da República (Lisbon), *Arquivo António José de Almeida*, `PT/MPR/AAJA/CX235/0110` (record [169057](https://www.arquivo.museu.presidencia.pt/viewer?id=169057&recordType=Description)); duplicate copies `PT/MPR/AAJA/CX235/0112` (record [169059](https://www.arquivo.museu.presidencia.pt/viewer?id=169059&recordType=Description), 2 scans: original + carbon) and `PT/MPR/AAJA/CX235/0113` (record [169060](https://www.arquivo.museu.presidencia.pt/viewer?id=169060&recordType=Description), carbon copy of `169057`)
- **Sender / Recipient:** Telégrafos de Lourenço Marques (Mozambique) → Repartição dos Telégrafos do Ultramar (Ministério das Colónias, Lisbon)
- **Date / Cable No.:** Cable no. `97`, sent Thursday, **18 January 1917** at `16h 35m`; received Lisbon Friday, **19 January 1917**; `Palavras 39`
- **Publication status:** Both plaintext and key unpublished (no decipherment is written on any of the four archival scans, and no prior edition or solution exists)
- **Method:** Ciphertext-only with respect to key material (no key sheet, glossed control, or companion decode exists for this offset; the `+19` rule was recovered from the 1890 printed dictionary structure and clear-text contextual anchors, then visually verified against all 4 archival scans and all 18 printed dictionary entries)
- **Verdict:** **Complete decipherment — `18/18` code groups (`100.0%` strict as-sent count), `34/34` body tokens (`100.0%`), `0` slips, `0` holes.**
- **Attestation split:** `18` active entries = `0` attested `>= 2×` + `18` singletons (`1×`); `0` zero-occurrence entries.
- **Attribution:** Google Gemini (via Google Antigravity) — Scoped MIT License.

---

## 1. Codebook, Prior Art, and Key Rule

### Codebook
*Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon: Typographia do Instituto Geral de Agricultura, 1890), New York Public Library copy on [Google Books (`zNuWr_gIfCoC`)](https://books.google.com/books?id=zNuWr_gIfCoC) (263 PDF pages; SHA-256 `d2837e9cd7ef9bcb2307428b08948e1232188b65006ff3778cc2f7ff5bb9df57`). Each page has 100 numbered rows (`00`–`99`), with Part 1 word vocabulary on printed pp. `1`–`214` (PDF pp. `18`–`231`, i.e., `PDF_page = printed_page + 17`) and Part 2 *Vocabulario Geographico* on printed pp. `217`–`238`. The printed page header (`Pag. ____`) is left blank so each user or office can assign its own page numbering.

### Prior Art in `dbourdeau/cyphersolver`
The 1890 *Diccionario Cryptographico* was first identified on the ledger by `joaocpst-code` (`#3314` `hintze1903`, `#3315` `sabugosa1910`, `#3318` `evora1913`), and subsequently used to solve five MPR *Arquivo António José de Almeida* series by Jacob Houtrouw (`#3695` `interior1911`, `#3696` `guine1917`, `#3697` `fazenda1917`, `#3698` `palma1916` after `#3673`, `#3704` `rocha1916`) and four Casa Comum targets (`#3722` `suzana1935`/`bafata1935`, `#3741` `bafata1934`, `#3758` `costa1921`).

| Target / Issue | Catalogue | Archive & Service | 1890 Dictionary Page Rule (Part 1 Words) |
|---|---|---|---|
| `fazenda1917` (#3697) | `#12001` | MPR — Colonial Treasury (1916–17) | `printed_page = (code // 100) - 44`, `row = code % 100` |
| `palma1916` (#3698) | `#11735–11744` | MPR — Palma Expedition (1916–17) | `printed_page = (code // 100) - 80`, `row = code % 100` |
| `rocha1916` (#3704) | `#11702` | MPR — Prime Minister's Cabinet (1916) | `printed_page = (code // 100) - 80`, `row = code % 100` |
| `guine1917` (#3696) | `#12000` | MPR — Portuguese Guinea (1917) | Line-first + affine step-2 page numbering |
| `interior1911` (#3695) | `#11999` | MPR — Interior Ministry (1911) | Digit permutation + piecewise page shift |
| **This report** | **`#11732`** | **MPR — Mozambique Telegraph Service (Jan 1917)** | **`printed_page = (code // 100) - 19`, `row = code % 100`** |

### Key Rule (`+19` Offset)
Every 4- or 5-digit code group (`6` four-digit groups and `12` five-digit groups; `84` cipher digits total) decomposes without transposition, row reversal, or wraparound:
- `cipher_page = code // 100` (observed range: `30`–`210`)
- `row = code % 100` (observed range: `01`–`97`)
- `printed_page = cipher_page - 19` (observed range: `11`–`191`, strictly inside Part 1 pp. `1`–`214`)
- `pdf_page_1idx = printed_page + 17` (observed range: `28`–`208`)
- Exact forward re-encryption inverse: `code = (printed_page + 19) * 100 + row` (`18/18` exact, `0` slips).

---

## 2. Archival Witnesses & Paleographic Verification

All four full-resolution MPR scans were visually inspected directly:
- **Copy A (`169057` original + `169060` carbon copy; `PT/MPR/AAJA/CX235/0110` & `0113`):** Lisbon telegraph office form (`Modelo n.º 72`), stamped `EST. DOS TEL. DE LISBOA * 19 JAN. 17 * 1ª SECÇÃO`, `Indicações eventuais: A`, `Para L`, `de L. Marques`, `em 19`, `Expedido às 7.50 21`. Inline preamble: `Telegrafos L. Marques a Telegrafos Repartição Ultramar Lisboa -`, followed by all 34 body tokens (no trailing signature because sender/recipient are stated in the preamble). Both scans share the same top-center paper tear and clerk hand; `169060` is the fainter carbon copy.
- **Copy B (`169059` p1 original + p2 carbon copy; `PT/MPR/AAJA/CX235/0112`):** Independent, neater clerk hand on `Modelo n.º 72`, stamped `19 JAN 17 * 1ª SECÇÃO`, `Indicações eventuais: S`, `de L Marques`, `N.º 97`, `Palavras 39`, `em 18 às 16 h 35 m`. Address line: `Repartição Ultramar Lisbon`, followed by all 34 body tokens and trailing `= Telegrafos`.
- **Inter-copy digit agreement:** All `84/84` digits across all `18/18` code groups match identically between the two independent clerk hands (`0` discrepancies). Minor clear-text orthography differences (`Lisboa` vs. `Lisbon`, faint mark on `importância` in `169057` vs. `importancia` in `169059`) do not affect any code group or reading.

### Verbatim Body Transcription (34 Tokens: 18 Code Groups + 16 Clear Words)

```text
7936  3097  3419  5518  antes  19219  organisação  visto
14360  como  19289  12978  não  fazerem  parte  4142
privativa  10439  provincia  ponto  responda  urgente
pois  17513  é  19217  20791  ponto  importancia  10792
6341  21028  11101  21025
```

### `Palavras 39` Word-Count Audit (`169059`)
- Address (`Repartição Ultramar Lisbon`): **3** words
- Body (`18` code groups + `16` clear words): **34** words
- Signature (`Telegrafos`): **1** word
- Service indication (`S` in *Indicações eventuais* / `=` separator): **1** word
- **Total: `3 + 34 + 1 + 1 = 39` words**, matching `Palavras 39` written on record `169059`.

---

## 3. Visually Verified Decode Table (`18/18` Exact)

Every single code group was visually verified at 3× zoom against the NYPL scan of the 1890 *Diccionario Cryptographico*, and every one of the 15 distinct printed page footers (`11, 15, 22, 36, 44, 60, 85, 88, 92, 110, 124, 156, 173, 188, 191`) was anchored directly to confirm `PDF_page = printed_page + 17` with zero page drift.

| ID | Group | Book p.row | PDF p. | Exact 1890 Printed Entry | Contextual Gloss | Occ. | Cross-Target Repo Confirmation |
|---|---|---:|---:|---|---|---:|---|
| G01 | `7936` | `60.36` | 77 | `Conveniente.` | conveniente | 1 | — |
| G02 | `3097` | `11.97` | 28 | `Amadeu.` | Amadeu | 1 | — |
| G03 | `3419` | `15.19` | 32 | `Antecipar. Antecipação.` | antecipar | 1 | — |
| G04 | `5518` | `36.18` | 53 | `Caixa.` | Caixa | 1 | — |
| G05 | `19219` | `173.19` | 190 | `Publicar. Publicação.` | publicação | 1 | — |
| G06 | `14360` | `124.60` | 141 | `Inspector.` | Inspector | 1 | — |
| G07 | `19289` | `173.89` | 190 | `Quadro.` | Quadro | 1 | `bafata1934` (`98382` → `173.89` `Quadro`) |
| G08 | `12978` | `110.78` | 127 | `Geral.` | Geral | 1 | — |
| G09 | `4142` | `22.42` | 39 | `Associar se. Associação.` | Associação | 1 | — |
| G10 | `10439` | `85.39` | 102 | `Empregado.` | empregados | 1 | — |
| G11 | `17513` | `156.13` | 173 | `Organisação.` | organisação | 1 | — |
| G12 | `19217` | `173.17` | 190 | `Publicado.` | publicada | 1 | `rocha1916` (`25317` → `173.17` `Publicado`) |
| G13 | `20791` | `188.91` | 205 | `Segunda-feira.` | segunda-feira | 1 | — |
| G14 | `10792` | `88.92` | 105 | `Entrar.` | entrar | 1 | — |
| G15 | `6341` | `44.41` | 61 | `Cento.` | cento | 1 | — |
| G16 | `21028` | `191.28` | 208 | `Setenta e sete.` | setenta e sete | 1 | — |
| G17 | `11101` | `92.01` | 109 | `Escudo.` | escudos | 1 | `guine1917` (`012935` → `92.01` `Escudo`) |
| G18 | `21025` | `191.25` | 208 | `Setenta e quatro.` | setenta e quatro | 1 | — |

---

## 4. Raw Headword Output, Portuguese Reading, and English Translation

### Raw Unedited 1890 Book Headword Output
```text
[Conveniente.] [Amadeu.] [Antecipar. Antecipação.] [Caixa.] antes
[Publicar. Publicação.] organisação visto [Inspector.] como [Quadro.]
[Geral.] não fazerem parte [Associar se. Associação.] privativa
[Empregado.] provincia ponto responda urgente pois [Organisação.] é
[Publicado.] [Segunda-feira.] ponto importancia [Entrar.] [Cento.]
[Setenta e sete.] [Escudo.] [Setenta e quatro.]
```

### Portuguese Reading
*(Decoded groups in italics; supplied telegraphic prepositions/articles in brackets. Masculine singular headwords standing for plural/feminine forms—`Empregado.`, `Publicado.`, `Escudo.`—follow the explicit rule in the 1890 preface, p. [IV] / PDF p. 17.)*

> *Conveniente* *Amadeu* *antecipar* [à] *Caixa* antes [da] *publicação* [da] organisação, visto [o] *Inspector* como [o] *Quadro* *Geral* não fazerem parte [da] *Associação* privativa [dos] *empregados* [da] província. Responda urgente pois [a] *organisação* é *publicada* *segunda-feira*. Importância [a] *entrar*: *cento* [e] *setenta e sete* *escudos* [e] *setenta e quatro* [centavos]. = Telégrafos.

### English Translation

> Advisable [for] Amadeu to pay in advance [to the] Fund (*Caixa*) before publication of the organisation [decree], since the Inspector as well as the General Staff (*Quadro Geral*) do not belong to the private Association of the employees of the province. Reply urgently, for the organisation is published on Monday [22 January 1917]. Amount to be paid in: 177 escudos and 74 [centavos] (177$74). — Telegraphs.

---

## 5. Independent Structural Proofs & 10,000-Trial Null Control

1. **Cross-target repository agreement (`3/3`):** Three of the 18 `(printed_page, row)` coordinates are already attested under completely different page rules in `dbourdeau/cyphersolver` (`bafata1934`, `rocha1916`, `guine1917`), and all three agree identically (`Quadro`, `Publicado`, `Escudo`).
2. **Clear/code echo:** `organisação` appears in clear at token 7 (`antes 19219 organisação`) and in code at token 24 (`17513` → `Organisação.` in `pois 17513 é 19217 20791`).
3. **Same-page cognate pair:** `19219` (`p. 173.19`, `Publicar. Publicação.`) and `19217` (`p. 173.17`, `Publicado.`) sit two rows apart on p. 173 and fill exact noun/participle slots (`antes [publicação] organisação` and `pois [organisação] é [publicada]`).
4. **Same-page numeric spacing lock:** `21028` (`p. 191.28`, `Setenta e sete.`) and `21025` (`p. 191.25`, `Setenta e quatro.`) sit exactly `28 - 25 = 3` rows apart (`77 - 74 = 3`) around `11101` (`Escudo.`) and after `6341` (`Cento.`), yielding `177$74`.
5. **Grammatical gender lock:** `4142` (`Associar se. Associação.`, feminine) directly precedes the clear feminine adjective `privativa`.
6. **Calendar alignment:** `18 January 1917` was a **Thursday** (received Lisbon Friday, `19 January 1917`); *segunda-feira* (`20791`) refers to **Monday, 22 January 1917**.
7. **Null-control benchmark (reproduced by `verify_cat11732.py`):** Testing six objective Part-1 dictionary semantic locks (`G11` in `Organis*` [8 slots], `G13` in weekdays [11 slots], `G15/G16/G18` in cardinal numerals [123 slots], `G17` in currency units [14 slots]):
   - True offset `(kp=19, kr=0)`: **`6/6` locks**.
   - All `33` other non-wrapping Part-1 offsets `k ∈ [-4, 29] \ {19}` (`kr=0`): max **`1/6`**, **`0/33`** match `6/6`.
   - All `213` other cyclic Part-1 page offsets `k ∈ [0, 213] \ {19}` (`kr=0`): max **`2/6`**, **`0/213`** match `6/6`.
   - Exhaustive scan of all `21,399` other `(kp, kr) ≠ (19, 0)` pairs `(mod 214, mod 100)`: max **`4/6`**, **`0/21,399`** match `6/6` (exact exhaustive `p = 1/21,400 = 4.67 × 10⁻⁵`).
   - `10,000`-trial seeded Monte Carlo random-offset null control (`seed = 11732`, `(kp, kr) ≠ (19, 0)`): histogram `{0: 9868, 1: 91, 2: 39, 3: 2}`, max **`3/6`**, **`0/10,000`** match `6/6` (empirical `p < 10⁻⁴`).

---

## 6. Primary Source SHA-256 Checksums

| File | Archival / Publication Reference | Bytes | SHA-256 |
|---|---|---:|---|
| `169057_p1_f577914.jpg` | `PT/MPR/AAJA/CX235/0110` (record `169057`) | 614,020 | `3c80500bf41490fab3eb80316ffe19fe706402c9f0379c40f879c21a49623ad7` |
| `169059_p1_f577853.jpg` | `PT/MPR/AAJA/CX235/0112` (record `169059`, p. 1) | 621,422 | `43ad7b7e9fb97f3798106c985bd84fd5c0f4100a4103a2e1a775e3a217c82999` |
| `169059_p2_f577852.jpg` | `PT/MPR/AAJA/CX235/0112` (record `169059`, p. 2) | 666,531 | `01094308166d9090db334c4a8c1a111d105544355eaf99d08bc41b479b3f1b43` |
| `169060_p1_f577952.jpg` | `PT/MPR/AAJA/CX235/0113` (record `169060`) | 588,363 | `3ce8176caae9cb279ea202fadf0cc2d5d78c3331ff31f480bb9bc322f83654cb` |
| `Diccionario_cryptographico_1890_NYPL.pdf` | NYPL copy, Google Books `zNuWr_gIfCoC` | 12,152,304 | `d2837e9cd7ef9bcb2307428b08948e1232188b65006ff3778cc2f7ff5bb9df57` |
