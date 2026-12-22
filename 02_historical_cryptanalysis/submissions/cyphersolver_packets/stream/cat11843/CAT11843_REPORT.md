# Catalogue #11843 — Stanislaus Hosius to Pius IV (Vienna, 2 May 1560)

**Verdict:** `TRAFFIC_CARD_ONLY` (unsolved — **no plaintext break**)  
**License:** MIT License (see `LICENSE`)  
**Source:** Vatican Archives, *Nunziatura di Germania* 64, fol. 117 (orig. autograph); printed in *Nuntiaturberichte aus Deutschland nebst ergänzenden Actenstücken*, Zweite Abtheilung, Bd. I (ed. Samuel Steinherz, Vienna 1897), no. 4b, p. 22 (Internet Archive `nuntiaturberich00kommgoog`, leaf `n136`).

## 1. Summary

This packet records high-resolution visual verification of catalogue item **#11843** (`NbD II,1`, no. 4b, p. 22) together with two additional ciphered passages printed in the same volume (`no. 40`, p. 187, and `I. Anhang Nr. I`, p. 343), checks published 1560–1570 papal cipher keys in Aloys Meister (*Die Geheimschrift im Dienste der päpstlichen Kurie*, Paderborn 1906), and documents four statistically significant structural invariants in `no. 4b`.

No verified plaintext is recovered. Both the Vatican and Vienna cipher offices failed to read `no. 4b` in 1897, no Hosius–Borromeo key appears in Meister (1906), and the single 165-symbol passage (`90` Parse A tokens, `37` unique types; non-`0` IoC `0.0284`) is too short to determine a unique homophonic/nomenclator plaintext without a key or additional parallel traffic.

## 2. Pixel-Verified Corpus (`NbD II,1`, 1897)

| Passage | Leaf | Page | Date | Correspondents | Lang | Len | OCR Discrepancy Caught | Status |
|---|---|---|---|---|---|---:|---|---|
| `NbD_II_1_Nr4b` | `n136` | 22 | 1560-05-02 | Stanislaus Hosius to Pius IV | Latin | 165 | `djvu.txt` prints `713117` in line 1; `n136_w2400.jpg` reads `71317` | `UNSOLVED_NO_KEY` |
| `NbD_II_1_Nr40` | `n301` | 187 | 1561-01-13 | Rome (Borromeo) to Hosius | Latin | 29 | `djvu.txt` drops all 3 overdots (1-indexed pos. 8, 19, 21: `5̇`, `5̇`, `3̇`) | `UNSOLVED_NO_KEY` |
| `NbD_II_1_AnhI` | `n457` | 343 | 1561-03-06 | Rome to Zaccaria Delfino | Italian | 20 | Matches `djvu.txt` on `n457_w2400.jpg` | `UNSOLVED_NO_KEY` |

### `NbD_II_1_Nr4b` (p. 22, footnote 1 — 5 printed lines, 189 chars incl. punctuation)

```text
6T0T8286308426:09283848713176283011.39.76.87.28
T2.83.026.723487150.82830612644190T4.67.36.
T8.363963·06283013.83.1162.48177263066.83.61.T8
T6.630346628252022878776098T8.07683.48
1910726768630.
```

### `NbD_II_1_Nr40` (p. 187, footnote a — 29 digits, 3 overdots)

```text
62670445̇25873034785̇83̇69356021
```

### `NbD_II_1_AnhI` (p. 343, footnote a — 20 digits, subset `{1,2,3,5,6,9}`)

```text
32369613531116351365
```

Note on `NbD_II_1_AnhI`: using only 6 of 10 digits across 20 characters has a union-bound probability of `0.00768` under uniform digits, consistent with a single-digit-dominated / mixed-length papal cipher.

## 3. Structural Findings in `NbD_II_1_Nr4b`

Under the raw character stream (`165` symbols in `{0..9, T}`):
- Even digits (`0, 2, 4, 6, 8`): `99` (`63.1%`); odd digits (`1, 3, 5, 7, 9`): `58`; `T`: `8`.
- 1-char IoC: `0.1105`. Naive 2-char pairs: offset 0 IoC `0.0175` (`47` unique pairs), offset 1 IoC `0.0163`.
- Punctuation splits the passage into `24` chunks (`19` even-length, `5` odd-length).

### Parse A (`0` as 1-digit token except `T0/10/20`, plus leading `6` in chunk 0)

Reconstructs all `24` chunks verbatim into **`90` tokens (`75` two-digit + `14` `0` + `1` `6`), `37` unique types (`35` two-digit)**. Token-level IoC rises to **`0.0429`** (`0.0284` over the `76` non-`0` tokens).

