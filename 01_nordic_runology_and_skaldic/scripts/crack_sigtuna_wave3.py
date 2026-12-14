# ==============================================================================
# SIGTUNA 2025 WAVE 3: VOWEL-ONLY / CONSONANT-ONLY / NOTAE BONIFATII / ANAGRAMS
# Targets: Sl 83, Sl 71, Sl 92, Sl 91
# ==============================================================================

VOWELS = "uoia"          # Futhark vowel order (u, o, i, a)
CONS   = "fþrkhnstbmlR"  # Futhark consonant order (12 consonants)
ON_HITS = set("""
raþ raþu runa runar runir mik þik sik kys kuss unna uil uili kan eke eki
ek ik ok og auk aul ol kut got guþ kuþ þor otin uþin þat þan þen þer þera
man maþr kono kuna mey uin uen siktun rista risti reist skrifa gaf gafa
lik leik lita litr fior fiortan far fara alt allt
""".split())

def test_vc_shifts(label, text):
    t = text.replace("e", "i")
    print(f"\n=== {label}: '{text}' ===")
    found_any = False
    # 1. Vowel-only shifts (keep consonants fixed)
    for vs in range(1, 4):
        dec = "".join(VOWELS[(VOWELS.index(c)+vs)%4] if c in VOWELS else c for c in t)
        hits = [w for w in ON_HITS if len(w) >= 3 and w in dec]
        if len(hits) >= 2:
            print(f"  [V-shift +{vs}] {dec} | hits={hits}")
            found_any = True
    # 2. Consonant-only shifts (keep vowels fixed!)
    for cs in range(1, 12):
        dec = "".join(CONS[(CONS.index(c)+cs)%12] if c in CONS else c for c in t)
        hits = [w for w in ON_HITS if len(w) >= 3 and w in dec]
        if len(hits) >= 2:
            print(f"  [C-shift +{cs:2d}] {dec} | hits={hits}")
            found_any = True
    # 3. Independent V-shift + C-shift (3 * 11 = 33 combos, filter >= 2 strong hits >= 3 chars)
    best = []
    for vs in range(4):
        for cs in range(12):
            if vs == 0 and cs == 0: continue
            dec = "".join(
                VOWELS[(VOWELS.index(c)+vs)%4] if c in VOWELS
                else (CONS[(CONS.index(c)+cs)%12] if c in CONS else c)
                for c in t
            )
            hits = [w for w in ON_HITS if len(w) >= 3 and w in dec]
            score = sum(len(w)**2 for w in hits)
            if score >= 25:
                best.append((score, vs, cs, dec, hits))
    best.sort(reverse=True)
    for sc, vs, cs, dec, hits in best[:5]:
        print(f"  [VC +{vs}/+{cs:2d} sc={sc:2d}] {dec} | hits={hits}")
        found_any = True
    if not found_any:
        print("  -> 0 convincing Old Norse hits across all 47 V/C-shift transforms.")

test_vc_shifts("Sl 83 Side A", "fiilfaraltfiorta")
test_vc_shifts("Sl 71 Side B", "mbutremaþeraþo")
test_vc_shifts("Sl 71 Side B (m<->R)", "RbutreRaþeraþo")
test_vc_shifts("Sl 92 Side A", "neraþnae")
test_vc_shifts("Sl 91 Side B", "isiiiuuii")
