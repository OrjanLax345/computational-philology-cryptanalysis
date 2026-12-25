# Cat #4532 (10428.198, 5 September 1934) — 100% Full Decipherment & Resolution of Cat #4536 `p3` (*"indecifrável"*)

- **License:** MIT License (`LICENSE`) — Copyright (c) 2026 Google Gemini (via Google Antigravity)
- **Verdict:** **`FULL_BREAK`** — **Cat #4532 (`23/23` groups: `22/23` exact + `1/23` documented 1-digit typist slip `80718 -> 80712` independently corroborated by companion dossier `10428.200 p1`)** + **resolution of Cat #4536 `p3`** (`6/7` context-exact + `1` literal lookup `66502 -> p. 194 r. 66 = Sua.`), solving the 92-year-old mystery of why Bafatá rejected `p3` as *"indecifrável"*!

---

## 1. Primary Sources & SHA-256

| File | Bytes | SHA-256 | Source |
| --- | ---: | --- | --- |
| `cat4532_10428_198_p1.jpg` | 161770 | `37266cd1e0f2b858c832d4f058f18058f989ecc1f977962272ac39dda68db50f` | https://casacomum.org/visualizador?cota=10428.198 |
| `uncat_10428_200_p1.jpg` | 183471 | `59adc803e66b19ae06d99a543ea6a7e44c38af24759eb380df39915deba13512` | https://casacomum.org/visualizador?cota=10428.200 |
| `uncat_10428_200_p3.jpg` | 276228 | `a61af0951fabe7910de94db4242321cbf1e0afa50bf195031aa977a684ae1455` | https://casacomum.org/visualizador?cota=10428.200 |
| `uncat_10428_200_p4.jpg` | 239604 | `d30619e2706eaf5099452fad56a97f5ad232a7aa7e7edf3f5ec209f005f3b0f9` | https://casacomum.org/visualizador?cota=10428.200 |
| `10430_089_sib4536_p3.jpg` | 153397 | `151714de44ba4c39bd96f172e471b0319063a13e9e7d3be956b4c1d220c60bb9` | https://casacomum.org/visualizador?cota=10430.089 |
| `uncat_10426_097_p1.jpg` | 156189 | `af04155dd7b6af0ef780d7d017fc67f8cfc59a9969411eec632a8431208cd3cf` | https://casacomum.org/visualizador?cota=10426.097 |
| `uncat_10426_098_p1.jpg` | 207256 | `0c13e2c2ac4c349f4c2cd08e40805e6831ff0ccb13fc1deac68260cf094298d6` | https://casacomum.org/visualizador?cota=10426.098 |
| `Diccionario_cryptographico_1890_NYPL.pdf` | 12152304 | `d2837e9cd7ef9bcb2307428b08948e1232188b65006ff3778cc2f7ff5bb9df57` | https://books.google.com/books?id=zNuWr_gIfCoC |

---

## 2. How the Key Was Recovered (Companion Dossier `10428.200`)

Searching Casa Comum's INEP Guinea-Bissau fund turned up **Cota `10428.200`** (6–7 September 1934, 4 pages), which contains:
1. **`10428.200 p3–p4` (6 September 1934):** Bafatá's coded reply **`616 Ref 396`** directly answering Cat #4532 (Telegram `396`), with contemporary pencil decodes written above the codegroups (`91232 = Indigena`, `28482 = Queixar`, `79682 = Razão`, `98352 = Mesmo`, `84372 = Perturbar`, `7590 = ex`, `25402 = Soldado`, `91612 = Força`, `53282 = Propriedade`, `54562 = Opposição`, `63282 = Proprietario`, `22282 = Propôz`, `49110 = Expulsar`, `48982 = Região`, `71282 = Propôr`, `4195 = Circumscripção`).
2. **`10428.200 p1–p2` (7 September 1934):** Clear-text official letters from Director Jorge Caroço to Bafatá transmitting the complaint (*auto de queixa*) naming the exact Balanta plaintiffs (*Bitchité, Tchudá, Bocasse, Baná e Nha*, residents of **`Nha Bidjon`**) and the accused (**`Francisco Quadros`**).

Aligning those pencil glosses against the 1890 ***Diccionario Cryptographico*** yields the exact one-line 1934 Guinea-Bissau superencipherment rule:

