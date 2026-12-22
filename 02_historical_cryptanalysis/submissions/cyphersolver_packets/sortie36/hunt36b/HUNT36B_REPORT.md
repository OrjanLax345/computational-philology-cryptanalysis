# Cat #11849 — Socialist Revolutionary Party Cyrillic Substitution Slips (December 1907)

**Verdict:** `PARTIAL_BREAK`  
**Shelfmark:** International Institute of Social History (IISG), Amsterdam, `ARCH01038`, inv. `743`, images `92–97`, `99–110`, and `130–139` (`28` target images; `https://hdl.handle.net/10622/ARCH01038.743`)  
**License:** MIT License (see `LICENSE`)  
**Image policy:** No archive scan images or crops are redistributed in this packet.

## 1. Summary

All 28 target images of Catalogue No. 11849 have been inspected directly from the IISG IIIF scans, together with 14 adjacent canvases from the 187-canvas folder manifest (`2–5, 91, 98, 111, 117–118, 128–129, 140–142`) to verify whether an explicit key exists elsewhere in inv. 743. No matching key exists in the folder: the adjacent keys are two-digit homophonic tables, fractionated numeric ciphers (`91`, `111`), a blank envelope (`img098`), and a clear-text telegram (`img129`).

The primary alphabetic cipher is **fully broken**: it is a **14-pair symmetric Cyrillic involution** (28 letters, strictly self-inverse, `f(f(x)) = x`) combined with orthographic signs (`ß = ъ`, `' = й`, `, = ь`, clear pre-1918 `і`) and two padding/null glyphs (`γ` and `ʒ`). It recovers complete names, party paroles, **a Helsinki journal editor's contact slip** (*Framtid*, *Skatudden / Kronbergsgatan 5*, Tiderman), street addresses, military unit rosters, and **six named Imperial Russian Baltic Fleet warships** (`Гайдамак`, `Уссуріецъ`, `Финнъ`, `Внимательный`, `Всадникъ`, `Аврора`) on `img095`, dated `10/VIII`.

A **secondary numeric and Greek-symbol layer** remains **open** — hence the honest verdict `PARTIAL_BREAK`. Arabic digits `0–9` are evidently enciphered (e.g., company `0 "` appears on both `img132` and `img135`, and platoon `90 в.` on `img100`), and **39 short tokens** across 6 slips combine digits with 6 single/double-barred or plain symbols (`ω, x, ξ, r, v, λ`).

## 2. Prior-Work Check (Gate 1)

Live checks against `dbourdeau/cyphersolver`:
- Issues matching `ARCH01038`: **0**
- Issues matching `11849`: **0**
- Code hits matching `ARCH01038`: **11** — catalogue stub pages (`docs/solve/11846.html`–`11853.html`) and intake vetting records (`research/hunt_2026-12-21/movements/README.md`, `held.json`, `ready.json`). **Prior-test credit:** `docs/solve/11849.html` explicitly records an initial two-name test (`Активистъ` and `Карл(у) Риттеру`). Zero prior full transcriptions, PRs, or `targets/` folders exist.

## 3. Recovered Primary Key (14-Pair Symmetric Involution)

Every example below is generated directly by `decode_strict()` (matching `replay_sr1907.py` byte-for-byte; orthographic normalizations such as `γ→NULL`, `і→и`, or cursive `п/н` slips are separated in `sr1907_slips.tsv` under `gloss_reading`):

| Pair | Strict Cipher → Output | Reverse Strict Cipher → Output |
|---|---|---|
| `а ↔ я` | `Ясдыбыкдß` → `Активистъ` | `немся` → `полка` |
| `б ↔ в` | `Нябмебß` → `Павловъ` | `вюродел` → `буфетом` |
| `г ↔ х` | `гмовоносяфп` → `хлебепекарн` | `Хедебчобß` → `Готовцевъ` |
| `д ↔ т` | `Ятфокк` → `Адресс` | `Ясдыбыкдß` → `Активистъ` |
| `е ↔ о` | `селяптя` → `команда` | `Ноцофып` → `Печерин` |
| `ж ↔ з` | `зыбß` → `живъ` | `жяфюцобксы'` → `заручевский` |
| `и ↔ ы` | `Ыбяпγ` → `Иванγ` | `Ясдыбыкдß` → `Активистъ` |
| `к ↔ с` | `сбяфдыфя` → `квартира` | `Сфо'коф` → `Крейсер` |
| `л ↔ м` | `Лыгяым` → `Михаил` | `Лыгяым` → `Михаил` |
| `н ↔ п` | `Няфды'пі'` → `Партийній` | `немся` → `полка` |
| `р ↔ ф` | `Рфемеб` → `Фролов` | `Феккγыаß` → `Россγияъ` |
| `у ↔ ю` | `юмыγя` → `улиγа` | `Нюмолодпаы` → `Пулеметняи` |
| `ц ↔ ч` | `цодʒбофх` → `четʒверг` | `Хедебчобß` → `Готовцевъ` |
| `ш ↔ щ` | `Сфепщγдятдо` → `Кроншγтадте` | `Дофошопсобß` → `Терещенкевъ` |

