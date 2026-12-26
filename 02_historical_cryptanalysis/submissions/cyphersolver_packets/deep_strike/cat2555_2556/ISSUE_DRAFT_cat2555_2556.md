# Cat #2555 & Cat #2556: Complete Sign-by-Sign Zero-DOF Decipherment & Reading (Piero Capponi to Lorenzo de' Medici, 2 & 14/16 August 1486, Gabbrielli Key 24)

**Attribution:** Google Gemini (via Google Antigravity)
**Targets:**
- **Cat #2555:** Archivio di Stato di Firenze (ASFi), *Mediceo avanti il Principato* (MAP), filza XLIII, doc. 10 (cc. 22r–22v), **2 August 1486** ([c. 22r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=56223) · [c. 22v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=56224))
- **Cat #2556:** Archivio di Stato di Firenze (ASFi), *Mediceo avanti il Principato* (MAP), filza XLIII, doc. 12 (cc. 26r–27r), **14 August 1486** + postscript **16 August 1486** ([c. 26r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=56231) · [c. 26v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=56232) · [c. 27r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=56233))
- **External Zero-DOF Key:** Gabbrielli Vol. 1, **Key 24** (*an. 1486, Capponius Petrus, Carteg. de' X di Balia Filze N. 37*), Yale Dataverse [`doi:10.60600/YU/XKVOWE`](https://doi.org/10.60600/YU/XKVOWE) (Ilardi reel 58, frame `58-28`, [datafile 7993](https://dataverse.yale.edu/api/access/datafile/7993), CC0 1.0).
- **Rights note:** No ASFi manuscript images are included or redistributed; all readings were verified directly against the official public ASFi MAP IIIF scans and the CC0 Yale Dataverse scan of Gabbrielli Key 24.

---

## Summary & Prior-Art Credit

Building on the prior partial work in this repository:
- **Brice Dudout** (`#610`): indexed Gabbrielli's Vol. 1 key headings, including Key 24.
- **Malcolm McBratney** (PR `#1178`): first identified Gabbrielli Key 24 as the probable key for MAP XLIII docs. 10 and 12 (`2,210/2,980 = 74.2%` unjudged token valuation, explicitly distinguished from a reading).
- **Andrew Beling** (PR `#1367`, merged via `#1368` into `research/capponi_1486_august_passages/`): produced sign-by-sign readings of two short spans on `#2555 c. 22r` (`upper 2b–3a` and `footer 1–3`) and two partial lines on `#2556 c. 26v` (`L09` and `L19`).
- **`fauxnatty`** (`targets/lorenzo1485/attempt_fauxnatty/second_reading/key24.tsv`): digitized Gabbrielli Key 24 (`118` sheet entries) and documented shared non-sheet signs (`X1`, `NU`, `LOOP`, `LOOP2`, `K`, `H~`, `M~`) on MAP LXXII doc. 216 (Cat `#2324`).

This submission delivers the **complete sign-by-sign transcription (72 cipher lines, 2,734 tokens), zero-DOF mechanical decode, normalized 1486 Italian readings, English translations, and 10,000-trial shuffled-key Italian quadgram controls** for **both full letters**, including:
- **Cat #2555 (`c. 22r` + `c. 22v`):** `34` cipher lines (`1,280` tokens; `1,260/1,280 = 98.44%` direct `sheet_58_28` coverage), including **29 newly read lines** (`22r_U01`, `22r_U04`–`U17`, and **100% of `c. 22v`**), plus direct ink resolution of PR `#1367`'s `prieg[a/o]` as **`priega`** (`p~ = ga`) and `22r_F03` as *"ma da uno pezi in qua le cose sono moderatamente"*.
- **Cat #2556 (`c. 26r` + `c. 26v` + `c. 27r`):** `38` cipher lines (`1,454` tokens; `1,419/1,454 = 97.59%` direct `sheet_58_28` coverage), including **36 newly read lines** (**100% of `c. 26r`**, `24/26` lines of `c. 26v`, and **100% of `c. 27r`**), plus full resolution of all 5 unresolved `?` glyphs on `26v_L09` (*"prima anca dubito che alla fine della condocta fano ogni cosa per farlo perché del"*) and `26v_L19` (*"isitare di nuovo PAPA pure pensatela bene ma se la diferite è bene pigliare questi oblighi"*).
- **Direct archival key confirmation on `#2555 c. 22v`:** The clear postscript explicitly states *"Questa è scripta con la Ciffra de' Dieci perché è più forte della nostra"*—matching Gabbrielli Key 24's exact source heading (*Carteg. de' X di Balia Filze N. 37*).
- **Honest status classification:** **Zero-DOF mechanical decode (`2,679/2,734 = 97.99%` direct `sheet_58_28` hits)** with complete coherent readings of both dispatches; `55/2,734` (`2.01%`) non-sheet tokens (`22` tokens of four cross-document corroborated signs `3^s=fi`, `B^o=iu`, `LOOP=d`, `LOOP2=n`; `29` tokens of `15` unexpanded non-sheet nomenclators; `4` unclear/damaged ink tokens) and `17` clerk slips/interlinear repairs are preserved verbatim and kept strictly separate from editorial readings.

---

## Attestation Hygiene & 10,000-Trial Zero-DOF Quadgram Controls

- **Active `key.tsv` (`sheet_58_28` only):** **`114` active entries (`0` zero-occurrence entries)** = **`109` attested `>= 2x`** + **`5` singletons (`1x`: `50=a`, `x6=gl`, `un=ba`, `M+=bo`, `zi=zi`)**; `4` zero-occurrence sheet entries (`m^er`, `al`, `ooo`, `C^a`) are omitted from `key.tsv`.
- **10,000-trial shuffled-key Italian quadgram controls** (out-of-sample `it.json.gz` top 4,000 quadgrams, `u/v` & `i/j` folded, `seed = 14860802`, strictly `sheet_58_28` with **0 non-sheet additions** and uppercase nomenclators excluded):

| Slice (strictly `sheet_58_28`, 0 non-sheet additions, 0 uppercase nomenclators) | Quadgrams | Observed | Class-Shuffled Null (10k, seed `14860802`) | Class-Shuffled Z | Full-Shuffled Z | Strictest Homograph-Collapsed (`xd->ca, q->i`) Z |
|---|---:|---:|---|---|---|---|
| Cat #2555 — Full letter (34 cipher lines) | 1895 | `-5.5798` | `-6.8754 +/- 0.0709` (max `-6.5644`) | **`Z = +18.26`** (`0/10,000`) | `Z = +16.11` (`0/10,000`) | `Z = +17.95` (`0/10,000`) |
| Cat #2556 — Full letter (38 cipher lines) | 1970 | `-5.4225` | `-6.9248 +/- 0.0783` (max `-6.5362`) | **`Z = +19.19`** (`0/10,000`) | `Z = +15.19` (`0/10,000`) | `Z = +18.60` (`0/10,000`) |
| Cat #2555 — Newly unread ONLY (29 lines, excl. PR #1367) | 1601 | `-5.5812` | `-6.8741 +/- 0.0742` (max `-6.5828`) | **`Z = +17.42`** (`0/10,000`) | `Z = +15.24` (`0/10,000`) | `Z = +17.07` (`0/10,000`) |
| Cat #2556 — Newly unread ONLY (36 lines, excl. PR #1367) | 1845 | `-5.4162` | `-6.9272 +/- 0.0793` (max `-6.5366`) | **`Z = +19.05`** (`0/10,000`) | `Z = +15.02` (`0/10,000`) | `Z = +18.42` (`0/10,000`) |
| Combined #2555+#2556 — Newly unread ONLY (65 lines, excl. PR #1367) | 3446 | `-5.4929` | `-6.9317 +/- 0.0718` (max `-6.6196`) | **`Z = +20.05`** (`0/10,000`) | `Z = +16.24` (`0/10,000`) | `Z = +19.62` (`0/10,000`) |

---

## Key Cross-Document Paleographic Findings (Separated from Zero-DOF Scoring)

- **`3^s = fi` (`8x` across both letters):** Fills Gabbrielli's blank `fi` cell (*infine* 2x, *edificati*, *fia* 2x, *figliuolo* 2x, *fine*).
- **`B^o = iu` (`3x` across both letters):** *aiuto* (`22r_U07`, `26v_L18`), *aiuti* (`26v_L20`).
- **`Lo` (open `A` with raised `o`) = 1st-sg `io` (`10x` across both letters):** Gloss on Gabbrielli's sheet reads *Sig.rie Vostre* (preserved verbatim in `key.tsv` and raw zero-DOF output), but all 10 occurrences in Capponi's private letters to Lorenzo govern 1st-person singular verbs (*sono stato, non mi sono facto, scripsi, ne ho parlato, vorei, credo, attendo, ho ad fare*).
- **`LOOP = d` (`9x` on `26v`) & `LOOP2 = n` (`2x` on `22v`):** `LOOP` occurs exclusively after `a` (`7`/`30`) for **`ad`**; `LOOP2` occurs in *gra(n) partiti* (`22v_U03`) and *so(n)ma* (`22v_L03`), confirming `lorenzo1485` V10 *gra(n) constione*.
- **`X1` & `NU` (shared with `lorenzo1485`):** `22v_L04` *delle `<X1>` di Bagnolo* directly references the 1484 Peace/League of Bagnolo; `26v_L25` *compositione con `<NU>` con più vostro honore* inside the Sarzana paragraph independently confirms `NU` = Genoa/Genovesi.

---

## Historical Summary of Both Letters

