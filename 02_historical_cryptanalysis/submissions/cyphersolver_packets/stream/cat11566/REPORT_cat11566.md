# Catalogue 11566 — WVO nr. 57 (August of Saxony to William of Orange, November 1561)

**License:** MIT  
**Verdict:** `FULL_BREAK` (complete reading; 1 contextual logogram `□` awaiting Dresden minute confirmation)  
**Target:** Unsolved Catalogue no. 11566 (`WVO nr. 57`)  
**Shelfmark:** Koninklijk Huisarchief, The Hague, A 11/XIV B/41-6 (WVO nr. 57; cipher enclosure on PDF p. 3)  
**Date:** 1561-11-18 to 1561-11-20 (Torgau)  
**Language:** Early New High German  

## Summary

A 7-line ciphered enclosure at the bottom of page 3 of **WVO nr. 57** (`00057.pdf`), signed *Augustus Churfürst*, is fully deciphered. Elector August of Saxony writes in strict confidence to his new nephew-in-law William of Orange (three months after Orange's marriage to Anna of Saxony) that Emperor Ferdinand I recently sent stately envoys asking August to elect his son **King Maximilian** (Maximilian II, then King of Bohemia) as **King of the Romans** during the Emperor's lifetime—one year before Maximilian's actual election in Frankfurt (November 1562)—and notes that the same request will probably be made of the other `[Churfürs?/Fürs?]ten`, asking Orange to keep the matter secret.

## Metrics (computed programmatically from verified JSON)

- **Lines:** 7
- **Total transcribed tokens (including separator dots):** 320 (8 dots)
- **Cipher tokens (excluding dots):** 312
- **Distinct cipher glyphs:** 29
- **Index of coincidence (raw, `2` != `z`):** `0.0756`
- **Index of coincidence (merged, `2` == `z`):** `0.0764`
- **Tokens accounted for by key + digraph + logograms:** 100.0% (312/312)
- **Clean deciphered tokens (excluding unresolved logogram `□`):** 311/312 (`99.7%`)
- **Graphical variant tokens:** 2 (`%` = `N` on L4; `:` = `E` on L7)
- **Digraph `Z+z` / `Z+2` (`ZU`):** 3 occurrences (L4, L5, L7)
- **`45` = `CH` constraint:** 14/14 occurrences of `4` are followed by `5` (`5` appears 19 times total)
- **Top bigrams:** `1 7` (19), `4 5` (14), `1 v` (10), `1 ε` (10), `x x` (9), `z 1` (9), `x 1` (8), `8 1` (6)

## Prior Art & Neighbor Sweep

Existing project note in docs/solve/11566.html (dated 2026-12-21) confirmed the 7-line cipher enclosure on the WVO scan and noted no decipherment, suggesting comparison with WVO 126 and checking Dresden minute Loc. 9941/3 ff. 268r-269v. Neighbor inspection of WVO 126 (16 Sept 1564, f. 139) confirmed it uses a different cipher key/symbol inventory. This packet breaks WVO 57 directly via cryptanalysis; no prior published decipherment was found in web searches.

Uninspected parallel witnesses recorded in the WVO metadata:
- Sächsisches Hauptstaatsarchiv Dresden, Geheimer Rat (Geheimes Archiv), Locat 9941/3, Printzen, f. 268r-269v (minute, not viewed)
- Hessisches Hauptstaatsarchiv Wiesbaden, Abt. 171 M, nr. 319-321, f. 4 and 40 (excerpt, not viewed)
- Demandt, Nassau-oranische Korrespondenzen I, 78 nr. 113 (excerpt, not viewed)

## Peer Corroboration & Contemporary Witnesses

Following publication of issue `#3182`, Andrew Beling (`ajbeling`, `#3182#issuecomment-7970830290`, 2026-12-22) reported an independent reading that agrees with our German text throughout, concurred with the contextual `Churfürs-` gloss on the hollow-square logogram `[□]` before `-ten`, and pointed to two contemporary deciphered witnesses in the same 1561–1562 key: **WVO nr. 58** (31 December 1561, decipherment on f. 272) and **WVO nr. 74** (13 August 1562, cipher postscript on f. 18–18v and decipherment on f. 19, confirming `E.L.`, `König`, and the barred double-z for `zu`), noting that the remaining four signs (`wir`, `Kaiser`, `x` in *Maximilianum*, and `[□]`) do not occur in either witness and rest on context. All programmatic decode tables and key files in this packet remain unchanged.

## Cipher System & Key Table

The system is an Early New High German **monoalphabetic substitution cipher with 5 nomenclator logograms, 1 two-sign digraph (`ZU`), 1 allograph pair (`2`/`z` = `D`), 2 single-occurrence graphical variants (`%` = `N`, `:` = `E`), and separator dots (`.`)**. Standard 16th-century orthographic conventions apply: `x` encodes `U`/`V` (`xx` = `W`/`UU`), `π` encodes `ß`/`ss`.

| Glyph | Value | Count | Share | Class | Note |
|---|---|---:|---:|---|---|
| `1` | `E` | 54 | 17.3% | core | standard vowel E |
| `7` | `N` | 38 | 12.2% | core | standard consonant N |
| `x` | `U` | 28 | 9.0% | core | x-glyph for U/V (doubled xx = W/UU) |
| `ε` | `I` | 21 | 6.7% | core | standard vowel I |
| `5` | `H` | 19 | 6.1% | core | standard consonant H (14x in CH, 5x standalone/initial) |
| `T` | `S` | 18 | 5.8% | core | capital-T glyph for S |
| `v` | `R` | 15 | 4.8% | core | standard consonant R |
| `3` | `A` | 14 | 4.5% | core | standard vowel A |
| `4` | `C` | 14 | 4.5% | core | standard consonant C (14/14 followed by 5=H -> CH) |
| `λ` | `T` | 14 | 4.5% | core | left-hooked lambda glyph for T |
| `6` | `L` | 13 | 4.2% | core | standard consonant L |
| `z` | `D` | 12 | 3.8% | core | angular D (allograph of rounded '2'; also second glyph of Zz digraph = ZU) |
| `0` | `G` | 8 | 2.6% | core | standard consonant G |
| `Δ` | `O` | 7 | 2.2% | core | triangle glyph for O |
| `ω` | `M` | 7 | 2.2% | core | flat-topped omega/m-like glyph for M |
| `8` | `B` | 6 | 1.9% | core | standard consonant B |
| `9` | `F` | 4 | 1.3% | core | standard consonant F (L1 AUFF, FREUNDTLICH; L2 FUR) |
| `2` | `D` | 3 | 1.0% | allograph | rounded D (allograph of angular 'z'; also second glyph of Z2 digraph = ZU) |
| `Z` | `ZU-prefix` | 3 | 1.0% | digraph_part | slashed-z; always paired with z (L4, L5) or 2 (L7) as 2-sign token for 'ZU' |
| `Ω` | `[Ω=KÖNIG]` | 2 | 0.6% | logogram_contextual | looped double-arch sign; 'König' (Maximilian II), inflected with 1='e' in L5 (L3, L5) |
| `π` | `ß` | 2 | 0.6% | core | pi-shaped glyph for ß/ss (L3 LAßEN, L7 UUIßENN) |
| `♁` | `[♁=KAISER]` | 2 | 0.6% | logogram_contextual | orb-with-cross sign; 'Kaiser' (Emperor Ferdinand I), inflected with T='s' in L4 (L2, L4) |
| `王` | `[王=E.L.]` | 2 | 0.6% | logogram_contextual | triple-barred I sign; honorific 'E.L.' (Euer Liebden), matches clear-text letter address (L1, L7) |
| `%` | `N` | 1 | 0.3% | variant | 1x dot-slash-dot graphical variant for N (L4 EINEM) |
| `:` | `E` | 1 | 0.3% | variant | 1x colon graphical variant for E (L7 HALTEN) |
| `K` | `K` | 1 | 0.3% | core | 1x back-to-back double-curve ligature (resembles joined 3+ε) for K (L5 KONNEN) |
| `Q` | `[Q=WIR]` | 1 | 0.3% | logogram_contextual | spiral-Q sign; grammatically forced 1st pl. 'wir' ('wollen wir E.L. nitt bergen', cf. 'bei uns' L3) |
| `Λ` | `X` | 1 | 0.3% | core | 1x pointed chevron with inner center mark for X (L3 MAXIMILIANUM) |
| `□` | `[□]` | 1 | 0.3% | logogram_unresolved | hollow square before TEN (L6); contextual gloss 'Churfürs-' (Electors) or 'Fürs-' (Princes); unverified against Dresden minute |
| `Z+z` / `Z+2` | `ZU` | 3 | — | digraph | slashed-z followed by `z` (L4, L5) or `2` (L7) |
| `.` | `[sep]` | 8 | — | punctuation | 7 word boundaries + 1 mid-word break (`UERT.RAUUEN`) |

## Line-by-Line Transcription & Decipherment

| Line | Cipher tokens (dots) | Strict programmatic decode | Editorial Early New High German reading |
|---|---:|---|---|
| L1 | 42 (3) | `AUFF.FREUNDTLICHHOCHUERT.RAUUENUUOLLEN[Q=WIR][王=E.L.].NITT` | Auff . freundtlich hochvert . rauuen uuollen [wir] [E.L.] . nitt |
| L2 | 47 (0) | `BERGENDASDER[♁=KAISER]FURUUENIGTAGENDURCHSEINESTADTLICHE` | bergen das der [Kaiser] fur uuenig tagen durch seine stadtliche |
| L3 | 42 (1) | `GESANDTHENNBEIUNSSUCHENLAßENSEINENSOHN[Ω=KÖNIG].MAX` | gesandthenn bei uns suchen laßen seinen sohn [König] . Max |
| L4 | 48 (1) | `IMILIANUMNOCHBEISEINEMDES[♁=KAISER]S.LEBEN[ZU]EINEMROMISCHEN` | imilianum noch bei seinem des [Kaiser]s . leben [zu] einem romischen |
| L5 | 46 (1) | `[Ω=KÖNIG]E.[ZU]ERUUELENKONNENERACHTENSOLCHSUUERDEBEIDENAN` | [König]e . [zu] eruuelen konnen erachten solchs uuerde bei den an |
| L6 | 48 (2) | `DERN[□]TEN.GLEICHERGESTALTAUCHGESUCHTUUERDEN.UUELCHS` | dern [□]ten . gleicher gestalt auch gesucht uuerden . uuelchs |
| L7 | 39 (0) | `[王=E.L.]BEISICHINNGEHEIMUUERDEN[ZU]HALTENUUIßENN` | [E.L.] bei sich inn geheim uuerden [zu] halten uuißenn |

## Continuous Editorial Reading (Early New High German)

> Auff freundtlich hochvertrauwen wollen [wir] [E.L.] nitt bergen, das der [Kaiser] fur uuenig tagen durch seine stadtliche gesandthenn bei uns suchen laßen, seinen sohn [König] Maximilianum noch bei seinem deß [Kaiser]s leben zu einem romischen [König]e zu eruuelen. Konnen erachten, solchs uuerde bei den andern [□=Churfürs?/Fürs?]ten gleicher gestalt auch gesucht uuerden, uuelchs [E.L.] bei sich inn geheim uuerden zu halten uuißenn.

## English Translation

> In friendly high confidence [we] do not wish to conceal from [Your Grace] that the [Emperor] a few days ago had his stately envoys request of us to elect his son [King] Maximilian as [King] of the Romans while the [Emperor] is still living. [We] can suppose that the same will also be sought from the other [Electors?/Princes?], which [Your Grace] will know how to keep in secrecy.

## Historical Context

Written in Torgau three months after William of Orange married Anna of Saxony (August 1561), niece of Elector August of Saxony. The clear-text cover letter (18 November, postscript 20 November 1561) notes news of the King of Bohemia and Denmark. Maximilian II was elected King of the Romans in Frankfurt one year later, in November 1562.

## Uncertainties & Honest Caveats

- L6 □ (1 token before λ17 = TEN): contextual reading is 'Churfürs-' (Electors) or 'Fürs-' (Princes); marked [□] in strict decode until the Dresden minute (Loc. 9941/3 ff. 268r-269v) is inspected.
- L1 Q (1 token before 王): read as 'wir' (1st pl.) forced by 'wollen' and parallel 'bei uns' (L3); no second attestation in this 7-line text.
- L1 & L7 王 (2 tokens): read as 'E.L.' (Euer Liebden), matching the cover letter's form of address.
- L4 % (1 token in 1ε%1ω = EINEM) and L7 : (1 token in 536λ:7 = HALTEN): distinct pixel marks acting as 1x graphical variants for N and E respectively.
- L4/L5/L7 Z+z / Z+2 (3 digraph occurrences = ZU): slashed-z followed by z (L4, L5) or rounded 2 (L7). In L5 the slash runs low-horizontal across the base of the first z, touching the second.
- L5 K (1 token in KΔ7717 = KONNEN): single back-to-back double-curve glyph resembling joined 3+ε, unattested elsewhere in the letter.
- L3 Λ (1 token in ω3Λ = MAX): pointed chevron with inner center mark, distinct from left-hooked λ = T.
- Dresden minute Loc. 9941/3 ff. 268r-269v, Wiesbaden excerpt, and Demandt I, 78 nr. 113 were not viewed in this pass.

## Archive Source Digests (scans not redistributed)

| Archive file | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `wvo_00057.pdf` | 2094569 | `723fe84be1cf9ca62b76ae6f1e1129a6efab76dc242a1013ac669707f41eddf3` | Koninklijk Huisarchief A 11/XIV B/41-6 (WVO nr. 57, 4 pp., cipher enclosure on p. 3) |
| `wvo_00057_page.html` | 13638 | `120ee7febb1f139682e0df68b31a9d751d49e90f8b0a0f5378844501ac61da99` | Huygens ING WVO nr. 57 catalogue metadata page |
| `wvo_00126.pdf` | 8938469 | `1c86272d25f1defc20ea476cc9b543fc3a2e0e1108ce9b3f21b972668c5cf53c` | Neighbor sweep: Sächsisches Hauptstaatsarchiv Dresden Loc. 8510/5, f. 138r-140v (WVO nr. 126, 5 pp., different cipher key) |
| `wvo_00126_page.html` | 13156 | `d561d3e8ee4afdb86680bb39b93fa9c872e42e004a0614c0dfd6240c19c8aa33` | Huygens ING WVO nr. 126 catalogue metadata page |

## Reproducibility

Run `python replay_cat11566.py` to deterministically replay the strict decode and verify all counts, IC, and digraph constraints. Run `python verify_cat11566.py` to verify all packet checks standalone.
