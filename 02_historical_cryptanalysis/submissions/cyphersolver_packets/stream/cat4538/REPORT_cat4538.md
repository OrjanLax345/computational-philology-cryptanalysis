# Technical Report: FMSMB / Casa Comum `07218.135` — Afonso Costa Numeric Cipher Letter (Catalogue #4538)

- **License:** MIT License (see `LICENSE`)
- **Archive & Shelfmark:** Fundação Mário Soares e Maria Barroso / Casa Comum, Fundo *Afonso Costa*, Cota `07218.135` (`http://hdl.handle.net/11002/fms_dc_45276`)
- **Date & Place:** `27 March 1921` (`Paris, 27. Março. 1921.`)
- **Sender / Recipient:** Afonso Costa → Maria Emília (daughter)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (underlying codebook absent; **major interleaved mod-3 structural law** discovered at `P = 1.799e-16` across both independent coded blocks; zero fabricated plaintext)
- **AI Assistance:** Google Gemini (via Google Antigravity)

## 1. Executive Summary

This packet presents the first complete high-resolution transcription and reproducible mathematical analysis of Afonso Costa's 27 March 1921 Paris letter to his daughter Maria Emília (`07218.135`, 4 pages). The letter contains **two disjoint coded blocks** totaling **42 occurrences / 33 distinct 5-digit groups** (`11432`–`95128`):
- **Block A** (`p1` left + `p3`): **20 occurrences, 11 distinct groups** discussing an English client's sugar-trade dispute (*Chinde* / *Sena Sugar Estates* / *Decreto n.º 6:911* of 8 September 1920).
- **Block B** (`p2` right): **22 occurrences, 22 distinct groups** quoting a confidential telegram explicitly labeled *"É a nossa cifra"*.

Because the codebook itself is missing, the honest verdict is **`TRAFFIC_CARD_ONLY`**. However, `replay_cat4538.py` proves an unmistakable **hidden interleaved 3+2 digit law** obeyed identically by **both** disjoint blocks:

1. **Odd-position mod-3 invariant (`(d0 + d2 + d4) ≡ 0 mod 3`):**
   - Overall: **`31/33` distinct groups** (`P = 3.920e-13`; Bonferroni across all 31 nonempty digit subsets × 3 residues = `3.645e-11`).
   - Independently in **Block A**: **`10/11`** (`P = 1.298e-04`).
   - Independently in **Block B**: **`21/22`** (`P = 1.434e-09`).
   - Among all 31 groups with `d0 >= 3`: **`31/31` (100.0%)** satisfy `(d0 + d2 + d4) ≡ 0 (mod 3)` (`P = 1.619e-15`).
   - The **only two exceptions** — `11432` (Block B) and `19445` (Block A) — are also the **only two groups with `d0 == 1`**, and **both (`2/2`)** satisfy `(d2 + d4) ≡ 0 (mod 3)` (`142 -> 042 = 3 × 14`, `145 -> 045 = 3 × 15`; combined with `31/31`, `P = 1.799e-16`!).
   - Zero groups have `d0 == 0` (`0/33`), `d0 == 2` (`0/33`), or `d4 == 0` (`0/33`). Odd positions contain only `1/99` zero (`86081`) vs `7/66` zeros in even positions `(d1, d3)`.
2. **Independent payload in `(d1, d3)`:** Two pairs share identical `(d0, d2, d4)` while having distinct grammatical roles and meanings:
   - `30547` (`357`, `d1d3=04`, location/currency phrase word 1) vs `36507` (`357`, `d1d3=60`, person reference word 2).
   - `51262` (`522`, `d1d3=16`, masc. plural entity) vs `52232` (`522`, `d1d3=23`, telegram sender code).