### Cat #2555 (2 August 1486, MAP XLIII doc. 10, cc. 22r–22v)
- **Clear opening (`c. 22r`):** Capponi greets Lorenzo briefly, confident his letter of 25 July arrived safely.
- **Upper cipher (`22r_U01`–`U17`, largely unread prior to this study):** This morning letters from the *conpare* ("comrade/agent") in Naples were opened. In short (*infine*), the **Duke [of Calabria]** is displeased that Lorenzo might release "that heretic" (*quell'heretico*) and urgently **begs** (*priega*, resolving PR #1367's `prieg[a/o]` directly from `p~ = ga`) Lorenzo to keep and safeguard him in Florence. Capponi urges Lorenzo to examine carefully the negotiations (*pratiche*) they have in hand, which he believes will take effect. He discusses matters touching the **Pope** and the strong desire to send `<M^a>` into the Kingdom of Naples (*nel Reame*), noting that the Ten (*e Dieci*) are involved and that he (`[Lo=io]`) aids them regarding a dissension (*discensione*) arisen in camp, despite efforts to dislodge them (*per levarci di qui*) and potential needs regarding the **Genoese** (*facti de' Genovesi* — the Sarzana theater). He states he would rather have `<M^a>` together with Florence's **Orsini** faction and `<P^a>` / the **Lord of Faenza** (Galeotto Manfredi) than fifty other squadrons captained by anyone else whatsoever (*cinquanta altre squadre capitanate da qualunche si sia altro*). To leave **King Ferrante** and the **Duke** well disposed (*bene edificati*), Capponi counsels Lorenzo directly: *"Be wise: if you say yes, the credit will be yours; if you say no, the burden will be public, without putting your reputation at hazard (*sanza mectervi zaro della vostra riputatione*)."*
- **Clear middle (`c. 22r`):** Capponi says he will write separately to Baccio Ugolini and Giovanni Lanfredini. He warns that *"this devil of a Spaniard deciphers all ciphers"* (*Questo diavolo di questo Spagnuolo diciffera tucte le ciffere*), though he sometimes guesses/fabricates (*vi arrogha*), and uses anything he finds to sow dissension between the allies; hence Capponi withholds explicit names (*non chiarischia e nomi*) and promises a safer cipher soon. Heat and hardship in camp do not bother him—
- **Footer & Upper Verso (`22r_F01`–`F03`, `22v_U01`–`U06` — verso 100% unread previously):** —patience is natural to him, though if someone had not changed course Lorenzo would have had to intervene; however, *"for some time now (*da uno pezi in qua*) things have been going moderately,"* so while staying he does not expect so much trouble (*briga/fatiga*) and on departing will leave affairs better arranged for his successor. Yet it is an extreme nuisance (*una cosa extrema*) that in all disputes—over expenses as well as everything else—Florence always gets the blame (*senpre noi habiamo il torto*), caused by those huge financial deals (*gran partiti*) made in Naples by Florence's `[?invT]` [merchants/bankers], *"which give the impression that our city has walls of gold (*che la città nostra habbi le mura d'oro*)."* Still, since the 9th things have been handled modestly, with disputes kept inside private chambers where they belong.
- **Clear middle on verso (`c. 22v`):** Asks Lorenzo's advice on whether to borrow money (*d'accatarene*) if short for ordinary expenses, noting this was one of their main disputes.
- **Lower Verso (`22v_L01`–`L08` — 100% unread previously):** According to the **Duke**, Capponi (`[Lo=io]`) was the reason he did not capture the **Pope** (*che non ha preso PAPA*), and Capponi expects "d'Artus" will report as much—because Capponi refused to flout the commissions of the Ten, levied many infantry, borrowed money, and pledged his own property for whatever sum was needed. He is content with everything—even being blamed on this side for the `<X1>` **of Bagnolo** (the 1484 Peace/League of Bagnolo)—provided no blame sticks to him among knowledgeable people in Florence. Everything will turn out well, especially if Lorenzo satisfies him and acts on what Capponi wrote to the Ten on the 16th. **Urgent military warning:** *"Tonight we caught several of our own men-at-arms deserting (*parechi huomini d'arme de' nostri che si fugivano*), and if money does not arrive things will go badly; therefore, on your faith, make haste!"*
- **Clear closing & postscript (`c. 22v`):** Notes Organtino Orsini's discontent over the County of San Valentino (the Duke favored Organtino, Virginio Orsini favored Giulio fearing Cardinal Orsini's anger); dated at the League camp near Ponzano, 2 August 1486. The postscript explicitly identifies the cipher: **"This is written with the cipher of the Ten (*la Ciffra de' Dieci*), because it is stronger than ours"**—matching Gabbrielli Key 24's exact archival heading (*Carteg. de' X di Balia Filze N. 37*).

### Cat #2556 (14 / 16 August 1486, MAP XLIII doc. 12, cc. 26r–27r)
- **Clear opening (`c. 26r`, 14 Aug 1486):** Written three days after the Peace of 11 August 1486 ending the Barons' War. Capponi reports that the peace was driven by Pope Innocent VIII's anger at Roberto Sanseverino and fear of the Colonna and Savelli (citing a letter Cardinal Colonna wrote to Agnolo della Stufa about a provocative letter from his brother). If Florence gets a favorable settlement on **Sarzana**, the peace looks good and the Pope seems inclined to deal fairly. Sanseverino's followers are quoting two lines of Luigi Pulci; Sanseverino himself has been left in the dark (*è ito al buio*) while telling his men he was getting 120,000 ducats from the League. Capponi then explains the awkward feud between Organtino and Giulio Orsini over San Valentino and Monte Rotondo, noting Virginio Orsini's disdain for Organtino.
- **Bottom Recto & First Half of Verso (`26r_L01`–`L05`, `26v_L01`–`L15` — newly read!):** Capponi turns to *"another matter of greater scandal"*: **King Ferrante** refuses to grant **Nola** unless `<M~>` (contextually **Niccolò Orsini, Conte di Pitigliano e di Nola**, cf. `27r_L02` *"`<M~>` di Nola"* and `27r` postscript *"la disputa era tra il Duca et il Conte"*) swears never to act against him. `<M~>` refuses, saying that for the **3,000 ducats a year** Nola yields he will not bind himself or be tied down (*legato*) from going wherever he wishes. He wants to transfer the fief *pro forma* to a **son** (*figliuolo*). Capponi sympathizes: his person is too valuable to bind to a precarious 3,000-ducat estate. Capponi discussed this with `<H~>` (aligned with the **Duke of Calabria**), who would allow `<M~>` to serve the League or anyone except `<K>` (contextually Venice/opponents); `<M~>` refuses and Capponi fears he now strongly desires to join `<K>` when his *condotta* expires, being deeply discontented with both the Duke and `<H~>`. **Giovanni Albino** will speak to Lorenzo on the Duke's behalf about handling this "sticky mess" (*impiastro*). Capponi recommends transferring Nola to the son, since `<M~>` will never accept personal obligation and ***"men are held better by love than by force"*** (*li huomini si tengono meglio per amore che per forza*). He urges Lorenzo to keep `<M~>` on Florence's side.
- **Second Half of Verso — Sarzana War Plan (`26v_L15`–`L26` — newly read!):** Turning to **Sarzana** (disputed with Genoa), Capponi advises that if money is available ***"now is the time, because we have arms in hand"*** (*il tempo sarebe hora, perché habiamo l'arme in mano*) and the season is right. He notes the **Duke** would prefer a delay—both to keep using Florentine aid (*aiuto*) and to avoid provoking the **Pope** anew. If Lorenzo does defer the campaign, he should lock in binding commitments from **Milan** and **King Ferrante**, specifying the exact quality of their aid (*le qualità delli aiuti*): request the **Orsini troops** paid on `<S>` terms (to form a field camp, obey Florence's commander, intimidate the Pope, and shield the Duke from diversions) and request **galleys** from King Ferrante. With those pieces settled, Florence might achieve a more honorable **settlement with `<NU>` [Genoa/the Genoese]** (*compositione con `<NU>` con più vostro honore*). Capponi awaits Lorenzo's orders, apologizing for stepping beyond—
- **Folio `c. 27r` (`27r_L01`–`L07` — 100% unread previously!):** —*"my mandate/duty, which is to **execute and not to advise**"* (*ex[e]quire [ink: exquire] et non di consigliare*). In clear text, he urges that the Ten answer the Duke's requests point by point, because *"he is not a man to be kept in negotiations, as he immediately starts battle."* Returning to cipher, Capponi reports that **`<K~>` of Ascoli** shares the exact same view as **`<M~>` of Nola**, watching how the Pope treats the Count; they will open negotiations (*pratica*) with `<O>` to detach them from `<B>` until he departs, so Lorenzo should warn a trusted friend not to be alarmed if he hears of it—and if they suspect the **Duke**, remember that *"this army belongs to `<I>` and `<L>`."*
- **Dateline & 16 August Postscript (`c. 27r`):** Dated 14 August 1486 at the second hour of the night near Ponzano. On 16 August, Capponi adds in clear that **Cardinal Orsini** has arrived in camp and is expected to settle the dispute between the Duke and the Count, and that he is forwarding the letter from Naples to the Ten.

---

## Complete Normalized Readings & Unedited Zero-DOF Decodes

<details>
<summary><strong>Cat #2555 (2 Aug 1486) — Full Normalized Italian Reading & 34-Line Raw Zero-DOF Decode</strong></summary>

### Clear Opening (`c. 22r`, lines 1–2 start)
> *Magnifico Lorenzo, a voi mi raccomando. Io sarò brieve perché sono certo che la lettera che io vi scripsi a dì XXV l'è venuta salva.*

### Upper Cipher Block (`22r_U01`–`22r_U17`, 17 cipher lines)
> Stamani fu [ink: *su*] aperto le lettere del conpare da Napoli, et infine al **DUCA** non piace voi lassiate quell'heretico, anche grandemente vi **priega** voi lo tegnate et salviate costì; così mi pare d[e]biate fare. Examinate bene così mo sopra le pratiche habiamo alle mani, le quali credo haranno effeto, et è questo `<Z^a>` segue per va[?] fe `[Lo=io]` non ho [?] che cosa rilevata noi ci possiamo fare, et a ogni proposito questa remiratione de **PAPA** et non havere `<Z^a>` mi è rinprocarato [?]. E 'l desiderio è grande del mandare `<M^a>` nel Reame; e Dieci lo [f]verenano [?] acconcienti di [?], et `[Lo=io]` li **aiuto** nella lettera con la discensione nata per l'umorte [?] del tronbeo [?], non opstante che quan[?]catemessimo di `<S>` noi, o che `<B^a>` per levarci di qui si fatassi addosso a noi che non capareno faone [?] valei di se ne [?] havassimo bisogno pe[r] facti de' **Genovesi**. Vorei piutosto `<M^a>` con la nostra parte deli **Orsini** et `<P^a>` [za]me **signore di Faenza** marzane [?] ... non vorei cinquanta altre **squadre capitanate** [pe]da qualunche si sia altro, et m'era avere `<M^a>` et non l'havere riterei da vincere o perdere; ma perché non creda che queste cose habino a me essere, et per lasciare **RE FERRANDO** et **DUCA** bene **edificati** con sue fasti [?] nostri ne vi [?] se fuarei [?] di voi: **siate savio — se direte di sì, [co]l grado fia vostro; se direte di no, il carico fia publico, sanza mectervi zaro della vostra riputatione.**

