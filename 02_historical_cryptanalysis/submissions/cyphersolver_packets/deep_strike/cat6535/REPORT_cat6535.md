# Analysis Report: Soviet SWET Radiogram Nr 406 (`Catalogue #6535`, 20 May 1921)

## 1. Archival Witness & 6x Bare-Ink Paleographic Audit

- **Catalogue record:** `#6535` — *Soviet cipher radiogram no. 406, Berlin to Moscow, 20 May 1921* (Yuri Lutovinov, Berlin mission, relaying for Boris Stomonyakov -> Georgy Chicherin, NKID Moscow).
- **Archival shelfmark:** Central Military Archive - Military Historical Bureau, Warsaw (`CAW-WBH`), Naczelne Dowodztwo Wojska Polskiego, Oddzial II, `I.301.8.660`, part 5 (`I_301_8_660_5.pdf`), PDF pp. 4-5 (archival pencil foliations `563` and `564`; Torun blue-pencil file `3501`; ink sheet markers `No IV b` on p. 4 and `No V b.` on p. 5).
- **Printed Polish intercept form:** `Radjotelegram.` with red station stamp `Stala Stacja Radiotelegraficzna Torun. / L. dz. ...`, callsigns `z poz` (Nauen/Berlin) `do msp` (Moscow), and `Dopiski sluzbowe: Ciag dalszy.` on both continuation sheets. The reception timestamp line is blank on continuation sheets `IV b` and `V b`.
- **Clear radio heading (p. 4, 6x verified):**
  - Line H1: `nr. 275  berlin  w 97  21-` (relay serial 275, word/group count 97, relay day 21).
  - Line H2: `tschitscherin  moskau  funkspruch  numer 406  mo 20 mai 1921  swet-` (`numer` inked with single `m`; `mo` inked where `vom` is customary; `swet-` tucked under `1921` at right margin).
- **Clear closing (p. 5, 6x verified):** `30000 - lutowinow ar.` (written with standard German cursive breve over `u`).
- **Catalogue OCR corrections verified on native scans:**
  - Opener `raw[0]` is unambiguously **`80626`** (catalogue verification note read `90626`).
  - First body group `raw[1]` is unambiguously **`94104`** (catalogue verification note read `04104`).
- **6x bare-ink audit of all 86 groups (430 digit slots):**
  - Every inked digit across all 13 lines (`p. 4` L01-L07, `p. 5` L08-L13) is written in clean, sharp calligraphic ink with zero illegible blurs.
  - Five physically incomplete/dotted groups appear verbatim on the Polish sheet (total `6` missing digits, `0` missing full groups, `0` duplicate groups):
    1. `L04G3` (`raw[21]`): inked **`275.0`** (explicit middle ink dot at slot 3 -> masked `275?0`, aligns to `сообщи[?9]` -> `59` = `ть`).
    2. `L06G6` (`raw[36]`): inked **`2.280`** (explicit ink dot at slot 1 -> masked `2?280`, aligns to `тор[?5]тделом` -> `55` = `го`).
    3. `L07G5` (`raw[42]`): inked **`475`** (3 digits only -> masked `475??`, aligns to `ствмоня[3?]в` -> `36` = `ко` and `пр[0?]нять` -> `01` = `и`).
    4. `L07G7` (`raw[44]`): inked **`7549`** with a tiny clerk superscript **`?`** directly over `49` (-> masked `7549?`, aligns to `совнар[8?]за` -> `89` = `хо`).
    5. `L12G4` (`raw[76]`): inked **`1899`** (4 digits only -> masked `1899?`, aligns to `в[4?]ду` -> `49` = `ви`).
  - Counter `L12G5` (`raw[77]`) is inked **`0075`** (two leading zeros instead of `00075`). Minor clerk marks: short underline dash under `3` in `47733` (`L03G5`) and small ink dot above `7` in `78475` (`L11G5`).
  - **Key bare-ink finding:** Because every non-missing digit is calligraphically unambiguous at 6x zoom, the remaining `13` corrupted intact pairs are genuine wireless Morse reception slips inked verbatim by the Torun operator, NOT transcription errors. No bare-ink digit is altered in `transcription.txt` or `decode_positions.tsv`.

