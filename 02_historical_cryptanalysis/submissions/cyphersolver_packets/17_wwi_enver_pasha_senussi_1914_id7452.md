# Cyphersolver Submission — Catalogue 7452 (Enver Pasha -> Sheikh Senussi, 24 December 1914)

> **Prior-work & attribution note:** Checked against `dbourdeau/cyphersolver/catalogue.json`, `SOLVED_CATALOGUE.md`, `targets/`, and live issues — all listed catalogue IDs currently stand open (`outcome: None`, *"Listed as undeciphered by the WWI Cipher Repository"*). These solutions were also emailed to Dr. George Lasry for `ww1ciphers.com` and are filed here with complete keys, raw unedited outputs, garble notes, and zero-dependency verifiers.

## 1. Document
- **Catalogue ID:** `7452`
- **Archive:** PAAA RZ 201/21289, image 217, copy by Sebastian Beck dated 8 April 1916 (`ww1ciphers.com/message/paaa-rz201-21289-img217-unidentified`).
- **Classification:** **Read** (`288/288` body 2-digit groups = `100.0%` bijective forward re-encryption; `8` `22->27` dal/ra copyist confusions + `1` unresolved 7-letter trailing token `ryvbAnv` transparently flagged).

## 2. Cipher System, Reading Direction Breakthrough & Key Hygiene (Gate 2)
- **Why unsolved in 1916:** Sebastian Beck's header note (`"die Zahlen laufen von rechts nach links"`) applies to the original Arabic sheet / trailing Rumi date (`30 10 11` read RTL = `11/10/1330` Rumi = **24 December 1914**). In Beck's transcribed copy, the **288-group body reads LEFT-TO-RIGHT row by row**.
- **System:** Upper-triangular 2-digit monoalphabetic substitution (`2 <= d1 <= d2 <= 9`, `d1 <= 7`) on Ottoman Turkish in Arabic script.
- **Mechanical attestation split (`288` body tokens):** **`27` active entries = `20` attested `>= 2×` + `7` singletons (`1×`: `29=چ, 44=ص, 45=ع, 46=ض, 55=ط, 66=غ, 69=لا`)**. Zero `0`-occurrence entries.

| Code | Arabic | Count | Code | Arabic | Count | Code | Arabic | Count |
|---|---|---:|---|---|---:|---|---|---:|
| `22` | د | 25 | `38` | س | 6 | `58` | ق | 5 |
| `23` | ح | 4 | `39` | خ | 2 | `59` | ن | 19 |
| `24` | ا | 31 | `44` | ص | 1 | `66` | غ | 1 |
| `25` | ج | 2 | `45` | ع | 1 | `67` | ل | 13 |
| `27` | ر | 26 | `46` | ض | 1 | `68` | ه | 20 |
| `28` | ت | 8 | `47` | ف | 2 | `69` | لا | 1 |
| `29` | چ | 1 | `48` | م | 16 | `77` | ي | 35 |
| `33` | ز | 9 | `49` | ك | 11 | `78` | ب | 10 |
| `34` | ش | 9 | `55` | ط | 1 | `57` | و | 28 |

*(Exact sum = `288` body tokens; amended 18 Dec 2026 after fixing 15 miscounted rows in the original summary table.)*

## 3. Verbatim Ciphertext, Raw Unedited Decode & Translation
- **Verbatim 288 body groups (+ trailing RTL date `30 10 11`):**
  `33 77 27 22 68 49 77 34 47 27 68 59 49 34 77 39 38 59 57 38 77 39 46 27 28 67 27 77 59 68 28 58 22 77 48 77 78 59 34 48 22 77 27 57 38 67 27 68 58 24 27 34 57 48 23 24 22 78 68 24 77 22 59 24 27 22 57 24 77 67 68 78 22 24 78 22 78 57 67 57 59 77 57 27 48 78 57 27 24 22 68 23 48 22 24 57 67 38 57 59 24 77 34 67 22 66 24 77 28 24 77 57 77 57 67 59 22 57 25 22 77 24 59 24 77 22 77 77 59 27 27 57 38 67 27 77 68 27 55 27 47 22 68 68 33 77 48 28 68 22 57 29 24 22 24 77 22 77 77 57 27 33 38 33 49 22 68 22 34 48 59 67 27 77 48 33 49 24 49 48 68 48 77 24 57 69 59 24 59 49 67 77 33 67 22 68 58 24 22 34 57 68 48 24 59 23 27 78 68 24 34 28 27 24 49 24 77 28 48 49 24 57 33 27 68 78 57 28 57 59 58 57 28 49 33 67 68 48 44 27 68 77 57 27 57 48 49 33 77 27 25 24 24 77 22 27 48 23 22 78 34 58 57 48 24 59 22 24 77 68 59 24 45 49 77 67 77 24 59 57 27 27 77 57 78 24 59 57 [30 10 11]`
- **Raw unedited Arabic output (`288/288` exact):**
  `زيردهكيشفرهنكشيخسنوسيخضرتلرينهتقديميبنشمديروسلرهقارشومحادبهايدناردوايلهبدابدبولونيورمبورادهحمداولسونايشلدغايتايويولندوجديانايديينرروسلريهرطرفدههزيمتهدوچادايدييورزسزكدهدشمنلريمزكاكمهمياولانانكليزلدهقادشوهمانحربهاشتراكايتمكاوزرهبوتونقوتكزلهمصرهيورومكزيرجاايدرمحدبشقوماندايهناعكيليانورريوبانو`
- **Ottoman Turkish Transliteration (flagging the 8 `22->27` Riq'a dal/ra copyist slips & trailing `ryvbAnv`):**
  *Zirdeki şifrenin Şeyh Senusi Hazretlerine takdimi: Ben şimdi Ruslara karşu muharebe eden ordu ile beraber bulunuyorum. Burada hamd olsun işler gayet eyü yolunda cereyan ediyor. Rusları her tarafda hezimete duçar ediyoruz. Sizin de düşmanlarımızın en mühimmi olan İngilizlere karşu heman harbe iştirak etmek üzere bütün kuvvetinizle Mısır'a yürümenizi rica ederim. [Harb] Başkumandan[...] Vekili Enver [ryvbAnv]. 11/10/1330.*
- **English Translation:**
  *Submission of the cipher below to His Eminence Sheikh Senussi: I am now with the army fighting against the Russians [Caucasus/Sarıkamış front, Dec 1914]. Here, thank God, affairs are proceeding very well. We are inflicting defeat upon the Russians on every side. I request that you too immediately join the war against our most important enemy, the British, and march upon Egypt with all your strength. Deputy Commander-in-Chief Enver [trailing 7-letter token `ryvbAnv`]. 11 Kanun-i Evvel 1330 [24 Dec 1914].*
- **Standalone verifier:** `python 02_historical_cryptanalysis/wwi_ciphers_wave5/verify_standalone.py`
