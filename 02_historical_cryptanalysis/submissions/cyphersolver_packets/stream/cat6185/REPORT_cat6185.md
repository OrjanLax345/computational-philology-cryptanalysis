# Catalogue #6185 — Traffic Card: Urgent Five-Digit Cipher Telegram from Estremoz (`PT/MPR/ASP/CX028/0032`, Sidónio Pais Archive)

**License:** MIT License (see `LICENSE`)
**Attribution:** Visual transcription, paleographic collation, and statistical analysis prepared with Google Gemini (via Google Antigravity).
**Verdict:** `TRAFFIC_CARD_ONLY` (no codebook key or matching plaintext recovered; strong structural digit-band law and lexical suffixing documented below).

---

## 1. Summary

Catalogue entry **#6185** is an undated handwritten copy on letterhead of the **Secretaria da Presidência da República** preserved in the Sidónio Pais fonds at the Museu da Presidência da República (`PT/MPR/ASP/CX028/0032`, record `132464`, representation `32665`, file `207104`). Neighboring documents in `ASP/CX028` (`0030`, 27 January 1918; `0031`, 6 May 1918) bracket the box in early–mid **1918**.

Direct visual transcription from the full 2048×2603 archival scan recovers **34 five-digit numeric groups (34 distinct)** interleaved with clear Portuguese words, naming the sender as **`Comd.e Cav.a 1`** (*Comandante de Cavalaria 1*, the 1st Cavalry Regiment stationed at **Estremoz**, Alentejo) and mentioning neighbouring garrison town **`Elvas`**.

Because all 34 groups are unique and no key or matching parallel dispatch was found in local/online archives, the honest verdict is **`TRAFFIC_CARD_ONLY`**. However, the message exhibits a **highly significant structural codebook law**:

- **2nd digit `d1 ∈ {1, 2, 3, 4, 5, 6}` for 34/34 (100.0%) of groups** (0 occurrences of `{0, 7, 8, 9}`; `χ² = 30.71`, raw binomial `P = 0.6^34 = 2.865e-08`, Bonferroni-adjusted over all `5 × C(10, 6) = 1,050` six-digit subsets `P_adj = 3.008e-05`).
- This links #6185 structurally to **`PT/MPR/AOC/CX081/007` (catalogue #11659, Évora, 12 August 1927)**, whose 2nd digit `d1` is restricted to `{2, 3, 4, 5}` across all 61 unique groups (70 occurrences) in its tabulated transcription — while contrasting with the 1913 Évora/Beja/Santarém lot (4th digit `d3 ∈ {2..5}`) and the 1921 Afonso Costa letter (catalogue #4538, `(d0 + d2 + d4) % 3 == 0`).
- **Lexical plural suffixing (`-s`)** attaches directly to five-digit groups (`13759s`, `24331s`, `74962s`, with paleographic comma ambiguity noted on the first two and clear cursive `s` on `74962s`), indicating a **word/stem codebook**, not a letter-substitution cipher.

---

## 2. Primary Source Provenance

No raw archival scan is included in this packet. Full verification metadata for the sole representation (`32665`, file `207104`):

| File | Archive Master TIFF | Dimensions | Bytes | SHA-256 |
|---|---|---:|---:|---|
| `mpr_132464_207104.jpg` | `mpr_apsp_cx028_doc032_001.tif` (44,594,400 bytes, MD5 `6C3C55C1EAE1C9CC9BA196494B635763`) | 2048 × 2603 | 552,359 | `eb3cb5d26e23aeb0bad0c8c73931e7b8fbe630b3e2ba9ca61ff5c2b239addf91` |

*Archival description:* `PT/MPR/ASP/CX028/0032` — `Cópia de telegrama cifrado`, 28 × 22 cm, paper, *bom estado de conservação*, undated (`0000-00-00`). Neighboring `CX028` records: `132459` (`0030`, `1918-01-27`) and `132462` (`0031`, `1918-05-06`).

---

## 3. Exact Line-by-Line Transcription (Raw Ink)

Printed seal/letterhead: `SECRETARIA DA PRESIDENCIA DA REPUBLICA` / `Nº ___`

| Line | Raw Ink Transcription | Notes |
|---:|---|---|
| 1 | `De Extremoz` | Place of dispatch (archaic spelling of Estremoz) |
| 2 | `Com[d]e. Cav.a 1 - Urgentissimo.` | Small ink blot over `d`; superscript `a` after `Cav.` = *Comandante de Cavalaria 1* |
| 3 | `Elvas - 52294 - que 72386` | `52294` has curved `2` in `d2` (cf. sharp top-left tick on `7` in `72386`) |
| 4 | `71936   83730   54573` | Clear |
| 5 | `43346   mas   11358   VEx.a` | Clear |
| 6 | `22082   21199   13759s` | Trailing cursive `s` (possibly comma) |
| 7 | `que   24331s   31419   32866` | Trailing cursive `s` (possibly comma) |
| 8 | `26350   54174   71437` | `54174` partially under watermark *Museu da* |
| 9 | `56717.   Esta   46134   é   54961` | `46134` under watermark *da República*; period after `56717` |
| 10 | `dignando-se   VEx.a   responder   24726` | Clear |
| 11 | `36101   95718   81641   ou` | Tiny stray ink dot after final `1` of `36101` |
| 12 | `46132   caso   VEx   04613.   75414` | `VEx` lacks superscript `a`; period after `04613` (sole `d0=0` group) |
| 13 | `85443   fica   11034   12147` | Paper speck between `11034` and `12147` |
| 14 | `se   84596   74962s   15832` | Clear cursive plural `-s` on `74962s` |
| 15 | `na   certeza   que   21154   54574` | Clear |