**Orthographic signs:**
- `ß` → `ъ` (hard sign, tall final cursive stroke; e.g. `Ясдыбыкдß` → `Активистъ`, `Нябмебß` → `Павловъ`).
- `'` → `й` (apostrophe/tick; e.g. `Сфо'коф` → `Крейсер`, `Няфды'пі'` → `Партийній`).
- `,` → `ь` (probable soft sign; `Дюфям,ксы` → `Турал,ски`, `Япдын,об`, `Вγюд,апебß`).
- `і` (pre-1918 decimal i) → left clear (`Няфды'пі'`, `федіß`, `Пебі'`).

## 4. Analysis of `γ`, `ʒ`, and Scribal Quirks

1. **`γ` (descending cursive loop):** Functions primarily as a **null/padding glyph** across 40+ unmistakable words where dropping `γ` yields exact Russian plaintext: `Ав[γ]рора`, `Всад[γ]ник`, `Кронш[γ]тадте`, `Пехот[γ]аъ`, `Па[γ]ртіяъ`, `Ми[γ]хайловская`, `Росс[γ]іяъ`, `ср[γ]еда`, `ещ[γ]е`, `ег[γ]о`, `от[γ]ец`, `Терещ[γ]анковъ`, `Марченко[γ]`, `Пиван[γ]овъ`, `Гри[γ]горівъ`, `А[γ]мановъ`, `А[γ]дмиралов`, `Ви[γ]шняковъ`, `Д[γ]анченко`, `М[γ]ищенко`, `Ф[γ]инъ`, `К[γ]варт.`, `Д[γ]езертир[γ]ъ`, `от[γ]` (3× on `img095`), `Иван[γ]`, `Рига[γ]`, `Казан[γ]`, `Ба[γ]каровъ`.  
   **Important honest exception:** In ~9 slots the exact same descending loop appears where a real letter is expected: `юмыγя`/`юмыγяß` (`улица`), `Юккюфыоγ` (`Уссуріец`), `едγоγ` (`отец`), `кбеыγ` (`своих`), `ыγ` (`их`), `7 немсγ` (`7 полку`), `Фыддофγ` (`Риттеру`), `Сяγдксы` (`Каутски`), `поγды` (`почты`).
2. **`ʒ` (curved hard-sign-like stroke):** Functions both as word-final `ъ` (`епʒ` `онъ`, `едʒ` `отъ`, `бʒ` `въ`, `Себямцюсʒ` `Ковалчукъ`, `Мякдбопусʒ` `Лаственюк[ъ]`) and as a mid-word null (`цодʒбофх` `чет[ʒ]верг`, `Кдаʒсыʒп` `Ста[ʒ]ки[ʒ]н`, `Сяпʒищеб` `Кап[ʒ]ищев`, `Хяфпʒющыγ` `Гарп[ʒ]юши[γ]`, `Вюмʒхясебß` `Бул[ʒ]гаковъ`).
3. **`ц` vs `ч` on `img105` vs `img134`:** `img105` leaves plain `ц` unenciphered in `Хедебцобß` (`Готовцевъ`), whereas `img134` properly applies the involution with `ч` in `Хедебчобß` (`Готовцевъ`).

## 5. Highlighted Decoded Slips

