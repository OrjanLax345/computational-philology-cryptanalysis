# Catalogue #12106 — Archival Collation Against `targets/oreol1920/no1` and Cross-Target Key Audit with `targets/station22no3`

**Attribution:** Google Gemini (via Google Antigravity)
**License:** MIT (see `LICENSE`)
**Upstream Reference Commit:** `8c3eb5033e119e4d224a177bf5c418d5a1b333e0`

## Executive Summary

1. **Exact Duplicate Identification (Third Witness):** Open catalogue entry **`#12106`** (CAW-WBH, NDWP Division II, `I.301.8.660`, part 2, PDF p. 35; Polish Stacja No. 10, kpr. Kotowski, 29 May 1920, 68 groups announced) is a third independent Polish reception of **`targets/oreol1920/no1`** (CAW-WBH `I.301.8.666`, part 2, pp. 129–130 `B129` and pp. 139–140 `B139`; merged in PR `#2172`). Across the 60 aligned groups (after accounting for an inserted false-start group `oidebe` at `#2` and 8 groups `g17..g24` dropped in `(qrm od wildorga)`), `p. 35` matches the published `no1` edition in **39/60 (65.0%)** groups verbatim and **43/60 (71.7%)** excluding Kotowski's universal *u*-macron (`ū` vs `ü`). On every one of the **13** `B129` vs `B139` witness disagreements where `p. 35` matches one copy (`10` `B129`, `1` `B139`, `2` doubt-mark removals), `p. 35` independently corroborates the published `no1` editorial choice (**13/13**).
2. **Full 17-Hole 4x Bare-Ink Collation (`p035.jpg`, 2739x4315 px):**
   - **Direct mechanical hole fix (`g66`):** `p. 35` preserves crystal-clear **`sähichū`** (`r21#59`), matching `ch` in `chūkowū` (`g11`) on the same sheet, where Stations 3 and 20 compressed Morse `ch` (`----`) to `m` (`--`) as `sähimu?`/`sähimu`. Under `targets/oreol1920/key.tsv` (`chu = у`, `г1 у5`), `sähichu` decodes mechanically to **`сту`**, directly resolving the open `?` at position 198 of `no1/words.tsv` (`ст?дениша` -> `студениша`, `Ст[у]дени[ц]а.` -> `Студени[ц]а.`). Because `g68` (`daüvmo -> иша`) still requires the standard `üv` (`ш/ц`) alternate bracket on `[ц]`, `words.tsv` remains at 17 holes under its strict counting rule while eliminating the mechanical `?` gap.
   - **7-letter witness update (`g61`):** `p. 35` confirms **`oravūhi`** (`7` signs, clear `u` and trailing `i`), resolving `B129`'s trailing `?` (`oravih?`) as `i` and proving the anomalous 7-sign string `o-r-a-v-u-h-i` was transmitted on the air. The hour before `надцат[ь]` remains mechanically unresolved.
   - **Contextual cavalry candidate (`g31`):** `p. 35` reads crystal-clear **`bahore`** (`ика`, 1 Morse dot from `B129`/`B139` `basore` `иба`: `h = ....` vs `s = ...`), paired with `g32 mūmolä` (`?ал`). This shifts the opaque hole `ба?ал` to **`ка?ал`** (`ка[в]ал.` = cavalry), aligning directly with the signer **P. M. Borevich** (commander of the Red Army **15th Cavalry Division** in May 1920) and the next sentence on barbed wire and swamps (*Проволока и болота*). Because `mu`/`mü` has no glossed value in `key.tsv`, `ка[в]ал` is flagged strictly as a contextual candidate, not a mechanical fill.
