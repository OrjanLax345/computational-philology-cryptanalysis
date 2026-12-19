# Hunt 14B Report — Cat 5298 (Colin Robertson 1819 Fort Chipewyan Captivity Cipher)

- **Sortie / Hunt:** Sortie 14 / Hunt 14B (`desk3-archival`)
- **Target:** `Cat 5298` (`colin-robertson-1819-unsolved`, *undeciphered.ca*)
- **Primary Source:** HBCA `B.39/b/1`, Fort Chipewyan correspondence book, 1818–1819, microfilm reel `1M176` (`B39-B-1.pdf`, 36 pages, native embedded JPEGs `3150×2319 px`, `12,751,478` bytes, SHA-256 `e38de6ee8adf4f50ebf72f8f625225a09f286d6cd827bb6fed5fc5b6ed5689f6`)
- **Sibling Source (live, un-downloaded):** HBCA `B.39/a/14`, Fort Wedderburn post journal, 1818–1819, reel `1M22` (`B39-A-14.pdf`, HTTP `200`, `45,409,148` bytes)
- **Partial Key Lead (offline):** HBCA `D.1/12`, fos. 38d–40 (Alexander McDonald to Governor William Williams, 16 Jan 1819; reel `3M1–3M2`, cited in Rich 1939, p. 78 n. 2). Probed on `pam.minisisinc.com`: **HTTP `404`** (not digitized).
- **Verdict:** **`TRAFFIC_CARD_ONLY`** — **unsolved** because the partial key (`D.1/12`) is offline, **with substantial primary-scan paleographic corrections** beyond the closed Issue #8 record and **17 newly attested codegroup occurrences (15 distinct codes)** proving the code list reached **at least `939`** (not capped at `~600`).
- **Verification Plate:** `renders/cat5298_paleography_plate.png` (`1870×1866 px`, 10 native `3150×2319` panels A–J)

---

## 1. Prior Credit & Attribution

We explicitly credit:
- **E. E. Rich (ed.)**, *Colin Robertson's Correspondence Book, September 1817 to September 1822* (Hudson's Bay Record Society Vol. II / Champlain Society, 1939), pp. 76–84, xcv, and p. 264, for publishing Robertson's own narrative and locating the partial key at `HBCA D.1/12, fos. 38d–40`.
- **Jeff Fedor (`@jfedor`)**, closed correction `prabal-rje/undeciphered-canada#8` (40 points), for linking `B.39/b/1` to `B.39/a/14`, identifying entry `(119)` as a seized 4 April 1819 staffing plan (ms slip `"4th March"`), and compiling the first figure inventory.
- **`prabal-rje`**, commit `ecbaacfa4b396fe035cfab32dc0014bff35f0c6e`, for verifying `232`, `No 148`, `165, 169`, and `155` on folio 20.

Every reading below is independently verified on the native `3150×2319` JPEG streams extracted directly from `B39-B-1.pdf`. No entry is presented as a lookup from `D.1/12`.

---

## 2. Key-Size Revision: Code List Reaches at Least `939` (Not Capped at `~600`)

Rich (1939, pp. 78–79) quotes Robertson's December 1818 letter stating that his *initial* numbered list amounted to `600`. On that basis, `@jfedor` wrote that `764` on folio 18 *"exceeds the 'about 600' of the key and is probably misread."*

Direct inspection of the native `3150×2319` scans **disproves that ceiling**: five distinct cipher figures above `600` appear cleanly between March and May 1819:

| Figure | Entry | Date | Location | Verified Context | Proof Crop |
|---|---|---|---|---|---|
| **`698`** | `(90)` | 4 Mar 1819 | PDF p.15 left | `"make any ^un 698 impression"` (proves plain-English prefixing `un-` + cipher code) | `c42_p15_e90_full.png` |
| **`752`** | `(119)` | 4 Apr 1819 *(ms: 4th March)* | PDF p.23 left (f.20) | `"752, 155, 436, 396 proba-bility will have"` | `c30_f20_752_sole_461_TRUE.png` |
| **`764`** | `(95)` | 13 Mar 1819 | PDF p.18 right (f.18) | `"either on 128 part or 368 would be aided by 764"` (unmistakable `7`, not `164`) | `c41_p18_e95_codes.png` |
| **`875` [or `575`]** | `(119)` | 4 Apr 1819 *(ms: 4th March)* | PDF p.23 left (f.20) | `"a 168 might take 875"` (closed-loop `8`-like initial digit; `5` cannot be 100% excluded) | `c29_f20_table_AND_155_875_TRUE.png` |
| **`939`** | `(175)` PS | 28 May 1819 | PDF p.29 right | `"does 939 remain in land, how is he, I am afraid he is of a sickly constitution"` (matches `9` in `1819`) | `c34_p29_e175_939_ultra.png` |

