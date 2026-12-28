# Catalogue #13078: Decipherment of Jean de Montereul to Cardinal Mazarin (1/11 June 1646, BnF Français 15994 ff. 72r–73r, 308 groups)

- **Catalogue entry:** `#13078` (`cls: A`, `open`, 308 groups)
- **Archival source:** Paris, Bibliothèque nationale de France (BnF), *Français 15994*, **ff. 72r–73r** (f. 73v blank), [`ark:/12148/btv1b9007464s`](https://gallica.bnf.fr/ark:/12148/btv1b9007464s/f76.item), visually audited on native-resolution BnF IIIF v3 scans (`f76` 5582×4351, `f77` 5621×4349; plus adjacent `f75` and `f78` for cross-key check).
- **Correspondents & date:** **Jean de Montereul** (Newcastle) to **Cardinal Jules Mazarin**, **1/11 June 1646** (signed `A newcastel 11.e Juin 1646` on f. 73r; French).
- **Prior work credited:**
  - **dbourdeau** (22 Dec 2026 screening draft note in `catalogue.json`; vetted 27 Dec 2026 with Claude Opus 5.6), who identified the two-figure syllabic/diacritic cipher, reached an unwritten partial draft of `270/308` groups, and cited *"... de passer par Londres"* and *"pour avoir fait sauver le pauvre Hudson qui a aidé le Roy en [son voyage]"*.
  - Ciphertext-only with respect to key material (clear-text French scaffolding, correspondents, place, and date appear on the manuscript). Not found in Fotheringham's edition (1898–99), DECODE, Cryptiana, or existing repository target folders.
- **Result summary:** **Decoded** — **307/308 groups (99.7%)** mapped after logging 8 bare-ink clerk slips/omitted diacritics (**303/308 = 98.4%** mapped directly on raw bare ink; **287/308 = 93.2%** clean confirmed raw tokens without probable entries or slip repairs; **1** crossed-zero token `0/` on f. 72r L07 left honestly unassigned `[?]`).
  - **Active key table:** **100 active entries** (`0` zero-occurrence entries, `0` bijectivity conflicts) = **54 attested ≥ 2× + 46 singletons (1×)** on the intended/repaired stream (`89` confirmed + `11` probable; `99` unblemished raw entries = `54 ≥ 2× + 45 singletons`, plus `93¯` occurring 1× after a blotted false-start `3`).
  - **Exact unmodified received whole cipher words:** **119/140** confirmed-only (**130/140** including probable entries), strictly excluding 1 mixed clear+cipher unit (`presente-ment`), 8 slip-repaired words, 2 orthographic-overlap/number-agreement words (`ge[en]s`, `il[s]`), and 1 unassigned token (`0/`).
- **License & Attribution:** Scoped MIT License — **Vincent Johansson, assisted by Google Gemini (via Google Antigravity)** (applies solely to original transcriptions, key table, verification script, and commentary; BnF scans remain under BnF terms and are not redistributed).

---

## Key Findings & Bare-Ink Refinements

1. **Full four-part architecture worked out:**
   - **Single letters & special signs (`21` active: `19` letters + `2` special signs):** `11–20 = a–l` ascending (`11=a, 13=c, 14=d, 15=e, 16=f, 17=g, 19=i, 20=l`), `1–5 = m–q` ascending (`1=m, 2=n, 3=o, 4=p`), `22 = r`, `10–6 = s–y` descending (`10=s, 9=t, 8=u, 6=y`), plus straight-stemmed `q = u/v` (2× confirmed), `0 = a` (1× probable), calligraphic `d = f` doubler (1× probable), and cursive `uy = en` (2× probable).
   - **Plain royalty block (`24–32`):** `24 = la Reyne` (probable), `30 = le Roy` (confirmed, 4×), `32 = le Prince` (probable).
   - **Continuous initial-letter nomenclator (`53–94` A–F → `4¯–93¯` I–V, plus `97¯=be, 99¯=bo`):** Plain `53–94` covers A–F (`auant, au; con, Comte, Chevalier [or Colonel]; dans, deputez, dit; Eminence, Ecosse, Ecossois, en, et; fait, faire, France`); overbarred `4¯–93¯` continues I–V (`icy, il; les, luy; on; Parlement, par, peu, pas, pour; quel, quil; sans, son; tout; Vostre`).
   - **Regular `+5` dotted CV syllabary (`42` active syllables, `11¨–96¨`):** All 42 attested dotted syllables fit `row_base + vowel_index(a,e,i,o,u)` across 15 alphabetical consonant rows (`c=11, d=16, f=21, g=26, h=32, j=37, l=42, m=47, n=52, p=57, qu=62, r=67, s=72, t=89, v=94`) with zero exceptions.
2. **Bare-ink resolutions of contested glyphs:**
   - **f. 72v L05 (`11. 30¨. 19. 17¨. 30. 76.`):** Native zoom reveals two crisp dots over the first `30` (`30¨ = gu`) and bare `30` (`le Roy`) second, yielding **`qui a guidé le Roy dans son voyage`** (refining the screening draft's *"qui a aidé le Roy en"* and resolving the double-`30` question).
   - **f. 72v L17 (`11. [3]93¯. 81.`):** Blotted/cancelled false-start `3` immediately before `93¯.` (`Vostre`) + `81.` (`Eminence`) → **`a Vostre Eminence`**.
   - **f. 73r L05 (`3. 16. d. 70¨. 19. 9.`):** Unmistakable calligraphic lowercase `d.` functioning as a probable consonant-doubling sign (*double*) after `o-f-` before `-roit` → **`offroit`**.
   - **f. 72v L05 & L23 (`q.` vs `9.`):** Straight-stemmed `q.` (`u`/`v`, matching clear-text `q`) cleanly contrasts with curved-tail `9.` (`t`, 14× clean + 1× perseveration slip on f. 73r L09 in `Edimbourg`).
   - **f. 72r L07 (`0/`):** Crossed zero kept honestly unassigned `[?]` (likely null or cancelled `0` before `53 = auant` + `63¨ = que`, or special sign `jusqu'` before `53 = a ce`).
   - **Adjacent f. 71r & f. 74r (Montereul to Bellièvre, same date):** Visually verified on BnF scans `f75` and `f78` to use a separate Montereul–Bellièvre key with acute accents (`4́`, `14́`, `29̈́`, `46́`) and barred small digits (`9̄`, `10̄`, `15̄`, `25̄`) absent from `#13078`.
3. **Eight logged bare-ink clerk slips/omitted diacritics (preserved verbatim in raw stream):**
   - `f. 72v L17` `[3]93¯` → `93¯` (`Vostre`); `f. 72v L18` `73` → `73¨` (`se`); `f. 72v L29` `18` → `18¨` (`di`); `f. 72v L30` `13¨` → `14¨` (`co`); `f. 73r L03` `57¨` → `53¨` (`ne`); `f. 73r L09` `9` → `q` (`u`); `f. 73r L15` `20` → `20¨` (`du`); `f. 73r L16` `68` → `68¨` (`re`).

---

## Cleaned French Reading & English Translation

### Cleaned French Reading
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

### English Translation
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

---

<details>
<summary>Raw bare-ink transcription, raw unedited decode, editorial decode, and byte-identical inline <code>key.tsv</code> and <code>tokens.tsv</code></summary>

### Raw Bare-Ink Transcription (308 Groups)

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

### Raw Unedited Token-by-Token Decode (Zero Slip Repairs)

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

### Editorial Slip-Repaired Token-by-Token Decode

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

### `key.tsv` (100 active entries = 54 attested >= 2x + 46 singletons; 0 unused)

```tsv
symbol	value	series	block	confidence	raw_count	repaired_count	notes
0	a	letter_plain	homophone	probable	1	1	1x in venir a Newcastell (f. 72r L5); homophone of 11=a
1	m	letter_plain	m-q (1-5)	confirmed	4	4	4x: femme, comite, committe, Edimbourg
2	n	letter_plain	m-q (1-5)	confirmed	14	14	14x: presentement, Londres x2, attendu, Lodian, plaindre, vendredi, gens, Montrose, quon, don[ne]roit, president, ecriront, auront
3	o	letter_plain	m-q (1-5)	confirmed	1	1	1x in offroit (f. 73r L5); locked by 1=m, 2=n, 3=o, 4=p
4	p	letter_plain	m-q (1-5)	confirmed	2	2	2x: plaindre, president
6	y	letter_plain	s-y desc (10-6)	confirmed	4	4	4x: s'y, Moray x2, l'ay
8	u	letter_plain	s-y desc (10-6)	confirmed	5	5	5x: sauuer, pauure, sieur, Bellieure, une
9	t	letter_plain	s-y desc (10-6)	confirmed	15	14	15x raw (14x clean + 1x perseveration slip for q/8 in Edimbourg f. 73r L9); curved-tail 9 contrasts with straight-stemmed q
10	s	letter_plain	s-y desc (10-6)	confirmed	13	13	13x: passer, Londres x2, s'y, fils, quelques, jours, gens x2, des, permission, arrester, estre
11	a	letter_plain	a-l (11-20)	confirmed	13	13	13x: a (preposition/verb) x8, attendu, Lodian, accorderoit, accorder, arrester
13	c	letter_plain	a-l (11-20)	confirmed	4	4	4x: accorderoit, accorder, ecriront, ecrit
14	d	letter_plain	a-l (11-20)	confirmed	5	5	5x: Londres x2, Hudson, plaindre, vendredi
15	e	letter_plain	a-l (11-20)	confirmed	8	8	8x: sieur, Bellieure, evite, toute, ecriront, Edimbourg, ecrit, estre
16	f	letter_plain	a-l (11-20)	confirmed	1	1	1x in offroit (f. 73r L5); locked by 15=e, 16=f, 17=g
17	g	letter_plain	a-l (11-20)	confirmed	1	1	1x in Edimbourg (f. 73r L9); locked by 15=e, 16=f, 17=g
19	i	letter_plain	a-l (11-20)	confirmed	8	8	8x: contraire, doit, guide, plaindre, accorderoit, donneroit, offroit, Edimbourg
20	l	letter_plain	a-l (11-20)	confirmed	6	5	6x raw (5x clean: quil, mal, Bellieure, fils, l'Ecosse + 1x omitted-dot slip for 20¨=du on f. 73r L15)
22	r	letter_plain	r (22)	confirmed	15	15	15x: venir, passer x2, sauuer, sieur, jours, parler, accorderoit, leuer, accorder x2, permission, Edimbourg, arrester x2
q	u	letter_alphabetic	homophone	confirmed	2	3	2x raw (pauure f. 72v L5, jours f. 72v L23; +1x repaired in Edimbourg f. 73r L9); straight vertical stem matching clear-text q, homophone of 8=u
d	f	special_alphabetic	doubler	probable	1	1	1x in 3.16.d.70¨.19.9 (f. 73r L5): calligraphic lowercase d, likely consonant-doubling sign (double) yielding offroit
uy	en	special_digraph	homophone	probable	2	2	2x: 5¯.uy.ecriront (f. 73r L8: il[s] en ecriront) and 27¨.uy.10 (f. 73r L4: ge[en]s = gens with overlapping vowel); homophone of 88=en
24	la Reyne	nomenclator_royalty	royalty (24-32)	probable	1	1	1x in a [24] sa femme (f. 72v L17; Henrietta Maria); parallels 30=le Roy and 32=le Prince
30	le Roy	nomenclator_royalty	royalty (24-32)	confirmed	4	4	4x: le Roy et les Ecossois, guide le Roy dans, que le Roy recoiue, le Roy ne me l'a point
32	le Prince	nomenclator_royalty	royalty (24-32)	probable	1	1	1x in en France [32] son fils (f. 72v L18; Charles, Prince of Wales); parallels 24=la Reyne and 30=le Roy
53	auant	nomenclator_plain	A-block	probable	1	1	1x before 63¨=que in auprés du Parlement [0/] [53] que les affaires de deça ne soient reglees (f. 72r L7); A-block before 55=au; alternative a ce if 0/=jusques
55	au	nomenclator_plain	A-block	confirmed	1	1	1x in au-ro-n-t (f. 73r L14); A-block
69	con	nomenclator_plain	C-block	confirmed	1	1	1x in de con-t-ra-i-re sentiment (f. 72r L3); C-block
71	Comte	nomenclator_plain	C-block	confirmed	1	1	1x in le Comte de Lodian (f. 72v L25; William Kerr, 3rd Earl of Lothian); C-block
72	Chevalier	nomenclator_plain	C-block	probable	2	2	2x: le [72] Moray (f. 73r L9) and du dit [72] Moray (f. 73r L15); C-block after 71=Comte; Sir Robert Moray was both Chevalier and Colonel (either C-block title fits)
76	dans	nomenclator_plain	D-block	confirmed	1	1	1x in guide le Roy dans son voyage (f. 72v L5); D-block before 77-78
77	deputez	nomenclator_plain	D-block	probable	1	1	1x in les [77] d'ici auront ecrit (f. 73r L14); D-block strictly between 76=dans and 78=dit
78	dit	nomenclator_plain	D-block	confirmed	2	2	2x: le dit sieur de Bellieure (f. 72v L9) and du dit Chevalier Moray (f. 73r L15); D-block
81	Eminence	nomenclator_plain	E-block	probable	1	1	1x in obligations a Vostre Eminence (f. 72v L17); E-block before 82=Ecosse, paired with 93¯=Vostre for addressee Cardinal Mazarin
82	Ecosse	nomenclator_plain	E-block	confirmed	1	1	1x in par toute l'Ecosse (f. 73r L4); E-block right before 83=Ecossois
83	Ecossois	nomenclator_plain	E-block	confirmed	1	1	1x in le Roy et les Ecossois (f. 72r L3); E-block right after 82=Ecosse
88	en	nomenclator_plain	E-block	confirmed	2	2	2x: passer en France (f. 72v L18) and ecrit en faueur (f. 73r L14); E-block before 89=et
89	et	nomenclator_plain	E-block	confirmed	1	1	1x in le Roy et les Ecossois (f. 72r L3); E-block right after 88=en
91	fait	nomenclator_plain	F-block	confirmed	1	1	1x in je l'ay fait arrester (f. 73r L13); F-block right before 92=faire
92	faire	nomenclator_plain	F-block	confirmed	1	1	1x in de faire passer en France (f. 72v L18); F-block right after 91=fait
94	France	nomenclator_plain	F-block	confirmed	1	1	1x in passer en France (f. 72v L18); F-block after 92=faire
4¯	icy	nomenclator_barred	I-block	probable	1	1	1x in que le Roy recoiue icy presentement (f. 72v L14); I-block immediately before 5¯=il
5¯	il	nomenclator_barred	I-block	confirmed	2	2	2x: il demande la mesme chose (f. 73r L15) and il[s] en ecriront (f. 73r L8; single code serving singular/plural or omitted s); I-block
11¯	les	nomenclator_barred	L-block	confirmed	3	3	3x: les Ecossois (f. 72r L3), les gens de Montrose (f. 72v L30), les deputez d'ici (f. 73r L14)
16¯	luy	nomenclator_barred	L-block	confirmed	1	1	1x in ce-luy duquel (f. 72v L26); L-block after 11¯=les
31¯	on	nomenclator_barred	O-block	confirmed	2	2	2x: on accorderoit (f. 72v L30), permissi-on (f. 73r L8)
34¯	Parlement	nomenclator_barred	P-block	confirmed	2	2	2x: auprés du Parlement (f. 72r L7), depuis que le Parlement (f. 72v L3)
35¯	par	nomenclator_barred	P-block	confirmed	5	5	5x: par Londres, par-te, par-ti, par-ler, par toute l'Ecosse
36¯	peu	nomenclator_barred	P-block	confirmed	2	2	2x: quelque peu de satisfaction (f. 72v L13), quelque peu quil en espere (f. 72v L14)
39¯	pas	nomenclator_barred	P-block	confirmed	3	3	3x: ne parte pas (f. 72v L10), qu'il pas-se (f. 72v L11), faire pas-[se]-r (f. 72v L18)
40¯	pour	nomenclator_barred	P-block	confirmed	1	1	1x in les gens de Montrose pour les recreües (f. 73r L1); P-block right after 39¯=pas
48¯	quel	nomenclator_barred	Q-block	confirmed	1	1	1x in quel-que-s jours (f. 72v L23); Q-block right before 49¯=quil
49¯	quil	nomenclator_barred	Q-block	confirmed	1	1	1x in s'il est parti qu'il passe (f. 72v L11); Q-block right after 48¯=quel
57¯	sans	nomenclator_barred	S-block	confirmed	1	1	1x in a Londres sans s'y arrester (f. 72v L12); S-block before 70¯=son
70¯	son	nomenclator_barred	S-block	confirmed	2	2	2x: Hu-d-son (f. 72v L5), son fils (f. 72v L18); S-block
72¯	tout	nomenclator_barred	T-block	confirmed	1	1	1x in par tout-e l'Ecosse (f. 73r L4); T-block after 70¯=son
93¯	Vostre	nomenclator_barred	V-block	probable	0	1	1x in obligations a Vostre Eminence (f. 72v L17; written [3]93¯ with blotted false-start 3); V-block paired with 81=Eminence
97¯	be	syllable_barred	b-row (96-99)	confirmed	1	1	1x in Be-l-li-e-u-re (f. 72v L9; clear text Bellieure on f. 72r L1); +2 step to 99¯=bo
99¯	bo	syllable_barred	b-row (96-99)	confirmed	1	1	1x in E-di-m-bo-[u]-r-g (f. 73r L9); +2 step from 97¯=be
11¨	ca	syllable_dotted	c-row (11-15)	confirmed	1	1	1x in de de-ca (f. 72r L7); c-row pos 1
12¨	ce	syllable_dotted	c-row (11-15)	confirmed	3	3	3x: ce-luy (f. 72v L26), ce committé (f. 73r L6), ce qui luy pourra (f. 73r L16); c-row pos 2
13¨	ci	syllable_dotted	c-row (11-15)	confirmed	3	2	3x raw (2x clean: committé ci f. 73r L7, di-ci f. 73r L14 + 1x digit slip for 14¨=co in accorderoit f. 72v L30); c-row pos 3
14¨	co	syllable_dotted	c-row (11-15)	confirmed	3	4	3x raw (comite f. 73r L5, committé f. 73r L7, accorder f. 73r L7; +1x repaired in accorderoit f. 72v L30); c-row pos 4
17¨	de	syllable_dotted	d-row (16-20)	confirmed	18	18	18x: de, deça, guide, accorderoit, president, accorder, Edimbourg (e-de-i-m-); d-row pos 2
18¨	di	syllable_dotted	d-row (16-20)	confirmed	2	3	2x raw (Lo-di-an f. 72v L26, di-ci f. 73r L14; +1x repaired from bare 18 in vendredi f. 72v L29); d-row pos 3
19¨	do	syllable_dotted	d-row (16-20)	confirmed	2	2	2x: do-i-t (f. 72r L5), do-n-[ne]-ro-i-t (f. 73r L3); d-row pos 4
20¨	du	syllable_dotted	d-row (16-20)	confirmed	3	4	3x raw (du Parlement f. 72r L7, atten-du f. 72v L23, du comite f. 73r L5; +1x repaired from bare 20 on f. 73r L15); d-row pos 5
22¨	fe	syllable_dotted	f-row (21-25)	confirmed	1	1	1x in fe-m-me (f. 72v L17); f-row pos 2
23¨	fi	syllable_dotted	f-row (21-25)	confirmed	1	1	1x in fi-l-s (f. 72v L18); f-row pos 3
25¨	fu	syllable_dotted	f-row (21-25)	confirmed	1	1	1x in re-fu-se (f. 73r L17); f-row pos 5
27¨	ge	syllable_dotted	g-row (26-30)	confirmed	2	2	2x: ge-n-s (f. 72v L30), ge-[en]-s (f. 73r L4); g-row pos 2
30¨	gu	syllable_dotted	g-row (26-30)	confirmed	1	1	1x in gu-i-de (f. 72v L5); g-row pos 5; distinct from bare 30=le Roy
36¨	hu	syllable_dotted	h-row (32-36)	confirmed	1	1	1x in Hu-d-son (f. 72v L5); h-row pos 5
38¨	je	syllable_dotted	j-row (37-41)	confirmed	1	1	1x in je l'ay fait arrester (f. 73r L13); j-row pos 2
40¨	jo	syllable_dotted	j-row (37-41)	confirmed	1	1	1x in jo-u-r-s (f. 72v L23); j-row pos 4
42¨	la	syllable_dotted	l-row (42-46)	confirmed	3	3	3x: p-la-i-n-d-re (f. 72v L27), la permission (f. 73r L7), je la-y (f. 73r L13); l-row pos 1
43¨	le	syllable_dotted	l-row (42-46)	confirmed	7	7	7x: le Parlement, le pauure, le dit, le Comte, par-le-r, le-ve-r, le Chevalier; l-row pos 2
44¨	li	syllable_dotted	l-row (42-46)	confirmed	1	1	1x in Bel-li-e-u-re (f. 72v L10); l-row pos 3
45¨	lo	syllable_dotted	l-row (42-46)	confirmed	3	3	3x: Lo-n-d-re-s x2 (f. 72v L2, L12), Lo-di-a-n (f. 72v L25); l-row pos 4
47¨	ma	syllable_dotted	m-row (47-51)	confirmed	1	1	1x in ma-l (f. 72v L4); m-row pos 1
48¨	me	syllable_dotted	m-row (47-51)	confirmed	4	4	4x: presente-me-n-t (f. 72r L6), fem-me (f. 72v L17), ne me l'a (f. 72v L25), de me plaindre (f. 72v L26); m-row pos 2
49¨	mi	syllable_dotted	m-row (47-51)	confirmed	3	3	3x: co-m-mi-te (f. 73r L5), co-m-mi-t-te (f. 73r L7), per-mi-s-si-on (f. 73r L8); m-row pos 3
50¨	mo	syllable_dotted	m-row (47-51)	confirmed	3	3	3x: Mo-n-t-ro-se (f. 73r L1), Mo-ra-y x2 (f. 73r L9, L15); m-row pos 4
53¨	ne	syllable_dotted	n-row (52-56)	confirmed	3	4	3x raw (ne soient f. 72r L7, ne parte f. 72v L10, u-ne f. 73r L3; +1x repaired from 57¨ in donneroit f. 73r L3); n-row pos 2
54¨	ni	syllable_dotted	n-row (52-56)	confirmed	1	1	1x in ve-ni-r (f. 72r L5); n-row pos 3
57¨	pa	syllable_dotted	p-row (57-61)	confirmed	3	2	3x raw (2x clean: pa-s-se-r f. 72v L2, pa-u-u-re f. 72v L4 + 1x digit slip for 53¨=ne in donneroit f. 73r L3); p-row pos 1
58¨	pe	syllable_dotted	p-row (57-61)	confirmed	1	1	1x in pe-r-mi-s-si-on (f. 73r L7); p-row pos 2
63¨	que	syllable_dotted	qu-row (62-66)	confirmed	2	2	2x: auant que (f. 72r L7), quel-que-s (f. 72v L23); qu-row pos 2
64¨	qui	syllable_dotted	qu-row (62-66)	confirmed	1	1	1x in qui-l doit (f. 72r L5); qu-row pos 3
65¨	quo	syllable_dotted	qu-row (62-66)	confirmed	1	1	1x in quo-n (f. 73r L3); qu-row pos 4
67¨	ra	syllable_dotted	r-row (67-71)	confirmed	3	3	3x: cont-ra-i-re (f. 72r L3), Mo-ra-y x2 (f. 73r L9, L15); r-row pos 1
68¨	re	syllable_dotted	r-row (67-71)	confirmed	10	11	10x raw (+1x repaired from bare 68 in estre f. 73r L16): contraire, Londres x2, pauure, Bellieure, plaindre, vendredi, president, arrester, refuse; r-row pos 2
69¨	ri	syllable_dotted	r-row (67-71)	confirmed	2	2	2x: ec-ri-ront (f. 73r L8), ec-ri-t (f. 73r L14); r-row pos 3
70¨	ro	syllable_dotted	r-row (67-71)	confirmed	6	6	6x: accorderoit, Montrose, donneroit, offroit, ecriront, auront; r-row pos 4
72¨	sa	syllable_dotted	s-row (72-76)	confirmed	2	2	2x: sa-u-ve-r (f. 72v L4), sa femme (f. 72v L17); s-row pos 1
73¨	se	syllable_dotted	s-row (72-76)	confirmed	4	5	4x raw (+1x repaired from bare 73 in passer f. 72v L18): passer, passe, Montrose, refuse; s-row pos 2
74¨	si	syllable_dotted	s-row (72-76)	confirmed	3	3	3x: si-eur (f. 72v L9), pre-si-dent (f. 73r L5), permis-si-on (f. 73r L8); s-row pos 3
90¨	te	syllable_dotted	t-row (89-93)	confirmed	6	6	6x: par-te, at-te-ndu, evi-te, comi-te, commit-te, arres-te-r; t-row pos 2
91¨	ti	syllable_dotted	t-row (89-93)	confirmed	1	1	1x in par-ti (f. 72v L11); t-row pos 3
95¨	ve	syllable_dotted	v-row (94-98)	confirmed	4	4	4x: ve-nir (f. 72r L5), sau-ve-r (f. 72v L4), ve-ndredi (f. 72v L29), le-ve-r (f. 73r L3); v-row pos 2
96¨	vi	syllable_dotted	v-row (94-98)	confirmed	1	1	1x in e-vi-te (f. 72v L27); v-row pos 3
```

### `tokens.tsv` (All 308 bare-ink cipher tokens across ff. 72r-73r)

```tsv
token_id	folio	line	line_pos	raw_ink	raw_decode	repaired_symbol	editorial_decode	confidence	slip_type	slip_note
1	72r	3	1	30	le Roy	30	le Roy	confirmed		
2	72r	3	2	89	et	89	et	confirmed		
3	72r	3	3	11¯	les	11¯	les	confirmed		
4	72r	3	4	83	Ecossois	83	Ecossois	confirmed		
5	72r	3	5	17¨	de	17¨	de	confirmed		
6	72r	3	6	69	con	69	con	confirmed		
7	72r	3	7	9	t	9	t	confirmed		
8	72r	3	8	67¨	ra	67¨	ra	confirmed		
9	72r	3	9	19	i	19	i	confirmed		
10	72r	3	10	68¨	re	68¨	re	confirmed		
11	72r	5	1	64¨	qui	64¨	qui	confirmed		
12	72r	5	2	20	l	20	l	confirmed		
13	72r	5	3	19¨	do	19¨	do	confirmed		
14	72r	5	4	19	i	19	i	confirmed		
15	72r	5	5	9	t	9	t	confirmed		
16	72r	5	6	95¨	ve	95¨	ve	confirmed		
17	72r	5	7	54¨	ni	54¨	ni	confirmed		
18	72r	5	8	22	r	22	r	confirmed		
19	72r	5	9	0	a	0	a	probable		
20	72r	6	1	48¨	me	48¨	me	confirmed		
21	72r	6	2	2	n	2	n	confirmed		
22	72r	6	3	9	t	9	t	confirmed		
23	72r	7	1	20¨	du	20¨	du	confirmed		
24	72r	7	2	34¯	Parlement	34¯	Parlement	confirmed		
25	72r	7	3	0/	[?]	0/	[?]	unassigned		
26	72r	7	4	53	auant	53	auant	probable		
27	72r	7	5	63¨	que	63¨	que	confirmed		
28	72r	7	6	17¨	de	17¨	de	confirmed		
29	72r	7	7	17¨	de	17¨	de	confirmed		
30	72r	7	8	11¨	ca	11¨	ca	confirmed		
31	72r	7	9	53¨	ne	53¨	ne	confirmed		
32	72v	2	1	17¨	de	17¨	de	confirmed		
33	72v	2	2	57¨	pa	57¨	pa	confirmed		
34	72v	2	3	10	s	10	s	confirmed		
35	72v	2	4	73¨	se	73¨	se	confirmed		
36	72v	2	5	22	r	22	r	confirmed		
37	72v	2	6	35¯	par	35¯	par	confirmed		
38	72v	2	7	45¨	lo	45¨	lo	confirmed		
39	72v	2	8	2	n	2	n	confirmed		
40	72v	2	9	14	d	14	d	confirmed		
41	72v	2	10	68¨	re	68¨	re	confirmed		
42	72v	2	11	10	s	10	s	confirmed		
43	72v	3	1	43¨	le	43¨	le	confirmed		
44	72v	3	2	34¯	Parlement	34¯	Parlement	confirmed		
45	72v	4	1	47¨	ma	47¨	ma	confirmed		
46	72v	4	2	20	l	20	l	confirmed		
47	72v	4	3	72¨	sa	72¨	sa	confirmed		
48	72v	4	4	8	u	8	u	confirmed		
49	72v	4	5	95¨	ve	95¨	ve	confirmed		
50	72v	4	6	22	r	22	r	confirmed		
51	72v	4	7	43¨	le	43¨	le	confirmed		
52	72v	4	8	57¨	pa	57¨	pa	confirmed		
53	72v	4	9	8	u	8	u	confirmed		
54	72v	5	1	q	u	q	u	confirmed		
55	72v	5	2	68¨	re	68¨	re	confirmed		
56	72v	5	3	36¨	hu	36¨	hu	confirmed		
57	72v	5	4	14	d	14	d	confirmed		
58	72v	5	5	70¯	son	70¯	son	confirmed		
59	72v	5	6	11	a	11	a	confirmed		
60	72v	5	7	30¨	gu	30¨	gu	confirmed		
61	72v	5	8	19	i	19	i	confirmed		
62	72v	5	9	17¨	de	17¨	de	confirmed		
63	72v	5	10	30	le Roy	30	le Roy	confirmed		
64	72v	5	11	76	dans	76	dans	confirmed		
65	72v	9	1	43¨	le	43¨	le	confirmed		
66	72v	9	2	78	dit	78	dit	confirmed		
67	72v	9	3	74¨	si	74¨	si	confirmed		
68	72v	9	4	15	e	15	e	confirmed		
69	72v	9	5	8	u	8	u	confirmed		
70	72v	9	6	22	r	22	r	confirmed		
71	72v	9	7	17¨	de	17¨	de	confirmed		
72	72v	9	8	97¯	be	97¯	be	confirmed		
73	72v	10	1	20	l	20	l	confirmed		
74	72v	10	2	44¨	li	44¨	li	confirmed		
75	72v	10	3	15	e	15	e	confirmed		
76	72v	10	4	8	u	8	u	confirmed		
77	72v	10	5	68¨	re	68¨	re	confirmed		
78	72v	10	6	53¨	ne	53¨	ne	confirmed		
79	72v	10	7	35¯	par	35¯	par	confirmed		
80	72v	10	8	90¨	te	90¨	te	confirmed		
81	72v	10	9	39¯	pas	39¯	pas	confirmed		
82	72v	11	1	35¯	par	35¯	par	confirmed		
83	72v	11	2	91¨	ti	91¨	ti	confirmed		
84	72v	11	3	49¯	quil	49¯	quil	confirmed		
85	72v	11	4	39¯	pas	39¯	pas	confirmed		
86	72v	11	5	73¨	se	73¨	se	confirmed		
87	72v	12	1	11	a	11	a	confirmed		
88	72v	12	2	45¨	lo	45¨	lo	confirmed		
89	72v	12	3	2	n	2	n	confirmed		
90	72v	12	4	14	d	14	d	confirmed		
91	72v	12	5	68¨	re	68¨	re	confirmed		
92	72v	12	6	10	s	10	s	confirmed		
93	72v	12	7	57¯	sans	57¯	sans	confirmed		
94	72v	12	8	10	s	10	s	confirmed		
95	72v	12	9	6	y	6	y	confirmed		
96	72v	13	1	36¯	peu	36¯	peu	confirmed		
97	72v	13	2	17¨	de	17¨	de	confirmed		
98	72v	13	3	30	le Roy	30	le Roy	confirmed		
99	72v	14	1	4¯	icy	4¯	icy	probable		
100	72v	14	2	36¯	peu	36¯	peu	confirmed		
101	72v	17	1	11	a	11	a	confirmed		
102	72v	17	2	[3]93¯	[?]	93¯	Vostre	probable	false_start_blot	Heavily inked/cancelled false-start digit 3 immediately before 93¯ with no separating dot (Vostre in a Vostre Eminence)
103	72v	17	3	81	Eminence	81	Eminence	probable		
104	72v	17	4	11	a	11	a	confirmed		
105	72v	17	5	24	la Reyne	24	la Reyne	probable		
106	72v	17	6	72¨	sa	72¨	sa	confirmed		
107	72v	17	7	22¨	fe	22¨	fe	confirmed		
108	72v	17	8	1	m	1	m	confirmed		
109	72v	17	9	48¨	me	48¨	me	confirmed		
110	72v	17	10	17¨	de	17¨	de	confirmed		
111	72v	18	1	92	faire	92	faire	confirmed		
112	72v	18	2	39¯	pas	39¯	pas	confirmed		
113	72v	18	3	73	[?]	73¨	se	confirmed	omitted_diaeresis	Bare 73 with no dots above; clerk omitted diaeresis of 73¨ (se) in pas-se-r
114	72v	18	4	22	r	22	r	confirmed		
115	72v	18	5	88	en	88	en	confirmed		
116	72v	18	6	94	France	94	France	confirmed		
117	72v	18	7	32	le Prince	32	le Prince	probable		
118	72v	18	8	70¯	son	70¯	son	confirmed		
119	72v	18	9	23¨	fi	23¨	fi	confirmed		
120	72v	18	10	20	l	20	l	confirmed		
121	72v	18	11	10	s	10	s	confirmed		
122	72v	23	1	11	a	11	a	confirmed		
123	72v	23	2	9	t	9	t	confirmed		
124	72v	23	3	90¨	te	90¨	te	confirmed		
125	72v	23	4	2	n	2	n	confirmed		
126	72v	23	5	20¨	du	20¨	du	confirmed		
127	72v	23	6	48¯	quel	48¯	quel	confirmed		
128	72v	23	7	63¨	que	63¨	que	confirmed		
129	72v	23	8	10	s	10	s	confirmed		
130	72v	23	9	40¨	jo	40¨	jo	confirmed		
131	72v	23	10	q	u	q	u	confirmed		
132	72v	23	11	22	r	22	r	confirmed		
133	72v	23	12	10	s	10	s	confirmed		
134	72v	24	1	30	le Roy	30	le Roy	confirmed		
135	72v	25	1	48¨	me	48¨	me	confirmed		
136	72v	25	2	43¨	le	43¨	le	confirmed		
137	72v	25	3	71	Comte	71	Comte	confirmed		
138	72v	25	4	17¨	de	17¨	de	confirmed		
139	72v	25	5	45¨	lo	45¨	lo	confirmed		
140	72v	26	1	18¨	di	18¨	di	confirmed		
141	72v	26	2	11	a	11	a	confirmed		
142	72v	26	3	2	n	2	n	confirmed		
143	72v	26	4	12¨	ce	12¨	ce	confirmed		
144	72v	26	5	16¯	luy	16¯	luy	confirmed		
145	72v	26	6	17¨	de	17¨	de	confirmed		
146	72v	26	7	48¨	me	48¨	me	confirmed		
147	72v	26	8	4	p	4	p	confirmed		
148	72v	27	1	42¨	la	42¨	la	confirmed		
149	72v	27	2	19	i	19	i	confirmed		
150	72v	27	3	2	n	2	n	confirmed		
151	72v	27	4	14	d	14	d	confirmed		
152	72v	27	5	68¨	re	68¨	re	confirmed		
153	72v	27	6	11	a	11	a	confirmed		
154	72v	27	7	15	e	15	e	confirmed		
155	72v	27	8	96¨	vi	96¨	vi	confirmed		
156	72v	27	9	90¨	te	90¨	te	confirmed		
157	72v	27	10	17¨	de	17¨	de	confirmed		
158	72v	27	11	35¯	par	35¯	par	confirmed		
159	72v	27	12	43¨	le	43¨	le	confirmed		
160	72v	27	13	22	r	22	r	confirmed		
161	72v	29	1	95¨	ve	95¨	ve	confirmed		
162	72v	29	2	2	n	2	n	confirmed		
163	72v	29	3	14	d	14	d	confirmed		
164	72v	29	4	68¨	re	68¨	re	confirmed		
165	72v	29	5	18	[?]	18¨	di	confirmed	omitted_diaeresis	Bare 18 with no dots above; clerk omitted diaeresis of 18¨ (di) in ven-d-re-di
166	72v	30	1	31¯	on	31¯	on	confirmed		
167	72v	30	2	11	a	11	a	confirmed		
168	72v	30	3	13	c	13	c	confirmed		
169	72v	30	4	13¨	ci	14¨	co	confirmed	digit_slip	Crisp 13¨ (ci) written for 14¨ (co) in ac-co-r-de-ro-i-t (cf. correct 14¨ in accorder on f. 73r L7)
170	72v	30	5	22	r	22	r	confirmed		
171	72v	30	6	17¨	de	17¨	de	confirmed		
172	72v	30	7	70¨	ro	70¨	ro	confirmed		
173	72v	30	8	19	i	19	i	confirmed		
174	72v	30	9	9	t	9	t	confirmed		
175	72v	30	10	11¯	les	11¯	les	confirmed		
176	72v	30	11	27¨	ge	27¨	ge	confirmed		
177	72v	30	12	2	n	2	n	confirmed		
178	73r	1	1	10	s	10	s	confirmed		
179	73r	1	2	17¨	de	17¨	de	confirmed		
180	73r	1	3	50¨	mo	50¨	mo	confirmed		
181	73r	1	4	2	n	2	n	confirmed		
182	73r	1	5	9	t	9	t	confirmed		
183	73r	1	6	70¨	ro	70¨	ro	confirmed		
184	73r	1	7	73¨	se	73¨	se	confirmed		
185	73r	1	8	40¯	pour	40¯	pour	confirmed		
186	73r	3	1	65¨	quo	65¨	quo	confirmed		
187	73r	3	2	2	n	2	n	confirmed		
188	73r	3	3	19¨	do	19¨	do	confirmed		
189	73r	3	4	2	n	2	n	confirmed		
190	73r	3	5	57¨	pa	53¨	ne	confirmed	digit_slip	Crisp 57¨ (pa) written for 53¨ (ne) in do-n-ne-ro-i-t (cf. correct 53¨ in u-ne five tokens later on same line)
191	73r	3	6	70¨	ro	70¨	ro	confirmed		
192	73r	3	7	19	i	19	i	confirmed		
193	73r	3	8	9	t	9	t	confirmed		
194	73r	3	9	8	u	8	u	confirmed		
195	73r	3	10	53¨	ne	53¨	ne	confirmed		
196	73r	3	11	17¨	de	17¨	de	confirmed		
197	73r	3	12	43¨	le	43¨	le	confirmed		
198	73r	3	13	95¨	ve	95¨	ve	confirmed		
199	73r	4	1	22	r	22	r	confirmed		
200	73r	4	2	17¨	de	17¨	de	confirmed		
201	73r	4	3	10	s	10	s	confirmed		
202	73r	4	4	27¨	ge	27¨	ge	confirmed		
203	73r	4	5	uy	en	uy	en	probable		
204	73r	4	6	10	s	10	s	confirmed		
205	73r	4	7	35¯	par	35¯	par	confirmed		
206	73r	4	8	72¯	tout	72¯	tout	confirmed		
207	73r	4	9	15	e	15	e	confirmed		
208	73r	4	10	20	l	20	l	confirmed		
209	73r	4	11	82	Ecosse	82	Ecosse	confirmed		
210	73r	5	1	4	p	4	p	confirmed		
211	73r	5	2	68¨	re	68¨	re	confirmed		
212	73r	5	3	74¨	si	74¨	si	confirmed		
213	73r	5	4	17¨	de	17¨	de	confirmed		
214	73r	5	5	2	n	2	n	confirmed		
215	73r	5	6	9	t	9	t	confirmed		
216	73r	5	7	20¨	du	20¨	du	confirmed		
217	73r	5	8	14¨	co	14¨	co	confirmed		
218	73r	5	9	1	m	1	m	confirmed		
219	73r	5	10	49¨	mi	49¨	mi	confirmed		
220	73r	5	11	90¨	te	90¨	te	confirmed		
221	73r	5	12	3	o	3	o	confirmed		
222	73r	5	13	16	f	16	f	confirmed		
223	73r	5	14	d	f	d	f	probable		
224	73r	5	15	70¨	ro	70¨	ro	confirmed		
225	73r	5	16	19	i	19	i	confirmed		
226	73r	5	17	9	t	9	t	confirmed		
227	73r	6	1	12¨	ce	12¨	ce	confirmed		
228	73r	7	1	14¨	co	14¨	co	confirmed		
229	73r	7	2	1	m	1	m	confirmed		
230	73r	7	3	49¨	mi	49¨	mi	confirmed		
231	73r	7	4	9	t	9	t	confirmed		
232	73r	7	5	90¨	te	90¨	te	confirmed		
233	73r	7	6	13¨	ci	13¨	ci	confirmed		
234	73r	7	7	11	a	11	a	confirmed		
235	73r	7	8	13	c	13	c	confirmed		
236	73r	7	9	14¨	co	14¨	co	confirmed		
237	73r	7	10	22	r	22	r	confirmed		
238	73r	7	11	17¨	de	17¨	de	confirmed		
239	73r	7	12	22	r	22	r	confirmed		
240	73r	7	13	42¨	la	42¨	la	confirmed		
241	73r	7	14	58¨	pe	58¨	pe	confirmed		
242	73r	7	15	22	r	22	r	confirmed		
243	73r	8	1	49¨	mi	49¨	mi	confirmed		
244	73r	8	2	10	s	10	s	confirmed		
245	73r	8	3	74¨	si	74¨	si	confirmed		
246	73r	8	4	31¯	on	31¯	on	confirmed		
247	73r	8	5	5¯	il	5¯	il	confirmed		
248	73r	8	6	uy	en	uy	en	probable		
249	73r	8	7	15	e	15	e	confirmed		
250	73r	8	8	13	c	13	c	confirmed		
251	73r	8	9	69¨	ri	69¨	ri	confirmed		
252	73r	8	10	70¨	ro	70¨	ro	confirmed		
253	73r	8	11	2	n	2	n	confirmed		
254	73r	8	12	9	t	9	t	confirmed		
255	73r	8	13	11	a	11	a	confirmed		
256	73r	9	1	11	a	11	a	confirmed		
257	73r	9	2	15	e	15	e	confirmed		
258	73r	9	3	17¨	de	17¨	de	confirmed		
259	73r	9	4	19	i	19	i	confirmed		
260	73r	9	5	1	m	1	m	confirmed		
261	73r	9	6	99¯	bo	99¯	bo	confirmed		
262	73r	9	7	9	t	q	u	confirmed	perseveration_slip	Curved-tail 9 (t) written immediately after 99¯ for straight-stemmed q/8 (u) in E-di-m-bo-u-r-g
263	73r	9	8	22	r	22	r	confirmed		
264	73r	9	9	17	g	17	g	confirmed		
265	73r	9	10	43¨	le	43¨	le	confirmed		
266	73r	9	11	72	Chevalier	72	Chevalier	probable		
267	73r	9	12	50¨	mo	50¨	mo	confirmed		
268	73r	9	13	67¨	ra	67¨	ra	confirmed		
269	73r	9	14	6	y	6	y	confirmed		
270	73r	9	15	11	a	11	a	confirmed		
271	73r	13	1	38¨	je	38¨	je	confirmed		
272	73r	13	2	42¨	la	42¨	la	confirmed		
273	73r	13	3	6	y	6	y	confirmed		
274	73r	13	4	91	fait	91	fait	confirmed		
275	73r	13	5	11	a	11	a	confirmed		
276	73r	13	6	22	r	22	r	confirmed		
277	73r	13	7	68¨	re	68¨	re	confirmed		
278	73r	13	8	10	s	10	s	confirmed		
279	73r	13	9	90¨	te	90¨	te	confirmed		
280	73r	13	10	22	r	22	r	confirmed		
281	73r	14	1	11¯	les	11¯	les	confirmed		
282	73r	14	2	77	deputez	77	deputez	probable		
283	73r	14	3	18¨	di	18¨	di	confirmed		
284	73r	14	4	13¨	ci	13¨	ci	confirmed		
285	73r	14	5	55	au	55	au	confirmed		
286	73r	14	6	70¨	ro	70¨	ro	confirmed		
287	73r	14	7	2	n	2	n	confirmed		
288	73r	14	8	9	t	9	t	confirmed		
289	73r	14	9	15	e	15	e	confirmed		
290	73r	14	10	13	c	13	c	confirmed		
291	73r	14	11	69¨	ri	69¨	ri	confirmed		
292	73r	14	12	9	t	9	t	confirmed		
293	73r	14	13	88	en	88	en	confirmed		
294	73r	15	1	20	l	20¨	du	confirmed	omitted_diaeresis	Bare 20 with no dots above; clerk omitted diaeresis of 20¨ (du) in en faueur du dit Chevalier Moray
295	73r	15	2	78	dit	78	dit	confirmed		
296	73r	15	3	72	Chevalier	72	Chevalier	probable		
297	73r	15	4	50¨	mo	50¨	mo	confirmed		
298	73r	15	5	67¨	ra	67¨	ra	confirmed		
299	73r	15	6	6	y	6	y	confirmed		
300	73r	15	7	5¯	il	5¯	il	confirmed		
301	73r	16	1	12¨	ce	12¨	ce	confirmed		
302	73r	16	2	15	e	15	e	confirmed		
303	73r	16	3	10	s	10	s	confirmed		
304	73r	16	4	9	t	9	t	confirmed		
305	73r	16	5	68	[?]	68¨	re	confirmed	omitted_diaeresis	Bare 68 with no dots above; clerk omitted diaeresis of 68¨ (re) in e-s-t-re (cf. crisp 68¨ on next line)
306	73r	17	1	68¨	re	68¨	re	confirmed		
307	73r	17	2	25¨	fu	25¨	fu	confirmed		
308	73r	17	3	73¨	se	73¨	se	confirmed		
```

</details>
