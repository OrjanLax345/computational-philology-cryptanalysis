# Decipherment Report — Cat #2922 (`HIL/57/77–80`, 14 October 1912)

- **Attribution:** Google Gemini (via Google Antigravity)
- **Catalogue target:** `cyphersolver` Unsolved Catalogue No. **2922** (Class A, `attempted, open` as of 20 Dec 2026)
- **Archive & shelfmark:** Durham University Library, Abbas Hilmi II Papers, `HIL/57/77–80` (*Crowned Heads*): Sheet I `HIL/57/80` (IIIF canvas 50), Sheet II `HIL/57/79` (canvas 49), Sheet III `HIL/57/78` (canvas 48), Sheet IV `HIL/57/77` (canvas 47)
- **Date & routing:** Monday, **14 October 1912** (preamble `SSS DDD PARIS 27597-153-14/10-18=`; Vienna receiving stamp `P N 27 / 14 OCT 12 / TEUFELBARGER`; address `D = SON ALTESSE KHÉDIVE / HOTEL IMPÉRIAL WIEN`)
- **Correspondents:** **Prince Ahmad Fuad** (`HOMMAGES DÉVOUÉS = FOUAD =`, later King Fuad I of Egypt) in Paris (just returned from Rome) to **Khedive Abbas Hilmi II** of Egypt at the Hotel Imperial, Vienna
- **Status & Classification:** **Full codebook decipherment** — **136/143 tokens (95.1%; 107/110 distinct groups)** resolve directly to visually verified printed entries in F.-J. Sittler's *Dictionnaire abréviatif chiffré* (4th ed., Paris, 1879); the remaining **7/143 tokens (4.9%; 3/110 distinct groups: `5731 ×2`, `5732 ×2`, `5737 ×3`)** resolve to printed blank lines (`31, 32, 37`) inside Sittler's 12-line end-of-`G` custom-addition block (`p. 42, lines 28–39`), which are contextually glossed and kept strictly separate from printed text.

---

## 1. Prior Work & Attribution

