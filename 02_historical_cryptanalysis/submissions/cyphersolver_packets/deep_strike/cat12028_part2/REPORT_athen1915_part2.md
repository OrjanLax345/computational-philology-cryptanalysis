# targets/athen1915 Part 2 (Catalogue 12028): Decoding the Remaining Seven Catalogued Roll 854 Athens Telegrams in the Mackensen Satzbuch

## Executive Summary

**Verdict: `DECODED`** — All seven remaining catalogued NARA RG 242 T1022 Roll 854 telegrams (`ff. 280, 410, 443, 457, 477, 521, 539`) in Catalogue `#12028`, extending `targets/athen1915` (`athen1915-01`..`athen1915-05`, merged in PR `#3490` / `#3503`) with **`athen1915-06` through `athen1915-12`** across **10 full-resolution NARA TIFF scans** (`ff. 280–281, 410, 443–445, 457, 477, 521, 539`, dated 3 November 1915 to 18 January 1916).

Every single one of the seven frames was addressed to the German military attaché at **Athens** (`militaerattachee deutsche gesandtschaft athen`) and enciphered in the **Athens GLIPA variant (`Punkt = 25742`)** of the **Yellow "Mackensen" Satzbuch** (reconstructed and published by George Lasry on The WWI Cipher Repository, [satzbuch-mackensen](https://ww1ciphers.com/chapter/satzbuch-mackensen)) together with its embedded **12-pair self-reciprocal alphabetical involution cipher** (*Tafel eins*, [satzbuch-mackensen-letter-groups](https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups)). Zero overlap exists with `ww1ciphers.com`'s five published Athens messages ([x-sb-punkt-25742-athen](https://ww1ciphers.com/messages/sb-mackensen/x-sb-punkt-25742-athen)), which all come from Rolls 694 and 695.

### Key Findings

1. **Complete Corpus & Neighbor Recovery (Check 1):** Sweeping all 1,194 frames of Roll 854 and all neighbors of the seven catalogued frames recovered the uncovered full sheet **`f.281`** (for overlaid `f.280`), the uncovered full front **`f.444`** and complete `Vergleich` collation repeat **`f.445`** (for overlaid `f.443`), confirmed non-cipher cover slips (`ff. 282, 411, 446, 458, 540`), uncovered two high-value clear context frames (**`f.274`** naming the letter involution **`Tafel eins`**, and **`f.541`** confirming the Monastir courier report matching `athen1915-12`), and identified **six additional uncatalogued Athens Mackensen telegrams** on Roll 854 (`ff. 450, 482, 520, 542, 549, 551`).
2. **Exact Mackensen GLIPA Decoding (`249/279` = `89.2%` Exact 5-Digit Lookups, Check 2):** Exhaustive `5! = 120` digit-permutation sweep on all `279` five-digit codegroups confirms cyclic rotation **`DEABC` (`perm = [3, 4, 0, 1, 2]`)** at **`z = +9.80`** (`88.9%` against pre-Part-2 codebook, `89.2%` adding `a953 = b953`, vs. `3.6%` identity). Including **`2/2`** 4-digit supplement signs (`0158 = 080-15`, `1518 = 081-51`) and **`6/6`** `qe-` letter-involution tokens, **`257/287` (`89.5%`)** of all ciphered groups decode deterministically to exact published/established values (`athen1915-09` achieves **`100.0%`** exact decode).
3. **Correction to Part 1 (`Athens 533 = Bukarest 538`) & New Number Page (`Athens 953 = Bukarest 953`):**
   - **`Athens 533 = Bukarest 538`:** Bold unambiguous Ferndruck type on `f.477` (`athen1915-10`) prints **`37153`** (`a533-71 -> b538-71 [überwiesen?]`); uncatalogued Roll 854 `f.482` prints **`34253`** (`a533-42 -> b538-42 [überschreiten?]`); and native-resolution re-verification of Part 1's `f.438/439` confirms flat-top `3` on **`30753`**, **`36553`**, and **`38453`** (`b538-84 = übrig`), correcting Part 1's `3`/`8` misread (`a538 = b538 -> a533 = b538`).
   - **`Athens 953 = Bukarest 953` (`600–699`):** `33995` (`a953-39 -> b953-39 = 639`) in `athen1915-12` (`18 Jan 1916`), monotonically verified by uncatalogued siblings `f.520` (`14 Jan`: plain `543`), `f.542` (`19 Jan`: `52595 -> 725`), and `f.549` (`20 Jan`: `54195 -> 741`).
4. **Embedded Letter Involution (`Tafel eins`):** All `6/6` `qe-` tokens (`qeyte -> ino`, `qetukudu -> nahama` ×2, `qelsymosygy -> friderici`, `qeseodyrgk -> roemisch`, `qedeturnys -> monastir`; `40` cipher letters total, `34` across the `5` distinct tokens, spanning `9/12` pairs) decode deterministically under `athen1915_part2_involution_key.tsv`. Ciphertext `v` (`v -> j`) and `x` do not occur in these seven frames (`j -> v` is re-attested in uncatalogued Roll 854 `f.551` `qerosjygo -> service`).

## Primary NARA Roll 854 Scans Verified (SHA-256)

| File | Frame | Date | Bytes | SHA-256 | Role |
| --- | ---: | --- | ---: | --- | --- |
| `T1022-0854-00280.tif` | 280 | 1915-11-03 | `35910478` | `196cee5ddaa82be2f907ffee461283c642dcf2dc180827213af71bceda95134d` | `athen1915-06` top view (overlaid below by clear slip 197) |
| `T1022-0854-00281.tif` | 281 | 1915-11-03 | `35910478` | `3c3ed0be6c2d6a623d6ded667a72257a32e14ac3170d0f716349752ebfcd3659` | `athen1915-06` complete uncovered sheet (file B 20665) |
| `T1022-0854-00410.tif` | 410 | 1915-11-29 | `35788750` | `30a2dafa0717d1fc6324767d69ac527975a030f7e1587a4388d79439746b9c2b` | `athen1915-07` complete telegram + `Vergleichung` (file B 23084) |
| `T1022-0854-00443.tif` | 443 | 1915-12-13 | `35788750` | `3c76bf5d2a9053d90ab408890986bb7162e421a3ea0cb663fe6557756baa900d` | `athen1915-08` top half (overlaid below by clear slip 286) |
| `T1022-0854-00444.tif` | 444 | 1915-12-13 | `35910478` | `961224ba6aa57c7a26f28ac6d7cab64d8e5944b6266c37804cfc166d4298d5fe` | `athen1915-08` complete uncovered front sheet (file B 24300) |
| `T1022-0854-00445.tif` | 445 | 1915-12-13 | `35301830` | `2fb75f9529959e04ffff31e7b4abd50ee4e0e733f57df1917a21ca7a7bd46626` | `athen1915-08` complete `Vergleich` collation repeat |
| `T1022-0854-00457.tif` | 457 | 1915-12-16 | `34814918` | `36cfdc227741c6160df79f13daa2a79264adf2c2279e1ff1babe20fa49b65fd5` | `athen1915-09` complete telegram + `Vergleich` (file B 24528) |
| `T1022-0854-00477.tif` | 477 | 1915-12-30 | `33841086` | `e92a98ce3d1dc274362c56eab1159f2f8a56104f28fcac93fde3c59a66ac3f21` | `athen1915-10` complete telegram + Sofia slip Nr. 18 (file B 25522) |
| `T1022-0854-00521.tif` | 521 | 1916-01-14 | `37371222` | `84b63ce7247ae2e6d82fcd887945fa79ded1b41e0e88a042b97beb8eab0b26b3` | `athen1915-11` complete telegram + `vergleichung` (file B 1123) |
| `T1022-0854-00539.tif` | 539 | 1916-01-18 | `37249494` | `0b03d7a8abd2b85d30852835215864de1bfa03e699f3eee6e9a8d6bf795e182e` | `athen1915-12` complete telegram + `vergleichung` (file B 1412) |

## Corpus Statistics & Attestation Split

| Message ID | Date | Roll 854 Frames | File Ref | 5-Digit Exact | 4-Digit Supp. | Clerk Slips | Unpub. Lines | Unmap. Geo | `qe-` Inv. |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `athen1915-06` | 1915-11-03 | 280–281 | B 20665 | `46/55` (83.6%) | 2 | 1 | 6 | 2 | 0 |
| `athen1915-07` | 1915-11-29 | 410 | B 23084 | `13/14` (92.9%) | 0 | 0 | 1 | 0 | 0 |
| `athen1915-08` | 1915-12-13 | 443–445 | B 24300 | `76/82` (92.7%) | 0 | 1 | 5 | 0 | 4 |
| `athen1915-09` | 1915-12-16 | 457 | B 24528 | `16/16` (100.0%) | 0 | 0 | 0 | 0 | 1 |
| `athen1915-10` | 1915-12-30 | 477 | B 25522 | `56/59` (94.9%) | 0 | 0 | 3 | 0 | 0 |
| `athen1915-11` | 1916-01-14 | 521 | B 1123 | `8/14` (57.1%) | 0 | 0 | 6 | 0 | 0 |
| `athen1915-12` | 1916-01-18 | 539 | B 1412 | `34/39` (87.2%) | 0 | 0 | 5 | 0 | 1 |
| **Total** | | **10 frames** | | **`249/279` (89.2%)** | **2** | **2** | **26 (23 uniq.)** | **2 (1 uniq.)** | **6 (5 dist.)** |

- **Attested codebook key table (`athen1915_part2_key_attested.tsv`):** `161` unique codegroups attested `>= 1x` (`43` attested `>= 2x` + `118` singletons `1x`; `0` unused entries). Of these, `135` are exact published/new-page values (`41 >= 2x` + `94` singletons), `2` are raw-ink clerk slips (`47241`, `68811`), `23` are alphabetically bracketed unpublished Mackensen lines, and `1` is an unmapped geographical codegroup (`54078 = a785-40`).
- **Copyright discipline:** Strictly attested-only (`0` unattested entries); full `ww1ciphers.com` Satzbuch tables are never copied.

## Paleographic Audit & Clerk Slips

- **Teleprinter `3` vs. `8` and `q` vs. `g`:** Every digit and letter across all 10 TIFFs was verified from autocontrasted 1:1 native-resolution crops and checked against every `Vergleich`/`vergleichung` strip, correcting OCR `8 -> 3` drops on `f.410` (`15558`, `17858`, `18719`, `78538`), `f.444/445` (`68841`, `83654`, `88531`, `80212`, `15108`, `84414`, `78084`, `61618`, `92839`, `76138`, `46718`, `20648`, `10348`, `17858`, `49718`, `14785`, `10358`, `10844`), and `f.457` (`7846` vs. OCR `7346`), confirming flat-top `3` on `67533` (`f.444/445`) and `37153` (`f.477`), and confirming crisp `q` on all `qe-` tokens.
- **Two raw-ink clerk slips preserved verbatim in `athen1915_part2_messages.tsv`:**
  1. `athen1915-06` (`f.280/281`): `47241` (`a414-72`, unmapped) for `67241` (`a416-72 = b414-72 = Pass`).
  2. `athen1915-08` (`f.443–445` front & `Vergleich`): `68811` (`a116-88`, non-existent) for `68841` (`a416-88 = b414-88 = Pass-`).

## Summary of Decoded Contents

Full verbatim codegroups, unedited deterministic decodes, cleaned German readings, and English translations appear in `PR_athen1915_part2_reading.md`. In brief:
- **`athen1915-06` (3 Nov 1915, ff. 280–281):** Confirms agent "Süd 70" is a reliable Berlin III b agent whose statements are credible, asks Athens to facilitate his return to `[open:geo a785-40]`, and identifies him as `[Dr.?]` `[open:Lo../Lu..?]`, an `[Austrian?]` from `[Alexandria?]` traveling on a passport under the name `[Wage]`ner.
- **`athen1915-07` (29 Nov 1915, f. 410):** Reports telegram No. 9 arrived garbled and requests repetition.
- **`athen1915-08` (13 Dec 1915, ff. 443–445):** Reports that Agent No. 2 of Pass-Quelle, **Ino Nahama**, was already treated as a suspected spy on shipboard and in Italy; he reports from Switzerland that there must be a traitor inside the Legation or among intelligence insiders since Italy otherwise could not have known of his mission; Nahama is recalled to Berlin and then likely assigned to Major **Friderici** (Intelligence Officer Sofia).
- **`athen1915-09` (16 Dec 1915, f. 457):** Gives the telegraphic address of the Intelligence Officer Berlin as **`Kraftinob Berlin`**.
- **`athen1915-10` (30 Dec 1915, f. 477):** Orders Pass-Quelle to discontinue future payments to Agents `14, 16, 18, 20, 22` transferred to Intelligence Officer Sofia so double payments do not occur.
- **`athen1915-11` (*decoded, not read*) (14 Jan 1916, f. 521):** Requests a car be held ready in `[Service (= Serfice/Servia)]` for `[Bauer?]`, signed by the Intelligence Officer Berlin of the Supreme Army Command.
- **`athen1915-12` (18 Jan 1916, f. 539):** Warns that telegram No. 17 may no longer have reached `[Bauer?]` in **Monastir**, notes he carries very important `[dispatches]` for the Legation, and advises protective measures from Athens's side (`Nr. röm. 6 – 639`).

## Attribution & License

- **Codebook & Variant Reference:** George Lasry, *The WWI Cipher Repository*, [The Yellow "Mackensen" Satzbuch](https://ww1ciphers.com/chapter/satzbuch-mackensen) and [Spelling names and words with letters](https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups).
- **AI Assistance Credit:** Google Gemini (via Google Antigravity).
- **License:** MIT License — Copyright (c) 2026 (applies to original scripts, transcriptions, and commentary; Mackensen Satzbuch codebook values remain George Lasry's reconstruction on `ww1ciphers.com`).
