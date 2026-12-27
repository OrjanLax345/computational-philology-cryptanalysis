# Solution: Catalogue #1423 (part b) — Raymundo Machain to Juan Silvano Godoi, 8 August 1878 (`curivsc_003_005_046.pdf`)

**Attribution:** Google Gemini (via Google Antigravity)  
**Target:** Catalogue `#1423` — Part (b): Raymundo Machain (Montevideo) -> Juan Silvano Godoi (Buenos Aires), 8 August 1878, UC Riverside Special Collections, Juan Silvano Godoi papers (MS 003), Calisphere `ark:/86086/n2794480/` (`curivsc_003_005_046.pdf`). *(Part (a), Decoud 1883 and Perousha 1884, is already read via Harris G. Warren's 1980 key sheet in `curivsc_003_004_055.pdf`.)*  
**Status:** **Decoded** (ciphertext-only with respect to key material; clear Spanish framing text on the same pages supplies historical context). All 69 enciphered words read cleanly in Spanish: **321/323 bare-ink tokens exact (99.4%)**, **67/69 words 0-slip exact (97.1%)**, with **2 verified bare-ink clerk slips** preserved verbatim and logged separately below.

---

## Cipher System

**Per-word period-5 Vigenère (polyalphabetic Caesar shift resetting to position 0 at every word boundary)** over a **29-letter 19th-century Spanish alphabet**:

```
Index:  0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28
Symbol: a b c d e f g h i j  k  l ll  m  n  ñ  o  p  q  r rr  s  t  u  v  x  w  y  z
```

- **Key shifts (`0`-indexed mod 29, reset per word):** `[7, 11, 16, 21, 25]` (`a -> h, l, o, s, x`).
- **Encryption:** `C[i] = ALPH[(IDX[P[i]] + SHIFTS[i % 5]) % 29]`
- **Decryption:** `P[i] = ALPH[(IDX[C[i]] - SHIFTS[i % 5]) % 29]`
- **Alphabet features proven internally by the manuscript:**
  - `ll` (index 12) is a single symbol in both plaintext (`f o ll e` -> `ll y z x`) and ciphertext (`f+7=ll`, `o+25=ll`).
  - `ch` is **not** a single symbol (`d e r e c h o` encrypts `c` and `h` separately at positions 4–5 as `y` and `n`).
  - `x` (index 25) precedes `w` (index 26), proven in ciphertext (`q+7=x`, `r+7=w`, `n+11=x`, `e+21=x`, `a+25=x`) and plaintext (`b r o w n` -> `i b d q k`, where `w[26]+21 ≡ 18 = q`).
  - `u` is the only absent ciphertext symbol (28/29 symbols observed) because none of the five `(col, PT)` pairs mapping to `u` (`0:o`, `1:ll`, `2:h`, `3:c`, `4:w`) occurs in the 69 words.

---

## Key Attestation & Null-Control Proof

- **Active `(col_mod_5, PT -> CT)` cells (`key.tsv`):** **70 active entries = 56 attested `>= 2×` + 14 singletons (`1×`)**, zero unattested (`0×`) entries.
- **Crossed-out false-start confirmation (R10, p.2l l.24):** Immediately after `w ñ q d x rr l g` (*reclamar*), Machain struck out `d x .`; at word positions 8–9 (`col 3: +21`, `col 4: +25`), `d x` decodes to `l a` -> **`reclamarla`**.
- **Monte Carlo null control (10,000 random 5-shift keys, seed `20260808`, vs unbiased `es_50k.txt`):**
  - All 69 words: **66/69 (95.7%)** hits vs null `6.52 ± 2.64` (max `24`), **`z = 22.5σ`, `p < 0.0001`**.
  - Unique 51 words: **48/51 (94.1%)** hits vs null `4.02 ± 1.78` (max `15`), **`z = 24.8σ`, `p < 0.0001`**.

---

## Run-by-Run Decipherment (Raw Bare-Ink vs. Editorial)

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

### Paleographic & Clerk-Slip Notes (4.5×–5× Native-Resolution Audit)
- **Cursive `g` vs `q`:** Machain distinguishes looped `g` from straight-stemmed `q` consistently across both pages (e.g., *verdadera* `c ñ g v x k ñ g s`, *formales* `ll y g f x q ñ i`, *reclamar* `w ñ q d x rr l g`).
- **Cleartext `- y -` (R04, p.1 l.6):** Hyphenated Spanish *y* ("and") separates *el vapor* from *pagar la tripulación*.
- **19th-century orthography:** `hacerce` (*hacerse*, R06, Río de la Plata seseo, alongside clear-text `iva`, `pretesto`, `espongo`, `capas`).
- **2 Verified Bare-Ink Clerk Slips (preserved unedited in raw output):**
  1. `R04a` (p.1 l.6): `c l e o ñ` -> raw `vapvr` for *vapor* (pos 3 bare ink `o` for expected `i`; plaintext `o` left unshifted).
  2. `R04b` (p.1 l.6–7): `a b v j r q l q a ll t` -> raw `tripulacioñ` for *tripulación* (pos 10 bare ink `t` for expected `s`; `+1` shift slip on the 11th letter).

---

## Historical Summary

Writing from Montevideo on 8 August 1878 during preparations for the Paraguayan exile *Galileo* steamer expedition against Cándido Bareiro, Raymundo Machain reports to Juan Silvano Godoi (and his brother Nicanor, who held the key: *"Nicanor entiende esto"*) that **Bravo** arrived with a true itemized list of the invoice and offered funds to dispatch the steamer and pay the crew, but **la casa Folle** (a Montevideo commercial house) refused to take charge without formal instructions. Machain warns that **Brown** (*el inglés*) fears Bravo will pull a dirty trick (*una mala jugada*), insists everything go in Brown's own name so he has standing to file a claim if authorities seize the cargo (*reclamar si quieren quitarla*), and advises placing the depot under **an English commercial house** (*una casa inglesa*) for diplomatic/legal protection. In the postscript, Machain reminds Godoi of his earlier warning the day he saw **Sosa** in Buenos Aires.

---

## Machine-Readable Key Table, Verbatim Ciphertext & Raw Unedited Decode

<details>
<summary><strong>1. Machine-Readable Key Table (<code>key.tsv</code> — 70 active cells = 56 &gt;= 2x + 14 singletons, 0 unused, SHA-256 <code>b10feaa1...</code>, byte-identical)</strong></summary>

```tsv
col_mod_5	shift	key_letter	plaintext	ciphertext	count	attestation	sample_words
0	7	h	a	h	4	attested_ge2	queria,jugada,a
0	7	h	b	i	6	attested_ge2	bravo,brown
0	7	h	c	j	5	attested_ge2	casa,hacerce,cargo
0	7	h	d	k	7	attested_ge2	verdadera,de,derecho,del
0	7	h	e	l	5	attested_ge2	el,quiere,nombre,quieren
0	7	h	f	ll	3	attested_ge2	factura,folle,formales
0	7	h	h	n	4	attested_ge2	hacerce,haga,derecho
0	7	h	i	ñ	3	attested_ge2	instrucciones,inglesa,deposito
0	7	h	j	o	1	singleton_1x	jugada
0	7	h	l	q	7	attested_ge2	lista,la,tripulacion,formales
0	7	h	m	rr	5	attested_ge2	miedo,mala,reclamar,mandare
0	7	h	n	s	5	attested_ge2	no,instrucciones,nos,nombre
0	7	h	p	v	4	attested_ge2	pagar,para,poder
0	7	h	q	x	8	attested_ge2	queria,que,quiere,quieren
0	7	h	r	w	5	attested_ge2	factura,reclamar,quitarla,mandare
0	7	h	s	z	5	attested_ge2	si,inglesa,se,Sosa
0	7	h	t	a	5	attested_ge2	todo,tripulacion,tiene,tener
0	7	h	u	b	3	attested_ge2	instrucciones,una
0	7	h	v	c	3	attested_ge2	verdadera,vapor,vaya
0	7	h	y	f	1	singleton_1x	yo
1	11	l	a	l	23	attested_ge2	factura,vapor,pagar,la
1	11	l	c	m	1	singleton_1x	instrucciones
1	11	l	e	ñ	16	attested_ge2	verdadera,de,hacerce,instrucciones
1	11	l	i	r	5	attested_ge2	lista,tiene,miedo,si
1	11	l	l	t	3	attested_ge2	el,quitarla
1	11	l	n	x	5	attested_ge2	instrucciones,una,quieren,inglesa
1	11	l	o	y	12	attested_ge2	todo,folle,no,formales
1	11	l	r	b	7	attested_ge2	bravo,tripulacion,brown
1	11	l	t	e	1	singleton_1x	deposito
1	11	l	u	f	9	attested_ge2	queria,que,jugada,quiere
2	16	o	a	o	6	attested_ge2	bravo,una,quitarla
2	16	o	c	q	6	attested_ge2	factura,tripulacion,hacerce,instrucciones
2	16	o	d	r	3	attested_ge2	todo,poder
2	16	o	e	rr	6	attested_ge2	queria,tiene,miedo,que
2	16	o	g	t	5	attested_ge2	pagar,haga,jugada,inglesa
2	16	o	i	v	5	attested_ge2	tripulacion,quiere,quieren,quitarla
2	16	o	l	y	2	attested_ge2	mala,del
2	16	o	ll	z	1	singleton_1x	folle
2	16	o	m	a	2	attested_ge2	nombre,demas
2	16	o	n	b	2	attested_ge2	tener,mandare
2	16	o	o	d	4	attested_ge2	brown,deposito
2	16	o	p	e	2	attested_ge2	vapor,deposito
2	16	o	r	g	10	attested_ge2	verdadera,cargo,formales,para
2	16	o	s	i	9	attested_ge2	lista,casa,instrucciones,formales
2	16	o	y	n	1	singleton_1x	vaya
3	21	s	a	s	13	attested_ge2	verdadera,pagar,casa,haga
3	21	s	b	t	1	singleton_1x	nombre
3	21	s	d	v	3	attested_ge2	verdadera,miedo,mandare
3	21	s	e	x	7	attested_ge2	folle,hacerce,quiere,tener
3	21	s	g	y	2	attested_ge2	cargo
3	21	s	i	a	2	attested_ge2	tripulacion,instrucciones
3	21	s	l	d	3	attested_ge2	reclamar,inglesa
3	21	s	m	f	1	singleton_1x	formales
3	21	s	n	g	1	singleton_1x	tiene
3	21	s	o	i	3	attested_ge2	todo,deposito
3	21	s	p	j	1	singleton_1x	tripulacion
3	21	s	r	l	1	singleton_1x	queria
3	21	s	t	n	5	attested_ge2	factura,lista,instrucciones,quitarla
3	21	s	v	o	3	attested_ge2	bravo
3	21	s	w	q	3	attested_ge2	brown
4	25	x	a	x	8	attested_ge2	lista,verdadera,formales,reclamar
4	25	x	c	y	1	singleton_1x	derecho
4	25	x	d	z	1	singleton_1x	jugada
4	25	x	e	a	2	attested_ge2	tiene,inglesa
4	25	x	i	e	1	singleton_1x	queria
4	25	x	n	k	3	attested_ge2	brown
4	25	x	o	ll	8	attested_ge2	bravo,tripulacion,cargo,instrucciones
4	25	x	r	ñ	9	attested_ge2	vapor,pagar,hacerce,instrucciones
4	25	x	s	p	2	attested_ge2	deposito,demas
4	25	x	u	r	2	attested_ge2	factura,tripulacion
```

</details>

<details>
<summary><strong>2. Verbatim Bare-Ink Ciphertext &amp; Raw Unedited Decode (All 14 Segments, 69 Words, 323 Tokens)</strong></summary>

### Verbatim Bare-Ink Ciphertext (words separated by ` / `, tokens within a word space-separated)

```text
R01  (p.1, l.1)     : i b o o ll
R02  (p.1, l.2-3)   : ll l q n r w l
R03  (p.1, l.4-5)   : q r i n x / c ñ g v x k ñ g s / k ñ / a y r i
R04a (p.1, l.6)     : l t / c l e o ñ
R04b (p.1, l.6-7)   : v l t s ñ / q l / a b v j r q l q a ll t
R05  (p.1, l.9)     : i b d q k
R06  (p.1, l.12-13) : q l / j l i s / ll y z x / s y / x f rr l e h / n l q x ñ j ñ / j l g y ll
R07a (p.1, l.14)    : ñ x i n ñ b m q a ll s ñ i
R07b (p.1, l.14-15) : ll y g f x q ñ i
R08  (p.2l, l.12-14): i b d q k / a r rr g a / rr r rr v ll / x f rr / i b o o ll / s y i / n l t s / b x o / rr l y s / o f t s z h
R09  (p.2l, l.17)   : i b o o ll
R10  (p.2l, l.21-25): i b d q k / x f v x ñ l / x f rr / a y r i / c l n s / h / s y a t ñ l / k ñ / l t / v l g s / a ñ b x ñ / k ñ g x y n y / h / w ñ q d x rr l g / z r / x f v x ñ l x / x f v n x w t o
R11  (p.2r, l.6-10) : b x o / j l i s / ñ x t d a z l / z ñ / n l t s / j l g y ll / k ñ y / k ñ e i p ñ e d / v l g s / v y r x ñ / w ñ q d x rr l g / z r / q l i / x f v n x s / X f rr / f y / rr l b v x w ñ / q y / k ñ a s p
R12  (p.2r, l.22)   : Z y i s
```

### Raw Unedited Mechanical Decode (bare ink, zero slip normalization)

```text
R01  : bravo
R02  : factura
R03  : lista verdadera de todo
R04a : el vapvr
R04b : pagar la tripulacioñ
R05  : brown
R06  : la casa folle no queria hacerce cargo
R07a : instrucciones
R07b : formales
R08  : brown tiene miedo que bravo nos haga una mala jugada
R09  : bravo
R10  : brown quiere que todo vaya a nombre de el para tener derecho a reclamar si quieren quitarla
R11  : una casa inglesa se haga cargo del deposito para poder reclamar si las quitan Que yo mandare lo demas
R12  : Sosa
```

*(Crossed-out draft in R10, p.2l l.24: `w ñ q d x rr l g [del: d x .]` -> `reclamarla`.)*

</details>

---

## Reproduction

Attached files: `cat1423_verified.json`, `key.tsv`, `verify_cat1423.py`, `REPORT_cat1423.md`, `LICENSE`.

```bash
python -B verify_cat1423.py
```
