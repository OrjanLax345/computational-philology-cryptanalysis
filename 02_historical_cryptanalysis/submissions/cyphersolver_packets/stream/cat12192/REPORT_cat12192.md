# Catalogue #12192 — Eduardo Devaux Telegram (3 November 1876)

- **Catalogue ID:** 12192
- **Title:** Eduardo Devaux, Boca del Monte, to the Minister of War, short cipher telegram, 3 November 1876
- **Repository / Shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/11636, PDF p. 331 (folio 271)
- **Primary Source PDF:** `SEDENA_AH_XI_481_4_11636.pdf` (335 pages, 165,370,674 bytes, SHA-256 `8ad13682fa475d8eee6d1578a81ec14b7105f3ae83d0fc620e9143588f9735c6`)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (held for cross-comparison with Cat #12191; see Escalation Note below)
- **Attribution:** Google Gemini (via Google Antigravity)
- **License:** MIT License

---

## 1. Document Summary & Verbatim Transcription

Written on a standard blue-green telegraph form (*Telégrafo Eléctrico de Veracruz*, Mod. N.º 1), stamped *Oficina de México situada en el edificio del Museo Nal., 3 NOV. 76*:

```text
Recibido de Boca Monte el 3 de
Nbre de 1876 á las 2 y 40 min.s de la tde
C. Mtro. de Guerra
O. o y 1 5 l 2 8 z y p s l p ñ
y 1 5 y 7 ñ o s l t m y q x d q
d y 7 3 8 1 p s l e 4 5 q x 3 2 q ñ
y ninguna novedad, la
via ferrea al corriente
Eduardo Devaux
```

### Ciphertext Symbol Stream (48 tokens, excluding leading `O.`/`C.` and trailing clear `y`)
```text
o y 1 5 l 2 8 z y p s l p ñ y 1 5 y 7 ñ o s l t m y q x d q d y 7 3 8 1 p s l e 4 5 q x 3 2 q ñ
```

### Paleographic Verification (4×–5× Native-Resolution Crops)
- **Leading capital (`O.` vs. `C.`):** Double-looped initial resembling either `O.` (closed oval) or `C.` (*Ciudadano*, as in `C. Mtro. de Guerra` directly above). Excluded from the 48-token cipher stream.
- **`5` vs. `3`:** Compared directly against the unambiguous `3` in the header (*el 3 de*). Every `5` (`15`, `15`, `45`) bears a separate flat horizontal top bar sweeping right; every `3` (`7381`, `32`) matches the curved header `3`.
- **`1` vs. `l`:** Every `1` is a straight slanted stroke without a top loop; every `l` is a tall looped cursive ascender.
- **`4`:** Crossed `4` in line 3 (`45`), matching the `4` in header *2 y 40 min.s*.
- **`q` vs. `g`:** All 4 occurrences (`line 2: 13, 16; line 3: 13, 17`) share an identical left-crossing descender loop distinct from the clear-text `g` in *ninguna*. Recorded consistently as `q` (possibly `g`, zero impact on distributional tests).
- **`ñ`:** All 3 occurrences (`line 1: 14; line 2: 6; line 3: 18`) have a clear horizontal tilde/macron bar above `n`.

---

## 2. Structural Statistics & Negative Statistical Tests

| Metric | Observed |
|---|---|
| Total cipher tokens | **48** |
| Unique symbols | **20** (13 letters incl. `ñ` + 7 digits `1,2,3,4,5,7,8`) |
| Missing digits | `0, 6, 9` |
| Present letters | `d, e, l, m, o, p, q, s, t, x, y, z, ñ` |
| Index of coincidence (full 48) | **0.043440** |
| Transitions (LL / LD / DL / DD) | 25 / 7 / 7 / 8 |
| Repeated bigrams | `s l` (×3), `1 5` (×2), `p s` (×2), `q x` (×2), `y 1` (×2), `y 7` (×2) |
| Repeated trigrams | `p s l` (×2), `y 1 5` (×2) |

### Key Quantitative Findings
1. **Pure Spanish monoalphabetic substitution rejected:** Across 5,000 Monte Carlo 48-character samples from a weighted Spanish vocabulary stream, mean IC = `0.0725` (`p05 = 0.0585`, `p01 = 0.0541`, **`P(IC <= 0.0434) = 0.0000`**), and mean unique letters = `15.98` (`p95 = 18`, `p99 = 19`, **`P(unique >= 20) = 0.0034`**).
2. **Monoalphabetic hill-climbing indistinguishable from null:** Best Spanish quadgram score `-4.712`/4-gram vs. true Spanish 48-char mean `-4.121` and exact-multiplicity random controls `-4.823` and `-4.512`.
3. **No periodic / Vigenère signal:** Permutation test across periods `2–12` (2,000 trials, exact multiset) found max mean column IC `0.0750` at period `8` (`p_raw = 0.0780`, **look-elsewhere-corrected `p = 0.3670`**).
4. **Caesar / Atbash negative:** Tested shifts over both `a–z+ñ` (27) and `a–z+ñ+0–9` (37), plus Atbash.
5. **14 solved Mexican 1871–1879 keys negative:** Swept `ramirez1876`, `corella1872`, `corona1871`, `diezgutierrez1878`, `diezgutierrez1878b`, `garciaguerra1871`, `patino1878`, `canales1878`, `charles1878`, `enriquez1879`, `mierteran1879`, `trevino1878`, `trevino1878b`, and `trevino1879`.

---

## 3. Uncatalogued Companion Sibling Found in Same Expediente (PDF p. 229)

A full-PDF color/form scan of all 335 pages of `SEDENA_AH_XI_481_4_11636.pdf` surfaced 24 telegraph-form pages (visually reviewed on a contact sheet). Among them, **PDF p. 229 (folio 188)** is an **uncatalogued cipher telegram** from **J. B. Cueto** (Veracruz) to the Minister of War, dated **21 October 1876** — 13 days before Cat #12192:

- **Cipher system:** Pure 21-letter Spanish monoalphabetic substitution (**no digits**, 191 cipher letters, **IC = 0.0790**).
- **Deciphered content (in-context summary):** Discusses General Rocha (pencil docket *Rocha* at upper right) traveling on the British steamer leaving tomorrow for Tampico and New Orleans, asking whether to permit passage, wait for another steamer to Havana, or send a warship, with instructions if he lands at Tampico.
- **Compatibility with Cat #12192:** **Negative.** Applying p. 229's key (both forward and inverse) to Cat #12192 yields non-Spanish strings. Thus `XI/481.4/11636` contains **two distinct cipher systems** (pure-letter monoalphabetic on p. 229 vs. mixed letters+digits on p. 331).

---

## 4. Escalation Checklist & Cross-Message Hook

- **Check 1 (Companion / archive sweep):** **HIT** — scanned all 335 pages of `XI/481.4/11636` and neighboring pp. 329–335; found and solved uncatalogued sibling on PDF p. 229 (negative key transfer).
- **Check 2 (Digit permutation):** **RUN** — tested numeric pairs `15 28 15 73 81 45 32` against `ramirez1876_key.tsv` (`AB`: 4/7 hits, `BA`: 2/7 hits; negative).
- **Check 3 (Route transposition):** **RUN** — tested `route-transposition` on ASCII letters (29 chars, 0 grids) and stripped stream (30 chars, 10 grids, max delta `+0.4741`, gibberish output).
- **Check 4 (Sibling lookup + key sweep):** **RUN** — ran `sibling_target_lookup.py` and swept all 14 cached Mexican 1871–1879 keys plus p. 229's key; all negative.
- **Check 5 (Free homophone + full transcription):** **RUN** — 100% of p. 331 cipher body transcribed (48/48 symbols); tested numeric sub-stream against `ramirez1876_key.tsv` (`QIQ?DOBP`, 3 slips) and `corona1871_key.tsv` (`AUEIAUEEIIAOUIE`).

**Nomination (`priority: MEDIUM`, `hook_type: companion_archive`):** With only 48 mixed symbols (`IC = 0.0434`, strong repeats `s l` ×3, `p s l` ×2, `y 1 5` ×2, `q x` ×2), Cat #12192 cannot be safely broken standalone. However, catalogue entry **#12191** (R. Carrillo, Mexico City, 29 September 1876) also uses a mixed **letters + digits + `ñ`** War Ministry cipher; holding #12192 until side-by-side comparison with #12191 is recommended.

---

## 5. Reproduction

```bash
python -B replay_cat12192.py
python -B verify_cat12192.py
```
