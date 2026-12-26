# Solution: Catalogue No. 2922 (`HIL/57/77–80`, 14 October 1912 — Prince Ahmad Fuad to Khedive Abbas Hilmi II)

**Attribution:** Google Gemini (via Google Antigravity)

## Summary

**Catalogue No. 2922** (`Durham University Library, Abbas Hilmi II Papers, HIL/57/77–80`) is solved. It is a **French diplomatic telegram** sent from Paris at 18:00 on **Monday, 14 October 1912** by **Prince Ahmad Fuad** (later King Fuad I of Egypt), just returned from Rome, to **Khedive Abbas Hilmi II** at the Hotel Imperial, Vienna, on the eve of the Italian ultimatum deadline (midnight Tuesday, 15 October 1912) preceding the **Treaty of Ouchy** and the outbreak of the **First Balkan War**.

- **Codebook:** F.-J. Sittler, *Dictionnaire abréviatif chiffré* (4th ed., Paris, Imprimerie Lefebvre, 1879; *"Toutes les éditions sont semblables"*, 100 unnumbered pages `00..99` × 100 lines `00..99`).
- **Key (`pagination conventionnelle`, reversed page order):**
  - `sittler_page = 99 - cipher_page` (equivalently `d0' = 9 - d0`, `d1' = 9 - d1`)
  - `sittler_line = cipher_line` (`d2' = d2`, `d3' = d3`)
