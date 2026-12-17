# Cyphersolver Submission Packet — Swedish Envoys in Constantinople (ID 1771, 1739–1740, 3 Cipher Systems)

- **Target:** Catalogue `ID 1771` — Swedish Envoys Carl Fredrik von Höpken & Edvard Carlson (Constantinople) to King Frederick I of Sweden (`1739–1740`)
- **Archive & Shelfmark:** Riksarkivet (Swedish National Archives), *Diplomatica Turcica*, `SE/RA/2119/2119.1/I/9/21` (IIIF `R0003582`)
- **Contributor / Solver:** Vincent Johansson
- **Status:** **3 distinct cipher systems broken (`System 1` new 2-digit treaty key recovered from ciphertext alone; `System 2` = `hopken1739` and `System 3` = `hopken1740` already catalogued in `dbourdeau/cyphersolver`); `7` bare unglossed folios/passages decoded (`2,042` letters, `100.0%` forward re-encryption; independent `la_lm`/`sv_lm` `z = +6.12σ` to `+19.94σ`, `N = 1,000`)**
- **Prior Publication (Amended 17 Dec 2026 per Cyphersolver `#2534` review):**
  - **System 1 (`00287–00293`, 2-digit Latin Treaty Cipher):** **Text printed, key not.** The Latin text of the 1739 treaty was printed in *Sverges Traktater* VIII:1 (pp. 278–283) and Wenck, *Codex iuris gentium recentissimi* (1781, pp. 504–518); the 2-digit reversed-block cipher key (`10–30, 40`) is **newly recovered from ciphertext alone** (integrated as `targets/hopken1739_treaty2digit` in `dbourdeau/cyphersolver`).
  - **System 2 (`Code 1` = `hopken1739`) & System 3 (`Code 2` = `hopken1740`):** Existing systems already in `dbourdeau/cyphersolver` (`115R` repeats `#924`; `470R–471L` are duplicate copies of glossed dispatches). Our open postscript `263 + 264L` (`283` tokens) fills Cyphersolver's previously unread Swedish postscript.
- **Key Reconciliation Note (17 Dec 2026):** Cross-checking against `targets/hopken1739/pairs*.tsv` and raw scans `R0003582_00255` & `00264`:
  - **Amended in favor of Cyphersolver (3 groups):** `1220 = e` (`9/10` on glossed French; improves our `264L` Swedish to `borde` and 18th-c. plural `månge`), `1084 = ci` (`256 r12/r28`; gives exact 18th-c. Swedish `provincier`), and `1624 = ble` (`255 r07` *ni honorable*; `264L` pos 10 ink also reads `1624`, marking it a probable 1739 clerk digit slip or open reading).
  - **Maintained against Cyphersolver (1 disputed group + 5 fillers):** `1639 = dro` (NOT `d`), `1209 = gue` (proved by Cyphersolver's own `pairs_258_261.tsv` `258 r08` `1020 1267 1209 1076 1220 = de la guerre`), `1548 = man`, and `1474 = it` (attested 12× in Cyphersolver's own `pairs*.tsv` & `heldout.tsv`, incl. `260 h11` `1242 1045 1639 1474 = prendroit`); plus all 5 of our Swedish filler values (`1621=ho`, `1106=pe`, `1507=pu`, `1415=me`, `1481=st`) independently match Cyphersolver's own `key.tsv` margin notes 5 for 5.
- **Full Audit Ledger & Plates:** [`../../early_modern_wave2/data/results_constantinople_1740.json`](../../early_modern_wave2/data/results_constantinople_1740.json) · [`../../early_modern_wave2/plates/id1771_constantinople_1739_288_L_art1.jpg`](../../early_modern_wave2/plates/id1771_constantinople_1739_288_L_art1.jpg) · [`../../early_modern_wave2/plates/id1771_constantinople_1739_115_R_bare.jpg`](../../early_modern_wave2/plates/id1771_constantinople_1739_115_R_bare.jpg).

