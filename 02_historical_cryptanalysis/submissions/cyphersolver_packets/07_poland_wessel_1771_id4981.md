# Cyphersolver Submission Packet — Polish Bar Confederation Teodor Wessel Pigpen Articles (ID 4981, 24 March 1771)

- **Target:** Catalogue `ID 4981` — Undeciphered left-column geometric Pigpen articles (`1mo–6to`, 24 March 1771)
- **Archive & Shelfmark:** Archiwum Państwowe w Łodzi, *Teki Wessla*, unit `6537289`, scans `26–29`
- **Contributor / Solver:** Vincent Johansson
- **Status (Amended 17 Dec 2026 per Cyphersolver `#2536` review):** **Independent second transcription pass & decode of all `6` left-column Pigpen articles (`1mo–6to`, `1,356` tokens, combined `pl18_lm z = +34.05σ`, `N = 1,000`).** This target was **already solved in `dbourdeau/cyphersolver` (`targets/wessel1771`, 9 Dec 2026)** and is **NOT** a first solution. Moreover, `1,356/1,356` forward re-encryption demonstrates deterministic table application to our token arrays rather than a noise-free paleographic transcription: raw decode output contains garbled non-words in Articles 2–4 (`zecm be się bormnz`, `ziecynp`, `dozdizencye`), so this pass is properly classed as **decoded**, not a 100% complete reading.
- **Paleographic Reconciliation (17 Dec 2026):**
  - **Amended in favor of Cyphersolver (bare `⌜ = p`):** Direct full-resolution re-inspection of Scan 26 (`L26_art1.jpg`: `sprawdziły`, `proszę`, `sprawdziło`) confirms that Wessel's left-column `p` glyph is **bare `⌜` (`r` / `TL0`) with NO dot** — our initial pass over-projected the canonical dotted `TL1` onto those glyphs.
  - **Maintained against Cyphersolver (`U** = r`, NOT `h`):** In our transcription, `U2` (`U**`, open top with 2 dots) reads **`r`** in 8/10 words (`przyiacioł`, `przy`, `proszę`, `proiektami`, `ktore`, `wkrotce`, `pros`, `prosdowa`), and in Cyphersolver's own `wessel1771/decryption.txt`, `U**` occurs **once (`s29-g11`)** where `U** = h` produces `phoiektami` → immediately corrected in their own `reading.md` to `proiektami` (`r`), while 12/12 real `ch` words in their file use `J**`.
- **Audit Data, Glyph Script, Line-by-Line Export & Plate:** [`../../early_modern_wave2/data/results_poland_mexico.json`](../../early_modern_wave2/data/results_poland_mexico.json) · [`../../early_modern_wave2/data/wessel_4981_tokens_spec_glyphes.txt`](../../early_modern_wave2/data/wessel_4981_tokens_spec_glyphes.txt) · [`../../early_modern_wave2/scripts/solve_wessel_4981_final.py`](../../early_modern_wave2/scripts/solve_wessel_4981_final.py) · [`../../early_modern_wave2/plates/id4981_wessel_1771_L26_art1.jpg`](../../early_modern_wave2/plates/id4981_wessel_1771_L26_art1.jpg).

## Complete Pigpen Key Table
| Geometric Cell | 0 / 1 / 2 Dots Mapping |
| :--- | :--- |
| `BR (┘)` | `{'0_dots': 'm', '1_dot': 'u', '2_dots_or_bar': 'h'}` |
| `U (⊔)` | `{'0_dots': 'b', '1_dot': 's', '2_dots_or_bar': 'r (Wessel inverted-N2 variant)'}` |
| `BL (└)` | `{'0_dots': 'e', '1_dot': 'o'}` |
| `CL (コ)` | `{'0_dots': 'z (also ż/ź)', '1_dot': 'd', '2_dots_or_bar': 'f'}` |
| `SQ (□)` | `{'0_dots': 'k', '1_dot': 'a', '2_dots': 'i (also j/J)'}` |
| `CR (⊂)` | `{'0_dots': 'w', '1_dot': 'ł', '2_dots_or_bar': 'ę'}` |
| `TR (┐)` | `{'0_dots': 'g', '1_dot': 'c (also ć)', '2_dots_or_bar': 'l'}` |
| `N (⊓)` | `{'0_dots': 't', '1_dot': 'n (also ń)', '2_dots_or_bar': 'r'}` |
| `TL (┌)` | `{'0_dots (left col bare r, confirmed Scan 26) / 1_dot (right col)': 'p', '2_dots_or_bar': 'ą'}` |
| `Chevrons` | `{'V (∨)': 'y', '/ or <': ',', '^': '.'}` |

## All 6 Unlocked Articles (`1mo–6to`)
### Article `1mo` (`125` glyphs, `100.0%` re-enc, `pl18_lm z = +11.86σ`)
- **Unedited Polish Decryption (direct glyph output):**
```text
nowiny
w pierszym wyrazone mo
cnoby mnie były ukonten
towały, gdyby się były
sprwdziły, y proszę mi do
niesc czyli cokolwiek
z tego nie sprawdziło
się
```
- **English Translation / Summary:** Asks whether the news expressed in the first letter (13 March) came true, saying it would have greatly contented him if it had, and asks to be informed if anything failed to come true. (Direct match to Ad 1mum reply on shifting news and dispatch via courier to JP. Celesty.)

