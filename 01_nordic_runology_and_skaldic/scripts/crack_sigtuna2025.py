import itertools

# ==============================================================================
# EXHAUSTIVE VIKING-AGE & MEDIEVAL RUNIC CRYPTANALYSIS SUITE
# Targets: Brand-new 2025 RAÄ Sigtuna finds (Sl 91, Sl 83, Sl 78, Sl 74, Sl 70, Sl 82)
# ==============================================================================

FUTHARKS = {
    "YF16_std":   "fuþorkhniastbmlR",
    "YF16_st":    "fuþarkhniastbmlR",
    "YF17_Sl103": "fuþorkhniastbkmlR",   # Sigtuna's OWN carved futhark on Sl 103!
    "YF16_y":     "fuþorkhniastbmly",
    "Med19":      "fuþorkhniastbmlyegp",
    "Med16_l":    "fuþorkhniastbmlr",
}

# Standard Aett layouts (reversed 3-2-1 as used on Sl 91 Side A: 3:5=r 2:4=a 3:3=þ 3:2=u!)
# Notice Sl 91 Side A PROVES this exact futhark order on this exact bone:
#   Aett 3 = f u þ o r k  (3:2=u, 3:3=þ, 3:5=r)
#   Aett 2 = h n i a s    (2:4=a)
#   Aett 1 = t b m l R    (or t b m l y)
SL91_AETT = {3: "fuþork", 2: "hnias", 1: "tbmlR"}
SL91_AETT_Y = {3: "fuþork", 2: "hnias", 1: "tbmly"}
SL91_AETT_6 = {3: "fuþork", 2: "hnias", 1: "tblmRy"}

# Old Norse / Runic Swedish high-value words & stems for scoring
ON_WORDS = set("""
raþ raþu runar runa runir runum ek ik ikh mik þik sik mer þer ser
kys kyss kuss unna an elska elskar lit liuf liufr liufa
uili uil uilia uilt kan kann kanst eke eki ikki aigi eigi
gaf gafa gafo ok okh og auk fram framr fremi
kuþ guþ gud rikr kuþrikr kufri kofri a á atti tyti tydi dytti þydi
fial fell fiol fioll far fór farit fari alt allt fiortan fiorta fiortu fiorþa fiorþr
lik liki likr lita litr leika leik leikr tistil mistil kistil
is er es uar uas uari uera uesa sa su þat þan þen þa þair þeim
man maþr mannr mæn kono kuna kona kuinna mey møy
sigtuna siktuin uin uinr uinir uen uenr uener
niþ niþr niþingr uarg uargr troll þurs þursar
alu laukr lauk lina laukaʀ futhark fuþark fuþork
sara sær sar siri siriþ sigriþ ingriþ astriþ
""".split())

def score_on(s):
    s_low = s.lower()
    # Count vowels and pronounceability + exact ON word hits
    vowels = sum(c in "aeiouyæøå" for c in s_low)
    v_ratio = vowels / max(1, len(s_low))
    hits = [w for w in ON_WORDS if len(w) >= 3 and w in s_low]
    # Penalize triple identical chars
    triples = sum(1 for i in range(len(s_low)-2) if s_low[i]==s_low[i+1]==s_low[i+2])
    score = sum(len(w)**2 for w in hits) - triples * 5 + (3 if 0.25 <= v_ratio <= 0.65 else -3)
    return score, hits

# ==============================================================================
# 1. TARGET: Sl 91 Side B = "isiiiuuii" (or "isiiiuuin"), Side A = "raþu" (3:5 2:4 3:3 3:2)
# ==============================================================================
print("=" * 75)
print("1. Sl 91 Side B: 'isiiiuuii' / 'isiiiuuin' (Side A proved 3=fuþork, 2=hnias, 1=tbmlR)")
print("=" * 75)

