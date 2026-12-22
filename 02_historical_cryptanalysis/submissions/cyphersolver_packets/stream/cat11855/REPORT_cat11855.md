# Catalogue 11855 — Traffic Card (Script ID & Prior Publication)

**Verdict:** `TRAFFIC_CARD_ONLY` (`SCRIPT_ID_AND_PRIOR_PUBLICATION`)  
**Action:** Archive-mirror only (`archive_mirror_only`). No staged upstream issue is drafted because this item is **not an unsolved cipher**: it is an already-published **Old Hungarian / Székely-Hungarian *rovás* inscription** in Hungarian.  
**License:** MIT (see `LICENSE`).

## 1. Identification

- **Catalogue ID:** `11855`
- **Shelfmark:** Wolfenbüttel, Herzog August Bibliothek (HAB), *Cod. Guelf. 22 Noviss. 8°*, p. 438 (image `00221`, `2630×2299` px max scan)
- **Catalogue Title:** *Cipher text by the young Duke August of Brunswick-Lüneburg, later author of the Cryptomenytices, in his 1592 commonplace book*
- **Catalogue Language Label:** *Unknown (the notebook is Latin with some German and French)*
- **Actual Script & Language:**
  - **Upper register (upright, LTR):** Romanian / Wallachian Cyrillic alphabet under heading *Alphabetum Valach:* (4 rows of Cyrillic letters, rubric *valor*, 5 lines of Latin letter names beginning `Aze, buki, glaghulie, dobro, je/et, ...`).
  - **Divider:** Hand-drawn horizontal ink rule spanning outer margin to inner gutter.
  - **Lower register (16 right-aligned RTL lines):** **Székely-Hungarian *rovás* (Old Hungarian) script** encoding an **Early Modern Hungarian** Protestant devotional verse compilation.
- **Dating:** Duke August (1579–1666) began the florilegium in 1592; p. 438 contains undated post-1592 guest entries after the numbered Latin sentences stop on p. 437.

## 2. Prior-Work & Upstream Sweep

- **Published identification & edition:** Gábor Förköli & Tiziano Tubay (2015), *"Székely írásos verskompiláció magyar nyelven Ágost wolfenbütteli herceg florilegiumából"*, *Magyar Könyvszemle* 131(4), pp. 443–459, DOI `10.17167/MKSZ.2015.4.443` (open-access PDF: `real.mtak.hu/34336/1/Forkoli_Tubay_MKsz_2015_4_u.pdf`).
- **Editorial note on FT (2015) internal citation:** For the opening song *Minden állat dicsír, Úristen, tégedet*, the Hungarian body text on p. 458 cites `RPHA 952 + RPHA 253`, whereas the English abstract on p. 459 cites `RPHA 170 + RPHA 253` (we preserve both citations without silently resolving them).
- **Upstream repository check (`dbourdeau/cyphersolver`):** `0` hits for `11855` and `0` hits for `"22 Noviss"` across open and closed issues/PRs.

## 3. Neighbor Sweep (HAB `mss/22-noviss-8f`)

- **`00219.jpg` (pp. 434 / 435):** Latin florilegium entries `#2876–#2895`; no cipher or exotic script.
- **`00220.jpg` (pp. 436 / 437):** Latin florilegium entries `#2896–#2915` (final numbered sentence `#2915` at foot of p. 437).
- **`00221_max.jpg` (pp. 438 / 439):** p. 438 holds *Alphabetum Valach:* plus the 16-line Old Hungarian *rovás* text; p. 439 is blank.
- **`00222.jpg`–`00224.jpg` (pp. 440–445):** Blank openings (remaining leaves pp. 446–584 not downloaded; described as blank in FT 2015, p. 443).

## 4. Physical & Ink Verification vs. Published Edition

Direct inspection of the native-resolution HAB scan (`00221_max.jpg`, `2630×2299`) confirms the following structural features reported by FT (2015, pp. 454–455) without claiming an independent blind decipherment of the entire inscription:

- **Line count & geometry:** 16 physical lines (14 full-width, 2 half-width: `L08` and `L16`), right-aligned, reading **right-to-left** from the gutter immediately below the horizontal rule separating *Alphabetum Valach:*.
- **Distinctive sign shapes visible in pixels:** Upright `9`-like `o` glyph (matching FT p. 454, citing Kájoni / Bonyhai Moga parallels); `allat` ligature on `L01`; vertical colon separator `:` visible on `L02`, `L04`, `L14`; doubled `m` glyph on `L14` (`snmmi`) and `L04` (`bünömmeg`).
- **Stamp occlusion:** 1 line (`L15`) is partially occluded in its middle glyphs by the circular black library stamp `BIBLIOTHEK ZU WOLFENBÜTTEL` (rearing horse emblem). Occluded strokes are **not** fabricated.
- **Boundary check on `L16`:** Seven visible ink shapes sit immediately to the right of the stamp (`tapla^{l}nm.`), consistent with FT 2015 footnote 60 (compressed/unclear `a`).
- **Why this is NOT a cipher:** FT (2015) document 13 copyist anomalies in footnotes `fn49–fn61` (`7` cases of `n` written for expected `e`, `3` notes involving `n` written for expected `o` or vice versa, plus `1` ligature and `3` consonant/vowel substitutions — see `cat11855_scribal_notes.tsv`), concluding that a copyist unfamiliar with Székely-Hungarian *rovás* copied a pre-existing Hungarian verse compilation rather than enciphering secret text.

## 5. Quantitative Summary (Programmatic)

