# Epigraphic, System-Validity, and Combinatorial Audit of Bryggen Runic Stick N B556 (BRM 0/79839)

**Catalogue ID:** `cat3752`  
**Object:** Bergen University Museum (*Universitetsmuseet i Bergen*), accession `0/79839` (`N B556`, RuneS Find `3484`)  
**Context & Date:** Bryggen, Bergen, Norway; flat wooden stick, trimmed at one end and broken at the other; archaeological date `ca. 1185` (Knirk correlation reported in Nordby 2018: 344)  
**Side-Label Reconciliation:** Nordby (2018: 344–345) designates the clear-text face **`a`** (`—umikmanekþik`) and the cryptic/thorn face **`b`** (`b1`, `b2`). RuneS (`3484`) and Runor reverse these labels: **`§A`** (`-<b> þþþ · --`) = Nordby `b`; **`§B`** (`-u mik man ek þik`) = Nordby `a`. This report follows Nordby's `a`/`b` labels throughout.  
**Verdict:** **`TRAFFIC_CARD_ONLY`** — Verified epigraphic baseline across four primary/reference sources, exhaustive validity proof ruling out `b2:2 = 5/4` under every epigraphically attested medieval binary-rune system, and quantitative look-elsewhere evaluation of all remaining non-epigraphic controls and counterfactuals (`0` Old Norse word hits).  
**License:** MIT License (see `LICENSE`). Assisted by Google Gemini (via Google Antigravity).

---

## 1. Sources and Checksums

- **Primary Object Catalogue (Autopsy & Drawing):** Nordby, K. Jonas. 2018. *Lønnruner. Kryptografi i runeinnskrifter fra vikingtid og middelalder*. PhD dissertation, University of Oslo (pp. 50, Fig. 5; 166–167; 175–186; 214–216; 260; 262; 344–345).
  - File: `Nordby_2018_Lonnruner.pdf` (`29,412,566` bytes)
  - SHA-256: `bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0`
- **Comparative Report (Three `þ` Runes & *Skírnismál* Parallel):** Källström, Magnus. *Ett runben från kvarteret Humlegården 12, Sigtuna, Uppland*. Runrapport från Riksantikvarieämbetet (pp. 4–6).
  - File: `Kallstrom_Humlegarden_1234581.pdf` (`444,548` bytes)
  - SHA-256: `8b8307831173e1017828058bdd98bb9e35a821846b27f018c88a364f96efe273`
  - Source URL: `https://raa.diva-portal.org/smash/get/diva2%3A1234581/FULLTEXT01.pdf`
- **RuneS Database Entry:** Find `3484` = `N B556`, Göttingen Academy of Sciences and Humanities.
  - File: `runes_3484_B556.html` (`62,671` bytes)
  - SHA-256: `1118b5fc1355668fcc2d61f12fcf82ede272cb88dd75cfe4b19ee3c0f9ba15fb`
  - Source URL: `https://www.runesdb.de/en/find/3484`
- **Runor Database Record:** `N B556` (`BRM 0/79839`), Swedish National Heritage Board (*Riksantikvarieämbetet*).
  - File: `linked_0.html` (`125,598` bytes)
  - SHA-256: `d7c3fa8aa653a3c5ae68a3a4edd2c6780784f2dd02350fdf145eebb025d39231`
  - Source URL: `https://app.raa.se/open/runor/inscription?id=a5cc1ad2-1c66-4318-a780-a02968ae2241`

*Prior-work & scope note:* This audit checks Nordby's published 2018 autopsy drawing and text against RuneS, Runor, and Källström's comparative report. Liestøl's unpublished August 1973 archival photographs (cited by Nordby 2018: 345) were not directly accessed online; raw PDFs/HTML and high-resolution renders were inspected locally only and are excluded from this repository packet.

---

## 2. Visual Epigraphy & Source Discrepancies

High-resolution crops (500–800 DPI, including a 180°-rotated view of `b2`) of Nordby's autopsy drawing (2018: 344) were inspected firsthand. Full sign-by-sign coordinates live in `cat3752_groups.tsv`.

### 2.1 Clear-Text Side `a` (RuneS/Runor `§B`)

- Transliteration: `—umikmanekþik` (left end trimmed away, losing `[mun þ]` before `u`).
- Normalized Old Norse (with parallels `B465`, `Vg 279`; Svärdström 1982: 15, cited in Nordby 2018: 345): **`[mun þ]ú mik, man ek þik`**.
- **R1/R3 orthography & translation check:** Old Norse *muna* v. has imp. 2sg. `mun` ('remember / think of!'), pres. 1sg. `man` ('I remember / think of'). Nordby (2018: 345) translates accurately: *"... [tenk d]u på meg, jeg tenker på deg"* ('... [remember] me, I remember you'). Clear-text R1 anchors are explicit: `þ` writes `/θ/` (`þik`), and `k` writes `/k/` (`mik`, `ek`, `þik`), with no `t` used for `/θ, ð/`.
  - **Minor database note:** RuneS `3484` prints a truncated English gloss (`"§B you me, I love you."`), dropping the verb of remembrance and substituting *"love"* (similarly, Källström p. 5 loosely glosses *"Älska du mig, jag älskar dig"*).

