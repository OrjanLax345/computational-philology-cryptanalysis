# Catalogue #2840: Complete 70-Line Bare-Ink Transcription, Decipherment & Key Refinements for Marshal de Matignon's Diplomatic Dispatch (`BnF fr. 15568, ff. 151r–152v`, June 1584)

- **Catalogue entry:** `#2840` (`cls: A`, currently `open`) — `BnF, Manuscrits, Français 15568, ff. 151r–152v` (Gallica `ark:/12148/btv1b9063927n`, IIIF views `f159`–`f161`).
- **Status:** **Decoded** across all **70 cipher lines** (`f. 151r`: 33 lines; `f. 151v`: 30 lines; `f. 152r`: 7 lines; **2,934 bare-ink positions** = `2,933` legible cipher tokens incl. `4` nulls + `1` physical ink blot on `f. 151v` L13). Raw unedited mechanical key output is kept strictly separate from the cleaned 16th-century French reading and English translation.
- **Prior cryptanalytic work credited:** **Satoshi Tomokiyo**, *"French Ciphers during the Reigns of Charles IX and Henry III"* (Cryptiana, `https://cryptiana.web.fc2.com/code/henryiii.htm#Matignon1`, table `henryiii_Matignon1.png`), first reconstructed `Matignon's Cipher-1` from `BnF fr. 15567 ff. 24, 54` and noted that `fr. 15568 f. 151` uses it, printing no transcription or reading of `#2840`.
- **Catalogue & provenance corrections (6× bare-ink inspection + BnF IIIF manifest):**
  - **Sender:** **Marshal Jacques II de Goyon de Matignon** (Lieutenant-General in Guyenne), endorsed on `f. 152v` (view `f161`): `Mre` [faint top] / `Mr le maral de / Matignon Re / en Juing 1584` (not `"unknown writer"`; also listed in BnF catalogue notice `cc459423/cd0e7448` as *"Dépêches chiffrées de Matignon (f. 151)"*).
  - **Recipient:** **French Royal Court (Henry III / Nicolas de Neufville de Villeroy)** — Matignon addresses the recipient in the second person (`vous`, `f. 151r` L30) while referring to **Pomponne de Bellièvre** in the third person (`Mr de Bellieure et moy`, `f. 151r` L17; `que Mr de Bellieure feict`, `f. 151v` L2), matching sibling `#2838` (`fr. 15567 f. 24r–v`).
  - **Exact date & historical anchor:** Endorsed **`en Juing 1584`** (narrowing `"Apr-Dec 1584"`), and internally dated by Matignon's remark on `f. 151v` L13 (*"Depuis la maladye de Monsieur, le Roy de Navarre parle plus hault que de coustume"*) to the final illness of **François, Duke of Anjou** (died 10 June 1584), which made Henry of Navarre heir presumptive to the French crown.
  - **Extent correction:** **3 cipher faces (`ff. 151r, 151v, 152r`), 70 lines, 100% cipher** (no plain French opening lines — the clear closing visible on the left side of view `f159` is `f. 150v`, a separate letter closing verbatim *De Rome le 27e juin 1584* and signed *De Viuonne* [Jean de Vivonne, marquis de Pisani; BnF catalogue *Vyvonne*], confirmed by the BnF manifest). Only sparse partial 1584 interlinear glosses appear on `f. 151r` (`fesoi` L1, `d` L2, `offiacon [?] / quercy qui app[artient] / a mr` L3, `a rouer[gue]` L4, `baubre / po` L19, plus faint `a t o [?]` between L21–L22); ~99% of the 70 lines is bare, undeciphered cipher.
- **Verified mechanical counts (`key.tsv` & `tokens.tsv`, programmatically generated):**
  - **Active cipher key (`key.tsv`):** **`69` active entries = `58` attested `>= 2×` + `11` singletons (`1×`)**, **`0` zero-occurrence entries** (`o_slip` = `[?]` on `f. 151v` L9 pos 32 records an anomalous plain closed oval `o` distinct from `sat` with `raw_count=1`, `repaired_count=0` [repaired to `pl`=`h` in *cheual*]; `1` physical ink blot on `f. 151v` L13 is tracked strictly as `[BLOT]` in `tokens.tsv`, outside `key.tsv`).
  - **Provenance split (`69` active):** `47` `tomokiyo_confirmed`, `3` `tomokiyo_refined_*` (`rho`/`lp`=`ll`, `sh`=`ss`), `2` `tomokiyo_reclassified` (`w3`=`par`, `A`=`e`), `5` `newly_resolved_f24r_confirmed_cat2840` (`g3`=`z`, `QUI`, `MR`, `VOUS`, `NOUS`), `7` `newly_resolved_cat2840` (`6`=`m`, `xk`/`xl`=`x`, `par2`=`par`, `NAV`=`de nauarre`, `QUI2`, `QUI3`), `4` `confirmed_null_f54r` (`hh_null`, `M`, `Ao`, `q_null`), `1` `anomalous_clerk_slip_cat2840` (`o_slip`=`[?]`).
  - **Strict unmodified received whole words:** **`739 / 775` (`95.4%`)** exact unmodified received whole words (`3,257` raw non-space chars; **`0` unresolved words**), excluding `24` bare-ink clerk-slip words (incl. `5` recurring `Y`-for-`b` slips corroborated by the 1584 gloss `fesoi` on `f. 151r` L1, `1` `3d`-for-`w2` slip `lien` for *lieu* on `f. 151v` L27, and `1` anomalous oval `o_slip` in `c[?]eual` on `f. 151v` L9), `9` nomenclator article-overlap `le` words (`au/du/le + ROY="le roy"`), `1` physical ink blot (`[BLOT]ault` `f. 151v` L13), `1` standard scribal abbreviation (`lres` = `lettres`, `f. 151v` L26), and `1` `par`-for-`per` nomenclator spelling (`parmis`, `f. 152r` L1).
- **Attribution & license:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity) — scoped MIT License (original transcriptions, tables, verifier, and commentary; BnF scans and Tomokiyo table image excluded).

---

## Key Refinements & Cross-Document Findings (Shared Notation with Sibling `#2838`)

Using the exact shape-based ASCII notation coordinated with `#2838` (`BnF fr. 15567 f. 24r–v`), `#2840` independently confirms and extends `Matignon's Cipher-1`:

1. **Both blank columns in Tomokiyo's table (`x` and `z`) recovered on bare ink:**
   - **`x` (`xk`, `8×`):** Straight-stemmed flat-capped `b`-like sign (`lieulx` `f. 151r` L4, `expres` `f. 151r` L22, `deux` `f. 151v` L8, `ceulx` `f. 151v` L16 & L22, `exces` `f. 151v` L22, `six` `f. 151v` L28, `doulx` `f. 152r` L6), plus singleton ribbon-loop `xl` (`executer` `f. 151r` L29).
   - **`z` (`g3`, `22×`):** Independently confirms `#2838`'s `g3` (`ilz`, `suportez`, `ozeront`, `mariz`, `brulementz`, `faictz`, `telz`, `saisiz`, `feiz`, `uingtz`, `trouez`, `soubz`). Plain `g` (`3×`: `car` x2, `ce`) retains Tomokiyo's `c-r2` value `c`.
