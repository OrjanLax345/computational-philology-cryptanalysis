# Epigraphic, Phonotactic, and Combinatorial Audit of Baglergaten Cattle Rib N A219 (Tønsberg)

**Catalogue ID:** `cat3893`  
**Object:** Cattle rib (`N A219`), excavated at Baglergaten 2/4, Tønsberg, Norway; archaeological date `1250–1300` (Gosling 1989: 187, cited in Nordby 2018: 311)  
**Verdict:** **`TRAFFIC_CARD_ONLY`** — First-hand drawing audit reconciling **three** directly verified internal inconsistencies in Nordby (2018), exact *jǫtunvillur meiri* and *minni* verification, phonotactic impossibility proof for Nordby's p. 311 correction reading (`0/839,808` strings with consonant run `≤ 3`), and quantitative ambiguity proof (`19.68–26.26` bits) showing why short right-half phrase collisions cannot establish a connected Old Norse reading.  
**License:** MIT License (see `LICENSE`). Assisted by Google Gemini (via Google Antigravity).

---

## 1. Sources and Checksums

- **Primary Edition (Autopsy, Drawing & *jǫtunvillur* Tables):** Nordby, K. Jonas. 2018. *Lønnruner. Kryptografi i runeinnskrifter fra vikingtid og middelalder*. PhD dissertation, University of Oslo (pp. 135–138, Fig. 40; pp. 145–146, Fig. 49; pp. 148, 243, 311).
  - File: `Nordby_2018_Lonnruner.pdf` (`29,412,566` bytes)
  - SHA-256: `bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0`
- **Runor Database Record:** `N A219` (Samnordisk runtextdatabas / *Riksantikvarieämbetet*), Baglergaten 2/4, Tønsberg.
  - File: `runor_A219.html` (`126,196` bytes)
  - SHA-256: `ef016f5037aa87a62cc0ce3aec65a725baf3bb05af08f93a0a58614d673aebda`
  - Source URL: `https://runor.raa.se/inscription?id=0c75daa8-e7bb-49e5-965d-1b99715adc4e`

*Prior-work & scope note:* This audit checks Nordby's published 2018 drawing and *jǫtunvillur* analysis against the Runor database record. Raw PDF/HTML downloads and high-resolution renders were inspected locally only and are excluded from this repository packet.

---

## 2. Visual Epigraphy & Three Internal Discrepancies in Nordby (2018)

High-resolution crops (600 DPI) of the drawing by Johnny Kreutz and K. Jonas Nordby (`Nordby 2018: 311` / `Fig. 49, p. 146`) were inspected firsthand. Full rune-by-rune coordinates (`r01–r18`) live in `cat3893_groups.tsv`.

- **Transliteration comparison:**
  - Nordby (2018: 311): `ssþlrþnr[<m]þ[<r]ssṛænissk`
  - Nordby (2018: 146, Fig. 49): `ssþlrþnr[<m]r[<þ]ssrænissk`
  - Runor (`runor_A219.html`): `ssþlrþnmrr(s)sræni(s)(s)k` *(translation blank)*
- **Physical observations verified on the 600 DPI drawing:**
  - All six `s`-runes (`r.1–2`, `r.10–11`, `r.16–17`) are short-twig vertical staves stopping above the lower longitudinal furrow/damage edge, visually separating them from the full-height staves.
  - Open angular `r` (detached mid-stave) appears at `r.5`, `r.8`, and `r.12` (the branch of `r.12` stands unusually far from the main stave).
  - **`r.8` (`r[<m]` / `m͡r`):** Visibly combines an upper `m` fork with an open `r` branch on the right — supporting Nordby's reading of a correction between plaintext `m` (*maðr*) and its *jǫtunvillur meiri* substitute `r`.
  - **`r.9` (`þ[<r]` vs `r[<þ]`):** Visibly shows a curved upper pocket closing into the stave mid-height **plus** a straight lower diagonal leg extending down-right (unlike plain `þ` at `r.3`, `r.6`, whose lower bow returns vertically to the stave). Both overwriting directions are therefore graphically plausible on the drawing alone.
  - **`r.13` (`æ`), `r.15` (undotted `i`), and `r.18` (`k`):** None show correction marks. Two faint casual ticks sit above `r.15–16` (omitted in drawing, noted p. 311) and `r.17–18` (visible top-right tick in drawing).

