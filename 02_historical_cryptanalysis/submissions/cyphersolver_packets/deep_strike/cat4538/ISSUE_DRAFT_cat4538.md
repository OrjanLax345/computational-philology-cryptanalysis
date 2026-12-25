# Catalogue #4538: Full Decipherment of Afonso Costa to Maria Emília (Paris, 27 March 1921, 42/42 occurrences)

- **Catalogue entry:** `#4538` — Afonso Costa to Maria Emília Costa de Castro, Paris, 27 March 1921
- **Archival source:** FMSMB / Casa Comum, *Arquivo Afonso Costa*, Cota `07218.135` (`https://casacomum.org/visualizador?cota=07218.135`, 4 scans)
- **Codebook:** *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon, 1890; NYPL scan `books.google.com/books?id=zNuWr_gIfCoC`, 263 PDF pp., SHA-256 `d2837e9cd7ef9bcb2307428b08948e1232188b65006ff3778cc2f7ff5bb9df57`)
- **Method:** Ciphertext-only with respect to key material (no key sheet or companion decode; rule recovered directly from the interleaved `mod 3` page structure and clear-text contextual cribs inside the letter, then visually verified against all 33 printed entries of the 1890 NYPL scan).
- **Result:** **Full decipherment (`42/42` occurrences, `33/33` distinct codegroups: `7` attested `>= 2x` + `26` singletons)** — `40/42` exact 1890 book lookups + `2/42` transparent 1-digit/1-row encoder slips (`44563 -> 44573`, `80773 -> 80733`).
- **Attribution:** Google Gemini (via Google Antigravity) — MIT License (scoped to original scripts, transcriptions, and commentary).

---

## Key Rule (*"a nossa cifra"*)

Every 5-digit group `d0 d1 d2 d3 d4` uses the digit interleaving described on page II of the 1890 *Diccionario Cryptographico* preface (`label = 100*d0 + 10*d2 + d4`, `row = 10*d1 + d3`), with a custom descending step-3 page numbering across the two sections of the book:

- **Part 1 (white pages `dc_page = 1..214`, `39/42` occurrences):** `label = 957 - 3 * dc_page` (all `label ≡ 0 mod 3`, `p. 1 -> 954` down to `p. 214 -> 315`).
- **Part 2 (yellow *Vocabulario Geographico* `dc_page = 217..238`, `3/42` occurrences):** `label = 826 - 3 * dc_page` (all `label ≡ 1 mod 3`, `p. 217 -> 175` down to `p. 238 -> 112`), independently attested on two consecutive pages: `19445` (`p. 227, r. 94 = * Lisboa.`) and `11432` (`p. 228, r. 13 = Londres.`).

Two single-digit ink encoder slips are preserved verbatim in raw transcription and logged separately from editorial readings:
1. **`44563` (`p1_left`, `S03`) → `44573`:** `p. 168 r. 46` (`Preciso.`) instead of adjacent `r. 47` (`Preço.`).
2. **`80773` (`p2_right`, `T16`) → `80733`:** `p. 28 r. 07` (`Barcaça.`) instead of `r. 03` (`Barboza.`, dittography of `7`), immediately before `58403` (`Magalhães.`) and singular verb `52585` (`Leva.`) = José Maria Vilhena Barbosa de Magalhães.

---

## Complete Decipherment Table (`42/42` Visually Verified on NYPL 1890 Scan)

