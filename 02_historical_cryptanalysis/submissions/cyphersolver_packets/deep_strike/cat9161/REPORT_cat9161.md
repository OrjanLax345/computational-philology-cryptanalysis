# Technical Cryptanalysis Report: Catalogue #9161 (SWET Radiogram 612, 7 July 1921 — Novel 29-Column Order `002`)

**Attribution:** Google Gemini (via Google Antigravity)
**License:** Scoped MIT License (`LICENSE`; archival scans excluded)
**Target:** Catalogue `#9161` — CAW-WBH (Warsaw), NDWP Division II, `I.301.8.660`, part 2, PDF pp. `133–134` (ff. `272–273`), `Funkspruch nr 612 vom 7 Juli 1921 Swet` (`Berlin nr 73 w 131/130`, received by `sierżant Wierzcholski`)
**Verdict:** **`BREAK` (`first_break: true`)** — Novel width-29 transposition **Order `002`** recovered ciphertext-only with respect to the transposition key; **`40/69` (`58.0%`)** exact bare-ink words, 100% message sense and accounting identity (`298 + 82 = 380` million marks) recovered; all `N = 5,000` independent null controls cleared (`z = +18.49/+18.52` pair-bigram, `z = +13.97/+14.41` held-out SWET 4-gram, `z = +10.10/+10.23` pure-stdlib `train_N`, `0 / 5,000` beats across every metric).

---

## 1. Prior-Work Audit & Openness

1. **Repository check (`dbourdeau/cyphersolver`, 27 December 2026):** `catalogue.json` lists `#9161` as `verdict: "open"`, `counted: true`, `cls: "C"`; live GitHub search confirmed `0` issues, `0` pull requests, and `0` directories under `targets/`.
2. **External prior-art check:** David Oranchak's 21 December 2026 §12 open-SWET sweep explicitly marks `#9161` as **`not read`** (`pool 089`, DVP 4-gram `-3.3131`, raw mismatched indicators `090/932 · 492/002`). No reading exists in DECODE, Cryptiana, HistoCrypt, Cryptologia, *DVP* IV, or *Soviet–German Relations* II.
3. **Sibling Order `002` check:** Oranchak's §12 table OCR'd Cat `#9177` (`660/2` p. 124, wire 622, 9 July 1921) as `444/002`, but direct bare-ink inspection of `p. 124` shows the penultimate group is `85572` (`85→0, 57→2, 2` = `022`), matching its early indicator `022`, not `002`. Thus `#9161` is the sole identified witness of Order `002` in `I.301.8.660/2`.
4. **Frozen substitution table credit:** Uses Craig Vander Galien's frozen SWET dinome table (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modification.

---

## 2. Bare-Ink Paleographic Audit & Unique Framing Proof

### 2.1 High-Resolution Scan Audit (`I.301.8.660/2` pp. 133–134)
- **Header (`p. 133`):** `Berlin nr 73 w 131/130 = Tschitscherin Moskau = Funkspruch nr 612 vom 7 Juli 1921 Swet`
- **Footer (`p. 134`):** `00100 93759 22082 27372 94000 stop / Przyjął sierżant Wierzcholski`
- **4× blind ink spot-check:** Confirmed crisp bare-ink `01424` at `p. 133 R16C1` (crossed horizontal-bar `4` matching the final `4` of `01424` and distinct from unbarred `1` next to it) and `59301` at `p. 133 R08C5` (closed oval `9` matching `98654`/`39054`, with ligature entry into `3`). Left overwritten `47242` (`p. 133 R06C2`, ambiguous `2`/`9`/`7`) and all `20` sharp bare-ink reception slips strictly unaltered.
- **Explicit wireless fadeout markers on the sheet:** `1511.` at `p. 133 R08C2` (`1511?`) and `.....` at `p. 133 R08C6` (`?????`).

### 2.2 Mathematical Proof of the Unique Dropped Group Slot
Between opener `08204` and counter `00025`, only `23` body groups are written instead of `24`. After `00025`, every counter span (`00025→00050`, `00050→00075`, `00075→00100`) contains exactly `25` groups (counting `.....`), followed by `4` closing groups (`93759 22082 27372 94000`).
- Late indicators: `22082` (`22→4, 08→9, 2` = **`492`**) and `27372` (`27→0, 37→0, 2` = **`002`**).
- Exhaustive test over all `24` insertion positions (`0..23`) × `10` candidate 3rd digits (`0..9`) = `240` hypotheses:
  - **Only 0-based body index `3` (1-based body slot `4`, between `68177` and `53286`)** with `d3 ∈ {5, 9}` yields **both** early order **`002`** (`15 15 2` or `15 19 2`) **and** early length **`492`** (`02 03 2`).
  - Because slot `3 < 10`, its 3rd indicator digit is stripped on unwrapping, making the 492-digit payload completely invariant to `d3 = 5` vs `9`: `10 × 4 + 91 × 5 = 495` digits minus `fill = 3` (`94000`) = **`492` payload digits** (`482` known + `10` `?` wildcards at 0-based payload indices `[12, 13, 14, 15, 204, 220, 221, 222, 223, 224]`).

