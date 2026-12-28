# Technical & Philological Report: Catalogue #13094 (TsDAHOU `f. 1, op. 18, spr. 37, f. 12` & `spr. 38, f. 26`)

## 1. Executive Summary

Catalogue `#13094` comprises two Russian enciphered Hughes-telegraph dispatches sent in autumn 1919 by Ukrainian Bolshevik underground plenipotentiaries (**Sapozhnikov**, 13th Army sector, **29 September 1919**, `spr. 37, f. 12`; and **V. Chernyavsky**, agent `137`, Zernovo / Seredyna-Buda sector, **5 November 1919**, `spr. 38, f. 26`) to the Central Committee of the CP(b)U (`ЦК КП(б)У` / `Цеканажу`) in Moscow. Both telegrams share a single **two-figure homophonic substitution cipher (`00`–`99`)** with a third enciphered letter by Sapozhnikov (**13 October 1919**, `spr. 37, f. 14`, `104` groups) whose contemporary pencilled decipherment survives on the verso (`f. 14v`).

- **Prior screening & vetting credit:** Seen by hunt lane `21/velikie` on 21 Dec 2026 and vetted on 27 Dec 2026 by **`dbourdeau with Claude (Opus 5.6)`** in `catalogue.json`, which first noted that the pencilled decipherment on `spr. 37, f. 14v` opens the cipher and recorded a preliminary unwritten draft gist while noting that the text had not been read and written up and that division numbers and some groups remained open.

This report provides:
1. A complete **136-page archival sweep** of `spr. 37` (`49` images, viewer `23786`) and `spr. 38` (`87` images, viewer `23787`), verifying that no other cipher pages or key sheets survive while identifying the exact plain-text corroborating witnesses (`spr. 37, f. 17, 24, 29`; `spr. 38, f. 23–25, 27–28`).
2. A **4× bare-ink visual audit** of all `292` cipher tokens across `f. 14`, `f. 12`, and `f. 26`, resolving every apparent conflict (`51 = Е` vs `57 = А`, `56 = Х`) and preserving every genuine encipherer omission and Hughes-telegraph transmission slip verbatim.
3. A **deterministic, conflict-free homophonic key (`key.tsv`)** cleanly separating `62` active target codes (`40 >=2× + 22 singletons` raw; `39 >=2× + 23 singletons` non-slip semantic; `0` zero-occurrence entries) from `13` crib-only codes (`f. 14` only), plus independent out-of-sample crib transfer validation (`N = 10,000`, `z = +4.98`, `0 / 10,000`).
4. Complete **unmodified raw decodes**, strict whole-word counts (`f. 12`: `7/8 = 87.5%`; `f. 26`: `14/23 = 60.9%`; combined target: `21/31 = 67.7%`), normalized Russian editions, English translations, and a pure-stdlib read-only verifier (`verify_cat13094.py`).

---

## 2. Archival Witnesses & 136-Page Volume Sweep

All `49` images of `spr. 37` (TsDAHOU viewer `23786`, *"Доклады и переписка уполномоченного ЦК КП(б)У т. Сапожникова в Оргбюро ЦК КП(б)У о подпольной работе в районе XIII Армии"*) and all `87` images of `spr. 38` (TsDAHOU viewer `23787`, *"Доклады и переписка В. Чернявского с ЦК КП(б)У о зафронтовой работе при штабе 41 дивизии"*) were inspected via full-volume contact sheets and high-resolution examination of all telegrams and key reports:

- **Cipher pages found:** Exactly three enciphered items across both files (`spr. 37, f. 12`, `spr. 37, f. 14 / 14v`, and `spr. 38, f. 26`). No other cipher telegrams and no cipher key sheets exist in either file.
- **Primary & corroborating scans audited:**