### Directly Verified Internal Discrepancies in Nordby (2018)

| ID | Location | Discrepancy |
| :--- | :--- | :--- |
| **`NB1`** | p. 138 vs pp. 145, 311 | p. 138 erroneously lists `*A219` as excavated in *"Gamlebyen i Oslo"*; pp. 145, 311, Runor, and Gosling (1989: 187) all place it at **Baglergaten 2/4, Tønsberg**. |
| **`NB2`** | p. 146 (Fig. 49) vs p. 311 | p. 146 reads `r.9` as **`r[<þ]`** (`þ` corrected to `r`, placing `r.9` in the 6-value `{u, a, t, m, l, R}` set); p. 311 reverses to **`þ[<r]`** (open `r` corrected to `þ`, locking `r.9 = 'r'`). |
| **`NB3`** | p. 311 prose vs table | p. 311 prose writes that the corrections indicate plaintext **`‘m’` and `‘þ’`**, whereas the p. 311 interlinear table and cluster line (`'{r,n} {k,b}mr'`) correctly give plaintext **`‘m’` (from `r[<m]`) and `‘r’` (from `þ[<r]`)**. |

---

## 3. Attested *Jǫtunvillur* Framework (No Ad-Hoc Grids)

`replay_cat3893.py` implements **only** the *jǫtunvillur meiri* and *jǫtunvillur minni* substitution tables documented in Nordby (2018: 137, Fig. 40; derived from the final rune of each Younger Futhark rune-name), verifying programmatically that the inverse mapping equals the exact transpose of the 16-entry forward table:

- ***Jǫtunvillur meiri* ciphertext alphabet:** `{e, l, n, r, s, þ}`
  - `e` (or undotted `i` for *stunginn íss*) → `{f}`; `l` → `{h, s}`; `n` → `{k, b}`; `þ` → `{r, n}`; `s` → `{þ, o, i}`; `r` → `{u, a, t, m, l, R}`.
  - Strictly outside *meiri* in `A219`: **`r.13 = æ`** and **`r.18 = k`** (plus `r.8` base rune `m` before correction; Nordby treats `æ` and `k` as clear-text).
- ***Jǫtunvillur minni* ciphertext alphabet:** `{l, r, s, þ}`
  - `A219` contains **`5` distinct characters (`6` tokens counting base `r.8=m`, or `5` tokens excluding it)** outside *minni*: `r.7=n`, `r.8=m`, `r.13=æ`, `r.14=n`, `r.15=i`, `r.18=k`. ***Jǫtunvillur minni* is therefore structurally ruled out** for the whole inscription.

---

## 4. Exhaustive Combinatorial, Phonotactic & Negative-Control Analysis

All counts below are reproduced exactly in `cat3893_verified.json` (`replay_cat3893.py`). Vowels are `{a, i, o, u, æ}`:

| Model (`jǫtunvillur meiri`) | Total Strings | Bits of Ambiguity | Left Half `r.1–9` (`max_cons ≤ 2`) | Left Half `r.1–9` (`max_cons ≤ 3`) | Right Half `r.10–18` (`max_cons ≤ 2`) | Right Half `r.10–18` (`max_cons ≤ 3`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **`M1` (Nordby p. 311:** `r.8=m, r.9=r, r.15=f`) | 839,808 | 19.68 | **0** / 864 | **0** / 864 | 600 / 972 | 864 / 972 |
| **`M2` (Nordby p. 146:** `r.8=m, r.9∈{u..R}, r.15=f`) | 5,038,848 | 22.26 | **0** / 5,184 | 512 / 5,184 | 600 / 972 | 864 / 972 |
| **`M3` (`p. 311` + `r.15∈{f, i}`)** | 1,679,616 | 20.68 | **0** / 864 | **0** / 864 | 1,400 / 1,944 | 1,836 / 1,944 |
| **`M4` (unconstrained:** `r.8∈{u..R}, r.9∈{u..R,r,n}, r.15∈{f,i}`) | 80,621,568 | 26.26 | 3,072 / 41,472 | 6,144 / 41,472 | 1,400 / 1,944 | 1,836 / 1,944 |

### Key Structural Findings

1. **Exact phonotactic barrier in `M1` (`p. 311`):** Locking `r.8='m'` and `r.9='r'` forces **`r.6–9 ∈ {nbmr, nkmr, rbmr, rkmr}`** — four consecutive consonants with **`0/864`** left-half decodings having max consonant run `≤ 3`. No valid Old Norse word boundary resolves `-bmr` or `-kmr`.
2. **Even `M2` (`p. 146`, `r.9 = r[<þ]`) collapses to 8 awkward boundary clusters:** Requiring a vowel at `r.9` narrows `r.6–9` to **`{nbma, nbmu, nkma, nkmu, rbma, rbmu, rkma, rkmu}`** (`0/5,184` with `max_cons ≤ 2`; `512/5,184` with `max_cons ≤ 3`), forcing a word boundary strictly between `r.7` and `r.8` (`{-rk, -nk, -rb, -nb} | {ma-, mu-}`) because neither `km-` nor `bm-` is a legal Old Norse onset.
3. **Why right-half fragments (`r.12–18`) prove nothing:**
   - With `r.15='f'` (Nordby p. 311's undotted `e→f` mapping), **`r.12–15`** yields **`0`** words in our curated test set (`{læki, mæki, tæki}`).
   - Only if `r.15` is left unencrypted as clear-text **`i`** (joining `r.13=æ` and `r.18=k` as clear-text exceptions!) do **`108`** `r.12–18` candidates happen to produce short two-word pairs like `læki þik` (*lækr* dat. 'stream'), `mæki þik` (*mækir* 'sword'), or `tæki þik` (*taka* 3sg. pret. subj. 'would take thee') — **completely disconnected** from the intractable `r.1–11` cluster across a **`19.7–26.3`-bit** search space (`839,808` to `80,621,568` strings).
4. **Shift / reversal controls:** All `15` Younger Futhark Caesar shifts (`+1..+15`) and Atbash (`kkmutmiþmkktæinkks` / `skkniætkkmþimtumkk`) produce zero coherent Old Norse sequences (listed verbatim in `cat3893_verified.json`).

---

## 5. Conclusions

1. **Three Verifiable Edition Findings:** `NB1` (p. 138 Oslo vs Tønsberg slip), `NB2` (p. 146 `r[<þ]` vs p. 311 `þ[<r]` contradiction on `r.9`), and `NB3` (p. 311 prose `'þ'` slip vs table/cluster `'r'`).
2. **Why `TRAFFIC_CARD_ONLY`:** *Jǫtunvillur minni* is ruled out (`5` chars / `5–6` tokens outside `{l, r, s, þ}`), *jǫtunvillur meiri* already leaves `r.13=æ` and `r.18=k` outside its ciphertext alphabet, Nordby's p. 311 locked reading yields `0/864` left-half decodings with consonant run `≤ 3`, and even the relaxed `p. 146` / unconstrained readings span `22.26–26.26` bits with severe `r.6–9` phonotactic friction. Without a high-resolution photograph of `N A219` (to resolve `r.8`, `r.9`, and `r.12` stroke order) or a secure independent key constraint, no connected Old Norse decipherment can be supported.