- **`img092` (Dec. 1907, Helsinki):** *«Активистъ. 1. Скатудон [Skatudden] - Кронбергская [Kronbergsgatan] улицаъ, 5 r̲̄ x, редактор газ. "Фрамтидъ" [Framtid] Тидерман.»*
- **`img095` (10/VIII, Baltic Fleet):** Six named warships paired with contact surnames and a parole — *Гайдамак* (`Фролов`), *Уссуріец* (`Епифановъ`), *Финн* (`Неизвѣстный`), *Внимательный*, *Всадник* (`Миненков`), *Крейсер*, *Аврора* (`Шиперскій`).
- **`img096` (Kronstadt / naval list):** Includes `[П]редставитель` + 2 Greek tokens (`7 r̲̄ x̲̄, 71 v̲̄ x̲̄ ω`) and 3 right-side surnames under `складка:` (`Булгаковъ`, `Серг[ей] Гу...`, `Пивановъ`).
- **`img104`:** *«Книж. маг. за парик. по Шоссеной ул., ... пон., сред., пятн. ... книг Чернышевск»*.
- **`img105`:** *«Михайловскаго, Лаврова. О. Подождите немножко. ... 9 п. подпор. Барчевъ / Готовцевъ / врач - Крашеннин»*.
- **`img106` (Party parole):** *«Партійный парол: И. Михаил Александрович / О. Бакунин; И. Иван Сергеевич / О. Аксаков»*.
- **`img107` (Complete Q&A dialogue):** *«Новый: и. Печерин / о. Раз[с]ве онъ еще живъ? / и. Ба[γ]каровъ / о. Как поживает его отец.»*.
- **`img110` (crisper rescan of `img108`):** *«Партіяъ ... Михайловская 95 ω ξ / ? "Дофф..." / 93 ω (четверг) / 57 r̲̄ (среда) / 7 ω v (четверг)»*.
- **`img131`–`img135` (Army unit rosters):** `Пулеметная команда`, `Муз. команда`, aliases (`кличка`), `Подпор. Готовцевъ`, `Подпоручик Беркис заведующий буфетом и хлебопекарн.`, `каптенармус Павловъ [из псков. губ]`.
- **`img136`–`img137`:** Address slips (`Казан. Московская улица дом Апанаева квартира 92`; clear-text `В Выборг / Почта (до востреб) / на` + ciphered `Карл Риттер[у]`).

## 6. Open Secondary Layer: Enciphered Digits `0–9` & Greek Symbols

Six slips (`img092, img096, img108/110, img109, img138, img139`) contain **39 numeric tokens** mixing Arabic digits (`0–9`) with **6 auxiliary symbols** (**79** total symbol occurrences, **`0`** adjacent repeats of the same base symbol):

- **Auxiliary symbol frequencies (exact diacritic breakdown from scans — `r̲̄, v̲̄, x̲̄, λ̲̄` carry both overbar and underbar):** `ω` (19×; 18× ω, 1× ω̄), `x` (15×; 14× x̲̄, 1× x), `ξ` (15×; 15× ξ), `r` (14×; 14× r̲̄), `v` (13×; 11× v̲̄, 2× v), `λ` (3×; 3× λ̲̄).
- **Arabic digit frequencies (within those 39 tokens):** `9` (14×), `7` (13×), `3` (12×), `4` (8×), `5` (7×), `1` (5×), `0` (3×), `6` (3×), `2` (2×), `8` (2×).
- **Proof that `0–9` are enciphered:** Both `img132` and `img135` list company **`0 "`**, whereas no 0th company exists in the Imperial Russian Army; `img100` lists platoon **`90 в.`**.

Because the 39 tokens are short and lack external 1907 Helsinki / St. Petersburg / Kronstadt directory pairings, neither the `0–9` permutation nor the exact values of `{ω, x, ξ, r, v, λ}` are uniquely determined here. They are left explicitly **OPEN** in `sr1907_greek_tokens.tsv`.

## 7. Image Inventory Note

- `28` target images (`001_img092.jpg`–`028_img139.jpg`), hashed in `sr1907_verified.json`.
- `img097` is the verso of `img096` (3 independent top lines; lower ~80% bleed-through).
- `img099`, `img100`, `img101` are three views/rotations of one two-sided slip.
- `img108` (`810×1362 px`) and `img110` (`833×1379 px`) are two scans of the same physical slip.
- `img102` is mostly clear bibliographic text with one enciphered final line (`mode=clear` vs `mode=cipher`).
- `img138` and `img139` are recto/verso of one dense slip.

## 8. Reproducibility & File Checksums