Full token table with per-digit splits and clear-text neighbors is recorded in `cat6185_groups.tsv` (34 rows).

---

## 4. Structural Analysis (`reproduced_in_replay`)

| Position | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` | `χ²` (df=9) | Missing |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `d0` (1st) | 1 | 5 | 6 | 3 | 3 | 6 | 0 | 5 | 4 | 1 | 12.4706 | `6` |
| **`d1` (2nd)** | **0** | **8** | **5** | **3** | **9** | **4** | **5** | **0** | **0** | **0** | **30.7059** | **`0, 7, 8, 9`** |
| `d2` (3rd) | 2 | 7 | 1 | 5 | 4 | 3 | 2 | 5 | 2 | 3 | 8.9412 | — |
| `d3` (4th) | 1 | 5 | 1 | 8 | 4 | 4 | 3 | 3 | 2 | 3 | 11.2941 | — |
| `d4` (5th) | 2 | 4 | 4 | 3 | 7 | 0 | 6 | 3 | 2 | 3 | 10.7059 | `5` |

- **Primary digit-band law:** `d1 ∈ {1, 2, 3, 4, 5, 6}` holds for **34/34 (100.0%)** (`P_raw = 2.865e-08`, `P_bonf_1050 = 3.008e-05`).
- **Missing outer digits (`d0` lacks `6`; `d4` lacks `5`):** Non-conclusive at `n = 34` (`0.9^34 = 0.0278` each).
- **Range:** `04613`–`95718` (34 occurrences, 34 distinct; 0 exact repeats).
- **4-digit internal substring clusters:**
  - `4613`: `46134` (L9: `Esta 46134 é 54961`), `46132` (L12: `ou 46132`), and `04613` (L12: `caso VEx 04613.`). Note that `04613` is simultaneously the **sole `d0 = 0` group** and a 1-digit right-shift of `4613*` on the exact same line as `46132` (consistent with either a distinct valid code `04613` obeying `d1 = 4 ∈ {1..6}` or a telegraph/copy shift error).
  - `5457`: `54573` (L4) and `54574` (L15) — consecutive integers (`Δ = +1`).
- **3-digit prefix clusters:** `211` (`21199`, `21154`), `461` (`46134`, `46132`), `545` (`54573`, `54574`).
- **Secondary exploratory signal (`d1 + d2 + d3 ≡ 1 (mod 3)`):** Residue counts `{0: 5, 1: 23, 2: 6}` (`P_raw = 4.512e-05`). Because 120 3-digit mod-3 linear forms were tested in exploratory sweeps, the Bonferroni-adjusted value is `P_adj ≈ 5.41e-03`, and 11 groups clearly violate residue 1 in ink. Reported strictly as a secondary statistical anomaly, **not** as a deterministic check rule.
- **Residual `(d0 + d2 + d4) % 3`:** `{0: 15, 1: 11, 2: 8}` (uniform / no match to the 1921 Afonso Costa mod-3 law).

---

## 5. Exploratory Sweeps (`additional_exploratory_sweeps`)

- **Exhaustive weighted linear checksums:** Zero exact zero-defect linear relations `w·d ≡ r (mod m)` found over `w ∈ {0, 1, 2}^5 (mod 3)` or `w ∈ {0, 1, -1}^5 (mod 4, 5, 7, 9, 10, 11)`.
- **Cross-archive 5-digit overlaps:** 0 exact group matches against MPR Évora 1927 (`cat11659`, 70 occurrences / 61 unique), Afonso Costa 1921 (`cat4538`, 42 occurrences / 33 distinct), or `cat4537` (19 distinct).
- **Codebook family comparison:**
  - `4509–4520` (Évora/Beja/Santarém, 1913): `d3 ∈ {2..5}`.
  - `6185` (Estremoz, *Cav. 1*, probably 1918): **`d1 ∈ {1..6}` (34/34)**.
  - `11659` (Évora, 1927): **`d1 ∈ {2, 3, 4, 5}` (61/61 unique; 70/70 occurrences)**.
  - `4538` (Afonso Costa, Paris, 1921): `(d0 + d2 + d4) % 3 == 0` (`31/33` distinct).

---

## 6. Reproducibility & Next Steps

- `replay_cat6185.py` (Python stdlib only) reproduces every count, `χ²`, binomial p-value, modular distribution, and substring cluster stored in `reproduced_in_replay` inside `cat6185_verified.json`.
- `verify_cat6185.py` validates file integrity (with `STATIC_WHITELIST` fallback), `cat6185_groups.tsv` parity, `replay_cat6185` parity, and (when `_ia/` is present locally) SHA-256 and byte-size parity of `mpr_132464_207104.jpg`.

**Recommended archival follow-up:**
1. Inspect other **Cavalaria 1 / Estremoz / Elvas** telegrams in **MPR `ASP`** and **AHM** (1917–1918) for a matching `d1 ∈ {1..6}` codebook or surviving cleartext duplicate.
2. Test `04613` and `46132`/`46134` against any recovered Portuguese Interior/War Ministry 1918 five-digit codebook to determine whether `04613` is a genuine entry or a shifted copy of `46130`/`4613x`.
