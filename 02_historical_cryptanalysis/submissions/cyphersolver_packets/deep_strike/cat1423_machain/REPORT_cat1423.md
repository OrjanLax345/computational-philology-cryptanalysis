# Cat #1423 Cryptanalysis & Philological Report: Raymundo Machain to Juan Silvano Godoi (Montevideo, 8 August 1878)

**Attribution:** Google Gemini (via Google Antigravity)  
**Target:** `dbourdeau/cyphersolver` Catalogue `#1423` — Part (b): Raymundo Machain -> Juan Silvano Godoi, Montevideo, 8 August 1878 (`curivsc_003_005_046.pdf`, UC Riverside Special Collections & University Archives, Juan Silvano Godoi papers, MS 003; Calisphere `ark:/86086/n2794480/`).  
**Status & Prior-Work Audit:** Verified OPEN on `dbourdeau/cyphersolver` (`catalogue.json` entry `#1423`, `targets/`, recent 500 issues, and PRs). Catalogue `#1423` was previously split on 5 Nov 2026: Part (a) — Héctor Francisco Decoud (2 Nov 1883, `curivsc_003_004_055.pdf`) and Sofia Perousha (23 Apr 1884) — is already read by Harris G. Warren's typed 29 May 1980 key sheet bound on page 7 of the Decoud PDF; Part (b) — Machain's 8 August 1878 letter — uses a completely unrelated alphabetic cipher and remained open.  
**Key Acquisition:** Ciphertext-only with respect to key material (the clear Spanish framing text on the same two pages establishes the correspondents, date, place, and *Galileo* steamer conspiracy context).  
**Classification:** **Decoded** (all 69 enciphered words read cleanly in Spanish; 321/323 bare-ink tokens exact = **99.38%**, 67/69 words 0-slip exact = **97.10%**, with **2** verified bare-ink clerk slips documented separately from editorial readings).

---

## 1. Cipher System & Algebraic Key Specification

Machain's cipher is a **per-word period-5 Vigenère (polyalphabetic shift) cipher** over a **29-letter 19th-century Spanish alphabet**, where the 5-position shift counter **resets to index 0 at the start of every enciphered word**.

### 1.1 Exact 29-Letter Alphabet (`M = 29`)

| Index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Symbol** | `a` | `b` | `c` | `d` | `e` | `f` | `g` | `h` | `i` | `j` | `k` | `l` | `ll` | `m` | `n` |

| Index | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Symbol** | `ñ` | `o` | `p` | `q` | `r` | `rr` | `s` | `t` | `u` | `v` | `x` | `w` | `y` | `z` |

Four structural properties of this 29-letter alphabet are independently proven by the manuscript itself:
1. **`ll` (index 12) is a single letter in both plaintext and ciphertext:** Plaintext `f o ll e` (*Folle*, R06) encrypts in 4 tokens as `ll y z x` (`ll[12] + 16 = z[28]`), and ciphertext `ll` represents `f+7` (R02, R06, R07b) and `o+25` (R01, R04b, R06, R07a, R08, R09, R11).
2. **`rr` (index 20) and `ñ` (index 15) and `k` (index 10) are single letters:** Verified across all 5 shift columns (e.g., `m[13]+7=rr[20]`, `e[4]+16=rr[20]`, `d[3]+7=k[10]`, `n[14]+25=k[10]`, `e[4]+11=ñ[15]`).
3. **`ch` is NOT in the alphabet:** Plaintext *derecho* (R10) encrypts `c` and `h` separately at positions 4 and 5 as `y` (`c[2]+25=y[27]`) and `n` (`h[7]+7=n[14]`).
4. **`x` (index 25) precedes `w` (index 26) (`... u, v, x, w, y, z`):** Independently confirmed in **both** ciphertext (`q[18]+7=x[25]` 4×, `r[19]+7=w[26]` 4×, `n[14]+11=x[25]` 4×, `e[4]+21=x[25]` 4×, `a[0]+25=x[25]` 7×) and plaintext (`brown` in R05/R08/R10: `w[26]+21 = 47 ≡ 18 = q`, 3×).

### 1.2 Period-5 Per-Word Shift Key (`h, l, o, s, x`)

