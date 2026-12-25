# Cat #4538 (FMSMB / Casa Comum `07218.135`, 27 March 1921) — Full Decipherment of Afonso Costa's *"nossa cifra"* Letter to Maria Emília (`42/42` Occurrences)

- **License:** MIT License (`LICENSE`) — Copyright (c) 2026 Google Gemini (via Google Antigravity)
- **Archive & Shelfmark:** Fundação Mário Soares e Maria Barroso / Casa Comum, *Arquivo Afonso Costa*, Cota `07218.135` (`https://casacomum.org/visualizador?cota=07218.135`)
- **Date & Place:** Paris, 27 March 1921 (`Paris, 27. Março. 1921.`)
- **Sender / Recipient:** Afonso Costa → his daughter Maria Emília Costa de Castro (with business instructions for her husband Fernando de Castro, Lisbon)
- **Codebook:** *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon, Typographia do Instituto Geographico Portuguez, 1890; NYPL scan `books.google.com/books?id=zNuWr_gIfCoC`, 263 PDF pp., SHA-256 `d2837e9cd7ef9bcb2307428b08948e1232188b65006ff3778cc2f7ff5bb9df57`)
- **Method:** Ciphertext-only with respect to key material (zero key sheets or companion decodes; superencipherment rule recovered directly from the interleaved `mod 3` page constraint and clear-text contextual cribs inside the letter itself, then visually verified against all 33 printed entries of the 1890 NYPL scan).
- **Verdict:** **`FULL_BREAK`** — **`42/42` codegroup occurrences (`33/33` distinct codegroups: `7` attested `>= 2x`, `26` singletons)** decoded: **`40/42` exact 1890 book lookups** + **`2/42` transparent 1-digit/1-row encoder slips** (`44563` → `44573`, `80773` → `80733`), giving a complete, historically corroborated Portuguese & English reading.

---

## 1. Primary Sources & SHA-256

| File | Bytes | SHA-256 | Source |
| --- | ---: | --- | --- |
| `cat4538_07218_135_p1.jpg` | 217675 | `e893f1d85b76be20e9910bd840467be9f3e20ccf6ce6ef714e88ddc3cb676326` | https://casacomum.org/visualizador?cota=07218.135 |
| `cat4538_07218_135_p2.jpg` | 214290 | `c9b14dc0e4527d29836ef14b02d13ac3c879da8c0ec0c21f4d67df396afb2941` | https://casacomum.org/visualizador?cota=07218.135 |
| `cat4538_07218_135_p3.jpg` | 231827 | `122e19378ff3a4e0c3a53baf74224023b1f680864c894457e8f5350960541f92` | https://casacomum.org/visualizador?cota=07218.135 |
| `cat4538_07218_135_p4.jpg` | 202564 | `c9f91e95626b34bf33916b1bfcce5a0e44faf813616271de351ceae50a236310` | https://casacomum.org/visualizador?cota=07218.135 |
| `Diccionario_cryptographico_1890_NYPL.pdf` | 12152304 | `d2837e9cd7ef9bcb2307428b08948e1232188b65006ff3778cc2f7ff5bb9df57` | https://books.google.com/books?id=zNuWr_gIfCoC |

---

## 2. Key Recovery (*"a nossa cifra"*)

Every 5-digit codegroup `d0 d1 d2 d3 d4` in Afonso Costa's 27 March 1921 letter obeys the exact interleaving pattern illustrated on page II of the 1890 *Diccionario Cryptographico* preface (`label = 100*d0 + 10*d2 + d4`, `row = 10*d1 + d3`), combined with a descending step-3 custom page numbering across both sections of the 1890 book:

1. **Part 1 — White General Vocabulary (`dc_page = 1..214`, `39/42` occurrences, `31/33` distinct groups):**
   > **`label = 957 - 3 * dc_page`** *(so `dc_page = (957 - label) // 3`, every label `≡ 0 mod 3`, running from `p. 1 -> 954` down to `p. 214 -> 315`)*
2. **Part 2 — Yellow *Vocabulario Geographico* (`dc_page = 217..238`, `3/42` occurrences, `2/33` distinct groups):**
   > **`label = 826 - 3 * dc_page`** *(so `dc_page = (826 - label) // 3`, every label `≡ 1 mod 3`, running from `p. 217 -> 175` down to `p. 238 -> 112`)*

