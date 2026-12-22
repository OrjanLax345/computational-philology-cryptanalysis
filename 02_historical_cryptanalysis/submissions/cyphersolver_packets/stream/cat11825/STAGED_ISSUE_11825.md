> **STAGED ARCHIVE-ONLY** — Prepared for local archive verification only; **not** filed upstream.
> **License:** MIT License (Copyright (c) 2026 Contributors).

# Solution Draft: Catalogue 11825 (`MCIE` 4-row cyclic table)

- **Target:** catalogue 11825 — Juan Barragán to Fortunato Maycotte, Telegram No. 115 in *"Clave uno veinte"*, Mexico City to Ciudad Bravos (Chilpancingo), Guerrero, 15 April 1920.
- **Shelfmark:** FAPECFT, *Archivo Fernando Torreblanca, Fondo Álvaro Obregón, movimiento revolucionario de 1920*, fols. 15–17; UNM item `5841`, PDF pp. 15–17.
- **Method:** `ciphertext-only break` (with respect to key material; sender, recipient, place, and date appear in clear on the form header).
- **Extent:** **`PARTIAL_BREAK`** — key break complete (`MCIE`); unedited word audit `58/72 = 80.6%` exact (`14` verified single-digit telegraph/clerk slips, omissions, or dittography), so **`partial`** under the strict 95% unedited-word bar, though 100% of the message meaning reads unambiguously.
- **Prior publication:** None found in the target repository, open/closed issues, DECODE, or web search. Distinct from Maycotte–Obregón modulo-20 (cat. 5521, 24 April 1920) and sibling 4-row tables `DTOR` and `COEN`.

## Source Scan Verification (SHA-256)

| File | Source URL | Pages Used | Bytes | SHA-256 |
|---|---|---|---:|---|
| `unm_fapecft_5841.pdf` | `https://econtent.unm.edu/digital/api/collection/fapecft/id/5841/download` | PDF pp. 15–17 (fols. 15–17); all 83 pp. inspected on contact sheets | 15309139 | `b0576c05409f73aa95dbfeee82270b43188efa364de8592055ec13acf6e016ec` |

## Key Table (`MCIE`, 4 rows × 26, `00 = 100`)

- Row 1 (`01–26`): starts at `M` (`196` tokens, `22` distinct codes)
- Row 2 (`27–52`): starts at `C` (`138` tokens, `17` distinct codes)
- Row 3 (`53–78`): starts at `I` (`28` tokens, `9` distinct codes)
- Row 4 (`79–99, 00`): starts at `E` (`10` tokens, `6` distinct codes)
- **Active attested codes:** `54` = `40` attested `>=2×` + `14` singletons (`1×`). Full attested table in `key_11825.tsv`; complete 100-code table in `key_11825_full100.tsv`.
- **Nulls:** None. Clear punctuation word `punto` appears twice (fol. 16 L06 end and L13 mid).

## Statistical Controls

Built on a Spanish quadgram model from Project Gutenberg *Don Quixote* (`pg2000.txt`, `1,651,361` letters, A–Z normalized):

- Train-only (`p15`, 160 tokens): recovers **`MCIE`** (`-4.445`/quadgram).
- Full text (372 tokens): recovers **`MCIE`** (`-4.490`/quadgram); margin over best 1-row alt (`MCIU`) = **`131.9 nats`**.
- Held-out (`p16+p17`, 212 tokens): `MCIE = -941.07` (`-4.503`/quadgram) vs. 1,000 random 4-row keys (`max = -1083.73`, **`0/1000`**) and 1,000 within-span shuffles (`max = -1307.16`, **`0/1000`**).
- Planted synthetic control (192 chars, key `QVRB`): recovered **`QVRB`** (`match=True`).
- Deterministic table check: `372/372` transcribed ink tokens re-encrypt back to their exact ink code under `MCIE`.

## Decipherment (Editorial Reading & Translation)

> **Spanish:** Nuevos inform[es] tomada por Obregón y demás acompañantes confirman fue para ese estado en donde se s[u]pone cuenta con el coronel Alfredo Ma[r]tínez qu[e] tiene sus fuerzas en Coyuca de Catalán para dirijirse después a Pungara[b]ato, pues parece lo acompaña [t]ambién el G[r]al. Cipriano Jaim[e]s. **[punto]** Se dice también que otra de las corporaciones del g[e]neral Rómulo Fig[u]eroa e[s]tá comprometida con Obregón. **[punto]** T[e] comunico [est]estos datos para que tomes las m[e]didas del caso.
>
> **English:** New reports [regarding the route] taken by Obregón and the rest of his companions confirm that he went to that state [Guerrero], where it is supposed he is counting on Colonel Alfredo Martínez, who has his forces in Coyuca de Catalán, in order to proceed afterward to Pungarabato, since it appears General Cipriano Jaimes also accompanies him. **[period]** It is also said that another of General Rómulo Figueroa's units is committed to Obregón. **[period]** I communicate these details to you so that you may take the appropriate measures.

Full line-by-line unedited literal output, word audit (`word_audit_11825.tsv`), and 14-slip ink-verification table are in `REPORT_11825_MCIE.md`, `transcription_11825.txt`, `verified_11825.json`, `replay_11825.py`, and `verify_11825.py`.

## Tools & Model

- Scripts: `replay_11825.py`, `verify_11825.py` (Python 3.12, stdlib only).
- AI assistance: Gemini (pixel transcription, statistical analysis, historical context verification, and packet drafting).
