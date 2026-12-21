#!/usr/bin/env python3
"""Deep structural forensics on Cat #354 (catinat1702, Marshal Catinat, 15 Sept 1702)."""
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "hunt29b_euro_recon" / "_ia" / "catinat1702_tokens.json"
toks = [int(x) for x in json.loads(SRC.read_text(encoding="utf-8"))]
s_toks = [str(x) for x in toks]

def ic(seq):
    n = len(seq)
    if n < 2: return 0.0
    c = Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))

print(f"=== 1. INVENTORY ===")
print(f"N={len(toks)}  S={len(set(toks))}  N/S={len(toks)/len(set(toks)):.3f}  IC={ic(toks):.5f}  range={min(toks)}..{max(toks)}")
for cut in [50, 80, 99, 100, 120, 150, 200, 300, 400]:
    lo = [x for x in toks if x <= cut]
    print(f"  <= {cut:3d}: N={len(lo):3d} ({100*len(lo)/len(toks):4.1f}%)  S={len(set(lo)):3d}  N/S={len(lo)/max(1,len(set(lo))):4.2f}  IC={ic(lo):.5f}")

# 2. Check consecutive numeric bucket densities (bins of 20: 1-20, 21-40, ..., 441-464)
print("\n=== 2. NUMERIC RANGE HISTOGRAM (bins of 25) ===")
for b in range(0, 475, 25):
    sub = [x for x in toks if b < x <= b + 25]
    bar = "#" * (len(sub) // 2)
    print(f"  {b+1:3d}-{b+25:3d}: N={len(sub):2d} S={len(set(sub)):2d}  {bar}")

# 3. Check ALL repeated n-grams >= 3 (and >= 2 for len>=4!)
print("\n=== 3. ALL REPEATED N-GRAMS (len 3..8) ===")
for L in [8, 7, 6, 5, 4, 3]:
    c = Counter(tuple(toks[i:i+L]) for i in range(len(toks) - L + 1))
    reps = [(k, v) for k, v in c.most_common() if v >= 2]
    if reps:
        print(f"  L={L} ({len(reps)} motifs):")
        for k, v in reps[:15]:
            print(f"    {v}x  {' '.join(str(x) for x in k)}")

# 4. Automated homophone-pair hunter! (Look for identical left-2 + right-2 OR left-1 + right-1 contexts!)
print("\n=== 4. AUTOMATED HOMOPHONE CANDIDATES (identical context pairs!) ===")
ctx_22 = defaultdict(list)
for i in range(2, len(toks) - 2):
    ctx_22[(toks[i-2], toks[i-1], toks[i+1], toks[i+2])].append((toks[i], i))
for k, vs in ctx_22.items():
    us = sorted(set(x for x, _ in vs))
    if len(us) >= 2:
        print(f"  CTX_2_2 {k[0]} {k[1]} [_] {k[2]} {k[3]} -> {us} (all={vs})")

# Also left-2 + right-1 and left-1 + right-2
seen = set()
for mode, l, r in [("L2R1", 2, 1), ("L1R2", 1, 2)]:
    cm = defaultdict(list)
    for i in range(l, len(toks) - r):
        key = tuple(toks[i-l:i]) + ("_",) + tuple(toks[i+1:i+1+r])
        cm[key].append((toks[i], i))
    for k, vs in cm.items():
        us = sorted(set(x for x, _ in vs))
        if len(us) >= 2:
            pair = tuple(us)
            if pair not in seen:
                seen.add(pair)
                ks = " ".join(str(x) for x in k)
                print(f"  {mode} {ks} -> {us}")

# 5. Distribution of values IMMEDIATELY BEFORE/AFTER top tokens (50, 28, 13, 22, 30, 84, 393, 14)
print("\n=== 5. LOW(<=99) vs HIGH(>99) TRANSITION MATRIX (Rossignol/2-tier test!) ===")
tr = Counter()
for a, b in zip(toks, toks[1:]):
    tr[(a <= 99, b <= 99)] += 1
n_lo = sum(1 for x in toks[:-1] if x <= 99)
n_hi = sum(1 for x in toks[:-1] if x > 99)
print(f"  LO->LO: {tr[(True,True)]:3d} ({100*tr[(True,True)]/n_lo:4.1f}%) | LO->HI: {tr[(True,False)]:3d} ({100*tr[(True,False)]/n_lo:4.1f}%)")
print(f"  HI->LO: {tr[(False,True)]:3d} ({100*tr[(False,True)]/n_hi:4.1f}%) | HI->HI: {tr[(False,False)]:3d} ({100*tr[(False,False)]/n_hi:4.1f}%)")

# 6. Check if EVERY token <= 99 has ANY special property (e.g., mod 10, mod 2, last digit, exact gaps!)
lo_set = sorted(set(x for x in toks if x <= 99))
print(f"\n=== 6. LOW SET (<=99): unique={len(lo_set)}/{99}, min={min(lo_set)}, max={max(lo_set)} ===")
print("  unique <=99:", lo_set)
print("  missing 1..99:", [x for x in range(1, 100) if x not in lo_set])
cnt_lo = Counter(x for x in toks if x <= 99)
print("  top 20 <=99:", cnt_lo.most_common(20))

# 7. Check for a 'row/col' structure: max gap between consecutive unused values in 1..464!
hi_set = sorted(set(x for x in toks if x > 99))
print(f"\n=== 7. HIGH SET (>99): unique={len(hi_set)}/{365}, min={min(hi_set)}, max={max(hi_set)} ===")
# Find largest gaps (often separate alphabetical blocks A..Z or letters vs nomenclator!)
all_u = sorted(set(toks))
gaps = sorted([(b - a, a, b) for a, b in zip(all_u, all_u[1:]) if b - a >= 8], reverse=True)
print("  Largest unused gaps (>=8):", [(a, b, f"gap={g}") for g, a, b in gaps[:20]])

# 8. Check exact value of the final 2 tokens before clear 'Je suis avec plus de verite'
print(f"\n=== 8. OPENING & CLOSING TOKENS ===")
print("  OPEN 10:", toks[:10])
print("  CLOSE 10:", toks[-10:])
print("  FREQ of final 2 (140, 39):", Counter(toks)[140], Counter(toks)[39])

# 9. Check modulo-2..modulo-10 frequency skews on LO (<=99) and HI (>99)
print("\n=== 9. MODULO CHI2 ON LO (<=99) AND HI (>99) ===")
for lbl, seq in [("LO<=99", [x for x in toks if x <= 99]), ("HI>99", [x for x in toks if x > 99]), ("ALL", toks)]:
    res = []
    for m in [2, 3, 5, 7, 10, 12]:
        c = Counter(x % m for x in seq)
        e = len(seq) / m
        chi = sum((c[i] - e) ** 2 / e for i in range(m))
        res.append(f"m{m}={chi:.1f}")
    print(f"  {lbl:7s}: " + "  ".join(res))
