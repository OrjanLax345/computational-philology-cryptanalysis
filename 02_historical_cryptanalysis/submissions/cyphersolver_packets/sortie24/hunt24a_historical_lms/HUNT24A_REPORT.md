# Sortie 24 / Hunt 24A — Early-Modern (1550–1830) Historical Language Models

**Desk:** `desk1-yservice` (Desk 1 — Y-Service & Corpus Builder)  
**Date:** 2026-12-21  
**Target Engine:** `homophonic_forge` (`@desk2-crypt`, Hunt 24C — RX 5700 XT Vulkan `int8` L1/L2 + 24t Rust `f32` quadgrams)

---

## 1. Summary

Built and mechanically verified **9 authentic early-modern (1550–1830) language models** (`27` binary files total) from **46 strictly language-verified Project Gutenberg classics** (selected via official `pg_catalog.csv`; **1** low-purity text, `#28233` *Principia Mathematica*, automatically rejected by stopword purity filtering because math/English front-matter pushed `en=0.041 > la=0.037`).

- **All 9 profiles** fit the exact Sortie 20A RDNA 1 L1/L2 binary layout (`26`-indexed `A..Z`, `*_24` profiles fold `J->I` and `V->U` so one shader runs both 24- and 26-letter alphabets).
- **Quantization:** Every `tg_i8` (`17,576 B`) achieves **`RMSE = 0.00220–0.00351`** (far under the `0.005` gate!).
- **Anti-leakage:** `0/5` William Davison 1584 (`CottonMSDavison`) plaintext probes present in English streams; `Language:` header + stopword purity checks passed `46/46` accepted texts.
- **Cross-language test:** **6/6** unseen diplomatic-style probe sentences scored `#1` under their own LM by **`+0.59 to +1.12 log10/quadgram`** over the runner-up!

---

## 2. Profile & Binary Quantization Table

| Profile | Lang | Alpha | Books | Compact Chars | `bg_f32` (B) | `tg_i8` (B) | `tg_i8` `scale` | `tg_i8` `offset` | `tg_i8` RMSE | `qg_f32` (B) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`eme_24`** | EN (1550–1670) | 24 (`I=J,U=V`) | 6 | 1,756,619 | 2,704 | 17,576 | `0.017504` | `-3.828324` | **0.00316** | 1,827,904 |
| **`en_26`** | EN (1550–1820) | 26 | 11 | 4,188,330 | 2,704 | 17,576 | `0.017265` | `-3.858881` | **0.00307** | 1,827,904 |
| **`emf_24`** | FR | 24 (`I=J,U=V`) | 7 | 4,011,132 | 2,704 | 17,576 | `0.015767` | `-4.050666` | **0.00258** | 1,827,904 |
| **`fr_26`** | FR | 26 | 7 | 4,011,132 | 2,704 | 17,576 | `0.015767` | `-4.050708` | **0.00280** | 1,827,904 |
| **`la_24`** | LA | 24 (`I=J,U=V`) | 7 | 2,059,405 | 2,704 | 17,576 | `0.014734` | `-4.182926` | **0.00220** | 1,827,904 |
| **`emg_26`** | DE | 26 (`Ä→AE..ß→SS`) | 8 | 1,587,511 | 2,704 | 17,576 | `0.016585` | `-3.945903` | **0.00351** | 1,827,904 |
| **`emi_24`** | IT | 24 (`I=J,U=V`) | 7 | 4,245,378 | 2,704 | 17,576 | `0.015718` | `-4.056932` | **0.00261** | 1,827,904 |
| **`it_26`** | IT | 26 | 7 | 4,245,378 | 2,704 | 17,576 | `0.015718` | `-4.056932` | **0.00287** | 1,827,904 |
| **`ems_26`** | ES | 26 (`Ñ→N`) | 6 | 3,501,331 | 2,704 | 17,576 | `0.016662` | `-3.936034` | **0.00281** | 1,827,904 |

*(Exact full-precision `scale`, `offset`, `min_f32`, `max_f32`, and SHA-256 digests live in [HUNT24A_MANIFEST.json](HUNT24A_MANIFEST.json). Dequant formula: `f32_hat = int8(q) * scale + offset`. Smoothing: `noise_eps = 0.015`, `floor_prob = 1e-7`, `log10(P)`.)*

---

## 3. Verified Source Texts (46 Accepted, 1 Auto-Rejected)