- **Physical lines:** `16` (`14` full-width, `2` half-width, `1` stamp-occluded)
- **Normalized verse lines:** `8`
- **FT (2015) diplomatic letters (base ink glyphs only):** `243`
- **FT (2015) superscript editorial insertions (`^{x}`):** `7`
- **FT (2015) diplomatic letters (including superscripts):** `250`
- **FT (2015) scribal footnotes (`fn49–fn61`):** `13` (`n_for_e=7`, `n_for_o_group=3`)

## 6. Published Diplomatic Transliteration (FT 2015, p. 455)

> Strictly separated from the normalized verse reading below. Superscript editorial insertions from FT (2015) p. 455 are denoted `^{x}`. Only `L01`, `L02`, `L04`, `L08`, `L14`, `L15` (stamp check), and `L16` carry direct ink spot-checks in this card; remaining lines are cited from FT (2015) p. 455.

| Line | Width | Stamp | FT (2015) Diplomatic Transliteration | Footnotes | Ink Verification Scope |
|---|---|---|---|---|---|
| `L01` | full | no | `mindnn allat dizir ur –` | fn49,fn50,fn51 | verified_16line_rtl_start_under_rule |
| `L02` | full | no | `istnn teged^{e}t. mnrt ö` | fn52,fn53 | verified_tegedet_and_mnrt_on_L02 |
| `L03` | full | no | `mng hal^{l}gatot^{t} en köni -` | fn54 | cited_ft2015_p455 |
| `L04` | full | no | `örgesnmb^{e}n: bünömmeg` | fn56 | verified_mm_double_glyph_bünömmeg |
| `L05` | full | no | `bocsatta nagi kegies -` | — | cited_ft2015_p455 |
| `L06` | full | no | `segeböl: kit miel` | — | cited_ft2015_p455 |
| `L07` | full | no | `tem valaengyiar gn` | fn59 | cited_ft2015_p455 |
| `L08` | half | no | `testemm^{ö}l.` | — | verified_half_width_right_aligned |
| `L09` | full | no | `snkror en szüvemet` | fn61 | cited_ft2015_p455 |
| `L10` | full | no | `hozzaja forditom` | — | cited_ft2015_p455 |
| `L11` | full | no | `mikor szük·segemet` | — | cited_ft2015_p455 |
| `L12` | full | no | `valami ben latemot` | fn55 | cited_ft2015_p455 |
| `L13` | full | no | `tan hal^{l}gat engemaz` | — | cited_ft2015_p455 |
| `L14` | full | no | `enüdvezitöm: snmmi` | fn57 | verified_colon_and_snmmi_on_L14 |
| `L15` | full | yes | `bennemkesik en edns` | fn58 | verified_stamp_occludes_middle_glyphs |
| `L16` | half | no | `tapla^{l}nm.` | fn60 | verified_half_width_right_of_stamp_7_shapes |

## 7. Published Normalized Hungarian Verse Reading (FT 2015, p. 455)

1. Minden állat dicsír Úristen tégedet.
2. Mert ő meghallgatott én könyörgésemben:
3. Bűnöm megbocsátta nagy kegyességéből:
4. Kit míeltem vala én gyarló testemmöl.
5. Sokszor én szüvemet hozzája fordítom
6. Mikor szükségemet valamiben látom
7. Ottan hallgat engem az én üdvezítőm:
8. Semmiben nem késik én édes táplálóm.

*Note on source verse compilation:* Verse 1 comes from *Minden állat dicsír, Úristen, tégedet*; verses 2–8 adapt *Dicsérem az Istent az én életemben* (RPHA 253). No novel cryptographic key, polyphone table, or English literary translation claim is made here.

## 8. Local Archive Sources & SHA-256 Digests

| Local File (not mirrored) | Pages | Role | Bytes | SHA-256 |
|---|---|---|---|---|
| `00221_max.jpg` | pp. 438 / 439 | primary_highres_scan | 1456512 | `1c0e73b7769756e904b1698d45864a405c698846703f284857d62d98e534798b` |
| `00221.jpg` | pp. 438 / 439 | primary_standard_scan | 120127 | `681c92b5d03fe38e44d5934ea5f359d924459bfe0d61f0a793352fd92a7085ed` |
| `00219.jpg` | pp. 434 / 435 | neighbor_scan | 156542 | `199c8925bea188502bb5d28140abb7015f974be5ec870ac8529942190a16c3ad` |
| `00220.jpg` | pp. 436 / 437 | neighbor_scan | 155531 | `0f892dc815d912141609fab2b43e4021d9a2178d20e5f7da4c87df64b4e21973` |
| `00222.jpg` | pp. 440 / 441 | neighbor_scan | 92160 | `bd1f722a88304b6fd735402a9e7e2a7265ec04693c3a460b63bb0781bcaa178f` |
| `00223.jpg` | pp. 442 / 443 | neighbor_scan | 92999 | `85198889e3bf48b69999519f63a4bc65736e33c11d029d518c2a5720b6e68dc8` |
| `00224.jpg` | pp. 444 / 445 | neighbor_scan | 93586 | `d0f88901d4a7791a11121d0bd0bdadb69403f6613bd821cf0d6ef0f1b4a6454e` |
| `facsimile.xml` | 299 graphics, VD..HD + 4 edges | hab_facsimile_manifest | 33216 | `29509ef178c8fb5797dddf3c4f3210806e8b112c57b0fa62c559ea08de2d1bda` |
| `forkoli_tubay_2015.pdf` | MKSz 131(4):443-459 | prior_publication_pdf | 1108123 | `85e317827ea3c89a97d8072f0c8274df5886a473a0e1c134a4b46ceb034dd3de` |

*(All image and PDF files remain local only and are excluded from version control and mirroring. Primary PDF verified locally: `85e317827ea3c89a97d8072f0c8274df5886a473a0e1c134a4b46ceb034dd3de`.)*