### 2.2 Cryptic / Thorn Side `b` (RuneS/Runor `§A`)

Two distinct carving groups appear at opposite ends of face `b`, executed in **different ductus and orientations**:

- **Group `b1` (`— 2̣/2 þþþ`, left end, carved in deep double-cuts / *dobbeltsnitt*):**
  - **`b1:1` (`2̣/2`):** A *belgrune* (nested curved pockets on both sides of the stave; Nordby 2018: 216, 262, 345; encoded `<b>` in RuneS/Runor) at the left trimmed end, where surface spalling reaches the inner left pocket and stave. Two nested pockets are complete on the right; one full inner pocket plus the upper arc of a second outer pocket survive on the left (Nordby judges more than two left pockets unlikely). Under **all 8** attested 16-rune `6:5:5` binary configurations (`{3-2-1, 1-2-3} × {tbmlR, tblmR} × {L=ætt, R=ætt}`), `2/2` maps identically to **`n`** (*nauðr*). Allowing a hypothetical lost third left pocket (`2..3/2`) gives `{n, u}` (`3-2-1 L=ætt`), `{n, b}` (`1-2-3 L=ætt`), or `{n, i}` (`R=ætt`). Alternatively, `b1:1` may be a symmetrical decorative/doubled `þ`-like (*tvíbelgr*) sign rather than a strict cipher rune (Nordby 2018: 216).
  - **`b1:2–4` (`þþþ`):** Three intact, deeply double-cut `þ` (*þurs*) runes, widely compared to *Skírnismál* st. 36 (*"Þurs ríst ek þér ok þriá stafi..."*, Källström pp. 5–6; also Sigtuna parallels `Sl 114`, `Sl 20`, `Sl 31`, `Sl 65`, and `Humlegården 12`). Note: pairing *nauðr* (`n`) + 3× *þurs* (`þþþ`) is a conceivable ideographic/ritual motif, but remains strictly **non-lexical** and unproven as a cipher expansion.
- **Central gap (`mid_scratches`):** Three thin diagonal cuts between `b1` and `b2`. Nordby (2018: 345) explicitly records them as casual/incidental scratches (*tilfeldige riss*).
  - **Minor database discrepancy:** Runor prints a punctuation dot (`·`) between `þþþ` and `--`, whereas Nordby's autopsy records no dot and RuneS `3484` omits it.
- **Group `b2` (`— -/3̣ 5/4 i`, right end, carved upside down from the opposite edge):**
  - **`b2:1` (`-/3̣`):** Broken vertical stave at the right edge (left edge when rotated 180°). Two curved right-side branches are intact and a third follows the stippled break edge. Under standard `3-2-1` `6:5:5` (`L=ætt`), `-/3` ∈ `{þ, i, m}` (`{þ, i, l}` in `tblmR`).
  - **`b2:2` (`5/4`):** Full-height vertical stave carrying **5** branches curving down-left (in 180°-rotated view) around `b2:1`'s stave and **4** crisp straight diagonal branches angling up-right. Nordby (2018: 345) confirms that although the two outermost left twigs are partly chipped away today, all five were preserved on Aslak Liestøl's August 1973 photographs. This dense diagonal hatching style contrasts visually with the double-cut `b1` group.
  - **`b2:3` (`i`):** Intact, unadorned vertical stave running edge to edge.
  - **Minor internal count inconsistency in Nordby (2018):** On p. 216, Nordby refers casually to *"tre–fire kvistruner på samme innskriftsside"* ('three–four branch-runes'), whereas his catalogue entry and appendix tables (pp. 180, 181, 260, 262, 345) document exactly **1 *belgrune* (`2̣/2`) + 2 *kvistruner* (`-/3̣`, `5/4`) = 3 cipher signs** (plus 1 plain `i` stave and 3 `þ` runes).

---

## 3. System-Validity Test for `b2:2 = 5/4` Across Documented Futhark Divisions

Using `replay_cat3752.py` (reproduced in `cat3752_verified.json`), `b2:2 = (5, 4)` (and swapped `R=ætt` `(4, 5)`) was tested against **9** documented futhark divisions from Nordby (2018: 50, 165–167, 175–186, 342) plus **2** unattested reversed-numbering controls (**11** total):