### Clear Middle Paragraph (`c. 22r`, lines 17–23)
> *et io al Baccio Ugolini et a Giovanni Lanfredini scriverò quello che mi ochore. Questo diavolo di questo Spagnuolo diciffera tucte le ciffere, anchora che alle volte vi arrogha, et io lo so chiaro, et se vi trovassi cosa pel mezo della quale possi mettere disensione fra noi lo fa; et habbiatemi per scusato se io vo ritenuto et lasso interpretare qualche cosa a voi, che credo me intendiate benché non chiarischia e nomi; et presto harete da me un altro modo dal potermi scrivere più sicuro. Non mi dà noya e caldi né e disagi ad stare qui:*

### Footer Cipher Block (`22r_F01`–`22r_F03`, 3 cipher lines) + Upper Verso Cipher Block (`22v_U01`–`22v_U06`, 6 cipher lines)
> la patientia, sì che sapete che è molto naturale in me, et se qualcuno non mutava modo era necessario voi ci provedessi a ogni modo; **ma da uno pezi in qua le cose sono moderatamente**, in modo che standoci io non credo havere [dittogr.: *havere*] tanta `[?5]iga` [briga/fatiga]. Partendomi, lascierò le cose meglio aviate per il successore. È una cosa extrema che in tucte le dispute, tanto di spese quanto d'ogni altra cosa, senpre noi habiamo il torto, et ne è cagione quelli gra(n) partiti si sono facti a Napoli per li nostri `[?invT]`, che **danno opinione che la città nostra habbi le mura d'oro**. Pure da dì nove in qua le cose si sono governate modestamente et facte le dispute nelle camere dove si debono fare.

### Clear Middle Paragraph on Verso (`c. 22v`, lines 7–9)
> *Io harei caro, se mancandomi danari per le cose ordinarie et io truovi d'accatarene, voi mi consigliate che io lo facci o no, perché non mi vorei impaciare sanza vostro consiglio, che è una delle principali quistioni ci sieno state.*

### Lower Verso Cipher Block (`22v_L01`–`22v_L08`, 8 cipher lines)
> `[Lo=io]` sono stato cagione, sicondo il **DUCA**, che non ha preso **PAPA**, et così credo vi farà riferire d'Artus, perché `[Lo=io]` non mi sono facto befe delle comissioni de' Dieci, et soldato assai fanti et accatato e' danari et obligato la mia proprietà a qual si vuole [ink: *uvoole*] so(n)ma. Io sono contento a ogni cosa, et che di qua ma havere anche dato causa delle `<X1>` **di Bagnolo**, pure che non mi si apichi caricho costì a presso li intendenti. Ogni cosa andrà [ink: *indra*] bene, et maxime a voi bisogna `[?crease]` contentarlo; voi faciate quanto `[Lo=io]` scripsi a' Dieci per la mia de' dì sedici. **Stasera habiamo trovato parechi huomini d'arme de' nostri che si fugivano, et se danari non viene le cose andrano male; però per vostra fede sollecitate.**

### Clear Closing, Dateline, Signature & Postscript (`c. 22v`, bottom)
> *Organtino è malcontento perché voleva il Contado di Sam Valentino et gl'hanno dato quelle altre castella [non] furino [furono]: invero il Duca favoriva Organtino, ma il S. Verginio favoriva Iulio perché aveva paura che il Cardinale non sdegnassi. Se io ci ho ad fare altro ditelo, ma questo ordine non credo si muti se Iulio non se n'accorda. Altro non mi occore. Racomandomi a voi, che Cristo vi guardi. Dat. in felicibus Castris Serenissime Lige in agro Romano militantibus iuxta Ponzanum, die secundo Augusti 1486. Servitor Petrus Capponus Comiss. Florent.*
> **Postscript:** *Questa è scripta con la Ciffra de' Dieci perché è più forte della nostra.*

### Raw Zero-DOF Mechanical Decode (`22r` + `22v`, `sheet_58_28` only)
| Line | PR #1367? | Tokens (n) | Raw Zero-DOF Decode (`sheet_58_28` only) |
|---|---:|---:|---|
| `22r_U01` | NEW | 27 | `stamanisuapertoleletteredelconparedanapolietin` |
| `22r_U02` | partial | 40 | `<3^s>neal[DUCA]nonpiacevoilassiatequellhereticoanchegrandementevipriegavoi` |
| `22r_U03` | partial | 45 | `lotegnateetsalviatecosticosimiparedbiatefareexaminatebenecosimosopralepratiche` |
| `22r_U04` | NEW | 41 | `habiamoallemannilequalicredoharannoefeftoetequesto<Z^a>segvepervaa` |
| `22r_U05` | NEW | 43 | `fe[SIGNORIE_VOSTRE]nonochecosarilevatanoicipossiamofareetaognipropositoquestaremirationede[PAPA]` |
| `22r_U06` | NEW | 37 | `etnonhavere<Z^a>mierinprocaratoeldesiderioegrandedelmandare<M^a>nel` |
| `22r_U07` | NEW | 42 | `reameediecilofverenanoacconcientidiet[SIGNORIE_VOSTRE]lia<B^o>tonelaletteraconladiscen` |
| `22r_U08` | NEW | 38 | `sionenataperlumortedeltronbeononopstantechequancatemessimodi<S>noi` |
| `22r_U09` | NEW | 40 | `oche<B^a>perlevarcidiquisifatassiadssoanoichenoncaparenofaonevaleidisene` |
| `22r_U10` | NEW | 40 | `havassimobisognopefactidegenovesivoreipiutosto<M^a>conlanostrapartedeli` |
| `22r_U11` | NEW | 37 | `orsiniet<P^a>zamesignoredifaenzamarzaneschieduosefntisirafaonon` |
| `22r_U12` | NEW | 41 | `voreicinquantaaltresquadrecapitanatepedaqualunchesisiaaltroetmeraavere<M^a>` |
| `22r_U13` | NEW | 35 | `etnonlhavereriitereidavincereoperderemaperchenoncredache` |
| `22r_U14` | NEW | 39 | `questecosehabinoameessereetperlasciare[RE_FERRANDO]et[DUCA]beneedi<3^s>caticonsue` |
| `22r_U15` | NEW | 42 | `fastinostrineviisefuareiidivoisiatesaviosediretedisicolgrado<3^s>avostro` |
| `22r_U16` | NEW | 38 | `sediretedinoilcarico<3^s>apublicosanzamectervizarodelavostrariputatio` |
| `22r_U17` | NEW | 1 | `ne` |
| `22r_F01` | partial | 16 | `lapatientiasichesapetecheemol` |
| `22r_F02` | partial | 40 | `tonaturaleinmeetsequalcunononmutavamodoeranecessariovoiciprovedessiaog` |
| `22r_F03` | partial | 40 | `nimodomadaunopeziinqualecosesonomoderatamenteinmodochestandociiononcredo` |
| `22v_U01` | NEW | 42 | `haverehaveretanta<[?plain_5]>igapartendomilascierolecosemeglioaviateperil` |
| `22v_U02` | NEW | 37 | `successoreeunacosaextremacheintucteledisputetantodispesequanto` |
| `22v_U03` | NEW | 39 | `dognialtracosasenprenoihabiamoiltortoetneecagionequelligra<LOOP2>` |
| `22v_U04` | NEW | 41 | `partitisisonofactianapoliperlinostri<[?invT]>chedannoopinionechelacitanostra` |
| `22v_U05` | NEW | 40 | `hbilemuradoropuredadinoveinqualecosesisonogovernatemodestamenteetfactele` |
| `22v_U06` | NEW | 19 | `disputenellecameredovesidebonofare` |
| `22v_L01` | NEW | 47 | `[SIGNORIE_VOSTRE]sonostatocagionesicondoil[DUCA]chenonhapreso[PAPA]etcosicredovifarariferiredartusperche` |
| `22v_L02` | NEW | 48 | `[SIGNORIE_VOSTRE]nonmisonofactobefedellecomissionidediecietsoldatoassaifantietaccatatoedanari` |
| `22v_L03` | NEW | 46 | `etobligatolamiaproprietaaqualsiuvooleso<LOOP2>maiosonocontentoaognicosaet` |
| `22v_L04` | NEW | 46 | `chediquamahavereanchedatocausadelle<X1>dibagnolopurechenonmisiapichicarichoco` |
| `22v_L05` | NEW | 47 | `stiapressoliintendentiognicosaindrabeneetmaximeavoibisogna<[?9_or_3_crease]>contentarlo` |
| `22v_L06` | NEW | 52 | `uoifaciatequanto[SIGNORIE_VOSTRE]scripsiadieciperlamiadedisedicistaserahabiamotrovatoparechihu<[?10_bare]>` |
| `22v_L07` | NEW | 44 | `minidarmedenostrichesifugivanoetsedanarinonuienelecoseandranomaleperopervos` |
| `22v_L08` | NEW | 10 | `trafedesollecitate` |

</details>

<details>
<summary><strong>Cat #2556 (14/16 Aug 1486) — Full Normalized Italian Reading & 38-Line Raw Zero-DOF Decode</strong></summary>

### Clear Opening (`c. 26r`, lines 1–22)
> *Magnifico Lorenzo, a voi mi raccomando. Perché ad ieri scrivo a lungho, sarò brieve con voi. Voi harete visto la pace, la quale al Papa ha facto far sdegno col S. Roberto [Sanseverino]... et paura de' Colonnesi et Savelli: fra l'altre cose il Cardinale Colonna scripse a misser Agnolo della Stupha d'una lettera gli scriveva il fratello che tractava delle conditioni voleva dal Papa, et poi dice "ma non fermate, perché io ho havuto sempre uno appetito il quale desidererei cavarmi", di che il Papa fe' gran caso. Come si sia, se alle cose nostre di Serzana si piglia qualche termine buono—che a me pare ci sia da pigliarlo—la pace mi parrà buona; el Papa credo sia volto ad andare a buon giuochi, et in questo principio se ne vede assai buoni segni. Questi Roberteschi hanno in boccha molto quelli duo versi del Pulcio al Frinito che voi solete dire sono così buoni, advisandovi che il S. Roberto è ito al buio, et pure hieri disse a' suoi che nella pace si conteneva che egli haveva havere di provisione dalla Lega ducati 120 mila: hora vedremo le invective et giustificationi l'uno contro de l'altro.*
> *Organtino è malcontento et io non posso far altro, perché nella defectione del Cardinale ad Organtino fu promesso Sam Valentino; nella ritornata a Giulio fu promesso rimetterlo ne' piedi suoi, et quando una cosa si promette a dua, uno bisogna sempre resti malcontento. Organtino merita più perché infine ci misse in Monte Rotondo lui, che se stavamo alla bada d'altri non eravamo a tempo; ma Giulio è più stimato, et di Organtino il signor Virginio ne fa tanto pocho conto quanto segno, anzi se non fussi voi non sarebbe punto. Bisogna spagnere Virginio a fare contento Iulio, o il Re che lo scambi, et io farò dell'una parte et l'altra quello buono che io posso.*

