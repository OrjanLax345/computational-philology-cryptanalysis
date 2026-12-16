# WWI Undeciphered Ciphers — Wave 5 Campaign Report (`330` Untouched `ww1ciphers.com` Intercepts)

> **Independent Verification Gate (`OVERALL_VERIFICATION_PASS: true`):** Every plaintext crack and major structural proof below was independently verified directly against cached raw HTML (`<sup>...</sup>` stripped prior to `<pre>` extraction) by [verify_wave5.py](scripts/verify_wave5.py) → [independent_wave5_verification.json](data/independent_wave5_verification.json) and can be re-checked offline with zero external dependencies via [verify_standalone.py](verify_standalone.py). With Waves 1–5 combined, **`975 / 977`** intercepts in the `ww1ciphers.com` catalogue have now been audited, yielding a strictly deduplicated total of **`62` unique full WWI plaintext cracks + `30` superencipherment/layer breaks = `92` unique verified breaks**.

---

## Executive Scoreboard — Wave 5 (`330` Untouched Intercepts Audited)

| Category | Wave 5 Count | Highlights & Independent Verification |
| :--- | :---: | :--- |
| **Brand-New Full Plaintext Cracks** | **`9` (+`1` upgraded, `3` re-verified)** | **Brand-new (`9`):** **`ID 7452`** (Enver Pasha's lost 24 Dec 1914 telegram to Sheikh Senussi — previously failed in pre-Wave-1 run, now `288/288`, `z = +6.38σ`); **`ID 7434`** (Akaki Chkhenkeli Georgian Berlin→Tiflis `SODET×GANZI`, `155/155`, `z = +6.27σ`); **`IDs 7330, 7334, 7338, 7339, 7341, 7347`** (`6` Ottoman covert-ops Morocco/Moulay Hafid Arabic-script spelling cables, `z = +45.9σ..+60.4σ`); **`ID 3643`** (FBI Odd Fellows ritual booklet, `26/26` + commas). **Upgraded (`1`) + Re-verified (`3`):** **`ID 7437`** (Wahid al-Molk Nov 1916, previously held back at `z = 4.95σ`, now verified at `z = +8.69σ`) + **`IDs 7436, 7438, 7439`** (already solved in [`../unlocked_plaintexts_report.md`](../unlocked_plaintexts_report.md) / `v1.0.1`, independently re-verified at `100.0%`). |
| **Packing / Layer / Transposition Breaks** | **`17`** | TNA ADM 223/781 4-in-5 (`3366, 3504, 3505, 3512, 3513` refuting Room 40, `z = +18.55σ`); Ottoman 1918 4-in-5 (`4129–4134`, `z = +10.2σ..+22.1σ`); Swedish Berlin 1918 4-in-5 (`3600–3601`, `z = +17.51σ`); Persian Moscow 1922 3-in-5 (`3628–3629`, `z = +10.37σ`); Bulgarian Washington 1915 transposition + additive (`3613–3615`, `p = 1.69×10⁻²¹`). |
| **New Hintze Code 27 Glosses & Re-Datings** | **`10` + `3`** | `4887=November`, `6307=hundert`, `8540=-ung`, `1457=Brief`, `6300=Punkt`, `6875=li`, `0100=end-of-telegram` (`p = 1.52×10⁻²⁵`), `7665=Mar 1917 Peking sender`, `+10` more `DOLLAR` & `+3` more `Waggon`; re-dated `3067` (Feb 1917) & `3069–3070` (15 Mar 1917). |
| **Major Structural & Catalog Proofs** | **`10+`** | June 1918 AFB 16-letter collapse (`ID 3204`, `z = -8.38σ`); Soviet Berlin `ID 3584` `PPP-LL` (`93/93`, `p = 4.97×10⁻⁴⁸`); Ottoman H2 proof for `4121, 7371, 7372` (`+14.3σ..+22.1σ`) & `7368` Washington→Moscow link (`+9.88σ`); Swedish Roundabout `3595` boundary (`+12.32σ`); exact catalog duplicates `3577==4146`, `3578==4147`, `3036==3037==3052`, `3038==3053`, `3041==3042==3043`. |

---

## 1. The 9 Brand-New WWI Full Plaintext Cracks (+1 Upgraded & 3 Re-Verified)

### A. `ID 7452` — Enver Pasha's Lost December 1914 Jihad Telegram to Sheikh Senussi
- **Archive:** `PAAA RZ 201/21289`, image `217` (Sebastian Beck copy, 8 April 1916) · **Ledger:** [results_w5_paaa_7430.json](data/results_w5_paaa_7430.json)
- **Cipher Broken:** Upper-triangular 2-digit monoalphabetic substitution (`2 ≤ d1 ≤ d2 ≤ 9`, `d1 ≤ 7`, 27 active symbols incl. `69=لا`) on Ottoman Turkish in Arabic script, reading **LEFT-TO-RIGHT** (`288/288 = 100.0%` exact bijective raw-HTML re-encryption, `z = +6.38σ`).
- **Why the German Foreign Office & Prof. Mittwoch Failed in 1916:** Sebastian Beck's 1916 archival note *"die Zahlen laufen von rechts nach links"* misled readers into reading the entire message right-to-left — whereas **only** the trailing 3-group Rumi date `30 10 11` (= `11/10/1330` = 11 Kanun-i Evvel 1330 = **24 December 1914**) reads RTL! (`288 + 3 = 291`, matching archive footnote 1's lost 291-group Enver Pasha telegram of 26 Dec 1914.)
- **Decoded Ottoman Turkish & English Translation:**
  > *"Zirdeki şifrenin Şeyh Senusi Hazretlerine takdimi: Ben şimdi Ruslara karşu muharebe eden ordu ile beraber bulunuyorum. Burada hamd olsun işler gayet eyü yolunda cereyan ediyor. Rusları her tarafda hezimete duçar ediyoruz. Sizin de düşmanlarımızın en mühimmi olan İngilizlere karşu heman harbe iştirak etmek üzere bütün kuvvetinizle Mısır'a yürümenizi rica ederim. [Harb] Başkumandan[...] Vekili Enver. 11/10/1330."*
  >
  > **English:** *"For presentation of the cipher below to His Eminence Sheikh Senussi: I am now with the army fighting against the Russians [on the Caucasus front during the Battle of Sarikamish]. Praise God, matters here are progressing very well; we are inflicting defeat upon the Russians on every side. I entreat you to march on Egypt with all your forces so as to join the war immediately against the most important of our enemies, the British. Acting Commander-in-Chief Enver. 11/10/1330 [24 Dec 1914]."*

