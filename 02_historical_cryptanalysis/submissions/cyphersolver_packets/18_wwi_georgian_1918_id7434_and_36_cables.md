# Cyphersolver Submission — Georgian 1918 Diplomatic Traffic: Catalogue `7434` (`SODET`/`GANZI` Polybius) + 36 Mkhedruli Cables (`3619–3621`, `7390–7422`)

> **Prior-work & attribution note:** Checked against `dbourdeau/cyphersolver/catalogue.json`, `SOLVED_CATALOGUE.md`, `targets/`, and live issues — all listed catalogue IDs currently stand open (`outcome: None`, *"Listed as undeciphered by the WWI Cipher Repository"*). These solutions were also emailed to Dr. George Lasry for `ww1ciphers.com` and are filed here with complete keys, raw unedited outputs, garble notes, and zero-dependency verifiers.

This submission covers two distinct cipher systems used by Georgian Foreign Minister **Akaki Chkhenkeli** and the Democratic Republic of Georgia delegation (Berlin <-> Tiflis, June–December 1918), covering **37 currently open Cyphersolver entries (`outcome: None`)**.

## Part A — Catalogue `7434` (`PAAA RZ 201/7309`, image 289, 18 June 1918)
- **Cipher system:** Standard `5 × 5` A–Z Polybius square with row keyword **`SODET`** and column keyword **`GANZI`** (Georgian *ganzi/gandzi* = treasure), encoding French-romanized Georgian (`ch` = sh/ch, `th` = aspirated t).
- **Mechanical attestation split (`155` digraphs):** **`19` active entries = `17` attested `>= 2×` + `2` singletons (`1×`: `tg=u`, `ti=z`)**. Zero `0`-occurrence entries (`da=l, dg=k, di=o, dn=m, dz=n, ei=t, en=r, ez=s, oa=g, on=h, oz=i, sa=b, sg=a, si=e, sn=c, sz=d, tg=u, ti=z, tn=v`).
- **Verbatim 155 digraphs:**
  `sa si en da oz dz oz ei tn en sg dn si ei oz oz tn dz oz ez oz sg en sg tn oz ez ei sg dz sg en sg tn oz ei sg en oz dg si da sn on si dg en tg da di sa sg sg en sz sg sz tn sg ei on sn si en ei oz da oz ei dg tn si dz oz sg en sg tn oz sn oz ei on en sg sn si en ei oz da oz sn dz di sa si sa oz ei sg tn ei sg tn oz ez sz en di ti si sz dn di oa tn si sn oz ei sn si en ei oz da oz sg dg ez sg dg dn si dg sg en oa sg ei dn oz sz oz ez ei sn on si dz dg si da oz`
- **Raw unedited decode (`155/155 = 100.0%` forward re-encryption):**
  `berlinitvrametiivnisiaravistanaravitarikelchekrulobaardadvathcertilitkveniaravicithracertilicnobebitavtavisdrozedmogvecitcertiliaksakmekargatmidistchenkeli`
- **Spaced Georgian:** *berlini tvrameti ivnisi aravistan aravitari kelchekruloba ar dadvath certili tkveni ara vicith ra certili cnobebi tav tavis drozed mogvecit certili ak sakme kargat midis tchenkeli*
- **English Translation:** *Berlin, 18 June. Do not conclude any treaty whatsoever with anyone. STOP. We know nothing at all from you. STOP. Send us news in due time. STOP. Here matters are going well. Tchenkeli.*
- **Classification:** **Read** (`155/155` exact, `0` garbles).

## Part B — 36 Georgian 5-Figure Diplomatic Telegrams (`IDs 3619–3621`, `7390–7422`; Aug–Dec 1918)
- **Cipher system:** Exact algebraic substitution over the 33-letter Georgian Mkhedruli alphabet (`ა=0, ბ=1, გ=2, ..., ჰ=32`):
  `C(k) = B + ((2 * k) mod 33)` (2-digit numeric output, repacked into 5-digit groups), with the **2-digit base key `B` (`10, 12, 14, 16, 18, 20, 24`) embedded directly as a plaintext indicator at digit positions 5–6 in `34/36` telegrams**.
