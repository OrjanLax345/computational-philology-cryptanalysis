# Catalogue #12238 Analysis Report: Polish General Staff `Ref. "S"` Cipher Telegrams (CAW-WBH I.301.8.632/3, pp. 54-72)

**Attribution:** Google Gemini (via Google Antigravity)
**Verdict:** `SUPERENCIPHERMENT_BROKEN_CODEBOOK_OPEN` — The superencipherment layer is **broken and proven** (a single shared 15,120-group distinct-digit codebook superenciphered by a per-message constant monoalphabetic digit substitution `pi in S_9` with identity intra-group position order `S_5 = id`, framed by unnumbered opening and closing indicator groups), aligning **5 telegrams across 2 clusters** with E-values down to `10^-155` and `9.53e-10` (Bonferroni-corrected over all `9! x 153` trials). The underlying 15,120-group base codebook and plaintext remain **unrecovered** (ciphertext-only with respect to codebook key material; companion drafts likely reside in post-1921 peacetime fonds CAW-WBH `I.303.4`).

---

## 1. Executive Summary of Breakthroughs

1. **Full Identification of PDF p. 57 (`"16 do 18."`, folio 314) & Exact `S_9` Link #1 (`p. 56 -> p. 57 -> p. 71`):**
   - Previously described in `research/hunt_2026-12-23/wbh_x3/messages.json` as an undated analyst worksheet of dotted partial groups.
   - All 20 leaves (`pp. 54-73`) carry a top-right pencil packet numbering **`1..20` sorted by attaché post** (`1-2` Tokyo, `3-4` Paris 86, `5-9` Moscow, `10-11` Helsinki, `12` Berlin, `13-14` Belgrade, `15-20` Bucharest, with **`#17` missing** between `p. 56` (`#16`, 25 Oct) and `p. 71` (`#18`, 18 Oct)).
   - The blue-pencil header **`"16 do 18."`** on `p. 57` means literally **"Telegram #16 (`p. 56`, `#455` Bucharest 25 Oct) converted into the key of Telegram #18 (`p. 71`, `#405` Bucharest 18 Oct)"**.
   - Every single one of the **45 groups on `p. 57` (`idx 0..44`)** matches the **45 body groups of `p. 56` (`p56[1..45]`, skipping opening `61728`, the deleted jammed overtype, and closing `34652`)** in **100% exact consecutive order (`45/45`, `log10(E) = -155.01`)** under the 6-digit partial `S_9` substitution `{1->7, 2->9, 4->5, 5->4, 6->3, 9->2}`, leaving `{3,7,8}` (`p. 56`) -> `{1,6,8}` (`p. 71`) masked as `.`.
   - Those 6 digits are **precisely** the 6 digits determined by the two exact group alignments between `p. 56` and `p. 71` (`p56[3] 94162 <-> p71[13] 25739` and `p56[17] 56491 <-> p71[16] 43527`). The analyst's subsequent graphite-penciled `6` and `1` over `7..43` (`p57[24]`, corresponding to `p56[25] = 18756 <-> p71[31] = 76143`) fixes the remaining 3 digits `{8->6, 7->1, 3->8}`, completing the full bijection **`pi_{56->71} = 798543162` = `(17)(29)(386)(45)`**.
   - Native 6x inspection resolves `p. 57` row 2 col 11 (`p57[21]`): it was originally typed **`.3527`** (= `p56[22] = 36491`, whose true `p. 71`-key value is **`83527`**), later hand-edited in pencil to `4`, boxed in blue, and then crossed out with diagonal strokes and `#` once the conflict with `5->4` was caught.

2. **Cross-Post `S_9` Link #2 (`p. 68` `#406` Paris 86, 18 Oct <-> `p. 71` `#405` Bucharest, 18 Oct):**
   - An exhaustive `9! = 362,880` exact `S_9` scan across all `C(18, 2) = 153` telegram pairs discovers a sharp unique peak between **`p. 68` (`K = 54` body groups)** and **`p. 71` (`K = 34` body groups)**: **10 exact body codegroup matches** (runner-up across all 362,880 permutations: 4 hits) under **`pi_{68->71} = 286417593` = `(12893675)(4)`**, with **`S_5 = (0,1,2,3,4)`** uniquely optimal (10 hits vs. 1 for every non-identity position permutation).
   - Exact hypergeometric p-value: **`1.72e-17`** (single permutation), **`E = 6.23e-12`** after `x 362,880`, and **`E = 9.53e-10`** after `x 362,880 x 153` pairs.
   - The 10 matches include **two contiguous bigrams** (`p68[24..25] -> p71[6..7]` and `p68[27..28] -> p71[10..11]`), AND **`p68[3] 72691 -> p71[4] 58732`**, explaining the fourth marked group (third blue-circled, `58732`) on `p. 71` that does not appear on `p. 57`.
   - Because `p. 68` (Paris) and `p. 71` (Bucharest) were sent to **different posts on the same day (18 Oct, consecutive serials `#405` and `#406`)**, this proves that **all attaché posts used one shared 15,120-group distinct-digit codebook** superenciphered by a per-message `S_9` digit substitution.