| System / Division | Source | Epigraphically Attested? | `5/4` (`L=ætt`) | `4/5` (`R=ætt`) | Valid? |
| :--- | :--- | :---: | :---: | :---: | :---: |
| YF 3-ætt `6:5:5` standard (`tbmlR`), `3-2-1` | Nordby 2018: 175, 185–186 (`*DR Schl12`) | **Yes** | invalid | invalid | **No** |
| YF 3-ætt `6:5:5` *l/m*-transposed (`tblmR`), `3-2-1` | Nordby 2018: 342 (`*B490 Bryggen`) | **Yes** | invalid | invalid | **No** |
| YF 3-ætt `6:5:5` reversed (`tbmlR`), `1-2-3` | Nordby 2018: 167, 176–177 (*isruna* / Icel. mss.) | No | invalid | invalid | **No** |
| YF 2-ætt *hálfdeilur* `8:8` | Nordby 2018: 166–167 (*Membrana* c. 1550) | No | invalid | invalid | **No** |
| YF 4-ætt *fjórdeilur* `4:4:4:4` (`4-3-2-1`) | Nordby 2018: 167 (Liljegren 1832: 52) | No | invalid | invalid | **No** |
| YF 4-ætt expanded `6:5:5:4` (`1-2-3-4`, `p, æ, g, d`) | Nordby 2018: 167 (Liljegren 1832: 52, literal) | No | invalid | invalid (`4=pægd`, 4 runes) | **No** |
| YF 4-ætt expanded `6:5:5:4` **unattested** `4-3-2-1` | Control permutation only (opposite of ms.) | No | invalid | **`r`** (`4=fuþork`) | Yes *(control only)* |
| YF 5-ætt *Bodley 572* fol. 41r (`5-4-3-2-1`) | Nordby 2018: 50, Fig. 5 (10th/11th c. ms.) | No | invalid (`5=fuþ`, 3 runes) | invalid (`4=ork`, 3 runes) | **No** |
| YF 5-ætt *Bodley 572* **unattested** `1-2-3-4-5` | Control permutation only (opposite of ms.) | No | **`R`** (`5=bmlR`) | invalid | Yes *(control only)* |
| YF 8-ætt `2:2:2:2:2:2:2:2` | Nordby 2018: 167 (later Icelandic mss.) | No | invalid | invalid | **No** |
| Elder Futhark 24-rune 3-ætt `8:8:8` | Nordby 2018: 165–166 | No | invalid | invalid | **No** |

**Key result:** Out of **9** documented divisions tested, **0** — epigraphic or manuscript — admit `5/4` or `4/5`. Both *Bodley 572* (`5-4-3-2-1`: `5=fuþ`, `4=ork`, 3 runes each) and Liljegren's literal expanded 4-ætt order (`1-2-3-4`: `4=pægd`, 4 runes) reject `5/4` and `4/5`. Only the two unattested reversed-numbering controls mathematically accept them.

---

## 4. Non-Epigraphic Control Permutations & Look-Elsewhere Analysis

For completeness, `replay_cat3752.py` evaluates both non-rejected manuscript/control systems plus a damage-miscount counterfactual against the strictly R1/R3-filtered 16-rune Younger Futhark 3-rune lexicon (`ON_LEX_3`: `68` words, zero dotted runes):

| Test Case | Candidates (Fwd + Retrograde) | Lexicon Hits | Expected Hits (Uniform) | Exact `P(≥1 hit)` | MC `P(≥1 hit)` (`20,000` trials) |
| :--- | :--- | :---: | ---: | ---: | ---: |
| *Bodley 572* unattested `1-2-3-4-5` (`L=ætt`, `5/4=R`) | `þRi, kRi, iRi, tRi, lRi` / `iRþ, iRk, iRi, iRt, iRl` (`10`) | **0** | 0.166 | 15.4% | 15.3% |
| Unattested reversed 4-ætt `6:5:5:4` (`4-3-2-1`, `R=ætt`, `4/5=r`) | `hri, nri, iri, ari, sri` / `irh, irn, iri, ira, irs` (`10`) | **0** | 0.166 | 15.4% | 15.3% |
| Counterfactual: drop `b2:2` left twigs, keep `?/4` (`L=ætt`, `6:5:5`) | `iai, iam, iaþ, ili, ilm, ilþ, ioi, iom, ioþ, mai, mli, moi, þai, þli, þoi` (+ retro; `24` distinct) | **0** | 0.398 | 33.2% | 32.9% |

Every single control and counterfactual yields **zero** attested Old Norse words, while even a 10–24 candidate sweep carries a `15.4%–33.2%` baseline chance of spurious 3-rune collisions.

---

## 5. Conclusions

1. **No Ad-Hoc Grid Required or Justified:** `N B556` `b2:2 = 5/4` is mathematically incompatible with **all 9** documented medieval and manuscript binary-rune divisions (incl. Liljegren's literal `1-2-3-4` `6:5:5:4` order and the *Bodley 572* 5-ætt key `5-4-3-2-1`).
2. **Non-Cryptographic / Ornamental Possibility:** The sharp visual contrast in ductus between the double-cut `b1` group (`2̣/2 þþþ`) and the dense hatched/curved `b2` group (`-/3̣ 5/4 i`) carved upside down from the broken end supports Nordby's caution (2018: 260, 262, 345) that `b2` either reflects an unattested/garbled system, a decorative pseudo-cipher (*pseudolønnruner*), or an incomplete practice carving whose key context was lost at the break.
3. **Why `TRAFFIC_CARD_ONLY`:** With `0/9` valid documented systems for `5/4`, `0` Old Norse lexicon hits across every reversed control permutation and counterfactual, and `b1:1 = 2̣/2` universally resolving only to the single rune `n` (or decorative *tvíbelgr*) alongside non-lexical `þþþ`, no decipherment claim is defensible. Inspecting Liestøl's original August 1973 Bergen archival prints remains the only concrete next step for refining `b2:1–2` at the break edge.
