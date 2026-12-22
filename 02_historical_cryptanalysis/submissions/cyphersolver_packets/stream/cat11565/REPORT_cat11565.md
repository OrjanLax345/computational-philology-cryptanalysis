# Catalogue 11565 (WVO nr. 126): Complete Decipherment Report

**License:** MIT License (see `LICENSE`).

## 1. Identification & Archival Metadata

- **Catalogue ID:** 11565 (`WVO nr. 126`)
- **Archive & Shelfmark:** Sächsisches Hauptstaatsarchiv Dresden, Geheimer Rat (Geheimes Archiv), Loc. 8510/5, Schreiben, f. 138r–140v
- **Cipher Location:** Postscript on **f. 139** (PDF page 4 of `00126.pdf`), 8 crisp lines totaling **240 cipher tokens** across **25 distinct glyphs**, closing `Datum ut in lit. — Wilhelm printz zu Uranien`
- **Sender / Recipient:** William of Orange to Elector August of Saxony
- **Date / Place:** 16 September 1564, Brussels (main letter f. 138r–140v responds to rumours of a hunting accident; cipher postscript carries confidential news from Spain)
- **Language:** Early New High German (ENHG)
- **Verdict:** **`FULL_BREAK`** (`complete`: 240/240 = 100.0% tokens mapped deterministically; 236/240 = 98.3% clean literal sense; 4/240 = 1.7% transparently flagged copyist/encoding anomalies)

## 2. Prior Art & Sibling-Letter Comparison

- Project catalogue notes (`docs/solve/11565.html`) record that no decipherment was noted for this postscript and direct attention to four sibling letters: WVO 71, 74, 98, and 153.
- On the scan of f. 139 itself, a later faint pencil hand wrote `e e r e` above `L1#4–7` (`v v 3 v`) and `e` above `L1#14` (`v`), stopping after five letters; that guess (`v = e, 3 = r`) is incorrect and never yielded a reading.
- **Sibling inspection results:**
  - **WVO 71** (25 July 1562): clear letter from August to William; no cipher.
  - **WVO 74** (13 August 1562, f. 17–21v; printed summary in `00074_ed.pdf`): cipher postscript on f. 18 with contemporary decipherment on f. 19. Uses an **earlier, distinct 1562 cipher alphabet**.
  - **WVO 98** (13 March 1563, f. 65–69v): cipher postscript on f. 66 with contemporary decipherment on f. 67. **Same 1563–1566 Orange–Saxony cipher system** (confirming `0=a, 1=h, 2=i, 3=e, 4=o, 5=u, 6={s/b}, 8=w, 9=t, θ=r, Λ={l/m}, Q=g, w=[das]`).
  - **WVO 153** (1 September 1566, Loc. 9819/5, f. 1–7v): 16-line cipher postscript on f. 4 with two contemporary decipherments (f. 5, f. 7). **Same 1563–1566 Orange–Saxony cipher system**, additionally confirming the nomenclator word/title signs **`K=[die]`**, **`M=[und]`**, **`w=[das]`**, **`R=[E. L.]`** (*Euer Liebden*), and sibling-only **`B=[der]`**.

## 3. Cipher Statistics & Key Table

- **Total tokens:** 240 across 8 lines (34, 28, 30, 30, 29, 33, 28, 28)
- **Distinct glyphs:** 25 (17 single-letter glyphs incl. `↓` variant of `ψ`, 2 dual-value polyphones `Λ={l/m}` and `6={s/b}`, 5 nomenclator word/title codes `N, K, M, R, w`, plus `5=u/v` ENHG orthography)
- **Index of Coincidence (IC):** `0.0726`
- **Top bigrams:** `3 v` (13, `en`), `3 θ` (9, `er`), `6 3` (7, `{s/b}e`), `3 2` (6, `ei`), `T 3` (6, `de`)

Pixel-level zooming on f. 139 specifically resolved `L5#5–6` as **`P 9`** (`ft` in *heftig*): straight-stemmed **`P`** (`f`, matching `L1#15` *freundtlichem* and `L8#4` *frucht*) is visually distinct from curved-hook **`9`** (`t`). Similarly, **`L5#14`** is an inverted trident **`↓`** mirroring upright **`ψ`** (`k`) immediately after `d` (`c`) in *kranck*.

Full frequency-ordered key table is recorded in `cat11565_key.tsv` and `cat11565_verified.json`.

## 4. Strict Programmatic Decode vs. Editorial Reading

The table below keeps the **strict mechanical key output** strictly separate from **editorial Early New High German segmentation**. Angle brackets `<...>` mark the 4 literal anomalies explained in Section 5.

