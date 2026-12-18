# Cyphersolver Submission — Catalogue 10798 (Gov. Karl Ebermaier German Cameroon Letter, September 1914)

> **Prior-work & attribution note:** Checked against `dbourdeau/cyphersolver/catalogue.json`, `SOLVED_CATALOGUE.md`, `targets/`, and live issues — all listed catalogue IDs currently stand open (`outcome: None`, *"Listed as undeciphered by the WWI Cipher Repository"*). These solutions were also emailed to Dr. George Lasry for `ww1ciphers.com` and are filed here with complete keys, raw unedited outputs, garble notes, and zero-dependency verifiers.

## 1. Document
- **Catalogue ID:** `10798`
- **Archive:** PAAA RZ 201/21306, image 100, September 1914 (`ww1ciphers.com/message/paaa-rz201-21306-img100-unidentified`)
- **Classification:** **Read** (`166/166` exact forward re-encryption; `9` single-letter cursive transcription slips transparently flagged below).

## 2. Cipher System & Exact Key
- **System:** Single columnar transposition, **27 columns** (alphabetical left-to-right tiebreak; `166 = 27 × 6 + 4`, so first 4 columns have length 7 and remaining 23 have length 6).
- **Exact Keyword (27 letters):** **`FRISCH GEWAGT IST HALB GEWONNEN`** *(previously attested on the Fernando Po / Cameroon 27-col transposition message in `NARA, RG 242, T149, roll 388, frame 0782` / `PAAA, RZ 201/21316, image 133`, 21 Nov 1915 = Cyphersolver Catalogue ID `3515`, `ww1ciphers.com/message/nara-rg242-t149-r388-0782-unidentified`)*.
- **1-based column ranks:** `8 21 14 22 4 12 9 5 26 1 10 24 15 23 25 13 2 16 3 11 6 27 20 17 18 7 19`
- **0-based column read order:** `[9, 16, 18, 4, 7, 20, 25, 0, 6, 10, 19, 5, 15, 2, 12, 17, 23, 24, 26, 22, 1, 3, 13, 11, 14, 8, 21]`
- **Transcription discovery:** The trailing `m.` in `nonho dadai terng m. 166` is the **166th ciphertext letter `M`** (last column `TERNGM`, supplying the `M` of `EBERMAIER`), not an abbreviation; the blotted 6th letter `s` in `htunis` really is superfluous.

## 3. Verbatim Ciphertext, Raw Unedited Output & Reading
- **Verbatim 166-letter ciphertext:**
  `HILCHTISESUTLEUOTBSASNEBIRWRIMMSKOARLTKAMRANEMTRUEENEWRSETMTTAISLRERBADNENUGHAADNHRIULOCRCGLAWAKFCCIBAOIRSILNEIRAMIDBSIIVANICEEZAAHTUNIALSAIENKSPRIEOANONHODADAITERNGM`
- **Raw unedited decryption (`166/166 = 100.0%` forward re-encryption):**
  `ANDASREIOHSKOLONIALAMTBCRLININHABERDIESCSAUSWEISESISTRECHTSANWALTPRANGEAUSKRIBIKAMERUNDERDCMRCIOHSKOLONIALAMTEINENWIAHTIGENAUFTRAGVONMIRZUIBERMITTELNHATCBERMAIERDUALA`
- **Cursive transcription slips (`9` single-letter slips):** `5× e->c` (`BCRLIN`, `DIESCS`, `DCM`, `RCIOHS`, `CBERMAIER`), `2× c->o` (`REIOHS`, `RCIOHS`), `1× c->a` (`WIAHTIGEN`), `1× u/ü->i` (`IBERMITTELN`).
- **Editorial German:** *An das Reichskolonialamt, Berlin. Inhaber dieses Ausweises ist Rechtsanwalt Prange aus Kribi, Kamerun, der dem Reichskolonialamt einen wichtigen Auftrag von mir zu übermitteln hat. Ebermaier, Duala.*
- **English Translation:** *To the Imperial Colonial Office, Berlin. The bearer of this credential is attorney [Kurt] Prange from Kribi, Cameroon, who has an important mission from me to convey to the Imperial Colonial Office. Ebermaier, Duala.*
- **Standalone verifier:** `python 02_historical_cryptanalysis/wwi_ciphers_wave6/verify_standalone.py`