For a word of alphabet tokens `P[0], P[1], ...`:
- **Encryption:** `C[i] = ALPH[(IDX[P[i]] + SHIFTS[i % 5]) % 29]`
- **Decryption:** `P[i] = ALPH[(IDX[C[i]] - SHIFTS[i % 5]) % 29]`
- **Shifts (`0`-indexed):** `SHIFTS = [7, 11, 16, 21, 25]` (mapping `a -> h, l, o, s, x`).

Notice why prior standard attacks failed:
- Continuous periodic Vigenère/Beaufort fails because the period resets at every word boundary.
- Per-word standard-alphabet Vigenère fails because (i) `ch` is omitted, (ii) `x` precedes `w`, (iii) the 5 shifts `[7, 11, 16, 21, 25]` (`hlosx`) are non-dictionary shifts spaced `+4, +5, +5, +4` across the 29-letter ring rather than a Spanish keyword, and (iv) preliminary cursive readings merged looped `g` into straight-stemmed `q`.
- **Per-word periodic IC diagnostic:** When aligned by `pos mod P` across the final 51 unique words, weighted periodic IC jumps from `0.0487` (`P=1`) to **`0.0961` (`P=5`)** before dropping to `0.0814` (`P=6`) (unweighted column mean: `0.0487` -> **`0.1064`** -> `0.0858`), directly exposing the period-5 word-reset law.
- **Why `u` is the only absent ciphertext symbol (28/29 symbols observed):** The five `(col, PT)` pairs that map to `u[23]` are `(0, o)`, `(1, ll)`, `(2, h)`, `(3, c)`, and `(4, w)` — none of which happens to occur anywhere in Machain's 69 enciphered words.

---

## 2. Mechanical Verification, Attestation Split & Null-Control Proof

- **Enciphered segments:** 14 segments across 12 runs (`R01`–`R12`, with `R04` split around cleartext `- y -` and `R07` split at the ink period).
- **Word accuracy:** **67 / 69 (97.1%)** exact 0-slip bare-ink words; **69 / 69 (100.0%)** read cleanly in Spanish.
- **Token accuracy:** **321 / 323 (99.4%)** exact bare-ink matches (`IC = 0.04709`; frequencies: `l`:29, `x`:28, `ñ`:28, `i`:18, `s`:18, `y`:17, `q`:16, `b`:12, `v`:12, `o`:11, `ll`:11, `g`:11, `a`:11, `f`:11, `rr`:11, `n`:10, `r`:10, `k`:10, `t`:10, `d`:7, `z`:7, `j`:6, `w`:5, `e`:4, `h`:4, `c`:3, `p`:2, `m`:1).
- **Attestation split (`key.tsv`):** **70 active `(col_mod_5, PT -> CT)` cells = 56 attested `>= 2×` + 14 singletons (`1×`)**, zero unattested (`0×`) entries, zero conflicts.
- **Crossed-out false-start confirmation (R10, p.2l l.24):** Immediately after `w ñ q d x rr l g` (*reclamar*, 8 tokens), Machain crossed out `d x .` in ink. Continuing the period-5 counter at positions 8–9 (`col 3: +21`, `col 4: +25`), `d[3]-21 ≡ 11 = l` and `x[25]-25 = 0 = a` -> **`reclamarla`** — confirming the key even on Machain's aborted draft letters.
- **Unbiased Monte Carlo null-control (10,000 random 5-shift keys, seed `20260808`, vs `es_50k.txt`):**
  - All 69 words: **66/69 (95.7%)** exact matches in `es_50k.txt` (only the 2 clerk slips `vapvr`, `tripulacioñ` and seseo `hacerce` fall outside `es_50k.txt`) vs null mean `6.52 ± 2.64` (max `24`), **`z = 22.5σ`, `p < 0.0001`**.
  - Unique 51 words: **48/51 (94.1%)** vs null mean `4.02 ± 1.78` (max `15`), **`z = 24.8σ`, `p < 0.0001`**.

---

## 3. Blind 5× Visual Paleographic Audit & Verified Clerk Slips

Every enciphered glyph was re-audited at 4.5×–5× native resolution directly from `curivsc_003_005_046.pdf`.

