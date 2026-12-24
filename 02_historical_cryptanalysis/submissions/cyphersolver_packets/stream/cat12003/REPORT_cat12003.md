# Traffic & Cryptologic Assessment Card: *S.M.S. Posen* `γα` Wireless Messages (5 November 1916, Catalogue #12003)

**Verdict:** `TRAFFIC_CARD_ONLY` (4-letter Imperial German Navy codebook traffic transcribed and structurally characterized; no surviving public 1916 codebook table located; zero plaintext claimed)  
**License:** MIT License (see `LICENSE`)  
**AI Attribution:** Google Gemini (via Google Antigravity)

---

## 1. Archival Provenance & Primary Scans

- **Repository:** U.S. National Archives and Records Administration (NARA), `RG 242`, `T1022`, roll `411` (`naId=336180363`), frames `706` (logbook pp. 93–94) and `708` (logbook pp. 95–96).
- **Source URLs:**
  - Frame 706: `https://catalog.archives.gov/id/336180363?objectPage=706`
  - Frame 708: `https://catalog.archives.gov/id/336180363?objectPage=708`
- **SHA-256 checksums of inspected archival master TIFFs (raw TIFFs excluded from this packet):**
  - `nara_336180363_p706_T1022-0411-00706.tif` (44,324,622 bytes, 7040×6296 px): `e91423bb945640d2430e60a08309f5a25f2a708f6a08fd5f8909e67e1445dacd`
  - `nara_336180363_p708_T1022-0411-00708.tif` (44,324,622 bytes, 7040×6296 px): `f6893455a9fc84f8884f1ceaa0e084b973358e3e7b64c38792035c139893690b`

---

## 2. Full Raw Ink Transcription (Native-Resolution & 1.5× Zoomed Crops)

Both target messages are sent **`wc → ua`**, carry the **`γα`** indicator before the 4-letter ciphertext body, and close with **`β` / `βgm`**. The `β` prefix on 2-letter routing/callsign indicators (`βna`, `βgm`, `βmg`, `βyw`, `βbj`, `βbü`, `βbw`, `βby`, `βül`, `βlf`, `βiü`) matches Room 40's documented *Kaiserliche Marine* `Beta` ship/station convention (*SKM* / *HVB* wireless doctrine). Notice the **non-standard Greek radio symbols** (`α`, `β`, `γ`, `ε`, `λ`) and German umlauts (`ä`, `ö`, `ü`) coexisting with Latin letters (e.g., `εejd` shows Greek `ε` directly beside Latin `e`).

### Message 1 — Frame 706 (p. 93 bottom → p. 94 top), `5/XI 1916`, `1:15 am`, `wc → ua` (`0113`)
- **Header:** `0113`, `βmg`, `βyw`, `γα`
- **Body (14 four-letter groups):**
  `oölv` `ügje` `cwls` `üvdl` `svbl` `λcwh` `efäü` `üyöb` `ceco` `λptl` `üiäz` `εögp` `üzsj` `öhpw`
- **Footer:** `β`, `βgm`

### Message 2 — Frame 708 (p. 95), `5/XI 1916`, `2:50 am`, `wc → ua` (`0227`)
- **Header:** `0227`, `βbj`, `βbü`, `βbw`, `βby`, `γα`
- **Body (19 four-letter groups):**
  `hbäl` `βhzs` `sdλd` `iuxb` `üiγb` `εejd` `vdüg` `zöλd` `wtbl` `öhpw` `ljyb` `βhzö` `pixs` `üowe` `iüuo` `söλd` `izrε` `zöλd` `buxb`
- **Footer:** `β`, `βgm`

### Sibling 3-Letter `γα` Context Messages on the Same Two Frames (11 Groups)
- **Frame 706, `12:57 am`, `üe → wc` (`0049`):** `βna`, `βgm`, `γα` → `αiε` `kvü` `kdf` `oür` `dos` `εüz` `koü` → `β`, `βlf`
- **Frame 706, `1:07 am`, `αü → oo` (`0103`):** `βül`, `wgz`, `2316`, `γα` → `his` → `β`, `βiü`
- **Frame 708 (p. 96), `3:08 am`, `üt → wc` (`0302`):** `βna`, `βgm`, `βül`, `γα` → `αis` `kvh` `koe` *(page ends; continuation on frame 709 not fetched)*

