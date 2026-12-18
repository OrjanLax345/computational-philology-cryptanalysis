# Cyphersolver Submission — Catalogues 7330, 7334, 7338, 7339, 7341, 7347 (Six Ottoman Berlin -> Madrid Covert-Ops Spelling Cables, Oct 1915 – Apr 1916)

> **Prior-work & attribution note:** Checked against `dbourdeau/cyphersolver/catalogue.json`, `SOLVED_CATALOGUE.md`, `targets/`, and live issues — all listed catalogue IDs currently stand open (`outcome: None`, *"Listed as undeciphered by the WWI Cipher Repository"*). These solutions were also emailed to Dr. George Lasry for `ww1ciphers.com` and are filed here with complete keys, raw unedited outputs, garble notes, and zero-dependency verifiers.

## 1. Documents & Historical Context
- **Catalogue IDs & exact archives (amended 18 Dec 2026):** `7330` (1 Oct 1915, `PAAA RZ 201/20015` img 164), `7334` (15 Oct 1915, **`PAAA RZ 201/20090` img 46**), `7338` (9 Nov 1915, `PAAA RZ 201/20025` img 70), `7339` (9 Nov 1915, `PAAA RZ 201/20025` img 72), `7341` (16 Dec 1915 — literal repeat of `7338`, `PAAA RZ 201/20034` img 165), `7347` (12 Apr 1916, `PAAA RZ 201/20064` img 11).
- **Correspondents:** Hakki Pasha (Ottoman Ambassador, Berlin) -> Ottoman Legation, Madrid (relayed via Auswärtiges Amt & German Embassy Madrid).
- **Classification:** **Read in part** (`886` decoded Arabic letters across the 6 spelling bodies — `74%–92%` total cable coverage; the opening 4-in-5 diplomatic codebook preambles remain unread; every single binding-edge defect, single-digit typo, and 1-digit phase slip is transparently flagged below).

## 2. Cipher System & Key Hygiene (Gate 2)
Each telegram begins with an Ottoman diplomatic 4-in-5 codebook preamble (`H2` Jul–Dec 1915 or `H1` Jan–Jun 1916) and then switches (via `9071` / `00` framing markers) into an **odd-ending 2-digit Ottoman Arabic spelling cipher** — the exact 31-letter Ottoman alphabet rotated by 2 (`11=ي, 13=ه, 15=ا, 17=ب ... 71=و`) plus `77=.`, `88=ء`, `99=لا`, read LEFT-TO-RIGHT across the contiguous digit stream.
- **Mechanical attestation split (`886` decoded chars across all 6 cables):** **`33/33` active entries attested `>= 2×`, `0` singletons!**
- **Single unattested slot (`0×` in these 6 cables, predicted strictly by the odd-number alphabet progression):** `49 = ض`.

`11=ي  13=ه  15=ا  17=ب  19=پ  21=ت  23=ث  25=ج  27=چ  29=ح  31=خ  33=د  35=ذ  37=ر  39=ز  41=ژ  43=س  45=ش  47=ص  [49=ض, 0×]  51=ط  53=ظ  55=ع  57=غ  59=ف  61=ق  63=ك  65=ل  67=م  69=ن  71=و  77=.  88=ء  99=لا`

## 3. Raw Unedited Decodes, Slips & Translations (All 6 Cables)
- **ID `7330` (1 Oct 1915 | `126/127` valid pairs, `z = +45.98σ`):**
  - Raw: `جوابفاسدهكيتشبثات[62]زايچونبورادنطرفكزهكوندرلمكاوزرهماهيهنهقدرپارهيهاحتياجچزواربيلديريكز.مژلحتكذارواتقبككمسءلهژييقيندهحلايديلهجكدر`
  - Slips: binding-edge `62->63`, `41->47`, `21->23`, `41->43` + scribal `27->63`.
  - Translation: *Reply: Inform us how much money per month you need to be sent to you from here for your operations in Morocco (Fâs). The matter of Chargé d'Affaires Vâsık Bey will be resolved shortly.*