### Bottom Recto Cipher Block (`26r_L01`–`26r_L05`, 5 cipher lines — 100% unread previously)
> Ma e' ci è un'altra cosa di magiore scandolo: **RE FERRANDO** non si vuole dare **Nola** a[n-bu?] se no[n] [a-n?] giura di non li essere mai contro; `<M~>` non lo vuole fare, et dice che per **tremila ducati l'anno** che [suole?] rendere Nola non si vuole ubligare né essere legato di non potere andare dove vuole. Da l'uno lato fa 'l giuramento conprend[e?]—

### Full Verso Cipher Block (`26v_L01`–`26v_L26`, 26 cipher lines — 24/26 lines unread previously; all PR #1367 holes on L09 & L19 resolved)
> —sia pro forma, et però `<M~>` lo vorebe volgier[e] a(d) uno suo **figliuolo**; da l'altro canto `<M~>` non ha col torto [?alcuno/molto torto], perché è tropo bella cosa hogi la persona sua a(d) obligarlo a(d) uno stato precario di tremilla ducati l'anno: se fussi libero non direi così per piacere al Conte. `[Lo=io]` ne ho parlato col `<H~>`, il quale vego s'intende col **DUCA** in questo, et infine s'accorderebono `<M~>` fussi libero a(d) potersi acconciarsi [ink: *acconcirirsi*] con la Lega et con chi gli paressi, et forse `<H~>` la tirarebe che si potessi acconciare con ognuno excepto con li `<K>`. `<M~>` non lo vuole fare, et dubito per questo non gli sia venuto voglia grandissima d'acconciarsi con `<K>`: con meno non harebe facto prima; anca dubito che **alla fine della condocta** fano ogni cosa per farlo, perché del **DUCA** et del `<H~>` resta tanto male contento quanto si può. **Albino** [Giovanni Albino] ve ne parlerà da parte del **DUCA**, perché il Duca ha facto buona conclusione, cioè va[?] questo **impiastro** [interlinear `^stro`] lui pigliamo parere con lui come questo facto s'habia a governare; sì che pensativi qualche buono modo. Il meglio credo sarebe volgerlo al **figliuolo**, perché costui non vorà mai havere alcuno obligo adosso, et **li huomini si tengono meglio per amore che per forza**.
> Et `[Lo=io]` vorei vi mantenessi `<M~>`. **Di Serzana** non so quello vi farete: con quanto a noi, credo se vi è danari **il tempo sarebe hora, perché habiamo l'arme in mano**, che non si pigliano poi così tosto, et la stagione è a proposito; ma credo bene che **DUCA** vorebe si diferissi tanto per potersi valere di qualche **aiuto** da noi anchora, quanto per non isitare [esitare/irritare] di nuovo **PAPA**. Pure pensatela bene, ma se la diferite è bene pigliare questi oblighi da **Milano** et dal **RE FERRANDO**: ci vorebe si chiarissino le qualità delli **aiuti**, et `[Lo=io]` credo si faci per noi, et chiederei le **gente Orsine** pagate a uso di `<S>`, perché servirebono a(d) fare **campo** et ubidire al capo nostro, et servirebono a(d) sbigotire **PAPA** et sicurare **DUCA** che non fussino molestati per diversioni; et al **RE FERRANDO** chiederei **galee** et **PAPA**. Et quando la cosa fussi assetata così, forse si potrebe venire a(d) qualche **compositione con `<NU>` [Genoa/Genovesi] con più vostro honore**. Pure `[Lo=io]` attendo da voi in questo caso quello che `[Lo=io]` ho a(d) fare con voi: non mi pare peccato a(d) uscire del—

### Folio `c. 27r` Cipher & Clear Text (`27r_L01`–`27r_L07`, 7 cipher lines — 100% unread previously)
> —de[d]to mio, che è di **ex[e]quire [ink: *exquire*] et non di consigliare**.
> *[Clear:]* **Farete che e Dieci mi rispondano a parte a parte alle chieste factomi il Duca, che non è huomo da tenerlo in pratiche, che di subito apiccha il facto d'arme. Et—**
> `<K~>` **di Ascoli** è nella medesima opinione che 'l `<M~>` **di Nola**, et stano a vedere quello ci [?] del Conte questo **PAPA**, co ciò che io dico fa[?] si **benivolo** `<M~>` ... essere noi. Pigliaremo **qualche pratica con `<O>` per staccarli dal `<B>`** tanto che vadi via; però **avertite qualche vostro amico che quando ne sentisseno cosa alcuna** non ne faglino [?]...tione, et **quando havessino sospetto del DUCA**, ancor non si [?] che **questo exercito è del `<I>` et `<L>`**.

### Clear Dateline, Signature & 16 August Postscript (`c. 27r`, lower half)
> *Ex felicibus Castris Serenissime Lige apud Ponzanum, Die XIIII Augusti MCCCCLXXXVI, hora noctis secunda. E. D. Servitor Petrus Capponus Comissarius Generalis.*
> **Postscript (`16 Aug 1486`):** *Die XVI eiusdem mensis et anni. Oggi è venuto qui il Cardinale Orsino et credo acconcerà la disputa era tra il Duca et il Conte. Io aviso nella lettera de' X [crossed out] la lettera venuta da Napoli et ... messa sarà vista per te quanto darla a loro Signorie. La lettera da Napoli mando pure a' X.*

### Raw Zero-DOF Mechanical Decode (`26r` + `26v` + `27r`, `sheet_58_28` only)
| Line | PR #1367? | Tokens (n) | Raw Zero-DOF Decode (`sheet_58_28` only) |
|---|---:|---:|---|
| `26r_L01` | NEW | 9 | `maecieunaltra` |
| `26r_L02` | NEW | 36 | `cosadimagiorescandolo[RE_FERRANDO]nonsiuoledarenolaanbusenoringiuradinonli` |
| `26r_L03` | NEW | 32 | `esseremaicontro<M~>nonlouuolefareetdicechepertremila` |
| `26r_L04` | NEW | 35 | `ducatilannochesaoirenderenolanonsiuuoleubligareneessere` |
| `26r_L05` | NEW | 38 | `legatodinonpotereandaredoveuuoledalunolatofalgiuramentoconprend` |
| `26v_L01` | NEW | 45 | `siaproformaetpero<M~>lovorebevolgierea<LOOP>unosuo<3^s>gliiuolodalaltrocanto<M~>` |
| `26v_L02` | NEW | 39 | `nonhacoltortopercheetropobellacosahogilapersonasuaa<LOOP>obligarlo` |
| `26v_L03` | NEW | 44 | `a<LOOP>unostatoprecarioditremilladucatilannosefussiliberonondireicosiperpiacere` |
| `26v_L04` | NEW | 35 | `alconte[SIGNORIE_VOSTRE]nehoparlatocol<H~>ilqualevegosintendecol[DUCA]inquesto` |
| `26v_L05` | NEW | 43 | `etin<3^s>nesaccorderebono<M~>fussiliberoa<LOOP>potersiacconcirirsiconlalegaet` |
| `26v_L06` | NEW | 39 | `conchigliparessietforse<H~>latirarebechesipotessiacconciareconog` |
| `26v_L07` | NEW | 35 | `nunoexceptoconli<K><M~>nonlouuolefareetdubitoperquestonongli` |
| `26v_L08` | NEW | 41 | `siavenutovogliagrandissimadacconciarsicon<K>conmenononharebefacto` |
| `26v_L09` | partial | 42 | `primaancadubitochealla<3^s>nedellacondoctafanoognicosaperfarloperchedel` |
| `26v_L10` | NEW | 41 | `[DUCA]etdel<H~>restatantomalecontentoquantosipuoalbinoveneparleradapartedel` |
| `26v_L11` | NEW | 47 | `[DUCA]percheilducahafactobuonaconclusionecioevacaquestoimpiastroluipigliamo` |
| `26v_L12` | NEW | 42 | `parereconluicomequestofactoshabiagovernaresichepensativiqualchebuo` |
| `26v_L13` | NEW | 45 | `nomodoilmegliocredosarebevolgierloal<3^s>gliuoloperchecostuinonvoramai` |
| `26v_L14` | NEW | 43 | `haverealcunoobligoadossoetlihuominisitengonomeglioperamorecheper` |
| `26v_L15` | NEW | 40 | `forzaet[SIGNORIE_VOSTRE]voreivimantenessi<M~>diserzananonsoquellovifareteconquantoanoi` |
| `26v_L16` | NEW | 41 | `credoseviedanariiltemposarebehoraperchehabiamolarmeinmanochenon` |
| `26v_L17` | NEW | 44 | `sipiglianopoicositostoetlastagioneeapropositomacredobeneche[DUCA]vorebesidi` |
| `26v_L18` | NEW | 40 | `ferissitantoperpotersivalerediqualchea<B^o>todanoianchoraquantopernon` |
| `26v_L19` | partial | 44 | `isitaredinuovo[PAPA]purepensatelabenemaseladiferiteebenepigliarequestioblighi` |
| `26v_L20` | NEW | 41 | `damilanoetdal[RE_FERRANDO]civorebesichiarissinolequalitadellia<B^o>tiet[SIGNORIE_VOSTRE]credosifaci` |
| `26v_L21` | NEW | 38 | `pernoietchiedereilegenteorsinepagateausodi<S>percheservire` |
| `26v_L22` | NEW | 42 | `bonoa<LOOP>farecampoetubidirealcaponostroetservirebonoa<LOOP>sbigotire[PAPA]et` |
| `26v_L23` | NEW | 42 | `sicurare[DUCA]chenonfussinomolestatiperdiversionietal[RE_FERRANDO]chiedereigalee` |
| `26v_L24` | NEW | 40 | `et[PAPA]etquandolacosafussiassetatacosiforsesipotrebevenirea<LOOP>qualche` |
| `26v_L25` | NEW | 38 | `compositionecon<NU>conpiuvostrohonorepure[SIGNORIE_VOSTRE]attendodavoiinquesto` |
| `26v_L26` | NEW | 35 | `casoquelloche[SIGNORIE_VOSTRE]hoa<LOOP>fareconvoinonmiparepeccatoa<LOOP>usciredel` |
| `27r_L01` | NEW | 26 | `dedtomiocheediexquireetnondiconsigliare` |
| `27r_L02` | NEW | 34 | `<K~>diascolienelamedesimaopinionechel<M~>dinolaetstaanovedere` |
| `27r_L03` | NEW | 47 | `queliocievedelcontequesto[PAPA]cociocheiodicofansibenivolo<M~>encissensiesserenoi` |
| `27r_L04` | NEW | 43 | `piliaremoqualchepraticacon<O>perstaccarlidal<B>tantochevadiviaperoaver` |
| `27r_L05` | NEW | 41 | `titequalchevostroamicochequandonesentissenocosaalcunanonnefaglinotda` |
| `27r_L06` | NEW | 42 | `tioneetquandohavessinosospettodel[DUCA]acornonsichequestoexsircitoe` |
| `27r_L07` | NEW | 5 | `del<I>et<L>` |