Run `python replay_sr1907.py` (stdlib only, MIT License) to verify the 14-pair involution symmetry, replay every line in `sr1907_slips.tsv` (leaving `mode=clear` untouched), and verify all 39 Greek tokens and 79 symbol occurrences against `sr1907_verified.json`.

### Deliverable Checksums (Mirrored)

| File | Bytes | SHA-256 |
|---|---:|---|
| `LICENSE` | 1109 | `4f88afc62deda330ff77caeee8efd6dc888820f349e662d5d5101f5b57c4df94` |
| `sr1907_key.tsv` | 4712 | `3b4127c8257d16a51750828806c20ab03fa0322ca0eeb3dec0e3f275725a7f8b` |
| `sr1907_slips.tsv` | 35380 | `4e1886e2aa8b2f289bab601ebc7893fa3a8412367ee873af386c8296587d5216` |
| `sr1907_greek_tokens.tsv` | 2296 | `4e91bc7802f5ace6fcf6fed48db7044ad1416d2cc331184e24d1df0767d97e48` |
| `replay_sr1907.py` | 5954 | `8a4d4d4c89d24486855c9bec81bcb37e6c7271c4f54c3196e5eccfde194f17f6` |
| `sr1907_verified.json` | 13791 | `fe2658497de7d297c7a70839f63baafd8ea87bd0c4d1fd050952c78e98761824` |

### Primary Source Scan Checksums (Local Verification Only, Not Mirrored)

