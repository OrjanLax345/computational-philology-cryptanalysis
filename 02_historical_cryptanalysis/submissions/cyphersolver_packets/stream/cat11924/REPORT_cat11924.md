# Catalogue #11924 — Francois d'Aerssen to Jacques Valcke (Paris, 11 May 1601)

- **Classification:** `TRAFFIC_CARD_ONLY` (honest negative — printed edition strips essential diacritics/marks, and the original manuscript is unscanned)
- **Blocking cause:** `PRINTED_DIACRITICS_LOST_AND_ORIGINAL_UNSCANNED`
- **Attribution & License:** Google Gemini (via Google Antigravity) — MIT License (`LICENSE`; scoped to original scripts, transcriptions, and commentary)

## 1. Sources Verified

1. **Printed edition (downloaded & visually inspected at 280 DPI):**
   - J. Nouaillac, *Un envoye hollandais a la cour de Henri IV: lettres inedites de Francois d'Aerssen a Jacques Valcke* (Paris, 1908), pp. 107-110 (PDF pp. 123-126); preface remark on p. 3 (PDF p. 19).
   - URL: `https://archive.org/details/unenvoyhollanda00nouagoog`
   - PDF: `unenvoyhollanda00nouagoog.pdf` (`4,299,451` bytes, SHA-256 `ec1cce6a7f638ed4d3afdbdff9dbee8d291182253080ef86bfa1f51efa86930f`).
   - OCR text: `unenvoyhollanda00nouagoog_djvu.txt` (`374,799` bytes). Full-volume scan of `chiffr*` confirms the 11 May 1601 letter is the **only** ciphered letter in the volume (matching Nouaillac p. 3).
   - Note on the 1908 edition (p. 110 n. 2): *"Nous n'avons pas la clef du chiffre de cette lettre. Nous avons reproduit la traduction de quelques passages qui etait inseree en marge ou entre les lignes. Il est impossible de dechiffrer le reste, un meme nombre designant des lettres ou des mots differents."*
2. **Original manuscript (live HTTP 200 check):**
   - Nationaal Archief, The Hague, `1.11.01.01 inv. 58` (*Brieven van Francois van Aerssen, gezant in Frankrijk, aan Jacob Valcke, gezant in Engeland*).
   - URL: `https://www.nationaalarchief.nl/onderzoeken/archief/1.11.01.01/invnr/58`
   - Status: **NOT SCANNED** (`"scans":[], "has_scan_navigation":false`).
3. **Prior art / parallel correspondence:**
   - **No** published decryption or other online edition of the Valcke 11 May 1601 letter was found.
   - However, Aerssen wrote a **same-day parallel letter to Johan van Oldenbarnevelt** (`NA 3.01.14 inv. 2019`, scans 50-51; `targets/aerssen1601/transcription/11may1601.md`). Its passage `M11u` even repeats the exact topic of `R13` (*"pour avoir pension"*). It uses a **different key table** within the same nomenclator family.

## 2. Exact Visual Transcription (Nouaillac 1908, pp. 108-110)

All 13 cipher runs were transcribed directly from 280 DPI page renders and zoomed crops (`pages/crop_p108.png`, `crop_p109_top.png`, `crop_p109_mid.png`, `crop_p110_top.png`, `crop_p108_fn.png`, `crop_p109_fn.png`). Notice that **all 5 letter tokens (`p.`, `ff.`, `h.`) appear with a trailing period and no comma** before the following number (`p. 13`, `p. 37`, `ff. 22`, `h. 1`, `p. 52`).

| ID | Ref | Gloss | Tokens (n) | Ciphertext |
|---|---|---|---|---|
| R1 | p.108 n.2 | *Villeroy revient a son naturel.* | 12 | `59, 36, 9, 30, 33, 20, 52, 26, 31, 61, 30, 18` |
| R2 | p.108 n.3 | *En semblans.* | 8 | `11, 30, 39, 23, 3, 29, 26, 27` |
| R3 | p.108 n.4 | *Tout le conseil le suporte. Bouillon.* | 14 | `53, 32, 34, 66, 11, 28, p. 13, 16, 10, 26, 27, 37, 55` |
| R4 | p.108 n.5 | *De ce monopole.* | 6 | `17, 2, 63, 66, 26, 66` |
| **R5** | p.108 n.6 | *Au Roy. Il... [Le reste est illisible].* | 45 | `19, 36, 44, 13, 18, 23, 6, 28, 10, 35, 41, 28, 24, 37, p. 37, 29, ff. 22, h. 1, 27, 26, 35, 1, p. 52, 35, 29, 51, 1, 17, 27, 13, 44, 16, 29, 21, 26, 39, 51, 36, 16, 60, 1` |
| **R6** | p.109 n.1 | *En sa charge a... [Le reste est illisible].* | 16 | `24, 40, 4, 60, 1, 51, 24, 68, 26, 25, 4, 16, 46, 24, 30, 27` |
| R7 | p.109 n.2 | *Le Roy est mortel.* | 6 | `44, 23, 63, 1, 37, 16` |
| R8 | p.109 n.3 | *Et ceux de la Religion.* | 2 | `24, 26` |
| R9 | p.109 n.4 | *Leur ruine.* | 6 | `68, 32, 1, 59, 21, 35` |
| **R10** | p.109 n.5 | *Indechiffrable.* | 1 | `76` |
| R11 | p.109 n.6 | *Monsieur de Rosny.* | 5 | `21, 17, 5, 26, 27` |
| R12 | p.109 n.7 | *N'a d'affaires que pour continuer sa charge.* | 16 | `31, 36, 37, 32, 1, 11, 30, 47, 64, 12, 1, 40, 4, 60, 1, 31` |
| R13 | p.110 n.2 | *Pour avoir pension.* | 16 | `95, 1, 10, 54, 21, 1, 36, 30, 46, 24, 28, 19, 31, 29, 68, 27` |

