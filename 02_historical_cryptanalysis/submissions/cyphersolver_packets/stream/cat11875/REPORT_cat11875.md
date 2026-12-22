# Catalogue 11875: Hermann Rech Cipher Postcards (1913–1916) — RETIRED / Archive Metadata Only

> **RETIRED FOR ARCHIVE HONESTY (`TRAFFIC_CARD_ONLY`):** Upstream PR `#3173` (`bdudout`, `2026-12-22T19:01:06Z`) solved **6/6 cards at `94.1%` (`399/424` sure words)** using the true **20-sign 1-to-1 key** and exposed that this earlier draft erroneously collapsed 7 distinct ink signs into **3 fake polyphonic classes** (`i = {c/i/o}`, `T = {s/t}`, `K = {k/w}`), inflating `IC` to `0.0928` and stalling at `65.0%` on only 2/6 cards. This packet is retired to `TRAFFIC_CARD_ONLY` as provenance/metadata record only and must **not** be submitted upstream.

**License:** MIT License (see `LICENSE`).

## 1. Identification & Archival Metadata

- **Catalogue ID:** 11875 (`museum-digital` object `3162289`)
- **Holding Institution & Shelfmark:** Burg Lichtenberg (Thallichtenberg), Pfälzer Musikantenland-Museum, inv. `1984-1195`
- **Object Description:** Six illustrated postcards with ciphered messages to the travelling musician **Hermann Rech** of Etschberg (described by the museum as *"Postkarten mit Geheimschrift im Dienste 'verschwiegener Liebe'"*), signed `Luis` / `Luiß` (paired with *deine*).
- **Dates & Postmarks:** 1913–1916 (see Section 2)
- **Language:** German (Palatinate regional usage)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (**RETIRED**; previously misclassified `PARTIAL_BREAK` — superseded by `bdudout` PR `#3173`, `399/424 = 94.1%` across 6/6 cards with true 20-sign key). The archived draft below documents the superseded attempt (`2/6` cards transcribed, `16` lines, `100` words, `467` tokens, `19` conflated glyph classes, `IC = 0.0928`, `65.0%` resolved).

## 2. Inventory of All Six Postcards

| Card Pair | Front Caption | Postmark / Date | Recipient / Clear Notes | Status |
|---|---|---|---|---|
| `pc_01` / `pc_02` | *Ein Liebeszeichen* | `LAUTERECKEN`, **3. II. 1916** | Hermann Rech II, Etschberg (Post Theisbergstegen); signed *Luis* | **Transcribed & read** (7 lines) |
| `pc_03` / `pc_04` | *Schau, Diandl, ganz eigen* | `KUSEL`, **13. Juli 1915** | H. Rech, Musiker, Cirkus Stark, Remscheid; opening *"Deine Karte habe ich erhalten, danke dir herzlich dafür."* + clear funeral note (*Gretchen ist heute heim zur Beerdigung...*, *Spittel*) | Spot-verified; open for full transcription |
| `pc_05` / `pc_06` | *Im Frühling der Liebe* | `LAUTERECKEN 15` (torn) | Etschberg; clear fragments (*Fräulein Ritz*, *Ich sende dir ...*) | Torn edges; open for full transcription |
| `pc_07` / `pc_08` | *Im Frühling der Liebe* | `LAUTERECKEN 15`, **19. Sept. 1915** | H. Rech (torn address); greeting *Mein lieber Hermann!* + repeated phrase | Spot-verified; open for full transcription |
| `pc_09` / `pc_10` | *Teure Heimat sei gegrüsst!* | `ULMET`, **16. 7. 1914** (*Erdesbach*) | *Soldatenkarte*, 23. Inf. Regt. 3. Komp., Landau, Pfalz; 21 dense cipher lines; clear margin note *Schreibe mir aber wieder [?]* | Spot-verified; open for full transcription |
| `pc_11` / `pc_12` | *Ewig nur Dein* | Postmark **`13`** (stamp peeled) | H. Rech, Musiker, Cirkus Stark, Dudweiler b. Saarbrücken; signed *Luiß. Schreibe mir den Brief aber bald.* | **Transcribed & read** (9 lines; 1 partial line) |

