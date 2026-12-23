# Epigraphic and Combinatorial Audit of Line a1 on the Sigtuna Fever Bone (Sl 62 / U NOR1998;25)

**Catalogue ID:** `cat3754`  
**Artifact:** Cattle rib bone, find no. 5720, Kv. Professorn 4, Sigtuna, Uppland, Sweden (240 mm long, 29–16 mm wide, 13–8 mm thick)  
**Dating:** Late 11th or early 12th century (stratigraphic dating, Anders Wikström, 27 August 2012; cited in Gustavson 2017: 1)  
**Verdict:** `TRAFFIC_CARD_ONLY` (epigraphic baseline verified; no unique philologically and statistically sound plaintext exists under attested Younger Futhark cryptographic systems)  
**License:** MIT License  
**AI Attribution:** Prepared with computational verification assisted by Google Gemini (via Google Antigravity).

---

## 1. Executive Summary

Above the opening words **`iorils × ouriþ ×`** of the Old East Norse healing charm on the front side (`a2`) of the Sigtuna fever bone (`Sl 62`, *Samnordisk runtextdatabas* `U NOR1998;25`), eight smaller, irregular marks (`a1`, labeled `S1`–`S8` left-to-right upright) run along the chipped upper edge of the rib. Previous scholarship has assigned tentative individual values without obtaining a connected reading in either orientation: Helmer Gustavson (2017 [rev. of 1998/2010]: 10–11, fig. 4) proposed `(s) i o i (o) þ - o` (L→R) or `o - þ (o) i o i (s)` (R→L), and K. Jonas Nordby (2018: 20, 180–181, 202, 236, 261, 394–395) proposed `ị i 4 i 2/5 * 5 3/4` (upright) or `4/3 5 ṛ 3/4 i 4 i ị` (rotated 180°).

This report presents (1) a 6× native-resolution visual audit of all eight signs directly against Bengt A. Lundberg's 1997 macro photograph (`RAÄ/KMB ff973015`, reproduced as Gustavson 2017 fig. 4) and Nordby's autopsy drawing (2018: 261, 394); (2) two specific epigraphic corrections/audits regarding **S5** and **S6**; and (3) an exhaustive combinatorial evaluation across 20 system/orientation/direction configurations (`10,368` instances / `4,032` unique strings in attested 3-2-1 systems; `17,280` instances / `7,488` unique strings including a 1-2-3 sensitivity check) with exact analytical multiple-testing bounds.

**Core conclusions:**
1. **Strict binary *kvistruna* parsing is impossible** across all attested 3-ætt Younger Futhark systems in both orientations because **S7** carries **4–5 parallel crossing twigs on both sides** (`L >= 4`, `R >= 4`), exceeding the maximum ætt index of 3.
2. **S3 and S7 are single-value crossing-diagonal marks** (`4` and `5`, matching Nordby 2018: 202, 261 *Avdeling 9*), not standard chevron branch-runes, introducing at least 2 × log₂(3) ≈ 3.17 bits of lost ætt information.
3. **Internal published discrepancy at S5:** Rotating a binary branch-rune by 180° strictly swaps left and right counts `(L, R) → (R, L)`. Nordby (2018: 394) transcribes S5 as **`2/5` (`'s'`)** upright but **`3/4` (`'o'`)** rotated 180°—a pair that cannot come from a single physical stroke count without both swapping sides and altering both totals. At 6× magnification, S5 is an over-cut chevron with `L ∈ {2, 3}` and `R ∈ {4, 5}` upright.
4. **S6 shape audit vs. same-bone clear text:** S6 exhibits a closed two-stroke triangular bow spanning the full height of its vertical stave with **zero** open lower leg. Compared directly against clear-text runes on `a2`, it matches the closed-bow topology of **`þ`** (`a2:11`, rotated/reversed if read upright; normal right-facing if rotated 180°) rather than **`r`** (`a2:9`, which has a three-stroke bow and separate open descending leg).
5. **Zero full-length readings and zero 5+-rune lexicon hits:** Exhaustive search across `7,488` unique strings yields **0** hits against attested 5+-rune charm, demon, personal-name, and liturgical words (analytical random expectation `0.3142`) and only **4** 4-rune substring keys (`lioþ`, `siþi`, `þior`, `þors`), far below the uniform random expectation of **`40.56`** 4-rune hits (and further inflated by the fixed `S2=i, S4=i` staves). Note also that `*lioþr` is *not* an attested Old Norse masculine noun (`ljóð` n. takes no nominative `-r`).

An honest **`TRAFFIC_CARD_ONLY`** outcome is therefore the strictly warranted scholarly verdict.

---

## 2. Primary Source Provenance & Cryptographic Integrity