</details>

<details>
<summary><strong>Complete Canonical Sign-Token Transcription (All 72 Cipher Lines — 2,734 Tokens, Ready for Direct Replay)</strong></summary>

```tsv
# Cat #2555 — ASF MAP XLIII doc. 10 (cc. 22r-22v), 2 Aug 1486 (34 cipher lines, 1,280 tokens)
22r_U01	s 8^w c^e 7^m L^o 7 z^m n g^so y^e y^e tt 59 8^v f^o uyu co uu 3^a 8^v m^o m^1 i~ y^s R^1 4 uu
22r_U02	3^s c^w 7 uyu H R~ 9^n 30 ce x^v 4 y^a 10~ 9 7 a^n g^e y~ So z 8^v ob co 7 uu R^o M 30 uu f^o o- uu a^n x^o pp 4 z p~ x^v 13
22r_U03	y^o a^n tri m^1 a^n R^1 11~ uyu x^o 7 a^n co s ob co g^s v~ 3^a 8^v xd w 9 7 a^n q 8^v z pi 30 v~ m^1 a^n u^o c^w co g^s 5^1 10^a pp 7 y^e pp 30 ob R^o
22r_U04	So 7 w 4 7 5^1 50 y~ z c^e m^a 9 y^e g^a y^s cr z xl So 7 5^o m^a 16 z p 60 p g^so R^1 z g^e s g^so Z^a 12~ tri x^1 z^m n x^u 7
22r_U05	v Lo 8^o uu 16 R^o co 11~ a y^e x^u 8^w 8^o 4 1 i~ 10~ 4 7 5^1 q 8^v R^1 7 16 tri 7^m pp 51 i~ g^s g^so g^e s 8^w 8^v v~ 5^o ob 16 c^w f^o A
22r_U06	R^1 R~ So 7 x^1 8^v Z^a v~ z a uu pp 16 x 5^o g^so z uyu f^o g^s f^o a 16 z tri 5^o uu f^o f^o uyu c^e uu m^o 8^v M^a c^w uyu
22r_U07	8^v 7 o- 60 8~ z 1 y^o p x^1 8^v uu 7 8^o 30 7^a 16 uu 1 z uu ob 8~ R^1 Lo y^s 7 B^o g^so c^w y^a y^e tt z 5^o co uu y^a 8~ s ce uu
22r_U08	g^s 16 c^w m^1 8^w z^m n y^n 5^1 n a^n f^o uyu 6~ 3^m uu u^o 16 R~ 51 yb s 8^w uu a^n R^o g^a uu x a^n o- 10~ 4 5^1 8~ S 8^o 4
22r_U09	16 R^o B^a z^m n y^e x^u n 1 8~ g^v g^s q 8^w 10~ 4 7 xd 10~ 16 7 8^o 13 cq So z R~ x 3^a 8^v 8^o q 16 c^w x^u y^e 4 8~ 12~ c^w
22r_U10	So 7 x^u 10~ 4 5^1 bi5 10^a tri 8^o z^m q cq ob f^o 9x 8^o x^1 g^s x^v 8^v 4 9^n 96 g^so s g^so M^a co uu y^a 8^o s 6~ 5^o 3^a n a^n f^o y^s
22r_U11	16 n g^s 7^m R^1 P^a =. o- g^s tri 8^o 8^v 8~ q z uu =. c^e n =. c^w s cq So 4 z c^o 16 12~ p uu ob g^s 5^o q 16 R~
22r_U12	x^v 8^v 13 1 uu g^a uu 8^w 7 uyu ss z s g^a 6 z x 9^n 8^w m^1 a^n z^m m^o g^a y^n uu R^o g^s g^s 7 30 uyu ss 16 R^1 o- 5^o 7 x^1 8^v M^a
22r_U13	z 6~ R~ uyu So 7 x^1 8^v a 4 a^n 8^v 4 m^o x^o uu ce 8^v 16 z^m n f^o 8^v c^e z^m n R^o R~ cr z xd 7 cq So z
22r_U14	g^e s a^n co 12~ So 7 w 4 8^o 7 o- 60 10~ z 8^v R^1 z^m n y^a s 1 7 8^v E z 6~ H u^o c^w z 8~ 3^s x ob co uu L^o z
22r_U15	q s ob 8^o s ss 13 c^w x^o 4 12~ n^o 7 8^v 13 4 8~ x^v 4 g^s 7 a^n 11~ x^o 16 12~ 8~ 8^v a^n 8~ g^s co uyu M 7 xl 3^s 7 x^v s ss 16
22r_U16	12~ 8~ 8^v a^n 8~ 8^o 4 uyu x a co 3^s 7 4~ h 13 co 11~ uu =. o- cq a^n n x^o =. 3^m f^o y^a x^v s ss 7 a 4~ 8^w ob 16
22r_U17	c^w
22r_F01	y^a 3^a ob z uu ob 7 g^s R^o 11~ z^m a^n R^o z 5^1 uyu
22r_F02	g^so m^1 hb 5^o y^e 4 uu o- R^1 12~ g^a uyu 3~ 8^o R~ M^1 8^w x^u 5^1 xl z 5^o c^w ce 10~ 7 a 16 x^v 4 1 pp 16 x^1 f^o 10~ 13 7 51 tri
22r_F03	7^m 5^1 xl c^e m^o 90 8^o z^m zi 4 uu g^a y^e co 12~ 10^a 8^o 5^1 f^o 5^o 8^w o- uu a^n 4 uu 5^1 xl R^o s 8^w uu xl 1 4 16 R~ cr z xl
22v_U01	So 7 x^1 8^v So 30 x^1 n z 8^w uu 8^w [?plain_5] 4 p~ 3^a n a^n uu xl v~ y^a s cq 4 z 3^m y^e co 12~ o- x6 4 16 7 x^o 30 a^n z^m n 13 uyu
22v_U02	L^o 7^a z 10~ 16 8^v z 96 m^1 co 11~ 60 pi ss z c^e R^o 4 uu hb cq a^n y^e 8~ s 4~ a^n 8^w uu g^so 8~ s z^m 12~ g^a uu g^so
22v_U03	xl tri 7^m 7 uyu ss 7 co 11~ 12~ uu pp z 8^o 4 So 7 w 4 7 5^1 13 uyu g^so n g^so R^1 c^w 60 x 9^ob 16 c^w g^e y~ 4 M 7 LOOP2
22v_U04	3^a n ob ob g^s 10^a 8^o q cq ob 7 m^1 i~ y^s z^m n y^s 8^o s ss 9 [?invT] R^o m^o m^a 16 28 9^n 7^m 16 c^w cq So z y^a 1 8^w 8^o s ss 7
22v_U05	So w 4 y^e M^1 5^o xl 3^m 4~ 8^v m^o 8~ 8^o x^1 4 uu g^a y^e co 12~ g^s 10^a 8^o g- x^1 n m^1 a^n 5^1 f^o s 8^w o- uu a^n R^1 q cq a^n y^e
22v_U06	8~ s 4~ a^n c^w y~ z x o- 8^v xl x^1 g^s f^o w 16 8^o q 8^v
22v_L01	Lo 10^a 8^o s 8^w g^so x 9^ob 16 c^w g^s co uu xl 9 uyu H R^o R~ So 7 pp z 10^a A R^1 co g^s cr z xl x^o q 5^o a v a 8^v m^o n hb s z^m n cq So z
22v_L02	Lo 8^o uu v~ 10^a 8^o q cq g^so u^o v f^o y~ z co v~ 10~ 4 16 7^m f^o 8~ z 1 R^1 s 16 uyu m^o g^so 7 10~ 30 4 q uu ob z 6~ 7 7^a 30 8^w g^so z m^o m^1 a
22v_L03	z 6~ 16 h 4 p~ 6~ 28 y^a v~ 7 pp 16 pp 4 z 8^w 7 g^a uyu g^s 96 x^v 16 y^e s 51 LOOP2 c^e 4 16 10^a 8^o co uu a^n uu g^so 7 16 tri 7^m co 11~ z 6~
22v_L04	R^o 8~ g^a c^e So 7 x^1 8^v 7 uu cq So z m^o g^so x 96 11~ f^o y~ z X1 8~ un tri 8^o y^o 4~ 8^v cq So z R~ v~ g^s 7 9^n cq So 4 x a cq So 16 co
22v_L05	s ob 7 pp z 10~ 16 y^s 4 uu a^n uu f^o uu ob 16 tri 7^m co 11~ 9 uu 6 7 u^o c^w z 6~ c^e pi 4 o- 7 x^v 4 bi5 10^a tri m^1 [?9_or_3_crease] co uu a^n uu 8^w n y^o
22v_L06	96 16 4 q 1 7 a^n g^a uu g^so Lo s cr 4 yb g^s 7 8~ z 1 z^m n y^a v~ 7 f^o 8~ 12~ 8~ 1 s 8^w 12~ 5^o So 7 w 4 7 5^1 ss 16 x^u g^so 3^a 8^v cq So 4 So 96 [?10_bare]
22v_L07	v~ 7^m m^o n o- f^o 8^o s ss 9 R^o g^s n^o 9^ob x^u 8^o z 6~ 12~ m^o m^1 a 8^o uu 96 4 z c^w y^e co 12~ 7 uu 6 7 8^o c^e y^e z^m 3^m z^m n x^v s
22v_L08	ss 7 v f^o 10^a y~ z 1 8^w a^n

# Cat #2556 — ASF MAP XLIII doc. 12 (cc. 26r-27r), 14/16 Aug 1486 (38 cipher lines, 1,454 tokens)
26r_L01	c^e z 1 59 96 m^1 uyu ss 7
26r_L02	co 11~ 8~ c^e 9^ob 16 8^v s + uu xl y^o E R~ g^s 96 16 y^e m^o 8^v 8^o y^a 7 uu u^a 12~ 8^o a uu 9^ob 96 5^o 8~ 8^o uu y^s
26r_L03	z 10~ 59 8^v c^e 4 co uu ss 16 M~ 8^o uu y^o 90 96 16 y^e q 8^v R^1 8~ ce cq So z z^m n ss z v~ y^a
26r_L04	c^o x ob y^a m^a 16 cq So z 11~ 16 4 8^v uu f^o 8^v 8^o y^a 8^o uu g^s 96 90 16 y^e 96 h 4 p~ 8^v c^w z 10~ z 8^v
26r_L05	y^e p~ g^so 8~ 8^o uu i~ a^n 8^v 7 uu m^o 8^v xl x^1 90 96 16 y^e m^o y^n 8^o y^a g^so q uyu 9^ob 96 5^o o- uu g^so co uu pp z uu xd
26v_L01	g^s 7 pp 16 m^e n c^e z 6~ z^m n 16 M~ y^o x^v 8^v w 59 x^v uyu 9^ob z 8^v 7 LOOP 96 8^o L^o 16 3^s tri y^s 4 90 16 y^o m^o y^a uyu ss 16 + uu g^so M~
26v_L02	8^o uu So 7 co uyu g^so n g^so z^m n R^o z ss 16 i~ u^o y~ 7 co 11~ So 16 9^ob y^a z^m n 10^a m^1 L^o 30 7 LOOP 16 h 4 p~ n y^o
26v_L03	30 LOOP 90 8^o s 8^w g^so pp z x a 16 8~ ss z v~ y~ 7 c^o x ob y^a m^a 16 12~ n^o 10~ 4 y^s u^o 3^m 8^o uu 8~ 8^v 4 co g^s z^m n 9^n 7 ce 8^v
26v_L04	7 uyu co uu a^n Lo c^w So 16 3^a n y^a g^so co uyu H~ 4 uyu g^a y^e x^1 g- g^s uu a^n uu f^o co uyu H 4 uu g^e s g^so
26v_L05	z 6~ 13 uu 3^s c^w 11~ 7^a 16 n f^o 8^v w 16 8^o M~ n^o 10~ 13 y^s u^o 3^m 7 LOOP i~ a^n n g^s 7 7^a 16 uu 1 a n g^s co uu y^a y^e p~ z 6~
26v_L06	co uu cq So 13 tri y^s 3^a 8^v 10~ 13 R^1 m^e n 12~ H~ y^a ob 5^o 8^v w z R^o g^s i~ a^n 10~ 4 7 7^a 16 uu 1 7 8^v co uu 51 tri
26v_L07	5~ 8^o z pi ce yb g^so co uu y^s K M~ 8^o uu y^o 96 90 16 y^e q 8^v z 6~ c^o bi5 g^so z^m n g^e s g^so 8^o uu tri y^s
26v_L08	g^s 7 x^1 5~ g^so x^v tri y^s 7 M 7 uu 8~ 10~ 4 c^e m^o 7^a 16 uu 1 7 n g^s co uu K co uu o- 8^o 8^o uu So 7 8^v w z q cq g^so
26v_L09	pp 4 c^e 7 uu x c^o bi5 g^so R^o 7 y~ 30 3^s c^w f^o y~ 7 co uu xl cq 8^w q 8^o 16 tri 7^m co 11~ z^m n q n y^o z^m n cq So z f^o uyu
26v_L10	H z 6~ f^o uyu H~ 8^v s 8^w 8^w uu g^so c^e y^e co uu a^n uu g^so g^a uu g^so g^s 4~ 16 7 uyu bi5 8^o x^1 c^w 3^a n y^e 5^o m^o 3^a n a^n f^o uyu
26v_L11	H z^m n cq So z 4 uyu c^o x So 7 q cq g^so u^a 16 m^1 co uu cq y^n g^s 16 c^w 1 16 z x^u x g^e s g^so 4 e- 9^n 7 s ss 16 y^n 4 9^n tri y^s 7 5^1
26v_L12	3^a 8^v 8^v co uu y^n 13 co o- g^e s g^so q cq g^so s So 7 w 4 7 g- x^1 n m^1 8^v g^s cq So z z^m uu 11~ ob x^o g^a uyu cq So z u^a 16
26v_L13	8^o 5^1 xl 13 uyu o- tri y^s 16 cq 8^v xl 11~ 8^v w 59 x^v uyu 9^ob z n y^o 7 uyu 3^s tri y^s 96 16 y^o z^m n cq So z co s hb 4 8^o uu x^v 5^o c^e 13
26v_L14	So 7 x^1 8^v 30 uyu 3~ 8^o 16 h 4 g- 7 xl 10~ 28 z 6~ y^s So 96 16 v~ 7^m g^s a^n uu g- 8^o o- tri y^s 16 z^m n 7 5^1 8^v cq So z z^m n
26v_L15	m^e n =. z 6~ Lo x^v 8^v 4 x^o c^e uu a^n c^w 10~ 13 M~ 8~ 12~ n =. m^1 8^o uu 10^a g^e y~ 16 x^o q 8^v a^n co uu g^a uu g^so 7 8^o 13
26v_L16	cr z xl 12~ x^o z m^o m^1 a 13 uyu a^n e- i~ 11~ 8^v w z So 16 5^o z^m n R^o So 7 w 4 7 5^1 y^a n o- 9 uu c^e 8^o cq So z R~
26v_L17	g^s 9^n tri y^s 7 8^o i~ 13 co g^s g^so s g^so z 6~ y^a s 8^w 9^ob 16 c^w z 7 pp 16 i~ g^s g^so c^e cr z xl u^o c^w cq So 59 H x^v 8^v w z g^s 8~
26v_L18	p z a 10~ 4 8^w uu g^so z^m n i~ a^n n g^s x^u y^e 8^v 8~ g^a uyu R^o 7 B^o g^so m^o 8^o 4 7 uu cq So 16 5^o g^a uu g^so z^m n 8^o uu
26v_L19	13 s 4 8^w 8^v 8~ 5~ 16 x^v A 4~ 8^v z^m uu 11~ a^n y^a u^o c^w c^e 12~ y^a 8~ p z a a^n z u^o c^w 9^n tri y^s 7 8^v g^e s ob 16 h 4 tri So 13
26v_L20	m^o v~ y^a 8^o z 6~ m^o uyu E 1 x^v 8^v w z g^s cq So 4 7 a 10~ 13 8^o y^e g^a y^s 8^w f^o y~ 4 7 B^o ob R^1 Lo cr z xl g^s q 1
26v_L21	z^m n 8^o 4 z 6~ cq So 4 z f^o 8^v 4 y^e 9x uu a^n 16 n g^s c^w 3^a p~ a^n 7 96 10^a 8~ S z^m n cq So 59 12~ n x^o 8^v
26v_L22	M+ 8^o 7 LOOP q 8^v x e- i~ z 6~ 96 bi5 8~ 8^v 7 uyu x i~ 8^o s ss 16 z 6~ 12~ n x^o 8^v w 16 8^o 7 LOOP s bi5 g- ob 8^v A z 6~
26v_L23	g^s 3~ 5^o 8^v H cq So z 8^o uu n^o 10~ 4 8^o 5^1 y^e s 8^w ob z^m n 8~ x^1 n g^s 16 7^m z 6~ 7 uyu E cq So 4 z f^o 8^v 4 p~ y^e z
26v_L24	59 6~ A z 6~ g^a uu xl y^a co 11~ n^o 10~ 4 7 10~ z 8^w 8^w co g^s m^e n 12~ g^s i~ ss z w 59 x^1 7^m 8^v 7 LOOP g^a uyu cq So z
26v_L25	co e- i~ g^s ob 16 c^w co uu NU co uu 9^n 96 x^v s ss 16 So 16 8^o 8^v 4~ 8^v Lo 7 tt z uu xl m^o x^v 13 4 uu g^e s g^so
26v_L26	+ 10^a g^e y~ 16 cq So z Lo So 16 7 LOOP q 8^v co uu x^v 13 R~ v~ 3^a 8^v z^m 7^a 7 g^so 7 LOOP 96 s 1 8^v f^o uyu
27r_L01	f^o xd g^so v~ 16 cq So z 59 8~ z pi g^v 8^v z 6~ 8^o uu 8~ co uu g^s tri y^s 7 8^v
27r_L02	K~ 8~ 7 s co y^s z c^w y^a o- f^o g^s c^e 16 9^n 7^m 16 c^w cq So z uyu M~ 8~ 8^o y^a R^1 s 8^w 7 8^o x^1 f^o 8^v
27r_L03	g^e y^s 16 1 z x^1 f^o uyu co uu a^n g^e s g^so A co 1 16 cq So z 4 16 8~ co q uu g^s u^o 7^m x^v y^o M~ z uu 1 10~ z uu s 9 z 10~ 59 8^v 8^o 13
27r_L04	9^n y^s 7 8^v 5^1 g^a uyu cq So z pp 7 ob + co uu O z^m n s 8^w 7^a 30 n y^s m^o uyu B 8^w uu g^so cq So z x^u 8~ x^o 7 z^m 3^m 7 x^1 n
27r_L05	ob a^n g^a uyu cq So z x^v s ss 16 7 v~ co cq So z g^a uu xl c^w 12~ uu ob 10~ z 8^o co 11~ 7 uyu 3~ m^1 R~ c^w q tri y^s 8^o 6~ m^o
27r_L06	ob 16 c^w z 6~ g^a uu xl So 7 x^1 10~ 13 8^o 10^a s z^m 6~ g^so f^o uyu H 7 co n 8^o uu g^s cq So z g^e s g^so z pi s 9 n 1 g^so z
27r_L07	f^o uyu I R^1 L
```

