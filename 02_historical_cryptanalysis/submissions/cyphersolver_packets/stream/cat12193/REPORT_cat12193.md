# Cat #12193 — German Legation Havana to Mexico, Chile, and Peru (29 and 31 March 1917)

- **License:** MIT License (`LICENSE`) — Copyright (c) 2026 Google Gemini (via Google Antigravity)
- **Verdict:** `FULL_BREAK` (independent archival verification of an **already-published external solution**; archive mirror only, no novelty claim)
- **Prior Solution Credit:** **George Lasry**, *The WWI Cipher Repository* (`ww1ciphers.com`, October 2026):
  - `https://www.ww1ciphers.com/message/nara-rg59-m336-r44-0029-1-vb`
  - `https://www.ww1ciphers.com/message/nara-rg59-m336-r44-0029-2-vb`
  - `https://www.ww1ciphers.com/message/nara-rg59-m336-r44-0029-3-vb`
- **Shelfmark:** NARA RG 59, Central Decimal File 1910–29, `862.202/3a` (State Department telegram 4655 to London, 9 April 1917, 1 p.m.) and `862.202/7` (London telegram 6010, Ambassador Walter Hines Page, 16 April 1917, 8 p.m., rec'd 10:30 p.m.), microfilm M336, roll 44, frames `0029` and `0033`.
- **Cipher System:** German naval **Verkehrsbuch (VB)** superenciphered with the **Default slider** at key **`x718x`** (enciphers digits 2, 3, and 4; digits 1 and 5 pass unchanged).

## Primary Sources & SHA-256

| File | Bytes | SHA-256 | URL |
| --- | ---: | --- | --- |
| `M336-044-0029.jpg` | 2226599 | `64b052d3a6be3b31e599fa055c75672ff3eff771af07347ee5152bc3067becff` | https://catalog.archives.gov/medialz/dc-metro/rg-064/537445615/M336/M336-044/M336-044-0029.jpg |
| `M336-044-0033.jpg` | 2063336 | `986d0c15e21a402d2ac5e896d36ec30f35d05a2fcac94ff51ef76acc1f228dc3` | https://catalog.archives.gov/medialz/dc-metro/rg-064/537445615/M336/M336-044/M336-044-0033.jpg |

## Neighboring Frame Sweep (M336 roll 44, frames 0026–0035)

- `0026` (`862.202/2`): fragment ending "...ther information as it arrives will be transmitted to you."
- `0027`–`0028` (`862.202/3`), `0031`–`0032` (`862.202/5`): correspondence locating Jules Ballin in Zurich.
- **`0029` (`862.202/3a`)**: State Department telegram 4655 (9 April 1917) forwarding the three Havana 5-digit messages to London.
- `0030` (`862.202/4`): cross-reference note to `138./448a` (espionage passports).
- **`0033` (`862.202/7`)**: Page's reply (`6010`, 16 April 1917): *"Messages must be in another code for they cannot be deciphered here. Would it not be possible to assist the German Minister to lose the book before he leaves Havana."*
- `0034`–`0035` (`862.202/8`): Stovall (Berne) / Paris correspondence on invisible writing.

## Default Slider Key `x718x`

| Original digit | New 2nd digit | New 3rd digit | New 4th digit |
| :---: | :---: | :---: | :---: |
| 0 | 7 | 1 | 8 |
| 1 | 0 | 9 | 3 |
| 2 | 9 | 4 | 4 |
| 3 | 2 | 6 | 6 |
| 4 | 6 | 2 | 5 |
| 5 | 3 | 7 | 2 |
| 6 | 5 | 3 | 7 |
| 7 | 8 | 5 | 1 |
| 8 | 1 | 0 | 9 |
| 9 | 4 | 8 | 0 |

Because digits 1 and 5 are unslid, identical 4-digit prefixes in the ciphertext (`1240x`, `3424x`, `3688x`, `4300x`, `6185x`, `6780x`, `6803x` — **7** distinct multi-value prefix collisions among 79 groups) map to adjacent entries in the same 10-row VB block.

## Verbatim Ink Transcription & Verified Readings

Two typist strike-overs (5 overstruck `#` characters) appear on `M336-044-0029.jpg` and are excluded from the 79 numbered codegroups: one in message 1 line 2 between `52720` and `11698`, and one in message 2 line 3 between `21690` and `56226`. A short blacked-out word follows `To Mexico,` and another precedes `paragraph` at the end of message 1.

### cat12193-01 — To Mexico (25 codegroups)

- **Verbatim NARA ink:** `32811 43122 61857 49918 21216 21690 52688 68340 67808 68054 41416 31521 43822 13134 56653 52720 11698 55575 34163 44654 67866 12403 63960 77154 34244`
- **German (normalized):** Betreffend Herrn: Er wird gegebenenfalls Absatz 1 mündlich vervollständigen; voraussichtlich kommt er indessen gar nicht nach Mexiko. Eine Kriegserklärung seitens Kubas ist umgehend zu erwähnen.
- **English translation (via published solution):** Regarding the gentleman: he will, if necessary, supplement paragraph 1 orally; however, he will probably not come to Mexico at all. Any declaration of war by Cuba is to be mentioned immediately.
### cat12193-02 — To Chile (27 codegroups)

- **Verbatim NARA ink:** `63326 35421 50342 60274 23185 64551 18414 19029 11868 67051 55515 12405 64264 44654 34189 61853 68222 43008 36889 56362 21690 56226 52720 18865 49227 77154 57901`
- **German (normalized):** Unter der Mannschaft sollen zur Zeit keine Chilenen sein. Kuba will den Kriegszustand erklären. Ich werde versuchen, Ihren Brief Nr. 1 noch nach Madrid gelangen zu lassen.
- **English translation (via published solution):** There are reportedly no Chileans among the crew at present. Cuba intends to declare a state of war. I shall try to have your letter No. 1 reach Madrid.
### cat12193-03 — To Peru (27 codegroups)

- **Verbatim NARA ink:** `61853 66646 68038 18922 10623 77154 34247 12724 34163 44654 56226 68222 43001 36649 38394 36881 38854 67803 68035 50847 18865 39250 68035 20032 49086 56624 31838`
- **German (normalized):** Ich werde trotz der von Kuba zu erwartenden Kriegserklärung noch versuchen, Ihre bisher eingegangenen Briefe einschließlich der Sendung vom 19. März über Madrid zu befördern. Vom Schweizer Gesandten nichts erhalten.
- **English translation (via published solution):** Despite Cuba's anticipated declaration of war, I shall still try to forward via Madrid the letters received from you so far, including the dispatch of 19 March. Nothing received from the Swiss minister.

## Witness Discrepancies & Typist / Transmission Slips

Direct 3× native-resolution inspection of `M336-044-0029.jpg` confirms the two emendations flagged in the published edition:

1. **`cat12193-01` pos 9 (To Mexico, line 1 end):** raw ink unmistakably reads **`67808`** (`60998` after slider); published edition uses **`67806`** (`60996` = *setze ein Semikolon*). Also note pos 25 reads `34244` (`39424` = *habe erwähnt (daß)*), where `34242` (*erwähnen*) fits the infinitive.
2. **`cat12193-02` pos 7 (To Chile, line 1):** raw ink reads **`18414`** (`17274` after slider), matching TNA ADM 223/781; published edition uses **`48414`** (`47274` = *kein*).
3. **Probable single-digit transmission slips in `cat12193-02` (raw ink preserved verbatim):** pos 4 `60274` (context expects `60277` *sollen*), pos 12 `12405` (expects `12403` *Cuba I.*), pos 18 `43008` (expects `43001` *Ihr*), pos 19 `36889` (`34909` = `506`, expects `36881` *Brief, brieflich*).
4. **ADM 223/781 comparison noted by `ww1ciphers.com`:** in `cat12193-01`, NARA reads `21690` (pos 6) and `55575` (pos 18), cleanly confirmed on the scan (whereas ADM 223/781 reads `21619` and `55375`).

Full per-token alignment is recorded in `cat12193_tokens.tsv` and replayed deterministically by `replay_cat12193.py` (`79/79` raw and emended slider round-trips).

## Reproducibility

```bash
python -B verify_cat12193.py
```

All 79 codegroup tokens, slider inversions, and local source SHA-256 digests (when `_ia/` is present) are verified without network access.