3. **Contiguous 6-Group `S_9` Link #3 (`p. 59` `#481` Belgrade, 31 Oct <-> `p. 60` `#484` Belgrade, no stamp):**
   - The all-pairs `S_9` scan independently discovers **6 consecutive exact body codegroup matches** (`p59[11..16] -> p60[7..12]`, the entire second half of `p. 60`'s body right up to its closing indicator `91768`) under **`pi_{59->60} = 549172863` = `(1578624)(39)`** (runner-up: 3 hits; `S_5 = id` uniquely optimal: 6 vs. 1).
   - Unordered exact hypergeometric p-value: **`1.28e-13`** (`E = 4.65e-8` after `x 362,880`; `E = 7.12e-6` after `x 362,880 x 153`). Accounting for 6-group contiguity gives **`E = 6.80e-18`** even after `x 362,880` permutations and all `32 x 7 = 224` offsets.
   - Native 4x visual inspection of `p. 59` (`#481`) reveals that the 1921 analyst **independently underlined `18452` (`#11`) and bracketed `| 39158 |` (`#16`) in pencil** — marking the exact first and last groups of this 6-group run.

---

## 2. Prior-Art Sweep & Archival Audit (`I.301.8.631-634`)

### Repository & Catalogue Sweep
- **Catalogue status (`catalogue.json`, `docs/solve/12238.html`):** Open (`id: 12238`, `cls: B`). All 55 other entries in `catalogue.json` containing `>= 6` five-digit distinct non-zero strings were audited; **zero** other Polish military telegrams use the `P(9,5) = 15,120` distinct-digit (`1-9`, no `0`) group shape (the August-November 1920 `I.301.8.640` / `Kod St I` series, e.g., `#6567`, `#6572`, `#6578`, all contain `0`s and repeated digits).
- **Corpus parity:** `verify_cat12238.py` embeds `research/hunt_2026-12-23/wbh_x3/sztgen_transcription.txt` verbatim and verifies its exact LF-normalized SHA-256 (`f955adf25f9433daf1c1dca2924ffba5633a9585625c3105c991cea18df03ad5`): 18 telegrams (`pp. 54-56, 58-72`), 568 raw tokens = 566 valid 5-distinct(`1-9`) groups + 2 `p. 56` overtype placeholders (`?????`, `97748`), plus `p. 73` (`#12239`, 22 groups, 16 with `0` or repeats).
- **Erratum in `targets/chicherin1920no523/NOTES.md`:** Line 65 describes `CAW-WBH I.301.8.632/3` pp. 53-73 as "divider & blank versos". In reality, p. 53 is a section divider (`XII-arm / 47-dyw.`, fol. 310), p. 74 resumes Red Army XII Army translations (`22/I 1920`, fol. 331), and **pp. 54-73 (fols. 311-330) are this misbound 20-leaf Polish General Staff `Ref. "S"` attaché cipher packet** (`#12238` + `#12239`).

### Wayback CDX & Upstream Coverage Audit (`I.301.8.631-634`)
Wayback Machine CDX queries confirm HTTP 200 archived snapshots for all nine parts of `I.301.8.632` (`632/1`-`632/9`), plus `631/1-2`, `633/1-2`, and `634/1-3` (notably confirming `I_301_8_632_2.pdf` at `20200703135707id_` returns live HTTP 200 `application/pdf`, 86.8 MB, and `I_301_8_632_4.pdf` at `20200706004830`, 73.9 MB). Cross-referencing all upstream WBH hunt inventories confirms that **every single part of `631/1-5`, `632/1-9`, `633/1-2`, and `634/1-3` has already been paged**:

| Archival Unit | Wayback CDX (200) | Upstream Paging Coverage & Contents |
|---|---|---|
| `I.301.8.631/1-5` | Confirmed (`631/1-2` CDX + `631/3-5` paged) | Cipher Bureau notebooks of recovered foreign/Soviet key tables (nos. 35-44); no Polish own-cipher traffic (`wbh_rest`, `wbh_x3`). |
| `I.301.8.632/1` | `20200703155959` (87.1 MB) | XII Army Soviet operational translations, Jan-Aug 1920 (`chicherin1920no523/NOTES.md`). |
| `I.301.8.632/2` | `20200703135707` (86.8 MB, live 200) | Typed Polish translations of read Soviet telegrams, pp. 1-130; no ciphertext (`wbh_rest`). |
| `I.301.8.632/3` | `20200703133342` (82.1 MB) | XII Army Soviet translations pp. 1-52, 74-130; **misbound 20-leaf `Ref. "S"` attaché packet on pp. 54-73** (`wbh_x3`). |
| `I.301.8.632/4` | `20200706004830` (73.9 MB) | XII Army / 44th div. / Dnieper flotilla 1920 translations, pp. 1-130; no ciphertext (`wbh_y1`). |
| `I.301.8.632/5-6` | `20200703142446` / `164655` | Soviet extracts & translations 1919-1921, pp. 1-130 each; no ciphertext (`wbh_x3`). |
| `I.301.8.632/7-9` | `20200703141358` / `142725` / `164713` | Soviet naval/communications translations 1919-1921; no Polish `Ref. "S"` attaché traffic (`wbh_x4`, `wbh_y1`). |
| `I.301.8.633/1-2` | `20200703192205` / `20200704154232` | Translations of Soviet ciphergrams (`wbh_y2`). |
| `I.301.8.634/1-3` | `20200706013250` / `20200703140730` / `194432` | 1919-1920 political/military radiotelegrams (`wbh_y2`). |

**Archival conclusion:** Because `I.301.8` is the wartime 1919-1921 NDWP Division II Soviet-interception fonds (into which this 20-leaf autumn 1921 `Ref. "S"` packet was misbound), the companion outgoing plaintext drafts (`L.376-505/II.S.T.O.`), the missing packet `#17` (Bucharest, 18-25 Oct), and the 15,120-group `Referat Szyfrów Własnych` attaché codebook belong to the **post-1921 peacetime fonds CAW-WBH `I.303.4` (*Oddział II Sztabu Głównego / Generalnego, 1921-1939*)**, which is not digitized in the 2020 WBH centenary batch.

---

## 3. Native-Resolution Paleographic Audit (4x-6x Scans)

1. **Universal `1..min(20, N-2)` Clerk Numbering & Indicator Framing (All 18 Telegrams):**
   - Visual inspection of all 18 telegrams (`pp. 54-56, 58-72`) confirms that **18/18** begin pencil numbering `1` at the **second** cipher group, skipping the opening group (`18/18` unique, `0/18` appearing in any body).
   - On all **8** short messages (`N <= 20`: `pp. 54, 55, 60, 63, 64, 65, 69, 72`), numbering runs `1..N-2`, leaving both the opening and closing groups unnumbered. On all **10** long messages (`N >= 24`), numbering stops at **`20`**, frequently marking `x` after `#15` and `/` or `x` after `#20`. On `p. 58` (`#496` Tokyo), closing `12748.-` is explicitly bracketed in pencil. On `p. 73` (`#12239`, `L.376`), there is **zero** pencil numbering.
   - `p. 57`'s exact 45-group transcription of `p. 56` (`p56[1..45]`, omitting `p56[0] = 61728` and `p56[46] = 34652`) and `p. 60`'s 6-group run ending at `p60[12]` (omitting `p60[13] = 91768`) independently confirm that **both the first and last groups are non-body indicators/framing groups**.
2. **`p. 56` (`#455`, Bucharest 25 Oct) `97748` Artifact Resolved:**
   - 4x scan confirms positions 2-3 after `61728` contain a run-together jammed overtype (`952414827748`). Both the clerk's numbering (`1` at `43795`) and `p. 57` (starting at `5..24 = pi(43795)`) skip it entirely. Thus **100% of genuine cipher groups (`566/566`) obey the 5-distinct(`1-9`) rule**.
3. **`p. 57` (`"16 do 18."`) Two-Layer Ink/Pencil Audit & Checkmark Structure:**
   - **Row 2 col 11 (`p57[21]`):** Originally typed **`.3527`** (`= p56[22] = 36491 -> 83527`), later penciled `4` over the period, boxed in blue, and crossed out with diagonal graphite strokes + `#`.
   - **Row 3 col 3 (`p57[24]`):** Originally typed **`7..43`** (`= p56[25] = 18756 -> 76143`), later penciled `6` and `1` above the two periods and boxed in graphite pencil (matching graphite-boxed `76143` on `p. 71`).
   - **Blue/Red `✓` Checkmarks (Rows 2-5):** Every single 0-, 1-, and 2-dot group in rows 2-5 (`28/28`) carries a checkmark or box (`19` blue `✓`, `6` red `✓`, `1` graphite box + red `✓`, `2` blue boxes), while **all 6 three-dot groups (`6/6`)** (`7...2`, `9.3..` x2, `2...9`, `.3.9.`, `..35.`) are left unchecked.
4. **`p. 71` (`#405`, Bucharest 18 Oct) Overtypes & Reverse Form:**
   - 6x zoom shows the opening group is **`45987` overtyped directly on top of `65718`** (= Group `#1` immediately to its right; digit pairs `4/6, 5/5, 9/7, 8/1, 7/8`), showing the typist accidentally started typing Group `#1`, backspaced to overtype the opening indicator `45987`, then typed `65718`. Group `#18` (`29756`) is likewise overtyped (`2/9, 9/1, 7/2, 5/5, 6/8`).
   - Horizontally flipping `p. 71` reads the recycled reverse printed form: a *Ministerstwo Spraw Wojskowych* / *Sztab Generalny* cipher-distribution receipt instructing confirmation to **`"Referat Szyfrów ..."`** and **`"w Referacie Sz. Wł."`** (*Referat Szyfrów Własnych*, Own-Cipher Section).
5. **Security-Audit Origin of the Packet:**
   - The post-sorted `1..20` numbering, standardized `1..20` body counting, boxed internal repeats (`57986` on `p. 61`, `59618` on `p. 70`), penciled `#11-#16` brackets on `p. 59`, blue-circled `58732`/`25739`/`43527` on `p. 71`, and the partial-key conversion sheet `p. 57` (`"16 do 18."`) collectively indicate a **contemporary Polish General Staff (`Ref. "S"` / `Ref. Sz. Wł.`) security audit** testing whether cross-message group collisions allowed an attacker to bridge the per-message `S_9` keys.

---

## 4. Exact Statistical & Cryptanalytic Verification (`verify_cat12238.py`)

### 4.1 Corrected Deduplicated Hypergeometric & Monte Carlo Statistics for `p. 57` vs. All 18 Telegrams
Because `p. 57`'s visible digits come strictly from `{2,3,4,5,7,9}` and dots `.` match only distinct digits from `{1,6,8}`, the match sets of all distinct patterns on `p. 57` are **100% pairwise disjoint** subsets of the `15,120`-group space (`P(3,k)` groups for a `k`-dot pattern: `1, 3, 6, 6` for `k = 0, 1, 2, 3`). Treating each message's `K` distinct groups as draws without replacement gives exact hypergeometric and multivariate hypergeometric p-values with zero double-counting of repeated tokens:

| Model (`p. 57` Original Layer) | Dots (`/225`) | Distinct Patterns (`0/1/2/3`-dot) | Disjoint Match Space `M` (`nodot` / `dot`) | `p. 71` `nodot >= 2` Exact HG (`Bonf x18` / `Union18`) | `p. 71` Joint `(nodot>=2 & dot>=1)` MVHG (`Bonf x18` / `Union18`) | `p. 71` Pooled `total >= 3` HG |
|---|---:|---|---:|---|---|---|
| **Model A (paleographic orig, `r2c11 = .3527`)** | `76` (`33.8%`) | `44` (`4 / 12 / 23 / 5`) | `208` (`4` / `204`) | **`3.30e-5`** (`5.93e-4` / `5.99e-4`) | **`1.22e-5`** (`2.20e-4` / `2.76e-4`) | `1.31e-2` |
| **Model B (`r2c11 = 43527`)** | `75` (`33.3%`) | `43` (`4 / 11 / 23 / 5`) | `205` (`4` / `201`) | **`3.30e-5`** (`5.93e-4` / `5.99e-4`) | **`1.21e-5`** (`2.17e-4` / `2.73e-4`) | `1.26e-2` |

- **Exact Monte Carlo (`N = 50,000`, seed 2026, Model A, all 18 telegrams simultaneously):** `P(any of 18 has nodot >= 2) = 4.40e-4` (`22/50,000`); `P(any of 18 has nodot >= 2 AND dot >= 1) = 2.20e-4` (`11/50,000`).
- **Other 17 telegrams combined:** Only `8` distinct dotted matches (`0` no-dot matches) across `525` distinct per-message groups vs. `7.22` expected under uniform chance (`525 x 208 / 15,120`).

### 4.2 Exact Superencipherment Links & All-153-Pair `S_9` Sweep
| Link | Messages | Recovered `S_9` Permutation (`123456789 ->`) | Cycles | Body Matches (Runner-up) | Exact Hypergeometric `P` | Corrected `E`-value (`x 9!` / `x 9! x 153`) | Independent Structural / Archival Confirmation |
|---|---|---|---|---:|---|---|---|
| **#1** | `p. 56` (`#455` Buch. 25 Oct) -> `p. 71` (`#405` Buch. 18 Oct) via `p. 57` | `798543162` | `(17)(29)(386)(45)` | `45/45` (`p56->p57`); `3` (`p56->p71`) | `10^-159.8` (`p56->p57`) | `log10(E) = -155.01` (`p56->p57`) | `"16 do 18."` header; `r2c11 = .3527 -> 83527` `#`; `r3c3 = 7..43 -> 76143` penciled `6,1`. |
| **#2** | `p. 68` (`#406` Paris 18 Oct) -> `p. 71` (`#405` Buch. 18 Oct) | `286417593` | `(12893675)(4)` | **`10`** (`4`) | **`1.72e-17`** | **`6.23e-12`** / **`9.53e-10`** | 2 contiguous bigrams (`p68[24..25]->p71[6..7]`, `p68[27..28]->p71[10..11]`); `p68[3]=72691 -> p71[4]=58732` (circled blue on `p. 71`); `S_5 = id` (`10` vs `1`). |
| **#3** | `p. 59` (`#481` Belgr. 31 Oct) -> `p. 60` (`#484` Belgr.) | `549172863` | `(1578624)(39)` | **`6`** (`3`), **all 6 contiguous** | **`1.28e-13`** | `4.65e-8` / `7.12e-6` (**`6.80e-18`** contiguous) | `p59[11..16] -> p60[7..12]`; 1921 analyst underlined `p59[11]` and bracketed `p59[16]` in pencil; `S_5 = id` (`6` vs `1`). |

- **Derived composition (`p. 56 -> p. 68`):** `pi_{56->68} = pi_{68->71}^{-1} o pi_{56->71} = 682749531 = (169)(283)(475)`.
- **Aligned Cluster `C_71` (`p. 56 + p. 68 + p. 71` in `p. 71`'s canonical key):** `133` body tokens -> `120` distinct codegroups, yielding `13` aligned cross-message hits / `5,796` pairs (`33.91x` uniform).
- **Why the remaining 13 telegrams do not snap into `C_71` blindly:** Across all `153` pairs, the 3rd-best pair (`p67-p70`, 5 hits) has `E_{9! x 153} = 4.67` (pure noise). Scanning each remaining message against the 120-group `C_71` cluster yields a best `E_{9!} = 0.51` (noise floor): at `kodst1920`'s `4.1x` cross-message repeat rate, an unrelated 60-group message expects only `60 x 120 / 15,120 x 4.1 = 1.95` true hits against `C_71`, well below the 6-hit `9!`-key noise floor.
- **Stratified raw-text IC (explaining why raw between-post repeats vanish):** Same-message body-only repeats occur at **`7.07x` uniform** (`5/10,693`, MC `P = 0.0014`) because `pi` is constant within each message, whereas raw between-post body-only repeats collapse to **`1.21x` uniform** (`9/112,770`; rejecting a single unpermuted `4.1x` codebook at `Poisson P = 6.67e-7`) because each message uses a distinct `S_9` permutation `pi`.
- **Negative controls:** Constant shifts mod 9 (`k = 1..8`: `7-11` hits vs. `10.58` expected) and non-identity `S_5` intra-group column permutations are all null. Opening and closing groups do not map into each other under `pi`, consistent with unpermuted key-table/session indicators.

---

## 5. Deliverables & Reproducibility

- `verify_cat12238.py` — Standalone read-only Python verifier (exits `0` without external files, PDFs, or images; embeds `sztgen_transcription.txt` with SHA-256 verification; supports `--write-json`).
- `cat12238_verified.json` — Complete programmatic verification output emitted by `verify_cat12238.py --write-json`.
- `REPORT_cat12238.md` — This full technical report.
- `ISSUE_DRAFT_cat12238.md` — Concise publication-ready catalogue `#12238` and `chicherin1920no523/NOTES.md` update draft.
- `LICENSE` — Scoped MIT License (`Google Gemini (via Google Antigravity)`).
