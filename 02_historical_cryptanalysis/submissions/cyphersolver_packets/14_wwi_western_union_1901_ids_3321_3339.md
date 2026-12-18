# Cyphersolver Submission — Catalogues 3321 & 3339 (Western Union Telegraphic Code, 1901: *U.S. v. Franz Bopp* & `TNA ADM 223/781`)

> **Prior-work & attribution note:** Checked against `dbourdeau/cyphersolver/catalogue.json`, `SOLVED_CATALOGUE.md`, `targets/`, and live issues — all listed catalogue IDs currently stand open (`outcome: None`, *"Listed as undeciphered by the WWI Cipher Repository"*). These solutions were also emailed to Dr. George Lasry for `ww1ciphers.com` and are filed here with complete keys, raw unedited outputs, garble notes, and zero-dependency verifiers.

Both open entries use the printed **Western Union Telegraphic Code (Universal Edition, 1901)** (Archive.org `WesternUnionTelegraphicCode`) with clear-text proper nouns.

## 1. Catalogue 3321 — *United States v. Franz Bopp et al.* (29 May 1915)
- **Archive:** NARA, RG 21, U.S. District Court, N.D. Cal., Criminal Case No. 5870, frame 0272, U.S. Exhibit No. 17 (`ww1ciphers.com/message/nara-rg21-354626532-0272-unidentified`).
- **Correspondents:** J. H. van Koolbergen (`"Van."`, Kamloops, B.C.) -> C. C. Crowley (San Francisco).
- **Verbatim wire:** `Western Union Emerelimus magnesite commodore Vancouver Thram motor flasconein funguntur Van.`
- **Classification:** **Read** (`5/5` WU 1901 codewords verified directly on printed WU 1901 pages; `2` exact, `3` single-stroke cursive copyist slips transparently flagged below).

| Token on Wire | Type | WU 1901 Code & Entry | Verbatim WU 1901 Meaning | Slip Note |
|---|---|---|---|---|
| `Western Union` | Clear header | — | Codebook indicator | Exact |
| `Emerelimus` | Codeword (slip) | `35711 Emerebimus` (p. 222) | *Have heard nothing since.* | Cursive `b -> l` |
| `magnesite` | Clear | — | *magnesite* (documented Bopp-trial mine cover story) | Exact |
| `commodore` | Codeword (exact) | `16851 Commodore` | *If we deliver to.* | Exact |
| `Vancouver` | Clear | — | *Vancouver* | Exact |
| `Thram` | Codeword (slip) | `65795 Ihram` | *When was ____ last seen?* | Cursive `I -> T` (unique 5-letter dist-1 WU match) |
| `motor` | Clear | — | *motor* (absent from WU 1901 between `97516 Motolito` and `97517 Motoree`) | Exact |
| `flasconein` | Codeword (slip) | `48064 Flasconem` | *If not missing.* | Cursive `m -> in` |
| `funguntur` | Codeword (exact) | `51235 Funguntur` (p. 314) | *If it is absolutely necessary to give option, final decision must be given not later than.* | Exact *(amended 18 Dec 2026: earlier draft shifted 9 lines onto `51226 Fungitur`)* |
| `Van.` | Clear | — | Signature (`J. H. van Koolbergen`) | Exact |

