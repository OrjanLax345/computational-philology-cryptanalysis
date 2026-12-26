# Catalogue #12039 (`colombo_thelma_1941`) — Archival & Cryptanalytic Report

**Verdict:** `UNSOLVED_STRUCTURAL_ANALYSIS`  
**Attribution:** Google Gemini (via Google Antigravity)  
**Target:** Admiral at Colombo -> Norwegian motor tanker *M/T Thelma* (`LJSJ`), 25 September 1941, `1037 DGZ` (`0536 GMT/25`), `cde 22` (indicators `cfyw uqlu` + 20 body groups, annotated `nicht geloest`), intercepted by German auxiliary cruiser *Kormoran* (`Schiff 41`).  
**Primary Source:** NARA RG 242, Microfilm Publication T1022, Roll 3051 (NAID `338691929`), frames `728` & `729` (intercept sheet `Anlage zu Kriegstagebuch Schidd [sic] 41 - Seite 170 -`) and frames `679` & `680` (*Kormoran* War Diary pp. 170–171).

---

## 1. Executive Summary

An exhaustive frame-by-frame archival audit of **40 unrestricted NARA RG 242 T1022 microfilm rolls (32,162 digitized objects)**, coupled with high-resolution visual verification of **16 primary TIFF scans**, establishes both the exact historical identity of the unsolved `1037 DGZ` transmission and why it defeated *Kormoran*'s *Bord-B-Dienst*—and remains cryptanalytically unsolvable without surviving British key tables:

1. **Primary War Diary Breakthrough (`T1022` Roll 3051, ff. 679–680, KTB pp. 170–171):** Captain Theodor Detmers explicitly logged on 25 September 1941 that the unsolved `1037 DGZ` (`1237` ship time) message was transmitted **`nach neuem Verfahren`** ("in the new procedure"), 3 hours 48 minutes before Admiral Colombo transmitted the `1222 DGZ` (`1422` ship time) message in legacy **`Tafel 13`** (`S.P. 02272(13)`). Detmers wrote that both messages presumably had the **same content** (`sodass anzunehmen ist, dass beide F.T. gleichen Inhalt haben`) and attached the intercept sheet (`1 Anlage`), which Seekriegsleitung annotated in the margin for **`MND III`** (Marine-Nachrichtendienst III, German naval cryptanalysis). One day earlier (24 September, `f. 679`), after seizing the cipher books of the Greek freighter *Stamatios G. Embiricos* intact, Detmers lamented that *"unfortunately she was not equipped with the new procedure"* (`Leider war es mit dem neuen Verfahren nicht ausgeruestet`).
2. **Exact September 1941 Merchant Cipher Architecture (`T1022` Roll 1816, ff. 374–375, citing `AMSI 462`/`488` and an Admiralty notice of `20.9.41`):** Five days before our intercept, German naval intelligence recorded the exact secret books assigned to merchant ships over 500 GRT:
   - **British ships (Category A):** `S.P. 02272` general recoding tables, **`Tabellenserie SP 02404`** (*"issued personally only to masters of independently routed vessels"*), `Merchant Navy Code and Decode`, and `Mersigs, Band I (noch nicht in Kraft — not yet in force)`.
   - **Allied / Norwegian ships (Category C):** `S.P. 02272` series, `Merchant Navy Code and Decode`, and `Mersigs, Band I (not yet in force)` — **without `SP 02404`**.
   This explains why Admiral Colombo's `0536 GMT` message (`neues Verfahren`) was followed 3h 48m later by a `0924 GMT` retransmission in legacy `Tafel 13` (which B-Dienst and raider *Bord-B-Dienst* had already broken by 11 April 1941, per `T1022` Roll 2943 ff. 123–124, 737–738).
3. **Exhaustive Cryptanalytic Falsification of Static Models:** Although both messages share exact length (`cde 22` = 2 indicators + 20 body groups), Message 1's 20 ciphertext groups (`C1`) cannot be derived from Message 2's 20 base MNC codegroups (`P2`) by **any** static bigram table (vertical, horizontal, split-group, strided, flat, flipped, shifted, reversed, or column-permuted), **any** monoalphabetic or periodic polyalphabetic cipher (periods 1–8), or **any** letter transposition. In particular, the repeated base group `mqwd` (`fullstop`, positions 7 and 16) maps to distinct groups (`kula` and `wpce`), and all three repeated vertical bigrams in `P2` (`ZV`, `LU`, `WG`) conflict in `C1`. This is consistent with either a **position-dependent / running-key / subtractor / multi-table recoding** indexed by `cfyw uqlu` applied to `P2`, or an independently worded 20-group MNC message.
4. **40-Roll Archival Negative Confirmation:** Neither the `cfyw / uqlu` key table, nor `S.P. 02404`, nor the 4-letter Merchant Navy Code codebook appears in any of the 40 NARA T1022 rolls audited (`0` true indicator hits outside Roll 3051 ff. 728–729; `0` MNC base-codegroup codebook hits outside Roll 3051 ff. 728–729).

