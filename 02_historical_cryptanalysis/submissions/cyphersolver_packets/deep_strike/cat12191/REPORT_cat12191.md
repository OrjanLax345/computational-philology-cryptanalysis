# Catalogue #12191 — Full Decipherment of R. Carrillo Telegram to Gen. José Ceballos (29 September 1876)

- **Catalogue ID:** 12191
- **Title:** R. Carrillo, Mexico City, to General José Ceballos, Guadalajara, telegram with cipher words, 29 September 1876
- **Repository / Shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/10831, PDF pp. 634–635 (folios 564 / 541)
- **Primary Source PDF:** `SEDENA_AH_XI_481_4_10831.pdf` (1,178 pages, 532,789,756 bytes, SHA-256 `86deea7c0bc499b571a6b03e334dd2c30cd082cc6711a686bf32b2d3d080666d`)
- **Verdict:** **`FULL_BREAK`** (**37/37 tokens = 100.0% decoded**, 17 active key entries: 10 attested ≥2× + 7 singletons, 0 unresolved tokens, 0 contradictions)
- **Attribution:** Google Gemini (via Google Antigravity)
- **License:** MIT License (see `LICENSE`; applies solely to original software, tables, transcriptions, and documentation authored here)

---

## 1. Executive Summary

All four cipher passages in Deputy Remigio Carrillo's 29 September 1876 telegram from Mexico City to General José Ceballos in Guadalajara (AHSEDENA `XI/481.4/10831`, PDF pp. 634–635) are completely deciphered (**37/37 tokens = 100.0%**, zero contradictions).

The cipher is a Spanish monoalphabetic substitution combining single lowercase letters (including `ñ` and the connected double-v glyph `vv` = `u`) with **three sequential 2-sign vowel tokens** (`1b = a`, `d2 = e`, `n3 = i`; completing the five Spanish vowels alongside `ñ = o` and `vv = u`).

| Passage | PDF Location | Raw Ink Cipher | Tokenized Stream (37 tokens) | Decoded Output | Spaced Spanish |
|---|---|---|---|---|---|
| **seg 0** | p. 634, ll. 11–13 | `c1Bj1bhpñoAjñzñon3rtpvvon3ld2` | `c 1B j 1b h p ñ o A j ñ z ñ o n3 r t p vv o n3 l d2` (23) | `matarlosatodosinclusive` | **`matarlos a todos inclusive`** |
| **seg 1** | p. 634, l. 13 | `R1blb` | `R 1b l b` (4) | `nava` | **`Nava`** |
| **seg 2** | p. 634, l. 13 | `ip1br` | `i p 1b r` (4) | `plan` | **`plan`** |
| **seg 3** | p. 635, ll. 1–2 | `hñc1brñ` | `h ñ c 1b r ñ` (6) | `romano` | **`Romano`** |

### Full In-Context Reading (Clear Ink + Deciphered Passages)

> *"Perez ha comunicado sumision de todas gavillas de Tepic. = Asi asegura mas confianza del Gob.º. Amigos preferidos aconsejan á Escobedo política opuesta á indicaciones de Ud. = Propuso Morelos se autorice ampliamente á Perez y se nombre Romano Jefe de fuerza federal, tambien propuso se reuna capciosamente á todos Jefes de 24 y **`matarlos a todos inclusive`**. = **`Nava`**. Cupo [prob. Cuyo] **`plan`** a realizar 26. = Morelos compromete se buen exito dice que **`Romano`** ejecutará idea Romero Rubio. = Escribele á Ud hoy dandole estensas esplicaciones."*

*(Clear-text continuation on p. 635 reports the defeat of rebels in Chihuahua, the capture of Donato Guerra, opposition deputies requesting pardon in Congress, and asks whether payment orders were received through Híjar; signed `R Carrillo`.)*

### English Translation of the Ciphered Section

> *"Perez has reported the submission of all armed bands of Tepic. = Thus he secures greater confidence from the Government. Favored friends advise Escobedo on a policy contrary to your recommendations. = Morelos proposed that Perez be given broad authority and that Romano be appointed commander of the federal force; he also proposed deceitfully assembling all commanders of the 24th [or code 24] and **killing them all, including** = **Nava**, whose [ink: Cupo] **plan** is to be carried out on the 26th [or by the 26th]. = Morelos vouches for its success [and] says that **Romano** will execute Romero Rubio's idea. = He is writing to you today giving extensive explanations."*

*(Disclosure: Clear-text text on pp. 634–635 names the sender, recipient, date, and historical figures, and the foot of p. 634 preserves a faint pencil gloss; this decipherment is ciphertext-only with respect to external key sheets, as no key sheet was found in the volume.)*

---

## 2. Independent Verification & Converging Proofs