- **16 Nov 2026 (Wave 18 Durham sweep):** First transcription of all 143 groups (`research/sweep_2026-11-15_wave18_durham2/raw/hil57_77-80_groups.txt`), noting no clear copy in `HIL/57` and that plain lookup in `HIL/155` yields nonsense.
- **20 Dec 2026 (Vincent Johansson, issue #2748):** Independent collation at 1,600 px confirming all 143/143 groups (`36 + 38 + 35 + 34`) identically, and demonstrating via numeric range tests that plain use of `HIL/150, 152, 154, 155` is excluded.
- **This work (ciphertext-only with respect to key material):** Exhaustively eliminates all tested superencipherments of `HIL/150, 152, 154, 155`, identifies the exact printed codebook (**F.-J. Sittler, *Dictionnaire abréviatif chiffré*, 1879**) and recovers its exact *pagination conventionnelle* key (`sittler_page = 99 - cipher_page`, `sittler_line = cipher_line`), visually verifies all 110/110 codegroups directly against the printed 1879 codebook PDF and all 143/143 telegram groups against the Durham IIIF scans, and proves the break via 10,000-trial Monte Carlo null controls (`z = +27.2σ` to `+49.8σ`, `0/10,000` hits).
- **No prior publication found:** Checked `cyphersolver` (`cat2922.json`, `docs/solve/2922.html`), DECODE, Tomokiyo's `cryptiana`, Lasry's list, and published Abbas Hilmi II catalogues; no prior decipherment of `HIL/57/77–80` is recorded.

---

## 2. Codebook & Key

### 2.1 Codebook Identification
- **Title:** F.-J. Sittler, *Dictionnaire abréviatif chiffré*, 4me Édition, Paris: Imprimerie Lefebvre (Passage du Caire, 87–89), 1879.
- **Edition invariance:** Printed on the verso of the title page (PDF p. 8): **`TOUTES LES ÉDITIONS SONT SEMBLABLES.`** Every edition shares identical 100-page × 100-line (`00..99`) pagination.
- **Physical layout:** 100 unnumbered dictionary pages (each headed `Page ______` with two 50-line columns numbered `00–49` and `50–99`). In the Google Books copy used for verification (Bibliothèque S.J. Les Fontaines, Chantilly, `BC 208/6`, 120 PDF pages), canonical Sittler pages `00..99` correspond to PDF pages `9–19` (`00..10`) and `22–110` (`11..99`), with PDF pages `20–21` being duplicate scans of pages `18–19`.
- **Instructions (*Correspondance secrète*, PDF pp. 111–113):** Sittler directs correspondents to adopt a shared **`pagination conventionnelle`** numbering the 100 blank page headers from `00` to `99` in any agreed order, and reserves blank lines at the end of each alphabetical letter (*"A la fin de chaque lettre, quelques lignes ont été laissées vides pour recevoir les mots ou noms propres qu'il pourrait convenir aux correspondants d'y ajouter"*).

### 2.2 Exact Key Formula
Prince Ahmad Fuad and Khedive Abbas Hilmi II numbered their copies of Code Sittler **backwards from `99` down to `00`**, leaving line numbers `00..99` unshifted:

- **Decryption:** `sittler_page = 99 - cipher_page` (`d0' = 9 - d0`, `d1' = 9 - d1`); `sittler_line = cipher_line` (`d2' = d2`, `d3' = d3`).
- **Encryption:** `cipher_group = f"{99 - sittler_page:02d}{sittler_line:02d}"`.
- **Structural diagnostic explained:** This immediately explains why cipher page `99` had 5 tokens (`9943, 9946, 9958, 9980 ×2`) despite Sittler's alphabetical page `99` ending in *W/X/Y/Z*: `99 - 99 = 00` is Sittler's **first page (`A`: *S'abstenir de, Absurde, Accepter, Accorder/accord*)**!

---

## 3. Elimination of Alternative Hypotheses & Statistical Proof

### 3.1 Exhaustive Eliminations
- **Durham codebooks (`HIL/150, 152, 154, 155`):** All four excluded (`HIL/150` is a 3-/5-digit Ottoman Turkish codebook; `HIL/152` and `HIL/154` are mathematically excluded under all carry/non-carry/digit-perm/`S_10` transforms by range and zero-freeness; `HIL/155` is excluded across all `10,000` carry/rev-carry/non-carry/sep-mod100, `480,000` digit-perm×additive, `3,628,800` `S_10`, and `100!` page-perm Hungarian sweeps).
- **Plain & single-key Sittler (1879):** Tested plain (`0`-based, `1`-based, Chantilly `-20`), all `50,000` carry / rev-carry / non-carry / rev-non-carry / separate-mod-100 shifts, and all `1,200,000` `(24 digit perms × 50,000 shifts)` — all pure noise.
- **Exhaustive `40,000` affine `(±p + kp mod 100, ±l + kl mod 100)` family on Sittler:** Our solution `p = (-cp + 99) % 100, l = cl` ranks **#1/40,000** with combined score **`289.0`** vs. runner-up **`69.0`** (over 4× lower).

### 3.2 10,000-Trial Monte Carlo Null Controls
Using an objective, message-independent French scoring model (`PURE_FUNC` = standard French function words only; `SYNTACTIC` = general French grammatical bigrams such as preposition+infinitive, `ne pas`+infinitive, `très`+adj/adv, `Votre`+title, adjacent syllable/letter chains, adjacent day/time pairs; `GEO_DIPLO` = countries and war/peace terms):

| Null Control (`N = 10,000`) | Metric | Null Mean | Null Std | Null Max | Observed | `z`-score | Hits `>= obs` | Empirical `p` |
|---|---|---|---|---|---|---|---|---|
| Random page perms (fixed lines) | Pure function words only | 5.48 | 6.48 | 48.0 | **182.0** | **+27.22σ** | `0 / 10,000` | `< 0.00010` |
| Random page perms (fixed lines) | Syntactic bigrams only | 0.45 | 1.50 | 17.0 | **56.0** | **+37.11σ** | `0 / 10,000` | `< 0.00010` |
| Random page perms (fixed lines) | Combined | 7.49 | 8.00 | 65.0 | **289.0** | **+35.19σ** | `0 / 10,000` | `< 0.00010` |
| Exhaustive `10,000` carry additives | Pure function words only | 3.63 | 4.83 | 37.0 | **182.0** | **+36.92σ** | `0 / 10,000` | `< 0.00010` |
| Exhaustive `10,000` carry additives | Combined | 5.11 | 5.75 | 46.0 | **289.0** | **+49.35σ** | `0 / 10,000` | `< 0.00010` |
| Random `(page_perm, line_shift)` | Pure function words only | 3.67 | 4.77 | 52.0 | **182.0** | **+37.36σ** | `0 / 10,000` | `< 0.00010` |
| Random `(page_perm, line_shift)` | Combined | 5.16 | 5.70 | 52.0 | **289.0** | **+49.80σ** | `0 / 10,000` | `< 0.00010` |

### 3.3 Independent Internal & Historical Cross-Checks
1. **Calendar day-of-week lock:** The telegram is stamped **`14 OCT 12`** (**Monday**, 14 October 1912). Its decoded body explicitly says **`minuit demain mardi`** (`4241 7662 4574` = midnight tomorrow, **Tuesday 15 Oct 1912**, the exact expiry of the Italian ultimatum and signing of the preliminary Ouchy peace protocol) and **`mercredi prochain`** (`4308` = **Wednesday 16 Oct 1912**).
2. **Exact syllabic spellings (per Sittler's rule, PDF p. 113):**
   - `9138 4982 3918 2424` → `Bal.` + `Ka (syll.).` + `Ni (syll.).` + `Que.` = **`balkanique`** (preceded by `8494` = `Coaliser, coalition.` → *coalition balkanique*!).
   - `1655 5532 7887` → `Sa (syll.).` + `I (lettre).` + `D (lettre).` = **`Saïd`** (preceded by `0131` = `J'ai vu.` → *J'ai vu Saïd*!).
3. **Blank-line clustering on Sittler p. 42:** Out of 110 distinct codegroups, 107 hit printed entries and the **only 3** unprinted groups (`5731, 5732, 5737`) all fall inside the 12-line blank end-of-`G` custom-addition block on Sittler p. 42 (`lines 28–39`, between `27 Gutta-percha.` and `40 Gy (syll.).`).

---

## 4. Key-Table Hygiene & Visual Verification

- **Attestation split:** `110` active codegroups (`0` unused) = **`23`** attested `>= 2×` (`56` tokens) + **`87`** singletons (`1×`, `87` tokens).
- **Printed vs. custom coverage:** **`107/110` types (`136/143` tokens = `95.1%`)** printed in Sittler (1879) + **`3/110` types (`7/143` tokens = `4.9%`)** unprinted custom end-of-`G` additions (`5731, 5732, 5737`).
- **Forward re-encryption:** `143/143` (`100.0%`) deterministic bijection with `0` clerk slips and `0` transcription discrepancies against the four Durham IIIF scans (`HIL/57/80, 79, 78, 77`).
- **Visual verification against the 1879 PDF:** Every single one of the `110` distinct codegroups was cropped from the Sittler 1879 PDF at 220 DPI (with neighboring anchor lines) and visually checked, correcting 9 Google Books OCR artifacts (`7887 D (lettre).`, `6502 Ils être ou elles être.`, `5532 I (lettre).`, `4063 Ne pas.`, `1600 Rome.`, `1655 Sa (syll.).`, `1551 Savoir.`, `1316 Si.`, `0560 Turquie.`).

---

## 5. Unprinted Custom Additions (`Sittler p. 42, lines 31, 32, 37`)

All three unprinted groups map into Sittler's printed blank lines `28–39` at the end of letter **`G`** (`p. 42`, PDF p. 53) — the same mechanism visibly used by the Khedivial secretariat in `HIL/155` (where custom names such as `Fakhry Pacha`, `Fouad Pacha Prince`, `Hussein Pacha Prince` are written into end-of-letter blank slots). Their printed text is absent from the 1879 book; the contextual glosses below are **editorial inferences**, strictly separated from printed lookups:

| Cipher Group | Sittler Coord | Count | Attested Contexts in Cat #2922 | Editorial Gloss (Contextual Inference) |
|---|---|---|---|---|
| `5731` | `42.31` (blank `G`) | `2×` | `si plénipotentiaire [5731] ne pas signer paix` (`#51–56`); `Si Votre Altesse télégraphie [5731] pour accepter paix Italie` (`#107–115`) | **Ottoman Government / Grand Vizier** (e.g., *Gouvernement ottoman* / *Grand Vizir* / *Ghazi [Moukhtar Pacha]*) |
| `5732` | `42.32` (blank `G`) | `2×` | `Mon voyage avait [pour] but voir [5732] pour savoir exactement décision [5737]` (`#4–14`); `[5732] est très décidé agir énergiquement après ce dernier délai accordé Turquie` (`#60–71`) | **Italian leader seen in Rome** — most plausibly Prime Minister **Giovanni Giolitti** (*Giolitti*, masculine singular, initial `G`) |
| `5737` | `42.37` (blank `G`) | `3×` | `décision [5737]` (`#13–14`); `concessions faites par [5737] sont énormes` (`#34–39`); `car [5737] a résolu de attaquer vigoureusement Turquie mercredi prochain` (`#44–50`) | **Italian Government** — most plausibly ***Gouvernement italien*** (initial `G`; Sittler p. 41 has `41.38 Gouvernement`, `41.39 Le gouvernement de`, but no entry for *Gouvernement italien*) |

*(Note on `#137` `3661 -> S63.61: Papa.` following `J'ai vu Saïd. Il [n']a rien de positif. Il a promis seulement télégraphier Papa gravité situation par moi expliquée`: `Papa.` is the exact printed Sittler entry at `63.61`, visually verified on PDF p. 74; `Saïd` and `Papa` are preserved verbatim without unproven biographical speculation.)*

---

## 6. Raw Unedited Decode, Normalized French Reading & English Translation

### 6.1 Raw Unedited Sittler 1879 Decode (By Sheet)
- Sheet I (HIL/57/80): Rentré | Ce matin | De | Rome | Mon | Voyager, voyage | Avoir (imparfait) | But | Voir | [5732=S4232:BLANK_G] | Pour | Savoir | Exact, exactement | Décision | [5737=S4237:BLANK_G] | Etat | Réel, réellement | Négocier, négociation | Paix | Il être ou elle être | Absurde, absurdité | Que | Turquie | Avoir voulu | Modifier, modification | Dernier, dernièrement | Accorder, accord | Concerter, concert | Entre | Négociateur | Italien | Et | Turc, Turque | Car | Concéder, concession | Faites
- Sheet II (HIL/57/79): Par | [5737=S4237:BLANK_G] | Ils être ou elles être | Enorme, énormément | Maintenant | Situer, situation | Très | Grave, gravement | Car | [5737=S4237:BLANK_G] | Avoir résolu de | Attaquer, attaque | Vigoureux, vigoureusement | Turquie | Mercredi prochain | Si | Plénipotentiaire | [5731=S4231:BLANK_G] | Ne pas | Signer, signature | Paix | Minuit | Demain | Mardi | [5732=S4232:BLANK_G] | Est | Très | Décider | Agir | Energique, énergiquement | Après | Ce, cet, cette | Dernier, dernièrement | Délai | Accorder, accord | Turquie | Coaliser, coalition | Bal
- Sheet III (HIL/57/78): Ka (syll.) | Ni (syll.) | Que | Attendre avec impatience | Imminent | Solution | Négocier, négociation | Pour | Déclarer, déclaration | Guerre, guerrier | Si | Paix | Avec | Italie | Est | Signer, signature | Grèce | S'abstenir de | Déclarer, déclaration | Guerre, guerrier | Turquie | Qui | Améliorer, amélioration | Beaucoup | Ses | Condition | Autrement | Je | Prévoir | Désastre | Inévitable, inévitablement | Pour | Turquie | Si | Votre
- Sheet IV (HIL/57/77): Altesse | Télégraphier, télégraphie | [5731=S4231:BLANK_G] | Pour | Accepter | Paix | Italie | Peut-être | On | Pouvoir (futur) | Arriver | Encore | En temps utile | Pour | Eviter | Débacle | J'ai vu | Sa (syll.) | I (lettre) | D (lettre) | Il a | Rien | De | Positif, positivement | Il a | Promis | Seul, seulement | Télégraphier, télégraphie | Papa | Gravité | Situer, situation | Par | Moi | Expliquer, explication

### 6.2 Normalized French Reading *(editorial insertions & custom-slot glosses in brackets)*
> Rentré ce matin de Rome. Mon voyage avait [pour] but [de] voir [5732: Giolitti?] pour savoir exactement [la] décision [du] [5737: Gouvernement italien?] [et l']état réel [des] négociations [de] paix. Il est absurde que [la] Turquie ait voulu modifier [le] dernier accord concerté entre négociateurs italien[s] et turc[s], car [les] concessions faites par [5737: Gouvernement italien?] sont énormes. Maintenant [la] situation [est] très grave, car [5737: Gouvernement italien?] a résolu d'attaquer vigoureusement [la] Turquie mercredi prochain si [les] plénipotentiaires [du] [5731: Gouvernement ottoman / Grand Vizir?] ne signent pas [la] paix [à] minuit demain mardi. [5732: Giolitti?] est très décidé [à] agir énergiquement après ce dernier délai accordé [à la] Turquie. [La] coalition bal-ka-ni-que [balkanique] attend avec impatience [l']imminente solution [des] négociations pour déclarer [la] guerre. Si [la] paix avec [l']Italie est signée, [la] Grèce s'abstiendra de déclarer [la] guerre [à la] Turquie, qui améliorera beaucoup ses conditions. Autrement je prévois [un] désastre inévitable pour [la] Turquie. Si Votre Altesse télégraphie [au] [5731: Gouvernement ottoman / Grand Vizir?] pour accepter [la] paix [avec l']Italie, peut-être pourra-t-on arriver encore en temps utile pour éviter [la] débâcle. J'ai vu Sa-i-d [Saïd]. Il [n']a rien de positif. Il a promis seulement [de] télégraphier [à] Papa [la] gravité [de la] situation par moi expliquée. — Hommages dévoués, Fouad.

### 6.3 English Translation
> Returned this morning from Rome. My journey had the purpose of seeing [5732: Giolitti?] in order to know exactly the decision of [5737: the Italian Government?] and the real state of the peace negotiations. It is absurd that Turkey should have wanted to modify the final agreement concerted between the Italian and Turkish negotiators, for the concessions made by [5737: the Italian Government?] are enormous. Now the situation is very grave, because [5737: the Italian Government?] has resolved to attack Turkey vigorously next Wednesday [16 Oct 1912] if the plenipotentiaries of [5731: the Ottoman Government / Grand Vizier?] do not sign peace by midnight tomorrow, Tuesday [15 Oct 1912]. [5732: Giolitti?] is very determined to act energetically after this final deadline granted to Turkey. The Balkan coalition [Bal-Ka-Ni-Que] awaits with impatience the imminent outcome of the negotiations in order to declare war. If peace with Italy is signed, Greece will abstain from declaring war on Turkey, which will greatly improve its terms. Otherwise I foresee an inevitable disaster for Turkey. If Your Highness telegraphs [5731: the Ottoman Government / Grand Vizier?] to accept peace with Italy, perhaps it will still be possible to arrive in good time to avert a debacle. I saw Saïd [Sa-I-D]. He has nothing positive. He promised only to telegraph Papa the gravity of the situation as explained by me. — Devoted respects, Fouad.

---

## 7. Historical Context (Monday, 14 October 1912)

Sent from Paris at 18:00 on **Monday, 14 October 1912** — six days after Montenegro opened the First Balkan War (8 October) and on the very eve of the **15 October 1912** expiry of Italy's ultimatum to the Ottoman Empire — Prince Ahmad Fuad reports urgently to Khedive Abbas Hilmi II in Vienna after returning that morning from Rome. Italy (under Prime Minister Giovanni Giolitti) had issued a final midnight Tuesday (15 October) deadline to the Ottoman plenipotentiaries at Ouchy/Lausanne before resuming vigorous military operations on Wednesday (16 October). Fuad warns that the Balkan coalition (*coalition balkanique*) is impatiently waiting to declare war, argues that signing peace with Italy will keep Greece out of the war (Greece in fact declared war on 17/18 October, after the preliminary peace protocol of 15 October and formal Treaty of Ouchy of 18 October 1912), and urges the Khedive to telegraph Constantinople immediately to avert an inevitable Ottoman debacle.

---

## 8. Complete 143-Group Token-by-Token Verification Table

| # | Sheet (`Shelfmark`) | Cipher | Sittler `pp.ll` (1879 PDF) | Visually Verified Printed Entry |
|---|---|---|---|---|
| 000 | I (HIL/57/80) | `1932` | `80.32` (PDF p. 91) | Rentré. |
| 001 | I (HIL/57/80) | `4416` | `55.16` (PDF p. 66) | Ce matin. |
| 002 | I (HIL/57/80) | `7706` | `22.06` (PDF p. 33) | De. |
| 003 | I (HIL/57/80) | `1600` | `83.00` (PDF p. 94) | Rome. |
| 004 | I (HIL/57/80) | `4101` | `58.01` (PDF p. 69) | Mon. |
| 005 | I (HIL/57/80) | `0023` | `99.23` (PDF p. 110) | Voyager, voyage. |
| 006 | I (HIL/57/80) | `9252` | `07.52` (PDF p. 16) | Avoir (imparfait). |
| 007 | I (HIL/57/80) | `8819` | `11.19` (PDF p. 22) | But. |
| 008 | I (HIL/57/80) | `0124` | `98.24` (PDF p. 109) | Voir. |
| 009 | I (HIL/57/80) | `5732` | `42.32` (PDF p. 53) | [BLANK — end-of-G custom addition slot] *(unprinted end-of-G slot)* |
| 010 | I (HIL/57/80) | `3063` | `69.63` (PDF p. 80) | Pour. |
| 011 | I (HIL/57/80) | `1551` | `84.51` (PDF p. 95) | Savoir. |
| 012 | I (HIL/57/80) | `6555` | `34.55` (PDF p. 45) | Exact, exactement. |
| 013 | I (HIL/57/80) | `7770` | `22.70` (PDF p. 33) | Décision. |
| 014 | I (HIL/57/80) | `5737` | `42.37` (PDF p. 53) | [BLANK — end-of-G custom addition slot] *(unprinted end-of-G slot)* |
| 015 | I (HIL/57/80) | `6651` | `33.51` (PDF p. 44) | Etat. |
| 016 | I (HIL/57/80) | `2132` | `78.32` (PDF p. 89) | Réel, réellement. |
| 017 | I (HIL/57/80) | `4094` | `59.94` (PDF p. 70) | Négocier, négociation. |
| 018 | I (HIL/57/80) | `3645` | `63.45` (PDF p. 74) | Paix. |
| 019 | I (HIL/57/80) | `6699` | `33.99` (PDF p. 44) | Il être ou elle être. |
| 020 | I (HIL/57/80) | `9946` | `00.46` (PDF p. 9) | Absurde, absurdité. |
| 021 | I (HIL/57/80) | `2424` | `75.24` (PDF p. 86) | Que. |
| 022 | I (HIL/57/80) | `0560` | `94.60` (PDF p. 105) | Turquie. |
| 023 | I (HIL/57/80) | `0191` | `98.91` (PDF p. 109) | Avoir voulu. |
| 024 | I (HIL/57/80) | `4270` | `57.70` (PDF p. 68) | Modifier, modification. |
| 025 | I (HIL/57/80) | `7568` | `24.68` (PDF p. 35) | Dernier, dernièrement. |
| 026 | I (HIL/57/80) | `9980` | `00.80` (PDF p. 9) | Accorder, accord. |
| 027 | I (HIL/57/80) | `8262` | `17.62` (PDF p. 28) | Concerter, concert. |
| 028 | I (HIL/57/80) | `6716` | `32.16` (PDF p. 43) | Entre. |
| 029 | I (HIL/57/80) | `4093` | `59.93` (PDF p. 70) | Négociateur. |
| 030 | I (HIL/57/80) | `5047` | `49.47` (PDF p. 60) | Italien. |
| 031 | I (HIL/57/80) | `6633` | `33.33` (PDF p. 44) | Et. |
| 032 | I (HIL/57/80) | `0558` | `94.58` (PDF p. 105) | Turc, Turque. |
| 033 | I (HIL/57/80) | `8723` | `12.23` (PDF p. 23) | Car. |
| 034 | I (HIL/57/80) | `8256` | `17.56` (PDF p. 28) | Concéder, concession. |
| 035 | I (HIL/57/80) | `6350` | `36.50` (PDF p. 47) | Faites. |
| 036 | II (HIL/57/79) | `3668` | `63.68` (PDF p. 74) | Par. |
| 037 | II (HIL/57/79) | `5737` | `42.37` (PDF p. 53) | [BLANK — end-of-G custom addition slot] *(unprinted end-of-G slot)* |
| 038 | II (HIL/57/79) | `6502` | `34.02` (PDF p. 45) | Ils être ou elles être. |
| 039 | II (HIL/57/79) | `6892` | `31.92` (PDF p. 42) | Enorme, énormément. |
| 040 | II (HIL/57/79) | `4689` | `53.89` (PDF p. 64) | Maintenant. |
| 041 | II (HIL/57/79) | `1366` | `86.66` (PDF p. 97) | Situer, situation. |
| 042 | II (HIL/57/79) | `0679` | `93.79` (PDF p. 104) | Très. |
| 043 | II (HIL/57/79) | `5869` | `41.69` (PDF p. 52) | Grave, gravement. |
| 044 | II (HIL/57/79) | `8723` | `12.23` (PDF p. 23) | Car. |
| 045 | II (HIL/57/79) | `5737` | `42.37` (PDF p. 53) | [BLANK — end-of-G custom addition slot] *(unprinted end-of-G slot)* |
| 046 | II (HIL/57/79) | `1837` | `81.37` (PDF p. 92) | Avoir résolu de. |
| 047 | II (HIL/57/79) | `9320` | `06.20` (PDF p. 15) | Attaquer, attaque. |
| 048 | II (HIL/57/79) | `0246` | `97.46` (PDF p. 108) | Vigoureux, vigoureusement. |
| 049 | II (HIL/57/79) | `0560` | `94.60` (PDF p. 105) | Turquie. |
| 050 | II (HIL/57/79) | `4308` | `56.08` (PDF p. 67) | Mercredi prochain. |
| 051 | II (HIL/57/79) | `1316` | `86.16` (PDF p. 97) | Si. |
| 052 | II (HIL/57/79) | `3284` | `67.84` (PDF p. 78) | Plénipotentiaire. |
| 053 | II (HIL/57/79) | `5731` | `42.31` (PDF p. 53) | [BLANK — end-of-G custom addition slot] *(unprinted end-of-G slot)* |
| 054 | II (HIL/57/79) | `4063` | `59.63` (PDF p. 70) | Ne pas. |
| 055 | II (HIL/57/79) | `1337` | `86.37` (PDF p. 97) | Signer, signature. |
| 056 | II (HIL/57/79) | `3645` | `63.45` (PDF p. 74) | Paix. |
| 057 | II (HIL/57/79) | `4241` | `57.41` (PDF p. 68) | Minuit. |
| 058 | II (HIL/57/79) | `7662` | `23.62` (PDF p. 34) | Demain. |
| 059 | II (HIL/57/79) | `4574` | `54.74` (PDF p. 65) | Mardi. |
| 060 | II (HIL/57/79) | `5732` | `42.32` (PDF p. 53) | [BLANK — end-of-G custom addition slot] *(unprinted end-of-G slot)* |
| 061 | II (HIL/57/79) | `6626` | `33.26` (PDF p. 44) | Est. |
| 062 | II (HIL/57/79) | `0679` | `93.79` (PDF p. 104) | Très. |
| 063 | II (HIL/57/79) | `7763` | `22.63` (PDF p. 33) | Décider. |
| 064 | II (HIL/57/79) | `9756` | `02.56` (PDF p. 11) | Agir. |
| 065 | II (HIL/57/79) | `6870` | `31.70` (PDF p. 42) | Energique, énergiquement. |
| 066 | II (HIL/57/79) | `9403` | `05.03` (PDF p. 14) | Après. |
| 067 | II (HIL/57/79) | `8774` | `12.74` (PDF p. 23) | Ce, cet, cette. |
| 068 | II (HIL/57/79) | `7568` | `24.68` (PDF p. 35) | Dernier, dernièrement. |
| 069 | II (HIL/57/79) | `7640` | `23.40` (PDF p. 34) | Délai. |
| 070 | II (HIL/57/79) | `9980` | `00.80` (PDF p. 9) | Accorder, accord. |
| 071 | II (HIL/57/79) | `0560` | `94.60` (PDF p. 105) | Turquie. |
| 072 | II (HIL/57/79) | `8494` | `15.94` (PDF p. 26) | Coaliser, coalition. |
| 073 | II (HIL/57/79) | `9138` | `08.38` (PDF p. 17) | Bal. |
| 074 | III (HIL/57/78) | `4982` | `50.82` (PDF p. 61) | Ka (syll.). |
| 075 | III (HIL/57/78) | `3918` | `60.18` (PDF p. 71) | Ni (syll.). |
| 076 | III (HIL/57/78) | `2424` | `75.24` (PDF p. 86) | Que. |
| 077 | III (HIL/57/78) | `5433` | `45.33` (PDF p. 56) | Attendre avec impatience. |
| 078 | III (HIL/57/78) | `5416` | `45.16` (PDF p. 56) | Imminent. |
| 079 | III (HIL/57/78) | `1238` | `87.38` (PDF p. 98) | Solution. |
| 080 | III (HIL/57/78) | `4094` | `59.94` (PDF p. 70) | Négocier, négociation. |
| 081 | III (HIL/57/78) | `3063` | `69.63` (PDF p. 80) | Pour. |
| 082 | III (HIL/57/78) | `7771` | `22.71` (PDF p. 33) | Déclarer, déclaration. |
| 083 | III (HIL/57/78) | `5705` | `42.05` (PDF p. 53) | Guerre, guerrier. |
| 084 | III (HIL/57/78) | `1316` | `86.16` (PDF p. 97) | Si. |
| 085 | III (HIL/57/78) | `3645` | `63.45` (PDF p. 74) | Paix. |
| 086 | III (HIL/57/78) | `9225` | `07.25` (PDF p. 16) | Avec. |
| 087 | III (HIL/57/78) | `5046` | `49.46` (PDF p. 60) | Italie. |
| 088 | III (HIL/57/78) | `6626` | `33.26` (PDF p. 44) | Est. |
| 089 | III (HIL/57/78) | `1337` | `86.37` (PDF p. 97) | Signer, signature. |
| 090 | III (HIL/57/78) | `5879` | `41.79` (PDF p. 52) | Grèce. |
| 091 | III (HIL/57/78) | `9943` | `00.43` (PDF p. 9) | S'abstenir de. |
| 092 | III (HIL/57/78) | `7771` | `22.71` (PDF p. 33) | Déclarer, déclaration. |
| 093 | III (HIL/57/78) | `5705` | `42.05` (PDF p. 53) | Guerre, guerrier. |
| 094 | III (HIL/57/78) | `0560` | `94.60` (PDF p. 105) | Turquie. |
| 095 | III (HIL/57/78) | `2474` | `75.74` (PDF p. 86) | Qui. |
| 096 | III (HIL/57/78) | `9680` | `03.80` (PDF p. 12) | Améliorer, amélioration. |
| 097 | III (HIL/57/78) | `9014` | `09.14` (PDF p. 18) | Beaucoup. |
| 098 | III (HIL/57/78) | `1300` | `86.00` (PDF p. 97) | Ses. |
| 099 | III (HIL/57/78) | `8293` | `17.93` (PDF p. 28) | Condition. |
| 100 | III (HIL/57/78) | `9207` | `07.07` (PDF p. 16) | Autrement. |
| 101 | III (HIL/57/78) | `5083` | `49.83` (PDF p. 60) | Je. |
| 102 | III (HIL/57/78) | `2713` | `72.13` (PDF p. 83) | Prévoir. |
| 103 | III (HIL/57/78) | `7596` | `24.96` (PDF p. 35) | Désastre. |
| 104 | III (HIL/57/78) | `5202` | `47.02` (PDF p. 58) | Inévitable, inévitablement. |
| 105 | III (HIL/57/78) | `3063` | `69.63` (PDF p. 80) | Pour. |
| 106 | III (HIL/57/78) | `0560` | `94.60` (PDF p. 105) | Turquie. |
| 107 | III (HIL/57/78) | `1316` | `86.16` (PDF p. 97) | Si. |
| 108 | III (HIL/57/78) | `0173` | `98.73` (PDF p. 109) | Votre. |
| 109 | IV (HIL/57/77) | `9664` | `03.64` (PDF p. 12) | Altesse. |
| 110 | IV (HIL/57/77) | `0818` | `91.18` (PDF p. 102) | Télégraphier, télégraphie. |
| 111 | IV (HIL/57/77) | `5731` | `42.31` (PDF p. 53) | [BLANK — end-of-G custom addition slot] *(unprinted end-of-G slot)* |
| 112 | IV (HIL/57/77) | `3063` | `69.63` (PDF p. 80) | Pour. |
| 113 | IV (HIL/57/77) | `9958` | `00.58` (PDF p. 9) | Accepter. |
| 114 | IV (HIL/57/77) | `3645` | `63.45` (PDF p. 74) | Paix. |
| 115 | IV (HIL/57/77) | `5046` | `49.46` (PDF p. 60) | Italie. |
| 116 | IV (HIL/57/77) | `3391` | `66.91` (PDF p. 77) | Peut-être. |
| 117 | IV (HIL/57/77) | `3710` | `62.10` (PDF p. 73) | On. |
| 118 | IV (HIL/57/77) | `3095` | `69.95` (PDF p. 80) | Pouvoir (futur). |
| 119 | IV (HIL/57/77) | `9454` | `05.54` (PDF p. 14) | Arriver. |
| 120 | IV (HIL/57/77) | `6863` | `31.63` (PDF p. 42) | Encore. |
| 121 | IV (HIL/57/77) | `0842` | `91.42` (PDF p. 102) | En temps utile. |
| 122 | IV (HIL/57/77) | `3063` | `69.63` (PDF p. 80) | Pour. |
| 123 | IV (HIL/57/77) | `6553` | `34.53` (PDF p. 45) | Eviter. |
| 124 | IV (HIL/57/77) | `7710` | `22.10` (PDF p. 33) | Débacle. |
| 125 | IV (HIL/57/77) | `0131` | `98.31` (PDF p. 109) | J'ai vu. |
| 126 | IV (HIL/57/77) | `1655` | `83.55` (PDF p. 94) | Sa (syll.). |
| 127 | IV (HIL/57/77) | `5532` | `44.32` (PDF p. 55) | I (lettre). |
| 128 | IV (HIL/57/77) | `7887` | `21.87` (PDF p. 32) | D (lettre). |
| 129 | IV (HIL/57/77) | `9276` | `07.76` (PDF p. 16) | Il a. |
| 130 | IV (HIL/57/77) | `1768` | `82.68` (PDF p. 93) | Rien. |
| 131 | IV (HIL/57/77) | `7706` | `22.06` (PDF p. 33) | De. |
| 132 | IV (HIL/57/77) | `3004` | `69.04` (PDF p. 80) | Positif, positivement. |
| 133 | IV (HIL/57/77) | `9276` | `07.76` (PDF p. 16) | Il a. |
| 134 | IV (HIL/57/77) | `2647` | `73.47` (PDF p. 84) | Promis. |
| 135 | IV (HIL/57/77) | `1308` | `86.08` (PDF p. 97) | Seul, seulement. |
| 136 | IV (HIL/57/77) | `0818` | `91.18` (PDF p. 102) | Télégraphier, télégraphie. |
| 137 | IV (HIL/57/77) | `3661` | `63.61` (PDF p. 74) | Papa. |
| 138 | IV (HIL/57/77) | `5872` | `41.72` (PDF p. 52) | Gravité. |
| 139 | IV (HIL/57/77) | `1366` | `86.66` (PDF p. 97) | Situer, situation. |
| 140 | IV (HIL/57/77) | `3668` | `63.68` (PDF p. 74) | Par. |
| 141 | IV (HIL/57/77) | `4274` | `57.74` (PDF p. 68) | Moi. |
| 142 | IV (HIL/57/77) | `6431` | `35.31` (PDF p. 46) | Expliquer, explication. |
