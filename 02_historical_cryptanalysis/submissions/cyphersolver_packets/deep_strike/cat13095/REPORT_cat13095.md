# Technical Report — Catalogue #13095 (`SER no. 286`, `more nr 3`, CAW-WBH `I.301.8.664` pt. 1, PDF pp. 104–107)

## 1. Identification, Provenance & Archival Corrections

- **Catalogue entry:** `#13095` — Sevastopol to Moscow, radiogram `SER no. 286` on decaying munitions in the harbour magazines.
- **Archive shelfmark:** Central Military Archive — Military Historical Bureau (**CAW-WBH**, Warsaw), NDWP Division II, `I.301.8.664`, part 1, PDF pp. 104–107 (archive folios `103–106`; form nos. `87–90`; Polish intercept ref. `722/I–IV`).
- **Source archive copy:** `I_301_8_664_1.pdf` (`136,325,229` bytes, SHA-256 `6fea06470c016f8f18f806797b37a353c93adff694b5d04e3568cb53bef7cafd`, Wayback capture `20200703173143`).
- **Prior work credited:**
  - **dbourdeau (23 Dec 2026 screening draft note in `catalogue.json`):** recovered keyword `МОРЕ` and alternating additives `128732` / `237821` and recorded a partial unedited draft reading.
  - **`targets/dubinushka1920` and `targets/moskva1920`:** documented the identical 29-letter alternating-columnar cipher construction and `128732` / `237821` additive pair from the Polish cipher bureau key sheet (`CAW-WBH I.301.8.631` pt. 1, PDF p. 80).
- **Adjacent-page check:** PDF p. 103 (folio `102`, form `86`, `24/12` / `24/XII`, `stacja nr 14`, `kpt. Jasiuwicz`) and PDF p. 108 (folio `107`, form `91`, `718/I`, `ala de rar`, `kawalerja`) are unrelated intercepts. Radiogram `722/I–IV` is strictly contained on PDF pp. 104–107.

### Unwatermarked Native Scan Layer Provenance

Each PDF page contains two embedded JPEG layers: image 0 (the unwatermarked archival scan) and image 1 (the `3548×2880` WBH watermark overlay). Extracting image 0 directly provides unobstructed bare-ink inspection:

| PDF Page | Archive Folio | Form No. | Intercept Ref. | Dimensions | Bytes | SHA-256 |
|---:|---:|---:|---|---|---:|---|
| 104 | 103 | 87 | `722/I` | `2442×2019` | 531,184 | `8b3c76f898ea477513d4b5cf2b6ac9ec3831b459c3bbd9933f8bcdc0e91cd130` |
| 105 | 104 | 88 | `722/II` | `2435×2017` | 489,459 | `a0f3f72ad260e9e85e0d5f8c6a334770ee8ded9b7661cd1df78e1ea567083ec7` |
| 106 | 105 | 89 | `722/III` | `2444×2020` | 511,032 | `4ed1eb1abfadbc5a5f4cd19ce5c17f2e224a6083dc5b062ed661f176b60ebd2c` |
| 107 | 106 | 90 | `722/IV` | `2441×2019` | 531,474 | `c02731b477043bcb69eaee5a06e371af37ff573a9c6602ae3fcf6939a7163734` |

### Date & Addressee Findings from Bare Ink

1. **December 1920 date (`27/12` / `28/XII`):** Three independent dates on the sheets all read **December 1920** (not 28 November 1920 as listed in `catalogue.json`):
   - `p. 104 L02`: Soviet transmission header **`27/12 = 1205 =`** (27 December 1920, 12:05).
   - `p. 104` top right: Polish reception log **`2375 28/XII 1600`** (Roman `XII` with horizontal overbar and underbar).
   - `p. 107 L11`: Polish operator sign-off **`28/XII stop 1320 stop st. szer Dudek`** (Roman `XII`).
   - Preceding folio `102` (`p. 103`) is likewise dated `24/12` / `24/XII`.
2. **Addressee (`p. 104 L03`):** Bare ink reads `1205 = moskwa, cus, čreskonfrzbyru =`, corresponding to **Moscow**, **`ЦУС` / `ЧУС`** (Central Supply Administration), and **`Чрезкомвзрыву`** (dative of *Чрезкомвзрыв*, Extraordinary Commissar of Ammunition and Explosives Depots, established by RVSR Order No. 836 of 15 May 1920).

---

## 2. Cipher Mechanics & Reference Parity