1. **Same-page clear ink anchor (`Romano`):** Four lines above `seg 0` on PDF p. 634, clear ink reads *"y se nombre **Romano** Jefe de fuerza federal"*, directly matching `seg 3` (`h ñ c 1b r ñ` → `romano`) and locking `h=r, ñ=o, c=m, 1b=a, r=n`.
2. **Contrast-enhanced faint pencil gloss (foot of PDF p. 634):** Local background-subtraction enhancement of the faint graphite annotation at the bottom edge of p. 634 reveals **`nava  [mylo/cuyo?]  plan á realizar ...`**, independently anchoring both `seg 2` (`i p 1b r` → `plan`) and `seg 1` (`R 1b l b` → `Nava`). The second pencil word remains too faint for certain reading and is not used as a key constraint.
3. **Lexical & structural uniqueness of `inclusive` (`n3 r t p vv o n3 l d2`):**
   - With `r=n`, `p=l`, `o=s` already locked by `matarlos a todos`, `plan`, and `Romano`, and with `n3` repeating at positions 0 and 6, the 9-token sequence `n3 r t p vv o n3 l d2` is fixed to `X n _ l _ s X _ _` (5 distinct unused Spanish letters).
   - Across the Spanish lexicon (tested over 30,520 words plus exhaustive multi-word segmentations under strict bijection), **`inclusive`** is the unique coherent Spanish solution.
   - Without assuming digit order in advance, the three 2-sign vowel tokens decode in **exact alphabetical vowel order**: **`1b = a` (1), `d2 = e` (2), `n3 = i` (3)** — completing all five Spanish vowels alongside `ñ = o` and `vv = u`.
   - Crucially, `inclusive` independently forces **`l = v`**, which cross-locks directly into `seg 1` (`R 1b l b` → `N a v a`, with `R` = capital of `r = n`).
4. **Independent confirmation of actors in companion dispatches of the same volume (`SEDENA_AH_XI_481_4_10831.pdf`):**
   - **PDF p. 878 (23 September 1876 — 6 days earlier):** Ceballos's draft (originally headed `C. Diputado Remigio Carrillo = México`, altered to `Ministro de Guerra`) states *"contando con ofrecimiento del **Cor.l Nava** i fuerzas auxiliares"* and warns *"que ó el Sr. **Perez** engaña al Gob.no ó aquel es engañado por Lerma"*.
   - **PDF p. 639 (20 October 1876):** Ceballos writes to the Minister of War discussing **`Coronel Romano`**, **`Cor. Nava`**, and **`Pérez`** together in Tepic (*"Cor. Nava retiró las suyas... conviene dejarla confiada á Nava i Bueno"*).
   - **PDF p. 890 (16 September 1876):** Remigio Carrillo reports to Ceballos that **`Morelos`** arrived in Mexico City (*"Ayer llegaron Magaña y Morelos sin novedad"*).
   - **PDF p. 691 (16 October 1876):** Ceballos addresses **`C. Diputado Remigio Carrillo`**, confirming the sender's full identity and referring to the numbered **`25 Batallon`** (similarly, **PDF p. 630**, 6 Oct 1876, refers to federal battalions **`21.º y 23.º`** marching from Tepic to Guadalajara, contextualizing numbered federal units alongside possible numeric code references such as those on **PDF p. 689**).

---

## 3. Complete Active Key Table (`cat12191_key.tsv`)

**Attestation split:** `17` active entries = **`10` attested ≥2×** + **`7` singletons (`1×`)** — zero `0`-occurrence entries, zero collisions, zero contradictions, covering 15 distinct Spanish plaintext letters (all 5 vowels + 10 consonants).

