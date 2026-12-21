#!/usr/bin/env python3
"""Structural, prefix-clustering, and VB-slider analysis for NARA T1022 Cat #3149, #3152, #3153."""
import hashlib
import json
import math
import random
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Pixel-verified groups from T1022-1109-00444_cipher_crop.png (4552x7256 master TIFF)
# Verified: 01332 and 01336 clearly have '3' (flat top), NOT '5'!
C3149_ACTIVE = [
    "78260", "38791", "59720",
    "07714", "53320", "07713", "01332", "90341", "01336", "28205", "09056", "28173",
    "53326", "09541", "02095", "09084", "28406", "29528",
    "09541", "02095", "40345", "79654", "28450", "09552", "76857", "06507", "06838",
]
# Note: 09541 struck between 28406 and 29528 (not counted in active 27; wait - check count!)
# Re-count active lines on crop:
# L1: 78260 38791 - 59720 ist 07714 53320  (5)
# L2: 07713 01332 90341 01336 28205 die 09056 28173  (7)
# L3: Sie wird auf dem 53326 09541 02095 des 09084 28406  (5)
# L4: [struck: 09541] 29528. Sodann werden mit diesem 09541 02095 die  (3)
# L5: 40345 79654 28450 09552 76857 06507 06838  (7)
# Total active = 5 + 7 + 5 + 3 + 7 = 27 (prior intake count was 26).

C3152_ACTIVE = ["97223", "71797", "87036", "53537", "87036", "53537"]

# Combined 32/32 pixel-certain groups from K.Z. 54795 (frame 0287) + repeat K.Z. 55844 (frame 0289)!
C3153_ACTIVE = [
    "88763", "23467", "28791", "96869", "51324", "28529", "23663", "43580", "81732",
    "71521", "47810", "24436", "82211", "13123", "68769", "32512", "19466", "86583", "51613",
    "45180", "80331", "21122", "23678", "83023", "67423", "92532", "31213",
    "12944", "99213", "94429", "88277", "41030",
]

print(f"=== 1. VERIFIED COUNTS ===")
print(f"  #3149 (13 Sep 1915): active={len(C3149_ACTIVE)}, unique={len(set(C3149_ACTIVE))} (+ 1 struck: 09541)")
print(f"  #3153 (12 Aug 1918): sample_unclipped={len(C3153_ACTIVE)}, unique={len(set(C3153_ACTIVE))}")