| Role | Shelfmark & Viewer Image | Bytes | SHA-256 (prefix) | Archival Content |
|---|---|---|---|---|
| `target_1` | TsDAHOU f. 1, op. 18, spr. 37, f. 12 (img 18) | `856252` | `94a1766e6feb3aff...` | Sapozhnikov cipher telegram to CC CP(b)U, 29 Sep 1919 (13:20; received Moscow 29/IX 1919 14:20) |
| `crib_cipher` | TsDAHOU f. 1, op. 18, spr. 37, f. 14 (img 21) | `821191` | `a505447cf96d1cf3...` | Sapozhnikov handwritten letter with 3 cipher blocks (104 groups), 13 Oct 1919 |
| `crib_plaintext` | TsDAHOU f. 1, op. 18, spr. 37, f. 14v (img 22) | `384313` | `7a3e12109bbc7d90...` | Contemporary pencilled decipherment on verso of f. 14 |
| `corroboration_polot` | TsDAHOU f. 1, op. 18, spr. 37, f. 17 (img 26) | `990780` | `7b7cd4968546f7e5...` | Sapozhnikov report (23 Oct 1919) attesting abbreviation "полот." (= полотняный мандат, linen mandate) |
| `corroboration_lvov_list` | TsDAHOU f. 1, op. 18, spr. 37, f. 24 (img 37) | `307862` | `6190dee8ed993767...` | Sapozhnikov agent roster listing item 7: courier Lvov |
| `corroboration_lvov_report` | TsDAHOU f. 1, op. 18, spr. 37, f. 29 (img 44) | `788166` | `697b23ba98c495db...` | Sapozhnikov activity report (25 Nov-19 Dec 1919) listing courier Lvov and "№ манд." |
| `corroboration_divisions_nov1` | TsDAHOU f. 1, op. 18, spr. 38, f. 23-24 (img 43) | `819230` | `b16b754c300cdc84...` | Chernyavsky red-ink report (1 Nov 1919, Zernovo): 57th Division staff departing, 46th Division staff arriving |
| `corroboration_divisions_nov3` | TsDAHOU f. 1, op. 18, spr. 38, f. 25 (img 47) | `778689` | `22ab662ec4baac6c...` | Chernyavsky report (3 Nov 1919): 57th Division staff left for Komarichi; 46th Division staff moved in; staying with 46th |
| `target_2` | TsDAHOU f. 1, op. 18, spr. 38, f. 26 (img 49) | `829083` | `b670b25c88e4be10...` | Chernyavsky (agent 137) cipher telegram to Org. Bureau TsK KP(b)U, 5 Nov 1919 (11:15; incoming 6/XI 1919 No. 3739/s) |
| `corroboration_reply_nov8` | TsDAHOU f. 1, op. 18, spr. 38, f. 27 (img 50) | `679639` | `60dc3e75ab66da94...` | Stanislav Kosior reply to Chernyavsky (8 Nov 1919) noting earlier report of attachment to 57th Division |
| `corroboration_reply_nov10` | TsDAHOU f. 1, op. 18, spr. 38, f. 28 (img 51) | `459033` | `9043f14708126d01...` | Rafail (Org. Bureau CC CP(b)U) reply (10 Nov 1919) instructing Chernyavsky to remain in Zernovo with 46th Division staff |

---

## 3. Bare-Ink Paleographic & Hughes-Telegraph Audit

### 3.1 Resolution of `f. 14` (`51 = Е` vs `57 = А`; `56 = Х`; `06 = предлагаем`)
- In Sapozhnikov's ink hand on `spr. 37, f. 14`, every digit `7` carries a pronounced European horizontal crossbar through the diagonal downstroke (`17`, `27`, `07`, `72`, and `57` in `ОСТАВИЛ` and `РАБОТУ`). Every digit `1` (`01`, `10`, `17`, `19`, `61`, and `51` in `ОСТАВЛЕНИЕ`, `ГАЗЕТЧИКОВ`, `ПРОДЕРЖИТ`, `НИЧЕГО`) has a small top-left serif hook and **no crossbar**.
- Distinguishing bare-ink `51` from `57` eliminates every conflict between `f. 14` and `f. 14v`: **`51 = Е`** (`4×` in `f. 14`, confirmed in `f. 26` `СЕЙЧАС`) and **`57 = А`** (`2×` in `f. 14`: `ОСТАВИЛ`, `РАБОТУ`).
- Block 3 pos 2 (`19, 56, 59, 49, 43, 72, 19, 10`) is crisp **`56 = Х`** (`ВХАРКОВЕ`), identical to `56` in `СПЕЦИАЛЬНЫХ`, and pos 13 (`69`) is **`Б`** (`[Н]А РАБОТУ`).
- Between `92` (`.`, end of `ГАЗЕТЧИКОВ.`) and `23, 10, 30` (`ЧЕМ`) sits a single code group **`06`**, aligned directly with the line **`предлагаем`** written in pencil on `f. 14v`. Because `06` does not occur in `f. 12` or `f. 26`, it is quarantined cleanly under `scope = crib_only_f14`.

