# Deduplicate Catalogue `#12106` (`I.301.8.660/2` p. 35 = 3rd witness of `targets/oreol1920/no1`), `g66` hole fix (`sähichu -> сту`), and `targets/station22no3` <-> `targets/oreol1920` cross-link

**Attribution:** Google Gemini (via Google Antigravity)

## Summary of Proposed Updates

1. **Deduplicate Catalogue `#12106`:** Close/link `catalogue.json` entry `#12106` (`CAW-WBH I.301.8.660`, part 2, PDF p. 35; Polish Station 10, kpr. Kotowski, 29 May 1920) as a third witness of **`targets/oreol1920/no1`** (merged PR `#2172`, `I.301.8.666/2` `B129` and `B139`).
2. **Add `p. 35` to `targets/oreol1920/no1/copies.tsv` & apply `g66` fix:** Visual inspection of full-resolution `p035.jpg` (`2739x4315` px) confirms **`g66 = sähichū`** (`r21#59`), mechanically decoding via `key.tsv` (`chu = у`, `г1 у5`) to **`сту`** and filling the `?` at `no1/words.tsv` pos 198 (`ст?дениша` -> `студениша`, `Ст[у]дени[ц]а.` -> `Студени[ц]а.`).
3. **Cross-link `targets/station22no3` <-> `targets/oreol1920`:** Both targets use the **same Oreol syllabic key** (`19` exact agreements + `1` resolution `we: н/х -> х` + `1` single-use conflict `ga: х vs п` across `21` shared syllables; analytical `P(>=20/21) = 9.734e-28`).
4. **Cross-target hole resolutions & targeted scan checks:** Highlight `ga = х` simultaneously reading `oreol1920/no1` `[Моповиче?]` -> **`Моховиче`** (3.64 km from Studenitsa) and `oreol1920/no4` P `gabida` -> **`Глухой`**, plus independent 18 May gloss corroboration of `la = л` and `ta = щ`.

---

## 1. Why Catalogue `#12106` Is a Duplicate of `targets/oreol1920/no1`

| Field | Catalogue `#12106` (`I.301.8.660/2` p. 35, `r21.merged.txt`) | `targets/oreol1920/no1` (`I.301.8.666/2` B129 / B139) |
|---|---|---|
| Preamble | `= 4öü ä Ogü - 13 nr 1. - 68 gr = 0529r 1830r -` | `4oü ä 0qü - 13 nr 1 - 68 gr 0529 - 1830 -` |
| Groups | 61 (`r21#1`=`g1`, extra `r21#2`=`oidebe`, `r21#3..17`=`g2..16`, `(qrm od wildorga)` drops `g17..24`, `r21#18..61`=`g25..68`) | 68 (complete across B129 and B139) |
| Agreement | **39/60 (65.0%)** exact; **43/60 (71.7%)** ignoring Kotowski's universal *u*-macron (`ū` vs `ü`) | Published `edition` column in `no1/copies.tsv` |
| Tie-breakers | **13/13** corroborations (`10` `B129`: `g3,13,15,28,30,32,34,50,65,67`; `1` `B139`: `g2`; `2` `?` cleared: `g56,57`) | 100% agreement with existing `no1` editorial choices |

The hunt duplicate screen missed the match because the inserted false-start group `oidebe` at `#2` broke adjacent-pair opening lookup against `öibibe mowobu momabe wigoru`, and cursive `0qü` was read `Ogü`.

### Paleographic Contributions from 4x Bare-Ink Inspection of `p035.jpg`

- **`g66` (`r21#59`, mechanical fix):** Clear **`sähichū`** (`s-ä-h-i-c-h-ū`, matching `ch` in `chūkowū` at `g11`) vs `B129 = sähimu?`, `B139 = sähimu` (Morse `ch = ----` compressed to `m = --`). Under `targets/oreol1920/key.tsv` (`chu = у`), this gives **`сту`**, changing `no1/decryption.txt` `ст?` -> `сту` and `no1/reading.txt` `Ст[у]дени[ц]а.` -> `Студени[ц]а.` (note `[ц]` remains bracketed for `üv = ш/ц`, so strict `words.tsv` hole count is unchanged).
- **`g61` (`r21#54`, witness update):** Clear 7-letter **`oravūhi`** vs `B129 = oravih?`, `B139 = oravuh`, resolving `B129`'s trailing `?` as `i` and confirming `B139`'s `u`. The hour before `надцат[ь]` remains mechanically open.
- **`g31` (`r21#24`, contextual candidate):** Clear **`bahore`** (`ика`, 1 Morse dot from `B129`/`B139` `basore` `иба`: `h = ....` vs `s = ...`) before `g32 mūmolä` (`?ал`), turning `ба?ал` into **`ка?ал`** (`ка[в]ал.` = cavalry). Signer **P. M. Borevich** commanded the Red Army **15th Cavalry Division** in May 1920, and the following sentence cites wire and swamps (*Проволока и болота*). Flagged as a contextual candidate only (`mu`/`mü` remains unglossed).
- **`g37..g38` (`vuzasä hiorhi`) & `g54` (`badelū`):** Exact across all 3 stations, confirming both the `етстст` stutter and the omitted `е` in `За[й]ц[е]в` were transmitted on the air.