3. **Unlinked Cross-Target Key Discovery (`targets/station22no3` <-> `targets/oreol1920`):**
   - `targets/station22no3` (18 May 1920, CAW-WBH `I.301.8.646/2` p. 6; 25 syllables extracted from a Polish red-pencil gloss) uses the **same Oreol syllabic key** as `targets/oreol1920` (20–30 May 1920, CAW-WBH `I.301.8.666`; 58 units). Neither target cites the other.
   - Across the **21** overlapping syllables: **19 exact agreements** + **1 conflict resolution** (`we`: `station22no3` `н/х` -> `oreol1920` **`х`**, corroborated across 6 independent contexts) + **1 single-use conflict** (`ga`: `х` [1x in `station22no3`] vs `п` [1x gloss in `oreol1920`]). Under a 100,000-trial permutation test (`seed=42`), the maximum random compatible overlap is `8/21` (`p < 1e-5`); exact analytical DP under the empirical 58-unit Oreol letter distribution gives `E[matches] = 0.84` and **`P(>=20/21) = 9.734e-28`**.
   - **Cross-target hole resolutions:**
     - **`ga = х` (from `station22no3` `pa vi po ga | орех`):** Simultaneously resolves **two** holes in `targets/oreol1920`: (1) `no1` `g23 gapalu` (`моповиче`, `[Моповиче?]`, left unidentified in `oreol1920/NOTES.md`) -> **`Моховиче`** (*Mokhovichi*, Myadel district, Belarus, `54.8774 N, 27.0505 E`), situated just **3.64 km** from **Студеница** (`54.9077 N, 27.0289 E`) in the 15th Army's Miadzioł–Postawy sector; and (2) `no4` P `pos 526 gabida` (`глупои`, bracketed `Глу[х]о[й]`) -> **`Глухой`** (*Glukhoi Tok*). Because `oreol1920` has `ga = п` on B5 (`ganehi -> пят`, 1 gloss) and 4x in B37 (`garuhi`/`vugaru` right after `goruhi`, where `go = п` has 18 glosses), we recommend a scan re-check of `B5` and `B37` for cursive `go`/`ga` confusion before modifying `key.tsv`.
     - **`la = л` (from `station22no3` `дополучить`):** Corroborates `oreol1920`'s `lä = л` (`29` glosses) written without umlaut dots—matching `B97` (`2x`), `a111.tsv` (`7/7` glossed `л` opposite `lä`/`lae` on `B55`), and `no4` R `vubula` (`д[л]я`).
     - **`ta = щ/ш` (from `station22no3` `сообщегде` / `одиншесть`):** Supplies a second independent glossed document supporting `oreol1920`'s withdrawn candidate `ta = щ` (`B39` `tavuka -> щев` and `no4` Q `tavupo -> требую[щ]ее`).
   - **Repository family sweep:** Sweeping all **2,345** target directories (`1,478` `key.tsv` files) and **8,040** `catalogue.json` entries confirms that `targets/oreol1920` and `targets/station22no3` are the only two targets currently in this May 1920 Latin-syllabic key family.

---

## 1. Prior-Work & Repository Sweep

- **`catalogue.json` `#12106`:** Listed as open ("Syllabic code-word radiogram, 4öü (as copied) to Ogü, 68 groups announced (29 May 1920), system not determined"; CAW-WBH `I.301.8.660` part 2, PDF p. 35; two-pass transcript in `research/hunt_2026-12-22/wbh_a/transcripts/r21.{passA,passB,merged}.txt`, 100% pass agreement across 61 groups). The duplicate screen missed `targets/oreol1920/no1` because Station 10 inserted a garbled false-start group `oidebe` at position 2 (`öibibe oidebe mowobu...` vs `öibibe mowobu...`) and wrote the cursive call sign `0qü` in a form read as `Ogü`.
- **`targets/oreol1920` (merged PR `#2172`, 13 Dec 2026):** Reconstructed 58 syllabic units from Polish Cipher Bureau interlinear glosses in `I.301.8.666` parts 1–2 and read/decoded 7 dispatches (`B37`, `no1`, `A103b`, `no16`, `no4`, plus historical checks `no15` and `no17`). Neither `targets/oreol1920/NOTES.md` nor `catalogue.json` `#12106` references the other.
- **`targets/station22no3` (22 Dec 2026, lead 8968):** Extracted 25 syllables (59 token occurrences across 7 equal-length runs in `pairs.txt`) from a Polish red-pencil gloss on `I.301.8.646` part 2, PDF p. 6 (18 May 1920). Notably, `targets/oreol1920/NOTES.md` checked `I.301.8.646/2 p. 40` under Escalation without noticing that `p. 6` of the same volume (`targets/station22no3`) used the exact same Oreol key.
- **Third-member sweep:** Exhaustive programmatic screening of all `1,478` `key.tsv` files and `profile.json` records across all `2,345` directories in `targets/`, plus all `8,040` rows of `catalogue.json`, finds **zero** additional targets in the May 1920 Latin-syllabic Oreol key family (other 1920–1921 Polish/Soviet targets such as `kodst1920`, `natisk1920`, `zarnica1920no3101`, `anchar1921`, `burja1921`, `swet1921`, `rossia1920`, and `perekop1921` use numeric codes, digit-pair tables, or columnar transpositions).