## System 1 — Blind Crack of 1739 Secret Swedish–Ottoman Defensive Alliance (`R0003582_00288_L` & `00293_LR`)
### Reconstructed 22-Letter Reversed-Block Key Table
| 2-Digit Code | Latin Letter |
| :--- | :--- |
| `10` | `F` |
| `11` | `E` |
| `12` | `D` |
| `13` | `C` |
| `14` | `B` |
| `15` | `A` |
| `16` | `G` |
| `17` | `H` |
| `18` | `I` |
| `19` | `K` |
| `20` | `L` |
| `21` | `X` |
| `22` | `U` |
| `23` | `T` |
| `24` | `S` |
| `25` | `R` |
| `26` | `Q` |
| `27` | `P` |
| `28` | `O` |
| `29` | `N` |
| `30` | `M` |
| `40` | `Z` |

### Folio `R0003582_00288_L` (Article 1 — `318/318` = `100.0%`, `z = +14.82σ`)
- **Coherent Latin Plaintext:** Articulos sequentes concludere statuimus. ART: PRIMUS. Inter Ser: et Potent: Regem Fridericum, Regnumque Sueciae, et Ser: ac Potent: Sultan Mahmoud Kan, Imperatorem Turcarum, atque Praefulgidam Portam Ottomannicam, amicitia, quae huiusque fuit, vere, constanter et perpetuo continuabitur. Itaque promittunt Ser: confoederatae ambae partes sincere et firmiter se cordi semper curaeque...
- **English Translation:** *"We have resolved to conclude the following articles. ARTICLE FIRST: Between the Most Serene and Mighty King Frederick and the Kingdom of Sweden, and the Most Serene and Mighty Sultan Mahmud Khan, Emperor of the Turks, and the Sublime Ottoman Porte, the friendship which has existed hitherto shall be truly, constantly, and perpetually continued. Therefore both Most Serene allied parties sincerely and firmly promise always to hold at heart and in care..."*
- **Unedited Literal Lines:**
```text
ARTICULOS SEQUENTES CONCLU
DERE STATUIMUS ART PRIMUS
INTER SER ET POTENT REGEM FRI
DERICUM REGNUMQUE SUECIAE ET
SER AC POTENT SULTAN MAHMO
UD KAN IMPERATOREM TURCA
RUM ATQUE PRAEFULGIDAM
PORTAM OTTOMANNICAM AMI
CITIA QUAE HUIUSQUE FUIT
UERE CONSTANTER ET PERPETUO
CONTINUABITUR ITAQUE PRO
MITTUNT SER CONFOEDERATAE
AMBAE PARTES SINCERE ET FIRMI
TER SE CORDISEMPER CURAEQUE
```

### Folio `R0003582_00293_LR` (Closing Ratification & Signature Clause — `678/678` = `100.0%`, `z = +19.94σ`)
- **Coherent Latin Plaintext:** ...[ii]demque immunitatibus fruantur. Huius initi foederis tractatus, capitulationis et ratificationis intra quatuor menses, aut citius Constantinopoli fieri permutationem, atque huius defensivi foederis tractatum, Imperio Russiae amicabiliter significare spondemus. In quorum maiorem fidem, Nos infrascripti Serenis: Regis Sueciae ad Praefulgidam Portam Ablegati Extraordinarii ac Plenipotentiarii iuxta plenam facultatem nostram, sigillum et subscriptionem nostram, apposuimus, et contra exemplare Turcico idiomate, scriptum et a Magnifico et Exellentissimo Imperii Ottomannici Supremo Viezirio virtute plenae pro munere suo facultatis subscriptum et sigillatum permutavimus et Praefulgidae Portae Ottomannicae Ministris tradidimus ./. Constantinopoli die ...... mensis Decembris Anno Salvatoris . 1739.
- **English Translation:** *"...and enjoy the same immunities. We pledge that the exchange of ratifications of this concluded treaty of alliance and capitulation shall take place at Constantinople within four months, or sooner, and to amicably notify the Russian Empire of this treaty of defensive alliance. In greater witness whereof, we the undersigned Envoys Extraordinary and Plenipotentiaries of the Most Serene King of Sweden to the Sublime Porte, in accordance with our full powers, have affixed our seal and signature..."*

