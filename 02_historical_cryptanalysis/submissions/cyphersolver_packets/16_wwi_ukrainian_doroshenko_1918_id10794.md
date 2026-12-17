# Cyphersolver Submission — Catalogue 10794 (Ukrainian Kiev No. 2068, Doroshenko -> Shulhyn, 10/14 October 1918)

> **Prior-work & attribution note:** Checked against `dbourdeau/cyphersolver/catalogue.json`, `SOLVED_CATALOGUE.md`, `targets/`, and live issues — all listed catalogue IDs currently stand open (`outcome: None`, *"Listed as undeciphered by the WWI Cipher Repository"*). These solutions were also emailed to Dr. George Lasry for `ww1ciphers.com` and are filed here with complete keys, raw unedited outputs, garble notes, and zero-dependency verifiers.

## 1. Document
- **Catalogue ID:** `10794`
- **Archive:** PAAA RZ 201/14384, image 100, Kiev No. 2068, October 1918 (`ww1ciphers.com/message/paaa-rz201-14384-img100-ukrainian`)
- **Classification:** **Read** (`102/103` verbatim pairs exact; `1` single-digit transmission garble at pos 34 `92 -> 22`).

## 2. Cipher System & Exact Key
- **System:** Period-10 numeric Vigenère subtraction over the 32-letter Ukrainian Cyrillic alphabet (`01..32`, 2 letters per 4-digit group):
  `C_i = ((P_i - K_(i mod 10)) mod 32) + 1`  <=>  `P_i = ((C_i - 1 + K_(i mod 10) - 1) mod 32) + 1`
- **32-letter alphabet (`01..32`):** `АБВГДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ`
- **Exact Keyword (Period 10):** **`ОЛЕКСАНДЕР`** *(first name of recipient Oleksander Shulhyn, Ukrainian envoy in Sofia)*
- **1-based key values `K_0..9`:** `[18, 15, 6, 14, 21, 1, 17, 5, 6, 20]`

## 3. Verbatim Ciphertext, Raw Unedited Output & Reading
- **Verbatim 103 pairs (pos 34 [0-based] `92` is a single-digit garble for `22` = `И`):**
  `3028 2320 2522 2217 2530 1602 0608 0611 2717 1714 0319 0809 1821 1401 1316 2623 2809 9221 1414 3232 0324 3208 0201 1913 0527 2621 2804 0201 0118 0526 0821 0724 2918 1202 1230 1523 1204 1321 0129 2314 0204 2129 0612 1617 1701 0122 1304 1814 0616 2828 1303 28`
- **Raw unedited decryption (`102/103` verbatim, `103/103` with `92 -> 22`):**
  `ЛИШАЙТЕСЬНАМІСЦІІСТАРАЙТЕСЬДОВІДАТ?СЬОДПРЕДСТАВНИКІВАНТАНТИЙХВЇДНОШЕННЯДННАСНАШАПОЦИЦЇЯСТРОГОНЕКТРАЛЬНА`
- **Minor transmission slips flagged transparently:** pos 34 `92` (`?` -> `И`), `ЙХ` (`ЇХ`), `ВЇДНОШЕННЯ` (`ВІДНОШЕННЯ`), `ДН` (`ДО`), `ПОЦИЦЇЯ` (`ПОЗИЦІЯ`), `НЕКТРАЛЬНА` (`НЕЙТРАЛЬНА`).
- **Editorial 1918 Ukrainian:** *Лишайтесь на місці і старайтесь довідатись од представників Антанти їх відношення до нас. Наша позиція строго нейтральна.*
- **English Translation:** *Remain at your post and try to find out from the representatives of the Entente their attitude towards us. Our position is strictly neutral.*
- **Standalone verifier:** `python 02_historical_cryptanalysis/wwi_ciphers_wave6/verify_standalone.py`