### Companion Diaries Checked

- **`3114569` (`inv. 1984-1048`, 28 pp.):** Full thumbnail contact sheet inspected — contains musical notation, financial accounts, and correspondence drafts; **no cipher key table** and **no 8 Dec 1913 postcard** visible in this volume.
- **`3114568` (`inv. 1984-1049`, 145 pp.):** Museum JSON metadata archived; the museum description notes inclusion of the 8 Dec 1913 cipher postcard. Full 145-page visual sweep remains follow-on archival work.

## 3. Recovered Cipher Alphabet (19 Canonical Glyph Classes)

A compact handwritten personal substitution cipher combining digit-like signs, stroke counts, diacritic modifiers, and cursive letters. Three glyph classes behave as **merged/polyphonic pairs/triples** confirmed identically across `pc_02`, `pc_04`, and `pc_12`:

- **`i`** (`|`, short vertical stroke) = **`{c/i/o}`** — **`c`** in `ch` (`i h`) and **`ck`** (`i K`, proven by `pc_12` L8 `B e G L ü i K T` = *beglückt* with no `h`), **`i`**, and **`o`** (*Sonntag, Montag, versprochnen*). Explicit `sch` = `T i h` on `pc_12` (1913) and `pc_04` (1915), simplified to `T h` on `pc_02` L3 (1916).
- **`T`** (tall crossed stroke) = **`{s/t}`** (slant varies slightly without a consistent hard separator: *Karte, Sonntag, Montag, Samstag, grüßt, küsst, besten*)
- **`K`** (slashed oval / loop `Q`) = **`{k/w}`** (*Karte, dank, küsst, kann, beglückt* vs. *will, wieder, erwarte, weiß, was*)

Unambiguous single-value glyphs (`16`): `v=a`, `B=b` (tall V), `D=d`, `e=e` (`"`), `F=f` (double cross), `G=g` (`v`/`2` with dot below), **`h=h`** (tall diagonal slash `/`, pure `h`), `L=l`, `M=m` (`3`), `n=n` (`2`), `p=p` (`y`-descender), `r=r`, `u=u` (`2̄`), `ü=ü` (`2̄̈`), `w=v` (`6`-hook), `z=z`. Full counts and percentages are in `cat11875_key.tsv` (zero-occurrence entries: **0**).

*(Note: Why is `IC = 0.0928` higher than standard German `~0.076`? Directly because of the 3 merged glyph classes `{c/i/o}`, `{s/t}`, and `{k/w}`.)*

## 4. Transcribed Cards: Strict Decode vs. Editorial German

Words marked `[?]` denote faint or ambiguous strokes. Full machine-readable rows are in `cat11875_lines.tsv`.

### Card `pc_02` — Lauterecken, 3 February 1916 (7 lines, 40 words)

- **L0:** `Mein lieber Hermann!` (`me{c/i/o}n l{c/i/o}eber hermann`)
- **L1:** `Für deine liebe Karte herzlichen` (`für de{c/i/o}ne l{c/i/o}ebe {k/w}ar{s/t}e herzl{c/i/o}{c/i/o}hen`)
- **L2:** `Dank. Will dir auch [gleich?] wieder` (`dan{k/w} {k/w}{c/i/o}ll d{c/i/o}r au{c/i/o}h gle{c/i/o}n {k/w}{c/i/o}eder`)
- **L3:** `schreiben, liebes Herz, [gern/wenn?] du schreibst.` (`{s/t}hre{c/i/o}ben l{c/i/o}ebe{s/t} herz gerr du {s/t}hre{c/i/o}b{s/t}{s/t}`)
- **L4:** `Mir den Sonntag den versprochnen Brief,` (`m{c/i/o}r den {s/t}{c/i/o}nn{s/t}ag den ver{s/t}pr{c/i/o}{c/i/o}hnen br{c/i/o}ef`)
- **L5:** `das[s] ich ihn am Montag erhalte.` (`da{s/t} {c/i/o}{c/i/o}h {c/i/o}hn am m{c/i/o}n{s/t}ag erhal{s/t}e`)
- **L6:** `Es grüßt und küsst dich herzlich deine liebe [Luis].` (`e{s/t} grü{s/t}{s/t} und {k/w}u{s/t}{s/t} d{c/i/o}{c/i/o}h herzl{c/i/o}{c/i/o}h de{c/i/o}ne l{c/i/o}ebe`) — *note: `küsst` carries macron-only `u` (no umlaut dots); final `L i e B e` sits partly behind the `0357` stamp.*