Both consecutive yellow-section pages are independently attested by unambiguous clear-text geographical anchors:
- **`19445`** → `label = 145`, `row = 94` → `dc_page = (826 - 145)/3 = 227` (PDF p. 246), `r. 94` = **`* Lisboa.`** (*"os muitos atrapalhos que temos em [Lisboa]"*, *"As [auctoridades] em [Lisboa]"*)
- **`11432`** → `label = 142`, `row = 13` → `dc_page = (826 - 142)/3 = 228` (PDF p. 247), `r. 13` = **`Londres.`** (*"tratares [em] [Londres] junto [ao] [Governo] [inglês]"*, followed immediately by *"Vou escrever para Londres..."*)

### Encoder Slips (Visually Verified at 4x Native Resolution)
Raw ink tokens are preserved verbatim and never normalized in the transcription:
1. **`S03` (`p1_left`, line 7): raw ink `44563` → intended `44573`** (`1`-row adjacent-line lookup slip on `dc_page = 168`, PDF p. 185: `r. 46` is literally **`Preciso.`**, immediately above `r. 47` **`Preço.`**). Context: *"que fixou o `[44563]` desse `[assucar]` a 60 centavos o kilo"*.
2. **`T16` (`p2_right`, line 9): raw ink `80773` → intended `80733`** (`1`-digit dittography slip repeating `7` on `dc_page = 28`, PDF p. 45: `r. 07` is literally **`Barcaça.`**, vs. `r. 03` **`Barboza.`**). Followed immediately by `58403` (**`Magalhães.`**) and singular verb `52585` (**`Leva.`**) = Portuguese statesman and PRP colleague **José Maria Vilhena Barbosa de Magalhães** (1879–1959).

### Conjugation Note (`T21`–`T22`)
Groups **`95128 - 84914`** decode literally to `p. 13 r. 52` (**`Analysar. Analyse.`**) + `p. 21 r. 41` (**`A's.`**), forming the 2nd-person future indicative **`analysarás`** (*"which you will analyse"*) — following the exact infinitive + syllable-termination rule prescribed in the 1890 preface (`pdf p. 16`).

---

## 3. Complete Group-by-Group Decipherment (`42/42` Visually Verified on NYPL 1890 Scan)

Attestation split: **`33` distinct raw codegroups = `7` attested `>= 2x`** (`85921` 4x, `19445` 2x, `36507` 2x, `51262` 2x, `71632` 2x, `86081` 2x, `93544` 2x) **`+ 26` singletons (`1x`)**. Zero unused key entries.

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

## 4. Full Readings (Raw Literal Decode vs. Cleaned Portuguese & English)

### A. Confidential Telegram (Letter p. 3 = Scan `p2_right`, `T01..T22`)

**Verbatim context + raw literal 1890 entries:**
> *Recebi há pouco um telegrama, cujo conteudo desejo saibas. Mando-o em cifra visto ser confidencialissimo. É a nossa cifra: «`{Vamos.}` - `{Convidar.}` - `{Te.}` - `{Intermedio.}` - `{Estrangeiro.}`-s - para - como - nosso - `{Representante.}` - `{Especial.}` - tratares - `{Londres.}` - `{Junto.}` - `{Governo.}` - `{Inglez.}` - e - outras - `{Entidade.}` - `{Operar. Operação.}` - `{Financeiro.}`». Este telegrama é do `{Ministro da fazenda.}` que acrescenta: «`{Barcaça.}` - `{Magalhães.}` - `{Leva.}` - meu - `{Ponto.}` - de - `{Vista.}` - que - `{Analysar. Analyse.}` - `{A's.}`». Vou escrever para Londres a fim de saber se esta démarche será oportuna e terá alguma chance de sucesso, pois em caso negativo não aceitarei. Desejo que me digaes se aí se fala no caso, e, se assim fôr, avisae-me por telegrama do que se disser.*

**Cleaned Portuguese reading:**
> *"Vamos convidar-te [por] intermédio [dos] Estrangeiros para, como nosso representante especial, tratares [em] Londres junto [ao] Governo inglês e outras entidades [de uma] operação financeira."*
> *Este telegrama é do **Ministro da Fazenda**, que acrescenta: "Barboza [`80773->80733`] Magalhães leva meu ponto de vista que analisarás."*

