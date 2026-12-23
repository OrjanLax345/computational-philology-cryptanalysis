# N B25 (BRM 0/9610, Bryggen, Bergen) — Epigraphic & *Jǫtunvillur* Assessment

**License:** MIT License (see `LICENSE`, Copyright (c) 2026).  
**Verdict:** **`TRAFFIC_CARD_ONLY`** (structural cipher proof & orthographic evaluation; full plaintext unresolved without double special pleading).  
**Catalogue ID:** `cat3895` | **Siglum:** `N B25` (`BRM 0/9610`)  
**Attribution:** Analysis prepared with assistance from Google Gemini (via Google Antigravity).

---

## 1. Executive Summary

The medieval Bryggen rectangular wooden stick **N B25** (`BRM 0/9610`, `175 × 16–17 × 13–14 mm`, dated archaeologically to **ca. 1250** by James Knirk as reported in Nordby 2018, p. 315) carries an eight-rune opening sequence `srþlr[<t]ssþ` before a colon divider (`:`), followed by the repeating 13-rune sequence `smnmUursmnmuh` on the broad face (Nordby Side `a` = Runor `§B`), plus `okuṭ` on the beveled end face (Nordby Side `b` = Runor `§A`).

Direct visual audit of **800 DPI crops of Nordby's autoptic drawing (2018, p. 145 Fig. 48, p. 315)** — explicitly disclosing **drawing-only evidence** (no open-access museum photograph of `BRM 0/9610` located on Runor or RuneS) — and exhaustive decryption across Nordby's attested *jǫtunvillur* tables (Fig. 42, p. 139, validated against `*B89a` p. 140 and `*B364b1` p. 141) establish four principal results:

1. **System identification via `a:05` self-correction:** Although all eight cipher runes `{s, r, þ, l}` lie inside the 4-rune *jǫtunvillur minni* alphabet as well as *meiri*, the carver's correction at `a:05` (`r[<t]`, writing `t` and correcting to `r`) matches **`jǫtunvillur meiri`** (where *Týr* → **`r`**) and **mathematically excludes `jǫtunvillur minni`** (where *Týr* → **`þ`**, never `r`).
2. **Exhaustive `meiri` evaluation:** Locking `a:05 = t` leaves **`1,296` candidate plaintexts** (`10.34` bits; `7,776` unconstrained `meiri`; `20,736` excluded `minni` control). Against our strictly 16-rune `YF_16` 20-name attested Old Norse lexicon (`CLEAN_ON_NAMES_8`, zero dotted/extended runes), **exactly one** string matches: **`þurstiin`** (*Þorsteinn*), which enciphers verbatim to **`srþlrssþ`**.
3. **Why `N B25` must remain `TRAFFIC_CARD_ONLY` (not overclaimed as a break):** As Nordby (2018, p. 145 & fn. 54) notes, `þurstiin` in ca. 1250 Bergen requires **two simultaneous non-standard spellings**: (a) **archaic `u` for `/o/`** in *Þór-* (despite `o` being available in `meiri` via *óss* → `s`, which would give **`ssþlrssþ`**, NOT `srþlrssþ` — and despite `B25b okuṭ` using distinct `o` on the very same stick and contemporary `B364a` writing `þostæin`!), and (b) **rare doubled `ii` for `/ei/`** (standard Bryggen spelling is `æi`, or `ei`, per Spurkland 1991: 116). Furthermore, `a:01 s` sits directly against the cut left edge where preceding rune(s) may be lost, and `a:04 l` bears a minor forked upper-right stroke merging toward `a:05`. No unambiguous 13th-century Bergen name survives without double orthographic special pleading.
4. **Statistical structure of the tail `a:09–a:21` (`smnmUursmnmuh`):** The tail contains `['h', 'm', 'u']`, **all outside the *jǫtunvillur* output alphabet** (`can_be_jotunvillur = False`). The 5-rune motif **`smnmu`** repeats verbatim at offsets `1` (`a:09–13`, with 3–4 interior dots on `a:13 U` omitted by Runor!) and `8` (`a:16–20`, plain `u`), separated by `ur` (`a:14–15`) and terminated by `h` (`a:21`). The approximate probability of *any* non-overlapping 5-gram repeat in a random 13-rune string over the 6-rune alphabet `{h, m, n, r, s, u}` is **`0.00129` (`0.13%`)**, confirming non-random internal structure (consistent with Nordby's suggestion of an unidentified system or repetitive motif).

---

## 2. Object Metadata, Source Verification & Discrepancies

| Field | Verified Value |
|---|---|
| Siglum & Inventory | `N B25` (`Bergen 25`), Universitetsmuseet i Bergen `BRM 0/9610` |
| Findspot | Bryggen, Bergen, Norway (WGS84: `60.3974, 5.32341`) |
| Material & Dimensions | Wood, rectangular stick, straight cut one end, oblique cut other end; `175 × 16–17 × 13–14 mm` (Nordby 2018, p. 315) |
| Dating | Archaeological correlation: **ca. 1250** (James Knirk, Nordby 2018, p. 315); Runor broad range: `1100–1500` |
| Cross-catalogue IDs | Runor UUID `d5d02bd5-bb00-41e4-b680-7a8f47965007`; SRDB URI `http://kulturarvsdata.se/uu/srdb/4c278a05-36c8-45c4-9994-a4f14ba97c75` |
| Photograph availability | **Drawing-only evidence.** No open-access museum photo of `BRM 0/9610` exists on Runor; visual audit rests on 800 DPI renders of Nordby's autoptic drawing (2018, p. 145 Fig. 48, p. 315). |

### Six Documented Discrepancies Across Primary Sources

1. **`a:05` correction vs. bind-rune:** Runor prints `t^r` (bind-rune) and Nordby p. 315 prints `t͡r`, whereas **Nordby Fig. 48 (p. 145) and prose (p. 316)** interpret `a:05` as a carver's self-correction **`r[<t]`** (carved `t`, corrected to cipher rune `r` for *Týr*).
2. **Dotted `a:13 U` omitted in Runor:** Nordby (pp. 144–145, 315) draws and reports **3 (possibly 4) interior dots** inside the `u`-bow; Runor prints plain `u`.
3. **`b:04 ṭ` uncertainty omitted in Runor:** Nordby (p. 315) prints `okuṭ`, noting the twig may be accidental so the intended rune is `i`; Runor prints plain `okui`.
4. **Swapped face labels:** Runor labels `§A = okui`, `§B = srþlt^rssþ : smnmuursmnmuh`; Nordby labels `a` = broad face (`srþl...`), `b` = beveled end face (`okuṭ`).
5. **Nordby p. 138 count slip:** Writes *"seks på Bryggen"* (six) while enumerating five Bryggen inscriptions (`*B25a, *B41a1, *B89a, *B364b, *B530`).
6. **Nordby p. 145 vs. p. 315 typography:** `a:13` appears as small-cap `U` on pp. 144–145 and italic `u` on p. 315.

### Verified Primary Sources & SHA-256 Inventory

| File | Source | Bytes | SHA-256 |
|---|---|---:|---|
| `runor_b25.html` | Runor entry `N B25` (`d5d02bd5-bb00-41e4-b680-7a8f47965007`) | 125,478 | `57000141ccdb04c41695b0895d9e6f7c668d6247dd9ce9781200e3565ba6ede1` |
| `Nordby_2018_Lonnruner.pdf` | Nordby 2018, *Lønnruner* (shared cache), pp. 138–145, Fig. 42, Fig. 48, pp. 315–316 | 29,412,566 | `bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0` |

---

## 3. First-Hand Epigraphic Audit (800 DPI) & Self-Correction Proof

Full rune-by-rune coding appears in `cat3895_groups.tsv`. Key 800 DPI observations from `b25_a1_a9_800dpi.png` (Nordby 2018, p. 145 Fig. 48):
- **`a:01` (`s`):** Short-twig `s` immediately beside the straight-cut left end (`—`); preceding rune(s) may have been cut away (Nordby p. 315).
- **`a:02` (`r`), `a:03` (`þ`):** Open-waist `r` and rounded-bow `þ` (strict R1 distinction maintained throughout).
- **`a:04` (`l`) & `a:05` (`r[<t]`):** On `a:04`, a small forked upper-right stroke angles toward the top of `a:05`, adjacent to the left-side `t`-cut that joins `a:05`'s open-waist `r`. This matches Nordby's correction hypothesis (`t` → `r` for *Týr*).
- **`a:06–a:08` (`s s þ`):** Two clear short-twig `s` runes and one clear `þ`, followed by a clear double-dot colon divider (`:`).
- **`a:09–a:21` (`smnmUursmnmuh`):** Clear `U` with 3–4 interior dots at `a:13`, clear plain `u` at `a:14` and `a:20`, and six-spoke `h` at `a:21` with weak but certain lower-left twig (Nordby p. 315).
- **Side `b` (`okuṭ`):** Text-only (no drawing published in Nordby 2018); `b:01 o` confirms the carver's inventory included a distinct medieval `o` rune.

### *Jǫtunvillur* Controls & Proof (Nordby 2018, Fig. 42 p. 139)

All published Nordby controls verify identically in `replay_cat3895.py`:
- **`*B89a` (p. 140):** `lslrþs` matches `sihurþ` (*Sigurð-*); `rrrþr` matches `laura` (*Lafr-*).
- **`*B364b1` (p. 141):** `sslr` matches `þost` (*Þorst-*), and `t` enciphers to `r`.
- **Selection of `meiri` over `minni` at `a:05`:** Under `jǫtunvillur meiri`, `t` (*Týr*) → **`r`**; under `jǫtunvillur minni`, `r` → `{h, s}` and `t` → **`þ`**. Thus `a:05 r[<t]` **independently selects `meiri` and rules out `minni`**.

---

## 4. Combinatorial Enumeration & Look-Elsewhere Quantification

| Space / Test | Candidates (`K`) | Bits | Lexicon Hits | Statistics / Notes |
|---|---:|---:|---:|---|
| `meiri`, `a:05 = t` locked | `1,296` | `10.34` | `1` (`þurstiin`) | `CLEAN_ON_NAMES_8` (`N = 20`, `YF_16` pure); `p_ge1 = 0.000006` (uniform) |
| `meiri`, unconstrained | `7,776` | `12.92` | `1` (`þurstiin`) | Same sole hit |
| `minni`, unconstrained (excluded) | `20,736` | `14.34` | — | Negative control; excluded by `a:05 r[<t]` |
| `meiri` retrograde, `a:05 = t` | `1,296` | `10.34` | `0` | Negative control |
| `a:01–a:03` prefixes (`36` unique) | `36` | — | `5` (`iar, iur, þan, þar, þur`) | `P(≥ 1) = 0.0597` (MC `N = 20,000`: `0.0597`) |
| `a:04–a:08` suffixes (`36` unique) | `36` | — | `1` (`stiin`) | `P(≥ 1) = 0.000275` (vs. 8-item `YF_16` 5-rune element set) |
| Tail `smnmUursmnmuh` repeat | `10` pairs | — | `smnmu` ×2 | `P(any 5-gram repeat, len 13, |Σ|=6) = 0.00129` |

**Note on `þurstiin` vs. `þorstiin`:** `replay_cat3895.py` confirms `encipher_meiri("þurstiin") == "srþlrssþ"` (exact match to `N B25`), whereas `encipher_meiri("þorstiin") == "ssþlrssþ"` (mismatches `a:02 r`!). Because `þurstiin` demands **both** archaic `u` for `/o/` (contrasting with `B25b okuṭ` and `B364a þostæin`) **and** rare `ii` for `/ei/` (Nordby p. 145 fn. 54), and because medieval dotted `æ`/`e` are absent from Fig. 42, it remains an intriguing **hypothesis**, not a verified decipherment.

---

## 5. Prior-Work Statement & Reproducibility

- **Prior-work state:** Published transcription, drawing, and *jǫtunvillur* discussion appear in Nordby (2018, pp. 138–145, Fig. 42, Fig. 48, pp. 315–316) and Runor (`N B25`). This assessment contributes (1) six reconciled discrepancies across Nordby and Runor, (2) a formal proof that `a:05 r[<t]` uniquely selects *meiri* over *minni*, (3) full `1,296` / `7,776` / `20,736` enumeration with explicit orthographic testing of `þurstiin` vs. `þorstiin`, and (4) quantitative proof that the tail `smnmUursmnmuh` is non-random (`p = 0.00129`) and non-*jǫtunvillur*.
- **Reproducibility:** Run `python replay_cat3895.py` and `python verify_cat3895.py` from the packet directory (Python 3 stdlib only). Both exit `0` and confirm exact parity with `cat3895_verified.json` and `cat3895_groups.tsv`.

---

## 6. References

- Nordby, K. Jonas. 2018. *Lønnruner: Kryptografi i runeinnskrifter fra vikingtid og middelalder*. PhD dissertation, University of Oslo. (pp. 138–145, Fig. 42 p. 139, `*B89a` p. 140, `*B364b1` p. 141, Fig. 48 p. 145, fn. 54 p. 145, `*B25` pp. 315–316.)
- Runor / Samnordisk runtextdatabas (Riksantikvarieämbetet & Uppsala universitet): `N B25` (`d5d02bd5-bb00-41e4-b680-7a8f47965007`; SRDB `http://kulturarvsdata.se/uu/srdb/4c278a05-36c8-45c4-9994-a4f14ba97c75`).
- Spurkland, Terje. 1991. *En fonografematisk analyse av runematerialet fra Bryggen i Bergen*. PhD dissertation, University of Oslo. (Cited via Nordby 2018, p. 145 fn. 54.)