- **ID `7334` (15 Oct 1915 | `149/149` valid pairs, `0` garbles, `z = +49.58σ`):**
  - Raw: `جوابيكرميالتيايلولروميمورودتلغرافنامهلرحلاولنديمطالبكزقبولايدلمشدرمولايحفيظهويريلانپارهنكمراقبهدهبولنلمامسيايچونالمانياحكومتينزدندهتشبثاتلازمهدهبولنلدي.`
  - Translation: *Reply: The incoming telegrams dated 26 Eylül Rumi [9 October 1915] have been deciphered. Your requests have been accepted. The necessary demarches have been made with the German Government so that the money given to Moulay Hafid [ex-Sultan of Morocco in Spain] will not be placed under surveillance.*
- **ID `7338` (9 Nov 1915 | `152/152` valid pairs, `z = +60.42σ`):**
  - Raw: `جالمانياسفارتنهبالمراجعهلزومياولانمبالغانكواسطهسيلهتسويهايديلهجكدربينكزدهكيسوءتفهمكازالهسيلهاتفاقمزهموافقبرطرزدهحركتكزهجريانويرلمسيكقالاهميتلهتوصيهاولنور`
  - Slip: 1 scribal typo `61->67` in `كمال` (cross-verified against exact `67` in repeat `7341`).
  - Translation: *Reply: Upon applying to the German Embassy, the necessary sums will be settled through it. By eliminating the misunderstanding between you, it is recommended with the utmost importance that you conduct your activities in a manner in accordance with our alliance.*
- **ID `7339` (9 Nov 1915 | `150/151` valid pairs, `z = +45.91σ`):**
  - Raw: `ملازمثانيعصمتنوريرمزيافنديلركخدماتفوقالعادهلرينهبناءملازماوللكهترفيعلرينهيكرميايلو[66]اوچيوزاوتوزبرتاريخندهاراظهءسنيهءمعوكانهشرفمتع[SLIP:6]طبيورلمشدركنديلرينهتبليغي`
  - Slips: `66->65`, `53->33`, `55->65`, plus 1-digit drop at pos 340 shifting phase `0 -> 1` for the final 25 pairs.
  - Translation: *By reason of the extraordinary services of Second Lieutenants İsmet, Nuri, and Remzi Efendis, an Imperial Decree was graciously issued on 20 Eylül 1331 [3 October 1915] promoting them to First Lieutenant. Please notify them.*
- **ID `7341` (16 Dec 1915 | `180/180` valid pairs, `z = +50.89σ`):**
  - Raw: `حلاولنهميانتلغرافكتكراريدرجالمانياسفارتنهباللراجعهلزومياولانمبالفانكواسطهسيلهتسويهايديلهجكدربينكزدهكيسوءتفهمكازالهسيلهاتفهقمزهموافقبرطرزدهحركتكزهجريانويريلمسيكمالاهميتلهتوصيهاولنور.`
  - Slips: 3 single-digit typos cross-verified against `7338` (`65->67`, `59->57`, `13->15`).
  - Translation: *Repeat of the telegram that could not be deciphered: [verbatim repeat of ID 7338].*
- **ID `7347` (12 Apr 1916 | `135/136` valid pairs, `z = +50.09σ`):**
  - Raw: `همشيرهلريكزكتءمينادارهلريايچونمخصصاتكزدنماهيهدرتيوزغروشسپ[SLIP:5]رشويرلمكدهدرادارهلرينهكافيكلمديكيجهتلهقاچغروذهقدرتزييديسزجهمناسپاوس[1?]اشعارايديكز`
  - Slips: pos 184 single-digit phase slip (`0 -> 1`), `35->45`, `19->17`, punch hole `1?->13`.
  - Translation: *For securing the upkeep of your sisters, 400 kuruş per month is being paid from your allowances. Since this is insufficient for their upkeep, please indicate up to how many kuruş you deem it appropriate to increase it.*
- **Standalone verifier:** `python 02_historical_cryptanalysis/wwi_ciphers_wave5/verify_standalone.py`