### Card `pc_12` — 1913, to Dudweiler bei Saarbrücken (9 lines, 60 words)

- **L1:** `Lieber Hermann!` (`l{c/i/o}eber hermann`)
- **L2:** `Deine Karte erhalten, besten Dank dafür,` (`de{c/i/o}ne {k/w}ar{s/t}e erhal{s/t}en be{s/t}{s/t}en dan{k/w} dafür`)
- **L3:** `aber viel kann ich dir heute nicht schreiben,` (`aber v{c/i/o}el {k/w}ann {c/i/o}{c/i/o}h d{c/i/o}r heu{s/t}e n{c/i/o}{c/i/o}h{s/t} {s/t}{c/i/o}hre{c/i/o}ben`)
- **L4:** `denn ich [weiß/weit?] heute nichts [ich?] freue` (`denn {c/i/o}{c/i/o}h {k/w}e{c/i/o}{s/t} heu{s/t}e n{c/i/o}{c/i/o}h{s/t}{s/t} {c/i/o}bh freue`; word 6 `i B h` is a tight ligature for `ich`)
- **L5:** `mich sehr auf deinen versprochnen Brief` (`m{c/i/o}{c/i/o}h {s/t}ehr auf de{c/i/o}nen ver{s/t}pr{c/i/o}{c/i/o}hnen br{c/i/o}ef`)
- **L6:** `und erwarte ihn bald. Es geht mir` (`und er{k/w}ar{s/t}e {c/i/o}hn bald e{s/t} geh{s/t} m{c/i/o}r`)
- **L7:** `noch gut [was?] [?] dir mein liebes Herz` *(1 partial line; words 3–4 faint/overwritten)*
- **L8:** `[ja?] auch noch ist denn das beglückt mich` (`{c/i/o}a au{c/i/o}h n{c/i/o}{c/i/o}h {c/i/o}{s/t} denn da{s/t} beglü{c/i/o}{k/w}{s/t} m{c/i/o}{c/i/o}h`)
- **L9:** `immer es grüßt und küsst dich herzlich deine [Luiß].` (`{c/i/o}mmer e{s/t} grü{s/t}{s/t} und {k/w}ü{s/t}{s/t} d{c/i/o}{c/i/o}h herzl{c/i/o}{c/i/o}h de{c/i/o}ne`; clear postscript: *"Schreibe mir den Brief aber bald."*)

## 5. Completeness & Follow-On Work

- **Strictly zero-provisional resolved lines:** `65/100` words (`65.0%`) across the two transcribed cards (`pc_02`: 5/7 strictly resolved + 2 with one provisional word each; `pc_12`: 5/9 strictly resolved + 3 with provisional words + 1 partial line).
- **Open items (honestly unforced):** Full line-by-line transcription of `pc_04`, `pc_06` (torn), `pc_08`, and `pc_10` (21 lines), resolving words 3–4 of `pc_12` L7, and visual inspection of the 145-page diary `3114568` for the 8 Dec 1913 card and any key table.

## 6. Archive Scan Checksums (SHA-256)

Raw images are cited by hash only and are not redistributed. All 12 SHA-256 digests are listed in `cat11875_verified.json` and `STAGED_ISSUE_cat11875.md`.

## 7. Reproduction

```bash
python replay_cat11875.py --check
python verify_cat11875.py
```