Because a contextual inference of probable shared plaintext from *Kormoran*'s War Diary is **not** a cryptographic decryption of `C1`, the target message is classified honestly as **`UNSOLVED_STRUCTURAL_ANALYSIS`**.

---

## 2. Prior-Work & Literature Sweep

- **Public cipher repositories and issues:** `0` matching entries or issues for Catalogue `#12039`, *Thelma*, *Kormoran*, `LJSJ`, `338691929`, or `cfyw uqlu` (only unrelated open issue `#4040` on `dbourdeau/cyphersolver` matched `"merchant navy"` in an 1811 context).
- **Published literature:** Ralph Erskine (*Cryptologia*, citing PRO HW 40/65) documented that the 1940–1942 British Merchant Navy Code (MNC) used 4-letter base codegroups omitting vowels `E, I, O` and forbidding `H` at indices `0` and `3`, superenciphered by `S.P. 02272(n)` recoding tables. Both rules are verified below on Message 2. Secondary naval summaries mention *Thelma*'s later reply (`1950` ship time: intending to proceed direct to Cape Town), not a key or decryption for the `1037 DGZ` unsolved intercept.
- **Vessel identification:** *M/T Thelma* (`LJSJ`), 8,297 GRT Norwegian motor tanker (built 1937, Götaverken, Gothenburg; owners Tønnevolds Rederi A/S, Grimstad; Nortraship service); later torpedoed and sunk 26 August 1942 by *U-162* at `13.20°N 58.10°W` (2 crew lost).

---

## 3. Verbatim High-Resolution Transcription (`T1022` Roll 3051 ff. 728–729)

Both intercepts appear on a single typed attachment sheet (`Anlage zu Kriegstagebuch Schidd [sic] 41 - Seite 170 -`), filmed twice on Roll 3051 as frame `728` (handwritten `3`) and frame `729` (handwritten `4`):

### Message 1 — Target (`nicht geloest`, 22 groups)
```text
25.9.1941 1037 DGZ von Admiral Colombo an Norweger Thelma/LJSJ
cde 22
cfyw   [indicator 1]
uqlu   [indicator 2]
qdaf xnos knpi xyww mdbs byrl adgc kula ajdz omhe(i)
ycjo ytgg goah ibov dlhq exwd wpce ciyt gowb hphp
0536 GMT/25
```
- **Clerk query:** Body group 10 is typed `omhe(i)` on both filmings (uncertain 4th letter `e` vs. `i`).
- **Alphabet:** All 26 letters appear in the 20 body groups (`E=3, I=3, O=6`; `H` at positions `[2, 3, 2, 0]`), confirming superenciphered output rather than raw MNC base code.
- **Vertical bigrams (40 total, 38 unique):** Only repeat is `AO` x3 (positions `2`, `16`, `26` — pairs `qdaf/xnos` col 2, `ajdz/omhe` col 0, `goah/ibov` col 2), identical under both `omhe` and `omhi`.

### Message 2 — Companion (`geloest nach Tafel 13`, 22 groups)
```text
25.9.1941 1222 DGZ von Admiral Colombo an Norweger Thelma/LJSJ
cde 22
zthc   [indicator 1]
mvgl   [indicator 2]
```

| # | Cipher (`C2`) | Base MNC (`P2`) | Period Gloss | # | Cipher (`C2`) | Base MNC (`P2`) | Period Gloss |
|---|---|---|---|---|---|---|---|
| 1 | `ukdr` | `fzwb` | acknowledge | 11 | `czik` | `mlnu` | Cochin |
| 2 | `laqw` | `zvka` | my 01 - | 12 | `onpp` | `qmjt` | Colombo |
| 3 | `igqd` | `dwgz` | - 58 | 13 | `pdzw` | `aqgf` | or |
| 4 | `lnye` | `ywzl` | 19 th september | 14 | `hsyp` | `vgmr` | Mombasa |
| 5 | `bmso` | `fbpg` | ordering | 15 | `vitd` | `scwl` | for |
| 6 | `ddxn` | `mhmw` | you to | 16 | `kyam` | `rkgu` | bunker |
| 7 | `kkzb` | `tzpx` | Cape Town | 17 | `uktl` | `mqwd` | fullstop |
| 8 | `zffj` | `mqwd`* | fullstop | 18 | `jiau` | `ajgm` | report |
| 9 | `dmhx` | `lbry` | if nessecary *(sic)* | 19 | `kfiv` | `zcpl` | intention |
| 10 | `mwxp` | `uqyt` | call | 20 | `aome` | `vwka` | by W/T (`0924 GMT/25`) |