*(Total: **153 tokens** = **148 numeric** + **5 letter tokens** `p., p., ff., h., p.`; 53 distinct numbers, range `1..68` plus `76` and `95`; IoC = `0.0227` all / `0.0240` numeric-only.)*

## 3. Structural & Cryptanalytic Findings

1. **Same Aerssen nomenclator family, different key table:**
   - Like `aerssen1601` (Oldenbarnevelt), Nouaillac's tokens span `1-68` (heaviest peak in `21-40`: 73/148 numeric tokens, 19/20 values present), include Latin letter tokens with dot separators (`p.`, `ff.`, `h.`), and reserve high numbers (`76`, `95`) for code words (compare `aerssen1601`: `95 = ambassadeur`, `98 = avoir`, `109 = Monsieur`).
   - Crucially, in `aerssen1601` (verified from manuscript scans), **diacritic marks completely change token meanings** (e.g., `10=g`, `10^=co/ci`, `10+=Roy`; `28=sa/de`, `32=va`, `32^=do`; `36=se`, `36^=du`; `21=z`, `21^=ba`, `21+=Bouillon`; `48=si`, `48'=traicte`). Nouaillac's 1908 print stripped all such marks — directly explaining his own footnote (`"un meme nombre designant des lettres ou des mots differents"`).
2. **Sibling keys tested (all fail):**
   - `aerssen1601/key.tsv` (shift 0 and all shifts `-30..+30`, plus affine frequency correlations mod `68`, `70`, `100`): max monotonic alignment <= 34/169 chars (noise; exact shift 0 score reported by `replay_cat11924.py`).
   - `aerssen1598/key1598/KEY-1598.tsv` (shift 0 and shifts `-30..+30`): fails equally.
   - `aerssens1607/dudout/decode_table_v3.tsv`: fails (completely different glyph system).
3. **Formal proof that no 1-value-per-bare-number key can fit the printed glosses:**
   - **R12:** Token `31` stands at both index 0 and index 15, while `nadaffairesquepourcontinuersacharge` starts with `n` and ends with `e` (zero prefix/suffix overlap).
   - **R4:** `[17, 2, 63, 66, 26, 66]` = `decemonopole`. The only non-empty repeated suffix is `e`, forcing `26 = "monopol"`, which fails across R1, R2, R3, R8, R11.
   - **R2 vs R12:** Bigram `(11, 30)` occurs in both runs, yet their plaintext letter strings share zero 2-grams.
   - **R13:** 16 tokens for 16 letters (`pouravoirpension`), yet token `1` appears at indices 1 (`o`) and 5 (`v`).
   - **R8:** Only 2 tokens (`24, 26`) for 18 letters (*Et ceux de la Religion.*), indicating either code words or a summary gloss.
4. **Genuine non-random signal preserved for future archival recovery:**
   - **`40, 4, 60, 1`** repeats verbatim in **R6** (`[1..4]`, *"En **sa charge** a..."*) and **R12** (`[11..14]`, *"...**sa charge**."*), strongly supporting `(sa) charge` (with `60, 1` also closing **R5** `[43..44]`). Exact Monte Carlo p-value (50,000 shuffles, seed `11924`) is computed by `replay_cat11924.py`.
   - **Token `27`** ends 4 of 13 runs (`R2`, `R6`, `R11`, `R13`) despite occurring only 7/153 times overall.

## 4. Next Action Required to Unblock

This target **cannot** be broken faithfully from the 1908 printed edition alone without inventing readings. The concrete path to unblock is a **reading-room photograph request to Nationaal Archief, The Hague, `1.11.01.01 inv. 58`** for the original 11 May 1601 letter (Aerssen -> Valcke), which will restore the exact bars, crosses, ticks, Greek-like signs, and dot separators omitted by Nouaillac.

## 5. Reproduction

```bash
python replay_cat11924.py
python verify_cat11924.py
```
Both scripts are stdlib-only Python 3. Verification output is saved to `cat11924_verified.json`.
