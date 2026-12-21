#!/usr/bin/env python3
"""Deep mathematical & nomenclator analysis of Cat #352 (Hyde -> Mills, 1 Nov 1659)."""
import json
import math
import random
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "hyde1659_verified.json").read_text(encoding="utf-8"))
ENTRIES = DATA["directory_entries"]
INTRO = [int(x) for ln in DATA["intro_cipher_lines"] for x in re.findall(r"\b\d+\b", ln)]
ALL_TOK = INTRO + [c for e in ENTRIES for c in e["codes"]]

two = [e for e in ENTRIES if len(e["codes"]) == 2]
p0 = [e["codes"][0] for e in two]
p1 = [e["codes"][1] for e in two]

print("=== 1. EXACT POS1 COLLISION & NEAR-NEIGHBOR CLUSTERING TEST (28 two-code entries!) ===")
c_p0 = Counter(p0)
c_p1 = Counter(p1)
obs_col0 = sum(v - 1 for v in c_p0.values() if v > 1)
obs_col1 = sum(v - 1 for v in c_p1.values() if v > 1)
# Near-neighbors (|a-b| <= 2 among sorted unique or all pairs)
def near_pairs(xs, d=2):
    s = sorted(xs)
    return sum(1 for i in range(len(s)) for j in range(i+1, len(s)) if s[j] - s[i] <= d)

obs_np0 = near_pairs(p0, 2)
obs_np1 = near_pairs(p1, 2)
obs_np1_5 = near_pairs(p1, 5)
# Compare against uniform random on 100..966 (867 slots!)
rng = random.Random(1659)
n_mc = 10000
mc_col1 = mc_np1 = mc_np1_5 = 0
for _ in range(n_mc):
    samp = [rng.randint(100, 966) for _ in range(len(two))]
    col = sum(v - 1 for v in Counter(samp).values() if v > 1)
    if col >= obs_col1: mc_col1 += 1
    if near_pairs(samp, 2) >= obs_np1: mc_np1 += 1
    if near_pairs(samp, 5) >= obs_np1_5: mc_np1_5 += 1
# Also compare pos1 vs uniform on 182..671 (excluding 36!) - narrow band test!
p1_hi = [x for x in p1 if x >= 100]
obs_col_hi = sum(v - 1 for v in Counter(p1_hi).values() if v > 1)
obs_np_hi = near_pairs(p1_hi, 2)
mc_col_hi = mc_np_hi = 0
for _ in range(n_mc):
    samp = [rng.randint(182, 671) for _ in range(len(p1_hi))]
    if sum(v - 1 for v in Counter(samp).values() if v > 1) >= obs_col_hi: mc_col_hi += 1
    if near_pairs(samp, 2) >= obs_np_hi: mc_np_hi += 1

print(f"  pos0: exact_collisions={obs_col0}, near(<=2)={obs_np0}, range={min(p0)}..{max(p0)}, unique={len(set(p0))}/28")
print(f"  pos1: exact_collisions={obs_col1} (MC p vs 100..966={mc_col1/n_mc:.5f}; vs 182..671={mc_col_hi/n_mc:.5f})")
print(f"  pos1: near_pairs(<=2)={obs_np1} (MC p vs 100..966={mc_np1/n_mc:.5f}; vs 182..671={mc_np_hi/n_mc:.5f})")
print(f"  pos1: near_pairs(<=5)={obs_np1_5} (MC p vs 100..966={mc_np1_5/n_mc:.5f})")

# 2. Check exact pos1 clusters (<= 5 gap!)
s_two = sorted(two, key=lambda e: (e["codes"][1], e["codes"][0]))
clusters = []
cur = [s_two[0]]
for e in s_two[1:]:
    if e["codes"][1] - cur[-1]["codes"][1] <= 5:
        cur.append(e)
    else:
        if len(cur) >= 2: clusters.append(cur)
        cur = [e]
if len(cur) >= 2: clusters.append(cur)
print("\n=== 2. POS1 CLUSTERS (gap <= 5) ===")
for cl in clusters:
    vals = [f"{e['codes'][0]} {e['codes'][1]} ({e['name']})" for e in cl]
    print(f"  band {cl[0]['codes'][1]}..{cl[-1]['codes'][1]} (n={len(cl)}): " + "; ".join(vals))

# 3. Check if POS0 < POS1 (20/28) is significant vs 50/50
p_binom = sum(math.comb(28, k) for k in range(20, 29)) * (0.5 ** 28)
print(f"\n=== 3. POS0 < POS1 TEST: {sum(1 for a,b in zip(p0,p1) if a<b)}/28 (1-sided binom p={p_binom:.4f}) ===")