| # | ID | Scan | Raw Token | Effective | Label (Part) | Book Page, Row | NYPL PDF p. | 1890 Book Entry | Reading | Status |
|---:|---|---|---|---|---|---|---:|---|---|---|
| 1 | `T01` | `p2_right` | `52736` | `52736` | `576` (`part1`) | p. 127, r. 23 | 144 | `Vamos.` | **Vamos** | exact |
| 2 | `T02` | `p2_right` | `75757` | `75757` | `777` (`part1`) | p. 60, r. 55 | 77 | `Convidar.` | **convidar-** | exact |
| 3 | `T03` | `p2_right` | `32673` | `32673` | `363` (`part1`) | p. 198, r. 27 | 215 | `Te.` | **te** | exact |
| 4 | `T04` | `p2_right` | `59812` | `59812` | `582` (`part1`) | p. 125, r. 91 | 142 | `Intermedio.` | **intermédio** | exact |
| 5 | `T05` | `p2_right` | `62689-s` | `62689` | `669` (`part1`) | p. 96, r. 28 | 113 | `Estrangeiro.` | **Estrangeiros** | exact |
| 6 | `T06` | `p2_right` | `44104` | `44104` | `414` (`part1`) | p. 181, r. 40 | 198 | `Representante.` | **representante** | exact |
| 7 | `T07` | `p2_right` | `61758` | `61758` | `678` (`part1`) | p. 93, r. 15 | 110 | `Especial.` | **especial** | exact |
| 8 | `T08` | `p2_right` | `11432` | `11432` | `142` (`part2_geo`) | p. 228, r. 13 | 247 | `Londres.` | **Londres** | exact |
| 9 | `T09` | `p2_right` | `52617` | `52617` | `567` (`part1`) | p. 130, r. 21 | 147 | `Junto.` | **junto** | exact |
| 10 | `T10` | `p2_right` | `60261` | `60261` | `621` (`part1`) | p. 112, r. 06 | 129 | `Governo.` | **Governo** | exact |
| 11 | `T11` | `p2_right` | `55888` | `55888` | `588` (`part1`) | p. 123, r. 58 | 140 | `Inglez.` | **inglês** | exact |
| 12 | `T12` | `p2_right` | `67943` | `67943` | `693` (`part1`) | p. 88, r. 74 | 105 | `Entidade.` | **entidades** | exact |
| 13 | `T13` | `p2_right` | `42912` | `42912` | `492` (`part1`) | p. 155, r. 21 | 172 | `Operar. Operação.` | **operação** | exact |
| 14 | `T14` | `p2_right` | `66465` | `66465` | `645` (`part1`) | p. 104, r. 66 | 121 | `Financeiro.` | **financeira** | exact |
| 15 | `T15` | `p2_right` | `52232` | `52232` | `522` (`part1`) | p. 145, r. 23 | 162 | `Ministro da fazenda.` | **Ministro da Fazenda** | exact |
| 16 | `T16` | `p2_right` | `80773` | `80733` *(1-digit slip)* | `873` (`part1`) | p. 28, r. 03 | 45 | `Barboza.` | **Barboza [slip: 80773=r07 Barcaça -> 80733=r03 Barboza]** | literal `Barcaça.` (slip_1digit_dittography_7_for_3_p28_r07_to_r03) |
| 17 | `T17` | `p2_right` | `58403` | `58403` | `543` (`part1`) | p. 138, r. 80 | 155 | `Magalhães.` | **Magalhães** | exact |
| 18 | `T18` | `p2_right` | `52585` | `52585` | `555` (`part1`) | p. 134, r. 28 | 151 | `Leva.` | **leva** | exact |
| 19 | `T19` | `p2_right` | `43589` | `43589` | `459` (`part1`) | p. 166, r. 38 | 183 | `Ponto.` | **ponto** | exact |
| 20 | `T20` | `p2_right` | `31291` | `31291` | `321` (`part1`) | p. 212, r. 19 | 229 | `Vista.` | **vista** | exact |
| 21 | `T21` | `p2_right` | `95128` | `95128` | `918` (`part1`) | p. 13, r. 52 | 30 | `Analysar. Analyse.` | **analysar-** | exact |
| 22 | `T22` | `p2_right` | `84914` | `84914` | `894` (`part1`) | p. 21, r. 41 | 38 | `A's.` | **-ás [analysarás]** | exact |
| 23 | `S01` | `p1_left` | `19445` | `19445` | `145` (`part2_geo`) | p. 227, r. 94 | 246 | `* Lisboa.` | **Lisboa** | exact |
| 24 | `S02` | `p1_left` | `85921` | `85921` | `891` (`part1`) | p. 22, r. 52 | 39 | `Assucar.` | **açúcar** | exact |
| 25 | `S03` | `p1_left` | `44563` | `44573` *(1-digit slip)* | `453` (`part1`) | p. 168, r. 47 | 185 | `Preço.` | **preço [slip: 44563=r46 Preciso -> 44573=r47 Preço]** | literal `Preciso.` (slip_1row_adjacent_line_p168_r46_to_r47) |
| 26 | `S04` | `p1_left` | `85921` | `85921` | `891` (`part1`) | p. 22, r. 52 | 39 | `Assucar.` | **açúcar** | exact |
| 27 | `S05` | `p1_left` | `80855` | `80855` | `885` (`part1`) | p. 24, r. 05 | 41 | `Auctoridade.` | **auctoridades** | exact |
| 28 | `S06` | `p1_left` | `19445` | `19445` | `145` (`part2_geo`) | p. 227, r. 94 | 246 | `* Lisboa.` | **Lisboa** | exact |
| 29 | `S07` | `p1_left` | `85921` | `85921` | `891` (`part1`) | p. 22, r. 52 | 39 | `Assucar.` | **açúcar** | exact |
| 30 | `S08` | `p1_left` | `30547` | `30547` | `357` (`part1`) | p. 200, r. 04 | 217 | `Territorio.` | **território** | exact |
| 31 | `S09` | `p1_left` | `42526` | `42526` | `456` (`part1`) | p. 167, r. 22 | 184 | `Portuguez.` | **português** | exact |
| 32 | `S10` | `p1_left` | `85921` | `85921` | `891` (`part1`) | p. 22, r. 52 | 39 | `Assucar.` | **açúcar** | exact |
| 33 | `S11` | `p1_left` | `71632` | `71632` | `762` (`part1`) | p. 65, r. 13 | 82 | `Cunhado.` | **cunhado** | exact |
| 34 | `S12` | `p1_left` | `36507` | `36507` | `357` (`part1`) | p. 200, r. 60 | 217 | `Thomaz.` | **Thomaz** | exact |
| 35 | `S13` | `p1_left` | `51262s` | `51262` | `522` (`part1`) | p. 145, r. 16 | 162 | `Ministro.` | **Ministros** | exact |
| 36 | `S14` | `p3` | `86081` | `86081` | `801` (`part1`) | p. 52, r. 68 | 69 | `Commissario.` | **Comissário** | exact |
| 37 | `S15` | `p3` | `93544s` | `93544` | `954` (`part1`) | p. 1, r. 34 | 18 | `Abastecer. Abastecimento.` | **Abastecimentos** | exact |
| 38 | `S16` | `p3` | `71632` | `71632` | `762` (`part1`) | p. 65, r. 13 | 82 | `Cunhado.` | **cunhado** | exact |
| 39 | `S17` | `p3` | `36507` | `36507` | `357` (`part1`) | p. 200, r. 60 | 217 | `Thomaz.` | **Thomaz** | exact |
| 40 | `S18` | `p3` | `51262s` | `51262` | `522` (`part1`) | p. 145, r. 16 | 162 | `Ministro.` | **Ministros** | exact |
| 41 | `S19` | `p3` | `86081` | `86081` | `801` (`part1`) | p. 52, r. 68 | 69 | `Commissario.` | **Comissário** | exact |
| 42 | `S20` | `p3` | `93544s` | `93544` | `954` (`part1`) | p. 1, r. 34 | 18 | `Abastecer. Abastecimento.` | **Abastecimentos** | exact |

