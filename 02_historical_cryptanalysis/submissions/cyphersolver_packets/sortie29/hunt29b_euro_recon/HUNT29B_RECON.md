# Sortie 29 / Track 29B — 1550–1790 European Spy & Court Intrigue Recon

**Date:** 2026-12-21  
**#1 Nomination:** **`catinat1702` (`Cat #354`, `Cryptoole XX1702-1`)** — *Marshal Nicolas de Catinat, 15 Sept 1702, camp of "Ingleshem" (Lingolsheim), War of the Spanish Succession* (`Aargauer Kantonsbibliothek, Zurlauben archive, Acta Helvetica AH 167 [prob.], f. 238`)

## 1. Why `catinat1702` (`Cat #354`) Wins Track 29B

- **Gate 1 (live space-encoded `gh api`):** **`0` open PRs, `0` solutions** (`catinat1702` returns only 1 unrelated closed `#594` `feuquieres` verification).
- **Verified ciphertext stats (recomputed from downloaded `_ia/catinat1702_tokens.json`):**
  - **`N = 591`** numeric groups (`3–464`), **`S = 185`**, **`N/S = 3.19`**, **`IC = 0.00867`**, **`63`** singletons, **`252` (`42.6%`) `<= 99`**.
  - **Top 10:** `50 (18), 28 (17), 13 (15), 22 (14), 30 (12), 84 (11), 393 (10), 14 (10), 291 (9), 277 (9)`.
  - **Confirmed repeat-anchored homophones:** `10=17`, `22=277`, `101=350`.
  - **Top bigrams/trigrams:** `41 269 (5×)`, `50 84 (4×)`, `13 101 (4×)`, `183 284 13 (3×)`, `41 269 17 (3×)`.
- **Fresh attack vectors for Desk 2 (NOT yet tried in `NOTES.md`):**
  1. Test **`targets/luxembourg1710`** and **`#2665` (Torcy → d'Huxelles & Polignac, 1710)** keys against `catinat1702` (`NOTES.md` only ruled out `feuquieres` 1690, Tomokiyo 1690/93/8B/10, d'Usson, Grand Chiffre 1691).
  2. Collapse confirmed homophones (`10=17`, `22=277`, `101=350`) and test Rossignol-family two-tier partitioning (`1–99` alphabetical/syllabic run vs `100–464` nomenclator) using **`emf_24`**.
  3. Cross-check Vault *Mémoires militaires* II (`mmoiresmilitai02vauluoft`, Archive.org `HTTP 200`) day-by-day context cribs (`Landau, Melac, Strasbourg, Eckbolsheim, Ulm, Baviere, Electeur, Luttens, Schaffhausen, Arco, Ricous, Villars, Huningue, Bade, roi des Romains`).

## 2. Precision Browser-Assist Queue (`[need-browser]`)

1. **`catinat1702` (`Cat #354`) — Google Books `BUT_hUwNO3UC`** (*Mémoires et correspondance de Catinat*, 1819, t. III — letters dated **14–16 Sept 1702**):  
   `https://books.google.com/books?id=BUT_hUwNO3UC`  
   *Why:* Consent wall blocks scripts; checking 14–16 Sept 1702 for a printed clear copy or minute could unlock all 591 figures of `XX1702-1`.
2. **`Cat #2737` (`Duke of Monteleon`, Spanish embassy Paris → Don Pedro de Toledo, 1617) — Gallica `BnF Français 3659`, no. 24, fol. 48:**  
   `https://gallica.bnf.fr/ark:/12148/btv1b9059321p`  
   *Why:* **`0` exact GH hits, `0` PRs/solutions**. Single `full image` JPEG of `fol. 48` enables pixel transcription and testing against 1617 Spanish diplomatic keys.
3. **`Cat #4014` (`Thomas Morgan`, Mary Stuart's agent in Brussels, Feb 1589) — BHO `CSP Foreign` vol. 23, pp. 103–119:**  
   `https://www.british-history.ac.uk/cal-state-papers/foreign/vol23/pp103-119`  
   *Why:* **`0` exact GH hits**. Confirm Feb 15 entry (`Flanders V, ff. 9, 12, 14`) and check whether BHO italics preserve partial deciphers.

## 3. Screened & Excluded (10 Live Checks)

Excluded: `sperling1678/1679` (`#1567/#1569/#2325/#2349`), `casimir1631` (`#1574/#2909`), `lasocki1771` (`#1903/#2786`), `chemnitz1631` (PR `#1679/#2174`, `94.4%`), `camerarius1630` (PR `#1769`, mostly glossed), `hopken1735–1740` (in `targets/`), `villars/polignac/geertruidenberg` (`#2665/#1233`), `#1637` (`#2329`), `#4707` (CORSAR `HTTP 500`), `#4647` (SSL error, not bypassed).

## 4. Downloaded Files (SHA-256)

4 verified files in `hunt29b_candidates.json`: `_ia/catinat1702_ciphertext.txt`, `_ia/catinat1702_tokens.json`, `_ia/catinat1702_NOTES.md`, `_ia/catinat1702_research_found.md`.