### 3.2 `f. 12` (`29 September 1919`): Dating, `ПОЛОТ. МАНД.`, and Courier `ЛЬВОВ`
- Service header `ИЗ 84, АРМ Т К. 2803, 88, 29, 13, 20` (corrected to `87` words on pasted slip) and Moscow receipt `Прин. 29/IX 1919 г. в 14 ч. 20 м.` date `f. 12` to **29 September 1919** (narrowing *"autumn 1919"*).
- `34, 22, 38, 72 -, 25, 92` decodes cleanly to **`ПОЛОТ.`** (with tape line-wrap hyphen before `25`). In `spr. 37, f. 17` (23 October 1919), Sapozhnikov uses the identical abbreviation in clear handwriting: `тов. Гаврилей № полот. 897` (corresponding to `ГАВРИЛЕЙ Иван, № мандата Ц.К. 897` in `f. 28`), establishing `полот. манд.` = **linen/cloth underground mandate** (`полотняный мандат`).
- `54, 44, 19, 22, 83` = **`ЛЬВОВ`**, independently attested as Sapozhnikov's cross-front courier in `spr. 37, f. 24` (`7) Львов — сотрудник, курьер за фронт`) and `f. 29` (`5) Львов — курьер тов. Сапожникова`).

### 3.3 `f. 26` (`5 November 1919`): `93 80 41 96` (`ШТАБ`), Hughes Slips, and Division Numbers
- **Homophone rotation & clerk slashes on `93 80 41 96 /`:** Both `L4 pos 2` (`00 10 01 17 09 93 22`) and `L5 pos 12` (`93 80 41 96`) are unmistakably printed `93` in bare ink (verified at 8× side-by-side against `83` on L2/L3 and `09`/`97` on L4). On L5, the contemporary clerk who held the key sheet drew a word-boundary pen slash immediately after `96` (`93 80 41 96 / 3 0-65`), matching the 4-letter homophone-rotated word **`ШТАБ`** (`50 80 13 15` on L4 → `93 80 41 96` on L5) and matching Chernyavsky's clear reports (`f. 23`, `f. 25`). Accordingly, `93 = Ш` and `96 = Б`, while `L4 pos 2` (`93` in `ЗЕРНОШО`) is logged as an adjacent-digit `8→9` Hughes slip for `83 = В` (the exact inverse of `L7 pos 12`: `39→38` in `ДИВИЗИИ.`).
- **Worn `0` slug on Hughes typewheel:** Across the `f. 26` tape, the digit `0` frequently prints with a broken/faint right wall resembling `C` (`2C`, `C9`, `C8`, `1C`, `5C`, `8C`). Thus `L5 pos 17` (`C-65` at low zoom) is bare-ink **`0-65`**.
- **Unmapped garbled division numbers (`A5 55`, `3 0-65`) and repeat (`701,20,`):**
  - `A5 55` (L4, underlined by clerk) occupies the exact slot of the arriving division at Zernovo = **46th Rifle Division** (`spr. 38, f. 23, 25, 28`).
  - `3 0-65` (L5, after clerk slash following `ШТАБ`) occupies the exact slot of the departing division from Zernovo = **57th Rifle Division** (`spr. 38, f. 23, 25`).
  - `701,20,` (L7) immediately follows `76 01,20,` (`ПРИ`) and duplicates the exact 6-character sequence `01,20,` after `7` (missing `6` and space), paralleling Hughes operator error-repetitions observed on plain telegrams in the same archive (e.g., `spr. 37, f. 25`: `ОТНОШЕНИИ С 28, ОТНОШЕНИИ С 28,`).
  - None of these 8 garbled tokens (`637,01`, `100`, `A5`, `55`, `3`, `0-65`, `701,20,`, `8`) is forced into `key.tsv`.

### 3.4 Complete Coordinate Log of Slips, Omissions, and Garbles

