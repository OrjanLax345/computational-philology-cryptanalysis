# Track 28B — Cardinal Luigi d'Este (1584, `BnF Cinq Cents de Colbert 338`, `p. 435` & `p. 504`, `Cat #1572`) — Rev 2

**Date:** `2026-12-21`  
**Revision:** **Rev 2** (resolves all 5 blockers from Rev-1 visual audit)  
**Verdict:** **`ARCHIVAL_TRANSCRIPTION_AND_KEY_AUDIT`**  
*(Honest Gate-1 Attribution: NOT a blind new break — both `p. 435` and `p. 504` carry contemporary 1584 marginal decipherments and are cited in `targets/este1585/NOTES.md` L66–68 as having been used internally to fix shape names and run test `V2` on `p. 504` [`0.777` chars / `0.634` words]. However, neither page has a published canonical transcription or key-dispute audit in `targets/este1585/`.)*

---

## 1. Visual Verification Plate (Local QA Only)

- `renders/este1584_verification_plate.png` (`1960×1260`, zero BnF images redistributed publicly)
- Five user-uploaded Gallica scans SHA-256 indexed in `este1584_p435_p504_verified.json` (`p433, p435, p461, p492-493, p504`).

---

## 2. Gate-1 Audit (`targets/este1585/` & live `gh api`)

- **`targets/este1585/`** covers `pp. 513, 517–518, 523` of `Colbert 338` and `BnF fr. 16041 ff. 271, 272r, 272v`.
- Live `gh api` queries: `Metz este = 0`, `Armagnac este = 0`.
- `validation.txt` L12 records `V2` on `p. 504` (`0.777` chars vs `0.332` control, below `0.85` threshold); no canonical transcription TSV/JSON of `p. 435` or `p. 504` is committed in `targets/este1585/`.

---

## 3. Rev-2 Date Correction (`p. 504` vs facing `p. 505`)

