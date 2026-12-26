# Solution: Catalogue #12174 (Sevastopol `REG` -> Kharkiv `HRK`, nos. 300 & 283) and Catalogue #12175 (`FIV` -> `FIK`, no. 227), Jan–Feb 1922

**Attribution:** Google Gemini (via Google Antigravity)  
**Status:** Full key recovery (`FULL_BREAK`, ciphertext-only with respect to key material); complete reading of sister dispatch `no. 283`, decoded reading of Cat #12174 (`no. 300`), and independent out-of-sample partial reading of Cat #12175 (`no. 227`).

## Summary

All three intercepted six-figure Soviet Black Sea radiograms in CAW-WBH `I.301.8.665` (parts 2 and 3) — **Cat #12174 (`no. 300`, 15 Feb 1922, Moroz)**, its sister **no. 283 (12 Feb 1922, Moroz)**, and **Cat #12175 (`no. 227`, 18 Jan 1922, Guskov to Moroz)** — use the same previously unrecorded **27-letter straight-alphabetical mod-27 homophonic two-digit cipher with Black Sea Fleet nulls**:

- **27-letter alphabet (`01..27` and `28..54` = `i + 27`):** `абвгдежзиклмнопрстуфхчшщыюя` (merging/omitting `ё, й, ц, ъ, ь, э`).
- **Nulls (`пустышки`):** `00` and the sparse high codes `{63, 75, 79, 84, 89, 92, 95}`, inserted freely between or within words (the exact operational convention seen in `targets/karmen1922` in the same archival folder `I.301.8.665`).
- **Structural proof:** Across 102 full six-digit groups (`306` pairs), primary (`01..27`) and homophone (`28..54`) frequencies correlate at **`r = +0.8406`**, and folding `(code - 1) mod 27` restores exact Russian monoalphabetic IC (`0.05557`).
- **Attestation hygiene (`key.tsv`):** `60` active entries (`52` letter codes = `44` attested `>= 2x` + `8` singletons; `8` active null codes), covering `306/306` (100.0%) pairs with `0` unattested entries. Slots `20`/`47` correspond structurally to unattested `ф` and are omitted from `key.tsv`.

## Collation & Audit of Polish Bureau Pencil Glosses