- **Indicator:** Clear text on `p. 104 L04` explicitly states **`more nr 3`**.
- **29-letter Cyrillic alphabet:** `абвгдежзиклмнопрстуфхцчшщьыюя` (`ё й ъ э` omitted; `й` folded to `и`).
- **Grid (`море`, width 4):**
  ```text
  м о р е
  а б в г
  д ж з и
  к л н п
  с т у ф
  х ц ч ш
  щ ь ы ю
  я
  ```
- **Alternating-columnar numbering:** Col 1 down (`01–08`), col 4 up (`09–15`), col 2 down (`16–22`), col 3 up (`23–29`):
  - `01=м, 02=а, 03=д, 04=к, 05=с, 06=х, 07=щ, 08=я, 09=ю, 10=ш, 11=ф, 12=п, 13=и, 14=г, 15=е, 16=о, 17=б, 18=ж, 19=л, 20=т, 21=ц, 22=ь, 23=ы, 24=ч, 25=у, 26=н, 27=з, 28=в, 29=р`.
- **Reference parity:** The identical deterministic table builder reproduces `targets/dubinushka1920/key.json` (`дубинушка`, `29/29`) and `targets/moskva1920/key.json` (`москва`, `29/29`) with zero discrepancies.
- **Pair attestation in Cat #13095 (`81` aligned clean groups):** **`27 / 29`** pairs attested (`24` at `>= 2×` + `3` singletons: `10=ш`, `17=б`, `22=ь`); **`2 / 29`** (`11=ф`, `21=ц`) do not occur in `#13095`, are fixed solely by the `море` table rule, and are omitted from `key.tsv` (`27` active letter entries = `24 >= 2× + 3` singletons, `0` unused, plus the `33` terminal padding marker).
- **Additives & insertion reset:** Subtract **`A = 128732`** and **`B = 237821`** alternately (`mod 1,000,000`). Every one of the **9 insertions** resets to `A = 128732` on its first group; `B2` runs continuously across the `p. 104 → p. 105` page break (`B2.06` uses `B`, `B2.07` uses `A`).
- **Terminal padding (`33`):** `33` is appended to a 2-letter final group before adding `A`/`B`, cleanly attested **4×** (`B2.18` `387954 → 150133 = ем[33]`, `B3.07` `291565 → 162833 = ов[33]`, `B8.04` `400654 → 162833 = ов[33]`, and `B5.09` `518054 → 280233 = ва[33]` after skipping spurious duplicate `B5.08`). Doubled `3333` pads a 1-letter final group (seen in repaired `B7.08` `391154 - 237821 = 153333 = е[33][33]`).

---

## 3. Quantitative Breakdown (Programmatically Verified)

### Group-Level Audit (`93` Received Groups Across `9` Insertions)

| Category | Count | Share of 93 | Groups |
|---|---:|---:|---|
| Clean unmodified plaintext triples (`01–29`) | 70 | 75.3% | includes 3 encipherer spelling variants (`B1.02`, `B1.14`, `B2.12`) |
| Clean clerk self-corrected overwrites | 7 | 7.5% | `B1.07`, `B2.13`, `B3.04`, `B5.05`, `B6.09`, `B9.07`, `B9.10` |
| Clean terminal-`33` padded (literal) | 3 | 3.2% | `B2.18`, `B3.07`, `B8.04` |
| Clean terminal-`33` padded (after skipping dup `B5.08`) | 1 | 1.1% | `B5.09` (`518054 - B = 280233 = ва[33]`) |
| Spurious duplicated group | 1 | 1.1% | `B5.08` (`579252`, repeat of `B5.07` `279252`) |
| Single-digit bare-ink slip (valid `01–29` triple) | 5 | 5.4% | `B1.17`, `B3.03`, `B3.06`, `B7.03`, `B9.09` |
| Bare-ink digit slip (out-of-range pair `>29`) | 4 | 4.3% | `B2.10` (2-digit), `B6.07`, `B9.01`, `B9.03` |
| Non-6-digit (7-digit) group | 1 | 1.1% | `B7.08` (`3911254`) |
| Terminal garbled / truncated group at operator cutoff | 1 | 1.1% | `B9.15` (`369038 → 240306 = чдх`) |
| **Total** | **93** | **100.0%** | **80/93 (86.0%) literal clean; 81/93 (87.1%) aligned clean** |

### Whole Cipher Word Audit (`32` Cipher Words)