### 3.1 Paleographic Corrections over Preliminary Transcription
1. **Cursive `g` vs `q`:** Machain consistently writes `g` with a wide leftward descender loop and `q` with a straight unlooped descender. Restoring looped `g` resolves R03 `c ñ g v x k ñ g s` (*verdadera*), R06 `j l g y ll` (*cargo*), R07b `ll y g f x q ñ i` (*formales*), R08 `a r rr g a` (*tiene*), R10 `v l g s` (*para*), `k ñ g x y n y` (*derecho*), `w ñ q d x rr l g` (*reclamar*), and R11 `j l g y ll`, `v l g s`, `w ñ q d x rr l g`.
2. **`q l` (not `q t`) in R04b and R06:** The second glyph has an open tall loop with no crossbar followed by a hyphen (`q l -` = *la*).
3. **`j l i s` (not `j h i s`) in R06 (p.1 l.12):** Compared side-by-side against `l` in `q l` (same line) and `h` in `l e h` (line immediately below), the second letter lacks the rounded right arch of `h` and matches `l` (`j l i s` = *casa*).
4. **`l e h` (not `l ch`) in R06 (p.1 l.13):** Distinct `e` + `h` continuing `x f rr` from l.12 -> `x f rr l e h` (*queria*).
5. **`s y` (not `s q`) in R10 (p.2l l.22):** Identical `y` to `a y` on l.21 -> `s y a t ñ l` (*nombre*).
6. **`x f v x ñ l x` in R10 (p.2l l.24–25):** On l.25 an ink blot covers a false start before `x`, which is the 7th letter of *quieren* (`x f v x ñ l x`), followed by `x f v n x w t o` (*quitarla*).
7. **`z ñ` and `k ñ e i p ñ e d` in R11 (p.2r l.6–7):** After `ñ x t d a z l` (*inglesa*), `z` + `ñ` (written over a false-start `S`) = *se*; in *deposito*, the 3rd letter has a clear `e`-loop matching `e` in `p ñ e d` (not `c`).
8. **Cleartext `- y -` in R04 (p.1 l.6):** Flanked by hyphens between *el vapor* and *pagar la tripulación*, matching Machain's clear Spanish `y`.

### 3.2 Verified Bare-Ink Clerk Slips (2 / 323 Tokens)
Both slips are verified at 5× native resolution and preserved verbatim in the raw transcription:
1. **R04a, p.1 l.6 (`c l e o ñ` -> raw `vapvr`, editorial *vapor*):** At word pos 3 (`col 3`, shift `+21`), bare ink clearly shows un-dotted `o` instead of expected `i` (`o[16]+21 ≡ 8 = i`), leaving plaintext `o` unshifted (or shifted by `0`).
2. **R04b, p.1 l.6–7 (`a b v j r q l q a ll t` -> raw `tripulacioñ`, editorial *tripulación*):** At word pos 10 (`col 0`, shift `+7`), bare ink clearly shows crossed `t` instead of expected `s` (`n[14]+7 = 21 = s`), a `+1` shift slip on the final letter of an 11-letter word.

---

## 4. Complete Run-by-Run Decipherment (Raw Unedited vs. Editorial)

