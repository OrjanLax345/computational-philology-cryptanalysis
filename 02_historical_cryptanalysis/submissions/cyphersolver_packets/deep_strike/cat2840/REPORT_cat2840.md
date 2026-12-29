# Technical Report — Catalogue #2840 (`BnF fr. 15568, ff. 151r–152v`, June 1584)

## 1. Archival Identification & Prior-Work Audit

- **Target:** Catalogue `#2840` (`cls: A`, `open`), Bibliothèque nationale de France, Département des Manuscrits, **Français 15568, ff. 151r–152v** (`ark:/12148/btv1b9063927n`, IIIF views `f159`–`f161`).
- **Prior work:** Satoshi Tomokiyo (*Cryptiana*, `henryiii.htm#Matignon1`) reconstructed `Matignon's Cipher-1` from `BnF fr. 15567 ff. 24, 54` and noted `fr. 15568 f. 151` uses the same cipher, publishing neither transcription nor reading. No printed edition, DECODE solution, or repository target exists for `fr. 15568 ff. 151r–152v`.
- **Catalogue corrections:**
  1. **Extent:** 3 cipher faces (`f. 151r`: 33 lines; `f. 151v`: 30 lines; `f. 152r`: 7 lines = **70 lines**, **2,934 bare-ink positions**), 100% cipher — not "two pages with plain opening lines" (the clear text on the left half of view `f159` is `f. 150v`, closing verbatim *De Rome le 27e juin 1584* and signed *De Viuonne* [BnF catalogue *Vyvonne*]).
  2. **Sender & recipient:** **Marshal Jacques II de Goyon de Matignon** writing to the **French Royal Court (Henry III / Villeroy)**; Pomponne de Bellièvre is mentioned in the third person (`f. 151r` L17, `f. 151v` L2).
  3. **Date:** Endorsed on `f. 152v` **`Mre / Mr le maral de / Matignon Re / en Juing 1584`**, internally anchored to the final illness of François, Duke of Anjou (died 10 June 1584).

## 2. Paleography & Key Hygiene

- Every line was transcribed from native-resolution BnF IIIF face crops split into overlapping left/right 4×–6× zooms, with dedicated side-by-side 6× visual comparison montages verifying:
  - **`6` (`m`) vs. `6b` (`p`) vs. `xk` (`x`)**: directly contrasted on the same lines (`empeschement` `f. 152r` L7, `employeroient` `f. 151r` L14, `deux`/`prince` `f. 151v` L8, `six`/`plus` `f. 151v` L28).
  - **`Y` (`f`) in 5 `f`-for-`b` clerk slips**: side-by-side 6× crops of `fesoin` (`f. 151r` L1, glossed `fesoi` by the 1584 decipherer), `defuroiet` (`f. 151r` L27), `fien` (`f. 151r` L32), `fatailles` (`f. 151v` L1), and `foucault` (`f. 152r` L1) vs. normal `f` (`faict`, `faudra`, `feict`, `faire`) show identical open-cup `Y` strokes.
  - **Anomalous bare-ink oval (`f. 151v` L9, pos 32)**: bare ink is a small plain closed oval `o` lacking `sat`'s ascender and 3-tail; recorded strictly as `o_slip` (`[?]`) in `key.tsv` (`raw_count=1`, `repaired_count=0`, repaired to `pl`=`h` for *cheual*) with zero projection onto `sat`.
  - **Physical ink blot (`f. 151v` L13, pos 28)**: kept strictly as `[BLOT]` in `tokens.tsv` and excluded from `key.tsv` and from exact unmodified word counts.
- **Active key table (`key.tsv`):** **`69` active entries = `58` attested `>= 2×` + `11` singletons (`1×`), `0` zero-occurrence entries.**
  - Singletons (`11`): `Z` (`i`), `I` (`m`), `xl` (`x`), `QUI3` (`qui`), `VOUS` (`uous`, independently confirmed `2×` on `#2838`), `NOUS` (`nous`, independently confirmed `1×` on `#2838`), `hh_null` (`[NULL]`, confirmed on `f. 54r`), `M` (`[NULL]`, confirmed on `f. 54r`), `Ao` (`[NULL]`, confirmed on `f. 54r`), `q_null` (`[NULL]`, confirmed on `f. 54r`), `o_slip` (`[?]`, anomalous bare-ink oval on `f. 151v` L9 pos 32, `repaired_count=0`).
