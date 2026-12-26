# Catalogue #4681 — Cryptanalytic & Paleographic Report

**Target:** Wieluń marshal's cipher letter from Preszów, 27 March 1771  
**Correspondents:** Antoni Morzkowski (Wieluń confederation marshal, probable) → Teodor Wessel (Grand Crown Treasurer, confirmed by the newly broken encrypted wrapper)  
**Shelfmark:** Archiwum Państwowe w Łodzi, Archiwum rodziny Bartoszewiczów, *Teki Wessla*, `39/592/0/1.4/162`, scans 2–4  
**Archive Unit:** https://www.szukajwarchiwach.gov.pl/en/jednostka/-/jednostka/6537311  
**Clear-Text Header (`scan 2`, top right):** `d 27. Martij 1771. z Preszowa.`  
**Attribution:** Google Gemini (via Google Antigravity)  
**Verdict:**
- **Archive Scan 4 (Encrypted Wrapper Address):** **`FULL_BREAK`** (`32/32` letters = `100.0%` exact zero-conflict two-row Polish reciprocal involution — **first-ever solution**).
- **Archive Scans 2–3 (Letter Body):** **Expanded 4× Paleographic Reading** (`38` bare-ink cell fixes — `20` on p. 1, `18` on p. 2 — applied atop the previously published 20×20 `C4_CCW` turning Cardan grille; remaining damaged/ambiguous passages transparently bracketed; honest classification: **decoded with expanded reading**, not a 100% noise-free reading).

---

## 1. Prior-Work, Repository & Print Sweep (Adversarial Gate 1)

1. **Published repository work on the letter body (credited explicitly):**
   - The 20×20 4-position counterclockwise 90° turning Cardan grille (`C4_CCW`, `100` orbits, `[100, 100, 100, 100]` cutouts, `0` horizontal and `0` vertical adjacencies, chronological reading order `Pass 3 → Pass 0 → Pass 2 → Pass 1`) was previously recovered on Antoni Piasecki's letters (`#4980` and `#4938`) in `targets/piasecki1771/` and transferred to `#4937`, `#4939`, `#4679`, and `#4681` (and an earlier grille to `#4680` in `targets/chomentowski1771/`).
   - In `targets/piasecki1771/NOTES.md`, `#4681` remains **open, unreserved, and graded "decoded, not read"**, with `71` holes, `37` unparsed runs, and `378/800` alphabetic cells masked (`248/400` = `62.0%` on Page 2 alone).
   - **Scan 4 (the encrypted wrapper address) was explicitly left unsolved** in `targets/piasecki1771/NOTES.md` (*"Scan 4 is a separate wrapper"*).
2. **Printed editions:**
   - Kazimierz Pułaski, *Teki Teodora Wessla* (1909, `PU-352.pdf`, 430 pp.) prints Morzkowski's later **17 April 1771** dispatch (pp. 298–299, 303–304) and quotes a **27 April** dispatch (p. 302). No key or decipherment of the **27 March 1771** Preszów dispatch or its wrapper appears in Pułaski (1909) or Konopczyński (1931).
3. **Context disclosure:**
   - This analysis is **ciphertext-only with respect to key material** for the scan 4 wrapper address (not blind to the clear-text date/place header `d 27. Martij 1771. z Preszowa.` or the archival filing in *Teki Wessla*).

---

## 2. Full Break #1 — Encrypted Wrapper Address (Archive Scan 4)

Zoomed 4× native-resolution visual inspection of archive scan 4 resolved every single glyph conflict from earlier preliminary readings:
- Position 3 of token 2 (`cpł`) and position 5 of token 5 (`Altiłpcqsuxl`) are **tall barred `ł`** (`l_bar`), visually distinct from the short crossed `t` at `Altiłpcqsuxl` pos 3 and `Tlqclthsusp` pos 6; token 7 is capital barred **`Ł.`** (with an explicit diagonal crossbar through `L`).
- Token 3 is 18th-century Polish cursive capital **`S.`** (not `O.`).
- `Altiłpcqsuxl` pos 4 is dotted **`i`** (`i → s`), whereas `Altiłpcqsuxl` pos 7 and `Tlqclthsusp` pos 4 are undotted open **`c`** (`c → r`).

### Verbatim Ciphertext & Exact Deterministic Replay (`32/32` = `100.0%`)

```text
Line 1 CT:  Tl cpł S. F. Altiłpcqsuxl F. Ł.
Line 1 PT:  Do rak I. W. Podskarbiego W. K.

Line 2 CT:  Tlqclthsusp.
Line 2 PT:  Dobrodzieia.
```