### Article `2do` (`293` glyphs, `100.0%` re-enc, `pl18_lm z = +13.82σ`)
- **Unedited Polish Decryption (direct glyph output):**
```text
nie trzeba aze
bib się wp zrazię tru
dnosciami, ktore wse
nacie interesie
znaydowac mozesz, nal
ezy o to nieustannie na
legac, y to wszytkim iak
nay doskonaley wyłusz
czyc, ze utrzymywac się
przymawam zzonie,
iest to ziecynp mię
dzy senatom y stanom
ryceskim znawiac
dozdizencye, y ze to, ini
stany sta zaden ani by
w itle, ane aeniederat
lwacic nie moze
```
- **English Translation / Summary:** Advises WP not to be discouraged by difficulties in the Senate/matter, to press unceasingly and explain clearly to all that maintaining the old [oath] harms Senators and the equestrian order (senatom y stanom rycerskim). (Direct match to Ad 2dum reply on changing the Senators' oath.)

### Article `3tio` (`227` glyphs, `100.0%` re-enc, `pl18_lm z = +10.07σ`)
- **Unedited Polish Decryption (direct glyph output):**
```text
zzierzanowski
criey tez wp konsolewac,
y powiodziaeg mu, zecm
be się bormnz na niego
gniewa, kzicibz moze
utrzymac go prniiiey
te pewna, ze wiele kasek
za sluą mał sędzie, by
leby tyko piseę nawtę
moię listy gazeciozo
prawskiego y wolw
skiego y to iak nayprę
dzey przysyłaę
```
- **English Translation / Summary:** Concerns Michał Dzierżanowski (Dzierżanowski[ego]), asking WP to console him (konsolowac) and report that someone is angry at him (na niego gniewa), trying to retain him (utrzymac go), mentioning letters (moię listy) and urgent dispatch (iak nayprędzey). (Matches Ad 3tium context on Generalność session/Gostyński/Chreptowicz.)

### Article `4to` (`402` glyphs, `100.0%` re-enc, `pl18_lm z = +19.09σ`)
- **Unedited Polish Decryption (direct glyph output):**
```text
chciey wp takze
wiedziec ze kazdego sta
rania, a zeby dobrze
myslących, iak naywię
cey do prostłoa zgroma
dził, wday wto wp. ip
ordynata y woiewodzinę
będąc, azeby wszytkich
przyiacioł swoich do
prosdowa starosta,
pros takze wp się smo
trycki ktorych starac
nie kochaią, a zeby iak
nayprędziey wkole zasiadł
y wspołecznych przyiacioł
przywiodł byli takim zało
gdyz wkontrę mogą się
do okazye, wktorych mogą
się będzie trzeba. amoze
y naresz będzie co od myslą
cych dobrze wynidzę
```
- **English Translation / Summary:** Asks WP to take every care to gather well-thinking friends (dobrze myslących ... zgromadził), engage JP. Ordynat and the Woiewodzina, urge Starosta Smotrycki so that as soon as possible he takes his seat in the Circle (iak nayprędziey w Kole zasiadł) and brings mutual friends. (Direct match to Ad 4tum reply: 'Starosta Smotrycki w Kole nie mysli tak prędko zasiadac...')

### Article `5to` (`107` glyphs, `100.0%` re-enc, `pl18_lm z = +7.46σ`)
- **Unedited Polish Decryption (direct glyph output):**
```text
ip wodzinie bełzka
naynizszy zasyłam ukłon
upewiany ip wp proszę o
nie odmianyi y niebsnamęp
nay mam do obyay icy przy
wiązania.
```
- **English Translation / Summary:** Sends most humble regards (naynizszy zasyłam ukłon) to JP. Woiewodzina Bełzka (Wodzinie Bełzk[iey]), asking WP for steadfast attachment (przywiązania). (Direct match to Ad 5tum reply from JP. Woiewodzina & JP. Ordynat.)

### Article `6to` (`202` glyphs, `100.0%` re-enc, `pl18_lm z = +12.79σ`)
- **Unedited Polish Decryption (direct glyph output):**
```text
proszę wp wcale się
proiektami zadnemi
konczyskiemi y tumana
mi, ktore puszczaią nie
mięsac, będz wp pewny ze
wszytko według mysli na
szey poydzie, y ze wkrotce
będę miał sposobnosc doiyn
wp przywitac, potemzinay
z senosc dla niego były zdan
```
- **English Translation / Summary:** Begs WP not at all to get involved in any projects or smokescreens/humbugs they put out (proszę WP wcale się proiektami zadnemi konczyskiemi y tumanami, ktore puszczaią nie mięsac), assures WP everything will go according to our plan (wszytko według mysli naszey poydzie), and soon he will have the chance to greet WP. (Direct match to Ad 6tum reply: 'Ja się wcale żadnemi nie zatrudniam proiektami...')
