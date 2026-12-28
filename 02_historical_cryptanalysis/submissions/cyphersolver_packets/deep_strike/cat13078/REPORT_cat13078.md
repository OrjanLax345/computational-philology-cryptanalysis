# Decipherment Report — Catalogue #13078 (Jean de Montereul to Cardinal Mazarin, 1/11 June 1646)

## 1. Document Identification & Prior Work
- **Catalogue ID:** `#13078` (`cls: A`, `open`)
- **Correspondents & Date:** **Jean de Montereul** (Newcastle) to **Cardinal Jules Mazarin**, `1/11 June 1646` (signed `A newcastel 11.e Juin 1646` on f. 73r; French).
- **Archival Shelfmark:** Paris, Bibliothèque nationale de France (BnF), *Français 15994*, **ff. 72r–73r** (f. 73v blank), digital record [`ark:/12148/btv1b9007464s`](https://gallica.bnf.fr/ark:/12148/btv1b9007464s/f76.item), accessed via BnF's public IIIF v3 API (`openapi.bnf.fr`).
- **Extent:** **308 cipher groups** across three pages: f. 72r (**31** groups), f. 72v (**146** groups, excluding the bottom-right catchword `10.` repeating f. 73r L01 token 1), and f. 73r (**131** groups). Note that the bottom sheet edge of f. 72 is trimmed shorter than f. 73, so f. 73r's date and signature appear below f. 72r in scan `f76`.
- **Prior Work Credited:**
  - **dbourdeau (22 December 2026 screening draft in `catalogue.json`; vetted 27 December 2026 by dbourdeau with Claude Opus 5.6):** Previously identified the two-figure syllabic/diacritic cipher during source screening, reached an unwritten partial draft covering `270/308` groups, and cited the phrases *"... de passer par Londres"* and *"pour avoir fait sauver le pauvre Hudson qui a aidé le Roy en [son voyage]"*.
  - **Edition & Repository Sweep:** Not found in J. G. Fotheringham's edition (*The Diplomatic Correspondence of Jean de Montereul and the Brothers de Bellièvre, 1645–48*, 1898–99), DECODE, Cryptiana, or existing repository targets. This work is **ciphertext-only with respect to key material** (clear-text French context, correspondents, place, and date appear on the manuscript).

## 2. Bare-Ink Visual Audit (Native 5621×4349 BnF IIIF Scans)
Every single one of the 308 cipher groups was audited directly on 1:1 native-resolution BnF IIIF crops (`5582×4351` on `f76`, `5621×4349` on `f77`), with enlarged side-by-side comparisons on every contested digit, dot (`¨`), overbar (`¯`), blot, and non-numeric sign:

1. **Resolution of the `30` flag on f. 72v L05 (`11. 30¨. 19. 17¨. 30. 76.`):** High-resolution bare-ink inspection shows two crisp dots above the first `30` (`30¨`) and none above the second (`30`). On the regular `+5` syllabic grid, `30¨ = gu` (`26¨–30¨ = ga, ge, gi, go, gu`), `19 = i`, `17¨ = de`, `30 = le Roy`, and `76 = dans` (D-block). The phrase reads **`qui a guidé le Roy dans son voyage`** — refining the screening draft's *"qui a aidé le Roy en"* and matching Michael Hudson's historical role as Charles I's guide from Oxford to the Scottish camp.
2. **Resolution of f. 72v L17 (`11. [3]93¯. 81.`):** Enlarged inspection shows a heavily blotted/cancelled false-start `3` (with no period after it) immediately preceding a crisp overbarred `93¯.` (`Vostre`, V-block) and `81.` (`Eminence`, E-block) → **`obligations a Vostre Eminence`**.
3. **Resolution of straight-stemmed `q.` vs curved-tail `9.`:** Side-by-side crops of all 17 `9`/`q` glyphs show two distinct characters: curved-tail `9.` (`t`, 14× clean + 1× slip = 15× raw) versus straight-stemmed calligraphic lowercase `q.` (`u`/`v`, 2×: `pau[q]re` on f. 72v L05 and `jo[q]rs` on f. 72v L23, matching Montereul's clear-text `q` in `qui`). On f. 73r L09 (`Edimbourg`), the clerk wrote a curved `9.` right after `99¯.` — a clear perseveration slip for `q`/`8` (`u`).
4. **Resolution of f. 73r L05 (`3. 16. d. 70¨. 19. 9.`):** Enlarged crops confirm an unmistakable calligraphic lowercase `d.` (identical to clear-text `d` in `demandé` and `d'en`) immediately following `3` (`o`) and `16` (`f`) before `70¨. 19. 9.` (`roit`). It functions as a probable consonant-doubling sign (*double*), yielding **`offroit`** (*comme president du comite offroit d'en faire la proposition*).
5. **Resolution of cursive digraph `uy.` (f. 73r L04 and L08):** Occurs twice (`27¨. uy. 10.` and `5¯. uy. 15. 13. 69¨. 70¨. 2. 9.`). Comparing directly against `uy` in `luy` (f. 73r L04) and `celuy` (f. 73r L08) confirms the same three-stroke cursive digraph. Assigning **`uy = en`** (probable homophone of `88 = en`) gives exact **`il[s] en ecriront`** on L08 and **`ge[en]s`** (*gens*, with overlapping vowel parallel to `e-de-i-m-bo-[u]-r-g` on L09) on L04.
6. **Resolution of `0.` (f. 72r L05) vs crossed `0/` (f. 72r L07):** `0.` on L05 is completely open (`venir a Newcastell`, probable homophone `0 = a`), whereas `0/` on L07 carries a crisp horizontal stroke through the oval (`auprés du Parlement 0/. 53. 63¨.`). We keep **`0/` honestly unassigned (`[?]`)** in the key table while noting the two compatible explanations: either a null / cancelled `0` preceding `53 = auant` + `63¨ = que` (*auant que les affaires de deça ne soient reglees*, fitting 17th-century expletive *ne*), or a special word-sign `jusqu'` preceding `53 = a ce`.
7. **Ink holes on f. 72v bottom margin:** Two dark crescent ink holes sit directly beneath f. 72v L30; native inspection confirms zero cipher digits are destroyed (the right blot lightly grazes only the bottom tip of `17¨`).
8. **Adjacent Bellièvre letters (ff. 71r and 74r, scans `f75` and `f78`):** Both letters (Montereul to Bellièvre, same date 1/11 June 1646) use the same general French numeric+diacritic nomenclator family (and f. 74r likewise mixes lowercase letters `a.`, `q.` into its numeric cipher stream), but they use a **separate Montereul–Bellièvre key** containing acute-accented numerals (`4́`, `14́`, `29̈́`, `46́`) and barred small numbers (`9̄`, `10̄`, `15̄`, `25̄`) absent from `#13078`. No code groups from ff. 71r or 74r are mixed into `#13078`.

## 3. Worked-Out Cipher Architecture & Structural Regularity
The recovered Montereul–Mazarin key comprises **100 active symbols** (`0` unused entries, `0` conflicting mappings) organized into four clean structural sections:

1. **Single-Letter Alphabet & Special Signs (`21` active symbols: `19` letters + `2` special signs):**
   - `11–20`: ascending `a, [b], c, d, e, f, g, [h], i, l` (`11=a, 13=c, 14=d, 15=e, 16=f, 17=g, 19=i, 20=l`).
   - `1–5`: ascending `m, n, o, p, [q]` (`1=m, 2=n, 3=o, 4=p`).
   - `22`: `r`.
   - `10–6`: descending `s, t, u, [x], y` (`10=s, 9=t, 8=u, 6=y`).
   - Homophones/special signs: `q = u/v` (2× confirmed), `0 = a` (1× probable), `d = f` doubler (1× probable), `uy = en` (2× probable).
2. **Royalty / Principal Personages Block (`3` active symbols, plain `24–32`):**
   - `24 = la Reyne` (1× probable), `30 = le Roy` (4× confirmed), `32 = le Prince` (1× probable).
3. **Continuous Initial-Letter-Grouped Nomenclator (`34` active symbols: plain `53–94` + overbarred `4¯–93¯`, plus `b`-syllables `97¯, 99¯`):**
   - Plain `53–94` spans **A through F**: `53 auant` (probable), `55 au`; `69 con`, `71 Comte`, `72 Chevalier` (2× probable; `Colonel` is an equally valid C-block title of Sir Robert Moray); `76 dans`, `77 deputez` (probable), `78 dit`; `81 Eminence` (probable), `82 Ecosse`, `83 Ecossois`, `88 en`, `89 et`; `91 fait`, `92 faire`, `94 France`.
   - Overbarred `4¯–93¯` continues **I through V**: `4¯ icy` (probable), `5¯ il` (`il`/`il[s]`); `11¯ les`, `16¯ luy`; `31¯ on`; `34¯ Parlement`, `35¯ par`, `36¯ peu`, `39¯ pas`, `40¯ pour`; `48¯ quel`, `49¯ quil`; `57¯ sans`, `70¯ son`; `72¯ tout`; `93¯ Vostre` (probable).
   - Overbarred `97¯ = be` and `99¯ = bo` supply `b`-row CV syllables (`+2` spacing: `96¯=ba, 97¯=be, 98¯=bi, 99¯=bo`).
4. **Regular `+5` Dotted CV Syllabic Grid (`42` active symbols, `11¨–96¨`):**
   - Every single one of the **42 attested dotted syllables** satisfies `code = row_base + vowel_index(a=0, e=1, i=2, o=3, u=4)` with zero exceptions across 15 alphabetical consonant rows: `c=11`, `d=16`, `f=21`, `g=26`, `h=32`, `j=37`, `l=42`, `m=47`, `n=52`, `p=57`, `qu=62`, `r=67`, `s=72`, `t=89`, `v=94`.

## 4. Quantitative Summary & Attestation Hygiene
- **Total cipher groups:** **308** (f. 72r: 31, f. 72v: 146, f. 73r: 131).
- **Active key entries:** **100** (`0` zero-occurrence entries; `0` bijectivity conflicts; `89` confirmed + `11` probable).
  - **Attestation split (repaired/intended stream):** **100 active entries = 54 attested ≥ 2× + 46 singletons (1×)**.
  - **Attestation split (raw unblemished ink):** **99 unblemished entries = 54 attested ≥ 2× + 45 singletons (1×)**, plus `93¯` occurring 1× with blotted false-start `[3]`.
- **Token coverage:**
  - **Raw clean confirmed tokens (zero slip repairs, zero probable entries):** **287 / 308 (93.2%)**.
  - **Raw bare-ink tokens mapped in key (zero slip repairs):** **303 / 308 (98.4%)**.
  - **Editorial slip-repaired tokens mapped in key:** **307 / 308 (99.7%)** (`294` confirmed + `13` probable + `1` unassigned `0/`).
- **Exact unmodified received whole cipher words** (strictly excluding `1` mixed clear+cipher unit `presente-ment`, `8` words containing a logged clerk slip/omitted dot, `2` orthographic-overlap/number-agreement words `ge[en]s` and `il[s]`, and `1` unassigned token `0/`):
  - **Confirmed-only exact unmodified received whole words:** **119 / 140** full cipher words.
  - **All-keyed exact unmodified received whole words (confirmed + probable):** **130 / 140** full cipher words.
- Because 8 bare-ink clerk slips/omitted diacritics occur, 1 crossed-zero token (`0/`) remains unassigned, and 11 active key entries are probable (`72` could be either `Chevalier` or `Colonel`), we classify `#13078` conservatively as **decoded** rather than claiming a noise-free complete reading.

## 5. Logged Bare-Ink Clerk Slips & Omitted Diacritics (8 Instances)
All 8 anomalies are preserved verbatim in the raw bare-ink transcription and separated strictly from editorial readings. Raw omitted-dot forms (`18`, `68`, `73`) are **not** inserted into `key.tsv`.

| Location | Raw Ink | Editorial Symbol | Type | Paleographic Note |
|---|---|---|---|---|
| f. 72v L17 (#2) | `[3]93¯` | `93¯` (`Vostre`) | `false_start_blot` | Heavily inked/cancelled false-start digit 3 immediately before 93¯ with no separating dot (Vostre in a Vostre Eminence) |
| f. 72v L18 (#3) | `73` | `73¨` (`se`) | `omitted_diaeresis` | Bare 73 with no dots above; clerk omitted diaeresis of 73¨ (se) in pas-se-r |
| f. 72v L29 (#5) | `18` | `18¨` (`di`) | `omitted_diaeresis` | Bare 18 with no dots above; clerk omitted diaeresis of 18¨ (di) in ven-d-re-di |
| f. 72v L30 (#4) | `13¨` | `14¨` (`co`) | `digit_slip` | Crisp 13¨ (ci) written for 14¨ (co) in ac-co-r-de-ro-i-t (cf. correct 14¨ in accorder on f. 73r L7) |
| f. 73r L03 (#5) | `57¨` | `53¨` (`ne`) | `digit_slip` | Crisp 57¨ (pa) written for 53¨ (ne) in do-n-ne-ro-i-t (cf. correct 53¨ in u-ne five tokens later on same line) |
| f. 73r L09 (#7) | `9` | `q` (`u`) | `perseveration_slip` | Curved-tail 9 (t) written immediately after 99¯ for straight-stemmed q/8 (u) in E-di-m-bo-u-r-g |
| f. 73r L15 (#1) | `20` | `20¨` (`du`) | `omitted_diaeresis` | Bare 20 with no dots above; clerk omitted diaeresis of 20¨ (du) in en faueur du dit Chevalier Moray |
| f. 73r L16 (#5) | `68` | `68¨` (`re`) | `omitted_diaeresis` | Bare 68 with no dots above; clerk omitted diaeresis of 68¨ (re) in e-s-t-re (cf. crisp 68¨ on next line) |

## 6. Raw Bare-Ink Transcription (308 Cipher Groups)
```text
f. 72r L01: La haste du partement de M.r de Bellieure m'oblige
f. 72r L02: Encore a presser le mien pour luy donner auis
f. 72r L03: que 30. 89. 11¯. 83. qui sont presque 17¨. 69. 9. 67¨. 19. 68¨. sentiment
f. 72r L04: en touttes choses s'accordent maintenant dans la
f. 72r L05: pencee quils ont 64¨. 20. 19¨. 19. 9. 95¨. 54¨. 22. 0. Newcastell
f. 72r L06: presente 48¨. 2. 9. et quil ne peut rien faire auprés
f. 72r L07: 20¨. 34¯. 0/. 53. 63¨. les affaires 17¨. 17¨. 11¨. 53¨. soient reglees.
f. 72v L01: Cependant comme on ne me conseille point
f. 72v L02: dutout 17¨. 57¨. 10. 73¨. 22. 35¯. 45¨. 2. 14. 68¨. 10. particulieremt
f. 72v L03: depuis que 43¨. 34¯. a vn nouueau sujet de me
f. 72v L04: vouloir 47¨. 20. pour auoir fait 72¨. 8. 95¨. 22. 43¨. 57¨. 8.
f. 72v L05: q. 68¨. 36¨. 14. 70¯. qui 11. 30¨. 19. 17¨. 30. 76. son voyage
f. 72v L06: et que Je ne scay pas si ie pourray faire grande
f. 72v L07: diligence par mer.
f. 72v L08: J'ecri ce billet en partant pour supplier V. Em.ce
f. 72v L09: de vouloir faire en sorte que 43¨. 78. 74¨. 15. 8. 22. 17¨. 97¯.
f. 72v L10: 20. 44¨. 15. 8. 68¨. 53¨. 35¯. 90¨. 39¯. auant que Jaye lhonneur
f. 72v L11: de me rendre prés delle, ou s'il est 35¯. 91¨. 49¯. 39¯. 73¨.
f. 72v L12: seulement 11. 45¨. 2. 14. 68¨. 10. 57¯. 10. 6. arrester . au
f. 72v L13: reste quelque 36¯. 17¨. satisfaction que 30. recoiue
f. 72v L14: 4¯. presentement, et quelque 36¯. quil en espere
f. 72v L15: Encore a laduenir, Il ne laisse pas de temoigner
f. 72v L16: dans touttes les Rencontres quil a dextremes
f. 72v L17: obligations 11. [3]93¯. 81. Il écrit 11. 24. 72¨. 22¨. 1. 48¨. 17¨.
f. 72v L18: 92. 39¯. 73. 22. 88. 94. 32. 70¯. 23¨. 20. 10. le plus promptement
f. 72v L19: quil se pourra et cela ce semble auec beaucoup de
f. 72v L20: sujet.
f. 72v L21: Je parts auec lagreement des Seigneurs d'Ecosse
f. 72v L22: qui sont en cette ville qui eussent desiré seulemt
f. 72v L23: que Jeusse 11. 9. 90¨. 2. 20¨. 48¯. 63¨. 10. 40¨. q. 22. 10. Mais
f. 72v L24: outre ceque Je viens de mander a V. Em.ce 30. ne
f. 72v L25: 48¨. l'a point encore voulu permettre 43¨. 71. 17¨. 45¨.
f. 72v L26: 18¨. 11. 2. 12¨. 16¯. duquel Jauois eu plus de sujet 17¨. 48¨. 4.
f. 72v L27: 42¨. 19. 2. 14. 68¨. et 11. qui Jauois 15. 96¨. 90¨. 17¨. 35¯. 43¨. 22.
f. 72v L28: depuis que Je suis Icy me vint trouuer chéz
f. 72v L29: moy 95¨. 2. 14. 68¨. 18. dernier pour me dire que
f. 72v L30: non seulement 31¯. 11. 13. 13¨. 22. 17¨. 70¨. 19. 9. 11¯. 27¨. 2.
f. 73r L01: 10. 17¨. 50¨. 2. 9. 70¨. 73¨. 40¯. les recreües du Regiment
f. 73r L02: des gardes Ecossoises aincy que Je l'auois demandé,
f. 73r L03: Mais 65¨. 2. 19¨. 2. 57¨. 70¨. 19. 9. 8. 53¨. permission 17¨. 43¨. 95¨.
f. 73r L04: 22. 17¨. 10. 27¨. uy. 10. 35¯. 72¯. 15. 20. 82. et que luy mesme
f. 73r L05: comme 4. 68¨. 74¨. 17¨. 2. 9. 20¨. 14¨. 1. 49¨. 90¨. 3. 16. d. 70¨. 19. 9.
f. 73r L06: d'en faire la proposition. ce nest pas touttefois 12¨.
f. 73r L07: 14¨. 1. 49¨. 9. 90¨. 13¨. qui en doit 11. 13. 14¨. 22. 17¨. 22. 42¨. 58¨. 22.
f. 73r L08: 49¨. 10. 74¨. 31¯. mais 5¯. uy. 15. 13. 69¨. 70¨. 2. 9. 11. celuy qui est
f. 73r L09: 11. 15. 17¨. 19. 1. 99¯. 9. 22. 17. 43¨. 72. 50¨. 67¨. 6. 11. Sans doutte
f. 73r L10: beaucoup contribué a cela. M. le Comte d'Angus
f. 73r L11: m'a enuoyé Icy vn officier de son Regiment pour
f. 73r L12: m'asseurer quil trouueroit moyen d'enuoyer des
f. 73r L13: recreües aux siens 38¨. 42¨. 6. 91. 11. 22. 68¨. 10. 90¨. 22. afin
f. 73r L14: quaussitost que 11¯. 77. 18¨. 13¨. 55. 70¨. 2. 9. 15. 13. 69¨. 9. 88.
f. 73r L15: faueur 20. 78. 72. 50¨. 67¨. 6. 5¯. demande la mesme
f. 73r L16: chose, 12¨. qui luy pourra difficilement 15. 10. 9. 68.
f. 73r L17: 68¨. 25¨. 73¨. Je demande a V. Em.ce la permission de
f. 73r L18: me dire auec toutte sorte de Respect
```

## 7. Raw Unedited Token-by-Token Decode (Zero Slip Repairs)
```text
f. 72r L01: La haste du partement de M.r de Bellieure m'oblige
f. 72r L02: Encore a presser le mien pour luy donner auis
f. 72r L03: que {le Roy et les Ecossois} qui sont presque {de con t ra i re} sentiment
f. 72r L04: en touttes choses s'accordent maintenant dans la
f. 72r L05: pencee quils ont {qui l do i t ve ni r a} Newcastell
f. 72r L06: presente {me n t} et quil ne peut rien faire auprés
f. 72r L07: {du Parlement [0/?] auant que} les affaires {de de ca ne} soient reglees.
f. 72v L01: Cependant comme on ne me conseille point
f. 72v L02: dutout {de pa s se r par lo n d re s} particulieremt
f. 72v L03: depuis que {le Parlement} a vn nouueau sujet de me
f. 72v L04: vouloir {ma l} pour auoir fait {sa u ve r le pa u}
f. 72v L05: {u re hu d son} qui {a gu i de le Roy dans} son voyage
f. 72v L06: et que Je ne scay pas si ie pourray faire grande
f. 72v L07: diligence par mer.
f. 72v L08: J'ecri ce billet en partant pour supplier V. Em.ce
f. 72v L09: de vouloir faire en sorte que {le dit si e u r de be}
f. 72v L10: {l li e u re ne par te pas} auant que Jaye lhonneur
f. 72v L11: de me rendre prés delle, ou s'il est {par ti quil pas se}
f. 72v L12: seulement {a lo n d re s sans s y} arrester . au
f. 72v L13: reste quelque {peu de} satisfaction que {le Roy} recoiue
f. 72v L14: {icy} presentement, et quelque {peu} quil en espere
f. 72v L15: Encore a laduenir, Il ne laisse pas de temoigner
f. 72v L16: dans touttes les Rencontres quil a dextremes
f. 72v L17: obligations {a [[3]93¯?] Eminence} Il écrit {a la Reyne sa fe m me de}
f. 72v L18: {faire pas [73?] r en France le Prince son fi l s} le plus promptement
f. 72v L19: quil se pourra et cela ce semble auec beaucoup de
f. 72v L20: sujet.
f. 72v L21: Je parts auec lagreement des Seigneurs d'Ecosse
f. 72v L22: qui sont en cette ville qui eussent desiré seulemt
f. 72v L23: que Jeusse {a t te n du quel que s jo u r s} Mais
f. 72v L24: outre ceque Je viens de mander a V. Em.ce {le Roy} ne
f. 72v L25: {me} l'a point encore voulu permettre {le Comte de lo}
f. 72v L26: {di a n ce luy} duquel Jauois eu plus de sujet {de me p}
f. 72v L27: {la i n d re} et {a} qui Jauois {e vi te de par le r}
f. 72v L28: depuis que Je suis Icy me vint trouuer chéz
f. 72v L29: moy {ve n d re [18?]} dernier pour me dire que
f. 72v L30: non seulement {on a c ci r de ro i t les ge n}
f. 73r L01: {s de mo n t ro se pour} les recreües du Regiment
f. 73r L02: des gardes Ecossoises aincy que Je l'auois demandé,
f. 73r L03: Mais {quo n do n pa ro i t u ne} permission {de le ve}
f. 73r L04: {r de s ge en s par tout e l Ecosse} et que luy mesme
f. 73r L05: comme {p re si de n t du co m mi te o f f ro i t}
f. 73r L06: d'en faire la proposition. ce nest pas touttefois {ce}
f. 73r L07: {co m mi t te ci} qui en doit {a c co r de r la pe r}
f. 73r L08: {mi s si on} mais {il en e c ri ro n t a} celuy qui est
f. 73r L09: {a e de i m bo t r g le Chevalier mo ra y a} Sans doutte
f. 73r L10: beaucoup contribué a cela. M. le Comte d'Angus
f. 73r L11: m'a enuoyé Icy vn officier de son Regiment pour
f. 73r L12: m'asseurer quil trouueroit moyen d'enuoyer des
f. 73r L13: recreües aux siens {je la y fait a r re s te r} afin
f. 73r L14: quaussitost que {les deputez di ci au ro n t e c ri t en}
f. 73r L15: faueur {l dit Chevalier mo ra y il} demande la mesme
f. 73r L16: chose, {ce} qui luy pourra difficilement {e s t [68?]}
f. 73r L17: {re fu se} Je demande a V. Em.ce la permission de
f. 73r L18: me dire auec toutte sorte de Respect
```

## 8. Editorial Slip-Repaired Token-by-Token Decode
```text
f. 72r L01: La haste du partement de M.r de Bellieure m'oblige
f. 72r L02: Encore a presser le mien pour luy donner auis
f. 72r L03: que {le Roy et les Ecossois} qui sont presque {de con t ra i re} sentiment
f. 72r L04: en touttes choses s'accordent maintenant dans la
f. 72r L05: pencee quils ont {qui l do i t ve ni r a} Newcastell
f. 72r L06: presente {me n t} et quil ne peut rien faire auprés
f. 72r L07: {du Parlement [0/?] auant que} les affaires {de de ca ne} soient reglees.
f. 72v L01: Cependant comme on ne me conseille point
f. 72v L02: dutout {de pa s se r par lo n d re s} particulieremt
f. 72v L03: depuis que {le Parlement} a vn nouueau sujet de me
f. 72v L04: vouloir {ma l} pour auoir fait {sa u ve r le pa u}
f. 72v L05: {u re hu d son} qui {a gu i de le Roy dans} son voyage
f. 72v L06: et que Je ne scay pas si ie pourray faire grande
f. 72v L07: diligence par mer.
f. 72v L08: J'ecri ce billet en partant pour supplier V. Em.ce
f. 72v L09: de vouloir faire en sorte que {le dit si e u r de be}
f. 72v L10: {l li e u re ne par te pas} auant que Jaye lhonneur
f. 72v L11: de me rendre prés delle, ou s'il est {par ti quil pas se}
f. 72v L12: seulement {a lo n d re s sans s y} arrester . au
f. 72v L13: reste quelque {peu de} satisfaction que {le Roy} recoiue
f. 72v L14: {icy} presentement, et quelque {peu} quil en espere
f. 72v L15: Encore a laduenir, Il ne laisse pas de temoigner
f. 72v L16: dans touttes les Rencontres quil a dextremes
f. 72v L17: obligations {a Vostre Eminence} Il écrit {a la Reyne sa fe m me de}
f. 72v L18: {faire pas se r en France le Prince son fi l s} le plus promptement
f. 72v L19: quil se pourra et cela ce semble auec beaucoup de
f. 72v L20: sujet.
f. 72v L21: Je parts auec lagreement des Seigneurs d'Ecosse
f. 72v L22: qui sont en cette ville qui eussent desiré seulemt
f. 72v L23: que Jeusse {a t te n du quel que s jo u r s} Mais
f. 72v L24: outre ceque Je viens de mander a V. Em.ce {le Roy} ne
f. 72v L25: {me} l'a point encore voulu permettre {le Comte de lo}
f. 72v L26: {di a n ce luy} duquel Jauois eu plus de sujet {de me p}
f. 72v L27: {la i n d re} et {a} qui Jauois {e vi te de par le r}
f. 72v L28: depuis que Je suis Icy me vint trouuer chéz
f. 72v L29: moy {ve n d re di} dernier pour me dire que
f. 72v L30: non seulement {on a c co r de ro i t les ge n}
f. 73r L01: {s de mo n t ro se pour} les recreües du Regiment
f. 73r L02: des gardes Ecossoises aincy que Je l'auois demandé,
f. 73r L03: Mais {quo n do n ne ro i t u ne} permission {de le ve}
f. 73r L04: {r de s ge en s par tout e l Ecosse} et que luy mesme
f. 73r L05: comme {p re si de n t du co m mi te o f f ro i t}
f. 73r L06: d'en faire la proposition. ce nest pas touttefois {ce}
f. 73r L07: {co m mi t te ci} qui en doit {a c co r de r la pe r}
f. 73r L08: {mi s si on} mais {il en e c ri ro n t a} celuy qui est
f. 73r L09: {a e de i m bo u r g le Chevalier mo ra y a} Sans doutte
f. 73r L10: beaucoup contribué a cela. M. le Comte d'Angus
f. 73r L11: m'a enuoyé Icy vn officier de son Regiment pour
f. 73r L12: m'asseurer quil trouueroit moyen d'enuoyer des
f. 73r L13: recreües aux siens {je la y fait a r re s te r} afin
f. 73r L14: quaussitost que {les deputez di ci au ro n t e c ri t en}
f. 73r L15: faueur {du dit Chevalier mo ra y il} demande la mesme
f. 73r L16: chose, {ce} qui luy pourra difficilement {e s t re}
f. 73r L17: {re fu se} Je demande a V. Em.ce la permission de
f. 73r L18: me dire auec toutte sorte de Respect
```

## 9. Cleaned French Reading
> Monseigneur,
> 
> La haste du partement de M.r de Bellieure m'oblige encore a presser le mien pour luy donner auis que le Roy et les Ecossois, qui sont presque de contraire sentiment en touttes choses, s'accordent maintenant dans la pencee qu'ils ont qu'il doit venir a Newcastell presentement, et qu'il ne peut rien faire auprés du Parlement [0/?] auant que les affaires de deça ne soient reglees.
> 
> Cependant comme on ne me conseille point dutout de passer par Londres, particulieremt depuis que le Parlement a vn nouueau sujet de me vouloir mal pour auoir fait sauuer le pauure Hudson qui a guidé le Roy dans son voyage, et que Je ne scay pas si ie pourray faire grande diligence par mer,
> 
> J'ecri ce billet en partant pour supplier V. Em.ce de vouloir faire en sorte que le dit sieur de Bellieure ne parte pas auant que J'aye l'honneur de me rendre prés d'elle, ou s'il est parti qu'il passe seulement a Londres sans s'y arrester. Au reste quelque peu de satisfaction que le Roy recoiue icy presentement, et quelque peu qu'il en espere encore a l'aduenir, Il ne laisse pas de temoigner dans touttes les Rencontres qu'il a d'extremes obligations a Vostre Eminence. Il écrit a la Reyne sa femme de faire passer en France le Prince son fils le plus promptement qu'il se pourra, et cela ce semble auec beaucoup de sujet.
> 
> Je parts auec l'agreement des Seigneurs d'Ecosse qui sont en cette ville, qui eussent desiré seulemt que J'eusse attendu quelques jours. Mais outre ce que Je viens de mander a V. Em.ce, le Roy ne me l'a point encore voulu permettre. Le Comte de Lodian, celuy duquel J'auois eu plus de sujet de me plaindre et a qui J'auois evité de parler depuis que Je suis Icy, me vint trouuer chéz moy vendredi dernier pour me dire que non seulement on accorderoit les gens de Montrose pour les recreües du Regiment des gardes Ecossoises aincy que Je l'auois demandé, Mais qu'on donneroit une permission de leuer des gens par toute l'Ecosse, et que luy mesme comme president du comite offroit d'en faire la proposition. Ce n'est pas touttefois ce committé cy qui en doit accorder la permission, mais il[s] en ecriront a celuy qui est a Edimbourg. Le Chevalier [or Colonel] Moray a sans doutte beaucoup contribué a cela. M. le Comte d'Angus m'a enuoyé Icy vn officier de son Regiment pour m'asseurer qu'il trouueroit moyen d'enuoyer des recreües aux siens. Je l'ay fait arrester afin qu'aussitost que les deputez d'icy auront ecrit en faueur du dit Chevalier [or Colonel] Moray, il demande la mesme chose, ce qui luy pourra difficilement estre refusé. Je demande a V. Em.ce la permission de me dire auec toutte sorte de Respect,
> 
> Monseigneur, De V. Em.ce le tres humble tres obeissant et tres fidele seruiteur, De montereul.
> A newcastel 11.e Juin 1646.

## 10. English Translation
> My Lord,
> 
> The haste of M. de Bellièvre's departure obliges me still further to press my own, in order to inform him that the King [Charles I] and the Scots, who are of nearly contrary opinion in all things, now agree in thinking that he ought to come to Newcastle immediately, and that he can accomplish nothing with Parliament [0/?] before affairs here are settled.
> 
> However, as I am strongly advised not to pass through London at all — particularly since Parliament has a new reason to bear me ill will for having helped poor [Michael] Hudson escape, who guided the King on his journey — and as I do not know whether I shall be able to make great speed by sea,
> 
> I write this note upon departing to entreat Your Eminence to be pleased to arrange that the said Sieur de Bellièvre does not depart before I have the honour of waiting upon you, or, if he has already left, that he only pass through London without stopping there. Moreover, however little satisfaction the King receives here at present, and however little he hopes for in the future, he does not fail to show on every occasion that he has extreme obligations to Your Eminence. He is writing to the Queen his wife [Henrietta Maria] to have the Prince his son [Charles, Prince of Wales] cross over into France as promptly as possible, and this, it seems, with good reason.
> 
> I am leaving with the consent of the Lords of Scotland who are in this town, who would only have wished that I had waited a few days. But besides what I have just reported to Your Eminence, the King has not yet been willing to allow me to do so. The Earl of Lothian [William Kerr, 3rd Earl of Lothian], the one of whom I had most reason to complain and to whom I had avoided speaking since I have been here, came to see me at my lodgings last Friday to tell me that not only would Montrose's men be granted as recruits for the Regiment of the Scottish Guards as I had requested, but that permission would be given to levy men throughout all of Scotland, and that he himself, as President of the Committee, offered to make the proposal. It is not, however, this committee here that must grant the permission, but they will write about it to the one in Edinburgh. Sir [or Colonel] Robert Moray has doubtless contributed greatly to this. The Earl of Angus [Archibald Douglas] sent an officer of his regiment here to assure me that he would find a way to send recruits to his men. I had him stay [detained him here] so that as soon as the deputies here have written in favour of the said Sir [or Colonel] Moray, he may ask for the same thing, which can hardly be refused to him. I ask Your Eminence's permission to subscribe myself with all manner of respect,
> 
> My Lord, Your Eminence's very humble, very obedient, and very faithful servant, De Montereul.
> At Newcastle, 11 June 1646 [N.S.; 1 June O.S.].

## 11. Primary BnF Scan Witnesses (SHA-256)
| View | Folios | Native Size | Bytes | SHA-256 (`full/max`) |
|---|---|---|---:|---|
| `f75` | ff. 70v-71r (adjacent Montereul to Bellievre, 1/11 June 1646) | `5600x4345` | 812,317 | `22ed965f103d8e823d19aa2c2c4c675ac028cb83371ba473545b065feaab96c1` |
| `f76` | f. 71v (blank) and f. 72r (target #13078 start, 31 groups) | `5582x4351` | 772,695 | `a1d85eea410a71c53898ab7b8044d9ed69b9214bc81b9b5c829e94da211fb7d6` |
| `f77` | f. 72v (target #13078 middle, 146 groups excl. catchword 10.) and f. 73r (target #13078 end, 131 groups) | `5621x4349` | 848,397 | `c0faf24847ea8b918a410ed710043cbe272c3b927a75ef7d04ea980a8c2efd0d` |
| `f78` | f. 73v (blank) and f. 74r (adjacent Montereul to Bellievre re: M. de Sabran) | `5602x4344` | 763,066 | `ec285a7ff3858bf933d8323e3884ab8d07ab9a11017703a80c1b21915c1ef4e3` |
