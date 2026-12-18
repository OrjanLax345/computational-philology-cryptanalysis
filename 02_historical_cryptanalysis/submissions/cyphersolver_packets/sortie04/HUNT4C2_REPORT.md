# Hunt 4C-2 — 1936 Japanese Naval Blue/Dot Code (`Cat 11085` + 5 siblings) & 1912 Khedive Telegram (`Cat 2922`)

- **Verdict (`TRAFFIC_CARD_ONLY` — `0` plaintext breaks claimed):** Neither target yields plaintext without missing codebooks/key material. This report records exact Gate 1 prior-work audits, full SHA-256 verification of all `6` Blue Code intercepts, full native-scan collation of `Cat 2922`'s `143` 4-figure groups, and definitive visual elimination of `HIL/150`, `HIL/152`, `HIL/154`, and unenciphered `HIL/155`. Zero forced or hallucinated plaintexts.

---

## 1. Cat `11085` (+ Siblings `11088, 11089, 11090, 11093, 11096`) — 1936 IJN Blue/Dot Code

- **Source corpus (Gate 1 prior-work check):** Downloaded all `38` ciphertext telegrams (`5,506` kana signs total) and all `64` `plaintext/` comparison files from `joostrijneveld/blue-code-permutations` (June 2013 Bachelor thesis repo), plus `findpermutations.py`.
- **Exact distinction between solved vs. open:**
  - `findpermutations.py` solves the **outer keyed columnar transposition** using a `44`-kana alphabet (`A, E, Ha, ..., Yu`), an `11 × 11` figure (`fT`), and the mod-44 4-kana checksum `x = ((a + b + c - 1) mod 44) or 44`.
  - The `64` `plaintext/` files contain **only de-transposed romanized 4-kana codegroups** (`2,001` slots, **`1,472` checksum-valid = `73.6%`**, **`901` unique valid groups**, `129` `..` erasures, **`0` Japanese translations or glosses**).
  - Unpermuted simple columnar reads (`w = 6..20`) of `Cat 11085` (`10 068002141`, `132` signs) peak at only `2/33` (`6.1%`, random baseline `1/44 = 2.3%`), confirming the outer keyed transposition is active (per `catalogue.json`, Rijneveld's published 2 July 1936 order already yields `28/30` checksum passes).
  - **Raw untransposed checksum screen across all `38` telegrams:** `0/38` reach `>= 20%` checksum validity.
  - **July 2 same-DTG pair (`9 067002141` vs. `10 068002141`):** `0` shared raw 4-kana runs.
- **Exact SHA-256 parity vs. `catalogue.json` (`6/6` verified):**
  - `11085` (`10 068002141`, `132` signs): `f9344fa958362b0ed2ac...` (`MATCH`)
  - `11088` (`19 044005162`, `167` signs): `0e20b3efc1eef774508b...` (`MATCH`)
  - `11089` (`27 428008182`, `144` signs): `c575ecc8dff742e5b824...` (`MATCH`)
  - `11090` (`28 192008152`, `90` signs): `c96a5ee9d8ca5aed789a...` (`MATCH`)
  - `11093` (`31 765008194`, `124` signs): `ea915123841bac1f0fb7...` (`MATCH`)
  - `11096` (`34 205008185`, `338` signs, `7` `..`): `aef09ca3be67ae6c77f1...` (`MATCH`)
- **Blocker:** Even after removing the outer transposition, the underlying **Japanese naval 4-kana code-meaning dictionary (`901+` attested groups)** is absent from both Rijneveld's repo and public sources. Reading `11085` requires the NIMH/Nuboer 1936–1977 working sheets or US Navy Blue Code dictionary.

---

## 2. Cat `2922` — 1912 Telegram from `'Fouad'` (Paris) to Khedive Abbas Hilmi II (Vienna), `HIL/57/77–80`

- **Native-scan acquisition (Durham IIIF, `1,600 px`):** Downloaded all 4 sheets (`durham2922/frame{48..51}_HIL_57_{77..80}.jpg`). Note exact 0-based vs. 1-based IIIF canvas mapping:
  - Sheet I (`HIL/57/80`, header `SSS DDD PARIS 27597-153-14/10-18=`): **0-based canvas `50` / 1-based frame `51`** (`36` groups)
  - Sheet II (`HIL/57/79`): **0-based canvas `49` / 1-based frame `50`** (`38` groups)
  - Sheet III (`HIL/57/78`): **0-based canvas `48` / 1-based frame `49`** (`35` groups)
  - Sheet IV (`HIL/57/77`, clear close `HOMMAGES DÉVOUÉS = FOUAD =`): **0-based canvas `47` / 1-based frame `48`** (`34` groups)
- **Full verified transcription (`hil57_77_80_groups_verified.txt`):** **`143` 4-figure groups** (`36 + 38 + 35 + 34 = 143`, matching `catalogue.json`), **`110` unique**, range **`0023–9980`**, roughly uniform across `0xxx–9xxx` (`{0:17, 1:16, 2:6, 3:18, 4:13, 5:20, 6:14, 7:13, 8:8, 9:18}`).
  - Top repeats: `3063` (`5×`), `0560` (`5×`), `3645` (`4×`), `5737` (`3×`), `1316` (`3×`).
  - Repeated adjacent 2-group phrase: `7771 5705` (`2×`, Sheet III).
- **Direct visual audit of all 4 digitized Durham codebooks (`HIL/150, 152, 154, 155` — closing `catalogue.json`'s `"not tried"` gap!):**

| Codebook | Digitized frames inspected | Observed code range & format | Verdict vs. `Cat 2922` (`0023–9980`, `4`-fig, `65` zero digits) |
|---|---|---|---|
| **`HIL/150`** (Ottoman no. 75) | `f2`, `f40` (`p. 80–81`) | **5-digit** Ottoman (`11111–99911`; section `p. 5–6` is 3-digit `528–692`) | **RULED OUT** (wrong digit width & language/layout) |
| **`HIL/152`** (Arabic numbered) | `f2` (`p. 5–6`), `f12`, `f75`, **`f77` (`p. 153–154`, last page)** | Starts `0119`, **ends at `8788`** | **RULED OUT** (`Cat 2922` has `0023 < 0119` and **`19` group occurrences `> 8788`**, up to `9980`) |
| **`HIL/154`** (`'Izzat Pasha`, Arabic) | `f2` (`p. 5–6`) | Starts `1111`, **zero-free** (`1227, 1228, 1229, 1231...`) | **RULED OUT** (`Cat 2922` has `17` leading-`0` groups) |
| **`HIL/155`** (Khedive's Cabinet, French) | `f1` (`p. 1–2`), `f2`, `f50`, **`f51` (`p. 101`, last page)** | Starts `0001`, **ends at `9950` (`6 1/2 %`)** *(correcting `catalogue.json`'s `0001–9999`)* | **Unenciphered RULED OUT** (`9958` ×1 and `9980` ×2 = `3` occurrences `> 9950`; `9943 = 4 3/4 %`, `9946 = 5 1/2 %` nonsense in context); **enciphered `HIL/155` (`+K mod 10000`) or an external 1912 4-figure commercial code cannot be ruled out without another message or key.** |

## 3. Reproduction Files

- `recon_4c2.py`, `fetch_4c2_data.py`, `fetch_durham_2922.py`, `check_hil_codebooks.py`
- `analyze_bluecode.py`, `check_bluecode_jul2_and_last_hil.py`, `analyze_2922_groups.py`
- `bluecode_audit.json`, `catalogue_entries_4c2.json`, `durham2922/codebook_arks.json`, `durham2922/hil57_77_80_groups_verified.txt`
- `verify_hunt4c2.py` (deterministic verifier — exit `0`)
