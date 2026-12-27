# Report: Catalogue #2228 — Jónás Mednyánszky to János Kemény (Vienna, 16 July 1655; `Láng C.Medny.01`, System `T.Med.01`)

**Attribution:** Google Gemini (via Google Antigravity)
**License:** MIT License (scoped to original transcriptions, key table, verification script, report, and analytical commentary; see `LICENSE`).

---

## 1. Executive Summary & Prior-Work Status

**Catalogue #2228** records a 35-number cipher passage inside a Hungarian-Latin diplomatic letter from **Jónás Mednyánszky** (Vienna agent of Prince György II Rákóczi of Transylvania) to **János Kemény** (future Prince of Transylvania), dated **Vienna, 16 July 1655**.

A strict prior-work sweep establishes the exact publication status of both the text and its solution:

1. **Printed ciphertext without key (1871):** First edited by Károly P. Szathmáry in *Magyar Történelmi Tár* II/6 (= vol. XVIII, 1871), no. XLVIII, pp. 86–89 (cipher passage on p. 87; editor's footnote: *"Titkos jegyek, melyeknek kulcsa — fájdalom — nincs meg"* — "secret signs whose key, alas, is missing").
2. **Catalogued as unresolved (2015–2018):** Benedek Láng, *Titkosírás a kora újkori Magyarországon* (MTA doctoral thesis, 2015), p. 79 n. 37 (*"máig sincsenek feloldva"*), p. 197 (`T.Med.01` key entry), and p. 270 (`C.Medny.01`, *"megfejtetlen"*); reiterated in Láng, *Real Life Cryptology* (Amsterdam, 2018), p. 199.
3. **Surviving archival key online in DECODE:** The original key sheets survive in the Mednyánszky family archive, `MNL OL P 497`, 3. csomó, *Kulcsok II. Rákóczy György és Mednyánszky Jónás levelezéséhez*, fols. 13, 5, 2, 4 (`T.Med.01`), and are photographed in **DECODE as `R488` (fol. 13), `R485` (fol. 5), `R487` (fol. 2), and `R486` (fol. 4)**.
4. **Initial `cyphersolver` key-family identification (6 Nov 2026, PR #342):** Brice Dudout verified the 35 printed numbers on Google Books PA87, linked `#2228` to Láng's `T.Med.01`, read `192 = Palatinus` and `194 = Primas` from Láng p. 197, and hypothesized `uralkodni fog` / `uralkodik` for the two `60 150 [33/34] 118 ...` runs.
5. **Prior full published solution (14 Nov 2026):** **Mark Vladimir Prizmic** published the complete `35/35` decipherment in his Hungarian preprint deposited on Zenodo and GitHub ([`markprizmic1-source/preprints`](https://github.com/markprizmic1-source/preprints/blob/main/2026-11-14_Mednyanszky-Jonas-rejtjeles-levelreszlete-Kemeny-Janosnak-Becs-1655-ju/Prizmic_Mednyanszky_1655_preprint_v2.pdf), *"Mednyánszky Jónás rejtjeles levélrészlete Kemény Jánosnak (Bécs, 1655. július 16.). A titkos szöveg megfejtése és a levél újraközlése"*, 14 November 2026, CC BY 4.0). Prizmic verified all used key values directly on the DECODE photograph `R488` (`IMG_R488_I3680_P1`), corrected two DECODE transcription errors (`105–109 = ha..hu`, not `ka..ku`; `155–159 = long-s sa..su`, not `fa..fu`), confirmed that the 24-letter alphabet omits `j` and `w` (keeping `u` and `v` distinct), and reprinted the letter with the complete solution.

**Classification of this packet:** Because both the printed ciphertext (1871) and the full `35/35` decipherment (Prizmic, 14 Nov 2026) are already published while Catalogue `#2228` remains open in `dbourdeau/cyphersolver` (`catalogue.json`), this packet is submitted strictly as an **independent verification, algebraic formalization, and catalogue closure/reconciliation package**, crediting Mark Vladimir Prizmic with the **prior solution** and Brice Dudout with the initial `T.Med.01` catalogue identification.

---

## 2. Primary Source Verification & Checksums

Both primary PDFs were downloaded from the Hungarian Academy of Sciences repositories (MTA REAL-J and REAL-D) and visually inspected:

| File | Bytes | SHA-256 | Source |
|---|---:|---|---|
| `MagyarTortenelmiTar_1871_18_2_06.pdf` | 15,423,614 | `26af571fab6ec803180a0f4b261d224b8ec259b9319919dabb030edba09f9f95` | `https://real-j.mtak.hu/4075/1/MagyarTortenelmiTar_1871_18_2_06.pdf` (printed pp. 86–89 = PDF pp. 96–99) |
| `dc_758_13_doktori_mu.pdf` | 17,783,895 | `b36e1e5d2ae14b429e0d678baf66f8406a8a0443f45f94abcd41ef4217c4d094` | `https://real-d.mtak.hu/922/7/dc_758_13_doktori_mu.pdf` (Láng 2015, pp. 46, 50–51, 61, 79, 197, 270–272) |

Visual inspection of printed pp. 86, 87, 88, and 89 confirms that p. 87 (PDF p. 97) contains the sole cipher passage in the letter (exactly **35 numeric groups** across 6 runs, correcting the vetting estimate of "about 38 number groups"):

- Line 23: `miatta. Az 194 mindeneken ; 192 csak az 131. 126. 54. 156.`
- Line 24: `101. 39. 60. 150. 33. 118. 12. 132 fog, mivel ezt az 105. 160.` *(note: no period follows `132` before `fog`)*
- Line 25: `34. 125. 158. 31. csak 83. 40. 161. 36. 130. 33. 122. 4. 31.*)`
- Line 26: `és csak amahoz ragaszkodnak, látván hogy ezen is amaz`
- Line 27: `60. 150. 34. 118. 87. 32. Urunknál levő clavisból Nagysága`
- Line 28: `ezeket megértheti.`
- Footnote: `*) Titkos jegyek, melyeknek kulcsa — fájdalom — nincs meg.`

---

## 3. Exact Algebraic Structure of `T.Med.01`

As confirmed on `MNL OL P 497, 3. cs., fol. 13` (`DECODE R488`, Prizmic 2026 p. 2) and partially described in Láng (2015, p. 197), `T.Med.01` is a regular closed-form homophonic-syllabic nomenclator built over the **24-letter alphabet omitting `J` and `W`** (`U` and `V` distinct):

`ALPHA = [A, B, C, D, E, F, G, H, I, K, L, M, N, O, P, Q, R, S, T, U, V, X, Y, Z]` (indices `i = 0..23`).

1. **Single-letter homophones (`3..74`, 3 consecutive integers per letter):**
   `letter(i) = {3 + 3i, 4 + 3i, 5 + 3i}` for `i = 0..23`.
   - Examples: `a = 3, 4, 5`; `b = 6, 7, 8`; `d = 12, 13, 14`; `e = 15, 16, 17`; `k = 30, 31, 32`; `l = 33, 34, 35`; `m = 36, 37, 38`; `n = 39, 40, 41`; `s = 54, 55, 56`; `u = 60, 61, 62`; `v = 63, 64, 65`; `z = 72, 73, 74`.
2. **Syllabary (`75..189`, 5 vowels `A, E, I, O, U` per row for `i = 1..23`, `B..Z`, including vowel-headed rows `E, I, O, U`):**
   `syllable(i, v) = 70 + 5i + v` for `i = 1..23`, `v = 0..4`.
   - Row `i = 1` (`B`): `75..79 = ba, be, bi, bo, bu`; Row `i = 2` (`C`): `80..84 = ca..cu`; Row `i = 3` (`D`): `85..89 = da..du`; ...; Row `i = 6` (`G`): `100..104 = ga..gu`; Row `i = 7` (`H`): `105..109 = ha..hu`; Row `i = 9` (`K`): `115..119 = ka..ku`; Row `i = 10` (`L`): `120..124 = la..lu`; Row `i = 11` (`M`): `125..129 = ma..mu`; Row `i = 12` (`N`): `130..134 = na..nu`; Row `i = 16` (`R`): `150..154 = ra..ru`; Row `i = 17` (`S`): `155..159 = sa..su`; Row `i = 18` (`T`): `160..164 = ta..tu`; ...; Row `i = 23` (`Z`): `185..189 = za..zu`.
   - Crucially, the formula places `105–109` on row `H` (`ha..hu`, confirming `105 = ha` in `hatalmasok`) and `155–159` on row `S` (`sa..su`, confirming `156 = se` in `nemességen` and `158 = so` in `hatalmasok`), independently corroborating Prizmic's two corrections to the DECODE transcription of `R488` (`ha` misread as `ka`, long-`s` `sa` misread as `fa`).
3. **Nomenclator (`191+`):** `191 = Rex Hung./Király`, `192 = Palatinus`, `193 = Judex curiae`, `194 = Primas`, `204 = Svecus`, `294 = Papista`, `346 = Moldavia`, `347 = Transalpina`, `366 = Russia`; nulls `217, 257, 272`.

**Active Key Hygiene (`key.tsv`):** In accordance with strict attestation hygiene, all unused generalized rows of `T.Med.01` are omitted from `key.tsv`. Only the **29 active codes** occurring `>= 1×` in `#2228` appear in `key.tsv` (`0` zero-occurrence entries):
- **Attestation split:** `29` active entries = **`6` attested `>= 2×`** (`12` tokens: `31=k`, `33=l`, `34=l`, `60=u`, `118=ko`, `150=ra`, each `2×`) + **`23` singletons (`1×`, `23` tokens)** = **`35/35` tokens**.
- **By type:** `11` single letters (`15` tokens), `16` syllables across 11 consonant rows `c, d, g, h, k, l, m, n, r, s, t` (`18` tokens), `2` nomenclator entries (`2` tokens).

---

## 4. Token-by-Token Decode & Historical Context

| Run | Code Sequence | Raw Decode | Hungarian Reading | Notes |
|---|---|---|---|---|
| `R1` | `194` | `Primas` | Primás | György Lippay (1600–1666), Archbishop of Esztergom (1642–1666) |
| `R2` | `192` | `Palatinus` | Palatinus | Ferenc Wesselényi (1605–1667), elected Palatine on 15 March 1655 |
| `R3` | `131 126 54 156 101 39 60 150 33 118 12 132` | `ne-me-s-se-ge-n-u-ra-l-ko-d-ni` | nemességen uralkodni | Followed by clear `fog` ("will rule over the nobility") |
| `R4` | `105 160 34 125 158 31` | `ha-ta-l-ma-so-k` | hatalmasok | "the magnates / powerful lords" |
| `R5` | `83 40 161 36 130 33 122 4 31` | `co-n-te-m-na-l-li-a-k` | contemnálják | 17th-c. Hungarian-Latin orthography *contemnalliak* ("despise") |
| `R6` | `60 150 34 118 87 32` | `u-ra-l-ko-di-k` | uralkodik | "rules" (note homophone alternation `33`/`34` for `l`, `31`/`32` for `k`) |

**Historical context (1655 Pozsony Diet):** Immediately before the cipher passage, Mednyánszky complains to Kemény about the outcome of the 1655 Pozsony Diet (which closed on 3 July 1655 after the coronation of Leopold I on 27 June and the election of Ferenc Wesselényi as Palatine on 15 March). The estates had feared the Habsburg court's plan to leave the palatinate vacant under Archbishop Lippay as royal governor (*locumtenentia*), yet Mednyánszky writes in clear text that *"now it is not even locumtenentia, but the clergy that rules"* (*"most már nem is locumtenentia, hanem a papság uralkodik"*). The enciphered sentence sharpens this verdict: Lippay (the Primate) rules over all, while Wesselényi (the Palatine) will command only the lesser nobility because the magnates despise him and align with the archbishop, seeing that Lippay dominates Wesselényi as well. Mednyánszky then explicitly reminds Kemény: *"Urunknál levő clavisból Nagysága ezeket megértheti"* ("Your Lordship can understand these from the key held by our Lord [Prince György II Rákóczi]").

---

## 5. Statistical Null Control (`verify_cat2228.py`)

Even though `T.Med.01` is externally anchored by surviving archival key sheets (`DECODE R488`), we verify the quantitative signal of the 16-syllable match independently of the nomenclator (`192`, `194`):

- **Test design:** Fix the 3-homophone single-letter alphabet (`3..74`) and uniformly permute the 23 syllabary rows (`B..Z`) across `10,000` seeded random trials (`seed = 2228`), scoring the five decoded Hungarian words (`nemessegen`, `uralkodni`, `hatalmasok`, `contemnalliak`, `uralkodik`) by mean log10 probability of boundary character trigrams (`^w$`) built strictly from `cyphersolver`'s Hungarian lexicon (`hu.json.gz`, `7,110` words — **0 of the 7 decoded words appear in `hu.json.gz`**, ensuring 100% out-of-sample evaluation).
- **Standalone embedded top-900 trigrams (`verify_cat2228.py`):**
  - True `T.Med.01` key: **`-3.6825`**
  - Null distribution (10,000 permutations): mean **`-4.8726`**, std **`0.2131`**, max **`-4.0468`**
  - Result: **`z = +5.58`**, **`0/10,000` beats (`p < 10⁻⁴`)**
- **Full 3,337 boundary trigrams cross-check:**
  - True `T.Med.01` key: **`-3.3498`**
  - Null distribution (10,000 permutations): mean **`-4.3512`**, std **`0.2255`**, max **`-3.5842`**
  - Result: **`z = +4.44`**, **`0/10,000` beats (`p < 10⁻⁴`)**

---

## 6. Offline Follow-Up Targets in `T.Med.01`

As noted in Láng (2015, pp. 270, 272) and Prizmic (2026, p. 3), additional letters in the same `T.Med.01` system survive in Budapest (`MNL OL E 190`, Archivum familiae Rákóczi):
- `C.Rag.09–14` (43. doboz, 1655): six letters in `T.Med.01` with contemporary interlinear decipherments.
- `C.Rag.16` (44. doboz, 5. tétel, no. 886, ca. 1658): undeciphered letter in `T.Med.01`.
