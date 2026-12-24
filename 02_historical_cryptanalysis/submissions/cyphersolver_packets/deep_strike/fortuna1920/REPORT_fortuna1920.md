# Report: 1920 Polish–Soviet "Fortuna" Cipher Key (`CAW-WBH I.301.8.631/5 p. 30`) and Full Readings (`I.301.8.648/1 pp. 82–84, 86–87`)

- **Verdict:** `VERIFIED_ARCHIVAL_KEY_READING` — Complete verbatim transcription of the official Polish Cipher Bureau key sheet `"Fortuna" 17 Kawdywizji` (`CAW-WBH I.301.8.631/5`, PDF p. 30, folio `430`, Key `№ 34`, solved by Lt. Jan Kowalewski on 31 March 1920 in 3 minutes), paired with verbatim ciphertexts, deterministic Python replay, and full Russian/English readings of all three `"Fortuna"` intercepts on `I.301.8.648/1 pp. 82–84` and `pp. 86–87` (two distinct Soviet 17th Cavalry Division operational summaries of 7–8 April 1920).
- **Context:** Prepared in direct response to the maintainer's invitation on `dbourdeau/cyphersolver` Issue `#3502` (*"The 'Fortuna' sheet (`I.301.8.631/5, p. 30`) as the key of `pp. 82–87` is a separate result, and we have not checked it. If you want it recorded, please send it as a new issue with the key table, the cipher text and the full reading of one message."*).
- **Attribution:** Analysis and transcription assisted by Google Gemini (via Google Antigravity).
- **License:** MIT License

---

## 1. Prior-Work & Archival Status Audit (Full Transparency)

1. **Repository status (`dbourdeau/cyphersolver`):**
   - `catalogue.json` lists only four entries from `I.301.8.648`: IDs `7076` (`648/2 pp. 77–79`), `7077` (`648/1 p. 3`, July 1920 `NATISK`), `7079` (`648/1 pp. 24–25`, July 1920 `NATISK`), and `7081` (`648/1 p. 85`, Równe relay `563`, which uses a different superenciphered system and is excluded here).
   - **`I.301.8.648/1 pp. 82–84` and `pp. 86–87` are uncatalogued** in `catalogue.json`, `SOLVED_CATALOGUE.md`, and `targets/`. In `research/hunt_2026-12-23/wbh_rest/README.md`, a single triage row noted *"the April 1920 system, glossed; p. 85 = 7081. Nothing new"* without identifying the key name `"Fortuna"`, linking `I.301.8.631/5 p. 30`, transcribing the key table, or recording a reading.
2. **Contemporary Polish Cipher Bureau decipherments (crucial honesty disclosure):**
   - **All `"Fortuna"` intercepts in this run (`pp. 79–80, 82, 83–84, 86–87`) already carry contemporary Polish red-ink (and purple-pencil on `pp. 79–80`) interlinear Russian decipherments** written directly above or below the Hughes-tape cipher strips, and `pp. 79, 82, 83, 86` are cancelled with a large red `X`.
   - Accordingly, this packet is **not** claimed as an original decipherment of an open unsolved target; it is an archival key-and-text verification package documenting Kowalewski's exact 30-cell `"Fortuna"` sheet (`I.301.8.631/5 p. 30`) and replaying it deterministically against `I.301.8.648/1 pp. 82–84` and `pp. 86–87` without silent clerk-slip repairs.