- **Exact unmodified received whole cipher words (standard/period Russian orthography under `й→и` folding):** **`16 / 32` (`50.0%`)** — `количество`, `огнеприпасов`, `и`, `взрывчатыя`, `вещества`, `самовозгоранием`, `и`, `взрыввеществ`, `отвозимаго`, `железнодорожных`, `и`, `паровозов`, `огнескладов`, `страшные`, `с`, `утратои`.
- **Unmodified encipherer phonetic/orthographic spellings (zero cipher/transmission slips):** **`3 / 32` (`9.4%`)** — `колосальное` (single `с`), `взрывчетых` (`е` for `а`), `угражают` (`а` for `о`).
- **Combined unmodified intact cipher words (zero transmission/clerk digit slips):** **`19 / 32` (`59.4%`)**.
- **Damaged / slip-affected / truncated cipher words:** **`13 / 32` (`40.6%`)** — `[веществ]`, `[разлагаются]`, `[и]`, `[пиротехников]`, `[химиков]`, `[огнеимущества]` (spurious duplicate `B5.08` splits the unmodified stream; intact once `B5.08` is skipped), `[составов]`, `[чрезвычайные]`, `[полномочия]`, `[могут]`, `[произойти]`, `[бедствия]`, `[неисч...]`.

---

## 4. Detailed Bare-Ink Audit of Every Overwritten, Contested, or Slipped Group

### Clerk Self-Corrections (7 Groups — Final Overwritten Layer Matches Plaintext)
- **`B1.07` (`p. 104 L07`, `331548`):** Heavy `4` overwritten directly on `6` in d5 → `202816 = тво` (`количество`).
- **`B2.13` (`p. 105 L01`, `220737`):** Bold `3` in d5 sitting on the right frame line → `092005 = ютс` (`угражают самовозгоранием`).
- **`B3.04` (`p. 105 L05`, `279449`):** Heavy `4` overwritten in d5 → `041628 = ков` (`пиротехников`).
- **`B5.05` (`p. 106 L03`, `390245`):** Heavy `4` overwritten on `6` in d5 → `261513 = неи` (`огнеимущества`).
- **`B6.09` (`p. 106 L06`, `248961`):** Heavy `4` overwritten on `1` in d2 → `120229 = пар` (`паровозов`).
- **`B9.07` (`p. 107 L09`, `231355`):** Heavy `3` overwritten on `8` in d4 → `102623 = шны` (`страшные`).
- **`B9.10` (`p. 107 L09`, `519129`):** Tall, dark diagonal `1` driven firmly through an initial `6`/`0` in d4 → `281308 = вия` (`бедствия`).

