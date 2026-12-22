# Catalogue #11498 — Ogazón to Tolentino, 9 July 1877 (`TRAFFIC_CARD_ONLY`, `Clave del C. Presidente`)

- **License:** MIT License (see `LICENSE`)
- **Archive & Shelfmark:** AHSEDENA, *Fondo Operaciones Militares*, exp. `XI/481.4/11826`, PDF p. 108 (pencil `79. / 7 / 81 / 82`)
- **Date / Sender / Recipient:** `9 July 1877` — Pedro Ogazón (Minister of War & Marine) → Gen. Francisco Tolentino, Tepic
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (method: `not solved` — **blocker: `needs-codebook`**)
- **Cipher System Identified:** Mexican War Ministry 3-tier numbered codebook ***"Clave del C. Presidente"*** (explicitly named in sibling exp. `AHSEDENA XI/481.4/9920`, PDF pp. 14 & 46, April–June 1878; probable un-digitized printed source: *Diccionario telegráfico*, México: Imprenta del Gobierno, Manuel Rivera, 1877, 256 pp.).

## 1. Verbatim Pixel Transcription (300 dpi, PDF p. 108)

```text
Julio 9. de 1877.
C. Gral Tolentino
Tepic
Dispone el C. Presidente que
5,028? [5/6?], 38^c Ud el 5,349, de los —
7,207, q^s. q^s con el 5,693, de 15. 115.
72. 20. 151? [5/8?]. 223. no lo, 132. 167. 48
187. 43 mas que 1,465. = 6,935 q^s q^s
por 5,516.
Ogazon [rubric]
```

*(Paleographic notes: `5,028?` carries a leading `5`/`6` cursive ambiguity; `151?` carries a middle `5`/`8` ambiguity; `5,349`, `5,693`, `1,465`, `6,935`, `5,516` show clear open-left `5` strokes with flat top crossbars.)*

## 2. Structural Token Inventory (`23` Encoded Tokens, `20` Distinct)

| Tier | Occurrences | Distinct | Tokens |
|---|---:|---:|---|
| 4-digit word (`>=1000`) | 7 | 7 | `5028?, 5349, 7207, 5693, 1465, 6935, 5516` |
| Low numeric (`<300`) | 11 | 11 | `15, 115, 72, 20, 151?, 223` (after `de`); `132, 167, 48, 187, 43` (after `no lo,`) |
| Grammar `N^c` | 1 | 1 | `38^c` |
| Grammar `q^s` | 4 | 1 | `q^s` (`2` doubled pairs: `7207 q^s q^s`, `6935 q^s q^s`) |

## 3. Cross-Document Findings & New Low-Tier Syllabary Evidence

- **Exact 4-digit word-code overlap with sibling glosses (`11826 p.109` + `9920 p.30`):** **`0`**.
- **Near-hit digit discrepancy (`5349` vs `3349`):** On `p.108` (`#11498`), the ink clearly reads **`5,349`**, whereas Tolentino's direct reply on `p.109` (14 July 1877) cites **`3,349`** with a faint pencil gloss reading *`Embarcar`* (note cursive `p`/`b` visual ambiguity; `vapores` immediately follows). This may reflect a clerk/morse `5`/`3` slip in transmission or a distinct codebook entry.
- **NEW cross-expediente `<300` syllabary overlap (3 shared tokens across 1877–1878):**
  - **`20`** recurs in `#11498` (`15. 115. 72. 20. 151?. 223.`) **and three times** on `AHSEDENA XI/481.4/9920` PDF p. 14 (`22 April 1878`, Veracruz, explicitly signed *"Clave del Sr. Presidente"*, L1, L5, and L5–L6 immediately preceding the repeated 4-token span `59, 230, 252, 238`).
  - **`223`** recurs in both `#11497` (`11826 p.107`: `203, 217, 223`) and `#11498` (`11826 p.108`: `15. 115. 72. 20. 151?. 223.`).
  - **`167`** recurs in both `#11497` (`11826 p.107`: `224, 167, 113, 168, 42, 175`) and `#11498` (`11826 p.108`: `132, 167, 48, 187, 43`).
  - This strengthens the conclusion that the `<300` tier is a fixed, cross-expediente syllabary/letter cipher reused across 1877–1878.

## 4. Honest Blocker & Sibling Relation

- `#11498` is a sibling dispatch of `#11497` (`p.107`, same day and codebook, separately documented). Because the printed 1877 dictionary is not digitized and exact 4-digit word-code overlap with available clear-text pairs is **`0`**, no fabricated plaintext glosses are offered.
- Next concrete step: inspect/digitize the 1877 *Diccionario telegráfico* or collect clear-text pairs across sibling AHSEDENA expedientes (`9920`, `9921`, `9925`, `11958`, `11960`, `11652`, `12065`).

## 5. Source PDF Provenance (SHA-256; NOT Redistributed)

| File | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `sedena_11826.pdf` | 96,042,640 | `1c3d54793b6bfbd086150a7d86de6bb43c112376cc739097af7f0a912983988c` | `primary_target_pdf_p108_and_p109_reply_gloss` |
| `sedena_9920.pdf` | 10,073,020 | `51c94668f51116acd7c3755711539f36231de2c03974db8091e4fe6757ad6cfc` | `sibling_dossier_naming_Clave_del_C_Presidente_p14_syllabary_and_p30_clear_pair` |