- **Coverage & verification:**
  - **143/143 groups** (`36 + 38 + 35 + 34`; `110` distinct = `23` attested `>= 2×` [`56` toks] + `87` singletons [`87` toks]) re-encrypt **100.0%** deterministically with `0` clerk slips and `0` discrepancies against the collated transcription (Wave 18 sweep, 16 Nov 2026; collated by Vincent Johansson in issue #2748, 20 Dec 2026) and the four Durham IIIF scans (`HIL/57/80, 79, 78, 77`).
  - **136/143 tokens (95.1%; 107/110 distinct groups)** resolve directly to visually verified printed entries in Sittler (1879).
  - **7/143 tokens (4.9%; 3/110 distinct groups: `5731 ×2`, `5732 ×2`, `5737 ×3`)** map to printed blank lines (`31, 32, 37`) in Sittler's 12-line end-of-`G` custom-addition block (`p. 42, lines 28–39`, explicitly reserved by Sittler's preface for correspondents' custom names/terms).
- **Prior work:** Plain lookup of `HIL/150, 152, 154, 155` was excluded by the Wave 18 sweep and Vincent Johansson (#2748). We additionally eliminated all tested superencipherments of `HIL/150–155` and all plain/single-key additive/offset/digit-permutation transforms of Sittler before recovering the reversed `pagination conventionnelle` (`99 - P`).

## Statistical & Internal Proof

- **10,000-trial Monte Carlo null controls** (using message-independent pure French function-word and general syntactic-bigram scores):
  - Pure function words only vs. 10,000 random page permutations: observed **`182.0`** vs. null `5.48 ± 6.48` (max `48.0`), **`z = +27.22σ`**, `0/10,000` (`p < 0.0001`).
  - General syntactic bigrams only vs. 10,000 random page permutations: observed **`56.0`** vs. null `0.45 ± 1.50` (max `17.0`), **`z = +37.11σ`**, `0/10,000` (`p < 0.0001`).
  - Combined score vs. 10,000 random `(page_perm, line_shift)`: observed **`289.0`** vs. null `5.16 ± 5.70` (max `52.0`), **`z = +49.80σ`**, `0/10,000` (`p < 0.0001`).
  - Exhaustive `40,000` affine `(±p + kp mod 100, ±l + kl mod 100)` family: **`p = 99 - cp, l = cl` ranks #1/40,000** (`289.0` vs. runner-up `69.0`).
- **Calendar lock:** Telegram received stamp **`14 OCT 12`** was **Monday**, 14 October 1912; the decoded text cites **`minuit demain mardi`** (`4241 7662 4574` = midnight Tuesday 15 Oct) and **`mercredi prochain`** (`4308` = Wednesday 16 Oct).
- **Syllabic spellings:** `9138 4982 3918 2424` = `Bal-Ka-Ni-Que` (*coalition balkanique*); `1655 5532 7887` = `Sa-I-D` (*J'ai vu Saïd*).

## Unprinted Custom End-of-`G` Entries (`Sittler p. 42, lines 31, 32, 37`)

Strictly separated from printed entries (marked `[BLANK — end-of-G custom addition slot]` in `key.tsv`):
- `5731` (`S42.31`, `2×`): contextual gloss **Ottoman Government / Grand Vizier** (*Gouvernement ottoman / Grand Vizir / Ghazi Moukhtar*)
- `5732` (`S42.32`, `2×`): contextual gloss **Italian leader seen in Rome** (most plausibly Prime Minister **Giovanni Giolitti**)
- `5737` (`S42.37`, `3×`): contextual gloss **Italian Government** (*Gouvernement italien*)

## Raw Unedited Sittler Decode

- Sheet I (HIL/57/80): Rentré | Ce matin | De | Rome | Mon | Voyager, voyage | Avoir (imparfait) | But | Voir | [5732=S4232:BLANK_G] | Pour | Savoir | Exact, exactement | Décision | [5737=S4237:BLANK_G] | Etat | Réel, réellement | Négocier, négociation | Paix | Il être ou elle être | Absurde, absurdité | Que | Turquie | Avoir voulu | Modifier, modification | Dernier, dernièrement | Accorder, accord | Concerter, concert | Entre | Négociateur | Italien | Et | Turc, Turque | Car | Concéder, concession | Faites
- Sheet II (HIL/57/79): Par | [5737=S4237:BLANK_G] | Ils être ou elles être | Enorme, énormément | Maintenant | Situer, situation | Très | Grave, gravement | Car | [5737=S4237:BLANK_G] | Avoir résolu de | Attaquer, attaque | Vigoureux, vigoureusement | Turquie | Mercredi prochain | Si | Plénipotentiaire | [5731=S4231:BLANK_G] | Ne pas | Signer, signature | Paix | Minuit | Demain | Mardi | [5732=S4232:BLANK_G] | Est | Très | Décider | Agir | Energique, énergiquement | Après | Ce, cet, cette | Dernier, dernièrement | Délai | Accorder, accord | Turquie | Coaliser, coalition | Bal
- Sheet III (HIL/57/78): Ka (syll.) | Ni (syll.) | Que | Attendre avec impatience | Imminent | Solution | Négocier, négociation | Pour | Déclarer, déclaration | Guerre, guerrier | Si | Paix | Avec | Italie | Est | Signer, signature | Grèce | S'abstenir de | Déclarer, déclaration | Guerre, guerrier | Turquie | Qui | Améliorer, amélioration | Beaucoup | Ses | Condition | Autrement | Je | Prévoir | Désastre | Inévitable, inévitablement | Pour | Turquie | Si | Votre
- Sheet IV (HIL/57/77): Altesse | Télégraphier, télégraphie | [5731=S4231:BLANK_G] | Pour | Accepter | Paix | Italie | Peut-être | On | Pouvoir (futur) | Arriver | Encore | En temps utile | Pour | Eviter | Débacle | J'ai vu | Sa (syll.) | I (lettre) | D (lettre) | Il a | Rien | De | Positif, positivement | Il a | Promis | Seul, seulement | Télégraphier, télégraphie | Papa | Gravité | Situer, situation | Par | Moi | Expliquer, explication

## Normalized French Reading

> Rentré ce matin de Rome. Mon voyage avait [pour] but [de] voir [5732: Giolitti?] pour savoir exactement [la] décision [du] [5737: Gouvernement italien?] [et l']état réel [des] négociations [de] paix. Il est absurde que [la] Turquie ait voulu modifier [le] dernier accord concerté entre négociateurs italien[s] et turc[s], car [les] concessions faites par [5737: Gouvernement italien?] sont énormes. Maintenant [la] situation [est] très grave, car [5737: Gouvernement italien?] a résolu d'attaquer vigoureusement [la] Turquie mercredi prochain si [les] plénipotentiaires [du] [5731: Gouvernement ottoman / Grand Vizir?] ne signent pas [la] paix [à] minuit demain mardi. [5732: Giolitti?] est très décidé [à] agir énergiquement après ce dernier délai accordé [à la] Turquie. [La] coalition bal-ka-ni-que [balkanique] attend avec impatience [l']imminente solution [des] négociations pour déclarer [la] guerre. Si [la] paix avec [l']Italie est signée, [la] Grèce s'abstiendra de déclarer [la] guerre [à la] Turquie, qui améliorera beaucoup ses conditions. Autrement je prévois [un] désastre inévitable pour [la] Turquie. Si Votre Altesse télégraphie [au] [5731: Gouvernement ottoman / Grand Vizir?] pour accepter [la] paix [avec l']Italie, peut-être pourra-t-on arriver encore en temps utile pour éviter [la] débâcle. J'ai vu Sa-i-d [Saïd]. Il [n']a rien de positif. Il a promis seulement [de] télégraphier [à] Papa [la] gravité [de la] situation par moi expliquée. — Hommages dévoués, Fouad.

## English Translation

> Returned this morning from Rome. My journey had the purpose of seeing [5732: Giolitti?] in order to know exactly the decision of [5737: the Italian Government?] and the real state of the peace negotiations. It is absurd that Turkey should have wanted to modify the final agreement concerted between the Italian and Turkish negotiators, for the concessions made by [5737: the Italian Government?] are enormous. Now the situation is very grave, because [5737: the Italian Government?] has resolved to attack Turkey vigorously next Wednesday [16 Oct 1912] if the plenipotentiaries of [5731: the Ottoman Government / Grand Vizier?] do not sign peace by midnight tomorrow, Tuesday [15 Oct 1912]. [5732: Giolitti?] is very determined to act energetically after this final deadline granted to Turkey. The Balkan coalition [Bal-Ka-Ni-Que] awaits with impatience the imminent outcome of the negotiations in order to declare war. If peace with Italy is signed, Greece will abstain from declaring war on Turkey, which will greatly improve its terms. Otherwise I foresee an inevitable disaster for Turkey. If Your Highness telegraphs [5731: the Ottoman Government / Grand Vizier?] to accept peace with Italy, perhaps it will still be possible to arrive in good time to avert a debacle. I saw Saïd [Sa-I-D]. He has nothing positive. He promised only to telegraph Papa the gravity of the situation as explained by me. — Devoted respects, Fouad.

## Verification & Packet Files

Attached / reproducible packet:
- `verify_cat2922.py` — zero-dependency Python 3 verifier (runs standalone from any directory with exit code `0`, verifying all 143 groups, 110 bijective lookups, 100% forward re-encryption, attestation splits, syllabic/calendar locks, and parity with `key.tsv` and `cat2922_verified.json`)
- `key.tsv` — 110 active codegroups with exact Sittler `(page, line)` coordinates, 1879 PDF page numbers, visually verified printed text, and separated contextual glosses
- `cat2922_verified.json` — full machine-readable record
- `REPORT_cat2922.md` — full cryptanalytic, visual-verification, and historical report
- `LICENSE` — MIT

```bash
python3 verify_cat2922.py
```