All observations were verified directly from three primary PDF witnesses (raw PDFs and rendered crops are excluded from the text mirror packet):

| Source file | Bytes | SHA-256 | Role / exact pages verified |
| --- | ---: | --- | --- |
| `Sl-62-Sigtuna-Kv.-Professorn-4.pdf` | `631258` | `1de6ea0ecd7caf08a79e28b99aefad85079628470fe8f1bcabeef7bfaed6e4bc` | Helmer Gustavson, *Runristade lösföremål från Sigtuna: Sl 62* (v. 0.1, rev. 2017-07-08), pp. 1–11; fig. 2 (p. 3), fig. 4 native photo `RAÄ/KMB ff973015` (p. 10), sign reading (p. 11). |
| `SD12-MK.pdf` | `818864` | `0e770c80e1e4ce17c37c72818054074635c1af4d33ccd31e34579af868e9eb25` | Magnus Källström, "Åkomman och demonen på 'feberbenet' från Professorn 4," *Situne Dei* 2012, pp. 37–43; fig. 1 (p. 39). |
| `Nordby_2018_Lonnruner.pdf` | `29412566` | `bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0` | K. Jonas Nordby, *Lønnruner: Kryptografi i runeinnskrifter fra vikingtid og middelalder* (PhD diss., Univ. of Oslo, 2018), pp. 20, 175–177, 180–181, 185, 202, 236, 261 (*Avdeling 9–10*), 394–395 (autopsy drawing & catalogue entry). |

**Clear-text context on the same object (`Sl 62`, lines `a2` and `b`):**
- `a2`: `(—)iorils × ouriþ × uaksnaur : kroke × bathan × riþu × bar—` (Gustavson 2017: 1 reads `bat han`; Nordby 2018: 394 reads `bathan`).
- `b`: `han : riþu × aok × siþa × sarþ × sararan × uara × hafir × fult | fekit × fly : braot riþa` (line 2 inverted R→L; `e` dotted at `a2:24` and `b:78`, `y` dotted at `b:84`).
- Interpretation (Gustavson 2017: 2; Källström 2012: 37–43): healing charm against wound-fever / abdominal illness with fever (`Iōrils ōvrið` or `Gyrills vrið! Vaksna ūʀ Krōki! ... Flȳ braut riða!`), closely parallel to the Sigtuna copper amulet (`Sl 5`) and the Canterbury charm (`DR 419`).
- **Clear-text orthography baseline:** On `Sl 62`, `þ` consistently denotes `/θ, ð/` (`ouriþ`, `riþu`, `siþa`, `sarþ`, `riþa`) and `t` consistently denotes `/t, d/` (`bat`, `fult`, `fekit`, `braot`). The rune `o` (`ᚮ`) has double-sided NW→SE branches (`a2:2, 7, 23`; `b:48, 88`). Only `m` and `R` are absent from the clear text (Gustavson 2017: 3).

---

## 3. Sign-by-Sign Epigraphic Audit (`a1`: `S1`–`S8`)

Positions are numbered left-to-right in the upright orientation of `a2` (`iorils × ouriþ`). Full machine-readable details are in `cat3754_groups.tsv`.