| Cipher | Plain | Count | Tier | Evidence |
|---|---|---|---|---|
| `1b` | `a` | 5 | core | `c[1B]j[1b]hpño`=matarlos; `R[1b]lb`=Nava; `ip[1b]r`=plan; `hñc[1b]rñ`=Romano (includes capital `1B` in seg 0) |
| `ñ` | `o` | 5 | core | `hp[ñ]o`=matarlos; `Aj[ñ]z[ñ]o`=todos; `h[ñ]c1br[ñ]`=Romano |
| `r` | `n` | 4 | core | `n3[r]tpvvon3ld2`=inclusive; `[R]1blb`=Nava; `ip1b[r]`=plan; `hñc1b[r]ñ`=Romano (includes capital `R`=`N` in seg 1) |
| `p` | `l` | 3 | core | `h[p]ño`=matarlos; `n3rt[p]vvon3ld2`=inclusive; `i[p]1br`=plan |
| `o` | `s` | 3 | core | `hpñ[o]`=matarlos; `Ajñzñ[o]`=todos; `n3rtpvv[o]n3ld2`=inclusive |
| `c` | `m` | 2 | core | `[c]1Bj1bhpño`=matarlos; `hñ[c]1brñ`=Romano |
| `h` | `r` | 2 | core | `[h]pño`=matarlos; `[h]ñc1brñ`=Romano |
| `j` | `t` | 2 | core | `c1B[j]1bhpño`=matarlos; `A[j]ñzño`=todos |
| `l` | `v` | 2 | core | `n3rtpvvon3[l]d2`=inclusive; `R1b[l]b`=Nava |
| `n3` | `i` | 2 | core | `[n3]rtpvvo[n3]ld2`=inclusive |
| `A` | `a` | 1 | singleton | `[A]jñzño`=a todos (capital clear Spanish preposition `a` or capital homophone) |
| `b` | `a` | 1 | singleton | `R1bl[b]`=Nava (raw ink final `b`: clerk omission of `1` in `l[1]b` after tall `l`, or shorthand for `1b=a`) |
| `d2` | `e` | 1 | singleton | `n3rtpvvon3l[d2]`=inclusive |
| `i` | `p` | 1 | singleton | `[i]p1br`=plan |
| `t` | `c` | 1 | singleton | `n3r[t]pvvon3ld2`=inclusive |
| `vv` | `u` | 1 | singleton | `n3rtp[vv]on3ld2`=inclusive (single connected double-v / cursive `w` glyph) |
| `z` | `d` | 1 | singleton | `Ajñ[z]ño`=todos |

---

## 4. Paleographic & Clerk-Slip Verification

Side-by-side high-resolution native-JPEG crops of PDF p. 634 (`1270×1779` native scan) established every contested glyph against clear-text exemplars written by the same clerk on the same page:

1. **`t` (not `1`) in `n 3 r t p vv o n` (p. 634, l. 12):** Carries a prominent horizontal crossbar matching clear-text `t` in `tambien` (p. 634, l. 9) and completely distinct from the uncrossed digit `1` in `1B`, `1b` (5×). This corrects the catalogue transcription's `1`. The small dark dot above the right shoulder of `r` is a stray ink speck / pen blot directly beneath the preceding line's `1`, not a letter `i`.
2. **Connected `vv` (`w`) = `u` (p. 634, l. 12):** Written without pen lift as a single connected double-v glyph (`vv`, matching doubled `v` of `gavillas` on p. 634, l. 2), whereas every other cipher sign in the telegram is separated by wide horizontal spacing. This proves `vv` is a single cipher token (`u`), not a doubled plaintext letter.
3. **Raw-ink `R 1 b l b` (p. 634, l. 13):** Preserved verbatim without silent editorial repair. Ornate capital `R` matches `R` in clear `Romano` (l. 8), encoding capital `N` (uppercase of `r = n`); tall looped `l` matches `l` in `3 l d 2` (`v`). The final `b` lacks a preceding `1`, representing either a telegraphist/copyist haplography omission after tall looped `l` (`l[1]b` → `lb`) or shorthand `b = a`.
4. **Clear-text `Cupo` (p. 634, l. 13):** The ink literally reads `Cupo` (with a heavily inked initial `C`), a 1-letter telegraphist/copyist slip for **`Cuyo`** (*"Cuyo plan a realizar 26"*). Preserved verbatim in the transcription.

---

## 5. Archival Volume Sweep & Cross-Target Key Tests

- **Full 1,178-page sweep of `SEDENA_AH_XI_481_4_10831.pdf`:** Located 20+ Remigio Carrillo telegrams (pp. 606, 623–624, 634–635, 642, 650, 652, 658, 672, 691, 873–874, 878–879, 881, 890, 903, 907, 911, 917–918, 927); Cat #12191 (pp. 634–635) is the sole ciphered telegram from Carrillo in the volume. Other cipher telegrams in the same volume (Escobedo pure-letter ciphers on pp. 665, 667, 670–671, 677, 682–683; Ceballos hyphenated letter-digit cipher on p. 689; Navarro/Lomelí ciphers on pp. 718, 744–745; Acosta cipher+clear on p. 248) use distinct cipher tables.
- **Cross-test on Catalogue #12192** (Eduardo Devaux, 3 Nov 1876, AHSEDENA `XI/481.4/11636`, p. 331, 48 tokens): **NEGATIVE** — applying the complete 17-entry Cat #12191 key (forward: 14/48 token matches; inverse: 17/48 matches) yields non-Spanish strings. Cat #12192 uses digits `4, 5, 7, 8` and lacks `1b`/`d2`/`n3`/`vv`.
- **Cross-test on Catalogue #12190** (José Vargas, 23 Oct 1876, AHSEDENA `XI/481.4/11356`, p. 41, 46 tokens): **NEGATIVE** (7/46 forward matches, non-Spanish output).

---

## 6. Reproduction

```bash
python -B replay_cat12191.py
python -B verify_cat12191.py
```