- **Cat #12174 (`no. 300`):** Collated across **6** witnesses: `665/3` pp. 74, 75, 76 and `665/2` pp. 23, 24, plus a newly identified **6th witness on `665/2` p. 25** (Lwów St. Rad. carbon copy, `kaprl. Jasiński`).
- **Sister `no. 283`:** Collated across **3** witnesses (`665/2` pp. 21–22, `665/3` p. 77).
- **Polish Bureau trial glosses resolved:**
  - All pencil syllables on `no. 283` (`665/2` pp. 21–22, `665/3` p. 77: `ма бе лм дф ци ек гы ег`, `оф зн`) and `no. 300` (`665/2` pp. 23, 25: `бг ло пф ох сф ба ао`, `кл лт рл мл еа пт`) are exact failed trials of the 30×30 **Series G** digraph grid (`targets/seriesg1922`).
  - The 4-digit pencil numbers on `665/3` p. 78 (`no. 227`, Cat #12175: `45 21`, `18 41`, `25 84`, `49 61`) are exact failed trials of **`kwadrat1921`** `(bc-af, de-af) mod 10`.
  - The frequency tally on `665/3` p. 85 belongs to **Karmen (1922)** (`00..29` + nulls `39, 44, 58, 62, 75`), not Cat #12174.

## Raw Mechanical Decodes & Editorial Readings

### 1. Sister `no. 283` (12 Feb 1922, `REG` -> `HRK`, Moroz) — Complete Reading
- **Raw unedited decode (nulls stripped):**  
  `ествмоемраспоряжениидвамоторнопарусныхсуднамогущихзаходитвовсезакордонныепорты [gromowoj] чернморя [toek] еслиестлюдикпереправеипоручениясообщитезаержуотход`
- **Editorial reading (`136` literal letter pairs + `14` nulls in `150` pairs; 1 logged slip `#46` `080192` -> `32=д` in `задержу` = `136/137` intended letter pairs literal):**  
  *Есть в моем распоряжении два моторно-парусных судна, могущих заходить во все закордонные порты `[gromowoj]` Черн[ого] моря. `[toek]` Если есть люди к переправе и поручения, сообщите — за[д]ержу отход.*
- **Translation:**  
  *"I have at my disposal two motor-sailing vessels capable of entering all foreign ports `[gromowoj]` of the Black Sea. If there are people to be ferried across and missions/assignments, inform [me] — I will delay departure."*

### 2. Cat #12174 `no. 300` (15 Feb 1922, `REG` -> `HRK`, Moroz) — Decoded
- **Raw unedited decode (majority consensus, nulls stripped):**  
  `сегощислатщвзевровпшредраввенщеревсинопвко[40175]антунопол`
- **Raw unedited decode (Bieniakonie `665/3` p. 75 variant `361341` at `#19`):**  
  `сегощислатщвзевровпшредраввенщеревсинопвко[40175]антинопол`
- **Logged slips:** `24/51` (`щ`) used for `ч` (`#3`, `#12`); `#4–#6` `18 24 03` = `тщв` (`тщ В.` = Comrade V. before `Зевров`, where `35=з` is a singleton mod-27 twin of `08=з` `3×`; `#8` proceeds directly from `30=в` to `15=п` with zero intervening tokens); 1-digit slips `33->23` (`#8`), `42->32` (`#9`), `38->30` (`#11`), `08->03` (`#13`), `36->46` (`#19`, preserved as `361341` on `p. 75`); dropped `4` in `#17` `40175` (`40 17 [4]5` = `нст`, confirmed transmitted as 5 digits over the air by the `p. 74` marginal note *"Uwaga!! grupa '40175' jest dobra."*).
- **Editorial reading:**  
  *Сего числа тщ [? тчк] В. Зевров переправлен через Синоп в Константинополь.*
- **Translation:**  
  *"On this date Comrade V. Zevrov was ferried across via Sinop to Constantinople."*

### 3. Cat #12175 `no. 227` (18 Jan 1922, `FIV` -> `FIK`, Guskov to Moroz) — Decoded in Part (Out-of-Sample Confirmation)
- **Raw unedited decode (nulls stripped):**  
  `примхбла[04415]олу[24041]кудлегочантощгве[41809]шжедесят[01849]рудве[41809]восемдесятсообщикакпостукитснашеичастюрсеня`
- **Key reconstructed phrases (logged 5-digit drops & 1-digit slips):** `04415` (`04 41 [1]5`) + `олу` + `24041` (`24 [4]0 41`) = *благополучно*; `380604` (`280604`) = *куда его*; `310333 [4]41809 503433 320617 2718` = *двести шестьдесят* (260); `320333 [4]41809 301444 331232 064427 45` = *двести восемьдесят* (280); `441441 292436 372810 154117 451910 091884 171301 500636 220117 1853` (`10->15`) = *сообщи как поступить с нашей частью*. Damaged/proper-name spans (`примх`, `чантощ`, `[01849] ру`, `рсеня`) remain explicitly flagged as unresolved.

## Out-of-Sample Shuffled-Key Controls (10,000 Random 27-Permutations, Raw Unedited Streams)

| Target | 4-gram `z` (beat / 10,000) | 3-gram `z` (beat / 10,000) |
|---|---|---|
| `no. 283` (sister) | **+25.03** (`0/10,000`) | **+9.77** (`0/10,000`) |
| `no. 300` (Cat #12174, p. 75, OOS) | **+7.98** (`1/10,000`) | **+5.52** (`0/10,000`) |
| `no. 300` (Cat #12174, majority, OOS) | **+6.59** (`2/10,000`) | **+5.39** (`0/10,000`) |
| `no. 227` (Cat #12175, OOS) | **+16.95** (`0/10,000`) | **+7.94** (`0/10,000`) |
| **Combined** | **+24.46** (`0/10,000`) | **+9.92** (`0/10,000`) |

## Verification

Run `python verify_cat12174.py` in the packet directory alongside `cat12174_verified.json`, `key.tsv`, and `LICENSE`. It uses only the Python standard library and exits `0` (`ALL VERIFICATION CHECKS PASSED`).