2. **`6` (`m`) vs. `6b` (`p`) vs. `xk` (`x`) — June 1584 scribe distinction verified at 6×:**
   - Side-by-side 6× crops of `empeschement` (`f. 152r` L7) and `employeroient` (`f. 151r` L14) show smooth unhooked `6` (`51×`) consistently reading **`m`** across `#2840` (`main`, `me`, `metre`, `mariz`, `mont`, `maieste`, `moy`, `madict`, `maladye`, `mesmes`, `mary`, `maison`, `mande`), whereas hooked `6b` (`63×`) reads **`p`** (confirmed by the 1584 gloss `po` above `6b sat` on `f. 151r` L19) and straight-stemmed `xk` (`8×`) reads **`x`**. (By contrast, in Jan 1584 `#2838`, all 11 occurrences of `6`/`6b` read `p`.)
3. **Reclassifications & newly resolved nomenclator codes:**
   - **`w3` (`≋`) = `par` (`12/12` confirmed):** Independently confirms `#2838`'s reclassification from Tomokiyo's `nulls-r1` (`apartient`, `parle` x3, `parlions`, `parolle`, `particulier`, `par` x3, `parti`, `parmis`), alongside new variant `par2` (`∫o`, `2×`: `pluspart` `f. 151r` L12, `par la guanison` `f. 151v` L3).
   - **`A` (`a-r4` in Tomokiyo) = `e` (`8/8` confirmed):** `ceste`, `senechaucee`, `ueullent`, `generall`, `renuerser`, `comandemens`, `executer`, `exces`.
   - **`NAV` (`+4` / `+2+`, `7×`) = `de nauarre`:** Appears exclusively after `ROY` (`θ`) to distinguish **Henry of Navarre** (`ROY NAV`) from **Henry III** (`ROY`), e.g. `f. 152r` L1: *`[le roy de nauarre] ma dict que [le roy] luy a parmis`*.
   - **`QUI2` (`d`-loop with long upper-left slash, `14×`) = `qui`**, complementing `QUI` (`β`-curl, `10×` raw / `9×` repaired, confirmed on `#2838`) and opening `QUI3` (`1×`, `f. 151r` L1).
   - **Out-of-sample `#2838` confirmations on `#2840`:** `MR` (`□`, `4×`, glossed `a mr` on `f. 151r` L3), `VOUS` (`1×`, `f. 151r` L30), `NOUS` (`ooo`, `1×`, `f. 151r` L9), `rho`/`lp` = `ll`, `sh` = `ss`, `ff` = `u`/`v`, and 4 `f. 54r` nulls (`hh_null` opener L1; `q_null Ao / M` paragraph break L16–L17).
4. **Recurring `Y`-for-`b` clerk slip confirmed by contemporary 1584 gloss:**
   - Five words use identical open-cup `Y` (`f`) where French requires `b`: `fesoin` (`f. 151r` L1), `defuroiet` (`f. 151r` L27), `fien` (`f. 151r` L32), `fatailles` (`f. 151v` L1), and `foucault` (`f. 152r` L1, for *Boucault* = le Boucau de Bayonne). Because the 1584 decipherer — holding the official key — glossed `Y 5 Om sat 7` on `f. 151r` L1 literally as **`fesoi`**, `Y` is unambiguously `f` in the key and these 5 tokens are genuine enciphering-clerk slips kept verbatim in the raw decode.

---

## Readings (Raw Unedited Mechanical Decode Strictly Separated from Cleaned French & Translation)

### 1. Raw Unedited Mechanical Decode (Zero Repairs, Word-Segmented — 775 Words)

```text
uqui il est de fesoin a quil plaise au le roy de considerer que les lonlueurs et remises que lon faict a la ruyne du casse et autres uolleurs qui tiennent le chasteau de comiac en quercy qui apartient a Mr de saint suplice et autres lieulx et forts de rouergue ne tendent que a mal et a leur laisser prendre pied en ceste prouince de sorte que ie say de certain que si lon continue a les prendre en payement et que le roy ne se resolue di aueoir promptement il ny aura senechaucee ou ilz ne surpreignent des places car ilz ne taschent que a nous metre ceste prouince aussi mal ou pis quele oiet toute en praguerie et se sentent tant suportez que enfin ilz ozeront entreprendre toutes choses ie recongnoy que la pluspart des gens sont tres mariz dont aucuns mont parle et dict que silz uoyoient quil pleust a sa maieste y faire metre la main a bon essient ilz si employeroient ensemble a les ruyner et quil fault ne craindre que asey uolleurs la ilz ueullent reprendre les armes et rentrer a la guerre lors que Mr de bellieure et moy parlions au le roy de nauarre sur le faict du cale le pin print la parolle et dist que cestoict peu de chose de ce barbre qui ne pouoict ruyner que quatre ou cinq paisans quil ny failloict auoir tant desguart au pris du generall de ce royaume et sur ce le roy de nauarre me dist quil me prioit quencores que ieusse plus particulier et expres comandement du le roy ie nentreprince rien contre le cale ou aultrement ie mataquerois a luy ie luy feis respponce que ie seroys tres mary quil eust ceste opinion mais que ie ne debuoys seruice que au le roy seul et que quand le ciel et la terre se defuroiet renuerser sur mes espaulles ie ne faillirois iamais dentreprendre et executer les comandemens de sa maieste ne olant faillir a uous dire que iay recongneu aussi que ilz nulle uoulonte de rendre les uilles de seurete ains au contraire ilz ont resolu de les fien guader tant quilz pouront et a ce que a dict le pon a quelquis ungs il faudra donner quatre fatailles auant la rediction dicelles sur linstance que Mr de bellieure feict au le roy de nauarre a les meurtres et brulementz qui ont este faictz par la guanison de puymirol dont le le roy uouloiet que iustice feust faicte laquele luy mesmes deuoict desirer estant ung tres mauais acte et quil ne deuoict demeurer impuny il saltera fort et dist que si lon en faisoit prendre ou mourir ung il auroict reuenche de deux ce prince a tousiours a ceste heure a la bouche quil montera a c[?]eual si lon entreprent chose qui luy desplaise toutesfoys ie ne luy en uoy grand moyen et masseure ores quil le puist caire a le suport de telz uolleurs il seroict mal suyuy depuys la maladye de Mr le roy de nauarre parle plus [BLOT]ault que de coustume ces chose a quoy il me semble que le roy doibt bien prendre garde et quele auctorite il plaira a sa maieste luy laisser prendre estant ce prince tant poulce au mal par ceulx qui sont pres de luy et mesmes par ce miserable pin qui le possede du tout que sil nest desuelope et hors des mains de telles gens il ne fault pas esperer quil face bien ny rien de bon a le seruice du le roy et repos de sest estat le sieur de saint suplice ma mande les courses et exces dont usent ceulx qui se sont saisiz de sa maison de comiac en quercy ien feiz insance au le roy de nauarre qui masseura auoir escript a les faire cesser toutefoys de cella il na rien este faict car presentement ie uiens de receuoir lres de saint suplice par ou il me mande que au lien de trente quilz i estoient ilz sont a present plus de six uingtz dans sa maison le sieur de la rochefoucault est arriue pres du le roy de nauarre delibere de suire du tout son parti le roy de nauarre ma dict que le roy luy a parmis de bastir au foucault quil pretend sestre ouert dans ses terres iay parle a des habitans de bayonne que iay trouez en uollonte de soposer si ie uoy que ce soict a bon essient qui y ueuille faire trauailler ie ne faudray soubz main a les en faire soliciter me semblant que cest le plus doulx empeschement que lon y puisse metre
```

