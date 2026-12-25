# Catalogue #12191 — Full Decipherment of R. Carrillo to Gen. José Ceballos (29 September 1876)

- **Catalogue entry:** `#12191` — *R. Carrillo, Mexico City, to General José Ceballos, Guadalajara, telegram with cipher words, 29 September 1876*
- **Archival source:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/10831, PDF pp. 634–635 (folios 564 / 541)
- **Verified PDF SHA-256:** `86deea7c0bc499b571a6b03e334dd2c30cd082cc6711a686bf32b2d3d080666d` (`SEDENA_AH_XI_481_4_10831.pdf`, 1,178 pages, 532,789,756 bytes)
- **Result:** **Full decipherment (37/37 cipher tokens = 100.0%, zero contradictions)**
- **Attribution:** Google Gemini (via Google Antigravity)
- **License:** MIT License (scoped to the original decipherment, key table, scripts, and text contributed here)

---

## Plaintext Reading

All four cipher segments in Deputy Remigio Carrillo's 29 September 1876 telegram from Mexico City to General José Ceballos decode cleanly into grammatical Spanish naming the exact actors attested elsewhere in the same dossier (`Romano`, `Nava`, `Morelos`, `Pérez`, `Romero Rubio`):

| Passage | Location | Raw Ink | Tokens (37) | Decoded | Spaced Spanish |
|---|---|---|---|---|---|
| seg 0 | p. 634, ll. 11–13 | `c1Bj1bhpñoAjñzñon3rtpvvon3ld2` | `c 1B j 1b h p ñ o A j ñ z ñ o n3 r t p vv o n3 l d2` (23) | `matarlosatodosinclusive` | **`matarlos a todos inclusive`** |
| seg 1 | p. 634, l. 13 | `R1blb` | `R 1b l b` (4) | `nava` | **`Nava`** |
| seg 2 | p. 634, l. 13 | `ip1br` | `i p 1b r` (4) | `plan` | **`plan`** |
| seg 3 | p. 635, ll. 1–2 | `hñc1brñ` | `h ñ c 1b r ñ` (6) | `romano` | **`Romano`** |

### In-Context Spanish Text (Clear + Deciphered)

> *"Perez ha comunicado sumision de todas gavillas de Tepic. = Asi asegura mas confianza del Gob.º. Amigos preferidos aconsejan á Escobedo política opuesta á indicaciones de Ud. = Propuso Morelos se autorice ampliamente á Perez y se nombre Romano Jefe de fuerza federal, tambien propuso se reuna capciosamente á todos Jefes de 24 y **`matarlos a todos inclusive`**. = **`Nava`**. Cupo [prob. Cuyo] **`plan`** a realizar 26. = Morelos compromete se buen exito dice que **`Romano`** ejecutará idea Romero Rubio. = Escribele á Ud hoy dandole estensas esplicaciones."*

### English Translation

> *"Perez has reported the submission of all armed bands of Tepic. = Thus he secures greater confidence from the Government. Favored friends advise Escobedo on a policy contrary to your recommendations. = Morelos proposed that Perez be given broad authority and that Romano be appointed commander of the federal force; he also proposed deceitfully assembling all commanders of the 24th [or code 24] and **killing them all, including** = **Nava**, whose [ink: Cupo] **plan** is to be carried out on the 26th [or by the 26th]. = Morelos vouches for its success [and] says that **Romano** will execute Romero Rubio's idea. = He is writing to you today giving extensive explanations."*

---

## Cipher System & Key Table (`cat12191_key.tsv`)

The cipher is a Spanish monoalphabetic substitution combining single lowercase letters (including `ñ = o` and connected double-v `vv = u`) with **three sequential 2-sign vowel tokens**: **`1b = a` (1)**, **`d2 = e` (2)**, and **`n3 = i` (3)**.

**Attestation split:** `17` active entries = **`10` attested ≥2×** + **`7` singletons (`1×`)** — zero unused rows, zero collisions, covering 15 distinct plaintext letters (all 5 vowels + 10 consonants):