---

## 2. Duplicate Proof & Alignment (`Cat #12106` = `targets/oreol1920/no1`)

| Field | Cat `#12106` (`I.301.8.660/2` PDF p. 35) | `targets/oreol1920/no1` (`I.301.8.666/2` B129–130, B139–140) |
|---|---|---|
| Call signs | `= 4öü ä Ogü` (closing `- 18r Otgü`) | `4oü ä 0qü` / `0QU -> 4OÜ` |
| Serial & count | `13 nr 1. - 68 gr` | `13 nr 1 - 68 gr` |
| Date & time | `0529r 1830r` (29 May 1920, 18:30) | `0529 - 1830` (29 May 1920, 18:30) |
| Intercept station | Polish Stacja No. 10, `Kotowski kapral.` / `Emrich(?) ppor.` | Station 3 (`kpr. Heidrich`, 16.21) & Station 20 (`Matuszak`, 16.47) |
| Cipher groups | 61 (`+1` extra `oidebe` at `#2`, `8` lost in `(qrm od wildorga)`) | 68 (complete across B129 and B139) |
| Archival image | `p035.jpg` (2739x4315 px, `1,036,316` bytes, SHA-256 `0463fe60b992754283e0a1103c9f72569293c7220c0db3c48999427429eb3fe2`) | Internet Archive scans of `I_301_8_666_2.pdf` |

### Alignment & Tie-Breaker Metrics (Verified by `verify_cat12106.py`)

- `r21#1` = `g1` (`öibibe`)
- `r21#2` = **extra group** `oidebe` (clearly written on `p035.jpg` between `öibibe` and `mowobū`; garbled false start of `öibibe`)
- `r21#3..17` = `g2..g16` (15 groups)
- `( qrm od wildorga )` = skips **`g17..g24`** (8 groups: `mabadi ämmyda kasäza wisivu wobade vutybi gapalu davavu`)
- `r21#18..61` = `g25..g68` (44 groups)
- **Aligned agreement (`60` groups):** **39/60 (65.0%)** exact; **43/60 (71.7%)** ignoring `u`/`ü` (`4` umlaut-only differences, `17` non-umlaut differences).
- **Diacritic convention on `p035.jpg`:** Inspection at 4x confirms Kotowski places a horizontal macron (`ū`, standard German/Central European cursive *u*-mark) over **every** `u` in the cipher body, while marking `ä` with two oblique ticks (`¨`) and `ö` in `öibibe` with umlaut ticks. Thus the 4 `u`/`ü` differences (`g6 siūvre`, `g30 moūvda`, `g32 mūmolä`, `g56 siūvmo`) are purely orthographic.
- **Tie-breaker corroboration:** Across all 24 `B129 != B139` disagreements outside the QRM gap, `p. 35` matches one of the two copies in 13 cases—corroborating `B129` **10** times (`g3, g13, g15, g28, g30, g32, g34, g50, g65, g67`), `B139` **1** time (`g2 mowobu`), and clearing `B129`'s `?` doubt mark **2** times (`g56 siuvmo`, `g57 hibuvu`)—agreeing **13/13 (100.0%)** with `oreol1920/no1`'s existing editorial choices.

---

## 3. Full 17-Hole 4x Bare-Ink Collation of `targets/oreol1920/no1`

Every open hole in `targets/oreol1920/no1/words.tsv` (`17` holes, `16` sure words) was collated against 4x native-resolution crops of `p035.jpg`, comparing contested glyphs directly against unambiguous reference letters written by the same hand on the same page (`sähichū` vs `chūkowū`, `orkika` vs `orhisi`, `bahore` vs `orhisi`).