| Run | Location | Bare-Ink Ciphertext | Raw Unedited Decode | Editorial Reading | Clerk Slip? |
|---|---|---|---|---|---|
| R01 | p.1, l.1 | `i b o o ll` | `bravo` | Bravo | No |
| R02 | p.1, l.2-3 | `ll l q n r w l` | `factura` | factura | No |
| R03 | p.1, l.4-5 | `q r i n x / c ñ g v x k ñ g s / k ñ / a y r i` | `lista verdadera de todo` | lista verdadera de todo | No |
| R04a | p.1, l.6 | `l t / c l e o ñ` | `el vapvr` | el vapor | Yes |
| R04b | p.1, l.6-7 | `v l t s ñ / q l / a b v j r q l q a ll t` | `pagar la tripulacioñ` | pagar la tripulación | Yes |
| R05 | p.1, l.9 | `i b d q k` | `brown` | Brown | No |
| R06 | p.1, l.12-13 | `q l / j l i s / ll y z x / s y / x f rr l e h / n l q x ñ j ñ / j l g y ll` | `la casa folle no queria hacerce cargo` | la casa Folle no quería hacerse cargo | No |
| R07a | p.1, l.14 | `ñ x i n ñ b m q a ll s ñ i` | `instrucciones` | instrucciones | No |
| R07b | p.1, l.14-15 | `ll y g f x q ñ i` | `formales` | formales | No |
| R08 | p.2l, l.12-14 | `i b d q k / a r rr g a / rr r rr v ll / x f rr / i b o o ll / s y i / n l t s / b x o / rr l y s / o f t s z h` | `brown tiene miedo que bravo nos haga una mala jugada` | Brown tiene miedo que Bravo nos haga una mala jugada | No |
| R09 | p.2l, l.17 | `i b o o ll` | `bravo` | Bravo | No |
| R10 | p.2l, l.21-25 | `i b d q k / x f v x ñ l / x f rr / a y r i / c l n s / h / s y a t ñ l / k ñ / l t / v l g s / a ñ b x ñ / k ñ g x y n y / h / w ñ q d x rr l g / z r / x f v x ñ l x / x f v n x w t o` | `brown quiere que todo vaya a nombre de el para tener derecho a reclamar si quieren quitarla` | Brown quiere que todo vaya á nombre de él para tener derecho á reclamar si quieren quitarla | No |
| R11 | p.2r, l.6-10 | `b x o / j l i s / ñ x t d a z l / z ñ / n l t s / j l g y ll / k ñ y / k ñ e i p ñ e d / v l g s / v y r x ñ / w ñ q d x rr l g / z r / q l i / x f v n x s / X f rr / f y / rr l b v x w ñ / q y / k ñ a s p` | `una casa inglesa se haga cargo del deposito para poder reclamar si las quitan Que yo mandare lo demas` | una casa inglesa se haga cargo del depósito para poder reclamar si las quitan Que yo mandaré lo demás | No |
| R12 | p.2r, l.22 | `Z y i s` | `Sosa` | Sosa | No |

### 4.1 Integrated Full Letter (Spanish, Enciphered Passages in **Bold**; Modern Punctuation/Accents Supplied in Brackets)

> Montevideo, Agosto 8 de 1878  
> Sor. Don Juan S. Godoi — Buenos Aires  
> Estimado amigo:
>
> Ayer llegó **Bravo**; fui á verlo; me pidió una nota detallada de la **factura**; yo le dije todo lo que había y salí bien gracias á que me mostró una **lista verdadera de todo** [underlined: *de todo*]. Me ofreció fondos para despachar **el vapor** [raw: *el vapvr*] y **pagar la tripulación** [raw: *tripulacioñ*].
>
> Como era natural creí que tenía conocimiento de todo y vi á **Brown** para que se entendiera con él. Efectivamente hablaron y convinieron resolver todo hoy. Hoy fuimos á verlo y nos dijo que **la casa Folle no quería hacerse** [raw: *hacerce*] **cargo** sin antes recibir **instrucciones formales**, y que él se iva hoy para arreglar todo en esa. Me dijo también que dejara todo á cargo del inglés y que lo acompañara á esa; el inglés que oyó esto dijo: que para qué me iva á ir, que yo tenía que hacer aquí. Y yo también creo que no debo ir sin antes arreglar todos mis asuntos y los de la sociedad.
>
> Como Vd. verá por esto no he podido hacer nada útil por falta de conocimiento de la causa; Vd. que me conoce y sabe de lo que soy capaz debe darme instrucciones para poder obrar con seguridad, pues de otro modo me espongo á hacer algún barro. Hasta ahora nunca he preguntado lo que había, concretándome á hacer lo que Vd. me indicaba. De esto tiene Vd. pruebas; pero en la circunstancia en que me encuentro sería muy conveniente para la causa que se me dijera hasta dónde puedo ir en mis conferencias con la persona ó personas que Vd. autorice para hacerse cargo de lo que tengo en mi poder. De otro modo me volveré á encontrar muy apurado cuando, como ayer, tengo que entenderme con una persona cuyos poderes no sé hasta dónde alcanzan. No pido se me diga nada más que lo que tengo que hacer.
>
> **Brown tiene miedo que Bravo nos haga una mala jugada**, por eso no quiso que se hiciera cargo de todo. No quiere partir con otro la pera que él ha hecho madurar. Él se encargará de hacer lo que **Bravo** no se anima.
>
> Recibí la carta de Nicanor; haré lo que me dice de los vales; en cuanto á él vapor lo mandaré tan pronto como pueda.
>
> **Brown quiere que todo vaya á nombre de él para tener derecho á reclamar** [del: *la*] **si quieren quitarla.**
>
> Aramburu recién acaba de venir á verme; me preguntó (maldita sea la curiosidad) qué había; le dije "todo estaba pronto pero no faltó uno que hablara, por lo que todo se ha perdido"; me dijo entonces que él hacía tiempo sabía que nos impedirían el embarque, que así se lo dijo á el inglés pero que éste no le había hecho caso. Me ha pedido le mande por el vapor un perrito que le había prometido á Benites; ese es un pretesto para saber cuándo sale el encorazado.
>
> Yo quedo aquí para ver de mandar el vapor y comunicarles lo que haya de nuevo.
>
> El inglés dice: lo que hay que hacer es que **una casa inglesa se haga cargo del depósito para poder reclamar si las quitan. Que yo mandaré lo demás.**
>
> Nicanor entiende esto. Escribo así porque no tengo confianza y no quiero tampoco hacer nada que nos pueda entorpecer la marcha de nuestro negocio. Si tiene diarios de la Asunción deseo me mande algunos para distraerme algo. Muchos recuerdos á todos mis amigos. Á Nicanor no le escribo porque leerá esto y no tengo nada que decirle en particular. Sin más saluda á Vd. su amigo que le pide tenga confianza en él,  
> **Raymundo Machain**
>
> [Postscript:] Vi la carta que Vd. escribió á Nicanor. Acuérdese lo que le dije el mismo día que vi á **Sosa** en esa. Adjunto una carta para Nicanor; la recibí ayer muy tarde, por eso no se la mandé. — Vale.