```tsv
cipher	plain	count	tier	evidence
1b	a	5	core	c[1B]j[1b]hpño=matarlos; R[1b]lb=Nava; ip[1b]r=plan; hñc[1b]rñ=Romano (includes capital variant 1B in seg0)
ñ	o	5	core	hp[ñ]o=matarlos; Aj[ñ]z[ñ]o=todos; h[ñ]c1br[ñ]=Romano
r	n	4	core	n3[r]tpvvon3ld2=inclusive; [R]1blb=Nava; ip1b[r]=plan; hñc1b[r]ñ=Romano (includes capital initial R=N in seg1)
p	l	3	core	h[p]ño=matarlos; n3rt[p]vvon3ld2=inclusive; i[p]1br=plan
o	s	3	core	hpñ[o]=matarlos; Ajñzñ[o]=todos; n3rtpvv[o]n3ld2=inclusive
c	m	2	core	[c]1Bj1bhpño=matarlos; hñ[c]1brñ=Romano
h	r	2	core	[h]pño=matarlos; [h]ñc1brñ=Romano
j	t	2	core	c1B[j]1bhpño=matarlos; A[j]ñzño=todos
l	v	2	core	n3rtpvvon3[l]d2=inclusive; R1b[l]b=Nava (cross-locked between inclusive and pencil/dossier-attested Nava)
n3	i	2	core	[n3]rtpvvo[n3]ld2=inclusive (2-sign vowel #3 in sequential a=1b, e=d2, i=n3 order)
A	a	1	singleton	[A]jñzño=a todos (capitalized clear Spanish preposition 'a' or capital homophone)
b	a	1	singleton	R1bl[b]=Nava (raw ink final 'b': clerk omission of '1' in l[1]b after tall 'l', or shorthand for 1b=a)
d2	e	1	singleton	n3rtpvvon3l[d2]=inclusive (2-sign vowel #2 in sequential a=1b, e=d2, i=n3 order)
i	p	1	singleton	[i]p1br=plan (anchored by faint pencil note 'plan á realizar' at foot of p. 634)
t	c	1	singleton	n3r[t]pvvon3ld2=inclusive (crossed lowercase 't' verified against clear 'tambien' on p. 634)
vv	u	1	singleton	n3rtp[vv]on3ld2=inclusive (single connected double-v / cursive 'w' glyph, distinct from spaced signs)
z	d	1	singleton	Ajñ[z]ño=todos
```

---

## Independent Anchors, Paleography & Honest Disclosures

1. **Context & pencil disclosure:** This break is ciphertext-only with respect to external key sheets (no key sheet exists in the volume), but makes explicit use of the clear-text Spanish framing on pp. 634–635 (which names `Romano`, `Morelos`, `Perez`, and `Romero Rubio`) and contrast enhancement of the faint pencil annotation at the foot of PDF p. 634, which reveals **`nava  [illegible/cuyo?]  plan á realizar ...`**.
2. **Same-volume archival corroboration (`exp. XI/481.4/10831`):**
   - **PDF p. 878 (23 Sep 1876):** Ceballos's draft (originally headed to `C. Diputado Remigio Carrillo`, altered to `Ministro de Guerra`) names **`Cor.l Nava`** and warns that **`Sr. Perez`** is deceiving the government or being deceived by Lerma.
   - **PDF p. 639 (20 Oct 1876):** Ceballos writes to the Minister of War discussing **`Coronel Romano`**, **`Cor. Nava`**, and **`Pérez`** together in Tepic.
   - **PDF p. 890 (16 Sep 1876):** Remigio Carrillo reports to Ceballos that **`Morelos`** arrived in Mexico City.
   - **PDF p. 691 (16 Oct 1876):** Ceballos addresses **`C. Diputado Remigio Carrillo`** and refers to **`25 Batallon`** (alongside **`21.º y 23.º`** on **PDF p. 630**, 6 Oct 1876, illustrating numbered federal battalions in the Jalisco/Tepic theater; clear numbers `24` and `26` in Cat #12191 may be either unit numbers or numeric code references as on **PDF p. 689**).
3. **Paleographic corrections & raw-ink slips:**
   - **Crossed `t` vs. `1` (p. 634, l. 12):** High-resolution inspection shows that the sign between `r` and `p` in `n 3 r t p vv o n` is a crossed lowercase `t` (identical to `t` in clear `tambien` on l. 9), correcting the catalogue reading `1`. The small dot above `r` is a stray ink speck beneath the line above, not an `i`.
   - **Connected `vv` (`w`) = `u` (p. 634, l. 12):** Written as a single connected double-v glyph without spacing (unlike every other cipher sign on the page).
   - **Raw ink `R 1 b l b` (p. 634, l. 13):** Preserved verbatim without inserting a missing `1`. Ornate capital `R` matches clear `Romano` (`r = n` → `N`), `1b = a`, `l = v` (independently locked by `inclusive`), and final bare `b` reflects either a clerk haplography omission of `1` after tall looped `l` (`l[1]b` → `lb`) or a shorthand variant of `1b = a`.
   - **Clear-text `Cupo` (p. 634, l. 13):** Literally written `Cupo` in ink, an apparent 1-letter telegraphist slip for `Cuyo` (*"Cuyo plan a realizar 26"*).
4. **Cross-check on sibling targets:** Applying this 17-entry key (forward and inverse) to Cat #12192 (Devaux, `XI/481.4/11636` p. 331) and Cat #12190 (Vargas, `XI/481.4/11356` p. 41) is negative; other cipher telegrams in `XI/481.4/10831` (pp. 248, 665, 667, 670–671, 677, 682–683, 689, 718, 744–745) likewise use distinct keys.

---

## Verification

Attached `replay_cat12191.py` and `verify_cat12191.py` reproduce all 37 token decodings, key-count parity, and raw-string reconstruction with zero external dependencies (`python -B verify_cat12191.py`).