for variant in ["isiiiuuii", "isiiiuuin"]:
    print(f"\n--- Testing variant: {variant} ---")
    # A. All Caesar shifts across futharks (forward & reversed!)
    for fname, futh in FUTHARKS.items():
        if not all(c in futh for c in variant):
            continue
        for shift in range(1, len(futh)):
            dec = "".join(futh[(futh.index(c) + shift) % len(futh)] for c in variant)
            sc, hits = score_on(dec)
            if hits or sc > 4:
                print(f"  [Shift {fname} +{shift:2d}] {dec} | hits={hits}")
            # Also reversed
            dec_r = dec[::-1]
            sc_r, hits_r = score_on(dec_r)
            if hits_r or sc_r > 4:
                print(f"  [Shift {fname} +{shift:2d} REV] {dec_r} | hits={hits_r}")

    # B. Jötunvillur (replace rune with rune whose name ends in its sound!)
    # Rune names in 11th c.: fe, ur, þurs, oss, reiþ, kaun, hagal, nauþ, is, ar, sol, tyr, biarkan, maþr, logr, yr
    # End letters: e, r, s, s, þ, n, l, þ, s, r, l, r, n, r, r, r
    # Reverse jötunvillur: if ciphertext rune C is the FINAL letter of plaintext rune P's name:
    #   i -> ends in i? (none! Wait: fe->e, or maybe i = vowel?)
    #   s -> þurs (þ), oss (o), is (i)
    #   u -> none! (Wait: maybe initial/final swaps?)
    # C. Run-length / Coordinate hypotheses on isiiiuuii!
    # Look at the structure: i(1) s(1) i(3) u(2) i(2) -> runs = [1, 1, 3, 2, 2]
    # Or what if 'is' is plaintext ("is") + cipher "iiiuuii" = 3, 2, 2?
    # Or what if EACH rune encodes a digit by its position or count?
    # Wait: in Sl 91 Side A, 'i' = 2:3, 's' = 2:5, 'u' = 3:2, 'n' = 2:2!
    # What if Side B is a VOWEL-ONLY / CONSONANT-STRIPPED cipher or Kálfrúnir?
    print("  Run-length structure of", variant, ":")
    runs = []
    for ch, grp in itertools.groupby(variant):
        runs.append((ch, len(list(grp))))
    print("   Runs:", runs)
    # Check pairs of run lengths as (aett, pos)
    lens = [n for _, n in runs]
    print("   Run lengths:", lens)
    # What if 'is' = plaintext 'is' (or 'ek'?) and 'iiiuuii' = 3:2 (= u) + 2:?
    # Wait: what if 'iiiuuii' = 3 i's, 2 u's, 2 i's -> 3:2 = 'u', or 2:3='i', 2:2='n'?
    # Wait: reversed 'iiuuiiisi' -> runs = 2, 2, 3, 1, 1 -> (2:2 = n), (3:1 = f), (1:? )!
    for name, pairs in [
        ("fwd (1:1, 3:2, ...)", [(1,1),(3,2)]),
        ("after 'is': (3:2) + 2", [(3,2)]),
        ("rev pairs (2:2, 3:1)", [(2,2),(3,1)]),
        ("rev pairs (2:2, 3:1, 1:1)", [(2,2),(3,1),(1,1)]),
        ("fwd pairs (1:1, 3:2, 2:1) [for ...n]", [(1,1),(3,2),(2,1)]),
    ]:
        dec_p = "".join(SL91_AETT.get(a, "??????")[p-1] if a in SL91_AETT and p <= len(SL91_AETT[a]) else "?" for a,p in pairs)
        print(f"   Coord test {name:35} -> '{dec_p}'")

# ==============================================================================
# 2. TARGET: Sl 83 Side A = "raþu runar fiilfar[a/e]ltfiort[a/o]" + Side B = "ttttlik"
# ==============================================================================
print("\n" + "=" * 75)
print("2. Sl 83: Side A 'fiilfar[a/e]ltfiort[a/o]' + Side B 'ttttlik'")
print("=" * 75)

