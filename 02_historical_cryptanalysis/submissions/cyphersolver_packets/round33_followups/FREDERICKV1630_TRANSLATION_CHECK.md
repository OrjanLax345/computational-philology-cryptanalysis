# Audit of `targets/frederickv1630/translation.md` (Issue #3944 Follow-Up)

**Reviewed commit:** `upstream/main` (`8c3eb5033e`) — `targets/frederickv1630/{reading.md,translation.md,NOTES.md}`  
**Reference:** `REPORT_cat858.md` (French transcription of Heidelberg UB, `Urk. Lehmann 593`, 18/28 October 1630)  
**Verdict:** **ONE GENUINE TRANSLATION ERROR FOUND** (plus one stray trailing backtick typo in `reading.md`). All other clauses in `translation.md` are faithful and accurate.

---

## 1. Genuine Translation Error (`targets/frederickv1630/translation.md`)

- **French (`reading.md`):**
  > `J'ay receu par les mains du Sr ⟦[?van] [?der] Veecken⟧ les lettres que m'a escrites le Sr ⟦Alexander d'Ales Capucin⟧ lequel partant vous salueréz de ma part, et luy diréz que...`
- **Current English (`translation.md`):**
  > `I have received by the hands of the Sieur ⟦[?van] [?der] Veecken⟧ the letters written to me by the Sieur ⟦Alexander d'Ales, Capuchin⟧. When he leaves you will greet him for me, and tell him that...`
- **Why this is a genuine error (lexical, syntactic, and historical):**
  1. **Lexical:** In 17th-century French (and surviving literary/legal French), **`partant`** (from *par tant*, Latin *igitur / propterea*) is an adverb meaning **"therefore / accordingly / consequently"**, not the present participle of *partir* ("leaving / when he leaves").
  2. **Syntactic:** **`lequel`** is the direct object of **`vous salueréz`** (there is no resumptive object pronoun *le* before *salueréz*). Thus `lequel partant vous salueréz de ma part` parses strictly as *"whom, therefore/accordingly, you will greet on my behalf"*, never as a participial clause *"when he leaves"*.
  3. **Historical:** Father Alessandro d'Ales was at Regensburg (`Ratisbona, 9 Octobr. 1630`, `BSB Clm 10398 f. 312r`) alongside Rusdorf; Frederick V is telling Rusdorf to greet d'Ales *accordingly* in response to his letters, not upon a departure.
- **Suggested correction:**
  > `Accordingly, you will greet him on my behalf, and tell him that...` (or: `Whom you will accordingly greet for me, and tell him that...`)

---

## 2. Minor Formatting Typo (`targets/frederickv1630/reading.md`)

- At the end of the body paragraph in `reading.md`, there is a stray trailing backtick after the date:
  `` donné à la Haije, le 28/18 d'octobre 1630.` `` -> `donné à la Haije, le 28/18 d'octobre 1630.`

---

## 3. Clause-by-Clause Check of Remaining Text (Clean — No Changes Needed)

- `en suite de ses offres` -> *"following his offers"* — accurate.
- `ames innocentes qui brament apres icelle` -> *"innocent souls who cry out for it"* — accurate 17th-century *bramer après*.
- `il s'obligera avec moy touts ceux` -> *"he will put in his debt, with me, all those"* — accurate.
- `tant plus le Ciel est eslevé ... tant plus se doit preferer` -> *"as far as heaven is raised ... so far must ... be preferred"* — accurate.
- `mes Enfans soyent nourris en aucune autre Religion` -> *"my children to be brought up in any religion"* — accurate 17th-century *nourrir* ("bring up / educate").
- `sa Mté. Impl.e asseura iterativement tous les Estats` -> *"His Imperial Majesty has repeatedly assured all the Estates"* — accurate.
- `en ces mesmes termes` -> *"on these terms"* — accurate.
- `petit pourtraict` -> *"small portrait"* — accurate (corresponds to *"la presente figurina"* in d'Ales's incoming letter).
- `en vostre particulier` -> *"for yourself"* — accurate.
- `18/28 October 1630` — accurate Old/New Style rendering of `28/18 d'octobre 1630`.
