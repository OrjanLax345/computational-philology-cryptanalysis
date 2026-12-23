# Catalogue #11482 — General Francisco Tolentino Code Telegrams (April & July 1878)

**Verdict:** `TRAFFIC_CARD_ONLY` (codebook-family & dossier-wide structural audit complete; 1878 Mexican federal military codebook absent from expediente, no fabricated plaintext)  
**License:** MIT License (see `LICENSE`)  
**Source:** AHSEDENA, Fondo Operaciones Militares, `exp. XI/481.4/9920`, PDF p. 19 (printed folio 12) and p. 55 (printed folio 43).  
**Attribution:** Analysis prepared with assistance from Google Gemini (via Google Antigravity).

## 1. Summary

High-resolution `4x` rendering of both Tolentino telegrams recovers **`99` cipher tokens (`19` on PDF p. 19; `80` on PDF p. 55, including `15` underlined doubt/emphasis groups)**. Both telegrams belong to the same **1878 Mexican federal military numbered codebook** (`1..8749`, paired with `c^s`/`c^o` and `q^s`/`qq` indicator suffixes), **sharing three low-band codegroups (`162`, `227`, `291`)**. A full 76-page contact-sheet sweep of `SEDENA_AH_XI_481_4_9920.pdf` confirms no plaintext decrypt or repeat of either Tolentino telegram appears in the expediente; Minister Gonzales explicitly endorsed p. 55: *"El parte de V., en cifra, está incomprensible. Sirvase repetirlo."*

## 2. The Two Target Telegrams

### PDF p. 19 (folio 12) — 21 April 1878
- **Route / Stamp:** Deposited Guadalajara `21 de Abril de 1878`, received Mexico `12:35 AM` (`ABR 21 1878` Palacio Nacional stamp).
- **Header / Signature:** `C. Mtro Guerra` / `F. Tolentino`.
- **Body (verbatim with inline plaintext):**
  - `L1`: `[crossed] 6012, 13 c^s, 2199, 2811, 1467 [alt: 1469], de ante`
  - `L2`: `mano 162, 5218, 1 c^o, 1875, 5979, de 4331 q q`
  - `L3`: `á que 227, 6091, 21, 2199, qq, 291, 6854, 13 c^o [alt: 13 c^s] —`

### PDF p. 55 (folio 43) — 16 / 18 July 1878
- **Route / Stamp:** Deposited León `16 de Julio de 1878` (header note: *"de Guadalajara del 18"*), received Mexico `18 de Julio`, `9:30 AM` (`JUL 18 1878` Palacio Nacional stamp).
- **Header / Signature:** `C. Ministro de Guerra` / `F. Tolentino`.
- **Ministerial Reply (plain Spanish):** *"C. General F. Tolentino, Guadalajara. El parte de V., en cifra, está incomprensible. Sirvase repetirlo. — Gonzales [Julio 18 de 1878]"*
- **Body:** `80` numeric codegroups across 7 lines (`cat11482_groups.tsv` rows `P55-01`..`P55-80`), including **`15` underlined groups** (`217, 279, 220, 167, 2971, 18, 203, 2430, 8250, 8680, 318, 8749, 6889, 290, 590 q^s`), a diagonal slash divider after `5905` (`P55-34`), and explicit ambiguity flags for `39/59`, `50/30`, `2898/2598`, `5575/5515`, `8680/8660`, `52/82`, and `590/570 q^s`.

## 3. Structural Findings & Bimodal Distribution

- **Total tokens:** `99` (`p19=19`, `p55=80`), of which `98` carry positive base integers (`p19=18` + `1` standalone `qq`; `p55=80`).
- **Bimodal range split (`98` numeric groups):**
  - Low band (`< 300`): **`54` (`55.1%`)** — dense function-word/syllable/high-frequency table
  - Mid band (`300–999`): **`4` (`4.1%`)** — `318`, `468`, `590`, `889`
  - High band (`>= 1000`): **`40` (`40.8%`)** — vocabulary/phrase table up to **`8749`**
- **Cross-telegram overlap:** Base groups **`162`**, **`227`**, and **`291`** appear in both April (`p19`) and July (`p55`), confirming the same codebook edition remained active across both months.
- **Repeated `p55` base numbers:** `203` (3x), `148` (3x), `18` (2x), `39` (2x), `147` (2x), `167` (2x), `178` (2x), `219` (2x), `290` (2x), `2460` (2x), `3918` (2x).

## 4. Full 76-Page Expediente Sweep (`SEDENA_AH_XI_481_4_9920.pdf`)

- **Same codebook family (`1..8412` + `c^s` + `q^s q^s`) found elsewhere in dossier:**
  - `p4` (folio 2, 11 Apr 1878, Bruno Patiño, Morelia) and `p9` (folio 6, 9 Apr 1878, Bruno Patiño, Morelia — shares `4626`, `4920`, `75`, `c^s`, `q^s q^s` with `p4`).
  - `p14` (folio 9, 18 Apr 1878, Veracruz) and `p16` (folio 11, 22 Apr 1878, Veracruz).
  - `p15` (folio 10, 22 Apr 1878): clerk correction note (*"El quinto numero del telegrama que comienza por 2841 debe ser 1324 y no 1341"*).
- **Adjacent same-codebook crib candidates for future codebook reconstruction:** `p2` (folio 1, 12 Apr 1878 plaintext) adjacent to `p4`, and `p8` (folio 5, 6 Apr 1878 plaintext) referenced by `p9`.
- **Distinct cipher system kept separate:** Pages `p56`–`p58`, `p64`, `p66`, `p69`, `p72`, and `p75` use a separate **2-digit monoalphabetic substitution** (e.g., `p56`: `21.33.14.36.8...`) and are not part of Tolentino's `1..8749` codebook.

## 5. Reproduction & Source File Digest

Run `python -B replay_cat11482.py` and `python -B verify_cat11482.py`. The raw PDF is excluded from the archive mirror and verified locally against the SHA-256 digest below.

| Local Source File | Bytes | Pages | SHA-256 |
|---|---:|---:|---|
| `SEDENA_AH_XI_481_4_9920.pdf` | 10073020 | 76 | `51c94668f51116acd7c3755711539f36231de2c03974db8091e4fe6757ad6cfc` |
