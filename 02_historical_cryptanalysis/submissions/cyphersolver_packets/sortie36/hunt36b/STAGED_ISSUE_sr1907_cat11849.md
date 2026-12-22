# STAGED ARCHIVE-ONLY — Cat #11849: Partial Break of IISG ARCH01038 inv. 743 (SR Party Slips, Dec 1907)

> **STAGED ARCHIVE-ONLY:** Draft prepared for archival preservation only; **not** submitted upstream. Licensed under the MIT License (`LICENSE`). No copyrighted or archival scan images are included or embedded.

## Summary & Verdict (`PARTIAL_BREAK`)

- **Target:** Catalogue No. 11849 — *Slips in Cyrillic letter substitution, "В Рабочем Домѣ" · Socialist Revolutionary Party, December 1907*
- **Shelfmark:** IISG Amsterdam, `ARCH01038`, inv. `743`, images `92–97`, `99–110`, `130–139` (`28` scans; `https://hdl.handle.net/10622/ARCH01038.743`)
- **Prior-test credit:** Builds on the initial two-name test recorded on `docs/solve/11849.html` (`Активистъ`, `Карл(у) Риттеру`). Zero prior full solutions, PRs, or issues exist (`ARCH01038=0`, `11849=0`).
- **Primary Cyrillic cipher:** **Solved** — strictly self-inverse 14-pair symmetric involution (`28` letters) plus orthographic signs (`ß = ъ`, `' = й`, `, = ь`, clear pre-1918 `і`) and two null/padding glyphs (`γ`, `ʒ`).
- **Secondary numeric/Greek layer:** **Open** — Arabic digits `0–9` are enciphered (proven by company `0 "` on `img132` and `img135` and platoon `90 в.` on `img100`), and **39 tokens** on 6 slips mix digits with `{ω, x, ξ, r, v, λ}` (**79** occurrences, **`0`** adjacent same-base repeats; double-bar diacritics `r̲̄, v̲̄, x̲̄, λ̲̄` recorded directly from scans).
- **Adjacent folder keys checked:** Canvases `2–5, 91, 98, 111, 117–118, 128–129, 140–142` checked directly; none matches Cat #11849.

## Recovered 14-Pair Symmetric Involution

`а↔я`, `б↔в`, `г↔х`, `д↔т`, `е↔о`, `ж↔з`, `и↔ы`, `к↔с`, `л↔м`, `н↔п`, `р↔ф`, `у↔ю`, `ц↔ч`, `ш↔щ`  
Special signs: `ß → ъ`, `' → й`, `, → ь` (probable), `і` clear, `γ` primary null (with ~9 plain `ц/х/у/ч` slots documented transparently), `ʒ` secondary null/`ъ`.

## Sample Verified Plaintexts (Strict Outputs Match `replay_sr1907.py`)

- `img092`: `Ясдыбыкдß` → `Активистъ`, Helsinki contact `Skatudden / Kronbergsgatan 5`, journal *Framtid* (`Рфялдытß` → `Фрамтидъ`), editor Tiderman (`Дытофляп` → `Тидерман`), dated `Дек. 1907`.
- `img095` (`10/VIII`): Baltic Fleet ships — **Гайдамак**, **Уссуріецъ**, **Финнъ**, **Внимательный**, **Всадникъ**, **Крейсер**, **Аврора**.
- `img096`: Includes `[П]редставитель` (`7 r̲̄ x̲̄, 71 v̲̄ x̲̄ ω`) and 3 right-side surnames (`Булгаковъ`, `Серг[ей] Гу...`, `Пивановъ`).
- `img105`–`img106`: `О. Подождите немножко.` parole reply; `Партійный парол`: **Михаил Александрович / Бакунин; Иван Сергеевич / Аксаков**.
- `img107`: Complete Q&A — `Печерин` / `Раз[с]ве онъ еще живъ?` / `Ба[γ]каровъ` / `Как поживает его отец.`
- `img110` (rescan of `img108`): **Партіяъ / Михайловская 95 ω ξ / ? "Дофф..." / 93 ω (четверг) / 57 r̲̄ (среда) / 7 ω v (четверг)**.
- `img134`–`img135`: `Хедебчобß` → `Готовцевъ`; `Подпоручик Беркис заведующий буфетом и хлебопекарн.`; `Пулеметная команда / каптенармус Павловъ [из псков. губ]`.
- `img136`–`img137`: `Сяжяпγ.` (Казан.) `Московская улица дом Апанаева квартира 92`; clear-text `В Выборг / Почта (до востреб) / на` + `Сяфм Фыддофγ.` (`Карл Риттер[у]`).

## Verification & Reproducibility

Run `python replay_sr1907.py` (Python stdlib, MIT License) to reproduce all deterministic decodings in `sr1907_slips.tsv` and verify all 39 Greek tokens and 79 symbol occurrences against `sr1907_verified.json`.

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