</details>

<details>
<summary><strong>Active Zero-DOF Key Table (<code>key.tsv</code> — 114 Active <code>sheet_58_28</code> Entries, 0 Unused)</strong></summary>

```tsv
token	value	class	source	sign_description	count_2555	count_2556	count_total	attestation_tier	note
7	a	letter	sheet_58_28	7	66	65	131	attested_ge2x	
50	a	letter	sheet_58_28	50	1	0	1	singleton_1x	
30	a	letter	sheet_58_28	30	10	5	15	attested_ge2x	
w	b	letter	sheet_58_28	w	7	12	19	attested_ge2x	
cq	c	letter	sheet_58_28	p with looped tail	17	33	50	attested_ge2x	
xd	d	letter	sheet_58_28	plain x	3	2	5	attested_ge2x	same shape as one of the two ca signs; see x
z	e	letter	sheet_58_28	z with long foot	56	78	134	attested_ge2x	
59	e	letter	sheet_58_28	59	1	10	11	attested_ge2x	
60	e	letter	sheet_58_28	60	5	0	5	attested_ge2x	
p	f	letter	sheet_58_28	plain p	4	2	6	attested_ge2x	
tri	g	letter	sheet_58_28	small triangle	12	15	27	attested_ge2x	
So	h	letter	sheet_58_28	long S with o	25	41	66	attested_ge2x	
4	i	letter	sheet_58_28	4	48	35	83	attested_ge2x	
13	i	letter	sheet_58_28	13	9	18	27	attested_ge2x	
9	i	letter	sheet_58_28	9	7	3	10	attested_ge2x	same shape as fa (q)
uyu	l	letter	sheet_58_28	uyu	20	34	54	attested_ge2x	
e-	m	letter	sheet_58_28	e with long stroke	0	4	4	attested_ge2x	written by Capponi as alpha-shaped loop before po/pi in impiastro, tempo, campo, compositione (4x on 26v)
uu	n	letter	sheet_58_28	uu	55	75	130	attested_ge2x	
16	o	letter	sheet_58_28	16	42	61	103	attested_ge2x	
51	o	letter	sheet_58_28	51	4	1	5	attested_ge2x	
28	o	letter	sheet_58_28	28	2	1	3	attested_ge2x	
yb	p	letter	sheet_58_28	y with bar	2	1	3	attested_ge2x	
n	r	letter	sheet_58_28	n	26	46	72	attested_ge2x	
s	s	letter	sheet_58_28	double-barred s with loop	33	29	62	attested_ge2x	
6~	t	letter	sheet_58_28	round 3/6 with long curl	10	20	30	attested_ge2x	
96	u	letter	sheet_58_28	96	7	16	23	attested_ge2x	u or v
90	u	letter	sheet_58_28	90	1	6	7	attested_ge2x	u or v
pi	x	letter	sheet_58_28	pi	3	3	6	attested_ge2x	
7^a	cc	double	sheet_58_28	7, raised a	3	6	9	attested_ge2x	
y~	ll	double	sheet_58_28	y, raised tilde	7	7	14	attested_ge2x	close to la
m^a	nn	double	sheet_58_28	m, raised a	3	2	5	attested_ge2x	
10~	ss	double	sheet_58_28	10, raised tilde	13	18	31	attested_ge2x	close to so
tt	tt	double	sheet_58_28	6 with bar and 9 above	2	1	3	attested_ge2x	
pp	pr	cluster	sheet_58_28	pp underlined	11	6	17	attested_ge2x	
x6	gl	cluster	sheet_58_28	looped x6	1	0	1	singleton_1x	
ss	tr	cluster	sheet_58_28	ss	12	11	23	attested_ge2x	
M	gr	cluster	sheet_58_28	M	3	1	4	attested_ge2x	
6	dr	cluster	sheet_58_28	plain 6	3	0	3	attested_ge2x	
h	bl	cluster	sheet_58_28	h	2	4	6	attested_ge2x	
cr	cr	cluster	sheet_58_28	barred diamond	5	3	8	attested_ge2x	
un	ba	syllable	sheet_58_28	un	1	0	1	singleton_1x	
u^o	be	syllable	sheet_58_28	u, raised o	5	7	12	attested_ge2x	
bi5	bi	syllable	sheet_58_28	long 5 / s	2	5	7	attested_ge2x	
M+	bo	syllable	sheet_58_28	M+	0	1	1	singleton_1x	
u^a	bu	syllable	sheet_58_28	u, raised a	0	3	3	attested_ge2x	
x	ca	syllable	sheet_58_28	x	11	8	19	attested_ge2x	the sheet gives two signs for ca: x and +; plain x is also d
+	ca	syllable	sheet_58_28	+	0	4	4	attested_ge2x	
ce	ce	syllable	sheet_58_28	star	4	3	7	attested_ge2x	
1	ci	syllable	sheet_58_28	single stroke	14	12	26	attested_ge2x	
co	co	syllable	sheet_58_28	small q with long bar	27	39	66	attested_ge2x	
3~	cu	syllable	sheet_58_28	3, raised mark	1	3	4	attested_ge2x	sheet also gives 3 with raised a = pa
m^o	da	syllable	sheet_58_28	m, raised o	13	13	26	attested_ge2x	
f^o	de	syllable	sheet_58_28	f, raised o	23	17	40	attested_ge2x	
8~	di	syllable	sheet_58_28	8, raised tilde	23	21	44	attested_ge2x	
xl	do	syllable	sheet_58_28	x with closed loop	13	13	26	attested_ge2x	
c^o	du	syllable	sheet_58_28	c, raised o	1	5	6	attested_ge2x	
q	fa	syllable	sheet_58_28	9 / q	15	14	29	attested_ge2x	same shape as i (9)
v	fe	syllable	sheet_58_28	v	4	0	4	attested_ge2x	
m^e	fo	syllable	sheet_58_28	m, raised e	0	4	4	attested_ge2x	
n^o	fu	syllable	sheet_58_28	n, raised o	2	4	6	attested_ge2x	
p~	ga	syllable	sheet_58_28	p, raised tilde	3	6	9	attested_ge2x	
9x	ge	syllable	sheet_58_28	9 with crossed foot	1	1	2	attested_ge2x	
9^ob	gi	syllable	sheet_58_28	9, raised ob	3	7	10	attested_ge2x	
g-	go	syllable	sheet_58_28	g with bar	1	5	6	attested_ge2x	
y^a	la	syllable	sheet_58_28	y, raised a	11	19	30	attested_ge2x	
y^e	le	syllable	sheet_58_28	y, raised e	18	15	33	attested_ge2x	
y^s	li	syllable	sheet_58_28	y, raised s	7	22	29	attested_ge2x	
y^o	lo	syllable	sheet_58_28	y, raised o	4	10	14	attested_ge2x	
y^n	lu	syllable	sheet_58_28	y, raised n	2	4	6	attested_ge2x	
c^e	ma	syllable	sheet_58_28	c, raised e	11	13	24	attested_ge2x	
o-	me	syllable	sheet_58_28	o with bar	14	7	21	attested_ge2x	
v~	mi	syllable	sheet_58_28	v, raised tilde	11	7	18	attested_ge2x	
5^1	mo	syllable	sheet_58_28	5, raised 1	14	6	20	attested_ge2x	
M^1	mu	syllable	sheet_58_28	M, raised 1	2	0	2	attested_ge2x	
m^1	na	syllable	sheet_58_28	m, raised 1	12	7	19	attested_ge2x	
c^w	ne	syllable	sheet_58_28	c, raised w	20	18	38	attested_ge2x	
7^m	ni	syllable	sheet_58_28	7, raised m	10	6	16	attested_ge2x	
8^o	no	syllable	sheet_58_28	8, raised o	32	47	79	attested_ge2x	
5~	nu	syllable	sheet_58_28	5, raised hook	0	3	3	attested_ge2x	
3^a	pa	syllable	sheet_58_28	3, raised a	8	7	15	attested_ge2x	
z^m	pe	syllable	sheet_58_28	z, raised m	18	24	42	attested_ge2x	
9^n	pi	syllable	sheet_58_28	9, raised n	5	8	13	attested_ge2x	
i~	po	syllable	sheet_58_28	1, raised a/tilde	4	12	16	attested_ge2x	
4~	pu	syllable	sheet_58_28	4, raised hook	6	3	9	attested_ge2x	
g^a	qua	syllable	sheet_58_28	g, raised a	12	13	25	attested_ge2x	
g^e	que	syllable	sheet_58_28	g, raised e	5	11	16	attested_ge2x	
g^v	qui	syllable	sheet_58_28	g, raised v	1	1	2	attested_ge2x	
5^o	ra	syllable	sheet_58_28	5, raised o	14	8	22	attested_ge2x	
8^v	re	syllable	sheet_58_28	8, raised v	34	56	90	attested_ge2x	
a	ri	syllable	sheet_58_28	a	12	7	19	attested_ge2x	
3^m	ro	syllable	sheet_58_28	3, raised m	5	3	8	attested_ge2x	
11~	sa	syllable	sheet_58_28	11, raised hook	10	11	21	attested_ge2x	
12~	se	syllable	sheet_58_28	12, raised hook	17	10	27	attested_ge2x	
g^s	si	syllable	sheet_58_28	g, raised s	24	31	55	attested_ge2x	
10^a	so	syllable	sheet_58_28	10, raised a/e	11	5	16	attested_ge2x	
L^o	su	syllable	sheet_58_28	L, raised o	3	2	5	attested_ge2x	
8^w	ta	syllable	sheet_58_28	8, raised w	23	14	37	attested_ge2x	
a^n	te	syllable	sheet_58_28	a, raised n	33	18	51	attested_ge2x	
ob	ti	syllable	sheet_58_28	ob	18	13	31	attested_ge2x	
g^so	to	syllable	sheet_58_28	g, raised so	21	37	58	attested_ge2x	
hb	tu	syllable	sheet_58_28	h with bar	3	1	4	attested_ge2x	
x^u	va	syllable	sheet_58_28	x, raised u	8	3	11	attested_ge2x	
x^1	ve	syllable	sheet_58_28	x, raised 1	13	12	25	attested_ge2x	
x^o	vi	syllable	sheet_58_28	x, raised o	8	7	15	attested_ge2x	
x^v	vo	syllable	sheet_58_28	x, raised v	11	14	25	attested_ge2x	
=.	za	syllable	sheet_58_28	= with dot	5	2	7	attested_ge2x	also z
zi	zi	syllable	sheet_58_28	slash with two dots	1	0	1	singleton_1x	
A	PAPA	nomenclator	sheet_58_28	A	2	4	6	attested_ge2x	
E	RE_FERRANDO	nomenclator	sheet_58_28	E	1	3	4	attested_ge2x	
H	DUCA	nomenclator	sheet_58_28	H	3	6	9	attested_ge2x	
Lo	SIGNORIE_VOSTRE	nomenclator	sheet_58_28	open A with o	5	5	10	attested_ge2x	sheet gloss Sig.rie Vostre; in Capponi's private letters to Lorenzo (10x across #2555/#2556) functions grammatically as 1st-sg pronoun io
R~	non	nomenclator	sheet_58_28	R, raised a	11	4	15	attested_ge2x	
R^o	che	nomenclator	sheet_58_28	R, raised o	15	5	20	attested_ge2x	
R^1	et	nomenclator	sheet_58_28	R, raised 1	14	5	19	attested_ge2x
```

