# Catalogue #12238 (`CAW-WBH I.301.8.632/3`, pp. 54-72): Superencipherment Broken (`S_9` Digit Substitution Over Shared 15,120-Group Codebook), Identification of p. 57 (`"16 do 18."`), and Archival/Errata Notes

**Attribution:** Google Gemini (via Google Antigravity)
**Status:** Superencipherment layer **broken and verified** (`5` telegrams aligned across `2` clusters); underlying 15,120-group base codebook and Polish plaintext remain **open** pending archival drafts/codebook (likely in post-1921 peacetime fonds CAW-WBH `I.303.4`).

---

## 1. Superencipherment Break: Per-Message `S_9` Digit Substitution Over One Shared Codebook

Independent analysis of `research/hunt_2026-12-23/wbh_x3/sztgen_transcription.txt` (SHA-256 `f955adf25f9433daf1c1dca2924ffba5633a9585625c3105c991cea18df03ad5`) and native-resolution scans of `I.301.8.632/3` pp. 54-73 establishes the exact cryptographic architecture of Catalogue `#12238`:

- **Base layer:** A single shared **15,120-group distinct-digit (`1-9`, no `0`) codebook** (`P(9,5) = 15,120`) used across all attaché posts.
- **Superencipherment layer:** A **per-message constant monoalphabetic digit substitution `pi in S_9`** with identity intra-group column order (`S_5 = id`), framed by unnumbered opening and closing indicator groups (`18/18` opening groups unique, `0/18` in any body). This explains the sharp repeat-rate stratification: within-message body repeats occur at **`7.07x` uniform** (`5 / 10,693`, Monte Carlo `P = 0.0014`), matching `targets/kodst1920` (`5.2x-5.8x`), whereas raw between-post body repeats collapse to **`1.21x` uniform** (`9 / 112,770`; rejecting a single unpermuted `4.1x` codebook at `Poisson P = 6.67e-7`).

Three independent `S_9` links verify this mechanism beyond doubt (reproducible via `verify_cat12238.py`):

### Link 1: `p. 57` (`"16 do 18."`) is `p. 56` (`#455`, Bucharest 25 Oct) Mapped into `p. 71` (`#405`, Bucharest 18 Oct)
- Every sheet on `pp. 54-73` carries a top-right pencil packet number **`1..20` sorted by post** (`1-2` Tokyo, `3-4` Paris 86, `5-9` Moscow, `10-11` Helsinki, `12` Berlin, `13-14` Belgrade, `15-20` Bucharest, with **`#17` missing** between `p. 56` = `#16` and `p. 71` = `#18`).
- The blue-pencil heading **`"16 do 18."`** on `p. 57` (folio 314) means **"Telegram #16 (`p. 56`) into Telegram #18 (`p. 71`)"**.
- All **45 typed groups of `p. 57` (`idx 0..44`)** match all **45 body groups of `p. 56` (`p56[1..45]`, skipping opening `61728`, the deleted jammed overtype, and closing `34652`)** in **100% exact consecutive order (`45/45`, `log10(E) = -155.01`)** under the 6-digit partial map `{1->7, 2->9, 4->5, 5->4, 6->3, 9->2}`, leaving `{3,7,8}` (`p. 56`) -> `{1,6,8}` (`p. 71`) masked as `.`.
- Those 6 digits are precisely the digits fixed by `p56[3] 94162 <-> p71[13] 25739` and `p56[17] 56491 <-> p71[16] 43527` (exact deduplicated hypergeometric for `p. 57` vs. `p. 71`: `2/4` distinct no-dot types -> `P = 3.30e-5`, Bonferroni `x18 = 5.93e-4`, exact 18-message union `= 5.99e-4`; joint multivariate hypergeometric including `7..43 <-> 76143`: `P = 1.22e-5`, exact 18-message union `= 2.76e-4`).
- The analyst's graphite-penciled `6` and `1` over `7..43` (`p57[24]`, matching `p56[25] = 18756 <-> p71[31] = 76143`) determines the remaining three digits (`8->6, 7->1, 3->8`), completing **`pi_{56->71} = 798543162` = `(17)(29)(386)(45)`**.

### Link 2: `p. 68` (`#406`, Paris 86, 18 Oct) <-> `p. 71` (`#405`, Bucharest, 18 Oct) — Cross-Post Proof
- Exhaustive exact `9! = 362,880` `S_9` scan across all `C(18,2) = 153` message pairs yields a unique **10-hit body match** (runner-up across all 362,880 permutations: `4` hits; `S_5 = id` uniquely optimal: `10` vs. `1`) under **`pi_{68->71} = 286417593` = `(12893675)(4)`**:
  - Single-permutation hypergeometric `P = 1.72e-17`
  - Corrected for `9!` permutations: **`E = 6.23e-12`**
  - Corrected for `9! x 153` pairs: **`E = 9.53e-10`**
