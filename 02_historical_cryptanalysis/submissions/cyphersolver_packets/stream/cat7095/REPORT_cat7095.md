# Catalogue #7095 — Soviet Four-Digit Radiogram No. 49 (CAW-WBH, 10 April 1921)

**License:** MIT License (see LICENSE)

## Verdict
**`TRAFFIC_CARD_ONLY`** (no escalation: `nominate=false`) — Clean short archival intercept (`15` four-digit groups + `točka`, `454`, `tire` = `18` tokens matching `18 gr`). Pooled with its direct same-system sibling `#11171` (PDF p. 93, `14` groups), the combined `29` four-digit groups remain far too short for ciphertext-only key recovery, and all `13` published 1920–22 Soviet tables plus `mod 100` shifts yielded zero coherent Russian plaintext.

## Primary Witness
| File | Bytes | SHA-256 | Location |
|---|---:|---|---|
| `I_301_8_655_4.pdf` | `123,333,917` | `5d755440bbf48d50fdcf5709bc779b71b51562975faa112f054ce579e6141661` | CAW-WBH `I.301.8.655` part 4, PDF p. 95 upper (folio 454, `L.dz. 763/N`, radio no. 49) |

### Verbatim Header & Footer
- **Header:** `Pluton Radjotelegraficzny № 2 / L. dz. 763/N / Pilne! / 4 äs de 4 äg = sledite nr 49 b 73 18 gr 10/IV 16h20 =`
- **Footer:** `nr 15/s = 4 äs à 4 äg stop Pluton Rdt № 2 stop L dz 763/N stop 10/IV 1921 stop 14h25 stop odebrał Wijbowski [uncertain] stop`

### Verbatim Ciphertext (18 Tokens)
Full annotations and pooled sibling `#11171` are in [`cat7095_groups.tsv`](cat7095_groups.tsv).
- **Line 1:** `7126, 7590, 8866, 8867, 1716, točka 454`
- **Line 2:** `6594, 7336 tire 0276 6711 7126`
- **Line 3:** `8402 3120 6622 6127 2279` *(note: final digit clearly displays a descending hooked `9`, correcting the catalogue text's `2270`)*

## Escalation Checks (1–5)
1. **Check 1 — Companion Folder Sweep (`HIT`):**
   - **PDF p. 93 (folio 452, catalogue `#11171`, `8ob a 4äs = Nr 3, 14 gr`, 11 April 1921, `Nr 664/s`):** Direct same-system sibling sharing exact 4-digit groups **`8402`** and **`3120`**, plus `d34` suffixes **`27`** (`4×`: `6127`, `1227`, `8127`, `7127`) and **`67`** (`4×`: `8867`, `5867`, `7867`, `0867`). Pooled in `cat7095_groups.tsv` (`29` four-digit groups total).
   - **PDF p. 95 lower (catalogue `#7096`, `8ob de 8nn = nr 29`, 10 April 1921):** Separate Soviet station pair (`79` four-digit groups + `998` + `sew`/`ook`/`rok`). Shares **0** exact 4-digit groups with `#7095` and exhibits an inverted IC profile (`4d_IC=0.0071`, `d12_IC=0.0438` vs `d34_IC=0.0185`, compared to `#11171` `d34_IC=0.0659`).
   - **PDF pp. 94 & 96 (catalogue `#9588`, `Zvezda 871/op`):** Separate 6- and 7-digit Zvezda traffic.
   - **PDF p. 97 (folio 456):** Blank `OPRACOWANIE` worksheet cover marked `Żywczik` [uncertain] in red pencil.
2. **Check 2 — Intra-Group Digit Permutation (`RUN`):** `escalation_checks.py digit-perm` (`4!=24`) on pooled `#7095+#11171` (`29` groups): unique counts `[9,8,7,8]`, identity `18.05`, best `CBDA=23.0` (`z=1.639`). Companion `#7096` (`79` groups): unique counts `[10,10,10,10]`, identity `0.05`.
3. **Check 3 — Block Route Transposition (`NOT_APPLICABLE`):** Numeric 4-digit cipher, not a letter transposition.
4. **Check 4 — Sibling Keys & Shifts (`HIT`):** Tested `13` cached 1920–22 Soviet tables (`solnze1921c1–c4`, `anchar1921`, `swet1921`, `burja1921`, `kaspij1920`, `kubaniec1920`, `kwadrat1921`, `sirius1921`) directly on `#7095`, `#11171`, and `#7096`, plus all `100` `mod 100` shifts for `solnze1921c1–c4`, `anchar1921`, `swet1921`, and `burja1921` scored with the DVP SSSR 4-gram Russian LM (`dvp.u32.gz`). Zero coherent Russian plaintext recovered.
5. **Check 5 — Full Corpus (`NOT_APPLICABLE`):** Single short sheet (`pages_available=1`, `pages_transcribed=1`), `29` four-digit groups pooled with `#11171` — too short for ciphertext-only recovery without additional `4äs`/`4äg` traffic.

## Reproduction
```bash
python -B verify_cat7095.py
python -B replay_cat7095.py
```
Both scripts pass standalone in an isolated temporary directory without external dependencies.
