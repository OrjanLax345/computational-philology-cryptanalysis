# Sortie 35B — 1864 Polish January Uprising: Michał Mrozowicki's Danubian Copybook (`Cat #4646` + Corpus Expansion)

> **STAGED ARCHIVE-ONLY (`archive_mirror_only`)** — Honest negative decipherment result with a major corpus expansion (2 → 7 documents, 3 → 9 cipher strings, 35 → 84 tokens), two-system separation, cross-document bigram proof, and a new crib link (`Pan Mikołaj Br.`). No plaintext break is claimed, no upstream issues/PRs are drafted, and no images are redistributed.

## 1. Verdict & Scope

- **Verdict:** `UNSOLVED_NEGATIVE_RESULT_WITH_CORPUS_EXPANSION` (`plaintext_break_claimed: false`)
- **Primary Target:** Catalogue `#4646` (`Ossolineum Rkps 17909/II`, items `N. 64` [20 Feb 1864, printed p. 1649] and `N. 117 'Do Panny Tekli'` [10 Dec 1863?, ms. p. 94 / printed p. 1685]), edited in Małgorzata J. Willaume & Małgorzata Nossowska, *Res Historica* 57 (2024), pp. 1637–1729 (`mrozowicki_article.pdf`, 93 pp.).
- **Gate-1 Check (`dbourdeau/cyphersolver`):** Live queries `Mrozowicki`, `4646`, `17909`, `Tekli`, and `16915` returned **0** solution issues or PRs. Prior repo sweep credit: `research/sweep_2026-12-07_500_poland_uprising/` (`README.md` & `candidates.json`) correctly scoped `#4646` to `N. 64` and `N. 117` only and flagged Krawczyk's c. 1850 specimens as non-matching.
- **Part I & Krawczyk Audit:**
  - *Res Historica* 56 (2023), Part I (`mrozowicki_part1.pdf`, 68 pp., 18 Jun 1863–20 Jan 1864): **0** numeric cipher strings found (only lexical `klucz*` hits such as *kluczowe*, *kluczył*).
  - Paweł Krawczyk, *Szyfry Misji Agencji Wschodniej* (`krawczyk_szyfry.pdf`, 8 pp.): documents c. 1850 Czartoryski plus-pair codebook (`3+26`, `6+32`), Polish orthographic dictionary code (`z+a`), and graphic homophonic grid (`ZDECYFROWAŁ`, `CHRZANOWSKI`) — all structurally distinct from both systems in Mrozowicki's 1864 copybook.

## 2. Corpus Expansion (2 → 7 Documents, 3 → 9 Cipher Strings)

