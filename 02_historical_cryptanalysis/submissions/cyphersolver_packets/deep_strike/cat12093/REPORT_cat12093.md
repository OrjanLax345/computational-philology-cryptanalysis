# Catalogue #12093 — Ukrainian Underground in Poland, MGB Cipher Notes (November 1950): Deep-Dive Archival & Cryptanalytic Audit

**License:** MIT License — Copyright (c) 2026 Google Gemini (via Google Antigravity).
**Verdict:** `TRAFFIC_CARD_ONLY` (unbroken after exhaustive archival sweep of HDA SBU `f. 13, spr. 372, t. 52`, GUSS/MGB OUN cipher files, 4× paleographic audit, and 14 control-verified cryptanalytic attack families).

---

## 1. Archival Context, Sweep & Prior-Work Check

- **Primary Document:** Branch State Archive of the Security Service of Ukraine (HDA SBU, Kyiv), `f. 13, spr. 372, t. 52`, ff. 216–218 plus one unnumbered leaf (`https://avr.org.ua/viewDoc/23540` through `23543`). Typed Russian translations *"Перевод с польского"* ("Translation from Polish") by Lt. Sabat (Управление 2-Н МГБ УССР, Kyiv), dated 5 November 1950, with 17 handwritten Latin-letter cipher blocks copied unread between clear recognition passwords (e.g., *"I come from Romek from Dillingen"*, *"From Vernygora"*, *"Near Olsztyn there is also our mama"*).
- **Gate 1 Prior-Work Check (`dbourdeau/cyphersolver`):** `0` hits for `12093`. Searching the full `8,122`-entry upstream catalogue confirms only one related Polish-area OUN-UPA cipher entry: **Cat #12094** (`IPN BU 1554/173`, 5 June 1946 OUN-UPA report with photocopied ciphers and codes — archive-only, not digitized online).
- **Full Tail Sweep of HDA SBU `f. 13, spr. 372, t. 52` (`avr.org.ua` `23520..23565`, `46` records):**
  - Confirmed that **`avr 23543` (`f. 218`) is the final leaf of `t. 52`** (`avr 23544` opens a different MGB collection).
  - Downloaded and visually inspected companion courier-notebook leaves **`avr 23531`** (`f. 204`, Ukrainian OUN jargon table naming Orlan, Orest, Zenon, Khren, Ren, 16 Nov 1950), **`avr 23533`** (`ff. 207–208`, Carpathian conference notes), **`avr 23535`** (`f. 210`, poem + expense list, 17 Nov 1950), **`avr 23536`** (`f. 211`, Polish cover-word table, 18 Nov 1950), **`avr 23537`** (`ff. 212–213`, Lt. Sabat's Polish cover-word tables for Polish regions/cities, Chuprynka, Bandera, Lebed, chemical ink), **`avr 23538`** (`f. 214`, Lt. Sabat's cover-word table + 5 letter-header indicators), and **`avr 23539`** (`f. 215`, Warsaw-suburb safehouse list). **No cipher key sheet or decipherment exists anywhere in `t. 52`.**