*(Alternative Kurrent glyph readings — `cwls`/`rwls`, `λcwh`/`λcwk`, `ceco`/`rero`, `βhzs`/`βhzo`, `üiγb`/`üifb`, `iüuo`/`iüno`, `izrε`/`izve`, `kvh`/`kvk`, `koe`/`kve` — are logged explicitly in `cat12003_groups.tsv`.)*

Note also that frames 706 and 708 contain separate **`chif`**-marked 4-letter messages (`0115`, `0207`, both `vå → wc`), distinct from the `γα` traffic documented here.

---

## 3. Structural & Statistical Findings

1. **Non-substitution codebook profile:** Across the `33` target 4-letter groups (`31` unique, `132` symbols, `28` distinct), **`IC = 0.03898`** (`m1 = 0.03896`, `m2 = 0.04000`) and **`H = 4.5852` bits/char** — far below German monoalphabetic plaintext (`IC ≈ 0.0762`), consistent with a 4-letter naval codebook or superenciphered codebook.
2. **Striking symbol exclusions (`a, m, n, q` absent):**
   - Union alphabet across all `44` `γα` groups (`165` symbols, 4-letter + 3-letter): `30` symbols (`bcdefghijkloprstuvwxyzäöüαβγελ`). The four Latin letters **`{a, m, n, q}` never appear once** (`P = 1.07×10^-9` under a uniform 34-symbol alphabet), even though the same clerk writes `a`, `m`, and `n` cleanly in headers (`βna`, `βgm`, `βmg`, `γα`).
   - Within the `33` four-letter groups specifically, **`{a, k, m, n, q, α}` are absent** (`P = 7.41×10^-12`), whereas `k` occurs `5×` in the 11 three-letter sibling groups (`kvü`, `kdf`, `koü`, `kvh`, `koe`) and `α` occurs `2×` (`αiε`, `αis`).
3. **Cross-message & intra-message repeats and suffix families:**
   - **Exact cross-message repeat:** **`öhpw`** occurs in both `0113` (`#14`, final group) and `0227` (`#10`).
   - **Exact intra-message repeat:** **`zöλd`** occurs twice in `0227` (`#8` and `#18`).
   - **Shared suffix/prefix families:** `-λd` accounts for **`4/19` (`21.1%`)** of `0227` (`sdλd`, `zöλd`, `söλd`, `zöλd`, with **`-öλd` = `3/19`**); `-uxb` appears twice in `0227` (`iuxb`, `buxb`); `βhz-` appears twice in `0227` (`βhzs`, `βhzö`); and `-bl` spans both messages (`svbl` in `0113`, `wtbl` in `0227`).
4. **Positional clustering:**
   - **`pos 0` (`IC = 0.0625`):** `ü` opens **`7/33` (`21.2%`)** of all target groups — and **`5/14` (`35.7%`)** of `0113` (`ügje`, `üvdl`, `üyöb`, `üiäz`, `üzsj`).
   - **`pos 3` (`IC = 0.0682`):** `{d, b, l}` close **`15/33` (`45.5%`)** of all target groups (and `{d, b}` close `9/19 = 47.4%` of `0227`).

---

## 4. Verification & Reproducibility

### Reproduced in `replay_cat12003.py` (stdlib-only)
- Exact 44-row transcription parity (`33` target 4-letter + `11` context 3-letter groups) with `cat12003_groups.tsv` and `cat12003_verified.json`.
- 28-symbol 4-letter and 30-symbol union alphabets, missing sets, and exact `P`-values.
- `IC`, entropy, exact repeats (`öhpw`, `zöλd`), suffix/prefix families (`-λd`, `-öλd`, `-uxb`, `βhz-`, `-bl`), and positional clustering (`pos 0` `ü = 7/33`, `pos 3` `{d,b,l} = 15/33`).

### Additional Exploratory Sweeps
- Prior-work check on `dbourdeau/cyphersolver` issues returned `0` hits for `12003`, `336180363`, and `γα`.
- Public web search confirmed no complete online table or key for the November 1916 Imperial German Navy 4-letter `γα` codebook (*SKM*/*HVB* lineage).
- Period `1–12` IC sweep showed no strong polyalphabetic plaintext spike across the concatenated 4-letter stream.