**Implication:** Either Robertson expanded the dictionary into `600–999` after December 1818, or he assigned higher non-contiguous code blocks.

---

## 3. Six Corrections to Closed Issue #8 / `undeciphered.ca`

| ID | Location | Prior Reading | Verified Native-Scan Reading | Impact |
|---|---|---|---|---|
| **C1** | PDF p.23 right (f.21 top, e.119 end) | `"the number of 57"` (speculated as `"all's well"`) | **`"the number of Fʳ. —"`** (capital cursive `F` + superscript `r` + period + em-dash) | **Refutes `57 = "all's well"`.** Visually matches `F` in `"Fort Chipewyan"` directly below; wholly unlike x-height `5` and descender `7` in `573` (`Panel C`). |
| **C2** | PDF p.20 right (f.18) vs p.22 left | Enclear staffing plan cited as entry `(112)` | Enclear plan (*"Observations and suggestions to be submitted to Messrs. Clarke & McDonald"*) is labeled **`(115)`** (copybook slip after `(110)`). Actual **`(112)`** (26 Mar 1819) is a 4-line note to G. Keith Esq. | Fixes cross-reference between coded plan `(119)` and enclear plan `(115)` (`Panel J`, `c19`). |
| **C3** | PDF p.23 left (f.20, e.119 prose ×2 + code line) | `@jfedor`: `180` (×2) and `1[0 or 8]5`; `prabal-rje` fixed code line only | **`155`** in **all three** occurrences (`"If 155 would establish 573"`, `"arrival of 155"`, `"752, 155, 436, 396"`) | Eliminates ghost entry `180`; unifies one senior HBC officer (`Panel A`, `Panel B`). |
| **C4** | PDF p.23 left (f.20, e.119 table & closing) | `No 4th/46`, `212`, `No 198`, `165/167`; `438`, `226`, `377`; `"sole attention"` | Table: **`No 446` (`164, 253`) \| `No 1` (`170, 167, 185, 232`) \| `No 573` (`168, 158`) \| `No 148` (`165, 169`) \| `No 5` (`183, 184`)**. Prose: **`752, 155, 436, 396 proba-bility`** *(ms slip for probably)* **`will have 326, 597, 481, 313 this year; ... sole intention`** *(not attention)* **`to 3, ... this side of 461.`** | Confirms `prabal-rje` table (`232`, `148`, `165/169`) and `No 446`; fixes `438→436`, `226→326` (repeats p.15!), `377→597`, `attention→intention`. (`396` verified on `f20_full.png` / `c6`.) |
| **C5** | PDF p.18 right (f.18, e.95, 13 Mar 1819) | `126 [or 128]`, `36[6 or 8]`, `764 [or 164?]`, `126, 124` (missed `116`) | **`"and if [^an] 116 either on 128 part or 368 would be aided by 764. — I do not think that 128. 121 would lessen the atrocious act of the 11th of October"`** | Adds missed `116`; locks **`128`** (×2), **`368`**, **`121`** (not `124`), and confirms **`764`** (`Panel G`). |
| **C6** | PDF p.22 right (e.119 opening, line 2) | Omitted from Issue #8 table | **`"I have received your different dispatches by 143 & 142. — These faithful men ought to be well rewarded"`** | Adds two confirmed courier/person codegroups: **`143`**, **`142`** (`Panel D`). |

---

## 4. Seventeen Newly Attested Codegroup Occurrences (15 Distinct Codes)