## System 2 — `Code 1` (`1000–1750`, 225-Entry Swedish/French Nomenclator)
### Open Postscript (`R0003582_00263` + `00264_L`, `23 Nov / 4 Dec 1739`, `283` tokens, `z = +8.18σ` & `+14.92σ`)
- **Coherent Swedish Plaintext (amended `1220=e` → `månge`, `borde`; `1084=ci` → `provincier`; `264L` pos 10 `1624` flagged as probable clerk slip for `ku`):** P:S: d. 23 Nov / 4 Dec: Kom Portens Drogueman til oss och sade sig hafwa få[tt] in commissis af StorVizir och Reis Effendin at förfråga sig [angående] antalet af troupperna, som... [hwar]dera af höga contrahenterna [1624=ble? / kunde] komma at stipuleras uti den defensive alliance. at dem tycktes, det totis viribus terra marique, war alt för generelt [och at det kunde] med tiden gifwa anledning til månge chicaner [och at det] syntes dem bättre och säkrare at utnämna et wist antal så af skepp som manskap. Wÿ öfwertygade honom, med många skäl at det war omöjeligt, at stipulera en wiss nummer, [emedan som] den borde proportioneras emot fiendens force, at denna alliance war skiljaktig ifrån den uti [hwilken] Potentater utfästa sig at sända [hwar] annan hielp utom deras provincier, då man...
- **English Translation:** *"P.S. 23 Nov / 4 Dec: The Porte's Dragoman came to us and said he had been commissioned by the Grand Vizier and Reis Effendi to inquire concerning the number of troops which each of the high contracting parties might stipulate in the defensive alliance; that `totis viribus terra marique` ('with all forces by land and sea') seemed to them far too general and might in time give rise to many legalistic quibbles, and that it seemed better and safer to specify a fixed number of both ships and men. We convinced him with many arguments that it was impossible to stipulate a fixed number, since it must be proportioned against the enemy's force, and that this alliance differed from..."*

### Bare Folio `R0003582_00115_R` (Ibrahim Müteferrika Plague Dispatch — `147` tokens, `z = +13.70σ`)
- **Coherent Swedish Plaintext:** ...ordres. Han rådde honom til at ofta infinna sig wid Porten, dock utan at importunera StorVizir, som han wiste wara mycket wäl inclinerad för oss. Wår Ibraim Ef[fendi] hade haft [åtskillige pestaccidenter i sitt hus, och derföre hade wÿ ej tordts haft något umgänge med honom eller] emplojera honom; [Men sedan wÿ fingo höra, at] StorVizir hade befalt honom at, efter trouppernes betalning[, som nu giordes] wid Porten, infinna hwardag hos honom, [sände wÿ wår Drogueman til honom] at berätta huru det stod til med wåre affairer[, på det] han måtta...
- **English Translation:** *"...orders. He advised him to attend frequently at the Porte, though without importuning the Grand Vizier, whom he knew to be very well inclined toward us. Our Ibrahim Effendi [Ibrahim Müteferrika, founder of the first Ottoman printing press] had suffered several plague incidents in his house, and therefore we had not dared have any contact with him or employ him; but once we heard that the Grand Vizier had ordered him, after the payment of the troops now taking place at the Porte, to attend upon him daily, we sent our Dragoman to him to relate how..."*

## System 3 — `Code 2` (`1000–1900`, Late 1740 Bare Dispatch `R0003582_00470R–471L`, `z = +10.01σ` & `+6.12σ`)
- **Coherent Swedish Plaintext:** [icke allena] de instructioner som bem: Ambassadeur lärer få här om ifrån [1251 1221 hof], [utan och 1405 1067 1023 hofwets] dessein [och] conduite härutinnan [samt] de instructioner, som [Eders Kongl: Maj:t i nåder behagar för oss låta utfärda, på hwilka 1396] omständigheter Porten i framtiden alldeles lärer reglera dess conduite. [Wÿ framhärda med diupaste Soumission till dödsstunden ... Constantinopel d. 29 Nov / 10 Dec 1740. C.F.v. Höpken, E. Carlson]
- **English Translation:** *"[not only] the instructions which the said Ambassador will receive concerning this from [1251 1221] Court, [but also] the design [and] conduct of [1405 1067 1023] Court herein, [as well as] the instructions which His Royal Majesty graciously pleases to issue for us, upon which [1396] circumstances the Porte will in the future wholly regulate its conduct."*

*(Complete 225-entry `Code 1` table, `Code 2` table, and exact raw numeric token arrays for every folio are archived in [`../../early_modern_wave2/data/results_constantinople_1740.json`](../../early_modern_wave2/data/results_constantinople_1740.json).)*