### 2. Cleaned 16th-Century French Reading

[Ou qu']il est de besoin [et] qu'il plaise au Roy de considerer que les longueurs et remises que l'on faict a la ruyne du Casse et autres volleurs qui tiennent le chasteau de Comiac en Quercy, qui apartient a Monsieur de Saint-Suplice, et autres lieulx et forts de Rouergue, ne tendent que a mal et a leur laisser prendre pied en ceste province, de sorte que je say de certain que si l'on continue a les prendre en payement et que le Roy ne se resolve d'y avoir [? pourvoir] promptement, il n'y aura senechaucee ou ilz ne surpreignent des places, car ilz ne taschent que a nous metre ceste province aussi mal ou pis qu'elle [s]oiet toute en praguerie, et se sentent tant suportez que enfin ilz ozeront entreprendre toutes choses. Je recongnoy que la pluspart des gens sont tres mariz, dont aucuns m'ont parle et dict que s'ilz voyoient qu'il pleust a Sa Majeste y faire metre la main a bon essient, ilz s'i employeroient ensemble a les ruyner, et qu'il fault ne craindre que a ces volleurs la ilz veullent reprendre les armes et rentrer a la guerre.

Lors que Monsieur de Bellieure et moy parlions au Roy de Navarre sur le faict du Cale, le Pin print la parolle et dist que c'estoict peu de chose de ce Barbre, qui ne pouvoict ruyner que quatre ou cinq paisans, qu'il n'y failloict avoir tant d'esguart au pris du generall de ce royaume. Et sur ce le Roy de Navarre me dist qu'il me prioit qu'encores que j'eusse plus particulier et expres comandement du Roy, je n'entreprince rien contre le Cale, ou aultrement je m'ataquerois a luy. Je luy feis responce que je seroys tres mary qu'il eust ceste opinion, mais que je ne debvoys service que au Roy seul, et que quand le ciel et la terre se debvroient renverser sur mes espaulles, je ne faillirois jamais d'entreprendre et executer les comandemens de Sa Majeste; ne voulant faillir a vous dire que j'ay recongneu aussi qu'ilz [n'ont] nulle voulonte de rendre les villes de seurete, ains au contraire ilz ont resolu de les bien garder tant qu'ilz pourront, et a ce qu'a dict le Pon [? = le Pin] a quelques ungs, il faudra donner quatre batailles avant la rediction d'icelles.

Sur l'instance que Monsieur de Bellieure feict au Roy de Navarre [sur] les meurtres et brulementz qui ont este faictz par la guarnison de Puymirol, dont le Roy vouloit que justice feust faicte — laquele luy mesmes devoict desirer, estant ung tres mauvais acte et qu'il ne devoict demeurer impuny — il s'altera fort et dist que si l'on en faisoit prendre ou mourir ung, il auroict revenche de deux. Ce prince a tousiours a ceste heure a la bouche qu'il montera a cheval si l'on entreprent chose qui luy desplaise; toutesfoys je ne luy en voy grand moyen, et m'asseure, ores qu'il le puist faire a le suport de telz volleurs, il seroict mal suyvy.