> **`code = rev(row) || (rev(page) + 11)`**  
> *(Reverse the 2-digit row `00–99`; reverse the printed page digits — 2 digits for pp. `1–99`, 3 digits for pp. `100–238` — and add `11`.)*

Examples:
- `p = 26, r = 82` (`bal`) → `rev(82) = 28`, `rev(26) + 11 = 62 + 11 = 73` → **`2873`**
- `p = 174, r = 82` (`Queixar`) → `rev(82) = 28`, `rev(174) + 11 = 471 + 11 = 482` → **`28482`**
- `p = 99, r = 94` (`Expulsar`, in `10428.200 p4`) → `rev(94) = 49`, `rev(99) + 11 = 99 + 11 = 110` → **`49110`**
- `p = 94, r = 48` (`Essa`) → `rev(48) = 84`, `rev(94) + 11 = 49 + 11 = 60` → **`8460`**

---

## 3. Cat #4532 (`10428.198`, 5 September 1934) — `23/23` Full Decipherment

*Jorge Caroço, Director, Direcção dos Serviços e Negócios Indígenas (Bolama) → Administração Bafatá (`Telegrama 396`).*

| # | Raw Token | Effective | Page, Row | PDF p. | 1890 Book Entry (Visually Verified) | Reading | Note |
|---:|---|---|---:|---:|---|---|---|
| 1 | `2873` | `2873` | p. 26, r. 82 | 43 | `bal (syllaba).` | **Bal-** | exact |
| 2 | `8062` | `8062` | p. 15, r. 08 | 32 | `Antas.` | **-antas** | exact (*Balantas*) |
| 3 | `00812s` | `00812` + `s` | p. 108, r. 00 | 125 | `Fugido.` | **fugidos** | exact |
| 4 | `0383` | `0383` | p. 27, r. 30 | 44 | `bam (syllaba).` | **Bam-** | exact |
| 5 | `0173` | `0173` | p. 26, r. 10 | 43 | `ba (syllaba).` | **-ba-** | exact |
| 6 | `4598` | `4598` | p. 78, r. 54 | 95 | `din (syllaba).` | **-din-** | exact |
| 7 | `1854` | `1854` | p. 34, r. 81 | 51 | `ca (syllaba).` | **-ca** | exact (*Bambadinca*) |
| 8 | `28482-se` | `28482` + `-se` | p. 174, r. 82 | 191 | `Queixar. Queixa.` | **queixar-se** | exact |
| 9 | `80718` | `80712` | p. 107, r. 08 | 124 | `Francisco.` | **Francisco** | 1-digit slip `8` for `2`, corroborated by `10428.200 p1` |
| 10 | `98382s` | `98382` + `s` | p. 173, r. 89 | 190 | `Quadro.` | **Quadros** | exact (*Francisco Quadros*) |
| 11 | `0724` | `0724` | p. 31, r. 70 | 48 | `Bóla.` | **bola-** | exact |
| 12 | `66062` | `66062` | p. 150, r. 66 | 167 | `nha (syllaba).` | **-nha** | exact (*bolanha* = rice paddy) |
| 13 | `1857a` | `1857` + `a` | p. 64, r. 81 | 81 | `Cultivado.` | **cultivada** | exact |
| 14 | `3581` | `3581` | p. 7, r. 53 | 24 | `Aggredir. Aggressão.` | **agredir** | exact |
| 15 | `2873` | `2873` | p. 26, r. 82 | 43 | `bal (syllaba).` | **Bal-** | exact |
| 16 | `8062` | `8062` | p. 15, r. 08 | 32 | `Antas.` | **-antas** | exact (*Balantas*) |
| 17 | `67132` | `67132` | p. 121, r. 76 | 138 | `ind (syllaba).` | **Ind-** | exact |
| 18 | `56832` | `56832` | p. 128, r. 65 | 145 | `jal (syllaba).` | **-jal** | exact (*Indjal*) |
| 19 | `66062` | `66062` | p. 150, r. 66 | 167 | `nha (syllaba).` | **Nha** | exact |
| 20 | `5214` | `5214` | p. 30, r. 25 | 47 | `bi (syllaba).` | **Bi-** | exact |
| 21 | `64932` | `64932` | p. 129, r. 46 | 146 | `jon (syllaba).` | **-jon** | exact (*Nha Bijon / Nha Bidjon*) |
| 22 | `28482-se` | `28482` + `-se` | p. 174, r. 82 | 191 | `Queixar. Queixa.` | **queixar-se** | exact |
| 23 | `8460` | `8460` | p. 94, r. 48 | 111 | `Essa.` | **essa** | exact (*a essa Administração*) |