3. **Secondary conditional signals:** Among the 31 `d0 >= 3` groups, **`9/31`** are divisible by `11` (`val % 11 == 0`, all with alternating sum `+11`, i.e., `val % 33 == 22`; conditional `P = 0.00133`, Bonferroni ×11 = `0.01467`). Across all 33 groups, **`18/33`** have `(d1 + d3) ≡ 1 (mod 3)` (`P = 0.00973`), including both `11432` and `19445`.
4. **Historical contextual crib (hypothesis only, not counted as a break):** **`85921`** almost certainly denotes **`açúcar`** (sugar), anchored by the reference to *Decreto n.º 6:911* (8 September 1920), *Chinde* (Zambezi delta export port of *Sena Sugar Estates*), `18.000 toneladas` shipments (`embarques`), `£37.000` gold export duty, and `60 centavos o kilo`.

## 2. Source Scans & Archival Metadata

| File | Bytes | Dimensions | SHA-256 | Casa Comum Master SHA-1 | Role |
|---|---:|---|---|---|---|
| `07218_135_p1.jpg` | 217,675 | 2000×1178 | `e893f1d85b76be20e9910bd840467be9f3e20ccf6ce6ef714e88ddc3cb676326` | `2cc0a0df894e8e83e31b711273001f250d0f9070` | p. 1 (left: Block A; right: family opening) |
| `07218_135_p2.jpg` | 214,290 | 2000×1178 | `c9b14dc0e4527d29836ef14b02d13ac3c879da8c0ec0c21f4d67df396afb2941` | `0f131fafe28f44b1314536147a4db39f52eeda70` | p. 2 (left: theatre / Cerveira de Albuquerque; right: Block B *"a nossa cifra"*) |
| `07218_135_p3.jpg` | 231,827 | 1672×2000 | `122e19378ff3a4e0c3a53baf74224023b1f680864c894457e8f5350960541f92` | `2133563a9a4938808bf33e3d5acd9f522e9823cf` | p. 3 (Block A continuation) |
| `07218_135_p4.jpg` | 202,564 | 1672×2000 | `c9f91e95626b34bf33916b1bfcce5a0e44faf813616271de351ceae50a236310` | `8c0f1898eb949bca7e13569caf95f2a0f2c795e6` | p. 4 (plain closing, signed *Affonso*) |
| `record_07218_135.html` | 14,309 | HTML | `f544a9af0c9f2570d5faa0211fca36796ce143e9f209a97dae1ffea568f4e390` | — | Casa Comum record metadata |

Adjacent catalogue records `07218.128`–`07218.145` were checked; `07218.130`, `137`, `138`, and `139` cover diplomatic missions (London/Paris/Brussels/League of Nations) with no key sheet indicated in catalogue descriptions.

## 3. Verbatim Transcription of Coded Passages (2×–5× Crops)

### Block A — Sugar / Chinde Business Letter (`p1` left & `p3`)

```text
p1 left (excerpt):
"...sobre os preços fixos para a venda do 85921 ao publico. — Quando se fês o ultimo decreto
em 8 - set - 1920 que fixou o 44563 desse 85921 a 60 centavos o kilo, o cambio estava a 12, isto
é, 20$400 a libra esterlina, hoje está a 45$400 a libra. — As 80855 em 19445 dizem 'Nós não
temos nada que vêr com Libras, o 85921 é produzido e vendido em 30547 - 42526 por conse-
guinte são só escudos que regulam', — ... Imagine V.Ex.ª que o ano passado pagámos á Alfandega
do Chinde £ 37.000 em ouro sobre embarques de 85921 de 18.000 toneladas. É uma das contas
que acabo de receber. — O meu 71632 - 36507 anda tratando da questão com os 51262 s e"

p3 (excerpt):
"86081 dos 93544 s, mas custa muito fazê-los andar; ...
...com o qual poderia sempre entender-se o 71632 - 36507.— [36507 underlined] ...
que fale com aquelas entidades — 51262 s — e 86081 — dos — 93544 s, pois o caso parece-
me justissimo e mtº urgente."
```