*\*Clerk overstrike:* Group 8 base code shows a single struck-out letter before `qwd` (`m[X]qwd`), confirmed by group 17 `uktl -> mqwd` (`fullstop`).  
**MNC base-code alphabet check (80 letters):** `E=0`, `I=0`, `O=0`; `H` appears once at index `1` (`mhmw`), matching Erskine/*Cryptologia* exactly.

### Verified `Tafel 13` Partial Key (`S.P. 02272(13)`)
- **Mechanism:** Consecutive pairs of 4-letter MNC base groups are written vertically; each of the 4 vertical bigrams per pair is replaced via a 26x26 (676-entry) table; two un-recoded indicators (`zthc`, `mvgl`) are prepended (verified verbatim against captured `S.P. 02272(8)` and `02272(9)` on Rolls 2941 & 4095).
- **Attestation split:** **`37` active entries = `3` attested >=2x (`ZV->KA` x2, `LU->DM` x2, `WG->TA` x2) + `34` singletons (`1x`)**, **`0` conflicts**.
- **Structural properties:** `1/1` observed reciprocity (`LU <-> DM`), `0/37` fixed first letters, `0/37` fixed second letters.

---

## 4. Primary-Source Archival Reconstruction (`T1022` Rolls 3051, 1816, 2943, 3659, 4095)

High-resolution visual inspection of 16 NARA RG 242 TIFF scans establishes the exact operational timeline:

1. **11 Jan & 19 Aug 1940 (`Roll 3052`, ff. 269, 275; duplicated `Roll 3134`, ff. 623–629):** German translation of *Admiralty Serially Lettered Messages*. `Message AA` introduces MNC + `Merchant Navy Recoding Table No. 1` on 11 January 1940; `Message CM` replaces `S.P. 02272(4)` with `S.P. 02272(5)` on 19 August 1940.
2. **Late 1940 capture & 3 Jan 1941 recall (`Roll 2941`, ff. 1087–1102; `Roll 4095`, ff. 639–652; `Roll 2943`, f. 330):** Auxiliary cruiser *Komet* (`Schiff 45`) captured `S.P. 02272(8)` (`Copy No. 7763`) and `S.P. 02272(9)` (`Copy No. 7744`, dated 15 May 1940; `1. Skl. 2642 g.Kdos./41`), filmed identically on Rolls 2941 and 4095. On 3 January 1941 (`Roll 2943`, f. 330), Oxford broadcast `Adm. Message EA` ordering all envelopes containing `S.P. 02272(8)` and `(9)` returned to Naval Control Service Officers.
3. **March–April 1941 breaks of `Tafel 11` and `Tafel 13` (`Roll 3134`, ff. 452–453; `Roll 2943`, ff. 123–124, 737–738):** Raider *Bord-B-Dienst* reconstructed `560` bigrams of `Tafel 11` independently by 28–29 March 1941 (`Roll 3134`, ff. 452–453). By 10 April 1941 (`Roll 2943`, ff. 123, 737), GBMS broadcasts used four tables simultaneously: *"Tafel 10, 11 und 12 bekannt, Tafel 13 noch nicht."* On 11 April 1941 (`Roll 2943`, ff. 124, 738), *"Die Tafel 13 ist ohne Gruppen aus der Heimat vom Funkmeister Menzel gelöst und in Benutzung"* / *"Ab 11.4. können auch alle Funksprüche nach Tafel 13 entschlüsselt werden."*
4. **20 September 1941 Allied merchant cipher suite (`Roll 1816`, ff. 374–375, pp. 54–57):** SKL/B-Dienst intelligence report citing `AMSI 462`, `AMSI 488`, `CAMSI 504`, and `Admiralitätsnachricht v. 20.9.41`:
   - British vessels >500t with W/T carry `S.P. 02272`, **`Tabellenserie SP 02404`** (*"nur den Kapitänen von Einzelfahrern persönlich zu übergeben"*), `Merchant Navy Code and Decode`, and `Mersigs, Band I (noch nicht in Kraft)`.
   - Allied (including Norwegian) vessels >500t with W/T carry `S.P. 02272`, `Merchant Navy Code and Decode`, and `Mersigs, Band I (noch nicht in Kraft)` — **without `SP 02404`**.
5. **24–25 September 1941 *Kormoran* intercepts (`Roll 3051`, ff. 679–680, KTB pp. 170–171):**
   - *24 Sept (`f. 679`):* Greek steamer *Stamatios G. Embiricos* captured with complete cipher books, *"Leider war es mit dem neuen Verfahren nicht ausgeruestet."*
   - *25 Sept (`f. 680`):*
     - `1422` (`1222 DGZ`, `0924 GMT/25`): Intercepted `Tafel 13` signal to Norwegian tanker *Thelma* (`8,297 BRT`), noting that at `1237` (`1037 DGZ`, `0536 GMT/25`) a signal **`nach neuem Verfahren`** had been sent to the same ship from the same sender, *"sodass anzunehmen ist, dass beide F.T. gleichen Inhalt haben. Abschriften sind beigefuegt."* Left margin annotated in ink for **`MND III`**.
     - `1800`: *Thelma* requests repeat of the signal (DF bearing `43°` true, near Minicoy).
     - `1950`: *Thelma* signals Colombo her intention to proceed direct to Cape Town (DF bearing `43°` true), directly confirming Message 2's routing order.
6. **January 1943 continuation (`Roll 3659`, ff. 223, 235, 383):** Naval Attaché Tokyo diary confirms *Schiff 28* (*Michel*) later captured `S.P. 2405 (Mersigs Vol. II)` alongside `S.P. 02272(18)` and `(19)`, which Berlin urgently requested by radio in January 1943.

---

## 5. Exhaustive 40-Roll NARA T1022 Archival Audit (32,162 Objects)

All 9 high-priority T1022 rolls previously flagged for `Merchant Navy Recoding`, `Recoding Table`, `Merchant Navy Code`, and `Tafel 13–18`, plus Rolls `2941` and `3051` and 29 additional T1022 rolls hitting `Tafel 13–18`, `uqlu`, or `Thelma` (**40 rolls total, 32,162 digital objects**), were downloaded via NARA's `extractedText` API and scanned programmatically frame-by-frame:

| Roll | NAID | Objects | Primary Finding |
|---|---|---|---|
| **3051** | `338691929` | 809 | Target intercept (`ff. 728–729`) + *Kormoran* KTB (`ff. 679–680`, `"nach neuem Verfahren"`, `MND III` referral) + `Afric Star` MNC/Tafel 7 capture (`ff. 420, 426–427`). |
| **3052** | `338692739` | 612 | *Admiralty Serially Lettered Messages* (`ff. 269–275`, citing `S.P. 02272(1)/(5)`) + decrypted Australian MNC traffic (`ff. 217–219`); no recoding tables or codebook. |
| **4095** | `339480638` | 682 | Exact duplicate filming of *Komet* `S.P. 02272(8)` & `(9)` (`ff. 639–652`, `Copy Nos. 7763/7744`); no 1941 tables or codebook. |
| **3134** | `338753097` | 803 | German *Doppelbuchstaben-Tauschtafel* `Tafel 1/2` + *Kastenwürfel* (`ff. 31–35`, not MNC); raider break of MNC `Tafel 11` (`ff. 452–453`); duplicate *Admiralty Messages* (`ff. 623–629`). |
| **3659** | `339179018` | 851 | Jan 1943 Tokyo diary reporting *Schiff 28* capture of `S.P. 2405 (Mersigs Vol. II)` & `S.P. 02272(18)/(19)` (`ff. 223, 235, 383`); tables not filmed on roll. |
| **4014** | `339425086` | 850 | POW interrogation of RN wireless operators on Naval Code/Cypher `grid`/`stencil` subtractor (`ff. 222–229`); no MNC tables. |
| **4317** | `339644390` | 730 | **False positive:** German G7e electric torpedo technical manual (`Tafel 4–25` diagram plates). |
| **1816** | `337428864` | 656 | SKL/B-Dienst Sept 1941 merchant cipher inventory (`ff. 324, 374–375`) documenting `S.P. 02272`, `SP 02404`, `MNC`, and `Mersigs Band I (noch nicht in Kraft)`. |
| **2945** | `338605422` | 732 | *Schiff 16 (Atlantis)* KTB citing 1940 MNC `Tafeln 1, 2, 5` (`ff. 383–481`) + unrelated German `Schnepfesignaltafel Tafel 15` (`f. 174`). |
| **4139** | `339496692` | 410 | English translation of *Atlantis* KTB (1940), noting need for MNC Table No. 5 (`ff. 230–231`). |
| **2941** | `338601750` | 1,133 | Captured *Komet* `S.P. 02272(8)/(9)` (`ff. 1087–1102`); no 1941 tables or codebook. |
| **2943** | `338603504` | 970 | `Adm. Message EA` recalling `S.P. 02272(8)/(9)` (`f. 330`); break of `Tafel 13` on 11 Apr 1941 (`ff. 123–124, 737–738`). |
| **28 other rolls** | *(see JSON)* | 22,924 | Rolls `64, 289, 326, 327, 481, 798, 816, 1096, 2111, 2388, 2776, 2810, 2832, 2882, 3028, 3064, 3116, 3196, 3197, 3379, 3396, 3650, 3655, 3676, 3704, 3942, 4188, 4225`: **0** MNC recoding tables, **0** MNC codebook pages, **0** true indicator hits (`uqlu` on Roll 3655 `seq 74` is an OCR artifact for a 1943 handwritten signature). |

**Exact 40-roll token totals (excluding Roll 3051 ff. 728–729):** `cfyw = 0`, `uqlu = 0` true (`1` OCR artifact), `zthc = 0`, `mvgl = 0`, any of the 19 unique MNC base codegroups from Message 2 = `0`.

---

## 6. Cryptanalytic Tests on Message 1 (`C1`) vs. Message 2 (`P2`)

Given Detmers' contemporary hypothesis that both `cde 22` messages shared the same content, we tested every deterministic cipher family linking `P2` (80 letters) to `C1` (80 letters, under both `omhe` and `omhi`):

1. **Static Bigram Recoding (all orientations & pairings):**
   - Standard vertical `(k, k+1)` offset 0: `0` matches, `3` conflicts (`ZV->{DN,GH}`, `LU->{AO,QD}`, `WG->{HW,CY}`).
   - Flipped vertical, offset 1, vertical strides `2, 5, 10`, horizontal `(0,1)+(2,3)` & `(1,0)+(3,2)`, split-group `(0,2)+(1,3)` & `(0,3)+(1,2)`, and flat stream offsets `0/1`: **every single model yields `0` matches and `2–4` conflicts**.
   - Extended sweep over shifts `-3..+3`, offsets `0/1`, group reversal, 5 column permutations, and indicator shifts `0..2`: **`0` configurations with >=2 matches**.
2. **Repeated Base Group `mqwd` (`fullstop` at positions 7 and 16):** Encrypts to `kula` (pos 7) and `wpce` (pos 16) in `C1`, ruling out any position-independent group substitution.
3. **Letter-Level Modular & Polyalphabetic Checks:**
   - `C1 - P2 (mod 26)` has `IC = 0.0427` (`0.0430` with `omhi`); `C1 + P2 (mod 26)` has `IC = 0.0392` (`0.0389` with `omhi`), indistinguishable from uniform random (`0.0385`).
   - No periodic polyalphabetic key (periods `1–8`) achieves fewer than 4 conflicts; letter multisets of `C1`, `C2`, and `P2` are all distinct (ruling out pure transposition).
4. **Overlap with `Tafel 13`:** Only `1/40` of `C1`'s vertical bigrams (`DE` at pos 28 -> `ZL`) appears in the 37 known `Tafel 13` ciphertexts (expected `2.19` by chance).

**Structural Conclusion:** Message 1 (`1037 DGZ`, `cfyw uqlu`) cannot be decrypted from the 20-group ciphertext alone. Resolution requires locating either the physical September 1941 British key table (`S.P. 02404` or the `neues Verfahren` recoding specification containing `cfyw / uqlu`) or an original British Admiralty / Colombo wireless log copy (e.g., UK National Archives `ADM 199` / `HW 40`).

---

## 7. Reproducibility

Run the strictly read-only verifier:
```bash
python verify_cat12039.py
```
It verifies all 16 SHA-256 TIFF hashes in `scan_manifest.json`, verbatim message counts, MNC base-code alphabet constraints, the 37-entry `Tafel 13` partial key (`3 >= 2x + 34 singletons`, `LU <-> DM` reciprocity, `0` conflicts), all negative structural/algebraic tests between `P2` and `C1`, and full output hygiene.
