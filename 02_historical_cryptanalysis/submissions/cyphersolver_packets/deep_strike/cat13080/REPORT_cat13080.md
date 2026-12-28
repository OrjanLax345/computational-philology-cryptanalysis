# Technical & Philological Report: Cat `#13080` (Cornelis Moeringh -> Gaspar Fagel, 1680/1681–1684)

## 1. Archival Provenance & Prior-Work Check

- **Collection:** Nationaal Archief (The Hague), Archief van Gaspar Fagel (`3.01.18`), inv. `355` (1681, 125 scans), inv. `356` (1682, 166 scans), and inv. `358` (1684–1685, 216 scans).
- **Catalogue entry:** `#13080` (`cls: A`, `vetting.verdict: open`), naming `inv. 355 (scans 2, 101)` and `inv. 358 (scan 64)`.
- **Prior-work sweep & screening credit:** No earlier published decipherment of the unglossed passages in these three letters was found in DECODE records, Cryptiana/Lasry lists, or open web searches on Moeringh and Fagel. Within the repository's `catalogue.json`, we explicitly credit **dbourdeau with Claude (Opus 5.6)** (23/27 December 2026 screening note), who first identified Fagel's 1681–1682 clerk-glossed sibling runs as the key source and recorded a preliminary draft reading `"dat den Coninck [geen] geweten [heeft]"` for the unglossed run of 13/23 September 1684 (`358_0064L`, partly by inference, noting numbers `267` and `392` as open and flagging the draft for a second reader). Fagel's own secretariat wrote contemporary marginal/interlinear readings over numerous runs in inv. `355` and inv. `356` (including all four runs on `355_0101R`, while leaving `355_0002L`, `355_0102L`, `358_0064L`, and four other short runs unglossed).
- **Key recovery status:** Ciphertext + contemporary clerk-glossed sibling letters in the same archival bundles (not ciphertext-only, since Fagel's 1681–1682 glosses supply the core alphabet and word table; `355_0002L`, `355_0102L`, and `358_0064L` themselves carry zero glosses).

## 2. Worked-Out Cipher Structure

Moeringh's cipher for Fagel combines a **24-letter, 4-block multi-alphabet substitution** on numbers `9..38` with an **alphabetical/thematic word-code nomenclator** starting at `39`:

1. **Alphabet & blocks:** The 24 letters `a b c d e f | g h i k l m | n o p q r s | t u w x y z` (standard 17th-century Dutch 24-letter inventory without `j` and sharing `u/v`) are divided into four 6-letter blocks and mapped onto the 24 numbers `9..19, 26..38` grouped as:
   - `B1 = [9, 10, 11, 12, 13, 14]`
   - `B2 = [15, 16, 17, 18, 19, 26]`
   - `B3 = [27, 28, 29, 30, 31, 32]`
   - `B4 = [33, 34, 35, 36, 37, 38]`
2. **Switch signs `20..25`:** The six skipped middle numbers `20..25` act as persistent alphabet selectors (remaining active across intervening word codes until the next switch sign, as directly attested on `355_0034L` where `A21` carries from `voegende` across `138 74 61` into `bij`, `men`, `bij`, `separate`). Five of the six switches are accounted for (`22` does not appear in our screened corpus):

| Letter | A20 (`B1..B4`) | A21 (`rev B4..B1`) | A23 (`B3,B4,B1,B2`) | A24 (`B2,B1,B4,B3`) | A25 (`B4,B3,B2,B1`) |
|---|---:|---:|---:|---:|---:|
| `a` | `9` | `38` | `27` | `15` | `33` |
| `b` | `10` | `37` | `28` | `16` | `34` |
| `c` | `11` | `36` | `29` | `17` | `35` |
| `d` | `12` | `35` | `30` | `18` | `36` |
| `e` | `13` | `34` | `31` | `19` | `37` |
| `f` | `14` | `33` | `32` | `26` | `38` |
| `g` | `15` | `32` | `33` | `9` | `27` |
| `h` | `16` | `31` | `34` | `10` | `28` |
| `i` | `17` | `30` | `35` | `11` | `29` |
| `k` | `18` | `29` | `36` | `12` | `30` |
| `l` | `19` | `28` | `37` | `13` | `31` |
| `m` | `26` | `27` | `38` | `14` | `32` |
| `n` | `27` | `26` | `9` | `33` | `15` |
| `o` | `28` | `19` | `10` | `34` | `16` |
| `p` | `29` | `18` | `11` | `35` | `17` |
| `q` | `30` | `17` | `12` | `36` | `18` |
| `r` | `31` | `16` | `13` | `37` | `19` |
| `s` | `32` | `15` | `14` | `38` | `26` |
| `t` | `33` | `14` | `15` | `27` | `9` |
| `u` | `34` | `13` | `16` | `28` | `10` |
| `w` | `35` | `12` | `17` | `29` | `11` |
| `x` | `36` | `11` | `18` | `30` | `12` |
| `y` | `37` | `10` | `19` | `31` | `13` |
| `z` | `38` | `9` | `26` | `32` | `14` |

3. **Word codes (`>= 39`):**
   - `39..165`: Common Dutch words in strict alphabetical order (`39 aen`, `59 connen`, `61 daer`, `62 dat`, `63 de`, `64 den`, `67 die`, `74 Edt`, `76 eenige`, `80 en`, `82 geen`, `83 gene`, `85 gemelte`, `91 heeft`, `94 het`, `97 hoogsten`, `103 in`, `113 met`, `114 min`, `123 niet`, `132 ontrent`, `138 sijn`, `141 selfs`, `142 selven`, `145 te`, `149 tot`, `151 van`, `152 van den`, `156 voor`, `157 voors.`, `165 wel`).
   - `205..244`: Titles and offices in alphabetical order (`205 Envoye`, `207 Furst`, `210 Graeff`, `215 Heer`, `235 Resident`, `244 Stat`).
   - `265..392`: Sovereigns, states, rivers, and diplomatic institutions (`265 Keijser`, `275 Brandenburgh`, `277 Lunenburgh`, `295 Weser`, `296 Elve`, `299 Haer Ho: Mo:`, `302 Hollant`, `346 Raden`, `350 Sweden`, `372 Denemarcken`, `373 Coninck`, `392 Vranckrijck`).

## 3. Complete Verification Against All 22 Clerk-Glossed Sibling Runs (0 Conflicts)

| Sibling Run | Date | Raw Cipher Tokens | Contemporary Clerk Gloss | Unedited Table Output |
|---|---|---|---|---|
| `355_0006L_a` | 1681-01-11 | `97 215 275` | hoogsten Heer Ceurft v. Brandenb. | `hoogsten Heer Brandenburgh` |
| `355_0006L_b` | 1681-01-11 | `113 392` | met Vrc: | `met Vranckrijck` |
| `355_0006L_c` | 1681-01-11 | `64 215 235 20 10 31 9 27 33` | den Heer Resident Brant | `den Heer Resident brant` |
| `355_0006R_a` | 1681-01-11 | `138 275` | sijn C.F. | `sijn Brandenburgh` |
| `355_0006R_b` | 1681-01-11 | `207` | furst | `Furst` |
| `355_0006R_c` | 1681-01-11 | `152 215 235 157` | van den Heer Resident voors. | `van den Heer Resident voors.` |
| `355_0019L` | 1681-02-01 | `85 210` | de [gemelte] Graeff | `gemelte Graeff` |
| `355_0025L_a` | 1681-02-15 | `62 64 235 151 275` | dat den Resident van Brandenb. | `dat den Resident van Brandenburgh` |
| `355_0025L_b` | 1681-02-15 | `103 20 11 37 14 14 13 31` | in t cyffer | `in cyffer` |
| `355_0026R` | 1681-02-15 | `372` | Denemarcken | `Denemarcken` |
| `355_0028R` | 1681-02-22 | `94 83 64 215 205 157` | het gene den Hr. Envoye voors. | `het gene den Heer Envoye voors.` |
| `355_0034L_a` | 1681-03-29 | `20 34 28 13 15 13 27 12 21 34 138 74 61 37 10` | voegende sijn Edt daer bij | `uoegende sijn Edt daer by` |
| `355_0034L_b` | 1681-03-29 | `62 27 34 26 37 10 15 34 18 38 16 38 14 34 25 33 19 9 13 30 37 31 37 15 156 63 19 37 26 9 123 145 114 165 14 16 19 27 37 14 16 10 36 37 59 36 19 33 27 37 15` | dat men bij separate articulen voor de rest niet te min wel sorge soude connen draegen | `dat menbyseparateartykelen voor de rest niet te min wel zorgezoude connen dragen` |
| `355_0098L` | 1681-11-15 | `132 63 20 33 28 19 21 28 34 26 151 295 296` | ontrent de tollen van de Revieren de Weser en Elve | `ontrent de tollen van Weser Elve` |
| `355_0103R` | 1681-11-29 | `215 210 151 20 10 13 31 11 9` | Heer Graeff van Berka | `Heer Graeff van berca` |
| `356_0022L` | 1682-04-04 | `39 64 215 205 151 350` | aen den Heer Envoye van Sueden | `aen den Heer Envoye van Sweden` |
| `356_0022R_a` | 1682-04-04 | `64 373 151 372 80 76 346` | den Coninck van Denem. en eenige Hoge Raden | `den Coninck van Denemarcken en eenige Raden` |
| `356_0022R_b` | 1682-04-04 | `265 80 138 205` | den Keijser en sijn Envoye | `Keijser en sijn Envoye` |
| `356_0024R` | 1682-04-11 | `39 64 157 215 205 151 277` | aen den voors. Heer Envoye van Lunenb. | `aen den voors. Heer Envoye van Lunenburgh` |
| `356_0102L` | 1682-09-19 | `25 35 33 19 37 31 26 30 24 37 34 25 16 15` | Carelskroon | `carelskroon` |
| `356_0120L` | 1682-11-07 | `63 244 151 25 37 32 36 24 19 33 141` | de Stat van Embden selfs | `de Stat van emden selfs` |
| `356_0126L` | 1682-11-17 | `299 350 25 26 33 30 37 15 151 25 28 16 31 24 38 27 19 31 33` | haer ho mo ... Sweden ... saeken van Holsteyn | `Haer Ho: Mo: Sweden saken van holsteyn` |

## 4. Combined Resolved Word Table (49 Entries: 43 Clerk-Glossed Sibling + 3 Target-Glossed + 3 Deduced — Separated from Active Target `key.tsv`)

Active entries occurring `>= 1x` in the 3 target letters (`34` total = `4` switches + `16` alphabet-letter pairs + `14` words) live in `key.tsv` with `0` zero-occurrence entries. The full 49-word combined table — comprising **43** word codes clerk-glossed in the 22 sibling runs, **3** word codes clerk-glossed on target `355_0101R` itself (`142, 149, 302`), and **3** word codes deduced from unglossed letters (`67, 82, 91`) — is documented below for archival reuse:

| Code | Value | In Active Target Key? | Provenance Class | Attestation / Evidence |
|---:|---|---|---|---|
| `39` | `aen` | yes | `glossed_sibling` | 356_0022L ('aen den Heer Envoye van Sueden'); 356_0024R ('aen den voors. Heer Envoye van Lunenb.'); 355_0101R |
| `59` | `connen` | no (sibling-only) | `glossed_sibling` | 355_0034L ('connen') |
| `61` | `daer` | no (sibling-only) | `glossed_sibling` | 355_0034L ('daer') |
| `62` | `dat` | yes | `glossed_sibling` | 355_0025L ('dat den Resident van Brandenb.'); 355_0034L ('dat') |
| `63` | `de` | no (sibling-only) | `glossed_sibling` | 355_0034L ('de'); 355_0098L ('de tollen'); 356_0120L ('de Stat van Embden selfs') |
| `64` | `den` | yes | `glossed_sibling` | 355_0006L; 355_0025L; 355_0028R; 355_0101R; 356_0022L; 356_0022R; 356_0024R |
| `67` | `die` | no (sibling-only) | `deduced_context` | 355_0072L unglossed ('die Heer heeft'); alphabetical slot after 64=den |
| `74` | `Edt` | no (sibling-only) | `glossed_sibling` | 355_0034L ('sijn Edt daer') |
| `76` | `eenige` | no (sibling-only) | `glossed_sibling` | 356_0022R ('en eenige [Hoge] Raden') |
| `80` | `en` | no (sibling-only) | `glossed_sibling` | 356_0022R (2x); also unglossed 356_0163L |
| `82` | `geen` | yes | `deduced_context` | 358_0064L unglossed ('dat den Coninck geen geweten heeft'); alphabetical slot between 80=en and 83=gene; ink open-8 verified against '1684' on same page |
| `83` | `gene` | no (sibling-only) | `glossed_sibling` | 355_0028R ('het gene den Hr. Envoye voors.') |
| `85` | `gemelte` | yes | `glossed_target_and_sibling` | 355_0101R margin gloss ('aen ... welgem. Hr.'); 355_0019L ('85.210', margin 'de Graeff'); alphabetical slot after 83=gene |
| `91` | `heeft` | yes | `deduced_cross_doc` | 358_0064L unglossed ('... geweten heeft') + independent unglossed sibling 355_0072L ('die Heer heeft'); alphabetical slot between 85=gemelte and 94=het |
| `94` | `het` | no (sibling-only) | `glossed_sibling` | 355_0028R ('het gene') |
| `97` | `hoogsten` | no (sibling-only) | `glossed_sibling` | 355_0006L ('hoogsten Heer Ceurft v. Brandenb.') |
| `103` | `in` | yes | `glossed_sibling` | 355_0025L ('in t cyffer'); 355_0101R ('in Hollant.') |
| `113` | `met` | no (sibling-only) | `glossed_sibling` | 355_0006L ('met Vrc:') |
| `114` | `min` | no (sibling-only) | `glossed_sibling` | 355_0034L ('niet te min') |
| `123` | `niet` | no (sibling-only) | `glossed_sibling` | 355_0034L ('niet te min') |
| `132` | `ontrent` | no (sibling-only) | `glossed_sibling` | 355_0098L ('ontrent de tollen') |
| `138` | `sijn` | no (sibling-only) | `glossed_sibling` | 355_0006R ('sijn C.F.'); 355_0034L ('sijn Edt'); 356_0022R ('sijn Envoye') |
| `141` | `selfs` | no (sibling-only) | `glossed_sibling` | 356_0120L ('de Stat van Embden selfs') |
| `142` | `selven` | yes | `glossed_target` | 355_0101R interlinear gloss ('den selven'); alphabetical slot directly after 141=selfs (356_0120L) |
| `145` | `te` | no (sibling-only) | `glossed_sibling` | 355_0034L ('niet te min') |
| `149` | `tot` | yes | `glossed_target` | 355_0101R margin gloss ('tot Weenen.'); alphabetical slot between 145=te and 151=van |
| `151` | `van` | no (sibling-only) | `glossed_sibling` | 355_0025L; 355_0098L; 355_0103R; 356_0022L; 356_0022R; 356_0024R; 356_0120L; 356_0126L |
| `152` | `van den` | no (sibling-only) | `glossed_sibling` | 355_0006R ('van den Heer Resident voors.'); also unglossed 355_0036R |
| `156` | `voor` | no (sibling-only) | `glossed_sibling` | 355_0034L ('voor de rest') |
| `157` | `voors.` | no (sibling-only) | `glossed_sibling` | 355_0006R; 355_0028R; 356_0024R ('aen den voors. Heer Envoye van Lunenb.') |
| `165` | `wel` | yes | `glossed_sibling` | 355_0034L ('niet te min wel'); 355_0101R ('welgem.') |
| `205` | `Envoye` | no (sibling-only) | `glossed_sibling` | 355_0028R; 356_0022L; 356_0022R; 356_0024R |
| `207` | `Furst` | no (sibling-only) | `glossed_sibling` | 355_0006R ('furst') |
| `210` | `Graeff` | yes | `glossed_sibling` | 355_0019L ('de Graeff'); 355_0103R ('Heer Graeff van Berca') |
| `215` | `Heer` | yes | `glossed_sibling` | 355_0006L (2x); 355_0006R; 355_0028R; 355_0101R; 355_0103R; 356_0022L; 356_0024R |
| `235` | `Resident` | no (sibling-only) | `glossed_sibling` | 355_0006L; 355_0006R; 355_0025L; also unglossed 355_0036R |
| `244` | `Stat` | no (sibling-only) | `glossed_sibling` | 356_0120L ('de Stat van Embden selfs') |
| `265` | `Keijser` | no (sibling-only) | `glossed_sibling` | 355_0019R ('265.169'); 356_0022R ('den Keijser en sijn Envoye') |
| `275` | `Brandenburgh` | no (sibling-only) | `glossed_sibling` | 355_0006L; 355_0006R; 355_0025L; also unglossed 355_0036R, 356_0163L |
| `277` | `Lunenburgh` | no (sibling-only) | `glossed_sibling` | 356_0024R ('van Lunenb.'); also unglossed 355_0040L |
| `295` | `Weser` | no (sibling-only) | `glossed_sibling` | 355_0098L ('de Revieren de Weser en Elve') |
| `296` | `Elve` | no (sibling-only) | `glossed_sibling` | 355_0098L ('de Revieren de Weser en Elve') |
| `299` | `Haer Ho: Mo:` | no (sibling-only) | `glossed_sibling` | 356_0126L ('haer ho mo') |
| `302` | `Hollant` | yes | `glossed_target` | 355_0101R inline gloss ('in Hollant.') |
| `346` | `Raden` | no (sibling-only) | `glossed_sibling` | 356_0022R ('en eenige [Hoge] Raden') |
| `350` | `Sweden` | no (sibling-only) | `glossed_sibling` | 356_0022L ('Sueden'); 356_0126L ('Sweden'); also unglossed 356_0163L |
| `372` | `Denemarcken` | no (sibling-only) | `glossed_sibling` | 355_0026R ('Denemarcken'); 356_0022R ('Denem.'); also unglossed 356_0163L |
| `373` | `Coninck` | yes | `glossed_sibling` | 356_0022R ('den Co: [van Denem.]') |
| `392` | `Vranckrijck` | no (sibling-only) | `glossed_sibling` | 355_0006L ('met Vrc:') |

## 5. Paleographic & Ink Audit Notes

- **Moeringh's cursive `8` (`358_0064L`, `355_0101R`, `355_0102L`, `355_0034L`, `355_0006R`, `355_0028R`, `356_0022R`):** Across the entire 1681–1684 correspondence, Moeringh writes `8` as an open-top U-cup followed by a diagonal downstroke (resembling `01` at reduced resolution). Side-by-side 4x comparison against the clear date `1684` on `358_0064L` confirms:
  - `358_0064L` token 4 = `82` (`geen`), sitting directly between `80 = en` and `83 = gene`, and token 15 = `91` (`heeft`, confirmed independently on unglossed `355_0072L`, `67 . 215 . 91` = `die Heer heeft`), confirming and grounding the two bracketed words of the 23/27 Dec 2026 screening draft by `dbourdeau with Claude (Opus 5.6)` (`"dat den Coninck [geen] geweten [heeft]"`). Neither `392` nor `267` (cited as open in that screening note) occurs in the bare-ink tokens of the three target letters (`355_0002L`, `355_0101R`–`0102L`, `358_0064L`): genuine `392` is independently clerk-glossed `Vranckrijck` on sibling `355_0006L` (`113 . 392` = `met Vrc:`), whereas `267` does not appear in the three target letters or our 22 clerk-glossed sibling runs (either a low-zoom screening reading or a code on another unscreened folio in the `265–392` polity/sovereign range between `265=Keijser` and `275=Brandenburgh`).
  - `355_0034L`, `355_0006R`, `356_0022R` (`sijn`) = `138` (not `130`), restoring strict alphabetical order after `132 = ontrent` and before `141 = selfs`.
  - `355_0101R` line 2 token 3 = `85` (`gemelte`), matching `85 . 210` on `355_0019L` and the margin gloss `welgem.` (`welgemelte`).
  - `355_0102L` line 10 token 2 = `108` (visual runner-up `100`), kept strictly open alongside `139` because neither is attested in a glossed sibling letter.
- **No silent edits:** Every raw bare-ink token is preserved verbatim in `tokens.tsv`; editorial normalizations (`u` -> `v`, capitalization, and tentative brackets `[?sijne] [?Majesteit]`) are strictly separated from raw key output.