- **S1** (above `a2:5 l`'s twig tip): Short vertical stave extending down from the chipped upper edge. Directly right of it in the abraded rim strip lies a faint weathered oblique groove. Gustavson (2017: 11) reads `(s)`; Nordby (2018: 394) transcribes `ị` and notes S1 could alternatively be the upper vertical of a damaged `s` at `a2:5` (`ioriss`), though rejecting `ioriss` as unimproved and counter to runographic practice (avoiding double `s`). Candidate set: `{i, s, ∅}`.
- **S2** (above `a2:6 s`): Clean, straight vertical stave; upper tip meets rim wear, lower tip intact above `a2:6`. Unambiguous **`i`** in both orientations.
- **S3** (above `a2:7 ×` and upper-left edge of `a2:8 o`): Vertical stave crossed by **parallel NW→SE diagonal twigs**: **3** clear twigs on the left (rim abrasion above the top twig) and **4** on the right (the lowest diagonal running close to `a2:8 o`). Because both sides slant in the same NW→SE direction rather than forming a chevron, Nordby (2018: 202, 261 *Avdeling 9*) classifies S3 as a single-value crossing sign **`4`** (lacking an ætt indicator). Gustavson (2017: 11) reads binary **`3:4` (`o`)**.
- **S4** (above `a2:8–9`): Clean single vertical stave. Gustavson (2017: 11) notes a tiny fleck near the base and explicitly rejects `e` (note `Sl 62`'s dotted `e` at `a2:24` and `b:78` is dotted near the stave's *middle*). Unambiguous **`i`**.
- **S5** (above `a2:9 r`): Chevron/tree-shaped branch-rune seated inside intact bone (apex grazes rim wear). At 6× magnification upright: **L = 2–3** NW→SE twigs (with one deeply cut mid-left stroke and a short lower-left stroke plus an upper-left stroke entering the apex), **R = 4–5** SW→NE twigs (4 crisp + 1 faint upper stroke near the weathered apex).
  - **Audit finding (Nordby 2018: 394 internal discrepancy):** Nordby prints **`2/5` (`'s'`)** for upright L→R, yet **`3/4` (`'o'`)** for rotated-180° L→R. Physically rotating a branch-rune 180° maps `(L, R) → (R, L)`: `2/5` flips strictly to `5/2`, and `3/4` flips strictly to `4/3`. Both `5/2` and `4/3` are invalid under 3-ætt `L=ætt/R=pos`! Gustavson (2017: 11) cautiously proposes `3:4` (`o`) upright.
- **S6** (above `a2:9–10`): Clean vertical stave with a closed, two-stroke triangular bow spanning its full height—no lower open leg. Upright it appears as a **mirrored/reversed `þ`**; rotated 180° it appears as a **normal right-facing angular `þ`**.
  - **Audit finding (S6 vs. same-bone clear text):** Nordby (2018: 394–395) reads `*` upright and underdotted `ṛ` rotated 180° ("med relativt stor grad av sikkerhet"). Direct comparison in `fig. 4` shows `a2:9 r` has a three-stroke stepped bow with a separate descending open leg, whereas `a2:11 þ` has a closed bow returning directly to the stave. S6 is therefore topologically **`þ`**, though **`r`** is retained in our combinatorial sweep to test Nordby's reading exhaustively.
- **S7** (above `a2:11 þ`): Vertical stave crossed by parallel **SW→NE diagonal twigs**: **4–5** twigs on the left and **4–5** twigs on the right (Gustavson 2017: 11: "minst fem kvistar på vänstra sidan och minst fyra på högra sidan"; Nordby 2018: 261 *Avdeling 9*: single-value **`5`**). Rim abrasion affects the top-left corner and a small pit touches the lower-left zone. Because **both sides show `>= 4` twigs**, S7 cannot belong to any standard 3-ætt binary *kvistruna* system (`3=fuþork, 2=hnias, 1=tbmlR/tblmR`).
- **S8** (above `a2:11–12`): Symmetrical, waisted double-ended starburst ("double fir-tree"). Upper fan shows **3–4** NW left twigs and **3–4** NE right twigs; lower inverted fan shows **3–4** SW left twigs and **3–4** SE right twigs. Both Gustavson (2017: 11: "redundant 3:4, dvs. o") and Nordby (2018: 261 *Avdeling 10*: "Fordoblet (3/4)?") recognize it as a doubled `3/4` motif. Rotating 180° preserves symmetry (`4/3` if `L=4, R=3`, which is invalid in `L=ætt/R=pos`).

---

## 4. Cryptographic Systems & Exhaustive Combinatorial Analysis

Only **attested** Younger Futhark 16-rune divisions (Nordby 2018: 175–177, 185; confirmed by key-futhark `*DR Schl 12` Slesvig) were tested as primary systems, with the disputed manuscript `1-2-3` order included solely as a sensitivity check. Zero unattested or ad-hoc ætt grids were introduced.

| System ID | Ætt order & twig-side mapping | Epigraphic status | Upright valid? | Rotated 180° valid? |
| --- | --- | --- | --- | --- |
| `A_321_tbmlR_LR` | `3=fuþork, 2=hnias, 1=tbmlR`; `L=ætt, R=pos` | Attested (canonical) | Partial (`S7` fails binary) | No (`S5` gives `L ∈ {4,5}`) |
| `B_321_tblmR_LR` | `3=fuþork, 2=hnias, 1=tblmR`; `L=ætt, R=pos` | Attested (variant) | Partial (`S7` fails binary) | No (`S5` gives `L ∈ {4,5}`) |
| `C_321_tbmlR_RL` | `3=fuþork, 2=hnias, 1=tbmlR`; `R=ætt, L=pos` | Attested (side-swapped) | No (`S5` gives `R ∈ {4,5}`) | Partial (`S7` fails binary) |
| `D_123_tbmlR_LR_sens` | `1=fuþork, 2=hnias, 3=tbmlR`; `L=ætt, R=pos` | Sensitivity only (unattested epigraphically) | Partial (`S7` fails binary) | No (`S5` gives `L ∈ {4,5}`) |
| `E_123_tbmlR_RL_sens` | `1=fuþork, 2=hnias, 3=tbmlR`; `R=ætt, L=pos` | Sensitivity only (unattested epigraphically) | No (`S5` gives `R ∈ {4,5}`) | Partial (`S7` fails binary) |

Allowing single-value fallback on **S3** (`{4, 3}` → `{o,a,l,þ,i,m}`) and **S7** (`{5, 4}` → `{r,s,R,o,a,l}`) and full visual uncertainty ranges on all other signs produces:
- **Configurations evaluated:** `20` (5 systems × 2 physical orientations × 2 reading directions); **`10` yield zero valid strings** under strict `L↔R` rotation geometry.
- **Attested 3-2-1 systems (`A–C`):** `10,368` string instances (`4,032` unique 7–8 rune strings).
- **All systems including `1-2-3` sensitivity (`A–E`):** `17,280` string instances (`7,488` unique 7–8 rune strings).
- **Strict binary-only check (all 4 twig signs `S3, S5, S7, S8` simultaneously valid without single-value fallback):** **`False`** in both `LR` and `RL` orientations across every tested system.

### Lexicon Search & Look-Elsewhere Quantification

All `7,488` unique strings were screened programmatically (see `replay_cat3754.py`) against a curated unnormalized Younger Futhark lexicon of **71** attested 4-rune words and **11** attested 5+-rune words (drawn from `Sl 62` itself, parallel charms `Sl 5` and `DR 419`, common medieval Scandinavian names/theonyms, and Latin/Christian amulet terms such as `AGLA`, `amen`, `Jesus`, `Kristr`, `pater`, `Maria`, `SATOR`, `Eloi`, `Adonai`, `Sabaoth`).

| Metric | Observed | Analytical uniform YF-16 expectation (`N = 7,488`) |
| --- | ---: | ---: |
| 5+-rune attested lexicon hits | **`0`** | `0.3142` |
| 4-rune lexicon substring keys found | **`4`** (`lioþ`, `siþi`, `þior`, `þors`) | `40.56` |
| Full-length (7–8 rune) connected Old Norse clauses | **`0`** | `< 10⁻⁴` |

Every 4-rune substring hit is surrounded by unparseable residue (e.g., `iilioþRo`, `lRrsiþi`, `iiþiorRo`, `þorsiai`), and several hits (`siþi` in 364 strings; `lioþ` in 42 strings) are structurally inflated by the fixed `S2=i, S4=i` staves and `S6=þ`. Notably, appending S7=`r` to `lioþ` yields `*lioþr`, which is **not** an attested Old Norse word (`ljóð` n. 'song, spell' takes no nominative `-r`).

Monte Carlo check (seed `3754`, `5,000` trials, 16-rune uniform alphabet) gives `p = 0.0046` per random 8-rune string to contain at least one 4-rune lexicon item (`34.44` expected hits across `7,488` strings), confirming that isolated 4-rune substrings carry zero evidentiary weight after look-elsewhere correction.

---

## 5. Interpretive Assessment & Open Questions

The high visual repetition of **`i`** (`S2`, `S4`, possibly `S1`) and putative **`3/4` (`o`)** motifs (`S3`?, `S5`?, and doubled starburst `S8`), combined with non-binary crossing-diagonal forms (`S3`, `S7`) and irregular cramped execution along the chipped upper rim, aligns with Nordby's assessment (2018: 202, 236): line `a1` appears to be either (a) a set of **damaged or experimental/pseudo-cryptic branch-rune constructions** (*fantasifulle konstruksjoner*), or (b) an **apotropaic/non-lexical magical sequence** analogous in spirit to repeated-rune sequences such as `*Vg 281` Lödöse (`þno`) or `*Vg 283` Lödöse (`oootttaaarrr`). Because `S3` and `S7` omit unambiguous ætt markers, `S5` is over-cut/damaged, and `S8` is doubled, the physical evidence does not uniquely specify a linguistic plaintext.

Future progress would require **new physical imaging** (e.g., RTI / micro-CT surface scanning of the chipped upper edge of find 5720 at Sigtuna Museum) to resolve whether weathered grooves at `S1`, the apex of `S5`, and the top/bottom edges of `S3`, `S7`, and `S8` preserve intentional cut strokes lost to bone erosion.

---

## 6. Reproducibility & Verification

- `cat3754_groups.tsv`: 8-row sign-by-sign epigraphic baseline (`S1`–`S8`).
- `replay_cat3754.py`: reproduces the full 20-configuration sweep, strict binary validity matrix, lexicon search, and look-elsewhere statistics (`--out-json cat3754_verified.json`).
- `verify_cat3754.py`: standalone verification suite checking manifest/file integrity, TSV schema, replay determinism, published-reading consistency, and zero `t`/`þ` conflation.
- `cat3754_verified.json`: machine-readable record with inline source-PDF SHA-256 digests.
- `LICENSE`: MIT License.
