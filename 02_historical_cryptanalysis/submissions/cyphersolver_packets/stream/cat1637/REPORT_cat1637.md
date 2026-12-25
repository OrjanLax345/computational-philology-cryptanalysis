# Catalogue #1637 Report — HStA Darmstadt, D 4 Nr. 376/4

- **Classification:** `TRAFFIC_CARD_ONLY` (archival key sheet + two worked examples; zero ciphered correspondence in `images 000–099`)
- **Shelfmark:** Hessisches Staatsarchiv Darmstadt, `D 4 Nr. 376/4` (`Hausarchiv Abt. 4, Konv. 376, Fasc. 4`)
- **Bundle dates:** `1685–1704` (Arcinsys Hessen record `v2627846`; cover folder reads `1685/99`)
- **Key sheet internal date window:** **6 May 1697 (O.S.) / 16 May 1697 (N.S.) – 20 December 1698** (see Section 5)
- **License & Attribution:** MIT License (`LICENSE`; scoped to original scripts, transcriptions, and commentary) — Copyright (c) 2026 Google Gemini (via Google Antigravity)
- **Prior reservation note:** `catalogue.json` records an active claim by `deansyme` (issue #2329, `2026-12-15` to `2026-12-29`). This archive record is strictly local; nothing was pushed or posted upstream.

## 1. Provenance, Acquisition, and Blocked Sources

- **Direct open scans:** All **102** images (`hstad_d_4_nr_376--4_000.jpg` through `_101.jpg`, **68,812,285 bytes**, HTTP 200; index `102` probed `404`) downloaded via Python `urllib.request` from `https://digitalisate-he.arcinsys.de/hstad/d_4/376--4/` and SHA-256 checksummed in `meta/scans_manifest.json`.
  - Anchor scans:
    - `040`: `779,306` bytes, SHA-256 `36a39639e3d0574e...` (sample upside-down plain Kurrentschrift letter, 1687)
    - `100` (frame `0251`): `716,460` bytes, SHA-256 `ea221c692b81dbeb...` (key page: AMORE alphabet, numerals, worked examples)
    - `101` (frame `0252`): `672,408` bytes, SHA-256 `5b5ec2e47c53d4b3...` (nomenclator: 15 people, 5 places)
- **Direct open metadata:** `https://arcinsys.hessen.de/arcinsys/detailAction.action?detailid=v2627846` (HTTP 200; saved as `meta/arcinsys_detail.html`). Official contents note lists *"Geheimalphabet und Personenverschlüsselung"* among letters of Landgravine Dorothea Charlotte, Elisabeth Dorothea, Landgrave Heinrich (Lisbon 1704), and de Voss.
- **Blocked source:** `https://www.archivportal-d.de/item/2I3LIWQ7W7F4EXHIEHZ4ZIL6SFUKHWBR` returned an **Anubis v1.28.2 Proof-of-Work** anti-bot challenge (`difficulty 20`, *"Making sure you're not a bot!"*). Stopped immediately on the first fetch with zero bypass and zero retries; logged in `blocked_sources.json`.
- **Sibling key check (`upstream/main`):** `SOLVED_CATALOGUE.md` contains no Hessen-Darmstadt key matching this system. The other Darmstadt `D 4` entries (`D 4 Nr. 248/3`, Fürstenau 1666, and `D 4 Nr. 76/6` view 13) use unrelated numeric systems.

## 2. Resolution of the Vetting Discrepancy (All 102 Images Inspected)

`catalogue.json` flagged an unresolved conflict between the 2 Nov 2026 vetting (*"about 25 leaves ... in a continuous symbol script"*, citing image `040`) and `deansyme`'s 15 Dec 2026 report (*"no text in this cipher on any of the other 100 images"*).

Direct visual inspection of all 100 non-key images via 5 contact sheets (`sheet_000_019.jpg` to `sheet_080_099.jpg`) plus upright/180°-rotated full-resolution inspections (`010`, `011`, `039`, `040`, `046`, `053`, `058`, `064`, `067`, `068`, `069`, `080`, `081`, `086`, `087`, `088`, `095`, `096`, `098`, `099`) **decisively resolves the conflict**:

- **Images `040`–`058` and `059` (left)** (20 spreads) are folded letters from Landgravine **Elisabeth Dorothea** addressed *`A Son Altesse Madame la Princesse Dorothe Charlotte Margrave de Brandenbourg A Onoltzbach`* (e.g., `040`: Darmstadt 21 April 1687 and 3 January 1687; `046`, `053`, `058`: 1687). Every spread was photographed with the folded address **upright** on the bottom half and the letter body **upside down** on the top half, with heavy recto/verso ink bleed-through. Rotating `040` (and `046`, `053`, `058`) 180 degrees reveals completely ordinary plain German Kurrentschrift (`Durchläuchtige Fürstin... E.L. gute Gesundheit...`).
- **Images `001`–`039` and `059` (right)–`099`** are likewise plain German and French family/court letters (including Elisabeth Dorothea from Butzbach in 1698 on `010`, `011` left, `086`, Landgraf Heinrich from Lisbon 25 May 1704 on `011` right, black-bordered mourning letter on `064`, French letters signed `Vernesobre` on `096`–`098`, and a titular/*courtoisie* note mentioning counts and `Waldeck` on `099`). None of the inspected pages contain AMORE ciphertext.
- **Conclusion:** The 2 Nov 2026 vetting mistook upside-down German Kurrentschrift with heavy bleed-through for a *"continuous symbol script"*.

## 3. Full Transcription of the Key Sheet (`images 100–101`)

### Image `100` (frame `0251`) — Reciprocal `AMORE` Alphabet, Numerals, and Examples

Introductory German note:
> *Weil mann ein und ander dinge nicht exprimiren will, so kann durch das nachfolgende Alphabet alles verstehlt [verstellt] werden:*

24-letter reciprocal substitution grid (`I/J` and `U/V` merged):
```
A . m o r e b c d f g h i
k   l n p q s t u w x y z
```
Pairs: `A<->K, M<->L, O<->N, R<->P, E<->Q, B<->S, C<->T, D<->U, F<->W, G<->X, H<->Y, I<->Z`.

Explanation paragraph (abbreviated): each plaintext letter in the top row is replaced by the letter directly beneath it, and each letter in the bottom row by the letter directly above it. Worked example #1: **`Gnad`** -> **`xoku`** (`g->x`, `n->o`, `a->k`, `d->u`).

Numeral table (*`Zu Obriß [Oberst] an die brieffe kann mann die zahlen sezen und auch sehr verändern.`*):
| Plain | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 20 |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Cipher | `f` | `b` | `p` | `c` | `n` | `o` | `s` | `q` | `m` | `fx` | `bx` |

Note: **`x`** functions as the digit `0` in `10` (`fx`) and `20` (`bx`). Zoomed crop `crops/p100_nums_zoom.png` confirms `b` (not `h`) for `2` and `bx` for `20`.

### Worked Example #2 (Newly Solved Final Word!)

Prompt written on image `100`:
> *Ein Exempel v. allem*
> *der Fürst v. Zollern wird in 3. Tagen von Stutgard weg gehen.*
> *kann so geschrieben werden.*
> *der Hector wird in p. ckxqo von Tripoli fqxpqzbqo.*

Decoded token-by-token (`replay_cat1637.py`):
- `Hector` -> **`Fürst v. Zollern`** (image `101`, row 13)
- `p` -> **`3`** (numeral table)
- `ckxqo` -> **`tagen`** (`c=t, k=a, x=g, q=e, o=n`)
- `Tripoli` -> **`Stutgard`** (image `101`, place row 1)
- **`fqxpqzbqo`** -> **`wegreisen`** (`f=w, q=e, x=g, p=r, q=e, z=i, b=s, q=e, o=n`) — **NEW**: `deansyme` (issue #2329) left this final token unread at reduced resolution. All 9 of 9 letters match `wegreisen` (*weg reisen*) cleanly with zero scribal errors; the writer simply wrote *`weg gehen.`* in the plaintext prompt and substituted the synonym **`wegreisen`** when enciphering.

### Image `101` (frame `0252`) — Nomenclator (15 People, 5 Places)

| # | Person / Office (MS reading) | Letter | No. | Pseudonyms |
| -: | :--- | :-: | -: | :--- |
| 1 | Regierender Herzog | L | 24 | Lisander, Lycaon, Leontes |
| 2 | Herzog F. Carl. | A | 12 | Apollo, Arideno, Atreus |
| 3 | Verwittibte Herzogin | D | 10 | Diana, Denira |
| 4 | Regierende Herzogin | M | 13 | Medea, Melinda |
| 5 | Prinzessin | I | 9 | Irene, Juno |
| 6 | Prinz v. Anhalt. *(Kurrent h)* | C | 15 | Cadmus, Carion |
| 7 | deß Prinz Hoffmeister | F | 18 | Foca, Florindo |
| 8 | Fräulein v. Menzingen | P | 20 | Philis, Pelimene *(initial P)* |
| 9 | H. Andrein *(two-post capital H)* | E | 16 | Eris, Eromena |
| 10 | Oberjägermeisterin | B | 7 | Bellona, Belinda |
| 11 | Geismarin | O | 3 | Orelia, Ortensia |
| 12 | General Lieutenant | N | 40 | Ninius, Nero |
| 13 | Fürst v. Zollern | H | 30 | Hector, Heron |
| 14 | Fürstin v. Zollern | S | 19 | Silmene, Selinda |
| 15 | Stafort | V | 2 | Ulysses, Ursino |

Transition note:
> *Dieße Vorhergesezte buchstaben, Zahlen, und Wörter können an statt der rechten nahmen gebraucht werden, und ist es umb der abwechslung willen, damit mann nicht in allen brieffen einerley gebrauche.*

| # | Place (MS reading) | Cover-cities |
| -: | :--- | :--- |
| 1 | Von Stutgard | Tunis, Tripoli |
| 2 | Von Waldeburg *(Waldenburg/Waldburg)* | Memphis, Saim *(sic, likely Siam)* |
| 3 | Von Stetten | Mecca, Agra |
| 4 | Von Winnethal *(Winnental)* | Goa, Canada |
| 5 | Von Durlach | Roma, Athen |

## 4. Historical Date Window of the Key Sheet

The nomenclator reflects the court of **Württemberg-Stuttgart** (*Stutgard*, *Winnethal*, *Durlach*):
- ***Terminus post quem* — 6 May 1697 (O.S.) / 16 May 1697 (N.S.):** Row 4 lists a living **`Regierende Herzogin`** alongside **`Durlach`** in the place table, referring to Duke Eberhard Ludwig's marriage to Johanna Elisabeth of Baden-Durlach.
- ***Terminus ante quem* — 20 December 1698:** Row 2 lists **`Herzog F. Carl`** (Duke Friedrich Carl of Württemberg-Winnental, Eberhard Ludwig's former regent) as alive; most genealogical/archival records place his death on 20 December 1698 (note: some secondary sources cite 20 December 1697).

## 5. Verification

Run `python verify_cat1637.py` (stdlib-only). It verifies all 102 scan SHA-256 digests, checks all 24 involutive letter pairs, replays every worked example including `fqxpqzbqo` -> `wegreisen`, checks uniqueness of all nomenclator letters/numbers/pseudonyms, checks `0` disallowed ASCII control characters across all text deliverables, and writes `cat1637_verified.json`.
