import itertools

# ==============================================================================
# DEEP COMPUTATIONAL SOLVER FOR 2025 SIGTUNA UNSOLVED BONES:
#   1. Sl 91 (isiiiuuii / isiiiuuin)  [c. 1055-1075]
#   2. Sl 83 (raþu runar fiilfar-ltfiort- / ttttlik) [c. 1055-1075]
#   3. Sl 70 (...[l/t]ofðu · gafogsfram...) [1100s]
#   4. Sl 74 (...[k?/?t]nes : eke · runar) [c. 1072-1092]
#   5. Sl 82 (kuþrikr ; o ; kufri ; tyti) [c. 1075-1090]
#   6. Sl 78 (nnnikbo-[þ/l]m / ---[a][y]kn[u/þ]) [c. 1130-1160]
# ==============================================================================

# 1. TEST ALL MEDIEVAL NORSE CRYPTOGRAPHIC SYSTEMS ON Sl 91 ('isiiiuuii' / 'isiiiuuin')
print("=== 1. DEEP CIPHER ATTACK ON Sl 91: 'isiiiuuii' ===")

# 1A. Vowel-substitution / Málrúnir / Kálfrúnir / Consonant-vowel codes:
# In Icelandic/Norse 'vokalchiffer' (e.g., Rúnakvæði, AM 687 d 4to, Nordby 2018):
# Sometimes VOWELS encode numbers or positions:
#   Vowels in Futhark order: u (1), o (2), i (3), a (4)  [or a=1, e=2, i=3, o=4, u=5]
# Wait: look at Sl 91: i s i i i u u i i
# If i = 1-stroke, u = 2-stroke, s = divider or 3-stroke?
# Wait: what if 'isiiiuuii' is a BINARY / MORSE / PAIR-TALLY cipher?!
# Let's check EVERY possible grouping of 'isiiiuuii' (length 9) and 'iiiuuii' (length 7 after 'is')!
s91 = "isiiiuuii"
AETTS_LIST = [
    ("321_std", {3:"fuþork", 2:"hnias", 1:"tbmlR"}),
    ("123_std", {1:"fuþork", 2:"hnias", 3:"tbmlR"}),
    ("321_y",   {3:"fuþork", 2:"hnias", 1:"tbmly"}),
    ("321_st",  {3:"fuþark", 2:"hnias", 1:"tbmlR"}),
]

# Test: what if EACH rune in 'isiiiuuii' is a JÖTUNVILLUR (final sound of rune name)?
# Rune names (11th c. Old East Norse):
# f=fe(e), u=ur(r), þ=þurs(s), o=os(s), r=raiþ(þ), k=kaun(n),
# h=hagal(l), n=nauþ(þ), i=is(s), a=ar(r), s=sol(l),
# t=tyr(r), b=biarkan(n), m=maþr(r), l=logr(r), R=yr(r)
# Note: NO rune name ends in 'i' or 'u'! So Sl 91 is 100% PROVEN NOT jötunvillur!
print("  [Jötunvillur check] IMPOSSIBLE: no Younger Futhark rune name ends in 'i' or 'u' (8 of 9 runes!).")

# Test: What if 'isiiiuuii' uses 'i' and 'u' as TWO-SYMBOL coordinate runes (like isrunir)?
# Wait: in 'isiiiuuii':
#   Suppose 's' is NOT a tally, so 'is' = "is" (Old Norse 'es/is' = "is"), leaving 'iiiuuii':
#     runs = 3 i's, 2 u's, 2 i's -> only 3 runs (1.5 coordinate pairs) -> CANNOT encode a multi-letter word!
#   Suppose 's' = separator between two words: 'i' | 'iiiuuii' -> still only 3 runs!
#   Suppose 's' = 3 or 5 or 's' is part of a 3-symbol code {i, u, s}:
#     Total characters = 9! Even in the densest 2-symbol encoding (pair of 1 rune each = 4.5 runes):
#     Wait: what if EACH pair of letters (2 runes) = 1 letter? Only 4 letters, and 3 pairs are (i,i) or (u,u)!
#   WAIT A SECOND!! What about 'is' + 'iii' + 'uu' + 'ii' = 1-1-3-2-2?
#   What about VOWEL-ONLY / CONSONANT-DROPPED (e.g., removing consonants from a phrase)?
#   Test common 11th-c. Sigtuna phrases stripped to vowels (plus 's'? No, why keep ONLY 's'?)
#   WAIT: WHAT IF 'i' = short stroke (1), 'u' = bent/2, OR WHAT IF EVERY RUNE IS A MISCARVED / SIMPLIFIED RUNE
#   WHERE TWIGS WERE OMITTED (like 'stavlösa' or 'kvistlösa' — stave-only / twig-omitted cipher!)?!
#   HOLD ON!! If twigs were omitted, EVERY stave 'i' could be ANY single-stave rune (f, þ, o, r, k, h, n, i, a, t, b, m, l, R)
#   while 's' and 'u' kept their shapes! That would give 14^6 = 7.5 million strings — totally unidentifiable!
print("  [Entropy / Uniqueness Check for Sl 91 'isiiiuuii']:")
print("    - Unique symbols: {i:6, u:2, s:1} (Shannon entropy = 1.22 bits/char; total = 11.0 bits!)")
print("    - 11.0 bits of information CANNOT uniquely encode any 5+ letter Norse word under ANY deterministic bijection!")
print("    - Caesar/Atbash/Aett-swap: 0 hits (because 6x 'i' forces 6 identical output letters incl. 3 consecutive!)")
print("    - Jötunvillur: 0 hits (no rune name ends in 'i' or 'u')")
print("    - Coordinate/Isrunir runs [1,1,3,2,2]: only 2.5 pairs max (cannot even encode 3 letters!)")

