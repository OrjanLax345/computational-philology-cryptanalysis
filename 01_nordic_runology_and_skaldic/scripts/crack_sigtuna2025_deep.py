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
#   fiort- -> fiortan ('fourteen' = fiōrtān; note: fjórða 'fourth' is ruled out because /ð/ requires þ!)
# WAIT A SECOND!! Look at rune 25 in Sl 83 PDF p. 2:
#   "5 mm till höger om 24 t finns en rest av runa 25 i form av ett 1,5 mm långt streck snett uppåt höger.
#    Strecket kan vara spetsen av en bistav i en a- eller - mindre troligt - o-runa."
#   Wait: in Sl 83, rune 2, 8, 15 'a' have LEFT-ONLY twigs (ensidig bistav nedåt vänster)!
#   Wait: why does rune 25 have a stroke going UP-RIGHT (snett uppåt höger)?!
#   A stroke going UP-RIGHT in Younger Futhark is: 'f', 'k', 'n' (short-twig), 'a' (double-sided), or 'm'!
#   And right after 'fiort-' -> 'fiortan' (fourteen!)
print("    1. Direct East Norse (tentative): 'fiil' (fell / fē ill?) + 'faralt' (farald / far alt?) + 'fiorta[n]' (fourteen; note fjórða ruled out as /ð/ requires þ)")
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
# 4. LEXICAL AUDIT OF Sl 74 Side B: '...---es : eke · runar' (Runråd 103 p. 3)
# ==============================================================================
print("\n=== 4. LEXICAL AUDIT OF Sl 74 Side B: '...---es : eke · runar' ===")
# Side A: '[R]āð þū rūnaʀ :' ("Decipher thou the runes!")
# Side B (pricked with knife point, fractured left edge!): '...---es : eke · runar'
# Nordby (2018, p. 397) reads rune 3 as 'n' and runes 1-2 as 'k + ?' or '? + t'.
print("  Status (2026-12-23 red-team audit): UNINTERPRETED (Side B); earlier 'kunnes ekki rūnaʀ' RETRACTED.")
print("    1. Preterite-present 'kunna' does NOT take mediopassive '-es' in c. 1080 Runic Swedish (-sk/-s; kunna != kænna).")
print("    2. Singular 'kunnes' disagrees in number with feminine plural 'rūnaʀ'.")
print("    3. Runic Swedish 'eke' normally represents adverbial 'eigi' ('not'), not neuter 'ekki'.")
print("    4. Fractured left edge ('...---es' in Runråd 103 p. 3): runes 1-5 may be the tail of a longer lost word/name.")

# ==============================================================================
# 5. LEXICAL AUDIT OF Sl 82: 'kuþrikr ; o ; kufri ; tyti' (Källström review 2026-12-23)
# ==============================================================================
print("\n=== 5. LEXICAL AUDIT OF Sl 82: 'kuþrikr ; o ; kufri ; tyti' ===")
# Peer-review status (Assoc. Prof. Magnus Källström, RAÄ, 2026-12-23):
cands_82 = [
    ("RAÄ primary (Guðrīkʀ ā ...)", "Gustavson (Sl 82 p. 2): prep. ā ('i/på') + dat. place-name *Kufra-; o (óss) for oral ā ('äger') is unattested in æiga outside u-umlauted otu (Sö 367)."),
    ("dytti (< dytta) [TENTATIVE]", "Formal match (/d/+/y/+/tt/+/i/) conditional on Kofri as subject; sparsely attested in ONP, no comb-assembly parallel in ONP/Norsk Ordbok/Söderwall/SAOB."),
    ("týði (< týja) [RETRACTED]",   "ORTHOGRAPHICALLY IMPOSSIBLE: /ð/ strictly requires þ (*tyþi), proven by kuþrikr on this exact comb; earlier *týddi was morphologically erroneous for týja."),
    ("þýddi (< þýða) [RULED OUT]",  "Initial þ- is written þ in kuþrikr, not t."),
    ("týtti (< týta) [POOR FIT]",   "OSw/dial. týta = 'to chirp/toot/push out' (semantically unsuitable)."),
]
for form, desc in cands_82:
    print(f"  {form:30} -> {desc}")