## 2. Prior Work & Attribution

- **Russian SWET system (`targets/swet1921/`):** The 96-cell 2-digit Russian substitution table (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`), decimal indicator table (`targets/swet1921/decimal.txt`, SHA-256 `b52254cb0447f19233f049bc83ffc84275ba79b9aaed012b03eee4dad61fd434`), and framing rules were recovered by **Craig Vander Galien** (PR `#2420`, 14 Dec 2026). Zero cells were modified here.
- **20-column Order `073a` (`targets/kametsky1921no506/key.json`):** Order `073a` (`w = 20`: `0 10 4 6 14 2 12 9 8 3 13 15 1 11 16 5 17 18 19 7`) does not appear in `targets/swet1921/pool.tsv`, `pool_added.tsv`, or `targets/swet1921_latin/orders.tsv` (which has no `073` row). It is inherited unchanged from `targets/kametsky1921no506/key.json` (SHA-256 `0f387841c8337061870c7ab1059dde1ed7ec596f420b56bf53ed7075a759385d`, PR `#3146`, contributor `agp1p7`, matching David Oranchak's 21 Dec 2026 order in `#3005`). Catalogue `#6535` is an independent second Russian dispatch confirming Order `073a` with zero free parameters.
- **Prior-art check:** Catalogue `#6535` (Nr 406, 20 May 1921) is open in `catalogue.json`, absent from `targets/swet1921/`, `targets/swet1921_latin/`, `targets/lutovinov1921*`, and open/closed repository issues and PRs checked against `HEAD`. No published same-number plaintext was located in *Dokumenty vneshnei politiki SSSR* vol. IV or *Sovetsko-germanskie otnosheniia* vol. II.
- **Method classification:** Zero-free-parameter replay against frozen upstream key material (clear headers identify Berlin, Moscow, Chicherin, Lutovinov, 20 May 1921, and `swet`; ciphertext-only with respect to key material in that no new key parameter was fitted to `#6535`).

## 3. Exact Framing, Indicators & Column Structure

- **Raw groups:** `86` total (`1` opener `raw[0]=80626`, `3` 25-group counters at `raw[25]=00025`, `raw[51]=00050`, `raw[77]=0075`, and `82` body groups). Block counts align cleanly at every counter (`24` body groups + `1` opener = `25` before `00025`; `25` before `00050`; `25` before `0075`; `8` tail groups `raw[78..85]` ending with late indicators `raw[83..84]` and terminal padded group `raw[85]=30000`).
- **Dual decimal indicators (`targets/swet1921/decimal.txt`):**
  - Early (`body[0..9]` digit index 2): `1911210507` -> `a = 072` (1-dot International Morse `2 <-> 3` slip from `073`), `c = 387` (1-dot Morse `7 <-> 6` slip from `386`).
  - Late (`raw[83..84]` = `40906 92963`): `4090692963` -> **`e = 386`** (exact payload length), **`b = 073`** (exact order code).
- **Payload length & terminal fill:** `82 * 5 - 10` (early digits) `- 10` (late groups) `= 390` digits, ending in `0000` (`terminal_zero_fill = 4`) -> **`386` payload digits (`193` pairs)**, matching `e = 386` exactly.
- **Column lengths (`n = 386`, `w = 20`):** `386 = 19 * 20 + 6`, so grid columns `0..5` have length **`20`** and columns `6..19` have length **`19`**.

## 4. Quantitative Verification & Disjoint Statistical Controls

- **Status:** **Decoded (read in part — continuous Russian with local wireless reception noise).**
- **Strict unmodified whole-word accuracy:** **`32 / 47` (`68.1%`)** exact unmodified Russian words (counting all `5` missing-digit words, `9` Morse-slip words, and `1` multi-pair garble word against the exact count; zero silent repairs).
- **Intact-pair accuracy:** **`174 / 187` (`93.0%`)** exact scored intact pairs (`174 / 193 = 90.2%` of all pairs; `6` pairs contain a physically missing `?` digit; `13` intact pairs carry bare-ink wireless reception slips).
- **Intact-character accuracy:** **`246 / 266` (`92.5%`)** decoded characters from intact pairs.
- **Systematic 1-dot International Morse slips observed on bare ink:**
  - `7` (`--...`) <-> `6` (`-....`): `5x` (`r48[1]` in `хорошв`->`хорошо`, `r57[4]` in `большви`->`большои`, `r41[2]` in `нуждсе`->`нужды`, `r21[1]` in `персонаш`->`персонале`, `r50[1]` in `ствмоня[3?]в`->`стомоняков`, plus early indicator `c=387` vs `386`).
  - `8` (`---..`) <-> `7` (`--...`): `3x` (`r74[4]` in `внешкарг`->`внешторг`, `r64[0]` in `сел`->`был`, `r16[1]` in `совнаипиза`->`совнархоза`).
  - `9` (`----.`) <-> `0` (`-----`): `1x` (`r44[3]` in `7549`, paired with `r29[1]=5`, in `птьдседатель`->`председатель`).
- **5,000-trial Monte Carlo controls (strictly disjoint Russian 3-gram model built from `124` upstream `targets/swet1921/texts/*/ru.txt` dispatches, `52334` chars, seed `20261229`):**
  - `20`-column order permutation: `real = -9.0045` vs `null = -10.2430 +/- 0.1949`, **`z = +6.36`**, **`0 / 5000` exceedances** (`p <= 0.0002`).
  - `100`-cell substitution-table permutation: `real = -9.0045` vs `null = -10.1176 +/- 0.3465`, **`z = +3.21`**, **`0 / 5000` exceedances** (`p <= 0.0002`).
  - `386`-digit payload-stream permutation (holding `?` fixed): `real = -9.0045` vs `null = -10.2431 +/- 0.1957`, **`z = +6.33`**, **`0 / 5000` exceedances** (`p <= 0.0002`).

## 5. Readings (Raw Unedited Output Strictly Separated from Cleaned Russian & Translation)

### 5.1 Raw Unedited Mechanical Output (Zero Repairs, Word-Segmented — 47 Words)

```text
просит пр[0?]нять на службу внешкарг берлин инженер гинис лев петрович оспвеявляя что сел заведующим тор[?5]тделом совнаипиза в баку и что его хорошв знает бывшии птьдседатель совнар[8?]за баку соловьев. в[4?]ду большви нуждсе в персонаш прошу проверить и срочно сообщи[?9] могу ли взять гиниса инженером во внешторг берлин ствмоня[3?]в
```

### 5.2 Cleaned Russian Reading (Editorial Restorations in Square Brackets)

> Просит пр[и]нять на службу Внеш[то]рг Берлин инженер Гинис Лев Петрович, [..за]являя, что [бы]л заведующим тор[го]тделом Совна[рхо]за в Баку и что его хорош[о] знает бывшии п[ре]дседатель Совнар[хо]за Баку Соловьев. В[ви]ду больш[о]и нужд[ы] в персона[ле] прошу проверить и срочно сообщи[ть], могу ли взять Гиниса инженером во Внешторг Берлин. Ст[о]моня[ко]в

### 5.3 English Translation

> Engineer Lev Petrovich Ginis requests to be hired into the service of Vneshtorg Berlin, [stating] that he was head of the trade department of the Sovnarkhoz [Council of National Economy] in Baku and that the former chairman of the Baku Sovnarkhoz, Solovyov, knows him well. In view of the acute shortage of personnel, I ask you to vet him and urgently advise whether I may hire Ginis as an engineer for Vneshtorg Berlin. Stomonyakov.

## 6. Historical Context

Boris Spiridonovich Stomonyakov (head of the RSFSR Trade Representation — *Torgpredstvo* / Vneshtorg — in Berlin, transmitting via Yuri Lutovinov's NKID diplomatic radio channel) asks Moscow for urgent vetting of engineer Lev Petrovich Ginis, a former Baku Sovnarkhoz trade official, citing former Baku Sovnarkhoz chairman Solovyov, during the May 1921 staffing expansion of the Berlin trade mission immediately following the 6 May 1921 Soviet-German provisional trade agreement.