### Genuine Bare-Ink Slips & Anomalies (12 Groups — 11 Mid-Message Defects + 1 Terminal Cutoff at `B9.15`, Kept Verbatim in `groups.tsv`)
- **`B1.17` (`p. 104 L08`, `180750`):** Crisp cursive `5` in d5 (matching `5` in adjacent `388536`); yields `052018 = стж`. Repair `180760` (`d5: 5→6`) gives `052028 = ств` (`веществ`).
- **`B2.10` (`p. 105 L01`, `988684`):** Unmistakable closed-loop `9` in d1 (matching `9` in preceding `149652`) and closed `8` in d5; yields `[75]я[63]`. Repair `288634` (`d1: 9→2`, `d5: 8→3`) gives `050813 = сяи` (`разлагаются и`).
- **`B3.03` (`p. 105 L04`, `191355`):** Written across the right frame border as `191355` (yielding `062623 = хны`), with a small unexplained marginal `45` pencilled above the start of `L05` left. Repair `191345` (`d5: 5→4`) gives `062613 = хни` (`пиротехников`).
- **`B3.06` (`p. 105 L05`, `299125`):** Unmistakable closed-loop `9` in d2 (twin of adjacent d3 `9`, distinct from open-top `4` in `259345` to its left); yields `061304 = хик`. Repair `249125` (`d2: 9→4`) gives `011304 = мик` (`химиков`).
- **`B5.08` (`p. 106 L03`, `579252`):** Repeats the final five digits `79252` of immediately preceding `B5.07` (`279252`), with a retouched/slashed leading `5`. Skipping this stuttered duplicate restores additive `B = 237821` for `B5.09` (`518054 - 237821 = 280233 = ва[33]`, completing `огнеимущества`).
- **`B6.07` (`p. 106 L05`, `328970`):** Unmistakable barred European `7` in d5 (matching barred `7` in `400637` and `371647`, distinct from `6` in adjacent `289426`); yields `200238 = та[38]`. Repair `328960` (`d5: 7→6`) gives `200228 = тав` (`составов`).
- **`B7.03` (`p. 106 L07`, `268945`):** Baseline-tailed cursive `2` in d1 (matching `2` in `289426` and `291145`, distinct from open-bottom `3` in `371647` on the same line); yields `140213 = гаи`. Repair `368945` (`d1: 2→3`) gives `240213 = чаи` (`чрезвычайные`).
- **`B7.08` (`p. 106 L08`, `3911254`):** Seven crisp unedited digits in bare ink. Deleting the single extraneous `2` (d5) yields `391154`, which minus `B = 237821` gives `153333 = е[33][33]` (exact double-null padding); grammatically with plural `чрезвычайные`, expected `полномочия` (`я = 08`, `083333 + 237821`) would be `321154`.
- **`B9.01` (`p. 107 L08`, `140396`):** Closed oval-loop `9` in d5 (matching `9` in `489833` and `509434`, distinct from open V-top `4` in d2 of the same group); yields `011664 = мо[64]`. Repair `140346` (`d5: 9→4`) gives `011614 = мог` (`могут`).
- **`B9.03` (`p. 107 L08`, `420325`):** Clean cursive `2` in d5 (twin of d2 `2`), with retouched `5` in d6; yields `291593 = ре[93]`. Repair `420345` (`d5: 2→4`) gives `291613 = рои` (`произойти`).
- **`B9.09` (`p. 107 L09`, `159352`):** Crisp `3` in d4 (matching `3` in `389536`, distinct from d6 `2`); yields `030620 = дхт`. Repair `159252` (`d4: 3→2`) gives `030520 = дст` (`бедствия`).
- **`B9.15` (`p. 107 L10`, `369038`):** Crisp six digits yielding `240306 = чдх` right after `B9.14` (`еис`), followed immediately by `stop stacja nr 11 stop 28/XII stop 1320 stop st. szer Dudek` with no `tčk` and no sender signature — indicating the reception broke off mid-word (`неисч...`).

---

## 5. Complete Archival Transcription, Cleaned Reading, and English Translation

### Line-by-Line Archival Transcription (`PDF pp. 104–107`)

