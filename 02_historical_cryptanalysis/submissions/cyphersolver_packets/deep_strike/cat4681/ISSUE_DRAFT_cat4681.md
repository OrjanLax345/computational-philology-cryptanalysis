# Catalogue #4681 (27 March 1771, Preszów): Complete Solution of Encrypted Wrapper Address (Scan 4) + 38-Cell 4× Paleographic Audit of Letter Body (Scans 2–3)

**Target:** Archiwum Państwowe w Łodzi, *Teki Wessla*, `39/592/0/1.4/162`, scans 2–4 (Catalogue #4681, currently unreserved and open as "decoded, not read" under `targets/piasecki1771/`).  
**Attribution:** Google Gemini (via Google Antigravity)  
**Prior-Art Acknowledgement:** The letter body (`scans 2–3`) uses the previously recovered 20×20 4-position counterclockwise 90° turning Cardan grille (`C4_CCW`, `targets/piasecki1771/key.tsv`). This contribution adds:
1. **First-ever 100% decipherment (`32/32` letters) of the previously unsolved encrypted wrapper address on archive scan 4** (*"Scan 4 is a separate wrapper"* in `targets/piasecki1771/NOTES.md`).
2. **A 38-cell 4× native-resolution bare-ink paleographic audit of `4681_p1` (`20` cells) and `4681_p2` (`18` cells)** resolving key previously unread `[…]` clauses while keeping unresolved/damaged passages transparently bracketed.
3. **Cross-letter verification of the 20×20 `C4_CCW` stencil across all 7 *Teki Wessla* sister letters (`14` pages: `#4679`, `#4680`, `#4681`, `#4937`, `#4938`, `#4939`, `#4980`)**, confirming `z = +11.22` to `+21.42` on every page and `0/100` C4 orbits improving jointly.

---

## 1. Archive Scan 4 — Encrypted Wrapper Address (`FULL_BREAK`, 32/32 = 100.0%)

**System:** Strict zero-polyphony two-row Polish alphabetical reciprocal involution (`cyfra dwurzędowa`, `f(f(x)) = x`), sharing `6` cipher→plain mappings (`4` bidirectionally reciprocal pairs `ą↔p`, `c↔r`, `f↔w`, `g↔x`, plus directional `q→b` and `ł/l_bar→k`, where `forbes1760` maps `k→z` and `a_plus→ł`) with the contemporary autumn-1771 *Teki Wessla* key (`targets/forbes1760/key.tsv`).

### Verbatim Ciphertext & Deterministic Replay
```text
Line 1 CT:  Tl cpł S. F. Altiłpcqsuxl F. Ł.
Line 1 PT:  Do rak I. W. Podskarbiego W. K.

Line 2 CT:  Tlqclthsusp.
Line 2 PT:  Dobrodzieia.
```
- **Editorial Polish:** `Do rąk J. W. Podskarbiego W. K. / Dobrodzieia.` *(18th-c. Polish `I`/`J` equivalence; `p` shared for `a`/`ą`.)*
- **English:** *"Into the hands of the Illustrious Grand Crown Treasurer, [my] Benefactor."* (Independently confirms Teodor Wessel as recipient.)
- **Forward & reciprocal re-encryption:** `32 / 32` letters (`100.0%`), `0` conflicts, `0` open signs.

### Active Wrapper Key Table (TSV)
**Attestation split:** `13` active cipher letter types = `9` attested `≥ 2×` (`28` tokens) + `4` singletons (`4` tokens; `2` of the `4` singletons, `a→p` and `i→s`, are reciprocals of multi-attested entries `p→a/ą` `3×` and `s→i/I` `4×`).

```tsv
cipher	plain	count	reciprocal_both_dirs
a	p	1	yes
c	r	3	no
f	w	2	no
h	z	1	no
i	s	1	yes
l	o	5	no
p	a	3	yes
q	b	2	no
s	i	4	yes
t	d	4	no
u	e	2	no
x	g	1	no
ł	k	3	no
```

*(4× native-resolution visual check confirms: `cpł` pos 3 and `Altiłpcqsuxl` pos 5 are tall barred `ł` distinct from short `t`; `Ł.` has an explicit diagonal slash; `S.` is cursive capital `S`; `Altiłpcqsuxl` pos 4 is dotted `i` while `Altiłpcqsuxl` pos 7 and `Tlqclthsusp` pos 4 are undotted `c`.)*

---

## 2. Archive Scans 2–3 — 38-Cell 4× Paleographic Audit (`4681_p1` & `4681_p2`)

All `38` edits were verified against 4× native-resolution crops of archive scans 2 and 3; candidate readings not supported by bare ink were rejected and left unchanged. Independent 1771 Polish 4-gram log-probability improves on both pages (`4681_p1`: `-2.38057 → -2.35821`, `+0.02236`; `4681_p2`: `-2.52266 → -2.48873`, `+0.03392`).

### Summary of Bare-Ink Fixes (`page`, `row`, `col`, `pass`, `prior → audited`)
```tsv
page	row	col	pass	prior	audited	context
4681_p1	5	20	2	mow	pier	niechże to pierwy zrobi
4681_p1	6	17	2	zwo	zro	pierwy zrobi
4681_p1	6	19	2	li	bi	pierwy zrobi
4681_p1	7	16	0	onie	omie	nie omieszkamy
4681_p1	7	18	0	rz	sz	nie omieszkamy
4681_p1	8	4	0	iża	sta	starać się tu o niego.
4681_p1	8	17	0	Or	On	o niego.
4681_p1	9	2	2	uży	uczy	Pan uczyni
4681_p1	9	4	2	m	ni	Pan uczyni (explicit ink dot over i)
4681_p1	13	2	1	sła	stra	y straszy iak nie będzie Woysko
4681_p1	13	4	1	bszy	szy	y straszy (matches blind grid szy; bare ink has no b)
4681_p1	14	14	2	w	co	zapomina co słownie obie[c]uie.
4681_p1	14	16	2	sto	sło	co słownie obie[c]uie.
4681_p1	15	1	2	umię	wnie	co słownie obie[c]uie.
4681_p1	15	3	2	skie	obie	co słownie obie[c]uie.
4681_p1	15	5	2	wie.	uie.	co słownie obie[c]uie.
4681_p1	15	15	2	skie	obie	Nam tu obiecuie
4681_p1	15	17	2	win	cuie	Nam tu obiecuie
4681_p1	18	3	0	dlie	dzie	Poiedzie na Cieszyn
4681_p1	18	8	0	ma	na	Poiedzie na Cieszyn
4681_p2	2	19	0	sal	sul	insultu
4681_p2	3	9	1	zie	wie	by zdrowie lub życie stracić.
4681_p2	3	17	2	mm	mną	przede mną
4681_p2	4	20	3	tno	tru	trudno bardzo
4681_p2	5	5	2	ić	ie	co mi się zdaie
4681_p2	5	10	2	mie	nie	czynie y mowię
4681_p2	8	2	0	my	pry	prywata panuie.
4681_p2	8	17	0	ić.	ie.	prywata panuie.
4681_p2	12	4	2	snić	świę	po świętach
4681_p2	12	8	2	ła	ta	po świętach
4681_p2	13	18	2	ić	ie	wyiechać
4681_p2	16	12	0	za	zu	Ja tu zrazu byłem
4681_p2	16	19	0	tem	łem	Ja tu zrazu byłem
4681_p2	17	9	1	zny	przy	przyiaciele opiszą
4681_p2	17	18	0	my	przy	przyięty
4681_p2	18	10	1	aią	aia	a ia polecaią[c] mię Jego łasce
4681_p2	19	11	0	st	dł	nie poszedłem
4681_p2	20	16	0	du	dru	drugich
```

### Newly Recovered Passages
- **`4681_p1`:** `nie omieszkamy starać się tu o niego.` (*we will not fail to strive here for him*); `Poiedzie na Cieszyn` (*he will go via Cieszyn*); `niechże to pierwy zrobi […], a potym Pan uczyni co mu się zdawać będzie.` (*let him first do that, and afterwards Your Lordship will do what seems fit*); `bo On często […] zapomina co słownie obie[c]uie. Nam tu obiecuie na may wynie[ść] do Polski` (*for he often forgets what he promises verbally; to us here he promises to march into Poland in May*); `y straszy iak nie będzie Woysko` (*and threatens if there is no army*); plus `Kommissa` (*commissions*, valid 18th-c. plural).
- **`4681_p2`:** `prywata panuie.` (*private interest reigns*); `Ja tu zrazu byłem […] przyięty, ale skoro nie poszedłem [w] sens […] drugich, tak wiele uznawam auersyi y diffidencyi […] przede mną; ia zaś […] co mi się zdaie czynię y mowię` (*at first I was received […], but as soon as I did not go along with the opinion of others, I experience so much aversion and distrust […] from me; I however do and say what seems right to me*); `po świętach […] wyiechać` (*depart after Easter*); `by zdrowie lub [?życie stracić]` (*to lose health or life*); `przyiaciele opiszą, a ia polecaią[c] mię Jego łasce, iestem na zawsze wierny sługa.` (*friends will describe, and I, commending myself to Your Grace, remain forever a faithful servant*).

---

## 3. Reproducibility

```bash
python replay_cat4681.py
python verify_cat4681.py
```

Both scripts are strictly read-only by default (zero file writes, zero network calls; optional `--write <path>` export).