- **Provenance split (`69` active):**
  - `tomokiyo_confirmed`: `47`
  - `newly_resolved_cat2840`: `7` (`6`, `xk`, `xl`, `par2`, `NAV`, `QUI2`, `QUI3`)
  - `newly_resolved_f24r_confirmed_cat2840`: `5` (`g3`, `QUI`, `MR`, `VOUS`, `NOUS`)
  - `confirmed_null_f54r`: `4` (`hh_null`, `M`, `Ao`, `q_null`)
  - `tomokiyo_refined_ll`: `2` (`rho`, `lp`)
  - `tomokiyo_refined_ss`: `1` (`sh`)
  - `tomokiyo_reclassified`: `2` (`A`=`e`, `w3`=`par`)
  - `anomalous_clerk_slip_cat2840`: `1` (`o_slip`=`[?]`)

## 3. Programmatic Summary Counts

- **Lines:** `70` (`151r`: `33`, `151v`: `30`, `152r`: `7`)
- **Total bare-ink positions:** `2,934` (`2,933` legible bare-ink tokens incl. `4` nulls + `1` physical ink blot `[BLOT]`)
- **Active key entries:** `69` (`58 >= 2×` + `11` singletons; `0` zero-occurrence)
- **Provenance breakdown:** `{'anomalous_clerk_slip_cat2840': 1, 'confirmed_null_f54r': 4, 'newly_resolved_cat2840': 7, 'newly_resolved_f24r_confirmed_cat2840': 5, 'tomokiyo_confirmed': 47, 'tomokiyo_reclassified': 2, 'tomokiyo_refined_ll': 2, 'tomokiyo_refined_ss': 1}`
- **Raw unedited word count:** **`739 / 775` (`95.4%`)** strict unmodified received whole words (`3,257` raw non-space characters; `0` unresolved words)
- **Non-exact word breakdown (`36` words):** `{'abbreviation': 1, 'article_overlap': 9, 'clerk_slip': 24, 'ink_blot': 1, 'nomenclator_spell': 1}`

## 4. Raw Unedited Output, Cleaned French & English Translation

### Raw Unedited Segmented Output (Zero Repairs)

```text
uqui il est de fesoin a quil plaise au le roy de considerer que les lonlueurs et remises que lon faict a la ruyne du casse et autres uolleurs qui tiennent le chasteau de comiac en quercy qui apartient a Mr de saint suplice et autres lieulx et forts de rouergue ne tendent que a mal et a leur laisser prendre pied en ceste prouince de sorte que ie say de certain que si lon continue a les prendre en payement et que le roy ne se resolue di aueoir promptement il ny aura senechaucee ou ilz ne surpreignent des places car ilz ne taschent que a nous metre ceste prouince aussi mal ou pis quele oiet toute en praguerie et se sentent tant suportez que enfin ilz ozeront entreprendre toutes choses ie recongnoy que la pluspart des gens sont tres mariz dont aucuns mont parle et dict que silz uoyoient quil pleust a sa maieste y faire metre la main a bon essient ilz si employeroient ensemble a les ruyner et quil fault ne craindre que asey uolleurs la ilz ueullent reprendre les armes et rentrer a la guerre lors que Mr de bellieure et moy parlions au le roy de nauarre sur le faict du cale le pin print la parolle et dist que cestoict peu de chose de ce barbre qui ne pouoict ruyner que quatre ou cinq paisans quil ny failloict auoir tant desguart au pris du generall de ce royaume et sur ce le roy de nauarre me dist quil me prioit quencores que ieusse plus particulier et expres comandement du le roy ie nentreprince rien contre le cale ou aultrement ie mataquerois a luy ie luy feis respponce que ie seroys tres mary quil eust ceste opinion mais que ie ne debuoys seruice que au le roy seul et que quand le ciel et la terre se defuroiet renuerser sur mes espaulles ie ne faillirois iamais dentreprendre et executer les comandemens de sa maieste ne olant faillir a uous dire que iay recongneu aussi que ilz nulle uoulonte de rendre les uilles de seurete ains au contraire ilz ont resolu de les fien guader tant quilz pouront et a ce que a dict le pon a quelquis ungs il faudra donner quatre fatailles auant la rediction dicelles sur linstance que Mr de bellieure feict au le roy de nauarre a les meurtres et brulementz qui ont este faictz par la guanison de puymirol dont le le roy uouloiet que iustice feust faicte laquele luy mesmes deuoict desirer estant ung tres mauais acte et quil ne deuoict demeurer impuny il saltera fort et dist que si lon en faisoit prendre ou mourir ung il auroict reuenche de deux ce prince a tousiours a ceste heure a la bouche quil montera a c[?]eual si lon entreprent chose qui luy desplaise toutesfoys ie ne luy en uoy grand moyen et masseure ores quil le puist caire a le suport de telz uolleurs il seroict mal suyuy depuys la maladye de Mr le roy de nauarre parle plus [BLOT]ault que de coustume ces chose a quoy il me semble que le roy doibt bien prendre garde et quele auctorite il plaira a sa maieste luy laisser prendre estant ce prince tant poulce au mal par ceulx qui sont pres de luy et mesmes par ce miserable pin qui le possede du tout que sil nest desuelope et hors des mains de telles gens il ne fault pas esperer quil face bien ny rien de bon a le seruice du le roy et repos de sest estat le sieur de saint suplice ma mande les courses et exces dont usent ceulx qui se sont saisiz de sa maison de comiac en quercy ien feiz insance au le roy de nauarre qui masseura auoir escript a les faire cesser toutefoys de cella il na rien este faict car presentement ie uiens de receuoir lres de saint suplice par ou il me mande que au lien de trente quilz i estoient ilz sont a present plus de six uingtz dans sa maison le sieur de la rochefoucault est arriue pres du le roy de nauarre delibere de suire du tout son parti le roy de nauarre ma dict que le roy luy a parmis de bastir au foucault quil pretend sestre ouert dans ses terres iay parle a des habitans de bayonne que iay trouez en uollonte de soposer si ie uoy que ce soict a bon essient qui y ueuille faire trauailler ie ne faudray soubz main a les en faire soliciter me semblant que cest le plus doulx empeschement que lon y puisse metre
```