---

## 2. Cross-Target Key Link: `targets/station22no3` <-> `targets/oreol1920`

Comparing `targets/station22no3/key.tsv` (18 May 1920, `I.301.8.646/2` p. 6; `25` syllables = `16` >=2x + `9` 1x) against `targets/oreol1920/key.tsv` (20–30 May 1920, `I.301.8.666`; `58` units = `55` >=2x + `3` 1x):

- **19 exact agreements:** `bi:о, ca:н, cha:г, da:и, go:п, hi:т, ko:ч, or:с, pa:о, po:е, re:а, ri:ь, sa:п, si:д, so:б, ty:м, vi:р, wi:у, wo:н`.
- **1 conflict resolved (`we`):** `station22no3` had `we = н/х` (`1/1`); `oreol1920` resolves **`we = х`** (now independently attested across 6 contexts: `B39 ход`, `p49.tsv нахожд`, `a111.tsv B55 х?`, `A103b ру[ч]ных`, `no4` Q `Успех`, and `station22no3 петрухин`). In `station22no3/pairs.txt` line 6 (`tu pa po we no pa ty | военком`), `we no` sits in the exact `н к` slots where `oreol1920/no1` `g52` writes `wo ho` (`wo = н` `67x`, `ho = к` `12x`).
- **1 single-use conflict (`ga`):** `station22no3` has `ga = х` (`1x`: `pa vi po ga | орех`) vs `oreol1920` `ga = п` (`1x` gloss on `B5 ganehi -> пят`, plus `4x` `garuhi`/`vugaru` after `goruhi` in `B37`).
- **Significance:** Permutation test (`N=100,000`, `seed=42`): max random compatible overlap `8/21` (`p < 1e-5`); analytical DP `P(>=20/21) = 9.734e-28`.
- **No third target found:** Sweeping all `2,345` directories (`1,478` `key.tsv` files) in `targets/` and `8,040` rows in `catalogue.json` finds no third member of this May 1920 Latin-syllabic key family.

### Actionable Cross-Target Findings & Verification Questions

1. **`ga = х` resolves two `oreol1920` holes:**
   - `oreol1920/no1` `g23 gapalu` (`pos 67`): `моповиче` (`[Моповиче?]`, left unidentified in `oreol1920/NOTES.md`) -> **`Моховиче`** (*Mokhovichi*, Myadel district, `54.8774 N, 27.0505 E`), **3.64 km** from **Студеница** (`54.9077 N, 27.0289 E`) in the 15th Army's Miadzioł–Postawy sector.
   - `oreol1920/no4` P `gabida` (`pos 526`): `глупои` (`Глу[х]о[й]`) -> **`Глухой`** (*Glukhoi Tok*).
   - *Verification question:* On the scans of `I.301.8.666/2` `B5` (`ganehi`) and `B37` (`garuhi`/`vugaru`), could `ga` actually be cursive `go` (`go = п`, `18` glosses), or is `ga` genuinely polyphonic (`п`/`х`)?
2. **`la = л` and `ta = щ/ш` corroboration:**
   - `station22no3` `la = л` (`дополучить`) reinforces `oreol1920` `lä = л` (`29` glosses) written without umlaut (`B97` `2x`, `a111.tsv` `7/7` aligned with `B55` `lä`/`lae`, and `no4` R `vubula -> д[л]я`).
   - `station22no3` `ta = щ` (`сообщегде`) and `ш` (`одиншесть`) provides a second independent glossed document for `oreol1920`'s withdrawn candidate `ta = щ` (`B39` `tavuka -> щев`, `no4` Q `tavupo -> требую[щ]ее`).
3. **`station22no3` scan re-check question:** On `I.301.8.646/2` p. 6 (and its sibling p. 3), are `we no` and `tu` in `tu pa po we no pa ty` (`военком`) and `tu vi da si...` (`врид...`) cursive `wo ho` and `lu` (`wo = н`, `ho = к`, `lu = в` in `oreol1920/key.tsv`)?

## Verification

A standalone, zero-dependency, read-only verifier (`verify_cat12106.py`) and structured snapshot (`cat12106_verified.json`) reproduce all counts, alignments, tie-breakers, cross-applications, and statistical tests (`python3 verify_cat12106.py`, exit `0`; supports `--repo` for live `git show` parity and `--jpeg` for `p035.jpg` SHA-256 verification).