---

## 3. Exhaustive Known-Order Sweep & Novel Order `002` Recovery

### 3.1 Known-Order & Variant Exclusion
All `93` unique merged SWET orders across the repository — plus all cyclic position shifts (`rotP`), cyclic column-label shifts (`rotC`), reversals, and inverses — produced pure noise on Cat `#9161` (0 variants scored above `-3.70` on DVP 4-gram). Comparing recovered Order `002` against all existing width-29 merged orders (`pool:010`, `pool:033`, `order_028`, `kopp1921no681`) yields at most `3/29` coincidental position matches and `≤ 1` shared adjacency, confirming Order `002` is completely novel.

### 3.2 Calibrated C++20/OpenMP Pair-Bigram SA Solver & Width Sweep (`w = 17..36`)
We built a multithreaded C++20/OpenMP simulated-annealing solver optimizing an L1-resident `100 × 100` SWET dinome-bigram log-probability table estimated from `33,018` consecutive dinome pairs across the `116` prior wires in `targets/swet1921/validation.tsv` (zero overlap with `#9161`), with parity-aware block-relocate, pair-swap, cyclic-shift, and readout-order moves plus exhaustive local steepest-descent polish.
- **Calibration benchmark (5/5 = 100% exact recovery):** Tested blind on 5 real SWET wires (`w = 21, 24, 28, 29 [wire 616 truncated], 30`) truncated to `492` digits with the exact 10-wildcard mask of `#9161`. All 5 recovered the **exact ground-truth permutation** (`100%` of columns) in `2.6–2.8 s` each on 24 threads.
- **Width sweep on Cat `#9161` (`w = 17..36`):**

| Width `w` | Best SWET Pair-Bigram | Strict DVP 4-gram | Status |
|---:|---:|---:|---|
| `17` | `-1264.14` | `-3.9204` | noise |
| `18` | `-1251.69` | `-4.0782` | noise |
| `19` | `-1237.29` | `-3.8572` | noise |
| `20` | `-1231.93` | `-3.6434` | noise |
| `21` | `-1234.10` | `-3.8262` | noise |
| `22` | `-1222.65` | `-3.9447` | noise |
| `23` | `-1190.38` | `-3.7795` | noise |
| `24` | `-1197.05` | `-3.9287` | noise |
| `25` | `-1189.71` | `-3.8458` | noise |
| `26` | `-1186.03` | `-4.0169` | noise |
| `27` | `-1199.81` | `-3.8949` | noise |
| `28` | `-1181.01` | `-3.8334` | noise |
| `29` | ` -930.82` | `-3.0016` | **BREAK (Order 002)** |
| `30` | `-1169.31` | `-3.7445` | noise |
| `31` | `-1154.00` | `-4.1183` | noise |
| `32` | `-1165.64` | `-3.6181` | noise |
| `33` | `-1170.46` | `-3.6881` | noise |
| `34` | `-1154.89` | `-3.9138` | noise |
| `35` | `-1149.47` | `-3.8776` | noise |
| `36` | `-1138.52` | `-3.8831` | noise |

At `w = 29`, `492 = 29 × 16 + 28` (`28` columns of length `17`, `1` short column `col 28` of length `16`). Deep hybrid (`pair_bi + lm4`) polishing across `240` restarts (`2.5M` steps each) locked uniquely onto:

```text
Order 002 (w = 29): [13, 24, 0, 21, 5, 2, 1, 7, 10, 15, 25, 20, 28, 18, 26, 14, 6, 12, 23, 16, 19, 27, 8, 11, 4, 9, 3, 22, 17]
```

---

## 4. Independent Statistical Validation (`N = 5,000` Null Controls)

| Scorer | Observed | Ctrl 1a: Random `w=29` Perms (`N=5,000`) | `z` (RP) | Ctrl 1b: Shuffled CT Groups (`N=5,000`) | `z` (SH) | Beats |
|---|---:|---|---:|---|---:|---:|
| SWET Dinome-Bigram (`33,018` pairs) | `-930.82` | `-1495.31 ± 30.53` | `+18.49` | `-1489.51 ± 30.17` | `+18.52` | `0 / 5,000` |
| Held-Out SWET-Corpus 4-gram LM | `-2.3318` | `-3.8055 ± 0.1055` | `+13.97` | `-3.8174 ± 0.1031` | `+14.41` | `0 / 5,000` |
| Pure-Stdlib `train_N` Dinome LL | `-4.31644` | `-5.03122 ± 0.07076` | `+10.10` | `-5.00695 ± 0.06747` | `+10.23` | `0 / 5,000` |
| DVP Prose 4-gram LM (`swet_dvp.u32.gz`) | `-3.0016` | `-4.2884 ± 0.1514` | `+8.50` | `-4.2980 ± 0.1528` | `+8.48` | `0 / 5,000` |

**Dinome attestation (`targets/swet1921/key.tsv`):** `246` dinomes (`236` known + `10` `?`); **`67` active types = `49` attested `>= 2×` + `18` singletons (`1×`)**; `33` unused; `0` occurrences of `00`, `1` of `61` (from bare-ink slip `06126[2]`).