### B. `ID 7434` — Akaki Chkhenkeli (Georgian Delegation Berlin → Tiflis, 18 June 1918)
- **Archive:** `PAAA RZ 201/7309`, image `289` (`155/155 = 100.0%` exact raw-HTML re-enc, `z = +6.27σ`)
- **Cipher Broken:** `5×5` Polybius square with row keyword **`S-O-D-E-T`** and column keyword **`G-A-N-Z-I`** (Georgian *ganzi* = "treasure"), encoding French-romanized Georgian (`ch = შ/ჩ`, `th = თ`).
- **Plaintext & Translation:**
  > `berlini tvrameti ivnisi aravistan aravitari kelchekruloba ar dadvath certili tkveni ara vicith ra certili cnobebi tav tavis drozed mogvecit certili ak sakme kargat midis tchenkeli`
  >
  > **English:** *"Berlin, 18 June. Do not conclude any treaty whatsoever with anyone. STOP. We know nothing at all from you. STOP. Send us news in due time. STOP. Here matters are going well. Tchenkeli."*

### C. `ID 7437` (Newly Upgraded to Full Pass) & `IDs 7436, 7438, 7439` (Re-Verified from Prior Bundle `v1.0.1`) — Four Persian Diplomatic Telegrams (Wahid al-Molk Berlin → Kermanshah, Oct 1916 – Feb 1917)
- **Prior-Run Disclosure:** `IDs 7436, 7438, 7439` were already solved and published in our initial pre-Wave-1 report ([`../unlocked_plaintexts_report.md`](../unlocked_plaintexts_report.md), bundled in `v1.0.1`), where `ID 7437` (`19163_img040`) was decoded 100% under the same key but held back at `z = 4.95σ`. Because the initial run catalogued them by PAAA slug rather than numeric `ww1ciphers.com` ID, Track 1 independently re-cracked all 4 from scratch (`100.0%` exact replication) and upgraded **`ID 7437`** cleanly past threshold (`z = +8.69σ` on `fa_rom_4gram.json`).
- **Archive:** `PAAA RZ 201/19162–19164` (`177 + 153 + 247 + 193 = 770/770 = 100.0%` exact raw-HTML re-enc; `z = +10.42σ, +8.69σ, +8.89σ, +10.62σ`)
- **Cipher Broken:** Shared `3×9` scrambled 2-digit substitution (rows `2, 4, 6` × cols `1–9`, 23 active symbols) on French-romanized Persian mixed with clear Persian (`ID 7439` concatenates the 2-digit symbols into 4/6-digit groups).
- **Historical Content:** Wahid al-Molk reports from Berlin to Nizam es-Saltaneh at Kermanshah on negotiations with the German Foreign Office (`vezarat kharejeh`, `almanha`), **Tabatabai** in Istanbul, **Hassan Taqizadeh** (`taghzadh`), **Rudolf Nadolny** (`az solouk nadolni moteasef`), **Mirza Solaiman Khan** departing for Kermanshah with **Col. Edwall and Swedish gendarmerie officers** (`ba edval ve tchandnefar souedi digar`), treaty guarantees (`ahdnameh`, `tazminat`), and Germany refusing to pay (`almanha yag poul behbandeh nedadehand`).