```text
p.104 (f.103, 722/I) HDR1: [Stamp] 2. Sekcja 1. Pluton / Kompanji Radjotelegraficznej Nr ... / (Stacja Nr 5.)
p.104 (f.103, 722/I) HDR2: [Routing] Nacz. Dow. W. P. Sekcja szyfr. oddz. II. / [crossed out: Dow. 6. Armji oddz. II oficer szyfr.]
p.104 (f.103, 722/I) HDR3: [Red pencil] B. Pilny i Tajne | [Log] 2375 28/XII 1600 | 722/I | 103
p.104 (f.103, 722/I) L01: tner de ser = msk iz ecf
p.104 (f.103, 722/I) L02: čerez ser = nr 286, v 181 gr 120 sl 27/12 =
p.104 (f.103, 722/I) L03: 1205 = moskwa, cus, čreskonfrzbyru =
p.104 (f.103, 722/I) L04: more nr 3 tčk v pogrebah i skladah
p.104 (f.103, 722/I) L05: sewastopolxskih buht soderžitsă
p.104 (f.103, 722/I) L06: 170351, 398323, 320958, 399325, 290645, 479326,
p.104 (f.103, 722/I) L07: 331548, 399247, 279961, 369023, 180360, 370648,
p.104 (f.103, 722/I) L08: 421060, 479341, 359360, 388536, 180750, zpt, do sih
p.104 (f.103, 722/I) L09: por nepoddaŭqicsă učtu tčk imieŭtsa
p.104 (f.103, 722/I) L10: točnăă svedenija čto v nekotoryh skladah
p.104 (f.103, 722/I) L11: 411461, 470645, 150755, 320636, 200237, 440623
p.105 (f.104, 722/II) L01: 418959, 428035, 149652, 988684, 380161, 259623, 220737
p.105 (f.104, 722/II) L02: 257937, 410359, 379450, 151345, 387954, tčk nemedlă
p.105 (f.104, 722/II) L03: ni minuty dajte sŭda maksimalxnoe
p.105 (f.104, 722/II) L04: količestvo nadležnyh 250061, 399836, 191355- [marginal 45 above L05 left]
p.105 (f.104, 722/II) L05: 279449, 259345, 299125, 291565, dlă učetaj sajtič
p.105 (f.104, 722/II) L06: morskih 411461, 470649, 279447, 289849,
p.105 (f.104, 722/II) L07: i art specialistov na administrativ
p.105 (f.104, 722/II) L08: noe dolžnosti tčk neobhodimo
p.105 (f.104, 722/II) L09: takže sročno datx trofkomu opredelennye
p.106 (f.105, 722/III) L01: ukazanija otnositelxno razmerov
p.106 (f.105, 722/III) L02: i categorij 290760, 400534, 138946, 399435,
p.106 (f.105, 722/III) L03: 390245, 250328, 279252, 579252, 518054, i predosta-
p.106 (f.105, 722/III) L04: vitx vozmožnoe moličestvo 310251,
p.106 (f.105, 722/III) L05: 390547, 289048, 529439, 391038, 289426, 328970,
p.106 (f.105, 722/III) L06: 400634, 248961, 400637, 400360, tčk lone / neobho
p.106 (f.105, 722/III) L07: dimo polučitx 371647, 510644, 268945, 500136
p.106 (f.105, 722/III) L08: 250351, 499422, 291145, 3911254, v smysle
p.107 (f.106, 722/IV) L01: ispolne niă mestnymi organami moih
p.107 (f.106, 722/IV) L02: ukazanij v oblasti ohrany 290158,
p.107 (f.106, 722/IV) L03: 388325, 318935, 400654, i predostavlenija dlă
p.107 (f.106, 722/IV) L04: razgruzki uborki i rabočej sily zpt,
p.107 (f.106, 722/IV) L05: peredvižnyh sredstv [crossed out] i gorŭčej smesi
p.107 (f.106, 722/IV) L06: tčk vse eto diktuetsă sozdavšejsă obstanov
p.107 (f.106, 722/IV) L07: koe trebovanie momenta tčk v protivnom
p.107 (f.106, 722/IV) L08: slučaie 140396, 489833, 420325, 509434, 330037,
p.107 (f.106, 722/IV) L09: 440723, 231355, 389536, 159352, 519129, 181252
p.107 (f.106, 722/IV) L10: 528041, 290058, 389126, 369038, stop stacja nr 11 stop
p.107 (f.106, 722/IV) L11: 28/XII stop 1320 stop st. szer Dudek [right margin: 16.45, signature, red stamp PODPORUCZNIK I DOWÓDCA]
```

### Cleaned Russian Reading

> Море № 3. В погребах и складах севастопольских бухт содержится колосальное количество огнеприпасов и взрывчетых [веществ], до сих пор неподдающихся учету. Имеются точныя сведения, что в некоторых складах взрывчатыя вещества [разлагаются] [и] угражают самовозгоранием. Немедля ни минуты дайте сюда максимальное количество надежных [пиротехников] и [химиков] для учета и [сортировки?] морских взрыввеществ и арт. специалистов на административные должности. Необходимо также срочно дать трофкому определенные указания относительно размеров и категорий отвозимаго [огнеимущества] и предоставить возможное количество железнодорожных [составов] и паровозов. Мне необходимо получить [чрезвычайные] [полномочия] в смысле исполнения местными органами моих указаний в области охраны огнескладов и предоставления для разгрузки, уборки и рабочей силы, передвижных средств и горючей смеси. Все это диктуется создавшейся обстановкой [как] требование момента. В противном случае [могут] [произойти] страшные [бедствия] с утратой [неисч...]

### English Translation

> More no. 3. The magazines and depots of the Sevastopol bays contain a colossal quantity of ammunition and explosives, hitherto impossible to inventory. Exact reports exist that in certain depots the explosives [are decomposing] [and] threaten spontaneous combustion. Without losing a single minute, send here the maximum number of reliable [pyrotechnicians] and [chemists] for accounting and [sorting/handling?] of naval explosives, and artillery specialists for administrative posts. It is also necessary urgently to issue definite instructions to the Trophy Commission (trofkom) regarding the scale and categories of evacuated [ordnance property], and to provide the maximum possible number of railway [trains] and locomotives. It is necessary for me to receive [extraordinary] [powers] so that local organs execute my instructions in the area of guarding the ammunition depots and supplying [means] for unloading, clearing, and labour, transport vehicles, and fuel mixture. All of this is dictated by the situation that has arisen as a demand of the moment. Otherwise terrible [disasters] [may] [occur] with the loss of [incalc...]