1. **Chunk parity vs. `0` count:** `4/5` odd-length chunks contain an odd number of `0`s vs. `1/19` even-length chunks (one-sided Fisher exact `p = 0.002259`). Zero odd-length chunks lack `0`.
2. **`T` is always followed by an even digit (`T0, T2, T4, T6, T8`):** `8/8` even vs. `90/156` after non-`T` characters (one-sided Fisher exact `p = 0.01442`).
3. **Row-vs-column parity stratification (Monte Carlo, `20,000` trials, seed `42`):**
   - Parse A all `75` two-digit tokens: `chi2 = 38.04`, `0/20,000` exceedances (**`p = 0.0`**).
   - Parse A `35` unique two-digit types: `chi2 = 13.7`, `1,417/20,000` exceedances (`p = 0.07085`).
   - Naive raw even-chunk pairs (`61` pairs): `chi2 = 13.99`, `3,149/20,000` exceedances (`p = 0.15745`).
4. **Strong `[63, 83] -> 0` adjacency crossing printed dots:**
   - `63` is followed by `0` in `5/5` occurrences (including `63·0` across the raised dot between chunks 13 and 14); vs. `9/69` for all other 2-digit tokens: Fisher exact `p = 0.000116`.
   - `83` is followed by `0` in `4/8` non-final occurrences (including `83.0` across the period between chunks 6 and 7). Together `[63, 83] -> 0` is `9/13` vs. `5/62` for other 2-digit tokens (Fisher exact `p = 9e-06`).

### Parse A Row Breakdown (`75` two-digit tokens)

| Row | Count | Even Col | Odd Col | Unique Tokens |
|---|---:|---:|---:|---|
| `1` | 10 | 1 | 9 | `10, 11, 13, 15, 17, 19` |
| `2` | 9 | 8 | 1 | `20, 22, 25, 26, 28` |
| `3` | 6 | 4 | 2 | `34, 36, 39` |
| `4` | 3 | 3 | 0 | `44, 48` |
| `6` | 15 | 6 | 9 | `61, 62, 63, 66, 67, 68` |
| `7` | 6 | 6 | 0 | `72, 76` |
| `8` | 16 | 3 | 13 | `82, 83, 84, 87` |
| `9` | 2 | 2 | 0 | `92, 98` |
| `T` | 8 | 8 | 0 | `T0, T2, T4, T6, T8` |

## 4. Archival Key Check — Meister (1906)

Searched *Die Geheimschrift im Dienste der päpstlichen Kurie von ihren Anfängen bis zum Ende des XVI. Jahrhunderts* (`diegeheimschrift00meis`, Paderborn 1906):
- `Hosius`: `0` hits (`Steinherz`: `1` hit, `Delfino`: `4` hits, `Cardinale Varmiense`: `1` hit).
- Section IV (`Vat. Arch. Arm. 44, tom. 7`, 1560–1570) contains closely related mixed single-digit / two-digit papal ciphers with explicit dot instructions (*"Avvertire di mettere i punti dove vanno"*), notably:
  - Nr. 16 (pp. 244–245): *Con mons. vescovo Delfino* (`[vor 1564]`, 1-digit vowels + 2-digit consonants, `Nulla 6/8`) — tested on `NbD_II_1_AnhI`, no intelligible Italian output.
  - Nr. 19 (p. 247): Visconti (`Nulla 6`, explicit dot warning).
  - Nr. 20 (pp. 247–248): *Vescovo di Viterbo* (May 1560–Autumn 1561, mixed 1-digit + 2-digit pairs).
  - Section V Nr. 8 (p. 259): Crivelli (1561); Section IV Nr. 4 (p. 231): Simonetta (1561); Section IV Nr. 5 (p. 232): Ceneda.

## 5. Reproduction & Archived Source Digests

Run `python -B replay_cat11843.py` (read-only by default; pass `--write` to regenerate JSON/TSVs) and `python -B verify_cat11843.py`. Raw scans remain local only and are not bundled.

| Local Source File | Bytes | SHA-256 |
|---|---:|---|
| `djvu.txt` | 1615546 | `1f64ff63b62f48fd5778f08d987d89037473a80e2f00ea9b74520e8d909ceaf2` |
| `meister1906_djvu.txt` | 1110039 | `d743c05e2a2b6b50665a8da02ac18f241dbad30e6b3863edfcb8d72a3d06387e` |
| `metadata.json` | 134933 | `9aff2132c47271f04e8d40d81d1104e0230bb3840235771a0bdebcccd5c0ee76` |
| `page_numbers.json` | 125537 | `b18c3826549ca3595dd31f305c2b763d1f62c8b7f8b6b94d90219e39788c33aa` |