s83_a_variants = ["fiilfaraltfiorta", "fiilfareltfiorta", "fiilfariltfiorta", "fiilfaraltfiorto", "fiilfaraltfiort"]
for s83 in s83_a_variants[:2]:
    print(f"\n--- Sl 83 Side A shifts on '{s83}' ---")
    futh = "fuþorkhniastbmlR"
    s83_clean = s83.replace("e", "i")
    for shift in range(1, 16):
        dec = "".join(futh[(futh.index(c) + shift) % 16] for c in s83_clean)
        sc, hits = score_on(dec)
        if sc > 5 or hits:
            print(f"  [+{shift:2d}] {dec} | hits={hits}")
    # Check skip / decimation / transposition ciphers (every 2nd, every 3rd, reversed, paired swaps)
    print(f"  [REV]       {s83[::-1]}")
    print(f"  [EVEN/ODD]  even='{s83[0::2]}'  odd='{s83[1::2]}'")
    print(f"  [MOD 3]     0='{s83[0::3]}'  1='{s83[1::3]}'  2='{s83[2::3]}'")
    # Pairwise swap (ab -> ba)
    swapped = "".join(s83[i+1]+s83[i] for i in range(0, len(s83)-1, 2))
    print(f"  [PAIR SWAP] {swapped}")
    # Strip 'f' or 'fi'/'fa' (F-language / syllable insertion test!)
    no_f = s83.replace("f", "")
    print(f"  [STRIP f]   {no_f}")
    # What about Aett-swap (1<->3, 2<->3, 1<->2) or mirror within Aett?
    aetts = ["fuþork", "hnias", "tbmlR"]
    # Mirror within each aett
    mir = []
    for c in s83_clean:
        for ae in aetts:
            if c in ae:
                mir.append(ae[len(ae)-1-ae.index(c)])
    print(f"  [AETT MIR]  {''.join(mir)}")
    # Atbash over full 16-futhark
    atb = "".join(futh[15 - futh.index(c)] for c in s83_clean)
    print(f"  [ATBASH]    {atb}")

# Also test Sl 83 Side B: 'ttttlik'
print("\n--- Sl 83 Side B: 'ttttlik' ---")
futh = "fuþorkhniastbmlR"
s83b = "ttttlik"
for shift in range(1, 16):
    dec = "".join(futh[(futh.index(c) + shift) % 16] for c in s83b)
    sc, hits = score_on(dec)
    if hits or shift in (1, 15, 2, 14):
        print(f"  [+{shift:2d}] {dec} | hits={hits}")
# Notice 'tttt' = 4 t's! In tistill-mistill-kistill (e.g. Gørlev, Ledberg, Borgund, Bryggen):
# Often written as compressed: pmk iii sss ttt iii lll -> here ONLY 'tttt' + 'lik'!
# Wait: what if 'tttt' = 4-fold t-rune = 4 words starting with t- ending in -lik?!
# E.g. Old Norse adjectives in -lik(r) starting with t- / þ- / d-!
print("  4-fold -lik hypothesis: t+lik, t+lik, t+lik, t+lik (like tistill-mistill-kistill!)")

# ==============================================================================
# 3. TARGET: Sl 78 Side A = "nnnikbo-[þ/l]m" + Side B = "---[a][y]kn[u/þ]"
# ==============================================================================
print("\n" + "=" * 75)
print("3. Sl 78: Side A 'nnnikbo-[þ/l]m' (shifts & structure)")
print("=" * 75)
for s78 in ["nnnikboþm", "nnnikbolm", "ikboþm", "ikbolm"]:
    for shift in range(1, 16):
        dec = "".join(futh[(futh.index(c) + shift) % 16] for c in s78)
        sc, hits = score_on(dec)
        if hits:
            print(f"  [{s78} +{shift:2d}] {dec} | hits={hits}")