- **Retracted Rev-1 attribution:** The **`4. decemb. 1584.`** header visible at top-right of the spread belongs to **facing `p. 505`**, a separate letter signed **`D'Ossat`** (*"De Rome ce 4. Decembre 1584."*).
- **Actual `p. 504` date line (left page, signed `Luigi Card. d'Este`):** reads **`de Tivoly ce [...] de Decembre 1584`** (exact day-of-month illegible/ambiguous on the 1300px spread; mirrored show-through of recto `p. 503`'s archivist header on the top-left of `p. 504` reads **`[4? or 9?]. decemb. 1584.`**, blurred through paper). Do not claim an exact day without a higher-resolution scan of `p. 503`.

---

## 4. Four Rev-2 Key-Audit Findings for `targets/este1585/`

1. **`F1` (RETRACTED → `dl = l` confirmed):**
   - Rev-1's claim of `sig = d` vs `m` on `p. 504` L2–L3 is **retracted completely**. The glyph (circle with tall vertical stem and top bulb) is **`dl` (`= l`)**, identical to `dl` at the ends of `cardinal` (L2), `mareschal` (L3), and `leues` (L6). On L3, `dl zs` reads **`le`**, matching the 1584 margin **`que le mar.al d'Ampuille`**. Thus `p. 504` does **not** contradict `K-C02`'s `sig = m`.
2. **`F2` (RETRACTED `A=[fait]` → REPLACED WITH `BIGA = [pour]` CONFIRMED!):**
   - Rev-1's claim of barred `A = [fait]` on `p. 504` L7 is **retracted and replaced**. The large Lambda between `^ n N tt` (`sont`) and `zs ^ tt 13 zs` (`estre`) has **NO horizontal crossbar** — it is **`BIGA` (`= [pour]`)**, NOT `A` (`= [fait]`). The 1584 margin reads **`sont / pour estre enuoiez`**, and the next word `oo N f n k zs ^` decodes directly to **`enuoies`**.
   - **Independent confirmation:** This lifts `BIGA = [pour]` from **`(doubtful)`** (as currently flagged in `targets/este1585/NOTES.md` L28) with a clear, contemporary glossed witness.
3. **`F3` (`Ho = m` vs `# = i` separated + `#\t` comment-filter warning):**
   - On `p. 504` L4, the **first** cross-hatched sign is **`Ho`** (two vertical stems crossed by **ONE** horizontal bar → **`m`**) inside `rho al n Ho n o zs` = **`acomode`** (margin: *`s'estoit accommodé`*; cf. `p. 435` `Ho s # dl` = `meil...`).
   - Only the **second** cross-hatched sign (`#`, two vertical stems crossed by **TWO** horizontal bars → **`i`**) in `# zs` = **`ie`** (*"Mais je [voy] bien"*) and the `#` in `p. 435` L16 (`iusques`) are **`# = i`**.
   - **Loader warning retained:** `targets/este1585/key.tsv` L20 and `key-p517.tsv` L19 begin the `# = i` row with `#\t`, so naive `startswith("#")` silently drops `# = i` (use `startswith("# ")`!).
4. **`F4` (`p. 435` last cipher line `L16`, `31` signs, zero key edits):**
   - `o zs al 10 rho sq zs rho f # f ^ x f zs ^ rho al zs x f zs ^ rho S rho k zs ^ tt zs`
   - Decodes directly with `K-C02` (`31/31 = 100.0%`) to **`dechapeauiusquesacequesamaieste`** (*"de chapeau jusques à ce que sa maiesté"*), matching the contemporary 1584 decipherment directly beneath it.

---

## 5. Clean Rev-2 `p. 504` Transcription & Honest Anomalies

- **`172` tokens excl. `/` word separators** (`163` transcribed + `9` honest `?` gutter-clipped/obscured markers): `K-C01` covers **`163/163` (`100.0%`)**; `K-C02` covers **`163/163` (`100.0%`)**.
- **Margin anchor exact-substring char score:** **`110/118 = 0.932`** (`du cardinal`, `que le mareschal`, `et que les quatre`, `soldats [qui] ont este leues a`, `sont [pour] estre enuoies audict ma` all **100%** verbatim).

```text
L1: Z oo N al n 13 / zs / ^ / x f zs / N n f ?
    -> encor e s que nou?
L2: N al f zs f rl / dl zs / tt 13 / oo ^ / o f / al rho 13 o k N rho dl / o f 13 zs ?
    -> ncueul le tr es du cardinal dure?
L3: # m N f al / x f zs / dl zs / ss rho 13 zs ^ al 10 rho dl / o eps N 3 k rl ?
    -> ignuc que le mareschal danuil?
L4: ? zs ^ tt n k ? tt rho al n Ho n o zs / ss rho k ^ / # zs f n 14 tri ?
    -> ?estoi?tacomode mais ieuoib?
L5: zs N al zs / Z7 / zs N zs ^ tt oo tt / x f zs / rl zs ^ / x f rho tt 13 zs / ss ?
    -> ence [qui] enestet que les quatre m?
L6: ^ n dl o rho tt ^ / Z7 / n N tt / zs ^ tt oo / dl oo f zs ^ / rho ?
    -> soldats [qui] ont este leues a?
L7: ^ n N tt / BIGA / zs ^ tt 13 zs / oo N f n k zs ^ / rho f o k al tt / ss rho
    -> sont [pour] estre enuoies audict ma
L8: ? rho dl / M Z
    -> ?al
```

**Honest anomalies logged without forcing the key:**
- `L1`: explicit slashes around `encor / e / s / que / nou?` (opening-word spacing slip or null/filler).
- `L2`: `N al f zs f rl` (`ncueul`) is anomalous/unresolved; `o f 13 zs ?` (`dure?`) at the right gutter aligns with `d'Arm...`.
- `L3`: `# m N f al` visibly carries `+` (`f = u`) → `ignuc` for margin `Armaignac` (likely clerk slip for `rho = a`); `o eps N 3 k rl ?` → `danuil?` for margin `d'Ampuille` (Damville).
- `L4`: `# zs f n 14 tri ?` → `ieuoib?` (*"je voy bien"*, `v/u = f`), vs margin `croy` or `voy`.
- `L6`: the `dl` (`= l`) stem in `soldats` is partly obscured by an `L5` descender above it.
- `L8`: faded glyphs before `rho dl` (`al`) marked `?`, followed by nulls `M Z`.

## 6. Replay & License

- Deterministic MIT-licensed replay: `python replay_este1584_p435_p504.py` (`REPLAY_OK: 0 errors`).
- *Credit: Satoshi Tomokiyo (`henryiii.htm`), Brice Dudout (`targets/este1585/`), Bibliothèque nationale de France (`Cinq cents de Colbert 338`, via Gallica).*