- **GUSS / MGB 1950 OUN Cipher Expertise Identification (`avr 7415, 7416, 8459–8460, 11792–11795, 11799, 11804`):**
  - `avr 11795` (4 December 1950 — a GUSS cryptanalytic expertise on an OUN cipher captured by 2nd Main Directorate MGB USSR `2/Н/96454` on 24 Nov 1950, the same directorate and month as Lt. Sabat's translations) documents a 10×10 OUN Polybius rectangle substituting **2 letters per plaintext letter** (*"Красавица Москва"* → `"лб.пе.ка.ли..."`).
  - This directly explains `f. 214`'s (`avr 23538`) header indicator **`"Написано шифром /2 буквы/"`** (*"Written in cipher (2 letters)"*). Because Catalogue `#12093` contains `70/120` odd-length words and `9` single-letter tokens, `#12093` is **not** that 2-letters-per-letter system, but rather `f. 214`'s other indicator: **`"Написано нашим шифром"` (*"Written in our cipher"*)**, whose key sheet is absent from `t. 52`.

### Archived Primary & Companion Scans (Verified Local SHA-256 Digests)

| File | Bytes | SHA-256 | Description |
|---|---:|---|---|
| `avr_23540.pdf` | 412089 | `c7845cbed3f81b94b5ea4264bb75375b58715c8100f12ce7fae6b5392defa987` | f. 216 (`avr 23540`): blocks `23540_B1`–`B3` |
| `avr_23541.pdf` | 383346 | `166bb7f827f0fb3939f1bc1f41a8599daac72e459b03504a26e0412d5f4737f9` | unnumbered leaf (`avr 23541`): blocks `23541_B1`–`B4` incl. `Avgi` & `Weaovsy` |
| `avr_23542.pdf` | 427055 | `95de2c74e6b1128e52aaa88e69d560f110afe84bc8bdbbb9a1dc8aee44abd89a` | f. 217 (`avr 23542`): blocks `23542_B1`–`B5` incl. `(Wiel pol)`, `Hrycia Rod` |
| `avr_23543.pdf` | 443322 | `6eac9eb6fff2635148f6593927eb9ca0945983e6df292091af5762a435321ef1` | f. 218 (`avr 23543`): blocks `23543_B1`–`B5` incl. `O.A.Y.`, `izjb 23` |
| `avr_23531.pdf` | 409959 | `370472333f6c255e9d65f10ebd29faa403e77332a19e223cccc4d1094d430967` | companion f. 204 (`avr 23531`): Ukrainian OUN cover-word list |
| `avr_23533.pdf` | 692106 | `eb227aef07b1d3668d5871cdc5f76dd4a4918a24baf484fbebdf94d11b793497` | companion ff. 207–208 (`avr 23533`): Carpathian conference notes |
| `avr_23535.pdf` | 404539 | `7599ca0ee8ded23c6307a572579653e770c455e27d908aa59a1ddeb24eef595d` | companion f. 210 (`avr 23535`): Ukrainian poem + expense list |
| `avr_23536.pdf` | 396218 | `4feec96a467c64902ee890a8319a8ff8ace72f3c39510f45953333f2c287ddba` | companion f. 211 (`avr 23536`): Polish cover-word list |
| `avr_23537.pdf` | 783199 | `91f7bb018bf6c004550cdbcdd89cfe140e7e2317cf01d19e81b5dfbd900d8442` | companion ff. 212–213 (`avr 23537`): Lt Sabat Polish cover-word tables |
| `avr_23538.pdf` | 419540 | `e6b6635612acc2b75d016934fa6e9b4c490f9f6489fce1dcf2320b2aeb7d4f4c` | companion f. 214 (`avr 23538`): cover-word table & cipher-header indicators |
| `avr_23539.pdf` | 265827 | `4287d68291796a4d66cc4798cf198d0acb3938b8da940deb02f53064b55315a0` | companion f. 215 (`avr 23539`): Warsaw suburb contact list |
| `avr_11795.pdf` | 249225 | `188d9fb421054a6f2f6fb37070c687bdfcbd887a8a8a25db7ee76bab9ee0e405` | GUSS cryptanalytic expertise (4 Dec 1950): 10×10 OUN 2-letter/letter cipher |

---

## 2. 4× (350 DPI) Paleographic Audit (`17` Blocks, `120` Words, `550` Letters)

Every contested glyph across all four cipher leaves was inspected at 4× native resolution in [cat12093_blocks.tsv](cat12093_blocks.tsv), yielding four ink-verified corrections over the initial reading plus a systematic inventory of diacritics and hand ambiguities:

| Block | Prior Reading | 4× Audited Reading | Ink Evidence |
|---|---|---|---|
| `23540_B1` | `ptybz` | **`ptyfz`** | Full descender loop + crossbar on `f`, identical to `Ebgfi` and `efgpu` on the same leaf. |
| `23540_B3` | `Wmppmtg` | **`Wmpputg`** | Clear 2-hump `u` directly beside 3-hump `m` in `W-m-p-p-u-t-g`. |
| `23542_B2` | `Hkzfcc` | **`Hkzfee`** | Two unmistakable looped `e` glyphs matching `Inelel` and `Ileo` on the same leaf. |
| `23543_B5` | `y gdojd` | **`J gdojd`** | Matches cursive capital `J` in `(J.eo)` on f. 217 and upstream catalogue reading. |

- **Preserved Polish Diacritics:** 4× crops confirm **three Polish dotted `ż`/`Ż` glyphs** (`Tseażrsys` on `23541_B4`, `Żfecayewt` on `23542_B1`, `Iknażuv` on `23542_B4`) and an acute accent on the initial glyph of `ikspw` (`23543_B2`), while `v` (`n=21`) is written distinctly from `w`, `u`, `n`, and `r` on the same lines (`Iknażuv r. wuzvag`).
- **Systematic Hand Ambiguities:** Lt. Sabat uses a tall looped-stem `t` at word end that closely resembles descender `f` (`Dyianuef/t`, `Dzsosf/t`, `oecf/t`, `Zmonf/t`, `Psf/t`, `otus/ofus`); all three `x` tokens (`Kxlzne`, `Zexoy`, `axmja`) show cursive overwriting resembling `z` or `r`; and capitalized initials in `Ze` (`23541_B2`), `Zexoy`, and `Zuao` (`23543_B3`) resemble cursive `E`/`Ł`.
- **Structural Clues:** `67/120` (`55.8%`) words are capitalized (mean length `5.22` vs `3.79` for lowercase), consistent with proper-noun contact addresses paired with house numbers (`14`, `45`, `23`) and clear anchors `(Wiel pol)`, `Dc/Do Hrycia Rod`, `O.A.Y.`.

---

## 3. Deterministic Statistical Fingerprint (4×-Audited Corpus)

All metrics reproduce bit-for-bit via `replay_cat12093.py` from `cat12093_blocks.tsv` and are benchmarked against empirical **160,179-letter Polish** (`IC = 0.05790`, within-word doubles `0.49%`; `6,907` Polish proper nouns: `IC = 0.05893`, doubles `0.58%`) and **11,398-letter Ukrainian *latynka*** (`IC = 0.05730`, doubles `1.04%`) corpora.

| Test | Observed | Baseline / Null | Statistical Result |
|---|---:|---:|---|
| Overall IC (`n=550` letters) | `0.04637` | `0.03846` (unif-26) / `0.04167` (unif-24) | `0/5,000` MC (`p < 2.0e-4`) vs both |
| Missing `q` / scarce `x` | `q=0`, `x=3` | `21.2` (`1/26`) | Bonf (`×26`): `q` `p=1.113e-08`, `x` `p=2.260e-05` |
| Peak letter `e` | `53` (`9.6%`) | `22.8` (`1/24`) | Bonf (`×24`) `p = 4.639e-07` |
| 24-letter flatness (no `q`, `x`) | `chi2 = 91.08` (`df=23`) | uniform 24-letter | `0/20,000` MC (`p < 5.0e-5`) |
| Four-leaf homogeneity (`23540–23543`) | `chi2 = 71.32` (`df=69`) | shared cipher across leaves | MC `p = 0.390`; **`e` is #1 on all 4 leaves (`10, 16, 12, 15`)** |
| Within-word double letters | `19 / 430` (`4.42%`) | `0.58%` Polish proper nouns; `1.04%` Ukr. *latynka* | **7.6× higher than Polish** (`13` even-pos, `6` odd-pos) |
| Word-initial double letters (`c[0]==c[1]`) | `5 / 111` (`4.50%`) | `~0.0%` Polish (`Sst, ll, kkaeb, Aa, kk`) | rules out any within-word monoalphabetic shift |
| Word-start (`pos=0`) vs interior (`pos>0`) | `chi2 = 40.07` (`df=23`) | shuffled word lengths | MC `p = 0.0148` (`v=0/21`, `z=12/26`, `w=10/22`, `e=6/53` at `pos=0`) |
| Interior (`pos>0`, `n=430`) IC & `e` | `IC = 0.04833`, `e = 47` (`10.9%`) | uniform `0.04167` | excludes cumulative ciphertext-autokey |
| Within-word mutual information (`lag 1..3`) | `lag1 = 1.0449 bits` | shuffled within words | `lag1` MC `p = 0.026`; `lag2` `p = 0.501`; `lag3` `p = 0.851` |
| Exact cross-leaf 7-gram (`We aovsy`/`Weaovsy`) | `23540_B1[62]`, `23541_B3[42]` | `5.907e-07` (unif-24) | **0/42 matches outside the 7-gram** at `d=20` (not in depth) |
| Combined periodic IC (`p=2..12`) | best `p=11`, `0.04794` | `2,000` shuffles | LEE MC `p = 0.666` (flat) |
| Per-block-restart periodic IC (`p=2..15`) | best `p=10`, `0.05022` | `2,000` shuffles | LEE MC `p = 0.135` (flat) |
| Per-word-restart periodic IC (`p=2..8`) | best `p=8`, `0.04813` | `2,000` shuffles | LEE MC `p = 0.1955` (flat) |
| Within-word `diff_IC` / `sum_IC` (`AZ26/25/24`) | `0.03846 / 0.04000 / 0.04124` | `0.03846 / 0.04000 / 0.04167` | exact random noise (zero-param autokey negative) |
| Word-half asymmetry (Bifid detector) | `chi2 = 24.85` (`df=23`) | `2,000` shuffles | MC `p = 0.3825` (flat) |
| All-pairs block depth (`ov >= 20`, 136 pairs) | max `kappa = 0.2917` (`7/24`) | `500` shuffles | LEE MC `p = 0.094` (not significant) |

---

## 4. Cipher Families Tested & Ruled Out (With Positive Controls)

1. **Monoalphabetic Substitution (Polish & Ukrainian *latynka*):** Simulated annealing (`40` restarts × `3,500` steps) on our 160k Polish quadgram/trigram/boundary LM recovered a 550-letter Polish control **100% verbatim** (`-8.951`), but stalled at gibberish (`-10.462`) on `#12093`. Independently excluded by `4.42%` within-word doubles and `5/111` word-initial doubles.
2. **Periodic Polyalphabetic (Vigenère / Variant Beaufort / Beaufort, `mod 26/25/24`):** Tested continuous (`p=2..12`, `16..35`), per-leaf (`p=2..10`), per-block-restart (`p=2..15`, `16..35`), and per-word-restart (`p=2..8`) under both Polish and Ukrainian *latynka* LMs — all LEE MC `p = 0.135–0.798`, all decryptions gibberish.
3. **2-Letter Keys & 2-Alphabet Alternating Substitution:** Exhaustive `676`/`625`/`576` 2-letter keys (continuous/block/word) returned the identity key `aa` above all non-trivial keys; 2-alphabet alternating SA (per-word and per-block) yielded gibberish.
4. **Progressive / Trithemius Affine Shifts (`a*i + b mod m`):** Exhaustive sweep over `a=1..m-1`, `b=0..m-1`, both signs, `m ∈ {24, 25, 26}`, continuous/block/word: `0` hits.
5. **Autokey (Plaintext & Ciphertext, Standard & Keyed Alphabet):** Exhaustive 1- and 2-letter seeds + unencrypted-`pos=0` autokey (`0` hits); zero-parameter within-word `diff_IC` equals exact uniform noise across `mod 26/25/24`; keyed-alphabet CT/PT autokey SA negative, and interior `pos>0` retains `IC = 0.04833` and `e = 47/430 (10.9%)`, mathematically excluding cumulative CT-autokey.
6. **Porta (`p=1..10`), Quagmire III Word-Reset (`p=2..5`), & Per-Block Affine/Caesar:** All negative.
7. **Fractionating & Digraphic Ciphers (Bifid 5×5 no-Q & Four-Square 5×5 no-Q):** Row/col/cell-swap SA verified on positive Polish controls (`p=7` Bifid recovered **100% exact Polish** `-13.787`; word-Bifid recovered readable Polish `-10.855` vs `-9.670`), yet `#12093` (word-by-word, block, `p=5/7/8`, and Four-Square) yielded gibberish; Playfair is independently excluded by `13` even-position within-word doubles (`9` block-even, `10` block-odd).
8. **Clear-Sentence Keys & Famous Polish/Ukrainian/OUN Running Keys:** `40+` Polish back-translations of the 7 clear sentences tested as running keys, acrostic keys, word-length Gronsfeld keys, and keyword-alphabet substitutions (`0` hits), plus `10` famous texts (*Ojcze nasz*, *Zdrowaś Maryjo*, *Jeszcze Polska*, *Szcze ne wmerla*, OUN Decalogue, *Rota*, *Bogurodzica*, `f. 210` poem: `0` hits).
9. **Transposition:** Route transposition negative; pure transposition cannot reduce Polish `IC` (`0.058–0.059`) to `0.04637` or inflate `v` (`21`) and `f` (`15`).

---

## 5. Honest Residual Diagnosis

The joint fingerprint of `#12093` — shared unigram distribution across all four leaves (`e` #1 on every leaf, `q=0`, `x<=3`, `chi2=91.08`), `4.42%` within-word doubles including `5/111` word-initial doubles, statistically significant word-boundary (`p=0.0148`) and lag-1 bigram (`p=0.026`) structure, three preserved Polish `ż`/`Ż` diacritics, an exact cross-leaf 7-gram (`We aovsy`/`Weaovsy`) with zero surrounding depth, and complete flatness across periodic (`p=2..35`) and autokey tests — combined with MGB hand-copying noise, points to an **irregular/non-periodic keyed-table or custom OUN field cipher** (`"нашим шифром"` on `f. 214`) that cannot be uniquely recovered ciphertext-only from 550 hand-copied proper-noun letters. Further progress requires locating the missing key sheet or original Polish manuscript outside HDA SBU `f. 13, spr. 372, t. 52` (e.g., Polish UB/IPN holdings such as `IPN BU 1554/173`, `1554/172`, or `1554/184`, or companion MGB operational files).