| Hole # | `words.tsv` span | `no1` raw output | `no1` reading | Groups | `p035.jpg` 4x bare-ink reading | Collation verdict |
|---:|---|---|---|---|---|---|
| 1 | 11–19 | `пятнадшат` | `пятнад[ц]ат[ь].` | `g4..g7` | `wigorū hiwomo siūvre zahopa` | Exact (excl. `ū` macron on `g6`); confirms `üv` (`ш/ц`) and omitted final `ь` were transmitted on the air. |
| 2 | 20–24 | `коп?я` | `Коп[и]я` | `g7..g8` | `zahopa sabyne` | Exact (`sabyne` crystal clear at 4x); confirms unglossed `by` was genuinely transmitted, not a scribal slip. |
| 3 | 38–42 | `оос?ь` | `[…]` | `g13..g14` | `pobipa ore[x]eol` | `g13 pobipa` corroborates `B129` over `B139 podipa` (one stray ink speck over `o`); `g14` shows crossed-out letter(s) (`ore[x]eol`), confirming air garble across all 3 stations (`B129 orcori`, `B139 ttrej?`). |
| 4 | 43–47 | `част?` | `Част[и]` | `g15..g16` | `varesä zadyūa` | `g15 varesä` corroborates `B129` (`ä` with 2 ticks); `g16` confirms unglossed `dy` across all 3 stations (`ūa` noisier than `B129`/`B139` `sa`). |
| 5 | 65–72 | `моповиче` | `[Моповиче?].` | `g22..g24` | *(QRM gap)* | Omitted in `(qrm od wildorga)`. **Resolved via cross-target key (`station22no3` `ga = х`)** to **`Моховиче`** (*Mokhovichi*, 3.64 km from Studenitsa; see Section 4.3). |
| 6 | 73–80 | `местрост` | `Мест[н]ост[ь]` | `g25..g27` | `typosk zamsbi orhisi` | `g25`/`g26` noisier than `B129`/`B139`; `g27 orhisi` exact (confirms omitted `ь`). |
| 7 | 84–91 | `операшии` | `опера[ц][и]и` | `g28..g31` | `lärubi gopovi moūvda bahore` | Corroborates `B129` on `g28` (`lärubi`) and `g30` (`moūvda`); shares `ba = и` on `g31`. |
| 8 | 92–96 | `ба?ал` | `[…]` | `g31..g32` | **`bahore` (`ика`)**, `mūmolä` (`?ал`) | **Contextual candidate:** Clear `bahore` (1 Morse dot from `basore`: `h = ....` vs `s = ...`) + `mūmolä` (corroborating `B129`'s trailing `ä`) shifts `ба?ал` -> **`ка?ал`** (`ка[в]ал.` = cavalry), matching signer P. M. Borevich (15th Cavalry Division) and the next sentence on wire and swamps. Not a mechanical fill (`mu`/`mü` unglossed). |
| 9 | 99–118 | `соответстветстствует` | `соответств[етст]вует.` | `g33..g40` | `carūor bibihi luvuza orkika vuzasä hiorhi kawivu higovi` | `g33`/`g36` noisier than `B129`/`B139` (clear `k` in `orkika` vs `h` in `orhisi`); **`g37 vuzasä` + `g38 hiorhi` exact across all 3 stations**, proving the `етстст` stutter was transmitted on the air. |
| 10 | 135–135 | `о` | `[…]` | `g45` | `himopa` | Exact across all 3 stations (`та о`). |
| 11 | 136–141 | `начдчв` | `Начд[и]в` | `g46..g47` | `womoko siūaka` | Clear `siūaka` (`ū` with macron, vs `B129 sivaka`, `B139 siñaka?`); all 3 stations heard a garbled middle syllable; remains open. |
| 12 | 149–150 | `оо` | `[…]` | `g50` | `vapapa` | Exact, corroborating `B129` over `B139 vakoka` (`ч о о`). |
| 13 | 158–162 | `заицв` | `За[й]ц[е]в.` | `g53..g54` | `bearmo badelū` | Exact across all 3 stations, confirming the missing `е` was omitted by the sender. |
| 14 | 163–169 | `двадшат` | `Двад[ц]ат[ь]` | `g55..g57` | `bukamo siūvmo hibūvū` | Exact (excl. `ū` macron on `g56`), clearing `B129`'s doubt marks on `g56` and `g57`. |
| 15 | 181–189 | `с??надцат` | `[…]надцат[ь]` | `g61..g63` | **`oravūhi`** (7 letters), `womobū demoza` | **Witness update:** Clear 7-letter `oravūhi` resolves `B129`'s trailing `?` (`oravih?`) as `i` and confirms `B139`'s `u` (`oravuh`), proving the anomalous 7-sign string was sent over the air; hour before `надцат[ь]` stays open. |
| 16 | 195–195 | `о` | `[…]` | `g65` | `pakapa` | Exact, corroborating `B129` over `B139 pakago`. |
| 17 | 196–204 | `ст?дениша` | `Ст[у]дени[ц]а.` | `g66..g68` | **`sähichū` (`сту`)**, `būvūwo daūrmo` | **Direct mechanical fix:** 4x bare-ink confirmed `sähichū` (`chu = у`, `г1 у5`) resolves `?` -> **`у`** (`ст?дениша` -> `студениша`, `Ст[у]дени[ц]а.` -> `Студени[ц]а.`). `g67` corroborates `B129`; `g68 daūrmo` is noisier than `B139 daüvmo` (so `[ц]` stays bracketed as `üv`). |

Non-hole `p035.jpg` diffs (all visually confirmed at 4x and noisier than `B129`/`B139`): `g10 zūdalū` (`budalu`), `g11 chūkowū` (`chukovu`, reference for `ch`), `g12 hasūvi` (`hisuvi`), `g52 wohop-` (`wohopa`, trailing dash for missed 6th letter), `g58 karūbi` (`karuhi`), `g60 bemofū` (`bemoru`).

---

## 4. Bidirectional Cross-Target Key Audit (`targets/station22no3` <-> `targets/oreol1920`)

### 4.1 Key Attestation Splits & Overlap Table

- **`targets/oreol1920/key.tsv`:** **58** active units = **55** attested `>= 2x` + **3** singletons (`1x`: `ga`, `na`, `we`).
- **`targets/station22no3/key.tsv`:** **25** active syllables (59 token occurrences in `pairs.txt`) = **16** attested `>= 2x` + **9** singletons (`1x`: `cha`, `ga`, `go`, `la`, `no`, `sa`, `so`, `ty`, `wo`).
- **Overlap (`21` units):** **19 exact agreements** + **1 conflict resolution** (`we`: `station22no3` `н/х` -> `oreol1920` `х`) + **1 single-use conflict** (`ga`: `х` vs `п`).
- **`station22no3`-only units (`4`):** `la`, `no`, `ta`, `tu`.

| Unit | `station22no3` (`uses`) | `oreol1920` (`gloss_votes`) | Status |
|---|---|---|---|
| `bi` | `о` (`2`) | `о` (`о35`) | Exact agreement |
| `ca` | `н` (`2`) | `н` (`н23`) | Exact agreement |
| `cha` | `г` (`1`) | `г` (`г4`) | Exact agreement |
| `da` | `и` (`5`) | `и` (`а1 и133 й4`) | Exact agreement |
| `ga` | `х` (`1`) | `п` (`п1`) | **Single-use conflict** (see Section 4.3) |
| `go` | `п` (`1`) | `п` (`п18`) | Exact agreement |
| `hi` | `т` (`3`) | `т` (`д1 к1 о3 т88`) | Exact agreement |
| `ko` | `ч` (`2`) | `ч` (`е1 ч36`) | Exact agreement |
| `or` | `с` (`2`) | `с` (`с81`) | Exact agreement |
| `pa` | `о` (`7`) | `о` (`г1 е1 о124`) | Exact agreement |
| `po` | `е` (`6`) | `е` (`е101 о1 т3`) | Exact agreement |
| `re` | `а` (`2`) | `а` (`а88 ь1 я1`) | Exact agreement |
| `ri` | `ь` (`2`) | `ь` (`ь29`) | Exact agreement |
| `sa` | `п` (`1`) | `п` (`д4 е1 п29 с5`) | Exact agreement |
| `si` | `д` (`5`) | `д` (`д100 е1 р1 т5`) | Exact agreement |
| `so` | `б` (`1`) | `б` (`б25 к2 с1`) | Exact agreement |
| `ty` | `м` (`1`) | `м` (`м29`) | Exact agreement |
| `vi` | `р` (`4`) | `р` (`р46`) | Exact agreement |
| `we` | `н/х` (`1/1`) | `х` (`х1`) | **Resolved by `oreol1920` (`н/х -> х`)** |
| `wi` | `у` (`2`) | `у` (`у11`) | Exact agreement |
| `wo` | `н` (`1`) | `н` (`н67`) | Exact agreement |

- **Statistical significance:** Permuting the 21 overlapping `oreol1920` values 100,000 times (`seed=42`) yields at most `8/21` compatible matches (`0/100,000` reaching `>= 20/21`, `p < 1e-5`). Exact dynamic programming under independent draws from the empirical 58-unit `oreol1920` letter distribution yields `E[matches] = 0.84` and **`P(>= 20/21) = 9.734e-28`**. `station22no3` (18 May 1920) is unequivocally an earlier wire in the **same Oreol key**.

### 4.2 Applying `targets/oreol1920/key.tsv` to `targets/station22no3/pairs.txt`

| Run | `station22no3` syllables | Red-pencil gloss | Mechanical decode (`oreol1920/key.tsv`) | Discrepancy diagnosis |
|---:|---|---|---|---|
| 1 | `or bi pa so ta po cha si po` | `сообщегде` | `сооб?егде` | `ta` withheld in `oreol1920/key.tsv`; confirms `ta = щ`. |
| 2 | `si pa go pa la wi ko da hi ri` | `дополучить` | `допо?учить` | `la` withheld in `oreol1920/key.tsv`; matches `lä = л` (`29x`) without umlaut. |
| 3 | `pa vi po ga` | `орех` | `ореп` | Single-use conflict `ga: х vs п` (see Section 4.3). |
| 4 | `tu vi da si wo re ko vi re si da bi` | `вридначрадио` | `?ридначрадио` | `tu = в` absent from `oreol1920/key.tsv` (compare `lu = в`, `91x`). |
| 5 | `pa si da ca ta po or hi ri` | `одиншесть` | `один?есть` | `ta` withheld in `oreol1920/key.tsv`; attests `ta = ш` alongside `щ`. |
| 6 | `tu pa po we no pa ty` | `военком` | `?оех?ом` | `we` (`х`) and `no` (`к`) sit in the exact `н к` slots where `oreol1920/no1` `g52` spells `военком` with **`wo ho`** (`wo = н` `67x`, `ho = к` `12x`). |
| 7 | `sa po hi vi wi we da ca` | `петрухин` | `петрухин` | **100% exact**, independently confirming `we = х`. |

- **Resolution of `we`:** Across both targets, **`we = х`** is independently supported in **6** distinct contexts: (1) `oreol1920` `B39` (`webibu -> ход`), (2) `p49.tsv` line 5 (`carewepana si -> нахожд`), (3) `a111.tsv` `B55` (`wecha -> х?`), (4) `A103b` (`ämwebu -> ыхд` in `ру[ч]ных дрезин`), (5) `no4` Q (`vuweco -> Успех`, sure word), and (6) `station22no3` (`петрухин`). Meanwhile, `station22no3`'s sole competing `we = н` in run 6 (`tu pa po we no pa ty | военком`) occurs immediately before `no = к`—compare `oreol1920/no1` `g52 wohopa` (`нко` in `военком`, using `wo = н` `67x` and `ho = к` `12x`). We therefore flag `we no` (and `tu` vs `lu`) in `station22no3`'s one-pass transcription as a high-priority cursive re-check on `I.301.8.646/2` pp. 6 and 3.

### 4.3 Applying `targets/station22no3/key.tsv` Across All 7 `targets/oreol1920` Dispatches

Cross-applying the 4 `station22no3`-only units (`la`, `no`, `ta`, `tu`) plus `ga = х` and `we = х` across all 7 dispatches (`B37`, `no1`, `A103b`, `no16`, `no4`, `no15`, `no17`), `a111.tsv`, and `p49.tsv` produces three major findings:

1. **`ga = х` resolves two open holes in `targets/oreol1920` (with an explicit caveat on `B5`/`B37`):**
   - **`oreol1920/no1` `pos 67` (`g23 gapalu`):** Currently decodes `моповиче` -> `[Моповиче?].` (`oreol1920/NOTES.md`: *"The other place, Моповиче, remains unidentified."*). Under `ga = х`, `gapalu` yields **`хов`**, giving **`Моховиче`** (*Mokhovichi*, Myadel district, Belarus, `54.8774 N, 27.0505 E`), located **3.64 km** southeast of **Студеница** (`54.9077 N, 27.0289 E`) in the 15th Army's Miadzioł–Postawy sector.
   - **`oreol1920/no4` P `pos 526` (`gabida`):** Currently decodes `глупои` -> bracketed **`Глу[х]о[й]`** (*Glukhoi Tok*, confirmed by Polish summary in Nowik 2004, p. 810 n. 173). Under `ga = х`, `gabida` yields **`хои`** -> **`Глухой`** directly.
   - **Balanced caveat:** Against these three `ga = х` witnesses (`station22no3 орех`, `no4 Глухой`, `no1 Моховиче`), `oreol1920` preserves `ga = п` in one gloss (`B5 ganehi -> пят`, the sole gloss backing `ga = п` in `key.tsv`) and four unglossed instances in `B37` (`garuhi` 3x, `vugaru` 1x = `пять`, immediately following `goruhi` where `go = п` has 18 glosses). Before altering `oreol1920/key.tsv`, `B5` and `B37` should be re-checked at high resolution to determine whether `ga` there is a cursive `go` (`o`/`a`) or genuine polyphony. (In `no16` `pos 153 kopoga -> че[т]ыре`, `ga` matches neither `п` nor `х`.)
2. **`la = л` independently corroborates `lä = л` without umlaut:**
   - `station22no3` (`дополучить`, 18 May) gives `la = л`. In `oreol1920`, `la` was withheld from `key.tsv` due to mixed relay counts (`е1 и1 л2 в1`), yet `a111.tsv` attests `la = л` in **7 of 7** occurrences (`lamolu`, `dalavu`, `lakugo`, `larewo`, `palaku`, `lakusa`, `lawifo`) aligned directly with `lä`/`lae` on `B55` (`lä = л` has 29 glosses in `key.tsv`), and `no4` R `pos 167 vubula` (`д?я`) reads **`д[л]я`**.
3. **`ta = щ/ш` supplies a second independent glossed document:**
   - `oreol1920` withheld `ta = щ` because it rested on a single glossed witness (`B39 tavuka -> щев` in `Ржищев`) plus `no4` Q `pos 657 tavupo` (`требую[щ]ее`). `station22no3` adds an independent 18 May glossed witness for **`ta = щ`** (`сообщегде`) alongside **`ta = ш`** (`одиншесть`), paralleling `üv` (`ш/ц`).
4. **`tu = в` and `no = к` (observational only):**
   - `tu` appears once in `oreol1920` (`A103b` `pos 92 kutuwo` in `астзябкиподсвиль?нольвт`, adjacent to the Zyabki–Podsvilye rail stations; `tu = в` gives `подсвиль в ноль вт`, still requiring scan/context work). `no` gives `к` in `station22no3` (`военком`, likely cursive `ho`), `а` on `p49.tsv` line 7 (`правофл`), and sits in `Белича[н]ы` (`no4` R `pos 191 noämoo`), so neither `tu` nor `no` warrants a `key.tsv` promotion without scan verification of `I.301.8.646/2` pp. 6 and 3.

---

## 5. Reproduction

Run the standalone read-only verifier (Python 3 stdlib only, zero external dependencies):

```bash
python3 verify_cat12106.py
```

Optional live checks when a local repository clone and/or raw archival JPEG are available:

```bash
python3 verify_cat12106.py --repo /path/to/repo --jpeg /path/to/p035.jpg
```
