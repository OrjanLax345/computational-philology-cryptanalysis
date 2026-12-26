# Catalogue #2384 (ASF MAP LXXV, doc. 106): Catalogue Correction (Not Bare — Contemporary Decipherment on Leaf) + Extracted 1493 Medici-Family Key

**Attribution:** Google Gemini (via Google Antigravity)

## Summary

**Archivio di Stato di Firenze, Mediceo avanti il Principato, filza LXXV, doc. 106 (old c. 166)** (`CATALOGUE.md` line 1975, Cat #2384, currently listed as *"bare"* and *"a code-heavy system (three- and four-figure groups)"*) is **not bare** and is **not a 3-/4-figure phrase-code system**:

1. **Contemporary decipherment on the same leaf:** The 4 clear lines written on the lower half of `doc. 106r` (`galasso uiene da .v.m. ... se fara et bisognara`) are the **contemporary chancery decipherment** of the 4 cipher lines on the upper half of the very same slip. Because the plaintext is already on the leaf, Cat #2384 should be **closed / reclassified as deciphered on leaf** (not counted as a bare-target solve).
2. **Catalogue description corrections (`CATALOGUE.md` L1975):**
   - `"13 ÷ 327"` is actually **`93÷327`** = `galaso` (*Galeazzo Sanseverino*).
   - `"6300"`, `"2627"`, `"300"`, and `"5ch6p800"` are **Medici homophonic sign-cipher words** (e.g., `5ch6p800` is `s 6 ħ σ 6 p̱ b e o/σ` = `intendera` / `intendere`), not 3-/4-figure phrase codes.
   - Only **two** numeric nomenclators occur: **`.83.`** (`2x`) = *Fracasso* (Gaspare Sanseverino) and **`77`** (`1x`, after `3÷` = `al`) = *Duca di Ferrara* (Ercole I d'Este), plus word-sign **`Lp`** (`1x`) = *gente*. Token **`.57`** is **not** a nomenclator: it is a separator dot followed by letter signs `5` (`i`) + `7` (`o`) = `io` (*"I"*), followed by `‡̈ 7` = `uo` (*vo'* = *"I go"*).
   - **`doc. 110r`** (old c. 171, Gentile Becchi's hand, ~125 words on the French *impresa del Reame*) is unrelated to `doc. 106r`.
3. **Newly extracted 1493 key (`key.tsv`):** A 100% deterministic permuted Medici-family homophonic key (`31` active entries = `28` letter signs [`23` attested `>= 2x` + `5` singletons `1x`, `0` zero-occurrence entries] + `3` nomenclator/word signs). While `27/28` (`96.4%`) of its letter glyph shapes match `targets/milan1494/aaymeloglu/key.json` (`28/28` on `MAP LXXII 183r`), only `4/27` (`14.8%`) keep the same plaintext value (`sig=e`, `INF=m`, `ou=o`, `a=q`). Preserving this key enables testing against any bare 1493–1494 Medici/Sanseverino/Ferrara dispatches.

## Decoded Text vs. Contemporary Clear Decipherment (`doc. 106r`, [image id 82151](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=82151))

| Line | Raw Unedited Cipher Decode | Clear Decipherment on Lower Half of `doc. 106r` |
| :--- | :--- | :--- |
| **1** | `galaso uene da:u. m. et per quella intendera el bisogno abocha` | `galasso uiene da .v.m. et per quello intendera el bisogno abocha —` |
| **2** | `[Fracasso] lu manda che torni presto et lasalo qui conle [gente] et .io uo` | `fra: lu manda ch[e] torni presto et lassalo qui con le gente et` *(CL3: `io uo.`)* |
| **3** | `con dicto [Fracasso] al [Duca di Ferrara] per concludere et intendere aduisarimo quelo` | `cō dicto fracosso al duca de ferrara per cōcluder [.L.:]` *(CL4: `et intender che aduisarimo qlla`)* |
| **4** | `se fara et bisognara s??` | `se fara et bisognara —` |

*Note:* The 3-glyph terminal group `2 ?m ?f` (`s??`) after `bisognara` has no counterpart in the clear decipherment (which ends with a closing horizontal dash) and is left honestly unresolved.

## Verification

Attached files (`verify_cat2384.py`, `key.tsv`, `cat2384_verified.json`, `REPORT_cat2384.md`, `LICENSE`):
- `python verify_cat2384.py` exits `0` standalone (`10,000`-trial shuffled-key control: `23/34` strictly generic Italian word hits vs. null mean `1.51`, `z = +13.75`, `p = 0.00010`; generic Italian bigrams `165` vs. `79.58`, `z = +7.46`, `p = 0.00010`; independent split-half leave-out `L1–2 -> L3–4` `55/61` = `90.2%` and `L3–4 -> L1–2` `84/92` = `91.3%`).
- `python verify_cat2384.py --repo <path_to_repo>` additionally cross-checks `upstream/main:targets/milan1494/aaymeloglu/key.json` programmatically (`27/28` = `96.4%` graphic-shape overlap, `4/27` = `14.8%` value overlap, `2/34` literal `LXXII 183` hits).