Depuys la maladye de Monsieur [François, duc d'Anjou], le Roy de Navarre parle plus hault que de coustume. C'est chose a quoy il me semble que le Roy doibt bien prendre garde, et quele auctorite il plaira a Sa Majeste luy laisser prendre, estant ce prince tant poulce au mal par ceulx qui sont pres de luy, et mesmes par ce miserable Pin qui le possede du tout, que s'il n'est desvelope et hors des mains de telles gens, il ne fault pas esperer qu'il face bien ny rien de bon a le service du Roy et repos de cest estat.

Le sieur de Saint-Suplice m'a mande les courses et exces dont usent ceulx qui se sont saisiz de sa maison de Comiac en Quercy. J'en feiz instance au Roy de Navarre, qui m'asseura avoir escript a les faire cesser; toutefoys de cella il n'a rien este faict, car presentement je viens de recevoir lettres de Saint-Suplice par ou il me mande que au lieu de trente qu'ilz y [i] estoient, ilz sont a present plus de six vingtz [120] dans sa maison. Le sieur de La Rochefoucault est arrive pres du Roy de Navarre, delibere de suivre du tout son parti.

Le Roy de Navarre m'a dict que le Roy luy a permis de bastir au Boucault [Boucau de Bayonne], qu'il pretend s'estre ouvert dans ses terres. J'ay parle a des habitans de Bayonne, que j'ay trouvez en vollonte de s'oposer; si je voy que ce soict a bon essient qu'il y veuille faire travailler, je ne faudray soubz main a les en faire soliciter, me semblant que c'est le plus doulx empeschement que l'on y puisse metre.

### 3. English Translation

It is necessary and may it please the King to consider that the delays and postponements made in destroying Du Casse and other brigands who hold the castle of Comiac in Quercy — which belongs to Monsieur de Saint-Sulpice — as well as other places and strongholds in Rouergue, tend only to mischief and to letting them gain a foothold in this province, so that I know for certain that if one continues to accept their pretexts [lit. 'take them in payment'] and if the King does not resolve to see to it promptly, there will be no sénéchaussée where they do not seize strongholds by surprise; for they seek only to reduce this province for us to as bad a state — or worse — as if it were wholly in rebellion [praguerie], and they feel so strongly backed that in the end they will dare to undertake anything. I recognize that most people are greatly grieved, several of whom have spoken to me and said that if they saw that it pleased His Majesty to put his hand to it in earnest, they would join together to destroy them, and that there is no need to fear that because of those brigands they would take up arms again and return to war.

When Monsieur de Bellièvre and I were speaking to the King of Navarre concerning the affair of Le Cale, Le Pin [Jacques Lallier, sieur du Pin] spoke up and said that this Barbre was a trivial matter that could ruin only four or five peasants, and that one should not pay so much regard to it compared with the general state of this kingdom. Thereupon the King of Navarre told me that he begged me that even if I had a more specific and express command from the King, I should undertake nothing against Le Cale, or else I would be attacking him personally. I answered him that I would be very sorry for him to hold that opinion, but that I owed service to the King alone, and that even if heaven and earth were to collapse upon my shoulders, I would never fail to undertake and execute His Majesty's commands. I do not wish to omit telling you that I have also observed that they have no intention whatsoever of surrendering the surety towns [villes de sûreté]; on the contrary, they have resolved to hold them well for as long as they can, and according to what Le Pon [? = Le Pin] has said to several people, four battles will have to be fought before they are surrendered.

Upon the representations that Monsieur de Bellièvre made to the King of Navarre concerning the murders and burnings committed by the garrison of Puymirol, for which the King wished justice to be done — which Navarre himself ought to desire, it being a very wicked deed that should not go unpunished — he grew very agitated and said that if one of them were seized or put to death, he would take vengeance on two. This prince nowadays constantly has on his lips that he will mount on horseback if anything is undertaken that displeases him; yet I see no great means for him to do so, and I am confident that even if he could do so in support of such brigands, he would be poorly followed.

Since the illness of Monsieur [François, Duke of Anjou, who died 10 June 1584], the King of Navarre speaks more boldly than usual. This is something to which it seems to me the King should pay close heed, and consider what authority it will please His Majesty to let him assume, seeing that this prince is so strongly pushed toward mischief by those around him — and especially by that wretched Pin who completely possesses him — that unless he is disentangled and freed from the hands of such people, one cannot hope that he will do well or anything good for the King's service and the peace of this state.

The Sieur de Saint-Sulpice has written to inform me of the raids and outrages committed by those who have seized his house of Comiac in Quercy. I made representations about it to the King of Navarre, who assured me he had written to have them stopped; however, nothing has been done about it, for I have just now received letters from Saint-Sulpice informing me that instead of the thirty who were there, they are now more than six score [120] inside his house. The Sieur de La Rochefoucauld has arrived near the King of Navarre, determined to follow his party completely.

The King of Navarre has told me that the King has permitted him to build at Le Boucau [Boucau de Bayonne], which he claims has opened onto his lands. I have spoken to some inhabitants of Bayonne, whom I found willing to oppose it; if I see that he truly intends to have work carried out there, I will not fail to urge them underhandedly to press their opposition, as it seems to me the mildest obstacle that can be put in its way.

### 4. Clear-Text Endorsement, Folio Numbers & Partial 1584 Glosses (6× Bare-Ink)

- **`f. 152v` endorsement (`view f161`):** Faint top line `Mre` (*Mémoire*); main 3-line chancery endorsement: **`Mr le maral de / Matignon Re / en Juing 1584`** (same filing hand as `BnF fr. 15567 f. 24v`).
- **Folio numbers:** `f. 151r`: `151` beside struck-through `195.`; `f. 152r`: struck-through `196.` above `152`.
- **Partial 1584 interlinear glosses (`f. 151r` only):** L1 `fesoi` (above `Y 5 Om sat 7`); L2 `d` (above `T`); L3 `offiacon [?]` / `quercy qui app[artient]` / `a mr` (above `comiac en quercy qui apartient a Mr`); L4 `a rouer[gue]` (above `rouergue`); L19 `baubre` (above `barbre`) and `po` (above `6b sat` in `pouoict`); faint `a t o [?]` between L21–L22 right edge.
- **Strikeout:** `f. 152r` L6 right edge has 3 horizontal-struck strokes after `doulx` (clerk self-correction before L7 `empeschement`).

---

## Verified Historical & Archival Citations

- **BnF, Département des Manuscrits, Français 15568** (`ark:/12148/btv1b9063927n`, catalogue notice `http://archivesetmanuscrits.bnf.fr/ark:/12148/cc459423/cd0e7448`, *Recueil de lettres... XXIX Règne de Henri III, 1584, avril–décembre*, 230 ff.): explicitly records *"Dépêches chiffrées de Matignon (f. 151)"* and identifies preceding `f. 150` as *"Jean de Vyvonne, sr de Saint-Goard, marquis de Pisani"*.
- **Satoshi Tomokiyo**, *"French Ciphers during the Reigns of Charles IX and Henry III"*, Cryptiana (`https://cryptiana.web.fc2.com/code/henryiii.htm#Matignon1`): first reconstructed `Matignon's Cipher-1` from `BnF fr. 15567 ff. 24, 54` and cited `fr. 15568 f. 151` under it.
- **Historical context corroborated by internal content:** Final illness/death of François, Duke of Anjou (`10 June 1584`, `f. 151v` L13); Huguenot *villes de sûreté* negotiations after the Peace of Fleix (`1580`); **Jacques Lallier, sieur du Pin** (`le Pin`, Henry of Navarre's *secrétaire des commandements*); **Bertrand III d'Hébrard, baron de Saint-Sulpice** (sénéchal and governor of Quercy, d. 1587; seigneur of `Comiac en Quercy`, succeeding his father Jean III who died 5 November 1581, while his brother Antoine was Bishop of Cahors); garrison of Puymirol (Agenais); François IV de La Rochefoucauld; and Henry of Navarre's project to build a fort at **Boucau de Bayonne** (the new mouth of the Adour diverted in 1578 by Louis de Foix, also attested in Michel de Montaigne's 1584–1585 letters to Marshal Matignon).

---

<details>
<summary>Inline <code>key.tsv</code> (byte-identical, 69 active entries = 58 >= 2x + 11 singletons, 0 zero-occurrence)</summary>

```tsv
symbol	value	category	tomokiyo_ref	provenance	confidence	raw_count	repaired_count	shape_notes
4h	a	letter	a-r1 (hooked 4 / Jupiter)	tomokiyo_confirmed	confirmed	164	164	Hooked-top 4 (Jupiter-like)
car	a	letter	a-r2 (^)	tomokiyo_confirmed	confirmed	5	5	Caret / inverted V
dc	a	letter	a-r3 (double-barred cross)	tomokiyo_confirmed	confirmed	33	33	Double-barred vertical cross (reads a in #2840)
4d	a	letter	a-r5 (double-barred 4h)	tomokiyo_confirmed	confirmed	8	8	Double-barred Jupiter 4
9	b	letter	b-r1 (9)	tomokiyo_confirmed	confirmed	20	25	Tall descender 9
tri	b	letter	b-r2 (triangle)	tomokiyo_confirmed	confirmed	2	2	Triangle (Delta)
c	c	letter	c-r1 (angular c)	tomokiyo_confirmed	confirmed	103	103	Small angular c / vertical ticked stem
g	c	letter	c-r2 (circled g, uncertain)	tomokiyo_confirmed	confirmed	3	3	Plain curved lowercase g without 3-tail (car, ce)
dia	d	letter	d-r1 (diamond)	tomokiyo_confirmed	confirmed	92	92	Diamond / lozenge
T	d	letter	d-r2 (T)	tomokiyo_confirmed	confirmed	15	15	Capital T (glossed d on f.151r L2)
E	e	letter	e-r1 (epsilon)	tomokiyo_confirmed	confirmed	451	450	Greek epsilon
5	e	letter	e-r2 (small 5/s)	tomokiyo_confirmed	confirmed	61	61	Small curved 5/s squiggle
A	e	letter	a-r4 (capital A, mislisted)	tomokiyo_reclassified	confirmed	8	8	Capital A: reads e 8/8 in #2840 (ceste, senechaucee, ueullent, generall, renuerser, comandemens, executer, exces)
Y	f	letter	f-r1 (forked Y)	tomokiyo_confirmed	confirmed	33	29	Forked Y with cup-shaped top (also used in 5 bare-ink f-for-b clerk slips; glossed fesoi on f.151r L1)
4	g	letter	g-r1 (plain 4)	tomokiyo_confirmed	confirmed	18	19	Plain angular 4 without crossbar
pl	h	letter	h-r1 (+)	tomokiyo_confirmed	confirmed	14	16	Cross / plus sign
y	i	letter	i-r1 (cursive y)	tomokiyo_confirmed	confirmed	12	12	Cursive y (i/y)
7	i	letter	i-r2 (7)	tomokiyo_confirmed	confirmed	191	192	Digit 7 (i/j)
iT	i	letter	i-r3 (inverted T)	tomokiyo_confirmed	confirmed	3	3	Inverted T (aussi, parti, interlinear pronoun i [= y] on f.151v L27)
Z	i	letter	i-r4 (Z)	tomokiyo_confirmed	confirmed	1	1	Z/L-shaped i (f.151r L9 oiet)
w	l	letter	l-r1 (omega)	tomokiyo_confirmed	confirmed	24	24	Omega / rounded w
hh	l	letter	l-r2 (# / tt)	tomokiyo_confirmed	confirmed	131	130	Compact double-cross / tt
rho	ll	digraph	l-r4 (rho-loop, listed as l)	tomokiyo_refined_ll	confirmed	2	2	Tall looped rho-like sign (double-l: uolleurs, uollonte)
lp	ll	digraph	l-r5 (int+, listed as l)	tomokiyo_refined_ll	confirmed	19	19	Crossed integral sign (double-l: uolleurs, ueullent, bellieure, parolle, failloict, generall, espaulles, faillir, nulle, uilles, batailles, dicelles, telles, cella, ueuille, trauailler)
I	m	letter	m-r1 (serif I)	tomokiyo_confirmed	confirmed	1	1	Tall serif capital I (f.151r L25 m-ais)
6	m	letter	p-r1 (plain 6, m in #2840)	newly_resolved_cat2840	confirmed	51	51	Smooth unhooked digit 6: consistently reads m in #2840 (main, me, metre, mariz, mont, maieste, moy, madict, maladye, mesmes, mary, maison, mande, empeschement)
8	m	letter	m-r2 (8)	tomokiyo_confirmed	confirmed	17	17	Digit 8
lam	m	letter	m-r3 (lambda)	tomokiyo_confirmed	confirmed	2	2	Greek lambda (comandement, comandemens)
3d	n	letter	n-r1 (three dots)	tomokiyo_confirmed	confirmed	151	150	Three-dot triangle
sl	n	letter	n-r2 (slashed H / //)	tomokiyo_confirmed	confirmed	42	42	Slanted double-bar / slashed H
sat	o	letter	o-r1 (Saturn/h3)	tomokiyo_confirmed	confirmed	137	136	Hooked Saturn-like o (glossed po on f.151r L19)
sp	o	letter	o-r2 (spiral G)	tomokiyo_confirmed	confirmed	10	10	Spiral G-like o (resolue, mont, uoyoient, oiet, comandemens, recongneu, pouront, ores, auctorite)
6b	p	letter	p-r2 (hooked 6)	tomokiyo_confirmed	confirmed	63	62	Digit 6 with distinct top-right hook/flag (plaise, prendre, pied, prouince, payement, promptement, places, plus, puisse, empeschement, prioit, pouront, depuys, presentement; glossed po f.151r L19)
ls	p	letter	p-r3 (tall integral)	tomokiyo_confirmed	confirmed	8	8	Tall integral stroke (prendre, pis, print, paisans, puist, plaira, poulce, pretend)
gam	q	letter	q-r1 (gamma/q loop)	tomokiyo_confirmed	confirmed	6	6	Looped gamma/q (quatre x2, cinq, quand, quoy, quercy)
f	r	letter	r-r1 (f)	tomokiyo_confirmed	confirmed	146	146	Crossed cursive f
inf	r	letter	r-r2 (infinity loop)	tomokiyo_confirmed	confirmed	55	55	Sideways figure-8 / double-loop with sweeping upper curl
oo	s	letter	s-r1 (o-o)	tomokiyo_confirmed	confirmed	102	102	Two linked small circles
Om	s	letter	s-r2 (capital Omega)	tomokiyo_confirmed	confirmed	119	118	Capital Greek Omega
sh	ss	digraph	s-r5 (capped cross, listed as s)	tomokiyo_refined_ss	confirmed	13	13	Capped cross/ankh sign (double-s: casse, laisser x2, aussi x2, essient x2, eusse, masseure x2, possede, cesser, puisse)
W	t	letter	t-r1 (box W)	tomokiyo_confirmed	confirmed	161	161	Three-pronged boxed W / Sha
N	t	letter	t-r2 (arched N / ||)	tomokiyo_confirmed	confirmed	51	51	Double-stemmed arched N
mu	t	letter	t-r3 (underlined m)	tomokiyo_confirmed	confirmed	3	3	Underlined cursive m (et x2, soict)
X	u	letter	u-r1 (hourglass X)	tomokiyo_confirmed	confirmed	127	127	Hourglass / crossed X (u/v)
w2	u	letter	u-r2 (double wave)	tomokiyo_confirmed	confirmed	45	46	Double horizontal wave (u/v)
3	u	letter	u-r3 (3)	tomokiyo_confirmed	confirmed	15	15	Digit 3 (u/v: au, du, aura, ou x2, suportez, quatre, deuoict, uouloiet, puist, suyuy)
gu	u	letter	u-r4 (circled g, uncertain)	tomokiyo_confirmed	confirmed	2	2	Hooked-tail g/u (pouoict f.151r L19, trouez f.152r L3)
ff	u	letter	u-r5 (double-f / H)	tomokiyo_confirmed	confirmed	2	2	Double vertical crossed stroke (u/v: mauais f.151v L5, ouert f.152r L2)
xk	x	letter	x (blank in Tomokiyo)	newly_resolved_cat2840	confirmed	8	8	Straight-stemmed flat-capped b-like x (8x: lieulx, expres, deux, ceulx x2, exces, six, doulx)
xl	x	letter	x (blank in Tomokiyo)	newly_resolved_cat2840	probable	1	1	Crossed ribbon-loop x (1x: f.151r L29 executer)
a	y	letter	y-r1 (lowercase a)	tomokiyo_confirmed	confirmed	47	47	Lowercase a
g3	z	letter	z (blank in Tomokiyo)	newly_resolved_f24r_confirmed_cat2840	confirmed	22	22	g with attached 3-tail (22x: ilz, suportez, ozeront, mariz, brulementz, faictz, telz, saisiz, feiz, uingtz, trouez, soubz)
w3	par	nomenclator	nulls-r1 (triple wave, mislisted)	tomokiyo_reclassified	confirmed	12	12	Triple wavy line: 12/12 = par (apartient, parle x3, parlions, parolle, particulier, par x3, parti, parmis)
par2	par	nomenclator	unlisted (tall int + o loop)	newly_resolved_cat2840	confirmed	2	2	Tall integral stroke with attached small loop (2x: f.151r L12 pluspart, f.151v L3 par la guanison)
ROY	le roy	nomenclator	le roy (barred oval)	tomokiyo_confirmed	confirmed	15	15	Horizontally barred oval (15x; 6x standalone subject le roy, 9x with au/du/le prefix)
NAV	de nauarre	nomenclator	unlisted (+4 / +2+)	newly_resolved_cat2840	confirmed	7	7	Compound +4 / +2+ suffix immediately following ROY (7x = de Navarre)
QUE	que	nomenclator	que-r1 (crossed curly g)	tomokiyo_confirmed	confirmed	33	34	Curly g with horizontal bar
QU2	que	nomenclator	que-r2 (horned Y-curl)	tomokiyo_confirmed	confirmed	8	8	Horned/curled Y-like que variant (8x)
QUI	qui	nomenclator	unlisted (B/3-curl)	newly_resolved_f24r_confirmed_cat2840	confirmed	10	9	Curled B/3-loop sign (10x raw: 9x qui/quil + 1x slip in quelquis)
QUI2	qui	nomenclator	unlisted (long-tailed d-loop)	newly_resolved_cat2840	confirmed	14	14	Small loop with long diagonal upper-left stroke (14x)
QUI3	qui	nomenclator	unlisted (tall hooked V)	newly_resolved_cat2840	probable	1	1	Tall hooked V-sign opening f.151r L1 before il est
MR	Mr	nomenclator	unlisted (square box)	newly_resolved_f24r_confirmed_cat2840	confirmed	4	4	Open square box (4x: Mr de Saint-Suplice [glossed a mr], Mr de Bellieure x2, Mr [Anjou])
VOUS	uous	nomenclator	unlisted (tall curvy g/f-loop)	newly_resolved_f24r_confirmed_cat2840	confirmed	1	1	Tall sinuous g/f-loop (1x: f.151r L30 faillir a uous dire)
NOUS	nous	nomenclator	unlisted (triple linked circle)	newly_resolved_f24r_confirmed_cat2840	confirmed	1	1	Three linked small circles (1x: f.151r L9 qua nous metre)
hh_null	[NULL]	null	unlisted (large bold #)	confirmed_null_f54r	confirmed	1	1	Large wide bold # opener on f.151r L1 (1st sign of f.54r null line)
M	[NULL]	null	unlisted (capital M)	confirmed_null_f54r	confirmed	1	1	Capital M paragraph-opener null on f.151r L17 (twice on f.54r null line)
Ao	[NULL]	null	unlisted (Ao)	confirmed_null_f54r	confirmed	1	1	Digraph Ao paragraph-closer null on f.151r L16 (twice on f.54r null line)
q_null	[NULL]	null	unlisted (q-null)	confirmed_null_f54r	confirmed	1	1	Looped q-null paragraph-closer on f.151r L16 before Ao (on f.54r null line)
o_slip	[?]	anomalous_slip	unlisted (plain closed oval o)	anomalous_clerk_slip_cat2840	anomalous	1	0	Small plain closed oval o on f.151v L9 pos 32 lacking sat ascender and 3-tail; anomalous bare-ink mark where pl (h) is expected in cheual
```

</details>

<details>
<summary>Complete 70-line bare-ink token stream &amp; raw decode summary (2,934 positions; full per-token <code>tokens.tsv</code> delivered in packet)</summary>

```tsv
folio	line	token_count	raw_tokens	raw_decode
151r	1	51	hh_null X QUI3 7 hh E oo W dia E Y 5 Om sat 7 3d 4h QUI hh 6b hh 4h 7 oo 5 4h 3 ROY dia E c sat 3d oo 7 dia E f 5 inf QUE hh E oo hh sat sl hh X E w2	uquiilestdefesoinaquilplaiseaule roydeconsidererqueleslonlueu
151r	2	50	f oo E N inf E 8 7 Om 5 oo QU2 hh sat 3d Y 4h 7 c W 4d hh 4h f X a sl E T 3 c car sh E E W 4h X W f E oo X sat lp E w2 f Om QUI2	rsetremisesquelonfaictalaruyneducasseetautresuolleursqui
151r	3	50	N 7 E 3d sl E sl N w E c pl 4h oo N E 4h X dia E c sat 8 7 4h c E 3d QUE f c a QUI 4h w3 W 7 E 3d W 4h MR dia E Om dc 7 3d N Om	tiennentlechasteaudecomiacenquercyquiapartientaMrdesaints
151r	4	51	X 6b hh 7 c E 5 W 4h X N f E Om hh 7 E w2 hh xk E W Y sat f N Om dia E f sat X E inf 4 X E sl E N E 3d dia E sl W QUE 4h 8 4h hh	upliceetautreslieulxetfortsderouerguenetendentqueamal
151r	5	50	E N 4h w E w2 f hh 4h 7 sh E inf 6b f E 3d dia f E 6b 7 E dia 5 3d c E oo W A 6b f sat w2 7 3d c E dia E Om sat f W E QU2 7 E Om	etaleurlaisserprendrepiedencesteprouincedesortequeies
151r	6	49	4h a dia E c E f N 4h 7 3d QUE Om 7 hh sat 3d c sat sl N 7 3d w2 E dc hh E oo ls f E 3d T f E E sl 6b 4h a E 8 E 3d N E W QUE	aydecertainquesiloncontinuealesprendreenpayementetque
151r	7	47	ROY 3d E Om 5 f E oo sp w X E T y 4d X E sat 7 f 6b f sat 8 6b W 5 8 E 3d N 7 hh sl a 4h 3 f 4h oo 5 3d E c pl 4h X	le royneseresoluediaueoirpromptementilnyaurasenechau
151r	8	47	c E A sat 3 7 w g3 sl E Om X f 6b f 5 7 4 3d E sl N dia E Om 6b hh 4h c E Om g dc f 7 hh g3 sl E W 4h oo c pl E 3d N	ceeouilznesurpreignentdesplacescarilznetaschent
151r	9	45	QUE 4h NOUS 6 E W inf E c E Om N 5 6b f sat X y 3d c E 4h X sh iT 8 dc w sat 3 ls 7 oo QUE hh 5 sp Z E W W sat 3 N 5	queanousmetrecesteprouinceaussimaloupisqueleoiettoute
151r	10	46	E 3d 6b f 4h 4 X E inf 7 E E W Om 5 oo 5 3d W 5 sl N N dc 3d W Om 3 6b sat f W E g3 QU2 E 3d Y 7 3d 7 hh g3 sat g3 5	enpraguerieetsesententtantsuportezqueenfinilzoze
151r	11	46	f sat sl W E 3d N inf E 6b f 5 sl dia f E N sat X N 5 oo c pl sat Om 5 oo 7 E inf E c sat sl 4 3d sat a QUE hh 4h 6b hh X oo	rontentreprendretouteschosesierecongnoyquelaplus
151r	12	43	par2 W dia E Om 4 E 3d Om Om sat sl N N inf E oo 6 4h f 7 g3 dia sat 3d N 4h X c X 3d oo 6 sp 3d N w3 hh 5 E W dia 7	partdesgenssonttresmarizdontaucunsmontparleetdi
151r	13	44	c N QU2 oo 7 hh g3 X sat a sp 7 E 3d W QUI hh 6b hh E X oo W 4h Om dc 6 car 7 E oo W 5 a Y 4h 7 f E 8 E N inf E	ctquesilzuoyoientquilpleustasamaiesteyfairemetre
151r	14	46	w 4h 6 dc 7 3d dc 9 sat sl E sh 7 E 3d W 7 w g3 Om 7 E 6 6b hh sat a E f sat 7 E 3d W E sl Om 5 8 9 hh 5 4d hh E Om	lamainabonessientilzsiemployeroientensembleales
151r	15	42	inf X a sl E inf E W QUI hh Y 4h X hh N sl E c f 4h 7 3d dia f E QU2 4d oo E a X sat rho E w2 f oo hh 4h 7 hh g3	ruyneretquilfaultnecraindrequeaseyuolleurslailz
151r	16	44	X E w2 lp A sl W f E 6b f 5 sl dia f E hh E Om 4h inf 6 E Om E W inf E 3d N f E inf 4h hh dc 4 w2 E f inf E q_null Ao	ueullentreprendrelesarmesetrentreralaguerre
151r	17	42	M w sat f oo QUE MR dia E 9 E lp 7 E w2 f E E W 6 sat a w3 hh 7 sat 3d Om 4h X ROY NAV Om X f w E Y 4h 7 c W	lorsqueMrdebellieureetmoyparlionsaule royde nauarresurlefaict
151r	18	42	dia X c 4h hh E w E 6b 7 3d ls inf 7 3d W w 4h w3 sat lp E E W dia 7 oo W QUE c E Om W sat 7 c W 6b E w2 dia E	ducalelepinprintlaparolleetdistquecestoictpeude
151r	19	41	c pl sat Om 5 dia E c E 9 4h inf tri f E QUI2 sl E 6b sat gu sat 7 c W inf X a 3d E inf QUE gam 3 4h W inf E sat 3 c	chosedecebarbrequinepouoictruynerquequatreouc
151r	20	39	7 3d gam ls dc 7 oo 4h 3d Om QUI hh 3d a Y 4h 7 lp sat 7 c W 4h X sat 7 f W dc 3d N dia E oo 4 X 4h f W	inqpaisansquilnyfailloictauoirtantdesguart
151r	21	40	4h X 6b f y oo dia X 4 E sl A f 4h lp dia E c E inf sat a 4h X 6 E E W Om X f c E ROY NAV 6 E dia 7 oo	auprisdugeneralldeceroyaumeetsurcele royde nauarremedis
151r	22	43	W QUI hh 6 E 6b f 7 sat y W QUE sl c sat f E oo QU2 7 E X sh E 6b hh X oo w3 W 7 c X w 7 5 f E W E xk 6b f	tquilmeprioitquencoresqueieusseplusparticulieretexpr
151r	23	44	E oo c sat lam 4h 3d dia E 8 E 3d W dia X ROY 7 E sl E 3d W f E 6b f 7 3d c E inf 7 E 3d c sat 3d W f E hh E c 4h	escomandementdule royienentreprinceriencontreleca
151r	24	42	hh E sat X 4h w2 hh N f E 6 E 3d N 7 E 6 4h W dc QUE f sat 7 oo 4h hh X a 7 E hh 3 a Y E 7 Om f E oo 6b	leouaultrementiemataqueroisaluyieluyfeisresp
151r	25	41	6b sat 3d c E QUE 7 E oo E f sat a Om W f E oo 6 4h f a QUI2 hh E X oo W c E Om N 5 sat 6b 7 3d y sat sl I	poncequeieseroystresmaryquileustcesteopinionm
151r	26	40	car 7 oo QUE 7 E 3d E dia E 9 X sat a oo Om 5 f X 7 c E QUE 4h X ROY Om 5 X hh E W QU2 gam X 4h 3d dia hh 5	aisqueienedebuoysseruicequeaule royseuletquequandle
151r	27	41	c 7 E hh E W w 4h W E inf f E Om 5 dia E Y X f sat 7 E W inf E 3d w2 E f oo A f Om X inf 8 E oo E oo	cieletlaterresedefuroietrenuersersurmeses
151r	28	40	6b 4h X lp E oo 7 E 3d E Y 4h 7 lp 7 f sat y oo 7 dc 6 4h 7 oo dia E 3d N f E 6b f 5 sl dia f E E mu	paullesienefailliroisiamaisdentreprendreet
151r	29	40	E xl A c X W E inf hh E oo c sp lam 4h 3d dia E 6 A 3d Om dia E Om 4h 6 4h 7 E oo W E sl E sat w 4h 3d W	executerlescomandemensdesamaiesteneolant
151r	30	42	Y 4h 7 lp 7 inf dc VOUS T 7 f E QUE 7 4h a f E c sp 3d 4 sl E w2 4h X sh y QUE 7 hh g3 sl X lp E X sat w2 hh sp	faillirauousdirequeiayrecongneuaussiqueilznulleuoulo
151r	31	43	3d W E dia E inf E 3d dia f E hh E oo X 7 lp E oo dia E Om 5 X f E W E dc 7 3d oo 4h X c sat 3d N f 4h 7 f E	ntederendrelesuillesdeseureteainsaucontraire
151r	32	41	7 hh g3 sat 3d W inf E oo sat w X dia E hh E oo Y 7 E 3d 4 X 4h dia E inf N 4h 3d W QUI hh g3 6b sat w2 f sp 3d W	ilzontresoludelesfienguadertantquilzpouront
151r	33	45	E W dc c E QUE 4h dia 7 c W hh E 6b sat 3d dc QUE hh QUI oo X 3d 4 oo 7 hh Y 4h X dia f 4h T sat 3d sl E f gam w2 4h W f E	etacequeadictleponaquelquisungsilfaudradonnerquatre
151v	1	41	Y 4h W dc 7 lp E oo dc X 4h 3d N w 4h f E dia 7 c W y sat 3d dia 7 c E lp 5 oo Om X f hh 7 3d oo W 4h 3d	fataillesauantlaredictiondicellessurlinstan
151v	2	42	c E QUE MR dia E 9 E lp 7 E w2 f E Y E 7 c W 4h X ROY NAV 4d w E Om 6 E w2 f N f E oo E W 9 f X hh 5	cequeMrdebellieurefeictaule royde nauarrealesmeurtresetbrule
151v	3	42	6 5 3d W g3 QUI2 sat 3d W E oo W E Y 4h 7 c N g3 par2 hh 4h 4 X 4h 3d 7 oo sat sl dia E 6b X a 6 y f sat w dia sat	mentzquiontestefaictzparlaguanisondepuymiroldo
151v	4	40	3d W w E ROY X sat 3 w sat 7 E W QUE 7 X oo W 7 c E Y E w2 oo N Y 4h 7 c W 5 w 4h QUE hh E w X a	ntlele royuouloietqueiusticefeustfaictelaqueleluy
151v	5	39	6 E oo 8 5 oo dia E 3 sat 7 c W T E oo 7 f E inf E oo W 4h 3d W X sl 4 W f E oo 6 4h ff dc 7 oo	mesmesdeuoictdesirerestantungtresmauais
151v	6	43	4h c N E E W QUI hh sl E T E X sat 7 c W T E 6 5 w2 f E inf 7 6 6b X 3d a 7 hh oo 4h hh W E inf 4h Y sat f	acteetquilnedeuoictdemeurerimpunyilsalterafor
151v	7	37	W E N dia 7 oo W QUE Om 7 hh sat 3d E sl Y 4h 7 oo sat y W 6b f E 3d dia f E sat X 6 sat w2 inf 7 f	tetdistquesilonenfaisoitprendreoumourir
151v	8	44	X 3d 4 7 hh 4h X f sat 7 c W inf E X E 3d c pl E dia E T E X xk c E 6b f 7 3d c E 4h W sat w2 oo 7 sat w2 f Om	ungilauroictreuenchededeuxceprinceatousiours
151v	9	43	4h c E oo W 5 pl E X f E 4h w 4h 9 sat w2 c pl E QUI2 hh 6 sat 3d W E inf 4h dc c o_slip E w2 4h w Om 7 hh sat 3d E sl	acesteheurealabouchequilmonteraac[?]eualsilonen
151v	10	38	W f E 6b f E 3d W c pl sat oo E QUI2 hh X a T E oo 6b hh 4h 7 oo E N sat w2 W E oo Y sat a Om 7 E	treprentchosequiluydesplaisetoutesfoysie
151v	11	42	sl E hh w2 a E 3d 3 sat a 4 f 4h 3d dia 6 sat a E 3d E N 6 4h sh E w2 f E sp inf E Om QUI2 hh hh 5 ls 3 7 oo W	neluyenuoygrandmoyenetmasseureoresquillepuist
151v	12	44	c 4h 7 f E 4d hh 5 Om X 6b sat f W dia E N 5 hh g3 X sat lp E w2 f oo 7 hh Om 5 f sat 7 c W 6 4h hh Om X a 3 a	cairealesuportdetelzuolleursilseroictmalsuyuy
151v	13	41	dia E 6b X a Om hh 4h 6 dc hh car dia a E dia E MR ROY NAV w3 hh E 6b hh X Om [BLOT] 4h X hh W QUE dia E c sat X Om W X	depuyslamaladyedeMrle royde nauarreparleplus[BLOT]aultquedecoustu
151v	14	45	6 E c E Om c pl sat oo E car gam X sat a 7 hh 6 E Om 5 8 9 hh E QUE ROY dia sat 7 9 W tri 7 E 3d 6b f E 3d T f E 4 4h	meceschoseaquoyilmesemblequele roydoibtbienprendrega
151v	15	44	f dia E E W QUE hh 5 4h X c W sp inf 7 W E 7 hh ls hh dc 7 f 4h 4h Om 4h 8 4h 7 E Om W 5 hh X a hh 4h 7 sh E f	rdeetqueleauctoriteilplairaasamaiesteluylaisser
151v	16	42	6b f E 3d T inf E E Om W dc 3d N c E 6b f 7 3d c E W 4h 3d N ls sat w2 hh c E 4h X 6 4h hh w3 c E w2 hh xk	prendreestantceprincetantpoulceaumalparceulx
151v	17	40	QUI2 Om sat 3d W 6b f E Om dia E hh X a E W 8 E Om 6 5 Om w3 c E 6 7 Om E f 4h 9 hh E 6b 7 3d QUI2 hh E	quisontpresdeluyetmesmesparcemiserablepinquile
151v	18	37	6b sat sh E T E dia w2 N sat X W QUE Om 7 hh 3d E oo W T E Om X E hh sat 6b E E W pl sat f oo dia E	possededutoutquesilnestdesuelopeethorsde
151v	19	36	Om 6 4h 7 3d oo dia E W E lp E Om 4 E 3d oo 7 hh 3d E Y 4h X hh W 6b 4h oo E Om 6b E f E inf	smainsdetellesgensilnefaultpasesperer
151v	20	41	QUI hh Y 4h c E 9 7 E 3d sl a inf 7 E 3d dia E 9 sat 3d 4d hh E Om 5 f X 7 c E dia w2 ROY E W f E 6b sat oo	quilfacebiennyriendebonaleseruicedule royetrepos
151v	21	41	dia E Om 5 oo W E Om N dc W hh E Om 7 E w2 f dia E Om dc 7 sl W Om X 6b hh 7 c E 6 4h 6 4h 3d dia E hh E	desestestatlesieurdesaintsuplicemamandele
151v	22	36	Om c sat w2 f oo E Om E mu A xk c E Om T sat 3d W X Om 5 3d W c E w2 hh xk QUI2 Om 5 oo sat 3d W	scoursesetexcesdontusentceulxquisesont
151v	23	44	oo 4h 7 Om y g3 dia E Om 4h 6 4h 7 oo sat 3d dia E c sat 6 7 4h c E 3d gam w2 E f c a 7 E 3d Y E 7 g3 7 3d Om 4h 3d	saisizdesamaisondecomiacenquercyienfeizinsan
151v	24	35	g E 4h X ROY NAV QUI2 6 4h sh E w2 f 4h dc X sat 7 f E Om c f 7 6b W 4d hh E Om Y 4h 7 f E	ceaule royde nauarrequimasseuraauoirescriptalesfaire
151v	25	40	c E sh 5 inf W sat X N E Y sat a Om dia E c E lp 4h 7 hh 3d 4h inf 7 E 3d E Om W 5 Y 4h 7 c W g dc f	cessertoutefoysdecellailnarienestefaictcar
151v	26	42	6b f E Om 5 3d W E 6 E 3d W 7 E X 7 E 3d oo dia E inf E c E X sat 7 f hh f E Om dia E Om 4h 7 3d W Om X	presentementieuiensdereceuoirlresdesaintsu
151v	27	41	6b hh 7 c E w3 sat X 7 hh 6 E 8 4h 3d dia E QUE 4h X hh 7 E 3d dia E W inf E 3d W E QUI2 hh g3 iT E Om W sat 7	pliceparouilmemandequeauliendetrentequilziestoi
151v	28	37	E 3d W 7 hh g3 Om sat 3d W 4h 6b f E Om 5 3d W 6b hh X oo dia E Om 7 xk X 7 3d 4 W g3 dia 4h 3d Om	entilzsontapresentplusdesixuingtzdans
151v	29	40	Om 4h 6 4h 7 oo sat 3d hh E Om 7 E w2 f dia E hh 4h f sat c pl E Y sat w2 c 4h X hh W E Om W 4h f inf 7 X	samaisonlesieurdelarochefoucaultestarriu
151v	30	36	E 6b f E Om dia w2 ROY NAV dia E hh 7 9 E inf E dia E oo X y inf E dia w2 W sat X W Om sat 3d w3 W iT	epresdule royde nauarredeliberedesuiredutoutsonparti
152r	1	38	ROY NAV 6 4h dia 7 c W QUE ROY hh X a 4h w3 6 7 oo dia E 9 4h oo W 7 f 4h X Y sat w2 c 4h X hh W QUI2 hh	le royde nauarremadictquele royluyaparmisdebastiraufoucaultquil
152r	2	38	ls f E W 5 3d dia Om 5 oo W inf E sat ff E inf W dia 4h 3d oo Om 5 Om W E inf f E oo 7 4h a w3 hh E 4h	pretendsestreouertdanssesterresiayparlea
152r	3	43	dia E Om pl 4h 9 7 W dc 3d Om dia E 9 4h a sat 3d sl E QUE 7 dc a W f sat gu E g3 E 3d X sat rho sat 3d W E dia E Om sat	deshabitansdebayonnequeiaytrouezenuollontedeso
152r	4	43	6b sat Om E f Om 7 7 E X sat a QU2 c E Om sat 7 c mu dc 9 sat 3d E sh 7 E 3d W QUI2 a X E X 7 lp E Y 4h 7 f E	posersiieuoyquecesoictabonessientquiyueuillefaire
152r	5	40	W inf 4h X dc 7 lp E inf 7 E 3d E Y 4h X dia f 4h a Om sat X 9 g3 6 4h 7 3d dc hh E Om E 3d Y 4h 7 f E	trauaillerienefaudraysoubzmainalesenfaire
152r	6	35	Om sat hh 7 c 7 W E inf 6 E Om 5 8 9 hh 4h 3d W QUE c E Om W hh E 6b hh X Om dia sat w2 hh xk	solicitermesemblantquecestleplusdoulx
152r	7	27	E 6 6b E Om c pl E 6 E 3d W QUE hh sat 3d a 6b X 7 sh E 6 E W f E	empeschementquelonypuissemetre
```

</details>

<details>
<summary>Audit log of all 36 non-exact words (out of 775) &amp; Primary-Scan SHA-256 Anchors</summary>

### Non-Exact Word Audit (`36 / 775`; `739 / 775 = 95.4%` strict unmodified whole words; `0` unresolved)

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

### Primary-Scan Visual Verification Anchors (`BnF fr. 15568`, `ark:/12148/btv1b9063927n`)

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

</details>