### Cleaned 16th-Century French Reading

[Ou qu']il est de besoin [et] qu'il plaise au Roy de considerer que les longueurs et remises que l'on faict a la ruyne du Casse et autres volleurs qui tiennent le chasteau de Comiac en Quercy, qui apartient a Monsieur de Saint-Suplice, et autres lieulx et forts de Rouergue, ne tendent que a mal et a leur laisser prendre pied en ceste province, de sorte que je say de certain que si l'on continue a les prendre en payement et que le Roy ne se resolve d'y avoir [? pourvoir] promptement, il n'y aura senechaucee ou ilz ne surpreignent des places, car ilz ne taschent que a nous metre ceste province aussi mal ou pis qu'elle [s]oiet toute en praguerie, et se sentent tant suportez que enfin ilz ozeront entreprendre toutes choses. Je recongnoy que la pluspart des gens sont tres mariz, dont aucuns m'ont parle et dict que s'ilz voyoient qu'il pleust a Sa Majeste y faire metre la main a bon essient, ilz s'i employeroient ensemble a les ruyner, et qu'il fault ne craindre que a ces volleurs la ilz veullent reprendre les armes et rentrer a la guerre.

Lors que Monsieur de Bellieure et moy parlions au Roy de Navarre sur le faict du Cale, le Pin print la parolle et dist que c'estoict peu de chose de ce Barbre, qui ne pouvoict ruyner que quatre ou cinq paisans, qu'il n'y failloict avoir tant d'esguart au pris du generall de ce royaume. Et sur ce le Roy de Navarre me dist qu'il me prioit qu'encores que j'eusse plus particulier et expres comandement du Roy, je n'entreprince rien contre le Cale, ou aultrement je m'ataquerois a luy. Je luy feis responce que je seroys tres mary qu'il eust ceste opinion, mais que je ne debvoys service que au Roy seul, et que quand le ciel et la terre se debvroient renverser sur mes espaulles, je ne faillirois jamais d'entreprendre et executer les comandemens de Sa Majeste; ne voulant faillir a vous dire que j'ay recongneu aussi qu'ilz [n'ont] nulle voulonte de rendre les villes de seurete, ains au contraire ilz ont resolu de les bien garder tant qu'ilz pourront, et a ce qu'a dict le Pon [? = le Pin] a quelques ungs, il faudra donner quatre batailles avant la rediction d'icelles.