---

## 5. Complete Apparatus of Wireless Reception Slips (`20` Single-Digit Slips)

Every single non-wildcard discrepancy (`20 / 20`) in the 246-dinome decode is a **Hamming-distance-1 single-digit slip** (plus `1` missing encoder letter `д` in `. ва` = `два`), with `6` of the `20` clustered in the two groups (`p. 133 R09C1–C2: 63372 29794`) immediately following the `.....` radio fadeout at `R08C6`:

| Dinome # | Raw → Expected | Gloss | Exact Scan Coordinate | Slip |
|---:|---|---|---|---|
| `5` | `61` → `51` | `леж?вы -> лежавы` | `p133R06C1:06126[2]` | `6->5` |
| `12` | `32` → `38` | `втоинго -> второго` | `p133R07C2:26368[1]` | `2->8` |
| `15` | `95` → `93` | `шиятого -> пятого` | `p133R04C2:05504[2]` | `5->3` |
| `59` | `40` → `50` | `четые -> четыре` | `p133R04C2:05504[5]` | `4->5` |
| `81` | `56` → `51` | `августси -> августа` | `p133R09C1:63372[1]` | `6->1 (post-fadeout burst)` |
| `96` | `33` → `23` | `июпоя -> июня` | `p133R09C1:63372[2]` | `3->2 (post-fadeout burst)` |
| `118` | `79` → `72` | `нупи -> нуль` | `p133R03C6:19923[2]` | `9->2` |
| `121` | `24` → `94` | `милмонов -> миллионов` | `p133R06C2:47242[5]` | `2->9 (ink overwrite 2/9/7)` |
| `125` | `73` → `53` | `жрок -> марок` | `p133R09C1:63372[4]` | `7->5 (post-fadeout burst)` |
| `134` | `59` → `58` | `дть -> два` | `p133R14C4:30914[3]` | `9->8` |
| `138` | `56` → `59` | `девяси -> девять` | `p133R12C5:46566[2]` | `6->9` |
| `159` | `48` → `58` | `дна -> два` | `p133R08C4:98654[5]` | `4->5` |
| `163` | `54` → `34` | `подрофную -> подробную` | `p133R05C6:56217[1]` | `5->3` |
| `175` | `06` → `07` | `взяте -> взял` | `p133R16C6:20960[4]` | `6->7` |
| `182` | `67` → `47` | `стомон?коан -> стомоняков` | `p133R12C5:46566[5]` | `6->4` |
| `183` | `71` → `91` | `буля -> для` | `p133R09C2:29794[3]` | `7->9 (post-fadeout burst)` |
| `197` | `59` → `55` | `ше?оть -> шестого` | `p133R09C2:29794[4]` | `9->5 (post-fadeout burst)` |
| `212` | `41` → `91` | `шава -> два` | `p133R09C2:29794[5]` | `4->9 (post-fadeout burst)` |
| `217` | `04` → `09` | `зарся -> зарх` | `p133R02C6:88904[5]` | `4->9` |
| `240` | `04` → `64` | `могисявскому -> могилевскому` | `p133R12C6:65606[4]` | `0->6` |

---

## 6. Unedited Raw Decode, Cleaned Reading & Translation

**Unedited Raw Bare-Ink Decode (`246` dinomes):**
```text
длялеж?вываша?втоинго?шиятогоиюля?р.вачетыретринульд?бьчетыренульодин?мьичетыенульодин?семначинаясавгустсипрошлогогодапопервоеиюпоясегогодазакупленонатривосемьнупимилмоновжрокуплоченодтьдевясивосемьосталосьуплатитьвосемьднаподрофнуюведомостьвзятестомон?коанбуляпередачивамше?отьиюлянродинде?ятьшаваазарся.нршест?одинтрипередаетсямогисявскому.
```

**Cleaned Russian Reading (`40/69 = 58.0%` exact bare-ink words):**
> Для Леж[а]вы. Ваша [от] вто[ро]го [и] [п]ятого июля [н]р. [д]ва четыре три нуль д[ро]бь четыре нуль один [се]мь и четы[р]е нуль один [во]сем[ь]. Начиная с август[а] прошлого года по первое ию[н]я сего года закуплено на три восемь ну[ль] мил[ли]онов [ма]рок; уплочено д[ва] девя[ть] восемь; осталось уплатить восемь д[в]а. Подро[б]ную ведомость взя[л] Стомон[я]ко[в] [д]ля передачи вам ше[ст]о[го] июля. Нр один де[в]ять [д]ва а. Зар[х]. Нр шест[ь] один три передается Моги[ле]вскому.

**English Translation:**
> For Lezhava. Your [telegrams] of 2 and 5 July, No. 2430/4017 and 4018. From August of last year through 1 June of this year, purchases totaled 380 million marks; 298 [million] have been paid; 82 [million] remain to be paid. Stomonyakov took the itemized statement for delivery to you on 6 July. No. 192a. Zarkh. No. 613 is being transmitted to Mogilevsky.