| Doc | Folio | Coordinate | Raw Ink | Class | Philological Note |
|---|---|---|---|---|---|
| `f14_crib` | `spr.37 f.14` | `B1 L3 pos 53` | `53 -> 29` | `encipherer_omission` | КУРС[К] ДОЛГО: omitted final К (18/43) and word space 08 |
| `f14_crib` | `spr.37 f.14` | `B1 L4 pos 71` | `64, 92` | `encipherer_omission` | НЕПРОДЕРЖИТ[СЯ].: omitted -СЯ before period 92 (f.14v supplies "не продержится") |
| `f14_crib` | `spr.37 f.14` | `B3 L1 pos 98` | `08, 59` | `encipherer_omission` | [Н]А РАБОТУ: omitted Н (17/68) after 08 (f.14v supplies "на работу") |
| `f12_target` | `spr.37 f.12` | `B1 L2 pos 27` | `03` | `encipherer_truncation` | СОТВОРЕННЫ[Й]: final Й omitted (or surname variant) before clear ", ПО " |
| `f26_target` | `spr.38 f.26` | `B1 L1 pos 1` | `13` | `cipher_slip` | Bare ink crisp 13 (=А) for 16 or 53 (=С) in СЕЙЧАС |
| `f26_target` | `spr.38 f.26` | `B1 L2 pos 22` | `637,01` | `hughes_garble` | Merged/garbled Hughes cluster for Е/И + Г(27) + Р(01) in ПЕРЕГРУППИРОВКА; И also omitted between 65(П) and 82(Р) |
| `f26_target` | `spr.38 f.26` | `B1 L2 pos 36` | `100` | `hughes_garble` | 3-digit token 100 for З(00) + omitted И in ДИВИЗИЙ |
| `f26_target` | `spr.38 f.26` | `B1 L3 pos 56` | `59` | `cipher_slip` | Bare ink crisp 59 (=А); single-digit 6->9 slip for 56 (=Х) in УЧАСТКАХ |
| `f26_target` | `spr.38 f.26` | `B1 L4 pos 65` | `93` | `cipher_slip` | Bare ink crisp 93 (=Ш); adjacent-digit 8->9 Hughes slip for 83 (=В) in ЗЕРНОВО |
| `f26_target` | `spr.38 f.26` | `B1 L4 pos 83` | `A5 55` | `hughes_garble_division` | Hughes letter-shift A5 + unused code 55 (underlined by clerk); historically 46th Rifle Division (spr.38 f.23, f.25, f.28) |
| `f26_target` | `spr.38 f.26` | `B1 L5 pos 100` | `3 0-65` | `hughes_garble_division` | Truncated/garbled 3 + 0-65 after clerk pen slash following 93 80 41 96 (ШТАБ); historically 57th Rifle Division (spr.38 f.23, f.25) |
| `f26_target` | `spr.38 f.26` | `B1 L7 pos 135` | `701,20,` | `hughes_garble_repeat` | Garbled Hughes transmission repeat of immediately preceding 76 01,20, (ПРИ), missing 6 and space |
| `f26_target` | `spr.38 f.26` | `B1 L7 pos 138` | `38 8` | `cipher_slip_and_truncation` | Adjacent-digit 9->8 slip 38 (=Л) for 39 (=И) + truncated 8 for 83 (=В) in ДИВИЗИИ. |

---

## 4. Strict Unmodified Whole-Word Audit

### 4.1 `f. 12` (`7 / 8 = 87.5%` exact lexical words; inline clear `ПО` excluded)

| # | Raw Decode | Normalized | Exact? | Notes |
|---|---|---|---|---|
| 1 | `БЫЛ(ЛИ)` | Был | Yes | Exact letters; unspaced with enclitic ЛИ (БЫЛЛИ) |
| 2 | `(БЫЛ)ЛИ` | ли | Yes | Exact letters; unspaced enclitic particle |
| 3 | `ПОСЛАН` | послан | Yes | Exact unmodified whole word |
| 4 | `ТОВ.` | тов. | Yes | Exact unmodified Russian abbreviation |
| 5 | `СОТВОРЕННЫ` | Сотворенны[й] | No | Hole: final Й omitted if 03=Ы (or surname variant) |
| 6 | `ПОЛОТ.` | полот. | Yes | Exact abbreviation (= полотняный, linen mandate; attested in Sapozhnikov spr.37 f.17) |
| 7 | `МАНД.` | манд. | Yes | Exact abbreviation (= мандат; attested in Sapozhnikov spr.37 f.29) |
| 8 | `ЛЬВОВ` | Львов | Yes | Exact surname (courier Lvov attested in spr.37 f.24 and f.29) |

