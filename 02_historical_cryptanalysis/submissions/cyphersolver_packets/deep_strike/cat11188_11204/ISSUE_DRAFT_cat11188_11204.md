# Solution: Catalogue #11188 (Kopp Dispatch 565) & #11204 (Dispatch 504, Grzhebin to Gorky) — 1920 Berlin–Moscow SALAMBO Double Full Break (+ Companion Witness Note on #11185 / `kopp1920no385`)

**Attribution:** Google Gemini (via Google Antigravity)

## Summary

Two open November 1920 Berlin–Moscow Soviet diplomatic SALAMBO radiograms in CAW-WBH `I.301.8.660` break cleanly with **zero degrees of freedom** under frozen upstream SALAMBO transposition keys already present in this repository, and a third open catalogue item (**#11185**) is identified as a complete typewritten third archival witness that upgrades existing target `targets/kopp1920no385` (PR #2145) from 36 masked cells down to 1:

1. **Catalogue #11188 — Berlin mission (Viktor Kopp) to Georgy Chicherin, Dispatch No. 565 (24 November 1920):**
   - **Witness:** CAW-WBH `I.301.8.660` part 1, folio 37, PDF p. 38 upper ([Wayback PDF p. 38](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=38), `sha256: 87ed29dbf29a091e645394badfb0035d36b8a59b0e70c9891cb725a9b66faa20`).
   - **Indicator & Frozen Key:** Spoken `salambo odin nul czetyrie tri` (`1043`, haplography for `10443`: **Key 10**, length **443**), decoded unchanged with frozen `targets/kopp1920/supplement-771-772/data/772.key` (`w=24`).
   - **Coverage & Statistics:** 424/443 cells observed (95.7%, 19 transmission omissions). Zero-DOF 10,000-trial random permutation null controls (out-of-sample Russian SALAMBO corpus):
     - Minimal dedup (0 tail-gap modeling): trigram `z = +9.93`, 4-gram `z = +14.92`, **`0 / 10,000`** (`p = 0.000100`; full LLR binary: 3g `z = +9.03`, 4g `z = +7.20`, `0 / 10,000`).
     - Aligned 443-cell layout: trigram `z = +13.69`, 4-gram `z = +22.63`, **`0 / 10,000`** (`p = 0.000100`; full LLR binary: 3g `z = +11.79`, 4g `z = +13.51`, `0 / 10,000`).
   - **Content:** Reports from Austrian comrades that two Hungarian communists (**Lukács** and **Kázmér** / Kozmer) were arrested by Vienna police, Hungary is demanding extradition and they face a capital sentence, requesting Moscow's intervention; followed by a postscript to **Karakhan** regarding German citizen **Bernhard Weirich**, who received a letter from S[ofia] March[l]ewska regarding travel permission to Moscow (asking whether to issue a visa and noting he does not personally inspire absolute confidence).

2. **Catalogue #11204 — Zinovy Grzhebin (via Berlin mission) to Maxim Gorky (via Chicherin), Dispatch No. 504 (18 November 1920):**
   - **Witnesses (collated across two archive parts sharing red serial `2814` and clerk hand):**
     - Sheet 1: CAW-WBH `I.301.8.660` part 1, PDF p. 39 ([Wayback PDF p. 39](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=39), 64 groups, 319 letters).
     - Sheet 2: CAW-WBH `I.301.8.660` part 7, folio 869, PDF p. 29 upper ([Wayback PDF p. 29](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=29), `sha256: 7814d78fa77571bf8a5da5087cbd4d895d6efdd0129802901e3d212fae8c5906`, marked `2`, `ciąg dalszy`, closing `01407 ar`, 15 groups + `do` = 77 letters).
   - **Indicator & Frozen Key:** Spoken `salambo nul odin tschetyre nul sem` (`01407`: **Key 01**, length **407**), decoded unchanged with frozen `targets/kopp1920no671/key.json` (`w=26`). Also provides an independent out-of-sample adjudication confirming `kopp1920no671/key.json` over provisional `kopp1920no416/key.json` on both scoring models: embedded stdlib 4-gram `+0.2592` vs `-0.3755` (3-gram `-0.1924` vs `-1.4127`) and full binary LLR 4-gram `-0.1956` vs `-0.9085` (3-gram `+0.0151` vs `-0.9221`, pure noise).
   - **Coverage & Statistics:** 396/407 cells observed across both sheets (97.3%; 11 omitted cells: 1 singleton before `pie` + 2 five-letter groups on the exact boundary between `incsa` and `esycp`).
     - Zero-DOF 10,000-trial null controls (full p. 39 + p. 29): trigram `z = +10.81`, 4-gram `z = +13.84`, **`0 / 10,000`** (`p = 0.000100`; full LLR binary: 3g `z = +9.91`, 4g `z = +9.11`, `0 / 10,000`).
     - Exhaustive `5! = 120` permutation test on the 5 new columns recovered from Part 7 p. 29 (`[0, 10, 19, 15, 6]`): frozen Key 01 ranks **`#1 / 120`** (exact `p = 0.008333`) on both models.
   - **Content:** **Zinovy Grzhebin** informs **Maxim Gorky** that over forty books will be ready this month, together with an enormous quantity of educational aids, globes, geographical maps, charts/tables, pictures/plates, school equipment, instruments for scientific preparations, cinematograph, etc.; states it is necessary to pay about **three million marks**; and reports having received permission to export books and educational aids to Russia and import money into Russia.

3. **Companion Witness Note — Catalogue #11185 (Independent Complete Third Witness of `targets/kopp1920no385`):**
   - **Witness:** CAW-WBH `I.301.8.660` part 1, folio 13, PDF p. 14 body ([Wayback PDF p. 14](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=14)), complete typescript of `bln nr. 208 29. 10.`, `w. 205.-`, `funkspruch nummer 385 vom 28. oktober 1920`, indicator `30917`, signed `30917 kopp ar`.
   - **Upgrade:** Independently supplies the full 25-cell `WAXHM ... LAPAI` seam (`VVEGB AIHWY OEMMT NAPRG REOIS`, 23/25 agreement with `hand-385`, resolving `VVEGB` = `G`), resolves all 8 typed `?` masks plus both short groups (`HIPM` -> `HOIPM` fixing `LEESANOSTOIAT`, `TAP?` -> `TAOOP` fixing `STIIAVOVLASTI`), and reduces total `?` masks in `targets/kopp1920no385/decryption.txt` from **36 down to 1** (leaving only `LIXN`, which is also 4 letters on p. 14). Classified strictly as an independent witness upgrade to an existing solved target, not a new solve.

---

## Frozen Keys (Zero DOF)

- **Key 10 (`w=24`, from `targets/kopp1920/supplement-771-772/data/772.key`, exported in `key_10_w24.tsv`):**
  - `wire_block_for_each_plain_column_zero_based`: `[3, 4, 18, 23, 10, 13, 19, 20, 7, 0, 15, 16, 21, 6, 5, 12, 17, 1, 2, 14, 22, 8, 11, 9]`
  - `columns_in_sending_order_zero_based`: `[9, 17, 18, 0, 1, 14, 13, 8, 21, 23, 4, 22, 15, 5, 19, 10, 11, 16, 2, 6, 7, 12, 20, 3]`
- **Key 01 (`w=26`, from `targets/kopp1920no671/key.json`, exported in `key_01_w26.tsv`):**
  - `wire_block_for_each_plain_column_zero_based`: `[21, 6, 4, 16, 5, 15, 25, 1, 20, 17, 22, 0, 7, 13, 14, 24, 11, 12, 9, 23, 2, 18, 8, 3, 19, 10]`
  - `columns_in_sending_order_zero_based`: `[11, 7, 20, 23, 2, 4, 1, 12, 22, 18, 25, 16, 17, 13, 14, 5, 3, 9, 21, 24, 8, 0, 10, 19, 15, 6]`

---

## Raw Unedited Transpositions vs. Normalized Readings

### Catalogue #11188 (Key 10, `w=24`, 424/443 observed)
**Raw unedited transposition (`?` = 19 omitted transmission cells):**
```text
R01: xavstrsiskie?tovariseisu
R02: obs?awlcktod?avengerskih
R03: kom?unihtaxl?kaiyixkazme
R04: rxa?estovany?venskoixpol
R05: ioi?istopxve?griiaxtrebn
R06: eto?dachlsto?imgrozitsme
R07: rtnyiakaznqs?opprpsiatvm
R08: eshatelqstva?moskvyxstop
R09: abzacpripisk?xkarahanuxh
R10: topxgerwansk??xgrajdani?
R11: xberngapdyxvairikxpolucn
R12: ilpisgmootxsouixxmarhkev
R13: skohxizveseawnceeegoorar
R14: resheniiemuvyshatgvxmosk
R15: ouxztopsoodscitedatqliem
R16: uvizustopondoverennoelic
R17: oxnadexxeieraxstopeishno
R18: ona?avlatnogodoveriianev
R19: nus?setitop
```
**Normalized Russian & English:**
> Австр[ий]ские товарищ[и] сообщ[ают], чт[о] д[в]а венгерских ком[м]уни[с]та Л[у]ка[ч] и Казмер [а]рестованы [в] венской полиц[ией]. Стоп. Ве[н]грия треб[у]ет [вы]дач[и]. Сто[п]. Им грозит смертн[а]я казнь. С[т]оп. Пр[о]с[я]т вмешательства Москвы. Стоп.
> Абзац. Приписк[а] Карахану. Стоп. Гер[м]анск[ий] граждани[н] Бернга[р]д Вайри[х] получил пис[ь]мо от С[оф]и[и] Марх[л]евско[й], изве[щающ]ее его о ра[з]решении ему вы[е]хат[ь] в Москву. Стоп. Сооб[щ]ите, дать ли ему визу. Стоп. Он доверенное лицо [`nadexxeiera`, unresolved]. Стоп. [Л]и[ч]но он а[бсо]л[ю]тного доверия не вну[ша]ет. Стоп.

> Austrian comrades report that two Hungarian communists, Lukács and Kázmér, have been arrested by the Vienna police. Stop. Hungary is demanding extradition. Stop. They face a capital sentence. Stop. They request Moscow's intervention. Stop.
> New paragraph. Postscript to Karakhan. Stop. German citizen Bernhard Weirich received a letter from S[ofia] March[l]ewska notifying him of permission for him to travel to Moscow. Stop. Inform us whether to grant him a visa. Stop. He is the trusted agent of [`nadexxeiera`, unresolved]. Stop. Personally he does not inspire absolute confidence. Stop.

### Catalogue #11204 (Key 01, `w=26`, 396/407 observed across Part 1 p. 39 + Part 7 p. 29)
**Raw unedited transposition (`?` = 11 omitted transmission cells):**
```text
R01: xmaksim?gorkcmnx?ovariskni
R02: ayykouxpereaastv?mmoepisro
R03: isrodeniaehtvdel?etsiannas
R04: yogrouieeistopve?ommesioee
R05: budetgotvvosvyshesorokokni
R06: gogromnoekolichestvouehevn
R07: yclposobiigiobusygeogrofic
R08: heskickartytablicykaetings
R09: hkoinoaelimoslinpriborydla
R10: prsparatovnaycsnykincmsto?
R11: rapiprocpeestopncobhobimo?
R12: ptotitokolotrehmillionoom?
R13: rokstoprazrosceneenaogvvy?
R14: xrossivunigeuchcbnychposo?
R15: iiimovdenegtyxrossiiuxpol?
R16: csilstopxgrscbinx
```
**Normalized Russian & English:**
> Максим[у] Горьк[о]м[у]. [Т]оварищ [`kniayykou`] пере[д]аст в[а]м моё пис[ьм]о [`isrodeniaehtvdel?etsiannas yogrouiee`]. Стоп. В э[т]ом меся[ц]е будет гот[о]во свыше сорок[а] книг, огромное количество у[ч]е[б]ны[х] пособий, г[л]обусы, геогр[а]фически[е] карты, таблицы, ка[р]тин[ы], шко[ль]н[ые] [`oaelimoslin`], приборы дл[я] пр[е]паратов на[у]ч[ны]х, кине[м]ато[г]ра[ф] и проч[е]е. Стоп. Н[е]обхо[д]имо [у]п[ла]тит[ь] около трёх миллионо[в] м[а]рок. Стоп. Разр[е]ш[е]н[и]е на [в]ыв[оз] [в] Росси[ю] [к]ниг [и] уч[е]бных посо[б]ий и [в]в[оз] денег [в] Россию пол[у]ч[и]л. Стоп. Гр[ж]ебин.

> To Maxim Gorky. Comrade [`kniayykou`] will hand you my letter [noisy opening clause: `isrodeniaehtvdel?etsiannas yogrouiee`]. Stop. This month over forty books will be ready, an enormous quantity of educational aids, globes, geographical maps, charts/tables, pictures/plates, school [`oaelimoslin`], instruments for scientific preparations, cinematograph, and so forth. Stop. It is necessary to pay about three million marks. Stop. I have received permission for the export to Russia of books and educational aids and the import of money into Russia. Stop. Grzhebin.

---

## Verbatim Raw Ciphertexts (Inline for Direct Verification)

<details>
<summary>Cat #11188 verbatim raw ciphertext (I.301.8.660 part 1, f. 37, PDF p. 38 upper — 89 groups, 440 letters)</summary>

```text
ktaax sntin ytsmo oinor gikao pvaax megan priex oxzsy hjpag vtnei
xokri ereat xisro uoona boxot tsbob lkeuv xnuov aermp okxri oeeop
ettik zpest chtes otakv giomx iuns ivxds ktvpl zspad oeeop ettik
zpest tunuk roilh nuhel nemph nvrk mcovt aueid itcgn sxetu dassi
mobmv oxice asein evein igpsa gixea ertvr wnssa aepeg ginos evesr
kitii xador oxqoi iioxn vtqvs sxxeu dneop edlye osakk vsavs drgan
ysir rkrrkx etdeo evsma ionhz pepos xinas slitt cklrr amzip txlti
chooh aqiwp ovisio xaiao wycoa oesax rtasn alhom lesas yaaxr ihhzz a
```

</details>

<details>
<summary>Cat #11204 verbatim raw ciphertexts (Part 1 PDF p. 39 [64 groups, 319 letters] + Part 7 f. 869 PDF p. 29 upper [16 groups, 77 letters])</summary>

**Sheet 1 (`I.301.8.660` part 1, PDF p. 39):**
```text
katts litoa
stoets pie tobae tckru eprei eouge
ocooo huksn okefn dtmov soayr gdgls ospok
oiiso dotoo inapi tsosm ysouo cekra toris
cavov ioasy trsuy csini ohoiy siovo
pvmtm oveki iblny iiose incsa esycp
ycieb sxome ostgy rkole nsmsd pycbb
lcoec cxbnt evshu lisph ehrii ueugm
scorr toivt kkore rpkip itssm lorei
vkiti velzi egipa skert rmbng pxnra
envig loomy olgea eveir lopoa nnxxa
```

**Sheet 2 (`I.301.8.660` part 7, f. 869, PDF p. 29 upper, marked `2`, `ciąg dalszy`, red serial `2814`, closing `01407 ar`):**
```text
iybgy hhprp rxicr ehsoo gymne orggr
aosmr ooabn hiaci xvleh esinn nmnco
nmxni onoka aoopv do
```

</details>

<details>
<summary>Cat #11185 verbatim raw ciphertext (I.301.8.660 part 1, f. 13, PDF p. 14 body — independent third witness of targets/kopp1920no385)</summary>

```text
oikas soans shsnv osink haeec satch nkirp taube pupnn
ibcyi benos aioro ceoap tekps otnie esxtx itocm
hoipm vaomo qpqeo rksiv mihxi oswsa axqxs pokor coroo
eszla acmob avmob ebail ptton kpija aegio rrngn sohan
sitie waxhm vvegb aihwy oemmt naprg reois lapai rrpeo
oxaoi hwiwi irosn neroo ecxlk eeodt roros saiam svtte
eskrn okal ialki uxait eihlm arpev evmij vmcae tntma
upiin ueisb aqrki yssox ilahi driis umsts acmpa roetx
iaedv eosol eosol inwpw veorn sasho olxro twvmf atxoa e
ohpxo otxtn aoopi pmaaz rmlde dikps rsev merlr onrlv
ouvtm aiaas ekooh ensio lsaat lioee oueda manek iconl
emlao iabik qnipt tksiv oitic astta winha taoop ehodo
dytio wrglk mpile ndver cesdo orean iseid orran orran koomm
ikiam nvain skoee sltri elieo sioeo areap vesnt sdyni
awckc uaini iiioe hlaru pzwid ymgon edapi lacis jbleo
erarq iottn xtnki laass mnttx bnrdy tienv oaoub rxdrp
eirin tokvp iexnl tatya ivoer asser tztai inees jipea
fuiov kssvo ebkqy okosa tsoti onslr ldnoa ctkgo lixn
nskna igzrv icayi vucni cordn ytack sotlt kiodi raaao
cihtv issro otiob wqkhl ksqik ksqik lioko jzvab epsxz
sttbs awgot accia oizej rsepq un
```

</details>

---

## Reproducibility

Run the standalone, stdlib-only, strictly read-only verifier `verify_cat11188_11204.py` from any working directory (exit 0, zero writes, zero network calls). Companion packet files: `key_10_w24.tsv`, `key_01_w26.tsv`, `cat11188_11204_verified.json`, `REPORT_cat11188_11204.md`, and `LICENSE` (scoped MIT).