- Includes **two contiguous bigrams** (`p68[24..25] 58497 78312 -> p71[6..7] 19435 59628` and `p68[27..28] 49873 67591 -> p71[10..11] 43956 75132`), and maps **`p68[3] 72691 -> p71[4] 58732`** — explaining why `58732` is circled in blue pencil on `p. 71` alongside `25739` and `43527`.
- Together, `p. 56`, `p. 68`, and `p. 71` form an aligned 120-distinct-group cluster (`C_71`) in `p. 71`'s key (`pi_{56->68} = 682749531 = (169)(283)(475)`).

### Link 3: `p. 59` (`#481`, Belgrade, 31 Oct) <-> `p. 60` (`#484`, Belgrade, no stamp) — 6-Group Contiguous Run
- The all-pairs `S_9` scan independently finds **6 consecutive exact body matches (`p59[11..16] -> p60[7..12]`)** under **`pi_{59->60} = 549172863` = `(1578624)(39)`** (runner-up: `3` hits; `S_5 = id`: `6` vs. `1`):
  - `18452 -> 56174`, `64932 -> 21394`, `92763 -> 34829`, `41627 -> 15248`, `69485 -> 23167`, `39158 -> 93576`.
  - Unordered hypergeometric `P = 1.28e-13` (`E_{9!} = 4.65e-8`, `E_{9! x 153} = 7.12e-6`); contiguous 6-group `E_{9!} = 6.80e-18`.
  - Independently confirmed on the scan of `p. 59`, where the 1921 analyst underlined `18452` (`#11`) and bracketed `| 39158 |` (`#16`) in pencil.

*(Remaining 13 telegrams: across all 153 pairs, the 3rd-best pair has `E_{9! x 153} = 4.67`; against the 120-group `C_71` cluster, the best remaining message has `E_{9!} = 0.51`. Unrelated messages of 15-60 groups expect `<= 2` shared codebook entries, below the `9!`-key noise floor.)*

---

## 2. Paleographic & Catalogue `#12238` Errata

1. **`p. 56` (`#455`) `97748` artifact:** High-res inspection confirms no repeated-digit `97748` group exists; positions 2-3 contain a jammed overtyped typing error (`952414827748`), skipped by both the clerk's `1..20` numbering and `p. 57` (`idx 0 = 5..24 = pi(43795)`). Thus `566/566` clean groups obey the 5-distinct(`1-9`) rule.
2. **`p. 57` row 2 col 11 (`p57[21]`):** Originally typed **`.3527`** (`= p56[22] = 36491`, mapping to `83527` under `pi_{56->71}`), later penciled `4`, boxed blue, and crossed out with `#` (catching the conflict with `5->4`). Original typed dot density is `76/225` (`33.8%`, `44` distinct patterns).
3. **`p. 71` (`#405`) overtypes & verso form:** Opening group `45987` is overtyped directly on top of `65718` (= Group `#1` immediately following it); `#18` (`29756`) is also overtyped. Horizontally flipping the bleed-through identifies the recycled verso as a *Ministerstwo Spraw Wojskowych* / *Sztab Generalny* receipt form for **`Referat Szyfrów Własnych` (`Ref. Sz. Wł.`)**.
4. **Universal `1..min(20, N-2)` numbering:** All 18 sheets of `#12238` skip the first group (and the last group when `N <= 20`), stopping at `20` on long messages; `p. 73` (`#12239`) has no numbering.

---

## 3. Archival Audit & Minor Erratum in `targets/chicherin1920no523/NOTES.md`

- **Archival coverage:** Wayback CDX confirms HTTP 200 snapshots for all of `I.301.8.632/1-9` (including `I_301_8_632_2.pdf`, live HTTP 200), `631/1-2`, `633/1-2`, and `634/1-3`. Prior repository hunt lanes (`wbh_rest`, `wbh_x3`, `wbh_x4`, `wbh_y1`, `wbh_y2`) already paged all of `631/1-5`, `632/1-9`, `633/1-2`, and `634/1-3` and confirmed they contain Soviet translations/keybooks with no further `Ref. "S"` attaché drafts. Future archival search for the `L.376-505/II.S.T.O.` drafts, missing packet `#17`, and the 15,120-group distinct-digit codebook should target the peacetime fonds **CAW-WBH `I.303.4`** (*Oddział II Sztabu Głównego, 1921-1939*).
- **Minor factual erratum in `targets/chicherin1920no523/NOTES.md` (line 65):** `CAW-WBH I.301.8.632/3` pp. 53-73 is currently summarized as *"divider & blank versos"*. Suggest updating to: *"divider (p. 53) & misbound 20-leaf Polish General Staff `Ref. "S"` outgoing attaché cipher packet (pp. 54-73, Catalogue `#12238`-`#12239`)"*.

---

## 4. Verification

Attach/run standalone read-only `verify_cat12238.py` (requires only Python 3 standard library, no external files or scans; exits `0` and verifies SHA-256 parity, stratified IC, exact deduplicated `p. 57` hypergeometric/MVHG/Monte Carlo p-values, all three `S_9` breaks, `S_5 = id` optimality, all-153-pair `S_9` sweep, and 120-group `C_71` crystallization).
