# Catalogue #2228: Independent verification & reconciliation of Jónás Mednyánszky to János Kemény (16 July 1655, `T.Med.01`, 35/35 tokens; prior solution by Mark Vladimir Prizmic, 14 Nov 2026)

- **Catalogue entry:** `#2228` — Jónás Mednyánszky to János Kemény, Vienna, 16 July 1655 (`Láng C.Medny.01`)
- **Printed source:** P. Szathmáry Károly (ed.), *A gyerőmonostori B. Kemény-család idősb, fejedelmi ágának Okmánytára. Közügyek*, *Magyar Történelmi Tár* II/6 (= vol. XVIII, 1871), no. XLVIII, pp. 86–89 (cipher passage on p. 87; MTA REAL-J PDF `MagyarTortenelmiTar_1871_18_2_06.pdf`, PDF p. 97, SHA-256 `26af571fab6ec803180a0f4b261d224b8ec259b9319919dabb030edba09f9f95`).
- **Surviving archival key:** `T.Med.01` — Magyar Nemzeti Levéltár Országos Levéltára (MNL OL) `P 497`, Mednyánszky család levéltára, 3. csomó, *Kulcsok II. Rákóczy György és Mednyánszky Jónás levelezéséhez*, fols. 13, 5, 2, 4; photographed in DECODE as **`R488` (fol. 13), `R485` (fol. 5), `R487` (fol. 2), `R486` (fol. 4)** (repertory description in Benedek Láng, *Titkosírás a kora újkori Magyarországon*, 2015, p. 197; SHA-256 `b36e1e5d2ae14b429e0d678baf66f8406a8a0443f45f94abcd41ef4217c4d094`).
- **Prior work & credit (explicit distinction — both text [1871] and full solution [Nov 2026] are already published):**
  - **Printed ciphertext without key:** P. Szathmáry Károly (1871, p. 87: *"Titkos jegyek, melyeknek kulcsa — fájdalom — nincs meg"*); catalogued unresolved (`megfejtetlen`) by Benedek Láng (2015, pp. 79 n. 37, 270; 2018, p. 199).
  - **Initial `catalogue.json` key-family link & partial hypothesis (`PR #342`, 6 Nov 2026):** Brice Dudout identified probable key family `T.Med.01`, checked the 35 printed groups on Google Books PA87, mapped `192 = Palatinus` and `194 = Primas` from Láng p. 197, and hypothesized `uralkodni fog` / `uralkodik`.
  - **Prior full published solution (14 Nov 2026):** **Mark Vladimir Prizmic**, *"Mednyánszky Jónás rejtjeles levélrészlete Kemény Jánosnak (Bécs, 1655. július 16.). A titkos szöveg megfejtése és a levél újraközlése"* (Preprint, 14 November 2026, Zenodo & [GitHub `markprizmic1-source/preprints`](https://github.com/markprizmic1-source/preprints/blob/main/2026-11-14_Mednyanszky-Jonas-rejtjeles-levelreszlete-Kemeny-Janosnak-Becs-1655-ju/Prizmic_Mednyanszky_1655_preprint_v2.pdf), CC BY 4.0) — complete `35/35` decipherment verified directly against the DECODE photograph `R488` (`IMG_R488_I3680_P1`), correcting two DECODE transcription errors (`105–109 = ha..hu` rather than `ka..ku`; `155–159 = long-s sa..su` rather than `fa..fu`) and confirming the exact 24-letter alphabet omitting `j` and `w` (`u` and `v` separate).
  - **Scope of this submission:** `#2228` remains open in `catalogue.json` (absent from `targets/` and `results.json`). This packet provides an **independent algebraic derivation, visual re-verification of `MTT II/6 (1871) p. 87`, clean `key.tsv` (zero-occurrence entries dropped), out-of-sample permutation null control, and standalone verifier** to close/reconcile `#2228` with proper `prior solution` credit to Mark Vladimir Prizmic (14 Nov 2026) and `T.Med.01` identification credit to Brice Dudout (6 Nov 2026).
- **Result:** **`35/35` cipher tokens (`100.0%` strict as-sent count; `0` slips; `0` holes).** Attestation split: **`29` active entries = `6` attested `>= 2×` (`12` tokens) + `23` singletons (`1×`, `23` tokens)**; `0` zero-occurrence entries.
- **Attribution:** Google Gemini (via Google Antigravity) — MIT License (scoped to original transcriptions, key table, verification script, report, and analytical commentary).

---

## Algebraic Structure of `T.Med.01`

Over the 24-letter alphabet attested on `MNL OL P 497, fol. 13` (`DECODE R488`: `A B C D E F G H I K L M N O P Q R S T U V X Y Z`, indices `i = 0..23`, omitting `J` and `W`, with `U` and `V` distinct):

1. **Single letters (`3..74`, 3 homophones per letter):** `letter(i) = {3 + 3i, 4 + 3i, 5 + 3i}` (`A = 3..5`, `B = 6..8`, `E = 15..17`, ..., `U = 60..62`, `V = 63..65`, `X = 66..68`, `Y = 69..71`, `Z = 72..74`).
2. **Syllables (`75..189`, 5 vowels `A, E, I, O, U` per row, `i = 1..23`, `B..Z` including vowel-headed rows `E, I, O, U`):** `syllable(i, v) = 70 + 5i + v` (`75 = ba` .. `189 = zu`). Note that all 16 syllables occurring in `#2228` fall in `i <= 18` (`c..t`), and `105 = ha`, `156 = se`, `158 = so` follow the formula directly and match Prizmic's verification on `DECODE R488` (correcting the two DECODE transcription slips `ka/fa`).
3. **Nomenclator (`191+`, Láng 2015 p. 197 & `DECODE R488`):** `191 = Rex Hung./Király`, `192 = Palatinus`, `193 = Judex curiae`, `194 = Primas`, `204 = Svecus`, `294 = Papista`, `346 = Moldavia`, `347 = Transalpina`, `366 = Russia` (nulls `217, 257, 272`).

Per strict key-table hygiene, `key.tsv` contains **only the 29 active entries occurring `>= 1×`** in `#2228` (`0` zero-occurrence entries): `11` single-letter codes (`15` tokens), `16` syllable codes (`18` tokens), and `2` nomenclator codes (`2` tokens).

---

## Complete Decipherment (`35/35` Tokens, 6 Cipher Runs)

| Run | Tokens | Verbatim Printed Groups (`MTT 1871`, p. 87) | Raw Unedited Decode | Hungarian Reading |
|---|---:|---|---|---|
| `R1` | 1 | `194` | `Primas` | **Primás** |
| `R2` | 1 | `192` | `Palatinus` | **Palatinus** |
| `R3` | 12 | `131. 126. 54. 156. 101. 39. 60. 150. 33. 118. 12. 132` | `ne-me-s-se-ge-n-u-ra-l-ko-d-ni` | **nemességen uralkodni** |
| `R4` | 6 | `105. 160. 34. 125. 158. 31.` | `ha-ta-l-ma-so-k` | **hatalmasok** |
| `R5` | 9 | `83. 40. 161. 36. 130. 33. 122. 4. 31.` | `co-n-te-m-na-l-li-a-k` | **contemnálják** (`contemnalliak`) |
| `R6` | 6 | `60. 150. 34. 118. 87. 32.` | `u-ra-l-ko-di-k` | **uralkodik** |

**Normalized Hungarian reading (in context, p. 87):**
> *"Az **Primás** mindeneken; **Palatinus** csak az **nemességen uralkodni** fog, mivel ezt az **hatalmasok** csak **contemnálják** és csak amahoz ragaszkodnak, látván hogy ezen is amaz **uralkodik**."*

**English translation:**
> *"The **Primate** [Archbishop György Lippay rules] over everyone; the **Palatine** [Ferenc Wesselényi, elected 15 March 1655 at the Pozsony Diet] will **rule** only **over the nobility**, since the **magnates** merely **despise** him and cling only to the former, seeing that the former **rules** over this one as well."*

---

## Independent Verification & Null Control

- **Zero free parameters:** The entire `35/35` decode follows deterministically from the closed-form `T.Med.01` rule (`3..74`, `75..189`) plus Láng's printed `192 = Palatinus` and `194 = Primas` (and independently matches Prizmic's verification against the archival photograph `DECODE R488`).
- **Out-of-sample permutation null control (`verify_cat2228.py`, zero external dependencies):** Holding the 3-homophone single-letter alphabet (`3..74`) fixed and permuting the 23 syllabary rows (`B..Z`) uniformly at random across `10,000` seeded trials (`seed = 2228`), scored on out-of-sample Hungarian boundary character trigrams (`^w$`) from `hu.json.gz` (0 of the 7 decoded words appear in `hu.json.gz`):
  - **Standalone top-900 trigrams (`verify_cat2228.py`):** true key **`-3.6825`** vs. null `-4.8726 ± 0.2131` (max `-4.0468`), **`z = +5.58`**, **`0/10,000` beats (`p < 10⁻⁴`)**.
  - **Full 3,337 boundary trigrams cross-check:** true key **`-3.3498`** vs. null `-4.3512 ± 0.2255` (max `-3.5842`), **`z = +4.44`**, **`0/10,000` beats (`p < 10⁻⁴`)**.
- **Follow-up archival leads in the same key (Láng 2015, pp. 270, 272; Prizmic 2026, p. 3):** `MNL OL E 190` 43. doboz (`C.Rag.09–14`, six glossed 1655 letters in `T.Med.01`) and `MNL OL E 190` 44. doboz, no. 886 (`C.Rag.16`, ca. 1658, undeciphered in `T.Med.01`).

---

## Inline Machine-Readable Data

<details>
<summary>Verbatim printed ciphertext (MTT II/6, 1871, p. 87 / PDF p. 97 — 35 cipher tokens in 6 runs)</summary>

```text
Az 194 mindeneken ; 192 csak az 131. 126. 54. 156. 101. 39. 60. 150. 33. 118. 12. 132 fog, mivel ezt az 105. 160. 34. 125. 158. 31. csak 83. 40. 161. 36. 130. 33. 122. 4. 31.*) és csak amahoz ragaszkodnak, látván hogy ezen is amaz 60. 150. 34. 118. 87. 32.

Footnote on p. 87:
*) Titkos jegyek, melyeknek kulcsa — fájdalom — nincs meg.
```

</details>

<details>
<summary>Raw unedited T.Med.01 decode (35/35 tokens, 6 runs)</summary>

```text
R1 (1):  194 -> Primas
R2 (1):  192 -> Palatinus
R3 (12): 131 126 54 156 101 39 60 150 33 118 12 132 -> ne-me-s-se-ge-n-u-ra-l-ko-d-ni
R4 (6):  105 160 34 125 158 31 -> ha-ta-l-ma-so-k
R5 (9):  83 40 161 36 130 33 122 4 31 -> co-n-te-m-na-l-li-a-k
R6 (6):  60 150 34 118 87 32 -> u-ra-l-ko-di-k

In context:
Az [Primas] mindeneken ; [Palatinus] csak az ne-me-s-se-ge-n-u-ra-l-ko-d-ni fog, mivel ezt az ha-ta-l-ma-so-k csak co-n-te-m-na-l-li-a-k és csak amahoz ragaszkodnak, látván hogy ezen is amaz u-ra-l-ko-di-k.
```

</details>

<details>
<summary>Active key.tsv (29 active entries = 6 attested >=2x + 23 singletons; 0 zero-occurrence entries)</summary>

```tsv
# Active T.Med.01 key entries occurring in Catalogue #2228 (Jonas Mednyanszky -> Janos Kemeny, Vienna, 16 July 1655; MTT II/6 [1871] p. 87).
# Full T.Med.01 algebraic system (MNL OL P 497, 3. cs., fol. 13 = DECODE R488; 24-letter alphabet A..Z omitting J and W, U and V separate):
#   single letters (3..74): letter(i) = {3+3i, 4+3i, 5+3i} for i=0..23; syllables (75..189): syllable(i,v) = 70+5i+v for i=1..23, v=0..4 (A,E,I,O,U); nomenclator 191+.
# Attestation split: 29 active entries = 6 attested >=2x (12 tokens) + 23 singletons (1x, 23 tokens); 35/35 tokens (100.0%); 0 zero-occurrence entries; 0 slips.
code	value	kind	formula	occurrences	runs	note
4	a	letter	3 + 3*0 + 1 (alpha[0]=A)	1	R5	closed_form_verified_against_R488_and_context
12	d	letter	3 + 3*3 + 0 (alpha[3]=D)	1	R3	closed_form_verified_against_R488_and_context
31	k	letter	3 + 3*9 + 1 (alpha[9]=K)	2	R4,R5	closed_form_verified_against_R488_and_context
32	k	letter	3 + 3*9 + 2 (alpha[9]=K)	1	R6	closed_form_verified_against_R488_and_context
33	l	letter	3 + 3*10 + 0 (alpha[10]=L)	2	R3,R5	closed_form_verified_against_R488_and_context
34	l	letter	3 + 3*10 + 1 (alpha[10]=L)	2	R4,R6	closed_form_verified_against_R488_and_context
36	m	letter	3 + 3*11 + 0 (alpha[11]=M)	1	R5	closed_form_verified_against_R488_and_context
39	n	letter	3 + 3*12 + 0 (alpha[12]=N)	1	R3	closed_form_verified_against_R488_and_context
40	n	letter	3 + 3*12 + 1 (alpha[12]=N)	1	R5	closed_form_verified_against_R488_and_context
54	s	letter	3 + 3*17 + 0 (alpha[17]=S)	1	R3	closed_form_verified_against_R488_and_context
60	u	letter	3 + 3*19 + 0 (alpha[19]=U)	2	R3,R6	closed_form_verified_against_R488_and_context
83	co	syllable	70 + 5*2 + 3 (alpha[2]=C, vowel[3]=O)	1	R5	closed_form_verified_against_R488_and_context
87	di	syllable	70 + 5*3 + 2 (alpha[3]=D, vowel[2]=I)	1	R6	closed_form_verified_against_R488_and_context
101	ge	syllable	70 + 5*6 + 1 (alpha[6]=G, vowel[1]=E)	1	R3	closed_form_verified_against_R488_and_context
105	ha	syllable	70 + 5*7 + 0 (alpha[7]=H, vowel[0]=A)	1	R4	R488 photo confirms ha (corrects DECODE transcription ka)
118	ko	syllable	70 + 5*9 + 3 (alpha[9]=K, vowel[3]=O)	2	R3,R6	closed_form_verified_against_R488_and_context
122	li	syllable	70 + 5*10 + 2 (alpha[10]=L, vowel[2]=I)	1	R5	closed_form_verified_against_R488_and_context
125	ma	syllable	70 + 5*11 + 0 (alpha[11]=M, vowel[0]=A)	1	R4	closed_form_verified_against_R488_and_context
126	me	syllable	70 + 5*11 + 1 (alpha[11]=M, vowel[1]=E)	1	R3	closed_form_verified_against_R488_and_context
130	na	syllable	70 + 5*12 + 0 (alpha[12]=N, vowel[0]=A)	1	R5	closed_form_verified_against_R488_and_context
131	ne	syllable	70 + 5*12 + 1 (alpha[12]=N, vowel[1]=E)	1	R3	closed_form_verified_against_R488_and_context
132	ni	syllable	70 + 5*12 + 2 (alpha[12]=N, vowel[2]=I)	1	R3	closed_form_verified_against_R488_and_context
150	ra	syllable	70 + 5*16 + 0 (alpha[16]=R, vowel[0]=A)	2	R3,R6	closed_form_verified_against_R488_and_context
156	se	syllable	70 + 5*17 + 1 (alpha[17]=S, vowel[1]=E)	1	R3	R488 photo confirms long-s se (corrects DECODE transcription fe)
158	so	syllable	70 + 5*17 + 3 (alpha[17]=S, vowel[3]=O)	1	R4	R488 photo confirms long-s so (corrects DECODE transcription fo)
160	ta	syllable	70 + 5*18 + 0 (alpha[18]=T, vowel[0]=A)	1	R4	closed_form_verified_against_R488_and_context
161	te	syllable	70 + 5*18 + 1 (alpha[18]=T, vowel[1]=E)	1	R5	closed_form_verified_against_R488_and_context
192	Palatinus	nomenclator	nomenclator (Lang 2015 p. 197; DECODE R488)	1	R2	Lang 2015 p. 197; DECODE R488; Ferenc Wesselenyi (elected 15 Mar 1655)
194	Primas	nomenclator	nomenclator (Lang 2015 p. 197; DECODE R488)	1	R1	Lang 2015 p. 197; DECODE R488; Archbishop Gyorgy Lippay
```

</details>

---

## Packet Files & Reproducibility

- `verify_cat2228.py` — zero-dependency, read-only Python 3 verifier (runs cleanly via `python3 -B verify_cat2228.py` both in-place and standalone from any directory)
- `key.tsv` — 29 active `T.Med.01` entries (`0` zero-occurrence entries)
- `cat2228_verified.json` — structured verification metadata
- `REPORT_cat2228.md` — full philological, archival, cryptanalytic, and historical report
- `LICENSE` — scoped MIT License