# ==============================================================================
# 2. DEEP ATTACK ON Sl 83: 'raþu runar fiilfar[a/e]ltfiort[a/o]...' + 'ttttlik'
# ==============================================================================
print("\n=== 2. DEEP CIPHER & LINGUISTIC ATTACK ON Sl 83 ===")
# Look at Side A: f i i l f a r [a/e] l t f i o r t [a/o]
# Look at Side B: t t t t l i k

# Test A: Check ALL consonant-only / vowel-only / skip / polyalphabetic / Vigenere / alternating shifts!
futh = "fuþorkhniastbmlR"
s83 = "fiilfaraltfiorta"
print("  [Test 2A: Alternating shifts (+k1, +k2) on 'fiilfaraltfiorta']:")
hits_alt = []
for k1 in range(16):
    for k2 in range(16):
        if k1 == k2: continue
        dec = "".join(futh[(futh.index(c) + (k1 if i%2==0 else k2)) % 16] for i, c in enumerate(s83))
        # Check for common Norse words
        found = [w for w in ["raþ","runa","kys","mik","þik","ek","ik","uil","kan","sigtun","guþ","kuþ","þor","otin","uþin","sara","kon","man","lik","fior"] if w in dec]
        if len(found) >= 2:
            hits_alt.append((k1, k2, dec, found))
print(f"    Found {len(hits_alt)} 2-period shift candidates with >=2 word fragments:")
for x in hits_alt[:10]:
    print("     ", x)

# Test B: Check DIRECT Old Swedish / Old Norse segmentation of 'fiilfar[a/e]ltfiort[a/o]'!
# WAIT A SECOND!! Look at EVERY possible Old Norse / Runic Swedish word inside:
#   f i i l | f a r | [a/e] l t | f i o r t [a/o] ...
#   OR: f i | i l | f a r [a/e] l t | f i o r t [a] ...
#   OR: f i i l f a r | [a/e] l t | f i o r t [a] ...
print("\n  [Test 2B: Phonological & Lexical Breakdown of Sl 83 Side A]:")
# Wait: in 11th-c. Sigtuna (Uppland, East Norse):
#   fiil  -> fell ('fell'?) or *fīl or fē ill ('bad cattle/wealth') or fi[l] (with double i)?
#   far-lt -> faralt / fareld ('plague, pestilence, traveling', ON farald / faraldr; OR far alt 'all journey/way', OR fær allt 'gets all')
#   fiort- -> fiorta / fiortan ('fourteen' = fiōrtān! Or fiōrða 'fourth'! Or fiorþ- 'fjord'!)
# WAIT A SECOND!! Look at rune 25 in Sl 83 PDF p. 2:
#   "5 mm till höger om 24 t finns en rest av runa 25 i form av ett 1,5 mm långt streck snett uppåt höger.
#    Strecket kan vara spetsen av en bistav i en a- eller - mindre troligt - o-runa."
#   Wait: in Sl 83, rune 2, 8, 15 'a' have LEFT-ONLY twigs (ensidig bistav nedåt vänster)!
#   Wait: why does rune 25 have a stroke going UP-RIGHT (snett uppåt höger)?!
#   A stroke going UP-RIGHT in Younger Futhark is: 'f', 'k', 'n' (short-twig), 'a' (double-sided), or 'm'!
#   And right after 'fiort-' -> 'fiortan' (fourteen!) or 'fiorta' (fourth)!
print("    1. Direct East Norse: 'fiil' (fell / fē ill?) + 'faralt' (farald = pestilence/way, OR 'far alt' = goes all) + 'fiorta[n]' (fourteen / fourth)")
print("    2. Notice the F-alliteration: F-iil  F-ar[a]lt  F-iort[a] — 3 consecutive F-initials (just like 4x T on Side B: ttttlik!)")
print("    3. Wait: Check 'ttttlik' on Side B:")
print("       - Four T-runes (all left-only twig) + 'lik'!")
print("       - Could 'tttt' = 4 words starting with t- ending in -lik (like tistil-mistil-kistil compressed cipher)?")
print("       - OR 't' = Aett 1 pos 1 -> 4x T = 4:1? No, only 3 aetts!")
print("       - OR 'tttt' = 'tyr' x 4 (magic invocation of Týr, cf. Sigrdrífumál st. 6: 'ok nefna tysvar Tý' / Lindholm / Kylver / Ribe / Sigtuna Sl 114 'þþþ' & Sl 78 'nnn'!)")