def digit_stats(label, groups):
    print(f"\n=== DIGIT & PREFIX STATS: {label} (N={len(groups)}, U={len(set(groups))}) ===")
    for pos in range(5):
        c = Counter(g[pos] for g in groups)
        print(f"  d[{pos}]: " + " ".join(f"{d}:{c[d]}" for d in "0123456789"))
    # 2-digit prefix collisions & gap <= 10 pairs!
    p2 = Counter(g[:2] for g in groups)
    p3 = Counter(g[:3] for g in groups)
    p4 = Counter(g[:4] for g in groups)
    print(f"  prefix2 repeats: {[(k,v) for k,v in p2.most_common() if v>=2]}")
    print(f"  prefix3 repeats: {[(k,v) for k,v in p3.most_common() if v>=2]}")
    print(f"  prefix4 repeats: {[(k,v) for k,v in p4.most_common() if v>=2]}")
    # Unique numeric closeness test (Monte Carlo against uniform 00000..99999!)
    uniq = sorted({int(g) for g in groups})
    obs_g10 = sum(1 for a, b in zip(uniq, uniq[1:]) if b - a <= 10)
    obs_g100 = sum(1 for a, b in zip(uniq, uniq[1:]) if b - a <= 100)
    obs_g1000 = sum(1 for a, b in zip(uniq, uniq[1:]) if b - a <= 1000)
    obs_p2col = sum(v - 1 for v in Counter(g[:2] for g in set(groups)).values() if v > 1)
    obs_p4col = sum(v - 1 for v in Counter(g[:4] for g in set(groups)).values() if v > 1)
    rng = random.Random(3149)
    n_mc = 10000
    m10 = m100 = m1000 = mp2 = mp4 = 0
    for _ in range(n_mc):
        s = sorted(rng.sample(range(100000), len(uniq)))
        if sum(1 for a, b in zip(s, s[1:]) if b - a <= 10) >= obs_g10: m10 += 1
        if sum(1 for a, b in zip(s, s[1:]) if b - a <= 100) >= obs_g100: m100 += 1
        if sum(1 for a, b in zip(s, s[1:]) if b - a <= 1000) >= obs_g1000: m1000 += 1
        if sum(v - 1 for v in Counter(x // 1000 for x in s).values() if v > 1) >= obs_p2col: mp2 += 1
        if sum(v - 1 for v in Counter(x // 10 for x in s).values() if v > 1) >= obs_p4col: mp4 += 1
    print(f"  UNIQUE PROXIMITY (U={len(uniq)}, 10k MC vs uniform 0..99999):")
    print(f"    gap<=10   : obs={obs_g10} (p={m10/n_mc:.5f})")
    print(f"    gap<=100  : obs={obs_g100} (p={m100/n_mc:.5f})")
    print(f"    gap<=1000 : obs={obs_g1000} (p={m1000/n_mc:.5f})")
    print(f"    p2_col    : obs={obs_p2col} (p={mp2/n_mc:.5f})")
    print(f"    p4_col    : obs={obs_p4col} (p={mp4/n_mc:.5f})")
    # Adjacent sorted unique pairs gap <= 1000
    close = [(a, b, b - a) for a, b in zip(uniq, uniq[1:]) if b - a <= 1000]
    print(f"    close pairs (<=1000): {[(f'{a:05d}', f'{b:05d}', f'd={d}') for a,b,d in close]}")

digit_stats("#3149 (13 Sep 1915, Eisenkreuz)", C3149_ACTIVE)
digit_stats("#3153 (12 Aug 1918, Caucasus)", C3153_ACTIVE)

# 2. Check VB 3-slider (Lasry HistoCrypt 2018 Table 1) invariants!
# Under Table 1, digits d[1], d[2], d[3] are cyclically shifted permutations of the 10-digit slider,
# while d[0] and d[4] are UNCHANGED (unless 5288-style 4th slider also modifies d[4])!
# Test: If d[0] is UNCHANGED, then #3149's TRUE VB first-digit distribution is:
c0 = Counter(g[0] for g in set(C3149_ACTIVE))
print("\n=== 2. #3149 FIRST-DIGIT PROFILE (UNCHANGED UNDER STANDARD PRE-1917 VB 3-SLIDER!) ===")
print("  unique d[0]:", dict(sorted(c0.items())))
print("  0xxxx groups (11 unique!):", sorted(g for g in set(C3149_ACTIVE) if g[0] == "0"))
print("  2xxxx groups (5 unique!) :", sorted(g for g in set(C3149_ACTIVE) if g[0] == "2"))
print("  -> Notice d[1], d[2], d[3] are STILL IDENTICAL for pairs differing only in d[4]!")
print("     (01332, 01336) gap=4, (07713, 07714) gap=1, (53320, 53326) gap=6!")
print("     -> Under ANY 3-slider leaving d[0] and d[4] unchanged, those 3 pairs remain EXACT same-block 10-word neighbors in raw VB!")
print("     -> And (09541, 09552) diff=11 (same hundred-page!), (09056, 09084) diff=28 (same hundred-page!), (28173, 28205, 28406, 28450) ALL on 28xxx!")

# 3. Also test whether Lasry's known keys (469, 718, 5288) preserve/reveal anything obvious,
#    just checking slider distribution (remember we don't have the full ADM 137/4374 codebook table locally!).
SLIDER = [7, 0, 9, 2, 6, 3, 5, 8, 1, 4]
def apply_inv_slider(g, k0, k1, k2):
    # Invert Table 1 shifted by (k0, k1, k2)
    def inv_one(d, k):
        # forward: pos i -> SLIDER[(i + k) % 10]
        return str((SLIDER.index(int(d)) - k) % 10)
    return g[0] + inv_one(g[1], k0) + inv_one(g[2], k1) + inv_one(g[3], k2) + g[4]

print("\n=== 3. SAMPLE PRE-1917 VB SLIDER DECODES (NO CODEBOOK AVAILABLE LOCALLY!) ===")
for name, key in [("raw (no slider)", None), ("key 469", (4,6,9)), ("key 718", (7,1,8)), ("key 000", (0,0,0))]:
    if key is None:
        sample = C3149_ACTIVE[:10]
    else:
        k0, k1, k2 = key
        sample = [apply_inv_slider(g, k0, k1, k2) for g in C3149_ACTIVE[:10]]
    print(f"  {name:18s}: {' '.join(sample)}")