| Source Path (under `_ia/`) | Bytes | SHA-256 |
|---|---:|---|
| `iiif_manifest.json` | 281146 | `ec99724d621eaeadd92ee90578130a91fedf078dc0d8b4ec1ada400aa6c1acdc` |
| `pages/001_img092.jpg` | 164542 | `f3489fc6815a073fb48418947c4040547008dba9e19f91f9b497a5457c1a846b` |
| `pages/002_img093.jpg` | 161470 | `c3f0e37ae3c31b0c1fe34c57fbfd7d43310a803f12f0bb8b125e202838352148` |
| `pages/003_img094.jpg` | 140623 | `1e568d49233600d5736c05c585851fbf5c8b9ee7e3fdf6f658bc3b2f860ac394` |
| `pages/004_img095.jpg` | 153108 | `d9efe8fefe6b083cbae9b0ff05f312abd22437367e746bd5733ae079297f0857` |
| `pages/005_img096.jpg` | 172777 | `b9ef47beb7a89bb4b187bfcfc205484d108d2b29f1890bf02d33763e071caa7a` |
| `pages/006_img097.jpg` | 163704 | `72e9037975b10eee361b2ddb72a2f7e19ff11d310be506d53095887f667f7466` |
| `pages/007_img099.jpg` | 122425 | `5af823a9fdf9c32e7ddee928833e0ac793d091c60a28c9642d9e91f1768fa7b6` |
| `pages/008_img100.jpg` | 123692 | `343276183563a50b4f91caae5da2434e2e90dc2496669737ab9fe2d0e0b16598` |
| `pages/009_img101.jpg` | 120970 | `efa4b690e37bc1b3c928506a95e3f8376cade9a92fbd7ea96f347a97c8ddec93` |
| `pages/010_img102.jpg` | 111533 | `a9d5ba94b34e0261f83b06a262c0cd6968bb9e8c91456d4c44b9cbba6fd1cea1` |
| `pages/011_img103.jpg` | 124018 | `78a764529f3687021b653a1b91267e7caaa1c3a2cdd44f1b24c7df97048a3421` |
| `pages/012_img104.jpg` | 110370 | `d788025c9d94edf4d23a32cfb1410be10e9e25469e989509885d906777b5b586` |
| `pages/013_img105.jpg` | 125767 | `aa685a4876aa258b1b526c807007c70fb3fe5582c3a2e38c2d6504c7dbecd3eb` |
| `pages/014_img106.jpg` | 108540 | `e0c002c56af97538cdfd2a383b372f94da158a5bbaa644c6756c5138f0d3387c` |
| `pages/015_img107.jpg` | 105963 | `95081d487107233cde85222b17d22fab08b866b0ca7bc65968bf2d22b03255ac` |
| `pages/016_img108.jpg` | 121487 | `8d04ff3ab523130b43e79b108c5be4f5e013daf7d126b12296477cd3d2468361` |
| `pages/017_img109.jpg` | 115046 | `a74f76c766ca7d515c46c517114977b76881982f1dfc15e21370d760e1a3955d` |
| `pages/018_img110.jpg` | 126291 | `7c00b9c19802c26287d3bf8e76d1aed4c6f7103054699a8fd4c14c3555cea122` |
| `pages/019_img130.jpg` | 61608 | `198dd07dc57ad1b09e533cf8c2fd1dbd704a0bbd4f88310f22f0df9ecfb2ad2c` |
| `pages/020_img131.jpg` | 89460 | `746464cfe4cc22ebd60ebaaeedce0b6a5946ba7b6edab489e10271e300501c41` |
| `pages/021_img132.jpg` | 61974 | `c5229e30016870d9d41baaf6a840140b2ea35b97a0d2c24315d424ecb9fc143c` |
| `pages/022_img133.jpg` | 77240 | `efdbdaa4f8a623697aa6663377bc496aa9f6b8a4c140d7e6af32baa1654ed883` |
| `pages/023_img134.jpg` | 73238 | `4a817110500981494a6ea8693bde149729677abeaf9a0abca41f35b4a16db917` |
| `pages/024_img135.jpg` | 75732 | `bcc3f1ffa3878fe1d7b599be3260839f073e41e894268c29470314882c7e24d6` |
| `pages/025_img136.jpg` | 65015 | `405c306dfb73d0fd90284232f87daf98725932d019bde4b99af46e6f9ea424cd` |
| `pages/026_img137.jpg` | 63072 | `1fd6be2b5b1e13c62de1713435a2124d9aa89b288fbeb990c57d1a3b16cc35b0` |
| `pages/027_img138.jpg` | 192231 | `6b4fd28f614f3ecf2b1de0781d03fbad34dba54f77954b46464b88ce4ec7cd0b` |
| `pages/028_img139.jpg` | 190505 | `e2daf3996bf7df7b45fa44023d92881a9598d10da0a4efc9ca68910c659995ca` |
| `extra/canvas_002.jpg` | 123331 | `5ddd104022e6659a5004667a5f281062e1c7c9d429cf9a00bd1f581949518224` |
| `extra/canvas_003.jpg` | 111616 | `10b30c52266bbfab3f8a33aadcc126693bc5aae8de3b5102e43fd39d0a7fb4dc` |
| `extra/canvas_004.jpg` | 99169 | `97c87326eefc89e511320632d7bfeb62ff7cb5a702bacf309401873682b6ef5e` |
| `extra/canvas_005.jpg` | 122549 | `61daaadfcc82bf9e5393e26f2587a4e502ea40748695e438b193d0348588f9fb` |
| `extra/canvas_091.jpg` | 312441 | `03268775e3e95f9df70e31158ee3bad539554dd2b614dd07736fe613a9c93e4b` |
| `extra/canvas_098.jpg` | 210324 | `2f4763efe141cce34a49aa8db3da936acb20067718ae965cbdcb3aaa682e18c0` |
| `extra/canvas_111.jpg` | 299360 | `b1561ff17ae9960d43b118e76b3c287011d2ac2dc916d0011f9560aa21a9a2da` |
| `extra/canvas_117.jpg` | 269425 | `f2a0531e99b691386e71fc18abbecdf6783bf0b0a10b47acf58012a4e81bf419` |
| `extra/canvas_118.jpg` | 252608 | `8fd280416de9bc8c24887c178ec8180c1cc171ece4b165800b67c7728ba1d551` |
| `extra/canvas_128.jpg` | 101289 | `132648b762f9e2e8eebb45a78beb18a324994e5bd8e4532466fde6c99d249361` |
| `extra/canvas_129.jpg` | 119362 | `4fe3757dbfd5cbd4c7f011beac63611d916dd15ec53d934603ec5389abf57206` |
| `extra/canvas_140.jpg` | 221850 | `a330349dc6f9fe41ae3eac1a040992356c3c71da5e69d9b78387c6ac07d68214` |
| `extra/canvas_141.jpg` | 106638 | `fe9c1dcf6c7c89f48b9dabee1e68c29f06561356bba6e09f6a02674ce93b4b47` |
| `extra/canvas_142.jpg` | 198883 | `50af32dc4fff6502401781e4a5ea1fa7a125bdc48819daa8ec775160d7ef8bb5` |