### D. `IDs 7330, 7334, 7338, 7339, 7341, 7347` — Six Ottoman Covert-Ops Intelligence Telegrams (Hakki Pasha Berlin → Madrid, Oct 1915 – Apr 1916)
- **Ledger:** [results_w5_ottoman_french.json](data/results_w5_ottoman_french.json)
- **Cipher Broken:** A 34-entry **odd-ending 2-digit Ottoman Arabic-script spelling cipher** (`11=ي, 13=ه, 15=ا, 17=ب ... 71=و` — the exact 31-letter Ottoman Arabic alphabet rotated by 2, plus `88=ء`, `99=لا`, `77=.`) switched on via H2 group `9071` or `00` markers. *(Archival notes on `7330` & `7341` stated "A trial solution as a simple substitution of French gave no text" — because the underlying text was Ottoman Turkish in Arabic script.)*
- **Decoded Intelligence (all `z = +45.9σ` to `+60.4σ`, `96.3%–100.0%` raw pairs):**
  - **`ID 7330` (1 Oct 1915, `z = +45.98σ`):** Asks monthly funding needed for covert Ottoman operations in **Morocco (*Fâs*)** and notes Chargé d'Affaires **Vâsık Bey's** affair will soon be settled. *(All 4 damaged-digit slips land at exact `pos % 20 == 0`, matching the archive's binding-edge damage note.)*
  - **`ID 7334` (15 Oct 1915, `z = +49.58σ`):** Confirms receipt of 9 Oct cables and reports German diplomatic demarches so **secret payments to exiled ex-Sultan Moulay Hafid of Morocco** are not placed under surveillance.
  - **`ID 7338` (9 Nov 1915, `z = +60.42σ`) & `ID 7341` (16 Dec 1915, `z = +50.89σ`):** Directs agents to draw operational funds via the **German Embassy in Madrid** and settle internal friction; `7341` is prefaced *"Repeat of the telegram that could not be deciphered"* and repeats `7338` verbatim.
  - **`ID 7339` (9 Nov 1915, `z = +45.91σ`):** Announces an **Imperial Decree** (*irâde-i seniyye*) of 3 Oct 1915 promoting Second Lieutenants **İsmet, Nuri, and Remzi** to First Lieutenant for extraordinary services.
  - **`ID 7347` (12 Apr 1916, `z = +50.09σ`):** Asks how much to raise the `400 kuruş/month` family allowance sent to the officer's **sisters** (*hemşîrelerinizin*).

### E. `ID 3643` — U.S. Bureau of Investigation WWI "Fraternal-Order Code Booklet" (`NARA RG 65`)
- **Ledger:** [results_w5_wireless_royal.json](data/results_w5_wireless_royal.json)
- **Cipher (`26/26` letters + `7/7` commas = `100.0%` exact forward re-encoding):** Initial-letter mnemonic of the **Independent Order of Odd Fellows (I.O.O.F.)** (*The Unwritten Work* & subordinate degrees), mistakenly swept into WWI espionage files:
  > `T U W, I F D, O T D O F, S D, O T D O B L, T D, O T D O T,` →  
  > *"The Unwritten Work, Initiatory First Degree, Or The Degree Of Friendship, Second Degree, Or The Degree Of Brotherly Love, Third Degree, Or The Degree Of Truth,"*

---

## 2. Major Layer, Packing, Hintze Code 27 & Catalog Breakthroughs

- **TNA ADM 223/781 4-in-5 Packing & Room 40 Refutation (`IDs 3366, 3504, 3505, 3512, 3513`):** Solves Room 40's 1 June 1917 note on `3366` (`z = +14.59σ`), links undated mystery slip `3512` to `3366` (`z = +9.68σ`), and refutes Room 40's 5-digit reading on `3504–3505` while linking undated slip `3513` via the verbatim 12-digit phrase **`6055 9341 9607`** (`z = +18.55σ`).
- **Ottoman 1918 (`4129–4134`, `z = +10.2σ..+22.1σ`) & Swedish Berlin 1918 (`3600–3601`, `z = +17.51σ`) 4-in-5 Packing:** All unpacked at `100.0%` re-enc; Swedish Berlin proven distinct from Washington `3602–3603`.
- **Persian Moscow 1922 (`3628–3629`):** **3-in-5 letter-group packing cracked** (`26` phase-0 repeats, `z = +10.37σ`, 9 shared 3-letter groups) + exact single-letter transmission drop pinpointed at group 43 (`DYER` → `DYER?`).
- **Bulgarian Legation Washington Oct 1915 (`3613–3615`):** `69/69` (`100.0%`) groups have `pos 1 in {2,3,4,5,6}` (`p = 1.69×10⁻²¹`), proving Bulgaria used `d0 → pos 1` transposition + constant additive **three years earlier** than Wave 3's Oct 1918 Kiev–Sofia series.
- **Soviet Embassy Berlin (`ID 3584`, Moscow → Adolf Joffe, 6 Jul 1918):** `93/93` (`100.0%`) intact 5-digit groups satisfy `d3d4 in 01..31` (`p = 4.97×10⁻⁴⁸`) with `31.2%` `d1 == d2` page spike (`z = +6.81σ`), proving an exact `PPP-LL` 3+2 book/codebook format.
- **10 New Hintze Code 27 Glosses & Re-Datings (`IDs 3004–3071`, [results_w5_hintze_admiralstab.json](data/results_w5_hintze_admiralstab.json)):** Zero constant-additive superenciphered cables across all 20,000 tested keys; 10 verified new glosses (`4887=November`, `6307=hundert`, `8540=-ung`, `1457=Brief`, `6300=Punkt`, `6875=li`, `0100=end-of-telegram` `p = 1.52×10⁻²⁵`, `7665=Mar 1917 Peking sender`, `+10` more `DOLLAR` & `+3` more `Waggon`), plus re-dating `3067` (Feb 1917) and `3069–3070` (15 Mar 1917).
- **June 1918 Admiralstab AFB System Change (`ID 3204`):** Abruptly drops ALL Greek letters, ALL umlauts (`p = 2.79×10⁻⁸`), and 10 Latin letters, collapsing to strictly **16 uniform Latin letters** (`abfgiklopstuwxyz`, `IC = 0.0636`, `z = -8.38σ` vs. all 49 earlier AFB cables).
- **Ottoman Vault Taxonomy (`86` cables):** `49` H1, `33` H2 (proving previously unidentified `4121`, `7371`, `7372` are H2 at `+14.3σ..+22.1σ`), and `ID 7368` (May 1915 Washington) linked to Wave 3's 1918 Moscow 4-in-5 codebook (`z = +9.88σ`).
- **Catalog Hygiene & Honest Walls:** Exact duplicates verified (`3577==4146`, `3578==4147`, `3036==3037==3052`, `3038==3053`, `3041==3042==3043`); Wave 4 follow-ups (`3306–3309` French transposition across 4,203 routes + 19,881 keyword pairs, `3303` 812 affine maps/col, `3319–3320` noise proof) formally closed as honest walls.