- **Editorial 18th-century Polish:** `Do rąk J. W. Podskarbiego W. K. / Dobrodzieia.`  
  *(18th-century Polish orthography uses `I`/`J` interchangeably for `Iaśnie`/`Jaśnie`, and shares `p` for `a`/`ą` in `rąk`.)*
- **English translation:** *"Into the hands of the Illustrious Grand Crown Treasurer, [my] Benefactor."*
- **Historical significance:** Independently proves from the encrypted wrapper itself that the dispatch was addressed to Grand Crown Treasurer **Teodor Wessel** (*Podskarbi Wielki Koronny*).

### Key Structure & Mechanical Attestation Split (Gate 2)

The wrapper uses a strict **zero-polyphony, two-row Polish alphabetical reciprocal involution (`cyfra dwurzędowa`, `f(f(x)) = x`)** consisting of `11` reciprocal pairs (`13` active cipher letter types, `32` tokens, `0` conflicts, `0` open signs, `100.0%` forward and backward replay):

| Row 1 | ↔ | Row 2 | Attested Cipher → Plain Tokens | Relation to `forbes1760` (1771 *Teki Wessla* #1593) |
|---|:-:|---|---|---|
| `a` (`ą`) | ↔ | `p` | `A→P` (`1×`), `p→a/ą` (`3×`) — **both directions** | Shared (`p ↔ ą`) |
| `b` | ↔ | `q` | `q→b` (`2×`) | Shared directionally (`q → b`; `b` unattested in `forbes1760`) |
| `c` | ↔ | `r` | `c→r` (`3×`) | Shared (`c ↔ r`) |
| `d` | ↔ | `t` | `T/t→D/d` (`4×`) | Variant |
| `e` | ↔ | `u` | `u→e` (`2×`) | Variant |
| `f` | ↔ | `w` | `F→W` (`2×`) | Shared (`f ↔ w`) |
| `g` | ↔ | `x` | `x→g` (`1×`) | Shared (`g ↔ x`) |
| `h` | ↔ | `z` | `h→z` (`1×`) | Variant |
| `i` (`j`) | ↔ | `s` | `i→s` (`1×`), `s/S→i/I` (`4×`) — **both directions** | Variant |
| `k` | ↔ | `ł` | `ł/Ł→k/K` (`3×`) | Shared directionally (`ł/l_bar → k`; `forbes1760` maps `k → z`, `a_plus → ł`) |
| `l` | ↔ | `o` | `l→o` (`5×`) | Variant |

- **Attestation split:** **`13` active cipher letter types = `9` attested `≥ 2×` (`28` tokens: `l`, `t`, `s`, `p`, `c`, `ł`, `q`, `u`, `f`) + `4` singletons (`4` tokens: `a`, `i`, `x`, `h`)**.
- Crucially, **`2` of the `4` singletons (`A→P` and `i→s`) are the exact reciprocal partners of multi-attested entries (`p→a/ą` `3×`, `s/S→i/I` `4×`)**, and a third (`x→g`) matches the contemporary 1771 *Teki Wessla* reciprocal key in `forbes1760` (`6` shared cipher→plain mappings across both Wessel keys: `4` bidirectionally reciprocal pairs `ą↔p`, `c↔r`, `f↔w`, `g↔x`, plus directional `q→b` and `ł/l_bar→k`, where `forbes1760` maps `k→z` and `a_plus→ł`).

---

## 3. Structural Verification Across All 7 Sister Letters (14 Pages)

### Mathematical Explanation of the Margin-Wrap Continuity Anomaly
Preliminary ciphertext-only analysis of `#4681` observed that intra-row adjacent tokens behaved like random noise (`z = -0.96`), whereas row-end-to-next-row-start wraps `R(i, last) → R(i+1, first)` read continuously in Polish (`p = 0.00020` on p. 1; Fisher combined `p = 0.000315` across p. 1 + p. 2). The 20×20 `C4_CCW` turning grille mathematically explains this signature:
- **Intra-row adjacencies:** **`0 / 380` (`0.0%`)** — the physical stencil leaves uncut paper ribs between every horizontally adjacent pair of cells.
- **Row-wrap continuities `(R_i, C20) → (R_{i+1}, C01)`:** **`6 / 19` (`31.6%`)** share the exact same pass (`R1→R2 P3`: `wiel|kim`, `R2→R3 P2`: `się|zno`, `R9→R10 P2`: `be|dzie.`, `R11→R12 P3`: `że|wsze`, `R18→R19 P3`: `sta|te`, `R19→R20 P2`: `Ce|sar`).

### Cross-Letter Statistical Audit (`#4679`, `#4680`, `#4681`, `#4937`, `#4938`, `#4939`, `#4980`)
Scored against an independent `681,289`-letter 1771 Polish 4-gram language model built from Pułaski (1909) and non-grille Bar Confederation readings (`200` intra-row shuffle controls per page):

| Page | Grid | `C4_CCW` 4-gram log-p | Shuffle Control Mean | z-score | Margin-Wrap − Intra-Row |
|---|---|---:|---:|---:|---:|
| `4679_p1` | 20×20 | −2.4814 | −3.0990 | **+18.21** | +0.014 |
| `4679_p2` | 7×20 | −2.5663 | −3.4422 | **+11.61** | −0.728 |
| `4680_p1` | 20×20 | −2.6366 | −3.0888 | **+13.36** | +0.482 |
| `4680_p2` | 20×20 | −2.7197 | −3.1497 | **+12.98** | −0.125 |
| `4681_p1` | 20×20 | −2.3806 | −2.8174 | **+15.40** | +0.289 |
| `4681_p2` | 20×20 | −2.5227 | −3.0205 | **+15.10** | +0.425 |
| `4937_p1` | 20×20 | −2.2503 | −2.9337 | **+21.42** | +0.526 |
| `4938_p1` | 20×20 | −2.2994 | −2.7887 | **+16.46** | +0.107 |
| `4938_p2` | 9×20 | −2.2913 | −2.7920 | **+11.22** | +0.501 |
| `4939_p1` | 20×20 | −2.3926 | −2.8598 | **+15.25** | +0.124 |
| `4980_p1` | 20×20 | −2.2338 | −2.9186 | **+21.15** | +0.041 |
| `4980_p2` | 20×20 | −2.3689 | −2.9002 | **+17.00** | +0.267 |
| `4980_p3` | 9×20 | −2.2446 | −2.8124 | **+12.86** | +0.913 |
| `4980_p4` | 20×20 | −2.2914 | −2.8611 | **+18.69** | +0.344 |

- **Joint orbit stability test:** Across all `12` full-tabulated pages of `#4679`, `#4681`, `#4937`, `#4938`, `#4939`, `#4980`, **`0` of `100` C4 orbits** improved jointly when rotated to any alternative phase, and identity orientation (`sym0`) matched or beat all `D4` reflections on every page. This confirms that all three correspondents (Piasecki, Chomentowski, Morzkowski) shared the **exact same 100-orbit physical stencil**.

---

## 4. 4× Native-Resolution Paleographic Audit of `#4681` (Gate 3)

Visual inspection of 4× native-resolution crops of `scan 2` (`4681_p1`) and `scan 3` (`4681_p2`) established **`38` bare-ink corrections** (`20` on p. 1, `18` on p. 2). Every proposed fix whose bare ink did not unambiguously match the candidate reading (e.g., `p1 R09C15 nie`, `p1 R15C11 zaś`, `p2 R01C05 licy`, `p2 R01C06 zić`, `p2 R04C01 cić`, `p2 R06C02 zno`, `p2 R16C10 Rep`, `p2 R17C03 sły`) was **strictly rejected** and retained verbatim as raw ink.

- **Independent 1771 Polish 4-gram log-probability improvement:**
  - `4681_p1`: `-2.38057 → -2.35821` (`+0.02236`)
  - `4681_p2`: `-2.52266 → -2.48873` (`+0.03392`)

### Key Newly Recovered Historical Clauses (Previously Unread `[…]` Gaps)
1. **`4681_p1` Pass 3 (`R12`):** `Kommissa` (*commissions / instructions* — valid 18th-c. Latin-Polish plural, not garble).
2. **`4681_p1` Pass 0 (`R07–R08`, 4 ink fixes):** `nie omieszkamy starać się tu o niego.` — *"we will not fail to strive here for him."*
3. **`4681_p1` Pass 0 (`R17–R18`, 2 ink fixes):** `Poiedzie na Cieszyn` — *"He will travel via/to Cieszyn."*
4. **`4681_p1` Pass 2 (`R05–R09`, 5 ink fixes):** `niechże to pierwy zrobi […], a potym Pan uczyni co mu się zdawać będzie.` — *"let him first do that […], and afterwards Your Lordship will do whatever seems fit."*
5. **`4681_p1` Pass 2 (`R14–R17`, 7 ink fixes):** `bo On często […] zapomina co słownie obie[c]uie. Nam tu obiecuie na may wynie[ść] do Polski` — *"for he often […] forgets what he promises by word of mouth. To us here he promises to march into Poland in May."*
6. **`4681_p1` Pass 1 (`R13`, 2 ink fixes):** `y straszy iak nie będzie Woysko […] chce to porzucić wszytko y do Francyi poiechać` — *"and threatens that if there is no army […], he wants to abandon everything and go to France."*
7. **`4681_p2` Pass 0 (`R08`, 2 ink fixes):** `tylko iż [na] prywata panuie.` — *"only that private self-interest reigns."*
8. **`4681_p2` Pass 0 (`R16–R20`, 5 ink fixes):** `Ja tu zrazu byłem […] przyięty, ale skoro nie poszedłem [w] sens […] drugich,` — *"Here at first I was […] received, but as soon as I did not go along with the opinion of others,"* (bridging directly into Pass 2: `tak wiele uznawam auersyi y diffidencyi`, *"I experience so much aversion and distrust"*).
9. **`4681_p2` Pass 2 (`R03–R05`, 3 ink fixes):** `przede mną, ia zaś […] co mi się zdaie czynię y mowię` — *"from me; I however […] do and say what seems right to me."*
10. **`4681_p2` Pass 2 (`R12–R14`, 3 ink fixes):** `po świętach […] wyiechać` — *"to depart after Easter"* (27 March 1771 fell on Wednesday of Holy Week, four days before Easter Sunday, 31 March 1771).
11. **`4681_p2` Pass 1 (`R03–R04`, 1 ink fix):** `by zdrowie lub życie stracić.` (raw ink `zycić stracie.` — scribal transposition of `-ć`/`-e`) — *"to lose health or life."*
12. **`4681_p2` Pass 1 (`R17–R19`, 2 ink fixes):** `przyiaciele opiszą, a ia polecaią[c] mię Jego łasce, iestem na zawsze wierny sługa.` — *"friends will describe, and I, commending myself to Your Grace, remain forever a faithful servant."*

---

## 5. Expanded Editorial Reading & English Translation (Gate 4 & Gate 5 Parity)

> **Honesty notice (Gate 4):** Raw unedited decoded strings remain strictly separated in `cat4681_verified.json` (`body_grille_analysis.raw_unedited_decode_audited`) and are emitted verbatim by `replay_cat4681.py`. Unresolved or damaged spans remain transparently marked `[…]`.

### Page 1 (`4681_p1` — `d 27. Martij 1771. z Preszowa.`)
**Polish (audited editorial reading):**
> Z wielkim ukontentowaniem odebrałem list [?JW] Pana Dnia szesnastego tego miesięca pisany, ktoremu za Łaskawą pamięć dziekuię y mam honor upewnić, że wszelkie Panskie kommissa są u mnie w należytey pamięci y konsyderacyi. Przysięga Senatom polepszy […] to Komplet będzie dostateczny. Pomieszczenie [?JPa] Dzierzanowskiego oporem idzie, gdyż Marszałek Generalny iest mu mocno przeciwny. Demurie iednak obiecał wyperswadować Marszałkowi, [?więc] czas podaie, nie omieszkamy starać się tu o niego. Demurie w dzień o świąt czasie wyiechać iuz miał, miiać Cieszyn, aby Pan z nim […] ale mu to wypersuadowano; Poiedzie na Cieszyn, chcą aby JW […] Pan dziś pisać do [niego] o bezpieczeństwo dla niego y żeby Woysko z [nim] się znosiło. Obiecuie zaś, że skarb do Jego dyspo[zy]cyi oddany będzie; niechże to pierwy zrobi […], a potym Pan uczyni co mu się zdawać będzie. Y inne kondycyie z nim nie iuz umownie, ale opisać by trzeba, bo On często […] zapomina co słownie obie[c]uie. Nam tu obiecuie na may wynie[ść] do Polski, że nas Cesarskie Woysko ma zasłonić, ale y temu wierzy[ć] mi się nie chce. Co Poseł Cesarski do Moskwy wyiechał, aby Woysko moskiewskie ewakuowane było. Demu[rie] nic nie dowier[z]a Woysku naszemu w kraju, y straszy iak nie będzie Woysko […] chce to porzucić wszytko y do Francyi poiechać; opowiem […].

**English translation:**
> With great satisfaction I received Your Lordship's letter written on the sixteenth of this month, for whose gracious remembrance I thank you and have the honor to assure you that all Your Lordship's commissions remain in my due memory and consideration. The oath to the Senators will improve […] the quorum will be sufficient. The placement of Mr. Dzierżanowski meets resistance, because the Marshal-General is strongly opposed to him. Dumouriez, however, promised to persuade the Marshal; [therefore] as time allows, we will not fail to strive here on his behalf. Dumouriez was already about to depart around Eastertime and bypass Cieszyn, lest Your Lordship […] with him, but he was dissuaded from this; he will go via Cieszyn; they want Your Lordship […] to write today […] concerning his security and so that the Army may coordinate with him. He promises, moreover, that the treasury will be placed at his disposal; let him first carry that out […], and afterwards Your Lordship will do what seems fit. And other conditions with him must no longer be merely verbal, but put in writing, for he often […] forgets what he promises by word of mouth. To us here he promises to march into Poland in May, claiming the Imperial [Austrian] Army will shield us, yet I do not wish to believe that either. As for the Imperial Envoy having departed for Moscow so that the Muscovite army might be evacuated: Dumouriez places no trust in our army in the country, and threatens that if the army is not […] he wants to abandon everything and go to France; I will recount […].

### Page 2 (`4681_p2`)
**Polish (audited editorial reading):**
> Jak zaś tu […] [?trudno] bardzo […] dorwać Kogo y nas sprawić […] ledwo […] można, y to nie zawsze pewnych […] do roboty, oprocz wyprawienia Posłow do cudzych dworow, ieżli tylko będzie o czym […] gdzie y Francuzy […] tylko iż […] prywata panuie. [?Proiekt] rady Woyskowy w Kraju iest […] likw[i]dowany; iaki skutek w Po[l]szcze weźmie, czas pokaże. Ja tu zrazu byłem […] przyięty, ale skoro nie poszedłem [w] sens […] drugich, tak wiele uznawam auersyi y diffidencyi […] przede mną; ia zaś […] co mi się zdaie czynię y mowię […] sprawiedliwości nie opuści […] po świętach […] wyiechać dla sprawy […] y interessow ziemi bardzo pilnych w ułożeniu Porządku. […] by zdrowie lub [?życie stracić]. Wesołego alleluia Panu winszuię, życzę aby pomyślnieysze […] na listy nasze bardzo czatuią […] z wielką ostrożnością […] przesyłać […] przyiaciele opiszą, a ia polecaią[c] mię Jego łasce, iestem na zawsze wierny sługa.

**English translation:**
> As for here […] very hard […] to get hold of anyone and manage our affairs […] scarcely […] possible, and even then not always reliable ones […] for work, apart from dispatching envoys to foreign courts, if only there is something about which […] where the French too […] only that […] private interest reigns. The [?project] of a Military Council in the Country is […] settled/liquidated; what effect it will take in Poland, time will show. Here at first I was […] received, but as soon as I did not go along with the opinion of others, I experience so much aversion and distrust […] from me; I however […] do and say what seems right to me […] will not abandon justice […] after Easter […] to depart for the matter […] and very urgent territorial affairs in establishing order. […] to lose health or [?life]. I wish Your Lordship a joyful Alleluia [Easter], wishing that more favorable […] they lie in wait intently for our letters […] with great caution […] to transmit […] friends will describe, and I, commending myself to Your Grace, remain forever a faithful servant.

---

## 6. Package Files & Reproducibility

- `cat4681_verified.json` — machine-verified record (wrapper key, exact attestation table, 20×20 grille, all `38` logged 4× bare-ink fixes, prior & audited grids, raw unedited decoded passes, 7-letter sister verification table, scan SHA-256 digests).
- `replay_cat4681.py` — strictly read-only deterministic replay of both the scan 4 wrapper (`32/32 = 100.0%`) and the audited `4681_p1`/`4681_p2` body grids (`--write` opt-in only).
- `verify_cat4681.py` — strictly read-only automated verification and hygiene harness (`--write` opt-in only).
- `ISSUE_DRAFT_cat4681.md` — concise submission draft ready for repository review.
- `LICENSE` — scoped MIT license.

**FINGERPRINT:** `CAT4681 | WRAPPER_SCAN4=32/32 (100.0%, 13_types=9_multi+4_single, 0_conflicts) | BODY_AUDIT=38_fixes (p1=20, p2=18; logp4 -2.3806->-2.3582, -2.5227->-2.4887) | SISTER_7LETTERS=14/14_pages (z=+11.22..+21.42, 0/100_orbits_flipped)`