- **Aggregate verification:** **`36/36` telegrams (`5,726` total Georgian letters)**, **`100.0%` forward re-encryption**, **`98.67%` mean clean letter rate** (garbles/illegible `?` groups preserved verbatim in the JSON ledger), out-of-sample Georgian 4-gram LM permutation control **`z = +7.91σ`** (`N = 500`).
- **Independence & comparison note (amended 18 Dec 2026):** `3619`, `3620`, and `3621` (NARA T136 roll 98) were scraped from `ww1ciphers.com` under `-unidentified` (`"Not deciphered"`, zero mention of Mark Allan) on `2026-12-15` and solved simultaneously with `7390–7422` the same day before Mark Allan's solutions appeared there. Across all 37 messages: `7434` matches `ww1ciphers.com` `155/155`; all 36 five-figure cables match `36/36` on base key `B` (`9/36` char-for-char, `27/36` differ only in raw-slip vs editorial emendations, plus `7391` where our raw output prints `მანდ | ქათინურებსუთავაზებენ` vs `ww1ciphers.com`'s `[…]`).
- **Representative highlights:** `7396` (*"I received Ramishvili's letter; the conference question is still unclear; recognition of Georgia should take place within one week"*), `3621` (*"A general peace is certain... no fear neither from Turkey nor from Russia... Wilson's..."*), `7418` (*"The French Embassy in Bern listened attentively to Sumbatov... the American Embassy in Bern has already sent the memorandum to Wilson"*).

### Complete Ledger of All 36 Open Cyphersolver IDs (Full Mkhedruli + Latin Transliterations in `wwi_ciphers_wave2/data/results_diplomatic_wave2.json`)

