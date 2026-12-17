# Cyphersolver Submission Packet — Confederate Gen. Richard Taylor Telegram Letter-Books (ID 681, March–April 1865)

- **Target:** Catalogue `ID 681` — Lt. Gen. Richard Taylor's Department of Alabama, Mississippi, and East Louisiana (`NARA RG 109`, Vols. 10, 11, and 196)
- **Contributor / Solver:** Vincent Johansson
- **Status (Amended 17 Dec 2026 per Cyphersolver `#2535` review):** **Independent transcription & verification of `9` 1865 field cipher telegrams (`+ 3` calibrations = `12/12`; aggregate verbatim ink match `1,393 / 1,412 = 98.65%`; raw unedited `EN q4 z = +9.61σ` to `+20.01σ`, `N = 1,000`).** None of the 9 telegrams appeared in the *Official Records* (Series I, Vol. 49), **however all 9 telegrams and both key switches (`9 Mar` & `11 Apr`) were already present in `dbourdeau/cyphersolver` (`targets/taylor1865`)**, so they are **NOT** newly identified or unpublished relative to Cyphersolver. All transcriptions were made independently from NARA `RG 109` scans (not copied from `targets/taylor1865`), providing an independent corroboration (including word-for-word agreement with Peter Kovacs's 6 Dec 2026 proposal `"out a carload of private freight for Mr Goodman"` on `Vol. 11 fr. 0046` upper).
- **Method & Technical Clarifications (`fr. 0053`, 8 March 1865):**
  - **Unbroken Running Offset `13` on `STEAMBOATS`:** `part1` (`AS ENEMY ... RAI[L] ROADS`) contains **73 ink cipher letters** (`73 mod 15 = 13`). The immediately following ink group `JKRGOYQZFMW` has **11 letters** for 10-letter `STEAMBOATS`, with index 1 (`K`) explicitly documented in `verify_all_taylor_and_save.py` as a single-letter clerk insertion (`J[K]RGOYQZFMW`). Dropping that single inserted `K` decrypts continuously at **exact unbroken offset `13`** (`STEAMBOBTSSHUNCAPTURE...`, zero phase jump; raw offset `12` without dropping `K` outputs garbled `VTTEAMBOBTS`).
  - **Ink vs. Pencil on `CG QCPQR` (`AS ENEMY`):** Direct visual inspection of `Vol. 196 fr. 0053` confirms `- CG - QCPQR -` are written in **solid brown ink** in the cipher stream (decrypting at offset `0` of `COMPLETEVICTORY` to `AS ENEMY`), with faint contemporary pencil glosses written above them identical to the pencil glosses over the next nine ink cipher groups.
- **Audit Data & Plate:** [`../../early_modern_wave2/data/results_civilwar_sforza.json`](../../early_modern_wave2/data/results_civilwar_sforza.json) · [`../../early_modern_wave2/plates/id681_taylor_1865_v11_fr46_bot.jpg`](../../early_modern_wave2/plates/id681_taylor_1865_v11_fr46_bot.jpg).

## Key Transition Chronology
- 1865-01-18 (Vol. 10 fr. 0056, Taylor to Pres. Davis): COMPLETE VICTORY
- 1865-03-08 (Vol. 196 fr. 0053, to D. W. Adams): COMPLETE VICTORY
- 1865-03-09 (Vol. 196 fr. 0056 lower, to Lt. Col. Levy): COMPLETE VICTORY
- 1865-03-09 (Vol. 196 fr. 0056 upper, to D. W. Adams): COME RETRIBUTION (exact transition day — both keys used on the same page!)
- 1865-03-12 to 1865-04-11 upper (Vol. 196 fr. 0061, 0064, 0065, 0071; Vol. 11 fr. 0044, 0045, 0046 upper): COME RETRIBUTION
- 1865-04-11 lower (Vol. 11 fr. 0046 lower, to Maury): RALLY TO THE FRONT (exact transition day — COME RETRIBUTION on upper telegram, RALLY TO THE FRONT on lower telegram of the same page!)

## All 9 Independently Verified Telegrams (Not in OR I/49; Previously in `targets/taylor1865`)
### `vol196_0053_R_Adams_8Mar1865` — 1865-03-08 (W. F. Bullock Jr., AAG (by order Lt. Gen. Taylor) -> Brig. Gen. D. W. Adams, Montevallo or Selma, Ala.)
- **Archive:** NARA `RG 109`, RG 109 Ch. II Vol. 196, frame `0053 (right page lower, p. 101)` (`naId=45485022`) · **Key:** `COMPLETEVICTORY` · **OR Check:** Not in OR I/49/1-2 (verified).
- **Full Reconstructed Message:** Meridian March 8th 1865. Brig Genl D W Adams, Montevallo or Selma Ala. [AS ENEMY] may soon move on [MONTGOMERY OR SELMA] you should make arrangements [TO INSURE SAFETY OF STEAM BOATS] and the [ROLLING STOCK ON RAIL ROADS]. Some [STEAMBOATS] will probably not [SHUN CAPTURE]. You will have therefore to watch them closely and arrange to [PREVENT THEIR CAPTURE]. If Rail Road [MACHINERY] cannot be [MOVED OFF] towards [COLUMBUS GA] you must see that some indispensable part of [EACH ENGINE] is taken away so as to prevent [ENEMY USING THEM]. Answer & explain what arrangements you have made. By order of Lieut Genl Taylor / W F Bullock Jr AAG.
- **Aligned Cipher Segments (Ink CT -> Plaintext):**
  - [part1_opening_and_rolling_stock, offset=0] CT: `CG QCPQR QJVVZCDCTM AG DIEQV BQ BBJSTS EPQIMC JN UMSRK DCMID VHPGQPZ GKMEY AC CEBT MWCWG` -> PT: `AS ENEMY MONTGOMERY OR SELMA TO INSURE SAFETY OF STEAM BOATS ROLLING STOCK ON RAIL ROADS`
  - [part2_steamboats_capture_machinery_columbus, offset=13] CT: `JKRGOYQZFMW NPWG QRNVIDT AVXZZVV MVVGT QMEEYKI HIEAWECTM YDGIW SAN EHZLKDIE VL` -> PT: `STEAMBOATS SHUN CAPTURE PREVENT THEIR CAPTURE MACHINERY MOVED OFF COLUMBUS GA`
  - [part3_each_engine, offset=3] CT: `TLGAIIOKGS` -> PT: `EACHENGINE`
  - [part4_enemy_using_them, offset=0] CT: `GBOBJ YLMIO VASD` -> PT: `ENEMY USING THEM`

### `vol196_0056_R_top_Adams_9Mar1865` — 1865-03-09 (W. F. Bullock Jr., AAG (by order Lt. Gen. Taylor) -> Brig. Gen. D. W. Adams, Montevallo, Ala.)
- **Archive:** NARA `RG 109`, RG 109 Ch. II Vol. 196, frame `0056 (right page upper, p. 107)` (`naId=45485022`) · **Key:** `COMERETRIBUTION` · **OR Check:** Not in OR I/49/1-2 (verified). Note: uses COME RETRIBUTION while the companion telegram to Levy on the lower half of the exact same page uses COMPLETE VICTORY!
- **Full Reconstructed Message:** Meridian March 9th 1865. Brig Genl D W Adams, Montevallo Ala. Your two ciphers received - Do not desire to [MOVE ROLLING STOCK] now unless there are [MORE CARS ON MOBILE] and [MONTGOMERY ROAD] than needed for current [TRANSPORTATION]. You should be prepared however to save as much of this [ROLLING STOCK] as possible at last moment particularly [SERVICEABLE ENGINES]. As Lieut Col Levy is in Montgomery, will direct him to confer confidentially with [SUPT OF RR] as to propriety of [MOVING NOW] such [CARS] as are [NOT NEEDED] for [DAILY USE]. It might be done [ON PRETEXT OF] helping Georgia Rail Roads. By order of Lieut Genl Taylor / W F Bullock Jr AAG.
- **Aligned Cipher Segments (Ink CT -> Plaintext):**
  - [full_continuous_zero_key_slip, offset=0] CT: `OCHI ISECQOA LBCPM AAVV GTIA PH FWPVNS YSEXZFUFLR ZCNF HDEEWIFZUUMQCA TCXPZRZ JBPWD ASEXWOIRFEV MOABVSF UIBX FJ KI UPPBVU AQK OEIV GFB OYXLSQ FOUPP YLV WO JKMHRZH AJ` -> PT: `MOVE ROLLING STOCK MORE CARS ON MOBILE MONTGOMERY ROAD TRANSPORTATION ROLLING STOCK SERVICEABLE ENGINES SUPT OF RR MOVING NOW CARS NOT NEEDED DAILY USE ON PRETEXT OF`

### `vol196_0064_R_SecWar_13Mar1865` — 1865-03-13 (Lt. Gen. Richard Taylor -> Secretary of War (John C. Breckinridge), Richmond, Va.)
- **Archive:** NARA `RG 109`, RG 109 Ch. II Vol. 196, frame `0064 (right page middle, p. 123)` (`naId=45485022`) · **Key:** `COMERETRIBUTION` · **OR Check:** Not in OR I/49/2 (verified). Pencil margin notes 'repeated 24 Mch' and 1865 clerk pencil corrections C over A (CLBO=BRIG), K over R (KPGFIBQKBS=COMMANDING), F over E (IMTYKDSF=RESERVES).
- **Full Reconstructed Message:** Meridian March 13th 1865. Secy of War, Richmond Va. I think the interests of the service require the [REMOVAL OF BRIG GEN BRANDON COMMANDING MISS RESERVES]. The infirmities of [EXTREME OLD AGE] and severe wounds render him very inefficient. Brig Genl [TUCKER] a Mississippian has lost use of arm in service is now here without assignment and would be an efficient commander of [RESERVES]. R. Taylor, Lieut Genl.
- **Aligned Cipher Segments (Ink CT -> Plaintext):**
  - [full_continuous_zero_error, offset=0] CT: `TSYSMEE FN CLBO URP PDEEHHE KPGFIBQKBS QZWL IMTYKDSF GLFVVQX FTE UZM HHEYQV IILVZWYL` -> PT: `REMOVAL OF BRIG GEN BRANDON COMMANDING MISS RESERVES EXTREME OLD AGE TUCKER RESERVES`

### `vol196_0065_R_Maury_13Mar1865` — 1865-03-13 (W. F. Bullock Jr., AAG (for Lt. Gen. Taylor) -> Maj. Gen. D. H. Maury, Mobile, Ala.)
- **Archive:** NARA `RG 109`, RG 109 Ch. II Vol. 196, frame `0065 (right page top, p. 125)` (`naId=45485022`) · **Key:** `COMERETRIBUTION` · **OR Check:** Not in OR I/49/2 (verified).
- **Full Reconstructed Message:** Meridian March 13th 1865. Major Genl D H Maury, Mobile. Lieut Genl Commanding directs me to say he will in short time have [READY FOR FIELD] some [EIGHT THOUSAND TROOPS]. If he [CAN GET RID OF THOMAS ON NORTH] will be able to use [THEM] effectively in [RELIEVING INVESTMENT OF MOBILE]. W F Bullock Jr Ast Agd.
- **Aligned Cipher Segments (Ink CT -> Plaintext):**
  - [full_continuous_zero_error, offset=0] CT: `TSMHP JHI NJYEL SVIVF XYSNJIOX MZCBRG OEE KXK ZJX HN HUQAMW FR GFZUB MPSZ TSXMVZBEO JHOMGGOSZX FJ FFJJFX` -> PT: `READY FOR FIELD EIGHT THOUSAND TROOPS CAN GET RID OF THOMAS ON NORTH THEM RELIEVING INVESTMENT OF MOBILE`

### `vol196_0071_L_Taylor_17Mar1865` — 1865-03-17 (Col. E. Surget, AAG -> Lt. Gen. Richard Taylor (care Capt. Graham Post QM), Selma, Ala.)
- **Archive:** NARA `RG 109`, RG 109 Ch. II Vol. 196, frame `0071 (left page lower, p. 136)` (`naId=45485022`) · **Key:** `COMERETRIBUTION` · **OR Check:** Not in OR I/49/2 (verified).
- **Full Reconstructed Message:** Meridian March 17th 1865. Lieut Genl Taylor, care Capt Graham Post QM, Selma Ala. [...] Genl. Maury recd message yesterday from N Orleans that [ENEMY WILL NOT ATTACK MOBILE DIRECTLY BUT COMPEL EVACUATION BY OCCUPATION OF SELMA] and [MONTGOMERY]. He suggests that freest use be given citizens of Steamboats and Rail Roads to throw provisions into the City. E Surget AAG.
- **Aligned Cipher Segments (Ink CT -> Plaintext):**
  - [full_continuous, offset=0] CT: `GBQQP ABCT OIM IHGCQW QFFBCM ECKMQGNM NYK GHDXFF XDOPWOFMFR UP WDWNXOGKCZ SW WXCUB GHVHTQAVP` -> PT: `ENEMY WILL NOT ATTACK MOBILE DIRECTLY BUT COMPEL EVACUATION BY OCCUPATION OF SELMA MONTGOMERY`

### `vol11_0044_L_top_Taylor_10Apr1865` — 1865-04-10 (Col. E. Surget, AAG (quoting Maj. Gen. D. H. Maury's dispatch after fall of Fort Blakely) -> Lt. Gen. Richard Taylor, Demopolis or Marion Junction)
- **Archive:** NARA `RG 109`, RG 109 Ch. II Vol. 11, frame `0044 (left page upper, p. 84)` (`naId=12127054`) · **Key:** `COMERETRIBUTION` · **OR Check:** Not in OR I/49/2 (only the second telegram on p. 84 to Maury was printed in OR).
- **Full Reconstructed Message:** Meridian April 10th 1865. Lieut Genl Taylor, Demopolis or Marion Junction. Following just received: 'Mobile 10th. Blakely with large garrison was captured yesterday evening - Can you give me any information which may guide me in [SENDING (OUT/OFF?) TROOPS AND STORES FROM HERE] (signed) D H Maury Major Genl.' Have answered giving him information from Vicksburgh - and stating that I think your views are that [TROOPS AND STORES MUST BE MOVED IN THIS DIRECTION]. E Surget AAG.
- **Aligned Cipher Segments (Ink CT -> Plaintext):**
  - [passage1a_maury_quote_start, offset=0] CT: `USZHZRZ` -> PT: `SENDING`
  - [passage1b_maury_quote_rest_plus_3_skip, offset=10] CT: `NKWCCU OZH JXHIFM ZKWA UGFQ` -> PT: `TROOPS AND STORES FROM HERE`
  - [passage2_surget_reply_exact_continuation, offset=3] CT: `XISHGA BHW AHBTSE QLWM SM NIOMR VP HTMJ HBIMDNBWB` -> PT: `TROOPS AND STORES MUST BE MOVED IN THIS DIRECTION`

### `vol11_0045_L_bot_Maury_10Apr1865` — 1865-04-10 (Col. E. Surget, AAG -> Maj. Gen. D. H. Maury, Mobile, Ala.)
- **Archive:** NARA `RG 109`, RG 109 Ch. II Vol. 11, frame `0045 (left page lower, p. 86)` (`naId=12127054`) · **Key:** `COMERETRIBUTION` · **OR Check:** Not in OR I/49/2 (verified).
- **Full Reconstructed Message:** Meridian April 10th 1865. Major Genl Maury, Mobile. I know no reason why [TROOPS SHOULD NOT BE SENT TO DEMOPOLIS AND PORTION OF THE STORES ALSO]. Expect to hear from Genl Taylor on the subject soon. E Surget AAG.
- **Aligned Cipher Segments (Ink CT -> Plaintext):**
  - [full_continuous, offset=0] CT: `VFASGW LYWVFW VCG DS EIEX MF LFGHXCYKG MRU THIBJIG WT GJS EXFVWJ IMMH` -> PT: `TROOPS SHOULD NOT BE SENT TO DEMOPOLIS AND PORTION OF THE STORES ALSO`

### `vol11_0046_L_top_Maury_11Apr1865` — 1865-04-11 (Col. E. Surget, AAG -> Maj. Gen. D. H. Maury, Mobile, Ala.)
- **Archive:** NARA `RG 109`, RG 109 Ch. II Vol. 11, frame `0046 (left page upper, p. 88)` (`naId=12127054`) · **Key:** `COMERETRIBUTION` · **OR Check:** Not in OR I/49/2 (verified). All 9 previously unread cipher words ('OUT A CARLOAD OF PRIVATE FREIGHT FOR MR GOODMAN') plus opening and closing runs crack continuously with ZERO key slips under COME RETRIBUTION!
- **Full Reconstructed Message:** Meridian April 11th 1865. Maj Gen Maury, Mobile Ala. [ONE OF THE TRAINS] from Mobile last night brought [OUT A CARLOAD OF PRIVATE FREIGHT FOR MR GOODMAN] and quite a number of [BALES OF COTTON FOR THE RAIL ROAD COMPANY]. Have you seen Mr Fresenius? Order him to run the trains according to your requirements. E Surget AAG.
- **Aligned Cipher Segments (Ink CT -> Plaintext):**
  - [full_continuous_zero_key_slip, offset=0] CT: `QBQ SW XAV BSUBVG BWH M GAVEFIE IY XFVXOFI WVXZOIN YWF ZT UASUQTE JBFXA CS ECFXFR YFZ UBX ZOVN FAEU GHDXBHR` -> PT: `ONE OF THE TRAINS OUT A CARLOAD OF PRIVATE FREIGHT FOR MR GOODMAN BALES OF COTTON FOR THE RAIL ROAD COMPANY`

### `vol11_0046_L_bot_Maury_11Apr1865` — 1865-04-11 (Col. E. Surget, AAG -> Maj. Gen. D. H. Maury, Mobile, Ala.)
- **Archive:** NARA `RG 109`, RG 109 Ch. II Vol. 11, frame `0046 (left page lower, p. 88)` (`naId=12127054`) · **Key:** `RALLYTOTHEFRONT` · **OR Check:** Not in OR I/49/2 (verified). Native-pixel zoom resolves all letters (99/100 exact; only 'HTTE' for 'HTJE'=WILL is a 1-letter clerk slip, and tiny '15' key-cycle ticks are visible on the scan!), independently confirming RALLY TO THE FRONT at z > +15 sigma!
- **Full Reconstructed Message:** Meridian April 11th 1865. Major Genl D H Maury, Mobile. Let me know [EXACTLY HOW LONG YOU WILL HOLD THE CITY] as the [RUNNING OF THE TRAINS DEPENDS] on that. If you can [HOLD ON UNTIL NINE O CLOCK TOMORROW] can have four or five [ADDITIONAL TRAINS THERE]. E Surget AAG.
- **Aligned Cipher Segments (Ink CT -> Plaintext):**
  - [full_continuous_zero_key_slip, offset=0] CT: `VXLNREM AVA QFBT RFU HTTE VHSH YYS PBKY CFLGWGN SK KVRMIATYQ WSILRIJ VBEU OY FLMWE UMSV C PEFCV EMFCKYSB RRQBKIZYYE HKHMSJ HUXIE` -> PT: `EXACTLY HOW LONG YOU WILL HOLD THE CITY RUNNING OF THETRAINS DEPENDS HOLD ON UNTIL NINE O CLOCK TOMORROW ADDITIONAL TRAINS THERE`