# 4. Check cover-name 'Mr.' vs bare, and entry length vs 'Mr.'!
print("\n=== 4. ENTRY STRUCTURE: 'Mr.' vs BARE, AND TOKEN LENGTH ===")
by_len = {}
for e in ENTRIES:
    by_len.setdefault((len(e["codes"]), e["has_mr"]), []).append(e["name"])
for k, v in sorted(by_len.items()):
    print(f"  len={k[0]}, has_Mr={str(k[1]):5s} ({len(v):2d}): {v}")

# 5. Check digit/modulo distribution of ALL 103 unique codes (test 1..999 layout!)
uniq = sorted(set(ALL_TOK))
print(f"\n=== 5. FULL CODE RANGE HISTOGRAM (unique={len(uniq)}, N={len(ALL_TOK)}) ===")
for lo in range(0, 1000, 100):
    hi = lo + 99
    sub = [x for x in ALL_TOK if lo <= x <= hi]
    usub = [x for x in uniq if lo <= x <= hi]
    bar = "#" * len(usub)
    print(f"  {lo:3d}-{hi:3d}: N={len(sub):2d} U={len(usub):2d}  {bar}")

# 6. Check low-code (<100) exact alphabet band!
lo_u = sorted({x for x in ALL_TOK if x < 100})
print(f"\n=== 6. LOW CODES (<100): N={sum(1 for x in ALL_TOK if x<100)}, U={len(lo_u)}, vals={lo_u} ===")
# Print every context where low codes sit!
for e in ENTRIES:
    if any(c < 100 for c in e["codes"]):
        print(f"  E{e['idx']:02d} {e['name']:12s}: {e['codes']}")
for i, ln in enumerate(DATA["intro_cipher_lines"], 1):
    print(f"  L{i}: {ln}")

# 7. Check ALL tokens occurring >= 2 times with their EXACT contexts!
print("\n=== 7. ALL REPEATED TOKENS (>=2x) & EXACT CONTEXTS ===")
for tok in sorted([k for k, v in Counter(ALL_TOK).items() if v >= 2], key=lambda k: (-Counter(ALL_TOK)[k], k)):
    ctxs = []
    for ln in DATA["intro_cipher_lines"]:
        ws = re.findall(r"[A-Za-z0-9']+", ln)
        for i, w in enumerate(ws):
            if w == str(tok):
                ctxs.append("INTRO:" + " ".join(ws[max(0,i-2):i+3]))
    for e in ENTRIES:
        for i, c in enumerate(e["codes"]):
            if c == tok:
                ctxs.append(f"E{e['idx']:02d}({e['name'].rstrip('.')})[{i}/{len(e['codes'])}]:{e['codes']}")
    print(f"  {tok:3d} ({len(ctxs)}x):")
    for c in ctxs:
        print(f"    {c}")

# 8. Check if 'Mr. Frith' double entry (37 & 38) shares anything with '101 953' in Intro L2!
print("\n=== 8. 'Mr. Frith' & '101 953' & '740' ===")
print("  Intro L2 : 925 774 [101 953] 18 am ...")
print("  Entry 31 : 599 5 769 [740]  Mr. Chance.")
print("  Entry 37 : 867 863 598      Mr. Frith.")
print("  Entry 38 : [101 953] [740]  Mr. Frith.")
print("  -> Notice 101 953 740 = [101 953] + [740], and Entry 37 = DIFFERENT encipherment of 'Mr. Frith' (likely either copyist typo for another cover-name, OR two real names mapped to the same cover-name, OR homophonic spelling of the same person!)")

# Save structural JSON
res = {
    "pos0_collisions": obs_col0,
    "pos1_collisions": obs_col1,
    "pos1_collision_mc_p_100_966": round(mc_col1 / n_mc, 5),
    "pos1_collision_mc_p_182_671": round(mc_col_hi / n_mc, 5),
    "pos1_near2_obs": obs_np1,
    "pos1_near2_mc_p_100_966": round(mc_np1 / n_mc, 5),
    "pos1_near2_mc_p_182_671": round(mc_np_hi / n_mc, 5),
    "pos1_near5_obs": obs_np1_5,
    "pos1_near5_mc_p_100_966": round(mc_np1_5 / n_mc, 5),
    "pos0_lt_pos1_count": f"{sum(1 for a,b in zip(p0,p1) if a<b)}/28",
    "pos0_lt_pos1_binom_p": round(p_binom, 4),
    "pos1_clusters_gap_le_5": [
        {"band": f"{cl[0]['codes'][1]}..{cl[-1]['codes'][1]}", "entries": [f"{e['codes'][0]} {e['codes'][1]} {e['name']}" for e in cl]}
        for cl in clusters
    ],
}
(HERE / "hyde1659_structure.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
print("\nWROTE hyde1659_structure.json")