---

## Readings

### Confidential Telegram (`p2_right`, `T01..T22`)
- **Portuguese:** *"Vamos convidar-te [por] intermédio [dos] Estrangeiros para, como nosso representante especial, tratares [em] Londres junto [ao] Governo inglês e outras entidades [de uma] operação financeira."* — *Este telegrama é do **Ministro da Fazenda** que acrescenta: "Barboza [`80773->80733`] Magalhães leva meu ponto de vista que analisarás [`Analysar` + `A's`]."*
- **English:** *"We are going to invite you through Foreign Affairs so that, as our special representative, you may negotiate in London with the British Government and other entities regarding a financial operation."* — *This telegram is from the **Minister of Finance**, who adds: "Barboza Magalhães is bringing my point of view, which you will analyse."*

### Mozambique Sugar Dispute (`p1_left` & `p3`, `S01..S20`)
- Afonso Costa relays a letter from his *"grande cliente e amigo de Londres"* (John Peter "Pitt" Hornung, Sena Sugar Estates Ltd., who paid £37,000 in gold to the Chinde customs house on 18,000 tons of Mozambique sugar) complaining about difficulties in **`Lisboa`** (`19445`) over the fixed retail **`preço`** (`44563->44573`) of **`açúcar`** (`85921`) set by the 8 Sep 1920 decree at 60 centavos/kilo while the exchange rate doubled from 20$40 to 40$00 per pound sterling. The **`auctoridades`** (`80855`) in **`Lisboa`** (`19445`) argue that sugar is produced and sold in **`território português`** (`30547-42526`) so only escudos apply. Hornung's **`cunhado Thomaz`** (`71632-36507`, Tomás de Paiva Raposo) is lobbying the **`Ministros`** (`51262 s`) and the **`Comissário dos Abastecimentos`** (`86081 dos 93544 s`), and Afonso urges Fernando de Castro to contact him and intervene with those authorities.

---

## Verified Primary Sources (SHA-256)

| File | Bytes | SHA-256 | Source |
| --- | ---: | --- | --- |
| `cat4538_07218_135_p1.jpg` | 217675 | `e893f1d85b76be20e9910bd840467be9f3e20ccf6ce6ef714e88ddc3cb676326` | https://casacomum.org/visualizador?cota=07218.135 |
| `cat4538_07218_135_p2.jpg` | 214290 | `c9b14dc0e4527d29836ef14b02d13ac3c879da8c0ec0c21f4d67df396afb2941` | https://casacomum.org/visualizador?cota=07218.135 |
| `cat4538_07218_135_p3.jpg` | 231827 | `122e19378ff3a4e0c3a53baf74224023b1f680864c894457e8f5350960541f92` | https://casacomum.org/visualizador?cota=07218.135 |
| `cat4538_07218_135_p4.jpg` | 202564 | `c9f91e95626b34bf33916b1bfcce5a0e44faf813616271de351ceae50a236310` | https://casacomum.org/visualizador?cota=07218.135 |
| `Diccionario_cryptographico_1890_NYPL.pdf` | 12152304 | `d2837e9cd7ef9bcb2307428b08948e1232188b65006ff3778cc2f7ff5bb9df57` | https://books.google.com/books?id=zNuWr_gIfCoC |