**English translation:**
> *"We are going to invite you through [the Ministry of] Foreign Affairs so that, as our special representative, you may negotiate in London with the British Government and other entities regarding a financial operation."*
> *This telegram is from the **Minister of Finance** [António Vicente Ferreira in Bernardino Machado's March–May 1921 cabinet], who adds: "Barboza Magalhães is bringing my point of view, which you will analyse."*

### B. London Client / Mozambique Sugar Dispute (Letter pp. 4–5 = Scans `p1_left` & `p3`, `S01..S20`)

**Verbatim context + raw literal 1890 entries:**
> *Dize ao Fernando que recebi do nosso grande cliente e amigo de Londres uma carta em que me diz o seguinte: «Tenho as passagens tomadas para seguir para Africa em 22 d'Abril, mas ainda não estou certo se poderei partir por causa dos muitos atrapalhos que temos em `{* Lisboa.}` sobre os preços fixos para a venda do `{Assucar.}` ao publico. — Quando se fês o ultimo decreto em 8-Set-1920 que fixou o `{Preciso.}` desse `{Assucar.}` a 60 centavos o kilo, o cambio estava a 12, isto é, 20$400 a libra esterlina, hoje está a 40$00 a libra. — As `{Auctoridade.}` em `{* Lisboa.}` dizem "Nós não temos nada que vêr com Libras, o `{Assucar.}` é produzido e vendido em `{Territorio.}`-`{Portuguez.}` por conseguinte são só escudos que regulam". — A isto respondo que o nosso custo de producção, impostos d'exportação, etc, e fretes, são todos pagos em ouro, de forma que é impossivel produzir com ouro e receber em Escudos se não se atende ao cambio. — Imagine V. Ex.a que o ano passado pagámos á Alfandega do Chinde £ 37.000 em ouro sobre embarques de `{Assucar.}` de 18.000 toneladas. É uma das contas que acabo de receber. — O meu `{Cunhado.}`-`{Thomaz.}` anda tratando da questão com os `{Ministro.}`s e `{Commissario.}` dos `{Abastecer. Abastecimento.}`s, mas custa muito fazê-los andar; acham que temos razão mas não fazem nada, e se não se resolvem em breve não sei bem como poderei seguir na minha viagem para Africa o que muito me custará».*
>
> *Imediatamente escrevi ao nosso cliente dizendo-lhe que comunicava estas informaçoes ao Fernando, com o qual poderia sempre entender-se o `{Cunhado.}`-`{Thomaz.}`. — É possivel que já estejam em contacto, mas como o Fernando nada me tem dito, presumo que não. É conveniente que o Fernando o mande chamar e que fale com aquelas entidades — `{Ministro.}`s — e `{Commissario.}` — dos — `{Abastecer. Abastecimento.}`s, pois o caso parece-me justissimo e mto urgente. Um telegrama que me désse boas noticias sobre este assunto seria por mim comunicado ao Cliente inglês, que ficaria certamente muito contente.*

**Historical identification:** The *"grande cliente e amigo de Londres"* shipping 18,000 tons of Mozambique sugar through the **Chinde** customs house (£37,000 gold duty) is British sugar magnate **John Peter "Pitt" Hornung**, head of **Sena Sugar Estates Ltd.**; *"o meu cunhado Thomaz"* is his Portuguese brother-in-law **Tomás de Paiva Raposo** (brother of Hornung's wife Laura de Paiva Raposo), lobbying the Lisbon **Ministros** and the **Comissário dos Abastecimentos** (*Comissariado Geral dos Abastecimentos*) to revise the fixed retail price set by the decree of 8 September 1920 (60 centavos/kg) after the escudo depreciated from 20$40 to 40$00 per pound sterling.

### C. Clear Framing Pages (Letter pp. 1–2 & 6 = Scans `p1_right`, `p2_left`, `p4`)
- `p1_right`: Dated Paris, 27 March 1921 (*"Minha querida Filhinha..."*), family mail delay, Tenente Lapa not yet arrived, reassuring bank telegram sent at 8:20 PM confirming all are *"óptimos"*.
- `p2_left`: Family outing to *Théâtre Antoine* to see Firmin Gémier in Claude Farrère's *La Bataille*; rental dispute with Cerveira d'Albuquerque regarding leaving the house at the end of June.
- `p4`: Closing regards to Maria Emília, *"a Nossa menina"*, Fernando de Castro, and *"tia Rosa"*, signed *"Vosso pae e avô mto amiguinho, Affonso."*

---

## 5. Companion Archive Connectivity Note

During verification, `https://casacomum.org/id/07218.120`..`07218.150` timed out after 10–15 s; automated sweeps were halted immediately to avoid hammering the archive. While `Cat #4538` is **100% solved from its cached primary scans alone**, inspecting neighboring `07218.*` cotas manually in a browser could reveal additional 1921 *"nossa cifra"* letters and further confirm the yellow geographical section (`826 - 3 * dc_page`) across more cities.

---

## 6. Reproducibility

```bash
python -B verify_cat4538.py
```
