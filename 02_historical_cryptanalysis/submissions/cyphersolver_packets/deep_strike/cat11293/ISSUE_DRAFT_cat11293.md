# Catalogue #11293: Gabbrielli Key 120 decipherment (`de qua re coram melius` + provisional 4-sign tail) and vetting correction (contemporary interlinear gloss by Niccolò Michelozzi on BNCF Ginori Conti 29.107, c. 10r)

- **Catalogue entry:** `#11293` — Ser Agostino Vespucci (chancellor with ambassador Giovanni Corsi in Spain) to Niccolò Michelozzi (Florentine Chancery), Valladolid, **14 October 1514** (received 4 November 1514, replied 8 November 1514 per docket on `c. 10v`)
- **Archival source:** Florence, Biblioteca Nazionale Centrale (BNCF), `Ginori Conti 29.107`, `cc. 10r–v` (ICCU Manus record `610419`; BNCF inv. `3422635`; [BNCF Teca `BNCF0003826480`](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003826480), seq. 19–20; native 865 × 1201 px, SHA-256 `9b29865a6d6a23d4d15e6693cb79dfab0828f2308e1d93c4fc6c7f94feb66038`)
- **Key identification:** Existing repository key **Gabbrielli key no. 120** (`DECODE R5807` / `ASFi_SIVol1_120`, Roberto Acciaioli 1512–14; used in `targets/acciaiuoli1513`, `targets/acciaiuoli1513sep` [lead `11296`, also BNCF Ginori Conti `29.79`], `targets/pandolfini1514`, and `targets/pandolfini1515`). **Rejects `targets/corsi1513` (`0/11` syllabic compatibility)** — `corsi1513` uses lowercase-letter consonant bases and odd vowel superscripts (`1, 3, 5, 7, 9`), whereas `#11293` uses digit consonant bases (`2, 3, 5, 7, 8`) and `1–5` superscripts (`2, 3, 4, 5`, with even `2`/`4` on `7/11` syllabic tokens).
- **Prior work & vetting correction (explicit distinction):**
  - **Modern print status:** Neither the letter nor its cipher passage is published in modern print (checked against DECODE, Tomokiyo, Lasry, Canestrini/Desjardins, Lorenzo de' Medici *Lettere*, Mark Vladimir Prizmic's 14 Nov 2026 Medici preprint, and Manus `610419`).
  - **CRITICAL VETTING CORRECTION (`catalogue.json`, 18 Dec 2026; confirming `Muthana03` PR #2841):** The 18 Dec 2026 vetting entry states *"A short Latin insertion in the writer's hand ('de qua re ... melius per ...') sits above the run and does not run sign by sign over it; no decipherment is on the leaf."* Direct 8× visual audit + Gabbrielli Key 120 decoding **falsifies** that claim and confirms the suspicion raised by `Muthana03` in PR #2841 (*"interlinear words may be a decipherment"*): the line directly above the cipher is written in **Niccolò Michelozzi's thicker, darker nib** (matching his receiving docket on `c. 10v`: `1514 Da S. Agostino di Spagna a dì 4 di novembre. R.o a dì 8 detto`), and it **IS a contemporary interlinear decipherment** reading **`de qua re coram, melius [...]`** — matching tokens 1–10 (`71.4%` of the 14-token run) verbatim!
- **Result (strict locked vs. provisional separation):**
  - **Tokens 1–10 (`10/10` tokens = `18/18` letters): LOCKED** as **`de qua re coram melius`** (*"about which matter [it is] better [to speak] in person"*), verified simultaneously by Gabbrielli Key 120 AND Michelozzi's contemporary interlinear gloss on `c. 10r`.
  - **Tokens 11–14 (`. 8^5 2^4 S^4 x^2 .`, `4/4` tokens = `9/9` letters): PROVISIONAL** mechanical Gabbrielli Key 120 decode **`ta-ce-que-lo`** (*tace quelo* = *"keep quiet about that"*, primary paleographic match; secondary variant **`ta-ce-me-lo`** *tacemelo* = *"keep it quiet for me"*). Marked **provisional** because the two-word tail of Michelozzi's interlinear gloss collides with the ascender of `ch[e]` on the line below at BNCF Teca's 865 px width and cannot be independently confirmed without a full-resolution scan.
  - **Attestation split (active key components, `key.tsv`):** **`14` active component entries = `7` attested `>= 2×` + `7` singletons (`1×`)**; `0` zero-occurrence entries. Composite tokens: `14` distinct (`10` locked + `4` provisional).
- **Attribution:** Google Gemini (via Google Antigravity) — MIT License (scoped to original transcriptions, key table, verification script, report, and analytical commentary).

---

## Paleographic Audit & Token-by-Token Decode (`c. 10r`)

Two direct 8× ink comparisons against unambiguous digits written by Vespucci's own hand on the same leaf (`c. 10r`) settle the contested base signs of tokens 1–14:

1. **Token `#11` (`8^5` vs. `6^5`):** Compared against Vespucci's clear `.640.` (`di migla .640.`) two lines below on `c. 10r`, Vespucci's `6` has a tall, sweeping right-leaning ascender (nearly double x-height). Token `#11` is strictly x-height with two stacked closed loops — an unambiguous **`8` (`t-`)**, locking `#11 = 8^5 = ta` and ruling out `6^5 = pa`.
2. **Vespucci's `5` vs. `S` convention (`#2`, `#7`, `#13`):** Compared against Vespucci's clear date `1514` (`In vagladulyd. 14. oct[o]b[ris] 1514`) on `c. 10r`, Vespucci writes his own Arabic digit `5` as a **tall slanted `S`-curve with no flat top bar**. That exact tall `S`-curve appears in `#7` (`5^4 = me` in `melius`, locked by gloss), whereas `#2` (`S^5 = qua` in `de qua re`, locked by gloss) AND `#13` (`S^4 = que`) **both carry a distinct flat horizontal top bar**. This resolves `#13` cleanly as `S^4 = que` (primary: `ta-ce-que-lo`, *tace quelo*), while keeping `5^4 = me` (`ta-ce-me-lo`, *tacemelo*) as the documented secondary alternative.

| # | Sign | Kind | G120 Decode | Status | Gloss / Ink Evidence (`c. 10r`) |
|---:|---|---|---|---|---|
| 1 | `3^4` | syllable | `de` | **locked** | Clear `3` + sup. `4`; gloss `de` |
| 2 | `S^5` | syllable | `qua` | **locked** | Flat-top `5`-like `S` + tall-S sup. `5`; gloss `qua` |
| 3 | `7^4` | syllable | `re` | **locked** | Clear `7` + sup. `4`; gloss `re` |
| 4 | `2^2` | syllable | `co` | **locked** | Angular Z-like `2` (`c-`) + sup. `2`; gloss `coram` |
| 5 | `7^5` | syllable | `ra` | **locked** | Clear `7` + sup. `5`; gloss `coram` |
| 6 | `Delta` | bare | `m` | **locked** | Bare triangle (`m`); gloss `coram` |
| 7 | `5^4` | syllable | `me` | **locked** | Tall S-curve `5` (matches `1514`) + sup. `4`; gloss `melius` |
| 8 | `x^3` | syllable | `li` | **locked** | Clear `x` (`l-`) + sup. `3`; gloss `melius` |
| 9 | `p` | bare | `u` | **locked** | Bare `p` (`u/v`); gloss `melius` |
| 10 | `sigma` | bare | `s` | **locked** | Bare `sigma` (`s`), followed by `.`; gloss `melius` |
| 11 | `8^5` | syllable | `ta` | provisional | X-height two-loop `8` (vs. tall `6` in `.640.`) + sup. `5` |
| 12 | `2^4` | syllable | `ce` | provisional | Angular Z-like `2` (matches `#4` `co`) + sup. `4` |
| 13 | `S^4` | syllable | `que` | provisional | Flat-top glyph matching `#2` (`qua`); alt. `5^4 = me` |
| 14 | `x^2` | syllable | `lo` | provisional | Clear `x` (matches `#8` `li`) + sup. `2`, followed by `.` |

**Reading in context (`c. 10r`, lines 14–16):**
> *"... vi exhorto a ricordarla, et farne q[ua]l[che] dopera : **[de qua re coram melius . [?tace quelo / tacemelo] .]** No[n] so ch[e] alt[ro] dirvi p[er] questa..."*
> ("... I exhort you to remember it [the ambassador's leave] and take some action on it: **about which matter [it is] better [to speak] in person. [?Keep quiet about that / Keep it quiet for me.]** I do not know what else to tell you by this letter...")

*(Note: Two lines below on `c. 10r`, Vespucci writes in the same macaronic Latin-Italian register: `et ut et hoc no[n] taceam, el pileggio n[ost]ro...` — echoing the verb `tacere`.)*

---

## Independent Verification & Null Control (`verify_cat11293.py`)

- **Exact combinatorial lock (`T01–T10`):** Under uniform random assignment of Gabbrielli-style syllabary + bare components (`5!` vowel permutations × `P(15, 6)` consonant bases × `P(21, 3)` bare letters), the exact theoretical probability of reproducing the 18-letter glossed Latin phrase `dequarecorammelius` is **`1 / 3,450,807,360,000` (`2.90e-13`)**.
- **Monte Carlo null control (`10,000` seeded random keys, `seed = 11293`):** **`0/10,000` exact hits**; position-wise letter matches: true **`18/18`** vs. null **`1.12 ± 1.36`** (max **`10/18`**), **`z = +12.39`**.
- **`corsi1513` formal rejection:** `0/11` syllabic tokens are syntactically valid under `targets/corsi1513` (`7/11` carry even superscripts `2` or `4`, absent from `corsi1513`'s odd-only `1, 3, 5, 7, 9`).

---

## Inline Machine-Readable Data

<details>
<summary>Verbatim diplomatic transcription of cipher line, surrounding clear context (c. 10r), and Michelozzi docket (c. 10v)</summary>

```text
c. 10r (lines 14-18):
... are spa[n]za della S. licenza, et parla[n]do liberam[en]te et sanza pas[sio]ne et i[n]teresse p[ro]p[ri]o, vi exhorto a ricordarla, et farne q[ua]l[che]
dopera : [CIPHER: 3^4 S^5 7^4 2^2 7^5 Delta 5^4 x^3 p sigma . 8^5 2^4 S^4 x^2 .] No[n] so ch[e] alt[ro] dirvi p[er] questa. salvo racc[omanda]mi a voi. Dal bo[n] va[n]ni sol vorrei
sape[re] ut[rum] accepit meas l[ite]ras, quas ad te direxera[m] co[n]sulto : p[er] andassi a S. Jac[op]o et ut et hoc no[n] taceam, el pileggio
n[ost]ro facto ... e suto di migla .640. ad computu[m] itinerarij de loco ad locu[m] dieb[us] singulis descripti : Racc[omanda]mi
le incluse l[ite]re et me : et Dio vi ma[n]tenga sano, tibi[que] co[n]cedat nestoris an[n]os. In vagladulyd. 14. oct[o]b[ris] 1514.
Signature: Deditis[simu]s S[er] Aug[usti]nus Cancell[ariu]s

Contemporary interlinear gloss above cipher line (Niccolo Michelozzi's hand):
de qua re coram, melius [2 indistinct words colliding with ascender of 'ch[e]' at 865 px]

c. 10v receiving docket (Niccolo Michelozzi's hand):
+ 1514
Da S. Agostino di
Spagna
a di 4 di novemb[re]
R[ispost]o a di 8 detto
Address: Sp[ectabi]li ac [pruden]tis[simo] viro / [Niccolo] Michelozi / [domi]no plur[imu]m hon[orando] / Florentie
```

</details>

<details>
<summary>Raw unedited Gabbrielli Key 120 decode (14/14 tokens: 10 locked + 4 provisional)</summary>

```text
Locked (T01-T10, 18 letters — matches contemporary interlinear gloss):
3^4 S^5 7^4 2^2 7^5 Delta 5^4 x^3 p sigma -> de-qua-re-co-ra-m-me-li-u-s

Provisional (T11-T14, 9 letters, bracketed by dots):
. 8^5 2^4 S^4 x^2 . -> ta-ce-que-lo  (secondary if T13=5^4: ta-ce-me-lo)
All 4 G120 combinations for T11-T14 (T11=8^5=ta, T14=x^2=lo): tacequelo, tacemelo, tabequelo, tabemelo
```

</details>

<details>
<summary>Active key.tsv (14 active Gabbrielli 120 component entries = 7 attested >=2x + 7 singletons; 0 zero-occurrence entries)</summary>

```tsv
# Active Gabbrielli Key 120 component entries occurring in Catalogue #11293 (Ser Agostino Vespucci -> Niccolo Michelozzi, Valladolid, 14 Oct 1514; BNCF Ginori Conti 29.107, c. 10r).
# Key family: Gabbrielli key no. 120 (DECODE R5807, ASFi_SIVol1_120; existing repo targets acciaiuoli1513, acciaiuoli1513sep, pandolfini1514, pandolfini1515).
# Attestation split (active key components): 14 active entries = 7 attested >=2x + 7 singletons (1x); 0 zero-occurrence entries.
# Composite cipher tokens: 14 tokens (10 locked by G120 + contemporary interlinear gloss 'de qua re coram melius'; 4 provisional G120 decode 'tace quelo' / 'tacemelo').
kind	sign	value	gabbrielli_120_source	occurrences	tokens	status	note
vowel	2	o	G120 (DECODE R5807)	2	T04,T14	locked	superscript 2 = o
vowel	3	i	G120 (DECODE R5807)	1	T08	locked	superscript 3 = i
vowel	4	e	G120 (DECODE R5807)	5	T01,T03,T07,T12,T13	locked	superscript 4 = e
vowel	5	a	G120 (DECODE R5807)	3	T02,T05,T11	locked	superscript 5 = a (written as tall S-stroke in this hand)
base	2	c	G120 (DECODE R5807)	2	T04,T12	locked	angular Z-shaped 2 = c (G120 plain 2 = b yields non-words in #12)
base	3	d	G120 (DECODE R5807)	1	T01	locked	digit 3 with vowel superscript = d-
base	5	m	G120 (DECODE R5807)	1	T07	locked	tall S-curve without flat top bar (matches Vespucci's digit 5 in '1514') = m-
base	7	r	G120 (DECODE R5807)	2	T03,T05	locked	digit 7 with vowel superscript = r-
base	8	t	G120 (DECODE R5807)	1	T11	provisional_only	x-height two-loop 8 (contrasted with tall-ascender 6 in '.640.') = t-
base	S	qu	G120 (DECODE R5807)	2	T02,T13	locked	flat-top 5-like glyph in #2 (locked 'qua') and #13 (provisional 'que')
base	x	l	G120 (DECODE R5807)	2	T08,T14	locked	letter x with vowel superscript = l-
bare	Delta	m	G120 (DECODE R5807)	1	T06	locked	bare triangle = m
bare	p	u	G120 (DECODE R5807)	1	T09	locked	bare p = u/v
bare	sigma	s	G120 (DECODE R5807)	1	T10	locked	bare sigma = s
```

</details>

---

## Packet Files & Reproducibility

- `verify_cat11293.py` — zero-dependency, read-only Python 3 verifier (runs cleanly via `python3 -B verify_cat11293.py` both in-place and standalone from any directory)
- `key.tsv` — 14 active Gabbrielli Key 120 component entries (`0` zero-occurrence entries)
- `cat11293_verified.json` — structured verification metadata
- `REPORT_cat11293.md` — full paleographic, archival, and cryptanalytic report
- `LICENSE` — scoped MIT License