Sur l'instance que Monsieur de Bellieure feict au Roy de Navarre [sur] les meurtres et brulementz qui ont este faictz par la guarnison de Puymirol, dont le Roy vouloit que justice feust faicte — laquele luy mesmes devoict desirer, estant ung tres mauvais acte et qu'il ne devoict demeurer impuny — il s'altera fort et dist que si l'on en faisoit prendre ou mourir ung, il auroict revenche de deux. Ce prince a tousiours a ceste heure a la bouche qu'il montera a cheval si l'on entreprent chose qui luy desplaise; toutesfoys je ne luy en voy grand moyen, et m'asseure, ores qu'il le puist faire a le suport de telz volleurs, il seroict mal suyvy.

Depuys la maladye de Monsieur [François, duc d'Anjou], le Roy de Navarre parle plus hault que de coustume. C'est chose a quoy il me semble que le Roy doibt bien prendre garde, et quele auctorite il plaira a Sa Majeste luy laisser prendre, estant ce prince tant poulce au mal par ceulx qui sont pres de luy, et mesmes par ce miserable Pin qui le possede du tout, que s'il n'est desvelope et hors des mains de telles gens, il ne fault pas esperer qu'il face bien ny rien de bon a le service du Roy et repos de cest estat.

Le sieur de Saint-Suplice m'a mande les courses et exces dont usent ceulx qui se sont saisiz de sa maison de Comiac en Quercy. J'en feiz instance au Roy de Navarre, qui m'asseura avoir escript a les faire cesser; toutefoys de cella il n'a rien este faict, car presentement je viens de recevoir lettres de Saint-Suplice par ou il me mande que au lieu de trente qu'ilz y [i] estoient, ilz sont a present plus de six vingtz [120] dans sa maison. Le sieur de La Rochefoucault est arrive pres du Roy de Navarre, delibere de suivre du tout son parti.

Le Roy de Navarre m'a dict que le Roy luy a permis de bastir au Boucault [Boucau de Bayonne], qu'il pretend s'estre ouvert dans ses terres. J'ay parle a des habitans de Bayonne, que j'ay trouvez en vollonte de s'oposer; si je voy que ce soict a bon essient qu'il y veuille faire travailler, je ne faudray soubz main a les en faire soliciter, me semblant que c'est le plus doulx empeschement que l'on y puisse metre.

### English Translation

It is necessary and may it please the King to consider that the delays and postponements made in destroying Du Casse and other brigands who hold the castle of Comiac in Quercy — which belongs to Monsieur de Saint-Sulpice — as well as other places and strongholds in Rouergue, tend only to mischief and to letting them gain a foothold in this province, so that I know for certain that if one continues to accept their pretexts [lit. 'take them in payment'] and if the King does not resolve to see to it promptly, there will be no sénéchaussée where they do not seize strongholds by surprise; for they seek only to reduce this province for us to as bad a state — or worse — as if it were wholly in rebellion [praguerie], and they feel so strongly backed that in the end they will dare to undertake anything. I recognize that most people are greatly grieved, several of whom have spoken to me and said that if they saw that it pleased His Majesty to put his hand to it in earnest, they would join together to destroy them, and that there is no need to fear that because of those brigands they would take up arms again and return to war.

When Monsieur de Bellièvre and I were speaking to the King of Navarre concerning the affair of Le Cale, Le Pin [Jacques Lallier, sieur du Pin] spoke up and said that this Barbre was a trivial matter that could ruin only four or five peasants, and that one should not pay so much regard to it compared with the general state of this kingdom. Thereupon the King of Navarre told me that he begged me that even if I had a more specific and express command from the King, I should undertake nothing against Le Cale, or else I would be attacking him personally. I answered him that I would be very sorry for him to hold that opinion, but that I owed service to the King alone, and that even if heaven and earth were to collapse upon my shoulders, I would never fail to undertake and execute His Majesty's commands. I do not wish to omit telling you that I have also observed that they have no intention whatsoever of surrendering the surety towns [villes de sûreté]; on the contrary, they have resolved to hold them well for as long as they can, and according to what Le Pon [? = Le Pin] has said to several people, four battles will have to be fought before they are surrendered.

Upon the representations that Monsieur de Bellièvre made to the King of Navarre concerning the murders and burnings committed by the garrison of Puymirol, for which the King wished justice to be done — which Navarre himself ought to desire, it being a very wicked deed that should not go unpunished — he grew very agitated and said that if one of them were seized or put to death, he would take vengeance on two. This prince nowadays constantly has on his lips that he will mount on horseback if anything is undertaken that displeases him; yet I see no great means for him to do so, and I am confident that even if he could do so in support of such brigands, he would be poorly followed.

Since the illness of Monsieur [François, Duke of Anjou, who died 10 June 1584], the King of Navarre speaks more boldly than usual. This is something to which it seems to me the King should pay close heed, and consider what authority it will please His Majesty to let him assume, seeing that this prince is so strongly pushed toward mischief by those around him — and especially by that wretched Pin who completely possesses him — that unless he is disentangled and freed from the hands of such people, one cannot hope that he will do well or anything good for the King's service and the peace of this state.

The Sieur de Saint-Sulpice has written to inform me of the raids and outrages committed by those who have seized his house of Comiac in Quercy. I made representations about it to the King of Navarre, who assured me he had written to have them stopped; however, nothing has been done about it, for I have just now received letters from Saint-Sulpice informing me that instead of the thirty who were there, they are now more than six score [120] inside his house. The Sieur de La Rochefoucauld has arrived near the King of Navarre, determined to follow his party completely.

The King of Navarre has told me that the King has permitted him to build at Le Boucau [Boucau de Bayonne], which he claims has opened onto his lands. I have spoken to some inhabitants of Bayonne, whom I found willing to oppose it; if I see that he truly intends to have work carried out there, I will not fail to urge them underhandedly to press their opposition, as it seems to me the mildest obstacle that can be put in its way.

## 5. Non-Exact Word Audit Log (`36 / 775`)

| Word Idx | Raw Word | Category | Folio / Line &amp; Paleographic Note |
|---:|---|---|---|
| `0` | `uqui` | `clerk_slip` | f.151r L1: opening X QUI3 ('uqui') before 'il est' |
| `4` | `fesoin` | `clerk_slip` | f.151r L1: Y-for-b slip for 'besoin' (glossed 'fesoi' in 1584) |
| `5` | `a` | `clerk_slip` | f.151r L1: superfluous/slip 'a' (4h) between 'fesoin' and 'quil plaise' |
| `9` | `le` | `article_overlap` | f.151r L1: 'au [le] roy' from au + ROY='le roy' |
| `15` | `lonlueurs` | `clerk_slip` | f.151r L1-L2: hh-for-4 slip for 'longueurs' |
| `89` | `aueoir` | `clerk_slip` | f.151r L7: extra E in 'aueoir' for 'auoir' |
| `116` | `oiet` | `clerk_slip` | f.151r L9: omitted s-/est- in 'oiet' for 'soiet'/'estoiet' |
| `177` | `asey` | `clerk_slip` | f.151r L15: bare-ink 'asey' before 'uolleurs la' (for 'a ces'/'assez') |
| `199` | `le` | `article_overlap` | f.151r L17: 'au [le] roy de nauarre' from au + ROY |
| `266` | `le` | `article_overlap` | f.151r L23: 'du [le] roy' from du + ROY |
| `283` | `respponce` | `clerk_slip` | f.151r L24-L25: line-break dittography of 6b (p) in 'responce' |
| `301` | `le` | `article_overlap` | f.151r L26: 'au [le] roy' from au + ROY |
| `313` | `defuroiet` | `clerk_slip` | f.151r L27: Y-for-b + omitted n for 'deburoient' |
| `331` | `olant` | `clerk_slip` | f.151r L29: omitted u/uo for 'uoulant' |
| `358` | `fien` | `clerk_slip` | f.151r L32: Y-for-b slip for 'bien' |
| `359` | `guader` | `clerk_slip` | f.151r L32: omitted r for 'guarder'/'garder' |
| `370` | `pon` | `clerk_slip` | f.151r L33: sat-for-7 slip for 'Pin' (or surname 'Pon') |
| `372` | `quelquis` | `clerk_slip` | f.151r L33: QUI-for-QUE slip for 'quelques' |
| `378` | `fatailles` | `clerk_slip` | f.151v L1: Y-for-b slip for 'batailles' |
| `391` | `le` | `article_overlap` | f.151v L2: 'au [le] roy de nauarre' from au + ROY |
| `406` | `guanison` | `clerk_slip` | f.151v L3: omitted r for 'guarnison' |
| `411` | `le` | `article_overlap` | f.151v L4: 'le [le] roy' from le + ROY |
| `413` | `uouloiet` | `clerk_slip` | f.151v L4: extra e for 'uouloit' (or 16th-c. imperfect variant) |
| `466` | `c[?]eual` | `clerk_slip` | f.151v L9: anomalous plain closed oval o_slip (not sat) for pl (h) in 'cheual' |
| `488` | `caire` | `clerk_slip` | f.151v L12: c-for-Y slip for 'faire' |
| `510` | `[BLOT]ault` | `ink_blot` | f.151v L13: physical ink blot obscuring h in 'hault' |
| `514` | `ces` | `clerk_slip` | f.151v L14: omitted t in 'ces chose' for 'cest chose' |
| `591` | `le` | `article_overlap` | f.151v L20: 'du [le] roy' from du + ROY |
| `596` | `sest` | `clerk_slip` | f.151v L21: Om-for-c phonetic/slip 'sest' for 'cest' |
| `625` | `insance` | `clerk_slip` | f.151v L23: omitted t for 'instance' |
| `627` | `le` | `article_overlap` | f.151v L24: 'au [le] roy de nauarre' from au + ROY |
| `653` | `lres` | `abbreviation` | f.151v L26: standard 16th-c. scribal abbreviation for 'lettres' |
| `664` | `lien` | `clerk_slip` | f.151v L27: 3d-for-w2 slip for 'lieu' |
| `690` | `le` | `article_overlap` | f.151v L30: 'du [le] roy de nauarre' from du + ROY |
| `712` | `parmis` | `nomenclator_spell` | f.152r L1: w3 ('par') used for 'per-' in 'permis' |
| `716` | `foucault` | `clerk_slip` | f.152r L1: Y-for-b slip for 'Boucault' (le Boucau de Bayonne) |

## 6. Primary-Scan SHA-256 Anchors

| Filename | Role | Dimensions | Bytes | SHA-256 |
|---|---|---|---:|---|
| `fr15568_v159.jpg` | BnF IIIF view f159 (spread: f.150v Pisani 27 June 1584 + f.151r target face 1) | `1500x1058` | 159,494 | `e3a72b611411ff3288a70ed8e5a0878ab39d03a2063d2fb3980f8756dc59a747` |
| `fr15568_v160.jpg` | BnF IIIF view f160 (spread: f.151v target face 2 + f.152r target face 3) | `1500x1058` | 140,642 | `3282875707083c5798d5970babf090c6b505d835ccb5de246d0291256bcd214d` |
| `fr15568_v161.jpg` | BnF IIIF view f161 (f.152v endorsement + f.153v blank/wax seal) | `1200x1588` | 110,671 | `147fd2375804a0611ca233e5c1698e9bed10a1950ef6e47da9a5d4b4ab2c1a50` |
| `native_f151r.jpg` | Native-resolution IIIF crop of f.151r (33 cipher lines + partial 1584 glosses) | `2125x3025` | 728,322 | `9773b9cede2513e7cf7f552bf3805187955c5590ceda760da1fc5c1f945a4d89` |
| `native_f151v.jpg` | Native-resolution IIIF crop of f.151v (30 cipher lines) | `2125x3025` | 709,219 | `ad5907cd7ffdb53eff40fe6d3cd2a07b1b3ac409d6ed94effdc59e368b3b0515` |
| `native_f152r.jpg` | Native-resolution IIIF crop of f.152r (7 cipher lines + folio numbers 196./152) | `2050x1100` | 220,975 | `0c136bb111c4b560b6759ad7a47015fb65d28426972cf5ff658005f5569a6fe8` |
| `native_f152v_endorse.jpg` | Native-resolution IIIF crop of f.152v endorsement ('Mre / Mr le maral de / Matignon Re / en Juing 1584') | `1250x1150` | 138,285 | `701218934ca58ec5d67e43f9d217532c84c5412ce1e71fe4cd2c0e0684322ab4` |
| `tomokiyo_henryiii_Matignon1.png` | Satoshi Tomokiyo Cryptiana Matignon's Cipher-1 reference key table | `757x130` | 48,106 | `59411471957819b7f66934b1123ff93613451a2507059ed23f553b49b622dbda` |

## 7. Attribution & Scope

Vincent Johansson, assisted by Google Gemini (via Google Antigravity). Scoped MIT License (`LICENSE`); BnF scans and Satoshi Tomokiyo's reference table image remain excluded.