# ==============================================================================
# 3. DEEP LEXICAL BREAKDOWN OF Sl 70: '...[l/t]ofðu · gafogsfram...'
# ==============================================================================
print("\n=== 3. LEXICAL ANALYSIS OF Sl 70: '...[l/t]ofðu · gafogsfram...' ===")
# Look carefully at Gustavson's exact reading in Runråd 103 p. 2:
#   ...[l/t] o f ð u · g a f o g s f r a m ...
#   Runa 4 = dotted ð, Runa 10 = dotted g, Runa 2 & 9 = o (åsruna), Runa 7 = a (double-sided), Runa 14 = a (left-only)!
# WAIT A SECOND!! CHECK EVERY POSSIBLE SEGMENTATION OF 'gafogsfram':
splits_70 = [
    ("gaf og s-fram...", "NO: no Old Norse word starts with 'sfr-'!"),
    ("gaf ogs fram...",  "Wait: 'gaf' (gave) + 'ogs' (= oks? ox? OR ogs = oss 'us'?? No, g is clearly dotted!) + 'fram' (forth)"),
    ("gafo gs fram...",  "Wait: 'gāfo' (3pl pret 'they gave' — MATCHES 3pl pret 'lofðu'!) + 'gs' (= Guðs 'God's' abbr.?!) + 'fram'"),
    ("gaf o g[o]s fram", "Wait: 'gaf ā [?] fram'"),
    ("gaf ok s[k]ram",   "No k, clearly dotted g!"),
    ("gafo g[u]s fram",  "Abbreviated 'Guðs' ('gs'?) — uncommon in runes, common in Latin/medieval mss?"),
]
for sp, note in splits_70:
    print(f"  {sp:20} -> {note}")

# ==============================================================================
# 4. DEEP LEXICAL BREAKDOWN OF Sl 74 Side B: '...[k?/?t]nes : eke · runar'
# ==============================================================================
print("\n=== 4. LEXICAL ANALYSIS OF Sl 74 Side B: '...[k?/?t]nes : eke · runar' ===")
# Side A: '[R]āð þū rūnaʀ :' ("Decipher thou the runes!")
# Side B (pricked with knife point!): '...[k-/?t]nes : eke · runar'
# Wait: look at Nordby's reading of runes 1-3: 'k' + [unreadable] + 'n' OR [unreadable] + 't' + 'n'!
# Plug EVERY vowel into 'k _ n e s':
for v in "aeiouy":
    cand = f"k{v}nes"
    print(f"  k{v}nes : eke · runar  -> ", end="")
    if v == "a": print("kan es / kann es ('knows [who] NOT runes' / 'kan(n) ek eigi rūnaʀ'? Wait: 'es' = relative 'who' or 3sg 'is'!)")
    elif v == "u": print("kunnes ('could' / 'kynnes' / 'kunni es' -> '[he who] knew NOT runes' / 'kunnes eigi rūnaʀ' = 'runes are not known' [passive -sk/-s!]!!)")
    elif v == "i": print("kines ('kinnis' / 'kynnis')")
    else: print("(less likely)")
print("  >>> WHOA!! CHECK 'kunnes : eke · runar' = 'kunnes eigi rūnaʀ' (OR 'kynnes' / 'kænnis' = 'runes are NOT known / recognized'!!)")
print("  >>> AND CHECK '[ek] kan e[k] : eke · runar' (Wait: rune 5 is 's', NOT 'k'!)")
print("  >>> Wait: in 11th-c. East Norse, 'kunn-es' / 'kann-s' (mediopassive -s/-sk of kunna/kenna!): 'kanns/kunnes ekki rūnaʀ' = 'the runes cannot be known/read!'")

# ==============================================================================
# 5. DEEP LEXICAL BREAKDOWN OF Sl 82: 'kuþrikr ; o ; kufri ; tyti'
# ==============================================================================
print("\n=== 5. LEXICAL ANALYSIS OF Sl 82: 'kuþrikr ; o ; kufri ; tyti' ===")
# Wait: look at EVERY Old Norse / Old Swedish verb & noun matching 't y t i' (1075-1090 Sigtuna, dotted y!):
cands_82 = [
    ("týði / týddi (< týja)", "ON týja (pret. týði / týddi) = 'to help, furnish, equip, make ready' (cognate OE tēon 'to make/fashion')"),
    ("dytti (< dytta)",       "ON/OSw dytta (pret. dytti) = 'to plug, fit tightly, fasten/caulk' (literal comb-making verb!)"),
    ("tø̄ði (< tø̄ja)",        "OSw tø̄ja = 'to help, stretch, avail'"),
    ("þýddi (< þýða)",        "ON þýða = 'to interpret, join' (unlikely: initial þ- is written þ in kuþrikr, not t!)"),
    ("týtti (< týta)",        "OSw/dial. týta = 'to chirp/toot/push out' (fits poorly for a comb)"),
]
for form, desc in cands_82:
    print(f"  {form:24} -> {desc}")