### 4.2 `f. 26` (`14 / 23 = 60.9%` exact whole words)

| # | Raw Decode | Normalized | Exact? | Notes |
|---|---|---|---|---|
| 1 | `АЕИЧАС` | Сейчас | No | Hole: L1 pos 1 bare ink 13 (=А) slip for 16/53 (=С) |
| 2 | `ПРОИСХОДИТ` | происходит | Yes | Exact unmodified whole word |
| 3 | `ПЕР[637,01]УППРОВКА` | перегруппировка | No | Hole: L2 pos 1 garbled Hughes cluster 637,01 + omitted И |
| 4 | `ДИВИ[100]Й` | дивизий | No | Hole: L2 pos 15 raw 100 for З(00) + omitted И |
| 5 | `НА` | на | Yes | Exact unmodified whole word |
| 6 | `БОЕВЫХ` | боевых | Yes | Exact unmodified whole word |
| 7 | `УЧАСТКАА.` | участках. | No | Hole: L3 pos 15 bare ink 59 (=А) 6->9 slip for 56 (=Х) |
| 8 | `В` | В | Yes | Exact unmodified whole word |
| 9 | `ЗЕРНОШО` | Зерново | No | Hole: L4 pos 2 bare ink 93 (=Ш) 8->9 slip for 83 (=В) |
| 10 | `ПЕРЕХОДИТ` | переходит | Yes | Exact unmodified whole word |
| 11 | `ШТАБ` | штаб | Yes | Exact unmodified whole word (50 80 13 15) |
| 12 | `[A5][55]` | [46-й] | No | Hole: unmapped garbled division number (46th Division per spr.38 f.23, f.25, f.28) |
| 13 | `ДИВИЗИИ,` | дивизии, | Yes | Exact unmodified whole word |
| 14 | `А` | а | Yes | Exact unmodified whole word |
| 15 | `ШТАБ` | штаб | Yes | Exact unmodified whole word (93 80 41 96, bounded by clerk pen slash) |
| 16 | `[3][0-65]` | [57-й] | No | Hole: unmapped garbled division number (57th Division per spr.38 f.23, f.25) |
| 17 | `ОТСЮДА` | отсюда | Yes | Exact unmodified whole word |
| 18 | `УХОДИТ.` | уходит. | Yes | Exact unmodified whole word |
| 19 | `Я` | Я | Yes | Exact unmodified whole word |
| 20 | `ОСТАЮСЬ` | остаюсь | Yes | Exact unmodified whole word |
| 21 | `ЗДЕСЬ` | здесь | Yes | Exact unmodified whole word |
| 22 | `ПРИ[701,20,]` | при | No | Hole (conservative): 76 01 20 = ПРИ followed without 08 by garbled Hughes repeat 701,20, |
| 23 | `ДЛ[8]ИЗИИ.` | дивизии. | No | Hole: L7 pos 12 bare ink 38 (=Л) 9->8 slip for 39 (=И) + pos 13 truncated 8 for 83 (=В) |

---

## 5. Statistical & Reproducible Verification

Running `python -W error -B verify_cat13094.py` (stdlib-only, read-only) both in-place and standalone in an empty temporary directory reproduces:
1. Deterministic decoding of all `292` cipher tokens (`104` crib + `44` `f. 12` + `144` `f. 26`) and exact byte-for-byte parity across `key.tsv`, `tokens.tsv`, inline `<details>` TSV blocks in `ISSUE_DRAFT_cat13094.md`, and `cat13094_verified.json`.
2. Zero 0-occurrence entries in `key.tsv`, exact active target split (`62 = 40 >=2× + 22 singletons` raw; `39 >=2× + 23 singletons` non-slip semantic), and strict separation of `13` crib-only entries.
3. Out-of-sample held-out transfer of the `48` crib codes from `f. 14`/`14v` onto `f. 12` + `f. 26` (`121 / 188 = 64.4%` token coverage; Monte Carlo `N = 10,000`, `seed = 13094`: `39/50 = 78.0%` vs null `35.7% ± 8.5%`, `z = +4.98`, `0 / 10,000`).
4. Full active-key (`62` codes) Monte Carlo permutation test on `f. 12` + `f. 26` (`N = 10,000`, `seed = 13094`: `94/122 = 77.0%` vs null `32.3% ± 5.6%`, `z = +7.94`, `0 / 10,000`).