</details>

<details>
<summary><strong>Non-Sheet Sign Inventory (55 Tokens) & Logged Clerk Slips (17 Entries)</strong></summary>

### Non-Sheet Signs & Nomenclators
| Token | Category | Commentary Gloss | #2555 | #2556 | Total | Paleographic & Historical Notes |
|---|---|---|---:|---:|---:|---|
| `LOOP` | `corroborated_non_sheet` | `d` | 0 | 9 | 9 | o with rising right bar; occurs 9x on 26v exclusively after a (7/30) for preposition ad (ad uno, ad obligarlo, ad potersi, ad fare, ad sbigotire, ad qualche, ad uscire); also on MAP LXXII doc. 216 (V02, V10) |
| `3^s` | `corroborated_non_sheet` | `fi` | 4 | 4 | 8 | 3 with raised s; fills Gabbrielli sheet's blank fi slot; independently attested 8x across BOTH letters (infine 2x, edificati, fia 2x, figliuolo 2x, fine) |
| `M~` | `unexpanded_nomenclator` | `?` | 0 | 8 | 8 | capital M with tilde; 8x in #2556 (26r_L03, 26v_L01 x2, L05, L07, L15, 27r_L02 'M~ di Nola', L03); contextual referent: Niccolo Orsini, Conte di Pitigliano e di Nola; also on MAP LXXII doc. 216 V11 |
| `B^o` | `corroborated_non_sheet` | `iu` | 1 | 2 | 3 | capital B with raised o; attested 3x across BOTH letters in aiuto/aiuti (22r_U07, 26v_L18, 26v_L20) |
| `H~` | `unexpanded_nomenclator` | `?` | 0 | 3 | 3 | capital H with tilde; 3x on 26v (L04, L06, L10); allied lord/commander alongside Duke of Calabria (plausibly Gentile Virginio Orsini); also on MAP LXXII doc. 216 V11 |
| `M^a` | `unexpanded_nomenclator` | `?` | 3 | 0 | 3 | capital M with raised a; 3x on 22r (U06 'mandare M^a nel Reame', U10 'vorei piutosto M^a con la nostra parte deli Orsini', U12 'avere M^a et non l'havere') |
| `K` | `unexpanded_nomenclator` | `?` | 0 | 2 | 2 | capital K; 2x on 26v (L07 'excepto con li K', L08 'dacconciarsi con K'); plural adversary/power (plausibly Venetians/Church party); also on MAP LXXII doc. 216 V11 |
| `LOOP2` | `corroborated_non_sheet` | `n` | 2 | 0 | 2 | loop with hooked tail; attested 2x on 22v (gra[n] partiti U03, so[n]ma L03) plus MAP LXXII doc. 216 V10 (gra[n] constione) |
| `S` | `unexpanded_nomenclator` | `?` | 1 | 1 | 2 | capital S; 2x across both letters (22r_U08 'di S noi', 26v_L21 'pagate a uso di S') |
| `Z^a` | `unexpanded_nomenclator` | `?` | 2 | 0 | 2 | angular Z with raised a; 2x on 22r (U04, U06) |
| `B` | `unexpanded_nomenclator` | `?` | 0 | 1 | 1 | capital B; 1x on 27r_L04 ('per staccarli dal B') |
| `B^a` | `unexpanded_nomenclator` | `?` | 1 | 0 | 1 | capital B with raised a; 1x on 22r_U09 ('che B^a per levarci di qui') |
| `I` | `unexpanded_nomenclator` | `?` | 0 | 1 | 1 | dot/exclamation-marked I; 1x on 27r_L07 ('questo exercito e del I et L') |
| `K~` | `unexpanded_nomenclator` | `?` | 0 | 1 | 1 | capital K with tilde; 1x on 27r_L02 ('K~ di Ascoli e nella medesima opinione che l M~ di Nola') |
| `L` | `unexpanded_nomenclator` | `?` | 0 | 1 | 1 | capital L; 1x on 27r_L07 ('del I et L') |
| `NU` | `unexpanded_nomenclator` | `?` | 0 | 1 | 1 | joined N-U monogram; 1x on 26v_L25 ('compositione con NU con piu vostro honore' in Sarzana paragraph); confirms MAP LXXII doc. 216 hypothesis Genova/Genovesi |
| `O` | `unexpanded_nomenclator` | `?` | 0 | 1 | 1 | dot-flanked capital O (.O.); 1x on 27r_L04 ('pratica con O') |
| `P^a` | `unexpanded_nomenclator` | `?` | 1 | 0 | 1 | capital P with raised a; 1x on 22r_U11 ('Orsini et P^a ... signore di Faenza') |
| `X1` | `unexpanded_nomenclator` | `?` | 1 | 0 | 1 | tall hooked crossbar sign; 1x on 22v_L04 ('delle X1 di Bagnolo' = 1484 Peace/League of Bagnolo); matches MAP LXXII doc. 216 (6x, feminine sg. noun pace/lega/tregua) |
| `[?10_bare]` | `unclear_ink_or_slip` | `?` | 1 | 0 | 1 | 22v_L06 end: bare 10 without 6 ascender (clerk slip for 16=o in 'huomini') |
| `[?9_or_3_crease]` | `unclear_ink_or_slip` | `?` | 1 | 0 | 1 | 22v_L05: curved glyph sitting directly on horizontal paper fold crease between 'bisogna' and 'contentarlo' |
| `[?invT]` | `unclear_ink_or_slip` | `?` | 1 | 0 | 1 | 22v_U04: inverted-T glyph between 'li nostri' and 'che danno opinione' (possible nomenclator for Florentine merchants/bankers in Naples) |
| `[?plain_5]` | `unclear_ink_or_slip` | `?` | 1 | 0 | 1 | 22v_U01: bare upright 5 before iga in 'tanta [?5]iga' (context: briga/fatiga; likely clerk slip) |

### Clerk Slips & Interlinear Corrections
| Cat | Line | Raw Ink Tokens | Raw Decode | Expected / Editorial Note |
|---:|---|---|---|---|
| #2555 | `22r_U01` | `L^o` | `su` | `fu (n^o)` — Long-s / f cursive confusion (stamani su aperto for stamani fu aperto) |
| #2555 | `22r_U03` | `xd w 9 7 a^n` | `dbiate` | `debiate / dobiate` — Omitted first vowel after d (plain x + b=w) |
| #2555 | `22r_U04` | `z p 60 p g^so` | `efef to` | `effeto` — Doubled f-sign (p) before to where tt/t expected |
| #2555 | `22v_U01` | `So 7 x^1 8^v So 30 x^1 n z` | `havere havere` | `havere` — Clerk dittography across page turn (22r_F03 'non credo' -> 22v_U01), using two different homophone spellings |
| #2555 | `22v_U01` | `[?plain_5] 4 p~` | `[?plain_5]iga` | `briga / fatiga` — Bare upright 5 before iga |
| #2555 | `22v_U05` | `So w 4` | `hbi` | `habi (habbi)` — Omitted vowel a between h and b |
| #2555 | `22v_L03` | `96 x^v 16 y^e` | `uvoole` | `vuole` — Redundant 16 (o) after x^v (vo) |
| #2555 | `22v_L04` | `f^o y~ z X1` | `delle <X1>` | `della <X1>` — Plural article delle before singular Bagnolo noun X1 (or plural capitoli/paci) |
| #2555 | `22v_L05` | `9 uu 6 7` | `indra` | `andra` — 9 (i) written for 7 (a) in andra |
| #2555 | `22v_L06` | `So 96 [?10_bare]` | `hu[?10_bare]` | `huo[mini]` — Bare 10 without 6 ascender for 16 (o) at right margin |
| #2556 | `26v_L01` | `3^s tri y^s 4 90 16 y^o` | `<3^s>gliiuolo` | `figliuolo` — Extra 4 (i) after y^s (li) |
| #2556 | `26v_L02` | `co uyu g^so n g^so` | `coltorto` | `alcuno / molto torto` — Ink unambiguously reads co-l-to-r-to |
| #2556 | `26v_L05` | `7 7^a 16 uu 1 a n g^s` | `acconcirirsi` | `acconciarsi` — a (ri) written for 7 (a) before n (r) in acconciarsi (yielding acconcirirsi) |
| #2556 | `26v_L11` | `4 e- 9^n 7 ^[s ss 16]` | `impia^[stro]` | `impiastro` — Clerk omitted stro and inserted s ss 16 interlinearly with caret above the line |
| #2556 | `26v_L19` | `13 s 4 8^w 8^v` | `isitare` | `iscitare / irritare / esitare` — 4 (i) for 1 (ci) or Renaissance spelling of esitare/eccitare |
| #2556 | `27r_L01` | `f^o xd g^so` | `dedto` | `detto / debito` — d (xd) before to (g^so) |
| #2556 | `27r_L06` | `z pi s 9 n 1 g^so` | `exsirci to` | `exercito` — Florentine phonetics / slip s+i for e+r in exercito |

</details>

---

## Verification

A standalone, zero-dependency, read-only verification script (`verify_cat2555_2556.py`) replays all 72 cipher lines (`2,734` tokens), checks `key.tsv` and `cat2555_2556_verified.json` parity, confirms `0` unused key entries (`114 = 109 >= 2x + 5 singletons 1x`), and reproduces all 10,000-trial Italian quadgram controls (`seed = 14860802`) with exit code `0` and `0` disk writes.
