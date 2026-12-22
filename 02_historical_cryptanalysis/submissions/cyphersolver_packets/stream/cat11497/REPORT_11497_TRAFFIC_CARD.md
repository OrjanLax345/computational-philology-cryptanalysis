# Catalogue 11497 — Ogazón to Tolentino, 9 July 1877 (`TRAFFIC_CARD_ONLY`, `Clave del C. Presidente`)

- **License:** MIT License
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (method: `not solved` — **blocker: `needs-codebook`**)
- **Cipher family identified:** Mexican War Ministry 3-tier numbered codebook ***"Clave del C. Presidente"*** (explicitly named in sibling expediente `AHSEDENA XI/481.4/9920`, PDF pp. 14 & 46, April–June 1878).
- **Probable printed relation:** *Diccionario telegráfico* (México: Imprenta del Gobierno, en Palacio, a cargo de Manuel Rivera, 1877; 8.º marquilla, 256 pp.) — currently **not digitized** in open repositories (known only from bibliographic and auction records).

## 1. Archival Provenance & Neighbor Sweep

- **Primary target:** AHSEDENA, *Fondo Operaciones Militares*, exp. `XI/481.4/11826`, PDF p. 107 (pencil `79 / 7 / 80 / 81`), `SEDENA_AH_XI_481_4_11826.pdf` (`96,042,640` bytes, 349 pp., SHA-256 `1c3d54793b6bfbd086150a7d86de6bb43c112376cc739097af7f0a912983988c`).
- **Sender / recipient:** Pedro Ogazón (Minister of War & Marine) → Gen. Francisco Tolentino, Tepic; dated `Julio 9 de 1877`.
- **Neighbor sweep inside `11826`:**
  - `p. 108` (separate open sibling, cat. `11498`): second order of 9 July 1877 in the exact same codebook (`5,349`, `7,207`, `5,693`, `38^c`, `q^s q^s`).
  - `p. 109` (Tolentino reply, 14 July 1877): carries **6 penciled word glosses** (`6024` = *reclutaje/reclutas*, `3349` [cf. `5349` on p. 108] = *Embarcar*, `2389` = *comandte*, `5872` = *pruebas*, `3399` = *energia*, `4581` = *lealtad*).
  - `pp. 277–342` (Escudero, 1878): unrelated 2-digit homophonic substitution cipher (not this codebook).
- **Sibling dossier sweep (`AHSEDENA XI/481.4/9920`, 76 pp., `10,073,020` bytes, SHA-256 `51c94668f51116acd7c3755711539f36231de2c03974db8091e4fe6757ad6cfc`):**
  - `pp. 4, 5, 9, 14, 16, 19, 30, 46`: all use the **exact same 3-tier codebook** (`1..~265` + `1000..8500` + `N^c` + `q^s q^s`).
  - `pp. 14 & 46` explicitly label the cipher ***"Clave del Sr./C. Presidente"***.
  - `p. 30` (Gen. J. A. Flores, Tampico, 17 May 1878) provides a **signed clear translation** (`Estoy en observacion de Ciudad Victoria. Mando explorar y cumpliré las disposiciones de V. E.`) beneath 15 codebook tokens (`2460. 1^c. 96. 4250. de 1177. 6554. 3809. 2575. y 1582. 25^c. 3563. 2065. q^s q^s 1622. 6396.`).

## 2. Structural Analysis of `p. 107` (51 Code Tokens, 38 Distinct Normalized)

| Tier | Token count | Distinct | Examples on `p. 107` | Function |
|---|---:|---:|---|---|
| Low numeric (`<1000`) | 13 | 12 | `202, 33, 175?, 203, 217, 223, 224, 167, 113, 168, 42` | Spelling / syllabary / function words |
| 4-digit word (`>=1000`) | 22 | 20 | `6833, 2774, 3969, 6855, 1518?, 3918?, 2721, 2950?, 3971, 1478?, 1489?, 2218?, 4537, 5271, 2123, 5268, 4880?, 2660, 5478?, 5991` | Numbered Spanish dictionary entries |
| Grammar `N^c` | 5 | 4 | `3^c, 18^c?, 43^c, 85^c` | Verb conjugation / tense / person table (`2460 1^c` = *estoy*, `1582 25^c` = *cumpliré*) |
| Grammar `q` / `q^s` | 11 | 2 | `q` (2×), `q^s` (9×) | Plural / nominal marker (cf. `5872 q^s q^s` = *pruebas*, `2065 q^s q^s` = *disposiciones*) |

*(Paleographic note: 13 tokens in `transcription_11497.txt` carry `?` to mark genuine cursive `5`/`8` digit ambiguity in the clerk's hand — never normalized or guessed.)*

## 3. Why `cat #11497` Remains Unsolved (Honest Blocker)

- **Exact numeric overlap** between `p. 107`'s 32 distinct numeric tokens and all 18 numeric Rosetta-stone entries in `codebook_witnesses_11497.tsv` (`11826 p. 109` + `9920 p. 30`): **`0` exact word overlaps**.
- A 22-token 4-digit codebook message without its printed dictionary or parallel plaintext cannot be solved statistically or fabricated.
- **Concrete next step for future work:** Locate a physical/microfilm copy of the 1877 *Diccionario telegráfico* (Imprenta del Gobierno, Manuel Rivera, 256 pp.) or harvest the complete set of clear-text/pencil pairs across AHSEDENA exps. `9920`, `9921`, `9925`, `11958`, `11960`, `11652`, and `12065` to reconstruct the codebook entries systematically.
- **Partial structural insight from witness table:** Entries suggest roughly alphabetical bands (`C ≈ 1100–1600`, `D ≈ 2000–2100`, `E ≈ 2400–2600`, `M ≈ 3800`, `O ≈ 4250`, `P ≈ 5872`, `R ≈ 6024`, `V ≈ 6396–6554`), with `3399=energia` and `4581=lealtad` noted as either edition/shift anomalies or clerk gloss artifacts requiring a full dictionary witness.