Scanning all 93 pages of *Res Historica* 57 (2024) uncovered **6 additional numeric cipher strings across 5 additional documents** (`N. 74`, `N. 81`, `N. 96`, `N. 105`, `N. 177`) omitted from `Cat #4646`, separating the copybook into **two distinct cipher systems** *(note: editors' intro on printed p. 1647 cites `106`, but the cipher appears at the foot of **`N. 105`** just above `N. 106` on p. 1680)*:

### System A — Roman-Numeral 4-Table / 4-Line Cipher (`(I)–(IV)`, `N = 41` tokens, `33` unique, range `1..32`)

| ID | Document (`Res Historica` 57) | Date | In `#4646` | Printed Cipher | Surrounding Context |
|---|---|---|---|---|---|
| `N105_p44` | `N. 105` (p. 1680, PDF p. 44) | 3 Apr 1864 | **NEW** | `(I) 24.15.25.19.1.2.19.11. (II) 22.10` | `Obywatela [cipher] osobiście nie znam...` |
| `N117a_p49` | `N. 117` (ms. p. 94, p. 1685, PDF p. 49) | 10 Dec [1863?] | Yes | `9.5.6(II)1.5.(IV)13.9(II)3.(I)1` | `najstarszy Dragoman Jego [cipher]` *(leading `9.5.6` modeled as implicit `(I)`)* |
| `N117b_p49` | `N. 117` (ms. p. 94, p. 1685, PDF p. 49) | 10 Dec [1863?] | Yes | `(I)8.25.(III)1.2.3(IV)30.31(III)10` | `il a fait malade de deux? [cipher] i tych słabych oddał` |
| `N177a_p80` | `N. 177` (p. 1716, PDF p. 80) | 29 May 1864* | **NEW** | `(III)4.14 (IV)9.13.10.32` | `żądany agent w mieście [cipher] jest już umieszczony` |
| `N177b_p80` | `N. 177` (p. 1716, PDF p. 80) | 29 May 1864* | **NEW** | `(II)18.(I)15.23.6.4(II)21.3.11` | `ani ja ani Mikołaj [cipher] niewiemy` (**NEW crib:** p. 78 names **`Pan Mikołaj Br.`** → **`BR...`**!) |

*\*Date inferred from adjacent `N. 178` (29 May 1864).*

### System B — Plain Dot-Delimited Numeric Cipher (No Roman Markers, `N = 39` raw ints / `43` split tokens, `23` unique)

| ID | Document (`Res Historica` 57) | Date | In `#4646` | Printed Cipher | Surrounding Context |
|---|---|---|---|---|---|
| `N64_p13` | `N. 64` (p. 1649, PDF p. 13) | 20 Feb 1864 | Yes | `9.746.2.11-24.1.23.27.12- 8.9.5.57.11.19. 116.31.83` | `podejmował się Pannie Teresie [cipher]` |
| `N74_p19` | `N. 74`, signed `Isaak` (p. 1655, PDF p. 19) | 5 Aug [1864?] | **NEW** | `24.23.46.15.9.5.4.13.60.2.` | `w Bordeaux pod adresem [cipher] employé du telegraphe` |
| `N81_p24` | `N. 81`, *Dodatek do Stambułu* (p. 1660, PDF p. 24) | 11 Mar 1864 | **NEW** | `31.29.19.9.1` | `Polecenia względem [cipher] do dzieci Emilii qui demeurent en été` |
| `N96_p36` | `N. 96` (p. 1672, PDF p. 36) | 26 Mar 1864 | **NEW** | `46.15.31.b.4.50.23.iski` | `bo Obywatel [cipher] skompromitowany` *(printed `b` likely cursive `6`; clear Polish suffix `-iski`)* |

## 3. Structural & Statistical Analysis

Monte Carlo null calibrations (`seed = 20261222`, `10,000` trials, reproducible via `replay_mrozowicki1864.py`):

- **System A (`(I)–(IV)`, `N = 41`, `uniq = 33`):**
  - `(I)`: `18` tokens, `13` unique, range `1..25`, `IC = 0.03268` (`p = 0.7385` vs. uniform `1..25`).
  - `(II)`: `9` tokens, `8` unique, range `1..22`, `IC = 0.02778`.
  - `(III)`: `6` tokens, `6` unique, range `1..14`, `IC = 0.00000`.
  - `(IV)`: `8` tokens, `6` unique, range `9..32`, `IC = 0.07143`.
  - Combined `IC = 0.00976` (`p = 0.6376` vs. `93` uniform slots).
  - Cross-document overlap proves all three documents (`N. 105`, `N. 117`, `N. 177`) share a **single** `(I)–(IV)` key: `(I)1` (`N105` & `N117a`), `(I)6` (`N117a` & `N177b`), `(I)15` (`N105` & `N177b`), `(I)25` (`N105` & `N117b`), `(II)3` (`N117a` & `N177b`), `(IV)9` & `(IV)13` (`N117a` & `N177a`, reversed!).
  - **New `BR` crib constraint (`N177b` ↔ PDF p. 78):** On p. 78 (18 Apr 1864), Mrozowicki writes about **`Pan Mikołaj Br.`**, matching `N. 177b` `Mikołaj (II)18.(I)15.23.6.4(II)21.3.11`. If `(II)18 = B` and `(I)15 = R`, then tables `(I)` and `(II)` cannot be the same unshifted standard alphabet (`15 - 18 = -3 ≠ R - B`).
- **System B (`N = 39` raw ints, `23` unique, `IC = 0.02834`; split hypothesis `746→7.46, 116→11.6, 83→8.3, b→6`: `N = 43`, `23` unique, `IC = 0.02990`):**
  - Split `IC = 0.02990` vs. uniform `1..60`: **Monte Carlo `p = 0.0064`** (statistically significant non-uniform clustering consistent with a single-stream homophonic or book-cipher substitution).
  - **Two exact cross-document repeated bigrams link `#4646`'s `N. 64` to the newly found passages:**
    - **`46.15`** occurs verbatim in `N74_p19` and `N96_p36` (supporting the missing-dot parse `746 → 7.46` in `N. 64`).
    - **`9.5`** occurs verbatim in `N64_p13` and `N74_p19`.

## 4. Negative Exhaustion & Unicity-Distance Conclusion

1. **9 classic 19th-century Polish/Latin book-cipher texts** (*Pan Tadeusz* ll. 1–4 & 5–8, *Mazurek Dąbrowskiego*, *Boże, coś Polskę*, Ujejski's *Chorał*, *Ojcze nasz*, *Pater Noster*, *Imitatio Christi* I.1, Kempis PL, plus spaced variants including *Zdrowaś Maryjo* and *Bogurodzica*): **0 hits** on System A (4-line) or System B (continuous).
2. **Shifted & Atbash standard alphabets** (`PL23`, `PL24`, `PL26`, `PL32`, `PL35`) constrained by `(II)18 = B`, `(I)15 = R`: **0 readable hits**.
3. **All shared-multiplier affine maps `(a·x + b) mod L`** (`L ∈ {24, 26, 32, 35}`) constrained by `(II)18 = B`, `(I)15 = R`: **0 readable hits**.
4. **Direct mod-26 / mod-32 Caesar shifts** ignoring Roman markers (System A) and on System B: **0 readable hits**.

**Honest bottleneck:** Even after our 2.4× corpus expansion, System A (`18 / 9 / 6 / 8` tokens across 4 alphabets) and System B (`43` split tokens / `23` unique values across `1..60`) remain **strictly below unicity distance** for an arbitrary keyed book cipher or homophonic table without the key sheet. **Priority archival next step:** inspect Czartoryski Library Kraków **`Rkps 6485 IV`** (1863–1864 cipher keys) and undated **`Rkps 6486 IV`**, plus Ossolineum **`Rkps 17909/II`** autograph leaves for `N. 64` (`746`, `116`, `83`), `N. 96` (`b` vs `6`), and `N. 117` (p. 94) to verify punctuation before further cryptanalysis.

## 5. Primary Source SHA-256 Registry (Inline Verification Only — Zero Images Redistributed)

| Local Excluded Path | Bytes | SHA-256 |
|---|---:|---|
| `_ia/mrozowicki_article.pdf` | 808,845 | `7a18c373b2f004d8d324290afdeea39bf92451e971f54f58dca7d0383e9ce6c7` |
| `_ia/mrozowicki_part1.pdf` | 679,496 | `5f402ba8785f0b8025a44c0ac0b32ac1faa263858a126080402907e9ee491d67` |
| `_ia/krawczyk_szyfry.pdf` | 625,300 | `c5fb2dc27c7d4152a5c6c8b0ec6764d66779984104e625b84e152fc242c9dea5` |
| `renders/part2_ciphers/p13.png` | 379,908 | `8ddd150b80338006deebcf2c56f81b9a91c6e7c5de20c93f9b6c797c5ea83695` |
| `renders/part2_ciphers/p19.png` | 389,831 | `73c26fdc63edac75217bc7e96b8919ad6d1d79bc758ea43350b0d63fb9fe0bb8` |
| `renders/part2_ciphers/p24.png` | 375,374 | `e83a2f228dfbbad0be6af98ca7d8f31831c35aca7fbc92ee37e473325d1a0b00` |
| `renders/part2_ciphers/p36.png` | 312,056 | `0f170e6802cad17fe0e358009c4f692c40cf6e9dc0652ce2e0b72010dac03964` |
| `renders/part2_ciphers/p44.png` | 360,531 | `0c2bbd5799263c0f7c17075be16a3e91942984cabccb8e4389607d9cb8a22dc5` |
| `renders/part2_ciphers/p49.png` | 343,092 | `e71030427d7add61812ee316ad1eda8c1a3c3205d7ee2539c8a3d383625a67e9` |
| `renders/part2_ciphers/p80.png` | 312,537 | `41457fbb5708d8ffc1d9d5c9e878594d4a1882088084e5b35045464bb50a59e9` |

*License: MIT (see `LICENSE`). All scripts (`replay_mrozowicki1864.py`, `verify_hunt35b.py`) run deterministically on Python 3 standard library only.*
