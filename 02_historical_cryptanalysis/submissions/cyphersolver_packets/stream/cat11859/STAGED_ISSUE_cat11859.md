# STAGED ARCHIVE-ONLY — Partial Solution: catalogue 11859 (Kassel 4° Ms. chem. 60[8,1 & [8,2)

> **STAGED ARCHIVE-ONLY.** This draft is archived locally for verification and has **not** been posted upstream. No raw archival scan images are committed or embedded.

**License:** MIT License  
**Target:** catalogue 11859 — *Alexander Bülbeck's medical and alchemical recipes partly in cipher, Kassel (group, two volumes)*  
**Shelfmark:** Kassel, Universitätsbibliothek, 4° Ms. chem. 60[8,1, ff. 105r, 114r-115v, 191r, 212r; and 4° Ms. chem. 60[8,2, ff. 117r-118r  
**Verdict:** `PARTIAL_BREAK`  

## Source Material & SHA-256 Digests

- ORKA Vol. 1 (`1549361605629`): `https://orka.bibliothek.uni-kassel.de/viewer/image/1549361605629/229/`
- ORKA Vol. 2 (`1548932034848`): `https://orka.bibliothek.uni-kassel.de/viewer/image/1548932034848/233/`
- Handschriftenportal: `https://resolver.staatsbibliothek-berlin.de/HSP0003C05F00000000`

| Archive file | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `vol1_105r_209.jpg` | 534876 | `4af47aa70ce5ed1558cdd77462d29be4c1cff11c6a273a857d73e12076dea3d1` | 4° Ms. chem. 60[8,1 f. 105r (img 209) — Oleum croci; scattered cipher runs |
| `vol1_114r_227.jpg` | 605831 | `4fa9413a4e780fe5553830f6af5bce42d88f2e0ba70541082984aa4563cbb372` | 4° Ms. chem. 60[8,1 f. 114r (img 227) — Balsam recipe; scattered cipher runs |
| `vol1_114v_228.jpg` | 583626 | `9661f96f539fa2db19b92a611a68af57aa0c9b969421e67d272edd719cc0587b` | 4° Ms. chem. 60[8,1 f. 114v (img 228) — Primum ens de stercore; cipher runs (previously unopened) |
| `vol1_115r_229.jpg` | 599906 | `deec980e0d5ae2330f9b1050148427b45c578085df7cfe35e24e32fff1382fac` | 4° Ms. chem. 60[8,1 f. 115r (img 229) — Primum ens ex herbis; flagship 11-line cipher block |
| `vol1_115v_230.jpg` | 585958 | `20c74629c45a82d06c93b8399f80d7fb832e9bbffcd5502c501f7a9c8818e4f8` | 4° Ms. chem. 60[8,1 f. 115v (img 230) — De arcano primam materiam; cipher runs (previously unopened) |
| `vol1_191r_381.jpg` | 607672 | `99d5823c690a343b49a4d24b61f15d452f4720c23c81309f10caa6d1412c8b99` | 4° Ms. chem. 60[8,1 f. 191r (img 381) — Aurum zu machen; scattered cipher runs |
| `vol1_212r_423.jpg` | 479334 | `0beada46aede610e0d369ee879875178cf6c66525389a45699e97528f7268dba` | 4° Ms. chem. 60[8,1 f. 212r (img 423) — Distinct 2-line cipher specimen at bottom (previously unopened, left open) |
| `vol2_117r_233.jpg` | 657617 | `4ec3e4a3872285729ef1d023d033da4f2520b56ce2da5a9f22e2c37830547bb4` | 4° Ms. chem. 60[8,2 f. 117r (img 233) — Schwindtsucht recipe; cipher runs with heavy blackouts/strikeouts |
| `vol2_117v_234.jpg` | 590508 | `8cde8e31d619bed6e54224d08a2dae3558d92e26b5bce40b6f67d0044ed88d8e` | 4° Ms. chem. 60[8,2 f. 117v (img 234) — Clear German continuation (previously unopened, no cipher) |
| `vol2_118r_235.jpg` | 626690 | `2775cc2db4767ee8d05788680b5b8afcd6c818dca983fa29fdfdcbdc1663d47d` | 4° Ms. chem. 60[8,2 f. 118r (img 235) — Two right-margin cipher notes (previously unopened) |

## Summary of Findings

- **Folios inspected:** 10 (all 5 previously unopened folios opened: `114v`, `115v`, `118r` carry the same Bülbeck cipher; `vol. 2 f. 117v` is clear text; `vol. 1 f. 212r` carries a distinct 2-line specimen left open).
- **Flagship `f. 115r`:** 11 lines, 294 tokens (59 words), 25 distinct glyphs, IC `0.0687`, `293/294` (`99.7%`) mapped by recovered key (`24` mapped single-glyph entries: `22 >=2x + 2 1x`, `0` zero-occ across `115r` + 19 anchors = `557` tokens).
- **Cross-folio verification:** 19 anchor runs (263 tokens) across 7 additional folios.
- **Method:** Blind pixel transcription + German quadgram SA attack + cross-folio crib confirmation across 8 folios (key recovered from ciphertext + adjacent clear-text recipe context).
- **Prior art:** Existing project note in docs/solve/11859.html (dated 2026-12-21) confirmed ciphertext on vol. 1 ff. 105r, 114r, 115r, 191r and vol. 2 f. 117r, leaving ff. 114v, 115v, 117v, 118r, and 212r unopened, with no decipherment noted. This pass opens all 5 previously unopened folios (confirming vol. 2 f. 117v is clear text and vol. 1 f. 212r holds a distinct 2-line cipher specimen), recovers Bülbeck's substitution key, and demonstrates clean multi-folio decryption across all 8 ciphered recipe folios.

## Flagship `f. 115r` Line-by-Line Strict Decode

- **`115r.L1`** (14 tokens): `ZERSTOS ZU EINEM` — *zerstos zu einem*
- **`115r.L2`** (17 tokens): `MUS UERSIGIRRIRE ES` — *mus, uersigirrire [versigilire] es*
- **`115r.L3`** (27 tokens): `MIT SIGILLO HIRMETIS ROSMIST ZU` — *mit sigillo H[e]rmetis, [setz in] rosmist zu*
- **`115r.L4`** (31 tokens): `DIEGERIREN AUF EIN MONAT DARNACH MER` — *digeriren auf ein monat, darnach mer*
- **`115r.L5`** (35 tokens): `ARRELA A?UCH EIN MOLAT DINGERIRT SCHEIDT` — *[arrela] a[?]uch ein mo[n]at digerirt, scheidt*
- **`115r.L6`** (30 tokens): `DAS REIN UOM UNREINEN LOG DAS REIN IN` — *das rein vom unreinen, [log] das rein in*
- **`115r.L7`** (29 tokens): `EINGLASMIT SARE SORRUTO MACHES ZU` — *einglasmit ['ein glas mit'] [sare sorruto] maches zu*
- **`115r.L8`** (31 tokens): `ULD LAS ANDER SONNEN STEUEN EIN MOLAT` — *u[n]d las an der sonnen ste[h]en ein mo[n]at*
- **`115r.L9`** (30 tokens): `SOFINSTU AM BODEN EIN LIQUORUM SPIS` — *so finstu am boden ein liquorum [spis]*
- **`115r.L10`** (29 tokens): `SULI UND DAS SARTZ DARAUF SCHWBEN` — *[suli] und das sa[l]tz darauf schw[e]ben*
- **`115r.L11`** (21 tokens): `DAS SCHEIDT UON EINANDER` — *das scheidt von einander*

## Cross-Folio Anchor Decodes

- **`vol1_105r`** (`L3-L4`): `INI PUTRIFICIRS AOF EIN` — *ini, putrificirs auf ein*
- **`vol1_114r`** (`L5`): `EIRREN SAFRAN APORATECO` — *[myrrhe], safran, [aloe...]*
- **`vol1_114r`** (`L9`): `MERRE ALOERATECO` — *m[y]rr[h]e, aloe[...]*
- **`vol1_114v`** (`L1`): `SALORMONIACA` — *sal[a]rmoniaca*
- **`vol1_114v`** (`L2`): `DIEGERIREN` — *digeriren*
- **`vol1_114v`** (`L3`): `WASSER` — *wasser*
- **`vol1_114v`** (`L8`): `LIQUOR` — *liquor*
- **`vol1_115v`** (`L1`): `LAS DIGERIREN` — *las, digeriren*
- **`vol1_115v`** (`L2`): `DIGESTIONN RESOLUTE` — *digestionn, resolute*
- **`vol1_115v`** (`L5`): `ANDERN MONATE` — *andern monate*
- **`vol1_191r`** (`L2`): `GEBRANUTEN WEIN` — *gebran[n]ten wein*
- **`vol1_191r`** (`L6`): `GEBRANUTEN WEIN` — *gebran[n]ten wein*
- **`vol1_191r`** (`L8`): `AN DER SONNEN` — *an der sonnen*
- **`vol2_117r`** (`L3`): `LEIMEN WASSER` — *leimen wasser*
- **`vol2_117r`** (`L4`): `AHFGANGH DER SONNEN` — *a[u]fgang der sonnen*
- **`vol2_117r`** (`L7`): `ZUNEMENDEN MON` — *zunemenden mon*
- **`vol2_117r`** (`L8`): `AHFGANGH DER SONNEN` — *a[u]fgang der sonnen*
- **`vol2_118r`** (`top`): `UOLLEN MON` — *vollen mon*
- **`vol2_118r`** (`bot`): `TAGEUOR DEMNEU EN MONDE` — *tage vor dem neu-en monde*

## Open Items

- vol2_117r (Schwindtsucht): three cipher runs heavily crossed out / inked over with black ink (not recovered without multispectral imaging).
- vol1_212r (previously unopened): distinct 2-line cipher/alphabet specimen (~21 glyphs/line, different hand/inventory) at bottom of page left unsolved.
- vol1_105r, 114r, 114v, 115v, 191r, and vol2_118r top margin: key-anchor runs verified, but full exhaustive word-by-word transcription of every remaining cipher word across those 6 folios is deferred.
- vol1_115r contains one smudged glyph (? in ħ?⊖εo, L5), one crossed-out cipher word (L7), and several apparent scribal slips/polyphones: 4 for 7 in ULD/MOLAT (L5, L8 for 'und'/'Monat'), 9 for 4 in SARTZ (L10 for 'Saltz'), ⊖ standing for H in STEHEN (L8), and o standing for H/U (with εo=CH before oo=W).
- vol1_115r L10 (8εooo†ʒ7): decoded strictly as SCHWBEN (with εo=CH precedence before oo=W), editorially glossed as 'schweben' (floating on top) — verify stroke count against full-resolution TIFF if available.

## Verification

Included files: `LICENSE`, `REPORT_cat11859.md`, `STAGED_ISSUE_cat11859.md`, `cat11859_verified.json`, `cat11859_key.tsv`, `cat11859_lines.tsv`, `replay_cat11859.py`, `verify_cat11859.py`.