### Block B — *"É a nossa cifra"* Confidential Telegram (`p2` right)

```text
"Recebi há pouco um telegrama, cujo conteúdo desejo saibas. Mando-o em cifra
visto ser confidencialissimo. É a nossa cifra:
« 52736 - 75757 - 32673 - 59812 - 62689 - s - para - como - nosso - 44104 -
61758 - tratares - 11432 - 52617 - 60261 - 55888 - e - outras - 67943 - 42912 - 66465 ;»
Este telegrama é do [del.] 52232 que acrescenta:
« 80773 - 58403 - 52585 - meu - 43589 - de - 31291 - que - 95128 - 84914 - »"
```

All 42 occurrences (including `d0 == 1` groups `19445` and `11432` verified at 5×) are recorded in `cat4538_groups.tsv`.

## 4. Reproducible Structural Cryptanalysis (`replay_cat4538.py`, stdlib-only)

| Metric | Value | Note |
|---|---:|---|
| Total occurrences / distinct | `42 / 33` | Block A `20/11`, Block B `22/22`, overlap `0` |
| Range | `11432`–`95128` | Leading digit counts `d0`: `1:2, 3:4, 4:5, 5:8, 6:5, 7:2, 8:5, 9:2` (`0:0, 2:0`) |
| `(d0+d2+d4) ≡ 0 (mod 3)` overall | **`31/33`** | `P = 3.920e-13`; Bonf (×93) = `3.645e-11` |
| Block A / Block B separately | **`10/11` / `21/22`** | `P = 1.298e-04` / `P = 1.434e-09` |
| `d0 >= 3`: `(d0+d2+d4) ≡ 0 (mod 3)` | **`31/31`** | `P = 1.619e-15` |
| `d0 == 1`: `(d2+d4) ≡ 0 (mod 3)` | **`2/2`** | `11432` (`142->042=3×14`), `19445` (`145->045=3×15`); combined `P = 1.799e-16` |
| Zeros in `(d0,d2,d4)` vs `(d1,d3)` | `1/99` vs `7/66` | `d0=0`: `0`, `d4=0`: `0`, `d2=0`: `1` (`86081`) |
| Shared `(d0,d2,d4)` collisions | `2` pairs | `357`: `{30547, 36507}`; `522`: `{51262, 52232}` |
| Conditional `val % 11 == 0` (`d0>=3`) | `9/31` | All have `alt_sum == +11` (`val % 33 == 22`); cond `P = 0.00133`, Bonf ×11 = `0.01467` |
| `(d1+d3) ≡ 1 (mod 3)` | `18/33` | `P = 0.00973` (includes both `11432` and `19445`) |

- **Additional exploratory checks (outside stdlib replay, all negative for plaintext):** exhaustive linear mod-10 check-digit search (all 10,000 weight vectors; max `13/33`), all 243 ternary weight vectors mod 3 (only `(1,0,1,0,1)` exceeds `20/33`), look-elsewhere Monte Carlo over moduli `2..200`, reversed-digit moduli, pairwise differences, and 2-digit prefix clustering (`52xxx` = `4/22` in Block B, MC `P = 0.01040`).

## 5. Honest Assessment & Next Leads

`cat4538` is **not decoded to plaintext** (`TRAFFIC_CARD_ONLY`), because no codebook is attached. Nevertheless, the `P = 1.799e-16` interleaved mod-3 invariant strongly indicates a **structured 3+2 digit private code** in which `(d0, d2, d4)` encodes a multiple of `3` (with `d0=1` acting as a low-range prefix/substitution for `0xx`) and `(d1, d3)` carries an independent 2-digit coordinate (`00`–`99`). Locating additional *Afonso Costa* correspondence using *"a nossa cifra"* (or inspecting the full `07218` correspondence series for plain-text repetitions of `85921`, `19445`, or `52232`) would directly identify the underlying dictionary or codebook table.
