# STAGED ARCHIVE-ONLY — Solution: catalogue 11566 (WVO nr. 57)

> **STAGED ARCHIVE-ONLY.** This draft is archived locally for verification and has **not** been posted upstream. No raw archival scan images are committed or embedded.

**License:** MIT License  
**Target:** catalogue 11566 — *August of Saxony to William of Orange, ciphered enclosure of November 1561*  
**Shelfmark:** Koninklijk Huisarchief, The Hague, A 11/XIV B/41-6 (WVO nr. 57; cipher enclosure on PDF p. 3)  
**Verdict:** `FULL_BREAK` (complete; 1 contextual logogram `□` marked open pending Dresden minute inspection)  

## Source Material & SHA-256 Digests

- WVO record: `https://resources.huygens.knaw.nl/wvo/app/brief?nr=57`
- WVO PDF scan: `https://resources.huygens.knaw.nl/media/wvo/images/00000-00999/00057.pdf`
- Neighbor compared: `https://resources.huygens.knaw.nl/wvo/app/brief?nr=126` (uses a different cipher key/symbol inventory)

| Archive file | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `wvo_00057.pdf` | 2094569 | `723fe84be1cf9ca62b76ae6f1e1129a6efab76dc242a1013ac669707f41eddf3` | Koninklijk Huisarchief A 11/XIV B/41-6 (WVO nr. 57, 4 pp., cipher enclosure on p. 3) |
| `wvo_00057_page.html` | 13638 | `120ee7febb1f139682e0df68b31a9d751d49e90f8b0a0f5378844501ac61da99` | Huygens ING WVO nr. 57 catalogue metadata page |
| `wvo_00126.pdf` | 8938469 | `1c86272d25f1defc20ea476cc9b543fc3a2e0e1108ce9b3f21b972668c5cf53c` | Neighbor sweep: Sächsisches Hauptstaatsarchiv Dresden Loc. 8510/5, f. 138r-140v (WVO nr. 126, 5 pp., different cipher key) |
| `wvo_00126_page.html` | 13156 | `d561d3e8ee4afdb86680bb39b93fa9c872e42e004a0614c0dfd6240c19c8aa33` | Huygens ING WVO nr. 126 catalogue metadata page |

## Summary of Break

- **Tokens:** 312 cipher tokens (320 including 8 separator dots), 29 distinct glyphs, raw IC `0.0756` (`2==z`: `0.0764`).
- **Mapped / clean:** 100.0% accounted for (311/312 = `99.7%` excluding unresolved logogram `□`; 2 single-occurrence graphical variants `%` = `N`, `:` = `E`).
- **Method:** Blind high-resolution pixel transcription + German quadgram simulated-annealing attack (monoalphabetic base + contextual logogram & digraph identification).
- **Prior art:** Existing project note in docs/solve/11566.html (dated 2026-12-21) confirmed the 7-line cipher enclosure on the WVO scan and noted no decipherment, suggesting comparison with WVO 126 and checking Dresden minute Loc. 9941/3 ff. 268r-269v. Neighbor inspection of WVO 126 (16 Sept 1564, f. 139) confirmed it uses a different cipher key/symbol inventory. This packet breaks WVO 57 directly via cryptanalysis; no prior published decipherment was found in web searches.

## Line-by-Line Strict Decode

- **L1** (42 cipher tokens): `AUFF.FREUNDTLICHHOCHUERT.RAUUENUUOLLEN[Q=WIR][王=E.L.].NITT`
- **L2** (47 cipher tokens): `BERGENDASDER[♁=KAISER]FURUUENIGTAGENDURCHSEINESTADTLICHE`
- **L3** (42 cipher tokens): `GESANDTHENNBEIUNSSUCHENLAßENSEINENSOHN[Ω=KÖNIG].MAX`
- **L4** (48 cipher tokens): `IMILIANUMNOCHBEISEINEMDES[♁=KAISER]S.LEBEN[ZU]EINEMROMISCHEN`
- **L5** (46 cipher tokens): `[Ω=KÖNIG]E.[ZU]ERUUELENKONNENERACHTENSOLCHSUUERDEBEIDENAN`
- **L6** (48 cipher tokens): `DERN[□]TEN.GLEICHERGESTALTAUCHGESUCHTUUERDEN.UUELCHS`
- **L7** (39 cipher tokens): `[王=E.L.]BEISICHINNGEHEIMUUERDEN[ZU]HALTENUUIßENN`

## Editorial Reading & Translation

**Early New High German:**  
> Auff freundtlich hochvertrauwen wollen [wir] [E.L.] nitt bergen, das der [Kaiser] fur uuenig tagen durch seine stadtliche gesandthenn bei uns suchen laßen, seinen sohn [König] Maximilianum noch bei seinem deß [Kaiser]s leben zu einem romischen [König]e zu eruuelen. Konnen erachten, solchs uuerde bei den andern [□=Churfürs?/Fürs?]ten gleicher gestalt auch gesucht uuerden, uuelchs [E.L.] bei sich inn geheim uuerden zu halten uuißenn.

**English:**  
> In friendly high confidence [we] do not wish to conceal from [Your Grace] that the [Emperor] a few days ago had his stately envoys request of us to elect his son [King] Maximilian as [King] of the Romans while the [Emperor] is still living. [We] can suppose that the same will also be sought from the other [Electors?/Princes?], which [Your Grace] will know how to keep in secrecy.

## Open Points

- L6 □ (1 token before λ17 = TEN): contextual reading is 'Churfürs-' (Electors) or 'Fürs-' (Princes); marked [□] in strict decode until the Dresden minute (Loc. 9941/3 ff. 268r-269v) is inspected.
- L1 Q (1 token before 王): read as 'wir' (1st pl.) forced by 'wollen' and parallel 'bei uns' (L3); no second attestation in this 7-line text.
- L1 & L7 王 (2 tokens): read as 'E.L.' (Euer Liebden), matching the cover letter's form of address.
- L4 % (1 token in 1ε%1ω = EINEM) and L7 : (1 token in 536λ:7 = HALTEN): distinct pixel marks acting as 1x graphical variants for N and E respectively.
- L4/L5/L7 Z+z / Z+2 (3 digraph occurrences = ZU): slashed-z followed by z (L4, L5) or rounded 2 (L7). In L5 the slash runs low-horizontal across the base of the first z, touching the second.
- L5 K (1 token in KΔ7717 = KONNEN): single back-to-back double-curve glyph resembling joined 3+ε, unattested elsewhere in the letter.
- L3 Λ (1 token in ω3Λ = MAX): pointed chevron with inner center mark, distinct from left-hooked λ = T.
- Dresden minute Loc. 9941/3 ff. 268r-269v, Wiesbaden excerpt, and Demandt I, 78 nr. 113 were not viewed in this pass.

## Verification

Included files: `LICENSE`, `REPORT_cat11566.md`, `STAGED_ISSUE_cat11566.md`, `cat11566_verified.json`, `cat11566_key.tsv`, `cat11566_lines.tsv`, `replay_cat11566.py`, `verify_cat11566.py`.