3. **Visual survey of neighboring pages (`I.301.8.648/1 pp. 78–92`):**
   - `p. 78` (fol. `70`), `p. 81` (fol. `73`), and `pp. 88–92` (fols. `80–84`): July 1920 `NATISK` intercepts (dated 6–8 July 1920, with their own red-ink interlinear glosses). No fair-copy Polish translations appear in this span.
   - `pp. 79–80` (fols. `71–72`, red-circled `68`, `szepyetowka 288 8/4-19=`, `nr 204`): a **third independent reception** of the same 8 April 1920 `"Fortuna"` summary seen on `p. 82` and `pp. 83–84`, continuing past `дороги` on `p. 80` with heavy interference (`rowno przeszkadzalo`).
   - `p. 82` (fol. `74`, red-circled `69`, `szepyetowka 287-8/4-19=`, `nr 199`): `"Fortuna"` reception of the 8 April 1920 summary (`M2_p82`).
   - `pp. 83–84` (fols. `75–76`, red-circled `70`, `dov 2-ej armji 618-8/4-20-30`, `nr 180`): primary full `"Fortuna"` reception of the 8 April 1920 summary (`M1_p83_p84`).
   - `p. 85` (fol. `77`, red-circled `71`, `rowne 563 8/4`): Catalogue ID `7081` (separate open target; not plain `"Fortuna"`).
   - `pp. 86–87` (fols. `78–79`, red-circled `72`, `z 15-ej div p 123-8/4-10-30`, intercepted `7/4-20` at `20:44`, `nr 187`): a **second distinct `"Fortuna"` dispatch** from 7 April 1920 (`M3_p86_p87`).

---

## 2. Source Archive Provenance & SHA-256 Digests

| Local Archive File | Archival Shelfmark | Size (bytes) | SHA-256 |
|---|---|---:|---|
| `I_301_8_631_5.pdf` | CAW–WBH, Division II NDWP, `I.301.8.631` part 5, PDF p. 30 (folio `430`, Key `№ 34`) | `96554477` | `62f091e58766f2c13db196ade811df0e3423409fdf12ce16d227f36a48ae9c6a` |
| `I_301_8_648_1.pdf` | CAW–WBH, Division II NDWP, `I.301.8.648` part 1, PDF pp. 82–84, 86–87 (folios `74–76, 78–79`) | `133014672` | `be7eaa83dbbcb148cbe6689599556facd49825f7cdc06d3038de808e7a21c386` |

*(Checks of `I.301.8.631/5 p. 29` ["Победитель", Key `№ 33`, fol. `429`] and `p. 31` ["Szyfr bolszewicki №", Key `№ 35`, fol. `431`] confirm `"Fortuna"` occupies `p. 30` only, while `p. 29` explicitly states the Red Army 5-digit group zero-fill rule: "w ostatniej grupie, jeśli brak cyfr, luki wypełnia się zerami".)*

---

## 3. Complete Archival Key Table (`I.301.8.631/5 p. 30`) & Corpus Attestation

The key sheet `I.301.8.631/5 p. 30` is titled `„Fortuna” 17 Kawdywizji. № 34.` (pencil folio `430`), annotated in the right margin `Rozw. przez por. Kowalewskiego d. 31/III 1920.`, in the lower left `Rozwiązany w przeciągu 3 minut / Frekwencja, wtrącenia słowne zaszyfrowane na stacji R. T. 4-cyfrowym kodem, kropki etc...`, and in the lower right traffic log `Dnia: 31/III | Od: 17 kaw. dyw. | Do: Szt. XII armii | № 165, № 166, № 192`.

The `10 × 10` matrix (`row = tens digit`, `col = units digit`) contains **30 filled cells** (27 primary letters + `11 = –` + 2 parenthetical entries `66 = (г)` and `82 = (ы)` in lighter brown ink, plus a lighter-ink superscript `(ь)`/`(6)` in the upper right of cell `01 = з.`). Trailing `0` / `00` / `000` / `0000` digits pad the end of clauses and sentences to 5-digit group boundaries (`00` recorded separately as `pad_convention`).

Programmatic attestation across all `447` decoded pairs in `fortuna1920_messages.tsv` (`I.301.8.648/1 pp. 82–84, 86–87`):
- **30 archival cells = `24` attested `>= 2×` + `3` singletons (`1×`: `30 = х`, `72 = ы`, `82 = (ы)`) + `3` unattested in `pp. 82–87` (`0×`: `27 = у`, `28 = ф`, `66 = (г)`)**, plus **`00` zero-fill pad (`14×`)**.
- **Full key table with exact programmatic counts:** see [fortuna1920_key.tsv](fortuna1920_key.tsv).

---

## 4. Deterministic Replay Summary Across `I.301.8.648/1 pp. 82–87`

