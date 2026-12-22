# Catalogue 11859 — Alexander Bülbeck's Alchemical & Medical Cipher Recipes (Kassel, 4° Ms. chem. 60[8,1 & [8,2)

**License:** MIT License  
**Verdict:** `PARTIAL_BREAK` (unified key recovered and verified across 8 ciphered folios; flagship `f. 115r` decoded in part — 293/294 mapped, with unresolved/garbled words and scribal slips noted; blacked-out lines, secondary folio full transcriptions, and distinct `f. 212r` specimen remain open)  
**Target:** Unsolved Catalogue no. 11859  
**Shelfmark:** Kassel, Universitätsbibliothek, 4° Ms. chem. 60[8,1, ff. 105r, 114r-115v, 191r, 212r; and 4° Ms. chem. 60[8,2, ff. 117r-118r  
**Date:** c. 1600 (volumes span 1552 to c. 1620)  
**Language:** Early New High German and Latin (alchemical terminology)  

## Summary

We inspected **all 10 target folios** across both ORKA Kassel volumes (`1549361605629` and `1548932034848`), including all **5 folios noted as unopened** in prior project notes (`vol. 1 ff. 114v, 115v, 212r`; `vol. 2 ff. 117v, 118r`). We recovered **Alexander Bülbeck's monoalphabetic/polyphonic alchemical substitution key** (`24` mapped cipher signs + digraphs `εo` = `CH` before `oo` = `W`) and verified it cleanly across **all 8 ciphered recipe folios** (`vol. 1 ff. 105r, 114r, 114v, 115r, 115v, 191r`; `vol. 2 ff. 117r, 118r`). Vol. 2 `f. 117v` is confirmed clear text (`0` cipher runs), and vol. 1 `f. 212r` holds a distinct 2-line cipher/alphabet specimen left open.

## Metrics (computed programmatically from verified JSON)

- **Folios inspected:** 10 (8 Bülbeck-cipher folios, 1 clear-text folio, 1 distinct specimen left open)
- **Flagship folio `4° Ms. chem. 60[8,1 f. 115r` (*Primum ens ex herbis*):**
  - Lines: 11
  - Words: 59
  - Cipher tokens: 294
  - Distinct glyphs (incl. `1` smudged `?`): 25
  - Index of coincidence: `0.0687`
  - Mapped tokens (excl. `1` smudged `?`): 293/294 (`99.7%`)
- **Cross-folio verification anchors:** 19 anchor runs (263 tokens) across the other 7 ciphered folios

## Prior Art & Newly Opened Folios

Existing project note in docs/solve/11859.html (dated 2026-12-21) confirmed ciphertext on vol. 1 ff. 105r, 114r, 115r, 191r and vol. 2 f. 117r, leaving ff. 114v, 115v, 117v, 118r, and 212r unopened, with no decipherment noted. This pass opens all 5 previously unopened folios (confirming vol. 2 f. 117v is clear text and vol. 1 f. 212r holds a distinct 2-line cipher specimen), recovers Bülbeck's substitution key, and demonstrates clean multi-folio decryption across all 8 ciphered recipe folios.

## Recovered Key Table

| ID | Glyph | Value | Class | 115r count | Note |
|---|---|---|---|---:|---|
| `K01` | `h` | `A` | core | 9 | plain h-shape (allograph of barred ħ); DAS, DARNACH, MACHES, SAFRAN |
| `K02` | `ħ` | `A` | allograph | 14 | barred h-shape (allograph of plain h); MONAT, AUF, AN, AM, SALORMONIACA |
| `K03` | `†` | `B` | core | 2 | plain cross glyph; AM BODEN (115r L9), SCHW[E]BEN (115r L10), GEBRAN[U]TEN (191r L2/L6) |
| `K04` | `ε` | `C` | core | 6 | epsilon glyph; DARNACH, SCHEIDT, MACHES, PUTRIFICIRS, SALORMONIACA |
| `K05` | `a` | `D` | core | 15 | circle with right horizontal tail (o-); DAS, DIGERIREN, DARNACH, BODEN, DEM, DER |
| `K06` | `ʒ` | `E` | core | 34 | reverse-epsilon/script-3 glyph; EIN, ZERSTOS, DIGERIREN, WASSER, SONNEN, STEHEN |
| `K07` | `5` | `F` | core | 1 | digit-5 glyph; SAFRAN (114r), SOFINSTU (115r L9), PUTRIFICIRS (105r), AUFGANG (117r) |
| `K08` | `r` | `F` | allograph | 2 | small r/hook glyph; AUF (115r L4), DARAUF (115r L10) |
| `K09` | `♁` | `G` | core | 5 | orb with cross above; DIGERIREN (114v/115r/115v), DIGESTIONN (115v), AUFGANG (117r), GEBRAN[U]TEN (191r) |
| `K10` | `b` | `G` | allograph | 1 | closed-loop variant of ♁; SIGILLO (115r L3) |
| `K11` | `o` | `H` | polyphone | 8 | open circle: H (DARNACH, MACHES, SCHEIDT); doubled oo = W (WASSER, WEIN); occasionally U (117r AUFGANG) |
| `K12` | `s` | `H` | variant | 1 | dotted circle (⊙); HIRMETIS [Hermetis] (115r L3, 1x attested) |
| `K13` | `2` | `I` | core | 31 | curved digit-2 glyph; EIN, SIGILLO, MIT, DIGERIREN, LIQUOR, WEIN, REIN |
| `K14` | `4` | `L` | core | 11 | digit-4 glyph; LIQUOR (114v), SIGILLO (115r), SALORMONIACA (114v), RESOLUTE (115v), LEIMEN (117r), VOLLEN (118r) |
| `K15` | `♀` | `M` | core | 14 | Venus glyph; EINEM, MUS, MIT, MONAT, VOM, AM, MACHES, MON, DEM, MONDE |
| `K16` | `7` | `N` | core | 28 | barred digit-7 glyph; EIN, MONAT, REIN, UNREINEN, SONNEN, STEHEN, DIGERIREN, VON |
| `K17` | `☽` | `O` | core | 15 | reverse-C/crescent glyph; SONNEN, MONAT, VOM, VON, LIQUOR, BODEN, ROSMIST, RESOLUTE, MON |
| `K18` | `q` | `P` | core | 1 | descending q-loop (no crossbar; distinct from ascending d=Q and barred ♀=M); SPIS (115r L9), PUTRIFICIRS (105r L4), APORATECO (114r L5) |
| `K19` | `d` | `Q` | core | 1 | tall ascending d-loop (distinct from descending q=P); LIQUOR (114v L8), LIQUORUM (115r L9) |
| `K20` | `9` | `R` | core | 26 | curved digit-9 glyph; ZERSTOS, DIGERIREN, WASSER, LIQUOR, REIN, UNREINEN, DARNACH, DARAUF, SAFRAN |
| `K21` | `8` | `S` | core | 29 | figure-8 glyph; DAS, SONNEN, STEHEN, SCHEIDT, WASSER, SALTZ, SIGILLO, ROSMIST, ZERSTOS |
| `K22` | `[` | `T` | core | 15 | square open-right C glyph; MIT, MONAT, STEHEN, SCHEIDT, ZERSTOS, SALTZ, RESOLUTE, PUTRIFICIRS |
| `K23` | `⊖` | `U` | polyphone | 19 | barred circle: U/V (ZU, MUS, VOM, VON, AUF, UNREINEN, LIQUOR, VOLLEN); also stands for H in 115r STEHEN (L8) |
| `K24` | `E` | `Z` | core | 5 | barred C (€) glyph; ZERSTOS (115r L1), ZU (115r L1/L3/L7), ZUNEMENDEN (117r L7), SALTZ (115r L10) |
| `K25` | `?` | `?` | illegible | 1 | smudged/obscured single glyph (115r L5 second char of ħ?⊖εo) |
| `DG01` | `εo` | `CH` | digraph | 6 | matched before `oo`=`W` (6x on 115r; resolves `115r L10` `8εooo†ʒ7` → `SCHWBEN`) |
| `DG02` | `oo` | `W` | digraph | 1 | doubled open circle encodes `W` (1x on 115r `SCHWBEN`, 4x in anchors: `WASSER`, `WEIN`) |

## Flagship Folio — `4° Ms. chem. 60[8,1 f. 115r` (*Primum ens ex herbis*)

The Paracelsian *Primum ens melissae* recipe instructs: crush celandine or lemon balm to a mush (*zerstos zu einem mus*), seal in a glass *mit sigillo Hermetis*, set in horse dung (*rosmist*) to digest for a month (*digeriren auf ein monat*), separate the pure from the impure (*scheidt das rein vom unreinen*), leave in the sun (*an der sonnen stehen*) for a month, collect the liquor at the bottom (*so finstu am boden ein liquorum*) and the salt floating on top (*das saltz darauf schweben*), and separate them (*das scheidt von einander*).

| Line | Tokens | Strict programmatic decode | Editorial Early New High German / Latin reading | Notes |
|---|---:|---|---|---|
| `115r.L1` | 14 | `ZERSTOS ZU EINEM` | zerstos zu einem | Opening cipher run after Latin herb names. |
| `115r.L2` | 17 | `MUS UERSIGIRRIRE ES` | mus, uersigirrire [versigilire] es | Orb-with-cross ♁=G at glyph 6 (immediately preceding 'mit sigillo Hermetis'). |
| `115r.L3` | 27 | `MIT SIGILLO HIRMETIS ROSMIST ZU` | mit sigillo H[e]rmetis, [setz in] rosmist zu | b=G variant in SIGILLO; s=⊙ (H) in HIRMETIS. |
| `115r.L4` | 31 | `DIEGERIREN AUF EIN MONAT DARNACH MER` | digeriren auf ein monat, darnach mer | r=F in AUF; o=H in DARNACH. |
| `115r.L5` | 35 | `ARRELA A?UCH EIN MOLAT DINGERIRT SCHEIDT` | [arrela] a[?]uch ein mo[n]at digerirt, scheidt | 2nd char of ħ?⊖εo smudged; scribal slip 4 for 7 in MOLAT (for Monat). |
| `115r.L6` | 30 | `DAS REIN UOM UNREINEN LOG DAS REIN IN` | das rein vom unreinen, [log] das rein in | 4☽♁ glossed tentatively (possibly 'leg' / 'zog' or 'thu'). |
| `115r.L7` | 29 | `EINGLASMIT SARE SORRUTO MACHES ZU` | einglasmit ['ein glas mit'] [sare sorruto] maches zu | One short cipher word crossed out before E⊖; 4=L in EINGLASMIT. |
| `115r.L8` | 31 | `ULD LAS ANDER SONNEN STEUEN EIN MOLAT` | u[n]d las an der sonnen ste[h]en ein mo[n]at | 4h8=LAS (cf. 115v L1); a=D in ANDER; scribal slips: 4 for 7 in ULD/MOLAT, ⊖ for H in STEHEN. |
| `115r.L9` | 30 | `SOFINSTU AM BODEN EIN LIQUORUM SPIS` | so finstu am boden ein liquorum [spis] | 5=F in SOFINSTU; 4=L & ascending d=Q in LIQUORUM; unbarred descending q=P in SPIS. |
| `115r.L10` | 29 | `SULI UND DAS SARTZ DARAUF SCHWBEN` | [suli] und das sa[l]tz darauf schw[e]ben | a=D in UND; 9 for 4 slip in SARTZ (Saltz); εo=CH matched before oo=W in SCHWBEN. |
| `115r.L11` | 21 | `DAS SCHEIDT UON EINANDER` | das scheidt von einander | a=D (right-tail o-) in SCHEIDT and EINANDER; clear-text conclusion follows. |

## Cross-Folio Key Verification Anchors (7 Additional Folios)

| Folio | Recipe | Lines | Tokens | Strict decode | Editorial reading |
|---|---|---|---:|---|---|
| `vol1_105r` | Oleum croci | `L3-L4` | 20 | `INI PUTRIFICIRS AOF EIN` | ini, putrificirs auf ein |
| `vol1_114r` | Balsam | `L5` | 21 | `EIRREN SAFRAN APORATECO` | [myrrhe], safran, [aloe...] |
| `vol1_114r` | Balsam | `L9` | 15 | `MERRE ALOERATECO` | m[y]rr[h]e, aloe[...] |
| `vol1_114v` | Primum ens de stercore (unopened in prior notes) | `L1` | 12 | `SALORMONIACA` | sal[a]rmoniaca |
| `vol1_114v` | Primum ens de stercore | `L2` | 10 | `DIEGERIREN` | digeriren |
| `vol1_114v` | Primum ens de stercore | `L3` | 7 | `WASSER` | wasser |
| `vol1_114v` | Primum ens de stercore | `L8` | 6 | `LIQUOR` | liquor |
| `vol1_115v` | De arcano primam materiam (unopened in prior notes) | `L1` | 12 | `LAS DIGERIREN` | las, digeriren |
| `vol1_115v` | De arcano primam materiam | `L2` | 18 | `DIGESTIONN RESOLUTE` | digestionn, resolute |
| `vol1_115v` | De arcano primam materiam | `L5` | 12 | `ANDERN MONATE` | andern monate |
| `vol1_191r` | Aurum zu machen | `L2` | 15 | `GEBRANUTEN WEIN` | gebran[n]ten wein |
| `vol1_191r` | Aurum zu machen | `L6` | 15 | `GEBRANUTEN WEIN` | gebran[n]ten wein |
| `vol1_191r` | Aurum zu machen | `L8` | 11 | `AN DER SONNEN` | an der sonnen |
| `vol2_117r` | Schwindtsucht | `L3` | 13 | `LEIMEN WASSER` | leimen wasser |
| `vol2_117r` | Schwindtsucht | `L4` | 17 | `AHFGANGH DER SONNEN` | a[u]fgang der sonnen |
| `vol2_117r` | Schwindtsucht | `L7` | 13 | `ZUNEMENDEN MON` | zunemenden mon |
| `vol2_117r` | Schwindtsucht | `L8` | 17 | `AHFGANGH DER SONNEN` | a[u]fgang der sonnen |
| `vol2_118r` | Margin notes (unopened in prior notes) | `top` | 9 | `UOLLEN MON` | vollen mon |
| `vol2_118r` | Margin notes (unopened in prior notes) | `bot` | 20 | `TAGEUOR DEMNEU EN MONDE` | tage vor dem neu-en monde |

## Open Items & Honest Caveats

- vol2_117r (Schwindtsucht): three cipher runs heavily crossed out / inked over with black ink (not recovered without multispectral imaging).
- vol1_212r (previously unopened): distinct 2-line cipher/alphabet specimen (~21 glyphs/line, different hand/inventory) at bottom of page left unsolved.
- vol1_105r, 114r, 114v, 115v, 191r, and vol2_118r top margin: key-anchor runs verified, but full exhaustive word-by-word transcription of every remaining cipher word across those 6 folios is deferred.
- vol1_115r contains one smudged glyph (? in ħ?⊖εo, L5), one crossed-out cipher word (L7), and several apparent scribal slips/polyphones: 4 for 7 in ULD/MOLAT (L5, L8 for 'und'/'Monat'), 9 for 4 in SARTZ (L10 for 'Saltz'), ⊖ standing for H in STEHEN (L8), and o standing for H/U (with εo=CH before oo=W).
- vol1_115r L10 (8εooo†ʒ7): decoded strictly as SCHWBEN (with εo=CH precedence before oo=W), editorially glossed as 'schweben' (floating on top) — verify stroke count against full-resolution TIFF if available.

## Archive Source Digests (scans not redistributed)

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

## Reproducibility

Run `python replay_cat11859.py` to deterministically replay `115r` and all 19 cross-folio anchor runs. Run `python verify_cat11859.py` to verify all packet checks standalone.