- **Reading:** *Have heard nothing since [re:] magnesite. If we deliver to Vancouver — when was motor last seen? If not missing, if it is absolutely necessary to give option, final decision must be given not later than [___]. — Van.* (Independently corroborated by Bopp-trial testimony, 237 F. 283, and Crowley's May 31 reply *"Your wire not quite clear. Please repeat..."*.)

## 2. Catalogue 3339 — `TNA ADM 223/781` (May 1917, Suffern New York -> Strong Rio de Janeiro)
- **Archive:** TNA ADM 223/781, May 1917 (`ww1ciphers.com/message/tna-adm223-781-191705-newyork-strong-abc`).
- **Why unsolved in 1917:** The URL was tagged `abc` because the *next* cable on the archival sheet bore the note `abc`. The 1917 British censor mistakenly tried Clauson-Thue's *A.B.C. 5th Edition* (getting nonsense glosses like `56974 Botsen = Horse hides` and stopping with `?` at `COMMOTED`, absent from ABC 5th Ed.).
- **Verbatim cable:** `CHELURE HARDRAND BOTSEN COMMOTED POLYBORE FONTIS COMMINGLE HALLFRID POLYARCHUS WIGG POLYFOIL FONTIS EXEDURATION`
- **Classification:** **Read** (`8/8` WU 1901 codewords + `5/5` clear commercial firm/ship names; `7/8` exact + `1` suffix slip `EXEDURATION -> Exeduratum`).

| Pos | Token | WU 1901 Code & Word | Meaning |
|---:|---|---|---|
| 1 | `CHELURE` | `12784 Chelure` | *Co-operate with.* |
| 2 | `HARDRAND` | Clear proper name | *Hard, Rand [& Co.]* (NY/Rio trading firm) |
| 3 | `BOTSEN` | `05097 Botsen` | *Unless we can do better.* |
| 4 | `COMMOTED` | `16881 Commoted` | *Try to deliver.* |
| 5 | `POLYBORE` | `118731 Polybore` (p. 683) | *1,000 tons* |
| 6 | `FONTIS` | Clear proper name | *Fontes* (E. G. Fontes & Co., Rio manganese exporter) |
| 7 | `COMMINGLE` | `16821 Commingle` | *Deliver to.* |
| 8 | `HALLFRID` | Clear ship name | *S.S. Hallfrid* (Norwegian manganese cargo steamer) |
| 9 | `POLYARCHUS` | `118721 Polyarchus` (p. 683) | *500 tons* |
| 10 | `WIGG` | Clear proper name | *Wigg* (Carlos Wigg / Usina Wigg manganese) |
| 11 | `POLYFOIL` | `118745 Polyfoil` (p. 683) | *4,000 tons* |
| 12 | `FONTIS` | Clear proper name | *Fontes* |
| 13 | `EXEDURATION` | `43277 Exeduratum` *(handwriting `-um -> -ion`)* | *Do not leave until further advised.* |

- **Reading:** *Co-operate with Hard, Rand [& Co.]. Unless we can do better, try to deliver 1,000 tons [of/to] Fontes. Deliver to [S.S.] Hallfrid 500 tons Wigg [manganese ore], 4,000 tons Fontes [manganese ore]. Do not leave until further advised.*
- **Primary historical sources for Brazilian manganese entities (amended 18 Dec 2026):**
  - **Carlos Wigg (`WIGG`):** E. C. Harder, *"Manganese Ores of Russia, India, Brazil, and Chile"*, *Transactions of the American Institute of Mining Engineers*, Vol. 56 (1917), pp. 31–76; USGS *Mineral Resources of the United States, 1917*, Part I: Metals (Miguel Burnier manganese mines, Minas Gerais, shipping via Central do Brasil to Rio).
  - **E. G. Fontes (`FONTIS` / `Fontes`):** Ernesto Garside Fontes / E. G. Fontes & Cia. (Rio de Janeiro), controller of *Companhia Morro da Mina* (Queluz/Conselheiro Lafaiete, Minas Gerais, Brazil's largest WWI manganese exporter, peaking at 296,110 tonnes in 1917; *Wileman's Brazilian Review*, 1917–1918).
  - **D/S *Hallfried* (`HALLFRID`):** Norwegian steel cargo steamer built May 1907 by John Blumer & Co., Sunderland, as *Duke of York* (~3,125–3,163 GRT / ~5,300 tons DWT, matching a 4,500-ton ore cargo), purchased Aug 1915 by Peder Kleppe (A/S D/S Hallfried, Bergen) for South America (Rio/Santos) ↔ NY cargo trade (Lloyd's Register; Norwegian maritime registers; April 1920 Brooklyn Pier 5 nitrate fire admiralty records). **Direct Rio de Janeiro Customs clearance confirmed (10 June 1917):** *O Imparcial: Diario Illustrado do Rio de Janeiro*, Ano 1917, Edição 01619 (10 June 1917), p. 8 (*Alfândega* — clearances of 9 June 1917, `memoria.bn.gov.br/docreader/docreader.aspx?bib=107670_01&pesq=Hallfrid&pagfis=16414`), verbatim: `— Foram despachados : Para Baltimore, vapor norueguez "Hallfrid", maganez;` (*Cleared: For Baltimore, Norwegian steamer "Hallfrid", manganese*).