| Entry | Date | PDF Page | Newly Attested Figure(s) | Verbatim Context & Structural Note |
|---|---|---|---|---|
| `(90)` | 4 Mar 1819 | p.15 left | **`512`, `55`, `85`, `698` (`^un 698`), `558`, `59`** | `"I hope you do 512 allow the general letter of the 55, 85 make any ^un 698 impression on your mind regarding the liberality of the 558 ... However 59 merited better treatment"` — `512` is syntactically negation (`"not"`), `558` takes plural `"them"`, `^un 698` attaches English prefix `un-` directly to a cipher code (`Panel E`). |
| `(91)` | 4 Mar 1819 | p.16 left | **`56`, `55`, `59`, `100`, `154`** | `"Seal up all my private papers and letters from 56, 55, 59, 100. — You may keep a copy of the last, and such of 59, as relates to business ... let this be done in presence of 154."` — `100` repeats p.15 (`"326. 100"`), `55`/`59` repeat `(90)`, `154` is a witness (`Panel F`). |
| `(95)` | 13 Mar 1819 | p.18 right | **`116`** | Interlined caret insertion missed in Issue #8 (`Panel G`). |
| `(119)` | 4 Apr 1819 | p.22 right | **`143`, `142`** | Faithful couriers delivering McDonald's dispatches (`Panel D`). |
| `(134)` | c. 14 Apr 1819 | p.25 right | **`168`** | `"Where is [a] 168, inclosed is a little note you left last night."` — repeats `"a 168"` from `(119)` (`Panel I`). |
| `(175)` PS | 28 May 1819 | p.29 right | **`ninety four` (`94`), `939`** | **Post-discovery!** Written **20 days after** NWC detected the cipher in `(161)` (8 May 1819). Reads: `"the letter I requested you to shew that Gentleman was ninety four, can you inform me if Mr. Yeal [probable James Murray Yale, HBC clerk at Fort Wedderburn] is in perfect health. — does 939 remain in land, how is he, I am afraid he is of a sickly constitution."` — `"how is he"` proves `939` substitutes a person (`Panel H`). |

---

## 5. High-Res Sweep of Frames 28–35 (`entries 158–200`, 7 May – 21 June 1819)

`@jfedor` explicitly noted reading frames 28–35 only at page size and assumed `(161)` (8 May: *"That part of Mr Robertson's notes are objectionable only which are written in cipher"*) ended cipher use completely. Our `2000×2944` visual sweep of all eight double-page spreads confirms:
- **Every entry after `(161)` is plaintext *except* `(175)` PS (28 May 1819)**, which slips underlined `"ninety four"` and `"939"` alongside `"Mr. Yeal"` [Yale].
- Entry `(169)` (24 May 1819) uses `"all well"` in plaintext (`"if it was merely to say that you was all well"`).
- Entries `(187)`–`(200)` (1–21 June 1819) record Robertson's departure for Montreal and parleys at Cumberland House with NWC partners Shaw, McIntosh, McDonell, Stuart, McGillivray, and J. G. McTavish — zero cipher figures.

---

## 6. Enclear Staffing Plan `(115)` Summary (PDF pp. 20–21, fos. 18–19)

*(Mis-cited as `(112)` in prior Issue #8.)* Nine numbered recommendations to Messrs. Clarke & McDonald:
1. Augment number of establishments.
2. Slave Lake as a Department (Hay River & Bears Island outposts).
3. Grand River (two canoes if provisions procured).
4. Two outposts from Ft. Wedderburne: **Black Lake** and **forks of the Athabasca River**.
5. Peace River existing + settling **New Caledonia**.
6. Send best-disposed Indians to outposts.
7. English River thoroughly established.
8. English River split into two departments: (a) Lac la Ronge, Deers Lake, Moose Lake; (b) Isle à la Crosse, Green Lake, Lake Clear.
9. Lesser Slave Lake extended + two posts towards the Rocky Mountain.

*Note on structural mapping:* Because `D.1/12` is offline, we make **zero** claimed lookups from the key. In `(119)`, the four gentlemen listed under `No 1` (`170, 167, 185, 232`) remain consistent with the historical Fort Wedderburn staff roster (Todd, Grignon, Vignau, Willan, alongside McDonald and James Murray Yale), and `461` remains a probable contextual inference for Mr. McTavish (already credited to `@jfedor`).

---

## 7. Next Action (For Archive / Human Follow-Up)

- **Microfilm loan / digitization request:** `HBCA D.1/12`, fos. 38d–40 (reel `3M1–3M2`), *Inward correspondence book, Governor William Williams, 1818–1819*, containing Alexander McDonald's 16 Jan 1819 enclosure with the partial key. With those 3 folios in hand, the verified figure table above (`C1–C6` + 17 newly attested occurrences + `frames 14–19` / `23` / `25` / `29`) is ready for direct line-by-line decoding.
- **Sibling record:** Check `HBCA B.39/a/14` (reel `1M22`, already confirmed live at `HTTP 200`) for McDonald's copied version of `(175)` PS (`28 May 1819`) to confirm `939` and `"Mr. Yeal"` in the clerk's clearer hand.

---

## 8. Verifier & Reproducibility

Run `python verify_hunt14b.py` inside this sortie folder. It validates JSON schema, exact SHA-256 checksums for all 19 archived assets (PDF, Issue #8 JSONs, proof plate, and native crops), correction IDs `C1–C6`, `>600` figure count, `17` newly attested occurrences, and absence of forbidden local-workspace path strings.