### Full Text (Portuguese & English)
- **Portuguese:** *"396. Encontram-se [n]esta **Balantas fugidos Bambadinca queixar-se Francisco Quadros** ter-se apoderado **bolanha cultivada** e mandado **agredir Balantas Indjal** residentes **Nha Bijon** proibindo mesmos fossem **queixar-se essa**."*
- **English:** *"396. Balantas who fled from Bambadinca are here complaining that Francisco Quadros seized a cultivated rice paddy (`bolanha`) and ordered an assault on Balantas of Indjal residing in Nha Bijon, forbidding them from going to complain to your [Administration]."*

---

## 4. Resolution of Cat #4536 `p3` (`10430.089 p3`, 3 January 1935 — *"indecifrável"*)

This exact 1934 rule also explains **why Bafatá wired back *"Rogo repetir telegrama 9 por este ser indecifravel"* on 4–5 January 1935**! On 3 January (`p3`), Bolama's clerk **inverted the order of operations**, computing **`rev(row) || rev(page + 11)`** (`+11` first, then reverse) instead of the 1934 `#4532` rule **`rev(row) || (rev(page) + 11)`** (reverse first, then `+11`). When Bafatá applied the 1934 rule to `74861` and `91331s`, they collapsed into gibberish (`p. 58` and `p. 23`). Under **`rev(row) || rev(page + 11)`**, `6/7` groups decode cleanly into the exact parallel message that Bolama resent two days later on `p4` in plain `"impressa"`:

| # | Group | `rev(p_coded) - 11`, `rev(r)` | PDF p. | 1890 Book Entry | Reading |
|---:|---|---:|---:|---|---|
| 1 | `79801` | p. 97, r. 97 | 114 | `Vossa excellencia.` | **Vossa Excellencia** |
| 2 | `66502` | p. 194, r. 66 | 211 | `Sua.` | *(literal lookup `Sua.`; apparent clerk encoding error in verb slot)* |
| 3 | `6976` | p. 56, r. 96 | 73 | `Confiar. Confiança.` | **confiança** |
| 4 | `74861` | p. 157, r. 47 | 174 | `Pagamento.` | **pagamento** |
| 5 | `91331 s` | p. 122, r. 19 + `s` | 139 | `Indigena.` | **indígenas** |
| 6 | `6127 u` | p. 61, r. 16 + `u` | 78 | `cor (syllaba).` | **Coru-** |
| 7 | `2873` | p. 26, r. 82 | 43 | `bal (syllaba).` | **-bal** (*Corubal*) |

> *"9. Lembro **Vossa Excellencia** pedido Director `[66502]` funcionário sua **confiança** assistir sempre **pagamento indígenas** Obras **Corubal** a fim evitar factos se deram ultimamente."*

---

## 5. Bonus: 1932 Guinea-Bissau Rule (`10426.098` & `10426.097`)

Companion Casa Comum cota **`10426.098`** (12 Feb 1932, Fulacunda → Bolama, contemporary pencil glosses: `53201 = Bolama`, `61255 = avisar`, `52016s = familias`, `61953 = estaremos`, `92426 = meio dia`) reveals a third 1890 *Diccionario Cryptographico* rule used in Guinea-Bissau in 1932: **`code = r_units || (page + 100) || r_tens`** (`row = d4 d0`, `page = d1d2d3 - 100`). Applied to unglossed **`10426.097`** (5 Jan 1932, Gabu → Bolama): `91035` → `(p. 3, r. 59) = Accuso a recepção.`, `72516` → `(p. 151, r. 67) = Nota.`, `1200` → **`"Accuso a recepção nota 1200"`**.

---

## 6. Reproducibility

```bash
python -B verify_cat4532.py
```
