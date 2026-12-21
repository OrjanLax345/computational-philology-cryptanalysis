# `este1585` (cat. #1572) key-audit note: Colbert 338 `p. 504` (`172` signs: `163` read + `9` `?`) and `p. 435` L16 (`31` signs)

**Status:** **Archival transcription & key audit** (NOT a new blind break — both `p. 435` and `p. 504` carry contemporary 1584 marginal decipherments and are already noted in `targets/este1585/NOTES.md` as shape-naming pages; `validation.txt` records test `V2` on `p. 504`).  
**License:** All JSON data, transcripts, and the replay script accompanying this note are released under the **MIT License**. No BnF/Gallica images are attached or redistributed.  
**Credit:** Satoshi Tomokiyo (*Cryptiana*, `henryiii.htm`), Brice Dudout (`targets/este1585/`), and Bibliothèque nationale de France (`Cinq Cents de Colbert 338`, `btv1b10033937d`).

## Key-Audit Findings Relevant to `targets/este1585/`

1. **`BIGA` (large unbarred Lambda) = `[pour]` independently confirmed on `p. 504` L7.**
   - Currently marked `(doubtful)` in `targets/este1585/NOTES.md` line 28. On `p. 504` L7, the large Lambda between `^ n N tt` (`sont`) and `zs ^ tt 13 zs` (`estre`) has **no horizontal crossbar** — it is **`BIGA` (`= [pour]`)**, not barred `A` (`= [fait]`). The 1584 margin literally reads `sont / pour estre enuoiez`, and the following word `oo N f n k zs ^` decodes directly to `enuoies` (followed by `rho f o k al tt / ss rho` = `audict ma[reschal]`).
2. **`dl` (`= l`, circle with tall stem and top bulb) consistent on `p. 504` L2, L3, and L6.**
   - On `p. 504` L3, `dl zs` reads **`le`** (matching the 1584 margin `que le mar.al d'Ampuille`), matching `dl` at the ends of `cardinal` (L2), `mareschal` (L3), and `leues` (L6). Thus `p. 504` does not contradict `K-C02`'s `sig = m`.
3. **`Ho` (`= m`, single crossbar) vs `#` (`= i`, double crossbar) cleanly separated on `p. 504` L4 (+ `#\t` loader warning).**
   - The first cross-hatched sign on L4 (`Ho`, two vertical stems with **one** horizontal bar) sits inside `rho al n Ho n o zs` = **`acomode`** (margin: `s'estoit accommodé`; cf. `p. 435` `Ho s # dl` = `meil...`).
   - Only the second sign (`#`, **two** horizontal bars) in `# zs` = **`ie`** (*"Mais je [voy] bien"*) and the `#` in `p. 435` L16 (`iusques`) are **`# = i`**.
   - Loader warning: `targets/este1585/key.tsv` L20 and `key-p517.tsv` L19 begin the `# = i` row with `#\t`, so naive `startswith("#")` silently drops `# = i` (use `startswith("# ")`).
4. **`p. 435` last cipher line (`L16`, `31` signs, zero edits to `K-C02`):**
   - `o zs al 10 rho sq zs rho f # f ^ x f zs ^ rho al zs x f zs ^ rho S rho k zs ^ tt zs`
   - Decodes verbatim to `dechapeauiusquesacequesamaieste` (*"de chapeau jusques à ce que sa maiesté"*), matching the contemporary 1584 decipherment directly below it.

## Date Note for `p. 504`

- **`p. 504`** (left page, signed `Luigi Card. d'Este`) reads **`de Tivoly ce [...] de Decembre 1584`** (exact day-of-month illegible/ambiguous on the 1300px spread; mirrored show-through of recto `p. 503`'s header reads `[4? or 9?]. decemb. 1584.`, blurred through paper).
- Note that the crisp **`4. decemb. 1584.`** header at top-right of the spread belongs to **facing `p. 505`**, a separate letter signed **`D'Ossat`** (*"De Rome ce 4. Decembre 1584."*).

## Canonical `p. 504` (`December 1584`, slash-separated `/` — `172` tokens: `163` read + `9` `?`)

- `K-C01` and `K-C02` both cover **`163/163` (`100.0%`)** of transcribed signs; margin anchor exact-substring char score: **`110/118 = 0.932`**.
- Reproduced deterministically via `replay_este1584_p435_p504.py` (MIT License, stdlib only, reading `targets/este1585/key.tsv` and `key-p517.tsv`).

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

**Unemended ink anomalies logged transparently:** `L1` slashes around `encor / e / s`; `L2` `ncueul` (unresolved) and gutter-clipped `dure?` (`d'Arm...`); `L3` `# m N f al` visibly bears `+` (`f = u` → `ignuc` for `Armaignac`, likely clerk slip for `rho = a`) and `danuil?` (`d'Ampuille` / Damville); `L4` `ieuoib?` (`je voy bien`, `v/u = f`); `L6` `dl` stem in `soldats` partly obscured by an `L5` descender; `L8` faded glyphs before `rho dl` (`al`) marked `?`, followed by nulls `M Z`.