| Message ID | Pages (Folios) | Polish Relay / Soviet No. | Cipher Groups | Digits | Decoded Pairs | Archival + `00` Mapped | Unmapped Slips | Archival Hit Rate |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `M1_p83_p84` | pp. 83–84 (fols. 75–76) | `dov 2-ej armji 618-8/4-20-30`, `nr 180` | 87 (`86×5d, 1×4d`) | 434 | 213 | 204 (`199 + 5`) | 9 | `95.8%` (`0.9577`) |
| `M2_p82` | p. 82 (fol. 74) | `szepyetowka 287-8/4-19=`, `nr 199` | 64 (`62×5d, 2×4d`) | 318 | 152 | 150 (`145 + 5`) | 2 | `98.7%` (`0.9868`) |
| `M3_p86_p87` | pp. 86–87 (fols. 78–79) | `z 15-ej div p 123-8/4-10-30`, `nr 187` | 35 (`31×5d, 4×4d`) | 171 | 82 | 77 (`73 + 4`) | 5 | `93.9%` (`0.9390`) |
| **Total** | **pp. 82–84, 86–87** | **3 intercepts (2 distinct dispatches)** | **186** | **923** | **447** | **431 (`417 + 14`)** | **16** | **`96.4%` (`0.9642`)** |

**Key paleographic and cryptanalytic corrections confirmed at 350 DPI:**
1. **No ad-hoc homophone variants exist outside `631/5 p. 30`:** Every apparent variant (`33`, `46`, `52`, `53`, `18`, `62`) resolves at 350 DPI to either a lightly inked standard digit (`p. 83 M1_001` is `63142`, not `33142`; `p. 83 M1_010` is `01963`, not `01953`) or an explicit single-digit Hughes-tape slip directly resolved by the parallel witness (`p. 82` has clean `16336`, `63174`, `17119`, `10121`, `14162` where `pp. 83–84` garbled `16346`, `64131`, `18119`, `1021`, `14163`).
2. **Resolution of `10121 21310` ("аббва") on `p. 83`:** Parallel witness `p. 82` (`01323 21132 10121 21310`) proves `p. 83` duplicated `21311 01323` and omitted `21132`, throwing `10121 21310` one digit out of phase; with `21132` present, `21311 01323 21132 10121 21310` decodes cleanly to **`и кавдивизии к (0)`**.
3. **Confirmation of Soviet clerk transposition `24416`:** Both independent Polish listening stations (`p. 82` Szepetówka and `p. 83` 2nd Army) received `24011 24416 24322 44200` on 8 April (transposing `42` → `24` in `1|42416` = `пер` of `перемен`), whereas the 7 April message (`p. 87 M3_032`) preserves the untransposed prefix `424..` (`42422`, slipping only `16` → `22`).
4. **4-digit station-code preamble verified:** Kowalewski's note on `631/5 p. 30` (*"4-cyfrowym kodem"*) directly explains the 13-token 4-digit preamble preceding the 5-digit `"Fortuna"` body on both `p. 83` (`5645 4850 1290 9011 6986 5645 0186 58 47 7 5293 5013 4766`) and `p. 86` (`5645 4850 0210 9012 6876 545 0186 58 7 47 5293 1645 5765`).

---

## 5. Historical Context & Reproducibility

- **Unit & Geography:** The Soviet **17th Cavalry Division** (`17-я кавалерийская дивизия`, 12th Army, RKKA) was formed on 10 February 1920 in the Zhitomir sector (originally 15th Cavalry Division, redesignated 17th Cavalry Division on 14 March 1920; commanded by A. I. Myalkovsky until 18 April 1920; disbanded 18 May 1920). Its 2nd Cavalry Brigade staff (`штабриг два кавалерийской`) moved on 7 April 1920 from **Zhitomir** (`Житомир`) to the town (*mestechko*) of **Troyanov** (`м. Троянов`, ~22 km SSW of Zhitomir on the Hnylopiat River), two weeks before the 25 April 1920 Kiev Offensive.
- **Reproducibility:** Run `python -B verify_fortuna1920.py` and `python -B replay_fortuna1920.py` (stdlib-only) to reproduce all counts, raw deterministic decodings, JSON parity checks, and local PDF SHA-256 checks. Full side-by-side raw decodings, cleaned Russian readings, and English translations are in [PR_fortuna1920_reading.md](PR_fortuna1920_reading.md).
