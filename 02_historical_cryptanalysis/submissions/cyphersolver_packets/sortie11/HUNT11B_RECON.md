# Sortie 11 / Hunt 11B — Pure Classical Alphabetic WWI Field-Cipher Sweep

- **Source:** `ww1ciphers.com` (`bootstrap`: `total=6023`, `contemporary=2757`, `modern=2470`, **`none=796`**)
- **Compliance:** Strictly `robots.txt`-compliant (ONLY `/api/bootstrap` used; zero other `/api/` paths; polite HTML fetches, `0` errors). Excluded `x-stations-ura-go-ko-sd-and-others-1914-five-letter-groups` (active in Desk 2 Hunt 11A).
- **Coverage:** `132` primary + `23` extra + `50` nested list pages (`100` unique routes with `329` open tiles) → **`87` live message pages** parsed & statistically profiled (`IC`, `IC-X`, `X%`, vowel%, alphabet size, periodic IC `2..15`, Caesar/shift-0 correlation vs DE/FR/EN/IT/RU/TR).

## Top 5 Highest-Crackability Pure Classical Alphabetic Targets

| Rank | Tier | Target | Open/Total | Sample n | A | IC | X% | Top Signal | Recommended Attack |
|---:|---|---|---:|---:|---:|---:|---:|---|---|
| 1 | `TIER_1_IMMEDIATE` | **SHD 1K686 Stations GH–DH (5 Feb 1915, Chiffre 91/98/112/117)** ([link](https://www.ww1ciphers.com/messages/unidentified/x-stations-gh-dh-1915-five-letter-groups)) | `4/4` | `377` | `22` | `0.0721` | `0.5%` | PURE_TRANSPOSITION_LIKELY (FR r0=0.964) | Single columnar |
| 2 | `TIER_1_IMMEDIATE` | **ALACHI Berlin–Tiflis (3 & 17 Jul 1918, Gen. von Kress)** ([link](https://www.ww1ciphers.com/messages/alachi-transposition/x-berlin-tiflis-and-nikolaev-1918)) | `2/5` | `270` | `22` | `0.0714` | `4.4%` | PURE_TRANSPOSITION_LIKELY (DE r0=0.941) | Inspect the 3 solved ALACHI siblings in the same folder for exact mechanics/key length, then attack childs-19180703-alachi-114 with compiled C/C++ German X-delimited quadgram solver |
| 3 | `TIER_1_CRIBBED_DEPTH` | **SHD 1K686 Western Front Übchi (Jan–Jun 1915, 10 open of 33!)** ([link](https://www.ww1ciphers.com/messages/double-transposition/x-western-front-1914-1915)) | `10/33` | `275` | `24` | `0.0593` | `11.6%` | PURE_TRANSPOSITION_LIKELY (DE r0=0.923) | Crib-assisted exact Übchi key recovery on 9 Jan & 13 Jan 1915, then sweep those keys & variants across the other 8 open Übchi messages |
| 4 | `TIER_2_KNOWN_PLAIN_AND_SOLVED_SIBLINGS` | **Soviet Transposition Moscow–Berlin (26 Apr 1921, Lejava → Kopp, 1/9 open)** ([link](https://www.ww1ciphers.com/messages/soviet-transposition/x-moscow-berlin-radiograms-1921)) | `1/9` | `226` | `23` | `0.0618` | `0.0%` | PURE_TRANSPOSITION_LIKELY (RU_LAT r0=0.873) | Inspect the 8 solved Soviet transposition siblings to lock exact column/block rules, then run transliterated-Russian quadgram solver with strict round-trip + Monte Carlo p < 1e-6 verification. |
| 5 | `TIER_2_HIGH_PRESTIGE_HARD` | **ADFGX Western Front — 13 Mar 1918 (4/4 open, 382 clean letters — Childs' first intercepts!)** ([link](https://www.ww1ciphers.com/messages/adfgx/x-western-front/key-1918-03-13)) | `4/4` | `382` | `5` | `0.2017` | `19.9%` | ADFGX_OR_ADFGVX | Compiled C/C++ ADFGX joint-depth solver |

## Detailed Findings — Top 5

### #1 — SHD 1K686 Stations GH–DH (5 Feb 1915, Chiffre 91/98/112/117)
- **Route:** `messages/unidentified/x-stations-gh-dh-1915-five-letter-groups` (4/4 `Not deciphered`)
- **Class:** Pure French transposition (unidentified — likely single or double columnar transposition)
- **Why ranked #1:** 4/4 clean Not deciphered sibling messages copied together on ONE night (377 letters total, 95 & 100 letters completely ungarbled); French unshifted r0 = +0.9637 (Q occurs 5/377 = 1.33% vs DE 0.02%, FR 1.36%), IC = 0.0721, IC-X = 0.0728, X = 0.53% (no X-as-space!), Vow = 41.64%. Classic textbook target for a French quadgram columnar/double-transposition solver.
- **Attack plan:** Single columnar (w=4..25), route/grille, Myszkowski, and same-key/two-key double transposition with French quadgram LM (jointly across Chiffre 91, 98, 112, 117).
- **Sample messages:**
  - `shd-1k686-134-19150205-dh-v-gh-chiffre112-unidentified` (`n=111`, `A=22`, `IC=0.0737`, `X=1.8%`): `LTSMN TUDLT FURTY INNFD NEISNI PRENT ENGAL NNAMO ADONE QARHM IXOTI ETUNA ZENIG NEITD SRAVI…`
  - `shd-1k686-134-19150205-dh-v-gh-chiffre117-unidentified` (`n=71`, `A=15`, `IC=0.0793`, `X=0.0%`): `QYENM MONTE MORNT ATTNI NRSAN EDLTI NUESTI ????? ????? SLUAA SLAIC RERAE DDUNT EDERE UCEDE…`
  - `shd-1k686-134-19150205-dh-v-gh-chiffre91-unidentified` (`n=100`, `A=20`, `IC=0.0642`, `X=0.0%`): `UUEGN LSNNT OHTUT IZHOU RSSRI RINOS AIARQ CRDPE NDPER SETNO AMDOT NAFEU NEOVI NORDU EUEPI …`

### #2 — ALACHI Berlin–Tiflis (3 & 17 Jul 1918, Gen. von Kress)
- **Route:** `messages/alachi-transposition/x-berlin-tiflis-and-nikolaev-1918` (2/5 `Not deciphered`)
- **Class:** Pure German ALACHI transposition (known cipher family, 3 solved siblings!)
- **Why ranked #2:** 2/5 Not deciphered (270 letters total; childs-19180703-alachi-114 is 114 clean ungarbled letters); German unshifted r0 = +0.9407, IC = 0.0714, IC-X = 0.0763, X = 4.44%, Vow = 34.81%. 3 already-solved ALACHI sibling messages (2 contemporary, 1 modern) expose exact mechanics; second message (nara-rg242-t1022-r580-0669-alachi, 156 letters) noted 'wrongly enciphered' by Berlin.
- **Attack plan:** Inspect the 3 solved ALACHI siblings in the same folder for exact mechanics/key length, then attack childs-19180703-alachi-114 with compiled C/C++ German X-delimited quadgram solver (plus garble/error-tolerant attack on frame 0669).
- **Sample messages:**
  - `childs-19180703-alachi-114` (`n=114`, `A=21`, `IC=0.0728`, `X=4.4%`): `CREEA NUEIE ETRRA HESRH CARKU BTUXC CSAWA EEXLR HRELH REACX CRSEN XTTES KEGHV CORAD SXNIK …`
  - `nara-rg242-t1022-r580-0669-alachi` (`n=156`, `A=20`, `IC=0.0713`, `X=4.5%`): `e[?]ins rnens fedlr alne[?] [?????] hsuae k[??]xf irerd gh[?]ee andat gsexn vsski tl[?]et …`

### #3 — SHD 1K686 Western Front Übchi (Jan–Jun 1915, 10 open of 33!)
- **Route:** `messages/double-transposition/x-western-front-1914-1915` (10/33 `Not deciphered`)
- **Class:** German Übchi double transposition (known cipher family, 23 solved siblings + French cribs!)
- **Why ranked #3:** 10/33 Not deciphered real Übchi intercepts alongside 23 solved siblings! Two Jan 1915 messages carry verbatim contemporary French translations/cribs ('Wilhelm Busse bei Helenow beerdigt' on 9 Jan 1915; 'an alle Stationen : Ausgabe für Bekleidungs..... und Schlaf....' on 13 Jan 1915). Pooled 5-msg sample (275 letters): DE r0 = +0.9226, IC = 0.0593, X = 11.64% (X-as-space!). Recovering Jan 9–14, 1915 keys directly supports desk2-crypt's Dec 1914 SHD 1K686 Hunt 11A!
- **Attack plan:** Crib-assisted exact Übchi key recovery on 9 Jan & 13 Jan 1915, then sweep those keys & variants across the other 8 open Übchi messages (esp. 14 Jan 1915 GH v SA 130 letters) + feed exact mechanics back to Hunt 11A.
- **Sample messages:**
  - `shd-1k686-134-19150109-nz-v-cf-1855-double-transposition` (`n=34`, `A=17`, `IC=0.0588`, `X=14.7%`): `HGVSL TTEUD FARAK XEIXE ERG?? ??OWR ?XRIR IXXD…`
  - `shd-1k686-134-19150113-ko-v-ura-1800-double-transposition` (`n=40`, `A=15`, `IC=0.0705`, `X=7.5%`): `CHIXEB WHISE NLNTN CZMZE TNTTE AEINX TZMEU HSXT…`
  - `shd-1k686-134-19150114-gh-v-sa-1900-double-transposition` (`n=130`, `A=23`, `IC=0.0562`, `X=13.1%`): `MTAZS LUIOL UXINB KXCXN NRLTU VEXXA NTTOK KSRMB UFOBZ ZADXO EXEEO HIALG WAESZ XEXWI IR PUX…`

### #4 — Soviet Transposition Moscow–Berlin (26 Apr 1921, Lejava → Kopp, 1/9 open)
- **Route:** `messages/soviet-transposition/x-moscow-berlin-radiograms-1921` (1/9 `Not deciphered`)
- **Class:** Pure Russian-transliterated transposition (8 solved siblings in same folder!)
- **Why ranked #4:** 1/9 Not deciphered (226 clean ungarbled letters, X = 0.0%, Vow = 40.27%, IC = 0.0618, transliterated Russian r0 = +0.873). 8 already-solved sibling messages in the exact same cluster expose exact Soviet transposition scheme; ww1ciphers notes a tentative unconfirmed Russian alignment by tttzqw ('not confirmed by an independent...'), leaving a clean verifiable break opportunity.
- **Attack plan:** Inspect the 8 solved Soviet transposition siblings to lock exact column/block rules, then run transliterated-Russian quadgram solver with strict round-trip + Monte Carlo p < 1e-6 verification.
- **Sample messages:**
  - `nara-rg59-m316-r42-0250-unidentified` (`n=226`, `A=23`, `IC=0.0618`, `X=0.0%`): `ICACD SONKE HWNIT OEOUO NHCAK ATLTZ ITAOZ CZOTR NTTZT OOHZV RKUOO LLANV IVIAZ USNAL FZPIA …`

### #5 — ADFGX Western Front — 13 Mar 1918 (4/4 open, 382 clean letters — Childs' first intercepts!)
- **Route:** `messages/adfgx/x-western-front/key-1918-03-13` (4/4 `Not deciphered`)
- **Class:** German ADFGX (fractionated Polybius square + columnar transposition, A=5, IC=0.2017)
- **Why ranked #5:** 4/4 genuinely Not deciphered, clean, ungarbled ADFGX intercepts on ONE single key day (13 Mar 1918: 184, 66, 50, 82 letters = 382 letters in depth, A=5 = ADFGX, X=19.9%). High historical prestige (among the very first ADFGX messages ever intercepted, cited by J. Rives Childs). Harder than pure transposition (#1–#4) because it requires recovering both columnar key and 5×5 Polybius square — an ideal compiled C/C++ follow-up target once #1–#3 are dispatched.
- **Attack plan:** Compiled C/C++ ADFGX joint-depth solver (columnar width search + IC/bipartite pairing + Polybius hill-climbing with German quadgrams across all 4 messages of 13 Mar 1918; also note key-1918-03-29/04-01/04-05 have solved keys but corrupt/truncated copies).
- **Sample messages:**
  - `childs-19180313-c7-ui-1220-adfgx` (`n=184`, `A=5`, `IC=0.2027`, `X=24.5%`): `FGGXD DXDGX DXGDD GDDXX XFXAF AAFAX XXGAX XDXGA GFXFG XAFXX FAFXX GDFXD XAFFX GAAFA XGGAX …`
  - `childs-19180313-hm-pi-2005-adfgx` (`n=66`, `A=5`, `IC=0.2112`, `X=21.2%`): `AGAAG XXGDG XDAXA GDFAX AAGAG GXFAF XAXAA XDGXA ADGAG DFXGG DAGFX GDXAF XGFGG F…`
  - `childs-19180313-ir-do-1949-adfgx` (`n=50`, `A=5`, `IC=0.2261`, `X=10.0%`): `AGDAG GFDAG XAGAG DFGAG XDDGA FGADA FAGFA FXAGX DAGAX AGGFG…`

## Secondary Interesting Clusters (#6–#10)

- **`messages/non-german-unidentified/x-london-wireless-messages-taken-at-new-york-january-1916`** (`3/3` open): INTRIGUING_CRIBBED_CODE_OR_TRANSPOSITION: 3/3 open, Pretzell/London wireless, DE r0=0.903, IC=0.0985, A=16–18 (missing CJKMQVWXYZ!), spaced pseudo-words + English summaries ('nothing to report', Aden/Russia). Verify whether word/syllable distortion or fixed code.
- **`messages/abc/x-western-front-1914-1915/year-1915`** (`2/47` open): TINY_KNOWN_KEY: 2/47 open (38 & 43 letters); French worksheet on 4 Mar 1915 msg literally gives the key (3 8 2 4 9 14 13 7 10 6 15 1 16 17 11 5 18 12)!
- **`messages/adfgvx/x-eastern-front/key-not-established`** (`5/5` open): HARD_ADFGVX: 5/5 open (679 letters, A=6, IC=0.1668) + 1/19 on key-1918-10-04; several messages have missing/jammed stretches ('-----').
- **`messages/unidentified/x-s-m-s-regensburg-westfalen-and-neum-nster-1915-five-letter-groups`** (`3/3` open): EXTENDED_ALPHABET_NAVAL_SUBSTITUTION: 3/3 open; uses >26-symbol German naval alphabet (ä/ö/ü/ß/ch/α/β/δ/ε/λ) on Funkspruch forms! Requires non-ASCII-preserving transcription.
- **`messages/german-ship-intercepts/x-russian-wireless-messages-recorded-by-the-airship-lz-88-1916`** (`3/3` open): SYLLABIC_OR_TRANSLITERATED_RUSSIAN: 3/3 open (390 letters, IC=0.0581, Vow=45.64%, repeats DUZE/HIBU/EIPÄ).

## Filtered Out / Codebooks / Low-IC / Extended-Alphabet / Short

- **`messages/unidentified/x-chapultepec-mexico-city-1918-five-letter-groups/month-1918-07`**: 65/65 open across 4 months (07–10/1918), sampled 8 msgs: IC=0.0216–0.0441, very short 17–35 letters each -> likely superenciphered/codebook 5-letter groups.
- **`messages/unidentified/x-stations-lf-pr-and-hl-1915-five-letter-groups`**: 5/5 open (763 letters), IC=0.0421, Vow=23.7%, r0=0.44 -> polyalphabetic/superenciphered/codebook.
- **`messages/unidentified/x-stations-hr-hu-and-tl-1915-five-letter-groups`**: 3/3 open (122 letters), short mixed IC=0.041–0.065.
- **`messages/unidentified/x-stations-zx-zy-1915-five-letter-groups`**: 2/2 open (200 letters), pronounceable 5-letter codebook signature.
- **`messages/unidentified/x-stations-dl-and-kav-tq-1914-three-letter-groups`**: 4/4 open (226 letters), 3-letter trigraphic codebook signature.
- **`messages/unidentified/x-station-without-call-signs-1915-five-letter-groups`**: 1/1 open (144 letters), IC=0.0512.
- **`messages/unidentified/x-stations-gd-fu-and-od-1915-five-letter-groups`**: 1/1 open (84 letters), pronounceable 5-letter codebook.
- **`messages/unidentified/x-stations-96-i9-1915-five-letter-groups`**: 1/1 open (49 letters), IC=0.0434.
- **`messages/unidentified/x-high-seas-fleet-berlin-1916-four-letter-groups`**: 1/1 open (75 letters), extended Greek/umlaut naval alphabet (α/γ/ä/ö).
- **`messages/unidentified/x-b-d-a-north-sea-1916-three-letter-groups`**: 1/1 open (87 letters), extended Greek/umlaut naval alphabet (λ/ä/ö/ü/ß).
- **`messages/unidentified/x-michahelles-stockholm-mixed-figure-and-letter-groups`**: 1/1 open (191 letters), A=10 / mixed figure+letter.
- **`messages/unidentified/x-bartling-copenhagen-admiralstab-1916-code-syllables`**: 1/1 open (10 letters), 2-letter code syllables.
- **`messages/non-german-unidentified/x-persian-telegrams-moscow-1922`**: 2/2 open (686 letters), IC=0.0440, Vow=22.7%, codebook/complex.
- **`messages/non-german-unidentified/x-persian-legation-berlin-petrograd-1918`**: 5/5 open (654 letters sampled), IC=0.0429, codebook/complex.
- **`messages/non-german-unidentified/x-us-navy-ships-in-mexican-atlantic-waters-1916`**: 1/1 open (216 letters), 8-letter groups, IC=0.0391.
- **`messages/non-german-unidentified/x-us-navy-honduras-1918`**: 1/1 open (54 letters), 4-letter groups, IC=0.0447.
- **`messages/non-german-unidentified/x-japanese-naval-attach-london-1915`**: 2/2 open (132+34 letters), msg #1 IC=0.0621 Vow=15.9% (encrypted), msg #2 plain European code words (BEKRONEN/TRAJAR/ERATAIS/TRAFIK/OMINOSE).
- **`messages/german-ship-intercepts/x-enemy-wireless-traffic-observed-by-s-m-s-frankfurt-march-1918`**: 6/6 open (207 letters sampled), Marconi 4-letter commercial/naval codebook, IC=0.0508.
- **`messages/german-ship-intercepts/x-british-cruiser-telegrams-copied-by-the-neckar-1915`**: 6/6 open (4-letter/5-figure), sample 66 letters IC=0.0373.
- **`messages/german-ship-intercepts/x-british-admiralty-wireless-message-intercepted-at-geestem-nde-1915`**: 1/1 open (130 letters, 6-letter), IC=0.0413.
- **`messages/german-ship-intercepts/x-russian-wireless-signals-intercepted-by-s-m-s-strassburg-march-1915`**: 1/1 open (198 letters), transliterated Russian code words.
- **`messages/unidentified/x-east-africa-1914-1915-ten-letter-groups`**: 13/13 open, pronounceable 10-letter commercial codebook (halizoraca etc.).
- **`messages/unidentified/x-new-york-manila-1916-ten-letter-groups`**: 2/2 open, commercial 10-letter codebook control (IC=0.0776).
- **`messages/unidentified/x-antwerp-rotterdam-1915`**: 1/1 open, German cleartext with code names + numbers.

## Verification & Hard-Constraint Compliance
- Zero references or reads of the forbidden draft directory.
- Zero outbound GitHub or Gmail writes.
- Zero `/api/` requests other than allowed `/api/bootstrap`.