| Cat. ID | Date | Base `B` | Letters | Clean % | LM `z` | Raw Latin Transliteration (Opening) |
|---|---|---:|---:|---:|---:|---|
| `3619` | 9 October 1918 | `18` | `37` | `86.05%` | `5.26σ` | `turkebmaz[14]vishek'ran | [?]?? | [?]?? | [?]?? | [?]?? | [?]?? | ts'inandeli | ...` |
| `3620` | 9 October 1918 | `18` | `26` | `100.0%` | `5.43σ` | `moment'isa | batumisdabrunebats` |
| `3621` | 13 October 1918 | `10` | `127` | `99.22%` | `5.37σ` | `saertozaviuech'velia | naq'opi | ertak'avshiri | sakartvelos | aravitarishishiar...` |
| `7390` | 23 August 1918 | `20` | `37` | `94.87%` | `5.65σ` | `batumeleb | [?]??mamimartonosmaletism | [?]??tavrobas` |
| `7391` | 8 September 1918 | `24` | `24` | `100.0%` | `4.46σ` | `mand | katinurebsutavazeben` |
| `7392` | 13 September 1918 | `14` | `49` | `100.0%` | `5.18σ` | `sazghvrebissak'itkhijerargadats'q'vet'ilaarisdidibrdzola` |
| `7393` | 25 September 1918 | `14` | `57` | `100.0%` | `4.57σ` | `akhaltsikheakhalkalakichven | t'alaatmats | k'avk'asiashi | t'alaati | arkhdeba ...` |
| `7394` | 6 October 1918 | `18` | `137` | `93.84%` | `6.41σ` | `mtavrobam | elchisaban | osmalets[00][00]gaq'avs[0][00]jarebiamierk'avk'asiidabr...` |
| `7395` | 14 October 1918 | `10` | `22` | `100.0%` | `5.14σ` | `batumisa | neit'ralelchebis` |
| `7396` | 14 August 1918 | `16` | `143` | `100.0%` | `7.33σ` | `ramishvilists'erilimivighe | k'onperentsiissak'itkhijerk'idevgamourk'vevelia | s...` |
| `7397` | 19 August 1918 | `18` | `159` | `100.0%` | `7.06σ` | `p'asukhadgvarjalisdep'eshisaabkhaztashesakhbgat'q'obinebtromjerarvitsitrodismokh...` |
| `7398` | 20 August 1918 | `12` | `104` | `99.05%` | `5.72σ` | `ek'onomiuri | p'olit'ik'uri | sheutankhmlobaormok'avshireta | sak'maodzalebiiq'o...` |
| `7399` | 22 August 1918 | `10` | `71` | `98.61%` | `6.17σ` | `seskhiskhelshek'rulobaskhelimovats'eret | [?]?? | p'resamtavisheik'avososmaletis...` |
| `7400` | 30 August 1918 | `16` | `422` | `97.46%` | `8.11σ` | `said[6]od | gech'[68]maniarusetiskhelshek'rulobakhelmots'eriliarat'ipik'atsiaert...` |
| `7401` | 8 September 1918 | `24` | `519` | `99.81%` | `7.06σ` | `ekvsgastsvalesrat'ipik'atsiebirusetmadagermaniamromlisdzalitchvenitsnobauk'vepak...` |
| `7402` | 11 September 1918 | `10` | `121` | `100.0%` | `6.56σ` | `didvezirma | envrpashis | kartuljarsabkhazebiauk'liamots'inavep'irebisamkhedrosa...` |
| `7403` | 13 September 1918 | `14` | `291` | `98.98%` | `7.17σ` | `sruliadsaidumlod | akakhladidibrdzolaasazghvrebisshesakheb | t'alaatpashadazhine...` |
| `7404` | 20 September 1918 | `14` | `121` | `100.0%` | `6.58σ` | `shiprianidep'eshitmatsnobetramdenitutuniatkvensgank'argulebashmramdenisrapasatsh...` |
| `7405` | 29 September 1918 | `14` | `176` | `96.17%` | `6.84σ` | `t'alatpashastan | mok'avshireebtan | dagvibrundesakhaltsikheakhalkalaki | [?]?? ...` |
| `7406` | 1 October 1918 | `14` | `43` | `100.0%` | `5.04σ` | `gamot'anagermaniidan | tutuns | tutunis | neba | gatsvmis` |
| `7407` | 6 October 1918 | `10` | `197` | `100.0%` | `7.67σ` | `osmalets | jarebi | akhaltsikhis | akhalkalakismazrebits | chvenmajarebmaundadai...` |
| `7408` | 8 October 1918 | `10` | `39` | `97.5%` | `6.52σ` | `d[2]semdesakartvelodangermaniashigamot'anili` |
| `7409` | 12 October 1918 | `10` | `237` | `98.34%` | `6.2σ` | `akhaltsikhisdaakhalkalakisdaakhalkalkisdatmrbisshesakhebturkeztankhelshek'ruloba...` |
| `7410` | 27 October 1918 | `14` | `69` | `100.0%` | `5.63σ` | `mtavrobisdelegat'ebs | delegat'ebimushataint'ernatsionnalze | sazavok'onpejentsa...` |
| `7411` | 2 November 1918 | `18` | `67` | `98.53%` | `5.34σ` | `batumits | ant'ant's | ant'ant's | akaurishetankhmeba | khart[00]tkvens | aderbe...` |
| `7412` | 7 November 1918 | `10` | `34` | `100.0%` | `4.81σ` | `somkhebis | samkhretit | rizedan | aderbijani` |
| `7413` | 13 November 1918 | `14` | `18` | `100.0%` | `2.71σ` | `inglisshi | saprangets` |
| `7414` | 20 November 1918 | `14` | `181` | `100.0%` | `6.65σ` | `gagzavnetdelegat'iiasshigamiandevitgabeduladdatsvadamouk'ideblobisa | aravitarid...` |
| `7415` | 24 November 1918 | `10` | `306` | `99.35%` | `6.56σ` | `ganzrakhuliak'ievshik'onperentsiauk'rainisdonissakartvelrsealokhalisejaris | lev...` |
| `7416` | 26 November 1918 | `10` | `216` | `100.0%` | `7.22σ` | `chemigantavisuplebamizanshets'oniliamkholodsaamisatvisuk'etesiaakedants'avidedag...` |
| `7417` | 28 November 1918 | `10` | `237` | `100.0%` | `7.04σ` | `ghambashidzetkhoulobsdauq'oneblivdelegatsiaslondonshisadatsmasniadagimomzadebuli...` |
| `7418` | 1 December 1918 | `10` | `548` | `100.0%` | `7.6σ` | `saprangetissaechombernshimtavrobismondobilobitq'uradghebitmoisminasumbatovidagad...` |
| `7419` | 5 December 1918 | `10` | `260` | `99.24%` | `6.11σ` | `d[2]sesmivdivarbernshiikidanvetsdebip'arizshiakdainishnadroebitbakradzeavaloviga...` |
| `7420` | 4 November 1918; received 28 November 1918 | `10` | `245` | `98.79%` | `7.39σ` | `osmavetiemorchilebaant'[90]nt's | uardanelsaghebeogermanelebisachkarodtslianst'a...` |
| `7421` | Received 20 November 1918 | `10` | `241` | `99.59%` | `7.07σ` | `sakmetaminist'?at | evgenigegech'k'ori | shendarcheboikelchatrazedatsmiighebopot...` |
| `7422` | 16 October 1918 | `10` | `145` | `96.67%` | `6.31σ` | `chvenidamouk'idepjobistvissaagit'ats?otsach'iroadaitishn?soarmomaugenlebiskhvada...` |