### 4.2 English Translation of the Deciphered Passages in Context
- **R01–R04:** Yesterday **Bravo** arrived; I went to see him; he asked me for a detailed note of the **invoice**; I told him everything there was and came out well thanks to his showing me a **true list of everything**. He offered me funds to dispatch **the steamer** and **pay the crew**.
- **R05–R07:** Naturally I thought he had full knowledge of everything, and I saw **Brown** [i.e., *el inglés*] so that he would come to an understanding with him. Indeed they spoke and agreed to settle everything today. Today we went to see him and he told us that **the firm of Folle** (*la casa Folle*, a prominent Montevideo commercial/financial house) **did not want to take charge** without first receiving **formal instructions**, and that he was leaving today to settle everything over there [Buenos Aires].
- **R08–R09:** **Brown is afraid that Bravo will play a dirty trick on us**, which is why he did not want him to take charge of everything. He does not want to share with another the pear he has ripened. He will take charge of doing what **Bravo** does not dare.
- **R10:** **Brown wants everything to go in his own name so as to have the right to file a claim if they try to seize it** [crossed-out draft: *reclamarla* -> *reclamar si quieren quitarla*, referring to the shipment/arms (*la carga* / *las armas*)].
- **R11:** The Englishman says: what must be done is that **an English house take charge of the depot/consignment so as to be able to claim [them] if they seize them. That I shall send the rest.**
- **R12:** Remember what I told you the same day I saw **Sosa** over there.

---

## 5. Archival Sibling Sweep (UC Riverside MS 003 / Calisphere Collection 8590)

A programmatic metadata sweep of Calisphere Collection `8590` (*Juan Silvano Godoi papers*) located six additional Machain items alongside Cat `#1423` (`n2794480`), plus one Nicanor Godoi item (`n2kh0mwh`, 20 Dec 1885, `curivsc_003_004_100.pdf`, unrelated later date):
- `https://calisphere.org/item/ark:/86086/n20v8c96/` — Machain sibling dated **1878** (highest priority for future browser check to see if the same period-5 key recurs).
- `https://calisphere.org/item/ark:/86086/n20r9nzc/`
- `https://calisphere.org/item/ark:/86086/n27h1j5j/`
- `https://calisphere.org/item/ark:/86086/n2d799xb/`
- `https://calisphere.org/item/ark:/86086/n2sj1kdd/`
- `https://calisphere.org/item/ark:/86086/n2xg9qp7/`

Item-detail pages for those six siblings returned HTTP `202` (AWS WAF challenge) to `urllib.request`; in accordance with access-control hygiene, no bypass was attempted and the exact URLs are recorded above for optional browser inspection.
