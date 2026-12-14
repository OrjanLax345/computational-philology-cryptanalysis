# Eggja Stone (N KJ101, Sogndal, Norway, c. 650-700 CE)
# Systematic epigraphic, phonological, and metrical audit

# 1. PHONOLOGICAL BRIDGE: Proto-Norse (c. 500) -> Eggja (c. 675) -> Classical Old Norse (c. 1200)
PHONO = [
    ("staina (acc.sg)",      "stAin",      "stein",      "Syncope DONE (-a lost!), Elder Futhark STILL used"),
    ("fiskaR (nom.sg)",      "fiskR",      "fiskr",      "Syncope DONE (-a- lost!), palatal -R kept"),
    ("fuglaR (nom.sg)",      "fokl / foki","fugl / foki","Syncope DONE + a-umlaut (u->o)"),
    ("kwam (3sg.pret)",      "kãm",        "kom",        "w lost before back vowel, nasal ã kept (ansuz!)"),
    ("manniR (nom.pl)",      "mãnR",       "menn",       "Syncope DONE, i-umlaut active, -R still unassimilated"),
    ("nakwidan (acc.sg)",    "nAkdãn",     "nǫkðan",     "Medial -i- syncopated!"),
    ("solu (dat.sg)",        "solu",       "sólu",       "Preserved archaic -u dative"),
    ("naseu (dat.sg)",       "nAseu",      "násjó",      "Pre-breaking/archaic dative of *saiwa- (sea)"),
    ("saksai (dat.sg)",      "sAkse",      "saxi",       "Monophthongized dative -ai -> -e"),
    ("land (acc.sg)",        "lãt",        "land",       "Nasal ã + devoicing/omission of n before t!"),
    ("hwas (nom.sg)",        "huwAR",      "hverr",      "Epenthetic u (huwAR) + rhotacism (-R)"),
    ("swimmande (pres.ptc)", "suwimãde",   "svimandi",   "Epenthetic u (suwimãde) + nasal ã (n omitted before d)"),
]

print("=== 1. EGGJA AS THE BIRTH CERTIFICATE OF OLD NORSE (c. 650-700 CE) ===")
print(f"{'Proto-Norse (~500)':22} | {'Eggja (~675)':13} | {'Old Norse (~1200)':17} | Linguistic Change")
print("-" * 98)
for pn, eg, on, note in PHONO:
    print(f"{pn:22} | {eg:13} | {on:17} | {note}")

# 2. METRICAL & ALLITERATIVE AUDIT OF THE TWO CORE POETIC BLOCKS
print("\n=== 2. ALLITERATION & PARALLELISM AUDIT ===")
stanzas = [
    ("A1 (Shipwreck / Blood-cast)", [
        ("Hin warp násēu willʀ,", "w – w (warp / willʀ)"),
        ("māðe þaim kaipa ī bormōða hūni.", "m – m (māðe / -mōða) or k-internal"),
    ]),
    ("A2-A3 (Question + Storm/Fish Answer — Fridell/Bjorvand)", [
        ("Hwæʀ ob kam hær... ā ląnd gotna?", "h – h (hwæʀ / hær-)"),
        ("Fiskʀ ōʀ firna wīm swimande,", "f – f (fiskʀ / firna) + w – w (wīm / swimande)"),
        ("foki af afli il galande.", "f – f (foki / afli) + vowel assonance (af / afli / il)"),
    ]),
    ("C1-C2 (Grave Taboo / Curse — Visual granite check!)", [
        ("Ni's sōlu sōtt, ok ni sakse, stain skorinn;", "s – s – s – s – st – sk (6x s-alliteration!)"),
        ("ni [...] mænʀ nakðan [?],", "n – n (ni / nakðan)"),
        ("ni wiltiʀ mænʀ lægi!", "m – m across C2a/C2b + ni... ni... ni anaphora!"),
    ]),
]
for title, lines in stanzas:
    print(f"\n[{title}]")
    for txt, allit in lines:
        print(f"  {txt:46} | {allit}")

# 3. EPIGRAPHIC REALITY CHECK ON THE 5 BIGGEST CRUXES
print("\n=== 3. GRANITE REALITY CHECK (WHAT IS ACTUALLY VISIBLE VS RECONSTRUCTED) ===")
cruxes = [
    ("Line A start", "hin (confirmed by Line D false-start 'hin'!)", "Kills Grønvik's 'min' ('my kin')"),
    ("A runes 13-16", "wilʀ (l-hook visible, Liestøl 1970)", "Kills Olsen's 'mãʀ' ('man')"),
    ("A end", "g[A]lãnde (giant X 'g' clearly carved!)", "Challenges Grønvik's 'lande'"),
    ("Line B", "A [heavily flaked] ... i s [damaged] u r k i", "Olsen's 'alu misurki' is >50% guesswork!"),
    ("Line C end", "n i w i l t i ʀ m ã n ʀ l A g i [BLANK ROCK!]", "Kills Grønvik's invented 'lægi[s]'!"),
]
for loc, vis, impact in cruxes:
    print(f"  {loc:15} | Visible: {vis:46} | Impact: {impact}")