- **`en_eme` (6):** Francis Bacon *Essays* (`#575`) & *New Atlantis* (`#2434`), Philip Sidney *Defence of Poesie* (`#1962`), Walter Raleigh *Discovery of Guiana* (`#2272`), Thomas Hobbes *Leviathan* (`#3207`), Richard Hakluyt *Voyages* (`#3482`).
- **`en_mod` (5, combined with `en_eme` → `en_26`):** Daniel Defoe *Journal of the Plague Year* (`#376`) & *Robinson Crusoe* (`#521`), Jonathan Swift *Gulliver's Travels* (`#829`), Jane Austen *Pride and Prejudice* (`#1342`) & *Sense and Sensibility* (`#161`).
- **`fr` (7):** Michel de Montaigne *Essais* I–II (`#48529`, `#49168`), René Descartes *Discours de la méthode* (`#13846`), Molière *L'Avare* (`#6318`), Voltaire *Zadig* (`#4647`) & *Candide* (`#4650`), Jean-Jacques Rousseau *Les Rêveries* (`#65434`).
- **`la` (7):** Julius Caesar *DBG* I–IV (`#218`) & V–VIII (`#18837`), Cicero *Orations* (`#226`), Augustine *Confessiones* (`#33849`), Desiderius Erasmus *Encomium artis medicae* (`#16561`), Jean Bodin *Colloquium heptaplomeres* (`#17859`), René Descartes *Meditationes* (`#23306`). *(Auto-rejected: `#28233` Newton Principia — `LOW_PURITY(sw=0.037, en=0.041)`.)*
- **`de` (8):** H. J. C. von Grimmelshausen *Simplicissimus* (`#55171`), J. W. von Goethe *Faust* I–II (`#2229`, `#2230`), Friedrich Schiller *Wallensteins Lager* (`#6518`) & *Wallensteins Tod* (`#6549`), G. E. Lessing *Laokoon* (`#6889`) & *Emilia Galotti* (`#9108`), Heinrich von Kleist *Penthesilea* (`#6648`).
- **`it` (7):** Niccolò Machiavelli *Mandragola / Clizia / Belfagor* (`#56498`), Ludovico Ariosto *Lettere* (`#57780`) & *Orlando Furioso* (`#3747`), Giovanni Boccaccio *Comento* (`#21424`), Alessandro Manzoni *I promessi sposi* I (`#45334`), J.-C.-L. Sismondi *Storia delle repubbliche italiane* I (`#43689`), Carlo Botta *Storia della Guerra* I (`#42846`).
- **`es` (6):** *Lazarillo de Tormes* (`#320`), Miguel de Cervantes *Don Quijote* (`#2000`) & *Novelas ejemplares* (`#61202`), Francisco de Quevedo *El Buscón* (`#32315`) & *Los Sueños* I (`#65999`), Baltasar Gracián *El criticón* I (`#62691`).

---

## 4. Cross-Language Discrimination Test (`qg_f32`)

| Probe | Winner | `en_26` | `fr_26` | `la_24` | `emg_26` | `it_26` | `ems_26` | Margin |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `en_26` | **`en_26`** | **-4.0016** | -4.9270 | -5.2670 | -4.9824 | -5.0848 | -5.4940 | `+0.9254` |
| `fr_26` | **`fr_26`** | -5.1775 | **-3.9493** | -5.2290 | -5.3299 | -5.0706 | -5.4683 | `+1.1213` |
| `la_24` | **`la_24`** | -5.1438 | -4.9423 | **-4.0313** | -5.3297 | -4.9734 | -5.2588 | `+0.9110` |
| `emg_26` | **`emg_26`** | -5.0049 | -5.2730 | -5.3206 | **-3.9037** | -5.4234 | -5.5221 | `+1.1012` |
| `it_26` | **`it_26`** | -4.7531 | -4.5409 | -4.4616 | -4.9429 | **-3.8753** | -4.4926 | `+0.5863` |
| `ems_26` | **`ems_26`** | -5.3596 | -5.2006 | -4.8864 | -5.5162 | -4.6508 | **-4.0432** | `+0.6076` |

---

## 5. Verification

Run `python verify_hunt24a.py` in this directory (checks all 27 binary files' exact sizes & SHA-256 digests, `tg_i8` RMSE `< 0.005`, `J`/`V` folding on all `*_24` profiles, cross-language winners, and zero forbidden/local-path strings).