| Line | Tokens | Strict Programmatic Decode | Editorial ENHG Reading |
|---:|---:|---|---|
| 1 | 34 | `[wir]konnenauch[E.L.]infreundt{l/m}iche{l/m}uertrau` | `[wir] konnen auch [E. L.] in freundtlichem uertrau-` |
| 2 | 28 | `ennituerha{l/m}ten[das][wir]{s/b}eidheroau{s/b}{s/b}` | `en nit uerhalten, [das] [wir] seidhero auss` |
| 3 | 30 | `hi{s/b}panienanderezeitung{s/b}eko{l/m}{l/m}en` | `hispanien andere zeitung bekommen` |
| 4 | 30 | `ha{s/b}enwe{l/m}cheuer{l/m}e{l/m}den[das][die]konnigin` | `haben, welche uermelden, [das] [die] konnigin` |
| 5 | 29 | `{s/b}oheftigkranckworden{s/b}ei[das]{l/m}anhr` | `so heftig kranck worden sei, [das] man <h>r` |
| 6 | 33 | `[die]ade{s/b}nzweh{l/m}ah{l/m}{s/b}{l/m}agen[und]auchzwei{l/m}ah{l/m}` | `[die] ade<s/b>n zwe<h> mahl slagen [und] auch zwei mahl` |
| 7 | 28 | `purgieren{l/m}u{s/b}{s/b}ender{l/m}a{s/b}{s/b}en[das]{s/b}ie` | `purgieren mussen, dermassen [das] sie` |
| 8 | 28 | `irerfruchter{l/m}edizetworden{s/b}ei` | `irer frucht erledi<z>et worden sei.` |

## 5. Flagged Anomalies (Zero Silent Corrections)

1. **`L5#14` (`↓`, non-error variant):** Inverted trident mirror of `ψ` (`k`) used after `d` (`c`) in *kranck*.
2. **`L5#28` (`1` → `h`, anomaly):** Strict decode produces `man hr`; expected `2` (`i`) or `2 1` (`ih`) for ENHG *ihr* ("to her").
3. **`L6#5` (`6` → `{s/b}`, anomaly):** Strict decode produces `ade{s/b}n`; expected `θ` (`r`) for ENHG *adern* ("veins").
4. **`L6#10` (`1` → `h`, anomaly):** Strict decode produces `zweh`; expected `2` (`i`) for ENHG *zwei* ("two"). Contrast the correctly enciphered `Y 8 3 2` (*zwei*) just 19 tokens later at `L6#26–29`.
5. **`L8#17` (`Y` → `z`, anomaly):** Strict decode produces `erledizet`; expected `Q` (`g`) for ENHG *erlediget* ("delivered / miscarried"), either a copyist slip or palatalized spelling.

## 6. English Translation & Historical Context

> "We also cannot conceal from Your Grace [E. L.] in friendly confidence that we have since received other news from Spain, which reports that the Queen has fallen so severely ill that her veins had to be bled twice and she also had to be purged twice, to such a degree that she was delivered of her child [miscarried]. Dated as in the letter. — William, Prince of Orange."

The report reflects the severe illness and miscarriage suffered in late summer 1564 by Queen **Elisabeth of Valois** (wife of Philip II of Spain) following repeated bloodletting and purging.

## 7. Primary & Sibling Archive Checksums (SHA-256)

Raw archival PDFs are cited by hash only and are not redistributed in this packet.

| File | WVO Nr. | Role | Bytes | SHA-256 |
|---|---:|---|---:|---|
| `wvo_00126.pdf` | 126 | Primary target (`f. 139`, PDF p. 4) | 8938469 | `1c86272d25f1defc20ea476cc9b543fc3a2e0e1108ce9b3f21b972668c5cf53c` |
| `wvo_00074.pdf` | 74 | Sibling (earlier 1562 cipher) | 14767563 | `1be184a8523fc11fdbca7e2228b868c7ed2f5c86183d21d6f8668e62474a1fdb` |
| `wvo_00074_ed.pdf` | 74 | Printed summary of WVO 74 PS | 53985 | `46b0781332aae509e916244259704ef87e5b5cad506be4c84ee73b59d056f10f` |
| `wvo_00098.pdf` | 98 | Sibling (same key, 1563) | 9152224 | `b7a118f5ea1d5112f9666c39e4c7ffa6a6651da1d7c10b15e0cddafbed1f0929` |
| `wvo_00153.pdf` | 153 | Sibling (same key, 1566) | 8915147 | `6b42221db3f81caaa04aa26240e0bcd9097779f6e85c8d64c7d4dba2254ca3f0` |

## 8. Reproduction

```bash
python replay_cat11565.py --check
python verify_cat11565.py
```
