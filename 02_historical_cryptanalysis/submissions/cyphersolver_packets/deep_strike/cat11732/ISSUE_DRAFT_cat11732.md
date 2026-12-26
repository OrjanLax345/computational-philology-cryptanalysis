# Catalogue #11732: Full decipherment of Lourenço Marques telegraph service cable no. 97 (18 Jan 1917, 18/18 groups via 1890 Diccionario Cryptographico)

- **Catalogue entry:** `#11732` — Lourenço Marques telegraph service to its Lisbon office, coded telegram cable no. 97 of 18 January 1917
- **Archival source:** Museu da Presidência da República (Lisbon), *Arquivo António José de Almeida*, `PT/MPR/AAJA/CX235/0110` ([record 169057](https://www.arquivo.museu.presidencia.pt/viewer?id=169057&recordType=Description)); duplicate copies `PT/MPR/AAJA/CX235/0112` ([record 169059](https://www.arquivo.museu.presidencia.pt/viewer?id=169059&recordType=Description), 2 scans: original + carbon) and `PT/MPR/AAJA/CX235/0113` ([record 169060](https://www.arquivo.museu.presidencia.pt/viewer?id=169060&recordType=Description), carbon of `169057`)
- **Codebook:** *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon: Typographia do Instituto Geral de Agricultura, 1890), NYPL scan ([Google Books `zNuWr_gIfCoC`](https://books.google.com/books?id=zNuWr_gIfCoC), 263 PDF pp., SHA-256 `d2837e9cd7ef9bcb2307428b08948e1232188b65006ff3778cc2f7ff5bb9df57`)
- **Prior art:** The 1890 *Diccionario Cryptographico* was first brought to the ledger by `joaocpst-code` (`#3314`, `#3315`, `#3318`) and applied to MPR colonial/cabinet/interior telegrams by Jacob Houtrouw (`#3695` `interior1911`, `#3696` `guine1917`, `#3697` `fazenda1917` offset `+44`, `#3698` `palma1916` offset `+80`, `#3704` `rocha1916` offset `+80`) and to Casa Comum targets (`#3722`, `#3741`, `#3758`). What is new here is the Mozambique Telegraph Service's page numbering (`+19`) and the complete decipherment of `#11732` (both text and key unpublished).
- **Method:** Ciphertext-only with respect to key material (no key sheet, glossed control, or companion decode exists; all 4 archival scans and all 18 printed dictionary lookups were visually verified directly).
- **Result:** **Complete decipherment (`18/18` code groups as sent = `100.0%` strict count; `34/34` body tokens; `0` slips; `0` holes).** Attestation split: `18` active entries = `0` attested `>= 2×` + `18` singletons (`1×`); `0` zero-occurrence entries.
- **Attribution:** Google Gemini (via Google Antigravity) — MIT License (scoped to original transcriptions, verification scripts, key tables, and analytical commentary).

---

## Key Rule (Mozambique Telegraph Service, Page Offset `+19`)

Each 4- or 5-digit code group (`6` four-digit, `12` five-digit; `84` digits total) splits directly into `cipher_page = code // 100` and `row = code % 100`:

- `printed_page = (code // 100) - 19` (Part 1 word vocabulary, pp. `1`–`214`; observed pages `11`–`191`, no wraparound, no row reversal, no digit transposition)
- `pdf_page = printed_page + 17` (in the 263-page NYPL Google Books scan `zNuWr_gIfCoC`)
- Forward inverse: `code = (printed_page + 19) * 100 + row` (`18/18` exact as sent)

Example: `19219` → page `192 - 19 = 173`, row `19` (`PDF p. 190`) → `Publicar. Publicação.`
Example: `7936` → page `79 - 19 = 60`, row `36` (`PDF p. 77`) → `Conveniente.`

---

## Verbatim Transcription (Cross-Checked Across Both Independent Clerk Copies)

- **Record `169057` (original) & `169060` (carbon), `PT/MPR/AAJA/CX235/0110` & `0113`:** Stamped `EST. DOS TEL. DE LISBOA * 19 JAN. 17 * 1ª SECÇÃO`, `Indicações eventuais: A`, `Para L`, `de L. Marques`, `em 19`, `Expedido às 7.50 21`. Inline preamble: `Telegrafos L. Marques a Telegrafos Repartição Ultramar Lisboa -`.
- **Record `169059` (2 scans: original + carbon), `PT/MPR/AAJA/CX235/0112`:** Independent neater clerk copy, stamped `19 JAN 17 * 1ª SECÇÃO`, `Indicações eventuais: S`, `de L Marques`, `N.º 97`, `Palavras 39`, `em 18 às 16 h 35 m`. Address line: `Repartição Ultramar Lisbon`; trailing signature: `= Telegrafos`.
- **Word count check (`Palavras 39` on `169059`):** `3` address words (`Repartição Ultramar Lisbon`) + `34` body tokens (`18` code groups + `16` clear words) + `1` signature (`Telegrafos`) + `1` service indication (`S` / separator `=`) = **`39`**.
- **Inter-copy agreement:** All `84/84` digits across all `18/18` code groups are identical across both independent clerk hands (`0` discrepancies).

```text
7936  3097  3419  5518  antes  19219  organisação  visto
14360  como  19289  12978  não  fazerem  parte  4142
privativa  10439  provincia  ponto  responda  urgente
pois  17513  é  19217  20791  ponto  importancia  10792
6341  21028  11101  21025
```

---

## Complete Decipherment Table (`18/18` Visually Verified on NYPL 1890 Scan)

All 15 printed page footers (`11`–`191`) were verified directly against `PDF_page = printed_page + 17`. Three of the 18 `(page, line)` entries already exist in this repository under different page rules and agree `3/3`:

| # | Group | Book p.line | PDF p. | Exact 1890 Printed Entry | Reading Gloss | Occ. | Repo Cross-Check |
|---:|---|---:|---:|---|---|---:|---|
| 1 | `7936` | `60.36` | 77 | `Conveniente.` | conveniente | 1 | — |
| 2 | `3097` | `11.97` | 28 | `Amadeu.` | Amadeu | 1 | — |
| 3 | `3419` | `15.19` | 32 | `Antecipar. Antecipação.` | antecipar | 1 | — |
| 4 | `5518` | `36.18` | 53 | `Caixa.` | Caixa | 1 | — |
| 5 | `19219` | `173.19` | 190 | `Publicar. Publicação.` | publicação | 1 | — |
| 6 | `14360` | `124.60` | 141 | `Inspector.` | Inspector | 1 | — |
| 7 | `19289` | `173.89` | 190 | `Quadro.` | Quadro | 1 | `bafata1934` (`98382`) |
| 8 | `12978` | `110.78` | 127 | `Geral.` | Geral | 1 | — |
| 9 | `4142` | `22.42` | 39 | `Associar se. Associação.` | Associação | 1 | — |
| 10 | `10439` | `85.39` | 102 | `Empregado.` | empregados | 1 | — |
| 11 | `17513` | `156.13` | 173 | `Organisação.` | organisação | 1 | — |
| 12 | `19217` | `173.17` | 190 | `Publicado.` | publicada | 1 | `rocha1916` (`25317`) |
| 13 | `20791` | `188.91` | 205 | `Segunda-feira.` | segunda-feira | 1 | — |
| 14 | `10792` | `88.92` | 105 | `Entrar.` | entrar | 1 | — |
| 15 | `6341` | `44.41` | 61 | `Cento.` | cento | 1 | — |
| 16 | `21028` | `191.28` | 208 | `Setenta e sete.` | setenta e sete | 1 | — |
| 17 | `11101` | `92.01` | 109 | `Escudo.` | escudos | 1 | `guine1917` (`012935`) |
| 18 | `21025` | `191.25` | 208 | `Setenta e quatro.` | setenta e quatro | 1 | — |

---

## Raw Book Output, Portuguese Reading, and English Translation

**Raw unedited 1890 book headword output:**
> `[Conveniente.] [Amadeu.] [Antecipar. Antecipação.] [Caixa.] antes [Publicar. Publicação.] organisação visto [Inspector.] como [Quadro.] [Geral.] não fazerem parte [Associar se. Associação.] privativa [Empregado.] provincia ponto responda urgente pois [Organisação.] é [Publicado.] [Segunda-feira.] ponto importancia [Entrar.] [Cento.] [Setenta e sete.] [Escudo.] [Setenta e quatro.]`

**Portuguese reading** *(decoded groups in italics; supplied telegraphic articles/prepositions in brackets; singular/masculine headwords standing for plural/feminine inflections follow the explicit rule in the 1890 preface, p. [IV] / PDF p. 17)*:
> *Conveniente* *Amadeu* *antecipar* [à] *Caixa* antes [da] *publicação* [da] organisação, visto [o] *Inspector* como [o] *Quadro* *Geral* não fazerem parte [da] *Associação* privativa [dos] *empregados* [da] província. Responda urgente pois [a] *organisação* é *publicada* *segunda-feira*. Importância [a] *entrar*: *cento* [e] *setenta e sete* *escudos* [e] *setenta e quatro* [centavos]. = Telégrafos.

**English translation:**
> Advisable [for] Amadeu to pay in advance [to the] Fund (*Caixa*) before publication of the organisation [decree], since the Inspector as well as the General Staff (*Quadro Geral*) do not belong to the private Association of the employees of the province. Reply urgently, for the organisation is published on Monday [22 January 1917]. Amount to be paid in: 177 escudos and 74 [centavos] (177$74). — Telegraphs.

---

## Independent Verification & Null Control

- **Cross-target agreement (`3/3`):** `19289` (`173.89` `Quadro` = `bafata1934` `98382`), `19217` (`173.17` `Publicado` = `rocha1916` `25317`), and `11101` (`92.01` `Escudo` = `guine1917` `012935`).
- **Internal structural locks:**
  1. Clear/code echo: clear `organisação` (token 7) matches coded `17513` (`Organisação.`, token 24).
  2. Same-page cognates on p. 173: `19219` (`r. 19` `Publicar. Publicação.`) and `19217` (`r. 17` `Publicado.`).
  3. Same-page numeral spacing on p. 191: `21028` (`r. 28` `Setenta e sete.`) minus `21025` (`r. 25` `Setenta e quatro.`) = `3` rows (`77 - 74 = 3`), bracketing `11101` (`Escudo.`) after `6341` (`Cento.`) to give `177$74`.
  4. Feminine noun `4142` (`Associação`) precedes clear feminine adjective `privativa`.
  5. Calendar alignment: `18 January 1917` was a Thursday (received Lisbon Friday `19 January 1917`), so *segunda-feira* (`20791`) is Monday, `22 January 1917`.
- **Null control (`verify_cat11732.py`, zero external dependencies):** Across 6 objective Part-1 dictionary locks (`Organis*`, weekday, currency, and three numerals), `(kp=19, kr=0)` hits `6/6`. All `33` other non-wrapping Part-1 offsets `k ∈ [-4, 29] \ {19}` peak at `1/6`; all `213` other cyclic offsets peak at `2/6`; an exhaustive scan of all `21,399` other `(kp, kr)` pairs peaks at `4/6` (`0/21,399` at `6/6`, exact `p = 1/21,400 = 4.67 × 10⁻⁵`); and `10,000` seeded random `(kp, kr) ≠ (19, 0)` trials produce `0/10,000` hits at `6/6` (max `3/6`, empirical `p < 10⁻⁴`).

---

## Primary Source SHA-256 Checksums

| File | Bytes | SHA-256 | Source |
|---|---:|---|---|
| `169057_p1_f577914.jpg` | 614,020 | `3c80500bf41490fab3eb80316ffe19fe706402c9f0379c40f879c21a49623ad7` | `PT/MPR/AAJA/CX235/0110` (record `169057`) |
| `169059_p1_f577853.jpg` | 621,422 | `43ad7b7e9fb97f3798106c985bd84fd5c0f4100a4103a2e1a775e3a217c82999` | `PT/MPR/AAJA/CX235/0112` (record `169059`, p. 1) |
| `169059_p2_f577852.jpg` | 666,531 | `01094308166d9090db334c4a8c1a111d105544355eaf99d08bc41b479b3f1b43` | `PT/MPR/AAJA/CX235/0112` (record `169059`, p. 2) |
| `169060_p1_f577952.jpg` | 588,363 | `3ce8176caae9cb279ea202fadf0cc2d5d78c3331ff31f480bb9bc322f83654cb` | `PT/MPR/AAJA/CX235/0113` (record `169060`) |
| `Diccionario_cryptographico_1890_NYPL.pdf` | 12,152,304 | `d2837e9cd7ef9bcb2307428b08948e1232188b65006ff3778cc2f7ff5bb9df57` | `https://books.google.com/books?id=zNuWr_gIfCoC` |
