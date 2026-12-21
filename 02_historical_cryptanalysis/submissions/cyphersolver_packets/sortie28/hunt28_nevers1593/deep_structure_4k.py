#!/usr/bin/env python3
"""Deep calibrated structural forensics on 4K-verified Cat #3995 (BnF fr. 4687, fol. 89r)."""
import json
import math
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "bozio_nevers_1593_f89r_4k_verified.json").read_text(encoding="utf-8"))
SEG = DATA["segments_4k"]

def clean(t):
    return t.replace("?", "")

def split_bd(t):
    t = clean(t)
    m = re.match(r"^([A-Za-z0-9▽□≠ξρ]+)(.*)$", t)
    return (m.group(1), m.group(2)) if m else (t, "")

def ic(seq):
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))

def rep_bg_count(seq):
    bg = Counter(zip(seq, seq[1:]))
    return sum(v - 1 for v in bg.values() if v > 1)

def rep_tg_count(seq):
    tg = Counter(zip(seq, seq[1:], seq[2:]))
    return sum(v - 1 for v in tg.values() if v > 1)

def double_rate(seq):
    return sum(1 for a, b in zip(seq, seq[1:]) if a == b)

def shuf_test(label, seq, n_mc=5000, seed=42):
    rng = random.Random(seed)
    obs_bg = rep_bg_count(seq)
    obs_tg = rep_tg_count(seq)
    obs_dbl = double_rate(seq)
    bg_ge = tg_ge = dbl_ge = 0
    bg_vals = []
    s = list(seq)
    for _ in range(n_mc):
        rng.shuffle(s)
        b = rep_bg_count(s)
        t = rep_tg_count(s)
        d = double_rate(s)
        bg_vals.append(b)
        if b >= obs_bg:
            bg_ge += 1
        if t >= obs_tg:
            tg_ge += 1
        if d >= obs_dbl:
            dbl_ge += 1
    mu = sum(bg_vals) / len(bg_vals)
    sd = math.sqrt(sum((x - mu) ** 2 for x in bg_vals) / len(bg_vals)) or 1e-9
    z = (obs_bg - mu) / sd
    print(f"  {label:28s} N={len(seq):3d} S={len(set(seq)):3d} IC={ic(seq):.4f} | bg_rep={obs_bg:2d} (exp={mu:4.1f}, z={z:+.2f}, p={bg_ge/n_mc:.4f}) | tg_rep={obs_tg} (p={tg_ge/n_mc:.4f}) | dbl={obs_dbl} (p={dbl_ge/n_mc:.4f})")

toks = [clean(t) for v in SEG.values() for t in v.split()]
print("=== 1. CALIBRATED REPEAT/BIGRAM TEST (REAL vs 5,000 RANDOM SHUFFLES!) ===")
# Hypothesis views
views = {
    "atomic_raw": toks,
    "base_no_diac": [split_bd(t)[0] for t in toks],
    "base_nd_g9": ["9" if split_bd(t)[0] == "g" else split_bd(t)[0] for t in toks],
    "base_nd_Bss": ["ss" if split_bd(t)[0] == "B" else split_bd(t)[0] for t in toks],
    "base_nd_g9_Bss": ["9" if split_bd(t)[0] == "g" else ("ss" if split_bd(t)[0] == "B" else split_bd(t)[0]) for t in toks],
    "base_nd_drop_caret": [split_bd(t)[0] for t in toks if split_bd(t)[1] != "^"],
    "caret_distinct": [split_bd(t)[0] + ("^" if split_bd(t)[1] == "^" else "") for t in toks],
    "caret_is_null_in_num": [split_bd(t)[0] for t in toks if split_bd(t)[0].isdigit() and split_bd(t)[1] != "^"],
    "num_tokens_only": [t for t in toks if split_bd(t)[0].isdigit()],
    "num_tokens_nodiac": [split_bd(t)[0] for t in toks if split_bd(t)[0].isdigit()],
    "num_tokens_caret": [split_bd(t)[0] + ("^" if split_bd(t)[1] == "^" else "") for t in toks if split_bd(t)[0].isdigit()],
    "cap_masked_nodiac": [split_bd(t)[0] if split_bd(t)[0].isdigit() else "W" for t in toks],
    "cap_only_seq": [split_bd(t)[0] for t in toks if not split_bd(t)[0].isdigit()],
}
# Digits-only stream
all_d = "".join(ch for t in toks for ch in (split_bd(t)[0] if split_bd(t)[0].isdigit() else ""))
views["digits_single"] = list(all_d)
views["digits_g9_single"] = list("".join(
    split_bd(t)[0] if split_bd(t)[0].isdigit() else ("9" if split_bd(t)[0] == "g" else "")
    for t in toks
))
# Pairs with cap reset
def cap_reset_pairs(g_as_9=False):
    out = []
    for v in SEG.values():
        cur = []
        for t in v.split():
            b, _ = split_bd(t)
            if b.isdigit() or (g_as_9 and b == "g"):
                cur.append("9" if (g_as_9 and b == "g") else b)
            else:
                if cur:
                    s = "".join(cur)
                    for i in range(0, len(s) - 1, 2):
                        out.append(s[i:i+2])
                    if len(s) % 2 == 1:
                        out.append(s[-1] + "_")
                    cur = []
        if cur:
            s = "".join(cur)
            for i in range(0, len(s) - 1, 2):
                out.append(s[i:i+2])
            if len(s) % 2 == 1:
                out.append(s[-1] + "_")
    return out

views["pairs_cap_reset"] = cap_reset_pairs(False)
views["pairs_cap_reset_g9"] = cap_reset_pairs(True)

# Merge prefixes s/ss/B/G/R/D/A/L/M with next numeric token
def merge_prefix(b_is_ss=False):
    out = []
    for v in SEG.values():
        st = [clean(x) for x in v.split()]
        i = 0
        while i < len(st):
            b, _ = split_bd(st[i])
            if b_is_ss and b == "B":
                b = "ss"
            if b in ("s", "ss", "B", "G", "R", "D", "A", "L", "M") and i + 1 < len(st) and split_bd(st[i+1])[0].isdigit():
                out.append(b + "_" + split_bd(st[i+1])[0])
                i += 2
            else:
                out.append(b)
                i += 1
    return out

views["merged_prefix_nd"] = merge_prefix(False)
views["merged_prefix_nd_Bss"] = merge_prefix(True)

# Test compound where superscript digits 2..7 are split as separate tokens!
def split_super_digits():
    out = []
    for t in toks:
        b, d = split_bd(t)
        out.append(b)
        m = re.match(r"^\^(\d)$", d)
        if m:
            out.append("^" + m.group(1))
        elif d == "^":
            out.append("^")
    return out
views["super_digits_split"] = split_super_digits()

for name, seq in views.items():
    shuf_test(name, seq, n_mc=3000)

print("\n=== 2. PERIODIC IC CHECK (VIGENERE / POLYALPHA / COLUMNAR TEST) ===")
for name in ["base_no_diac", "num_tokens_nodiac", "digits_single", "digits_g9_single"]:
    seq = views[name]
    vals = []
    for p in range(1, 16):
        ics = [ic(seq[i::p]) for i in range(p) if len(seq[i::p]) >= 5]
        vals.append((p, sum(ics) / len(ics)))
    print(f"  {name:20s}: " + " ".join(f"p{p}={v:.3f}" for p, v in vals[:12]))

print("\n=== 3. 2-DIGIT TENS x ONES GRID (base_no_diac, pure 2-digit numbers) ===")
grid = Counter()
for t in toks:
    b, d = split_bd(t)
    if b.isdigit() and len(b) == 2:
        grid[(b[0], b[1])] += 1
rows = sorted(set(r for r, _ in grid))
cols = sorted(set(c for _, c in grid))
print("    " + " ".join(f"{c:>3s}" for c in cols) + "  | SUM")
for r in rows:
    vals = [grid[(r, c)] for c in cols]
    print(f" {r}x " + " ".join(f"{v:3d}" for v in vals) + f"  | {sum(vals):3d}")
print("SUM " + " ".join(f"{sum(grid[(r,c)] for r in rows):3d}" for c in cols))

print("\n=== 4. CARET '^' & DIACRITIC PARITY ON 4K TRANSCRIPTION ===")
c_even = c_odd = 0
caret_single = Counter()
caret_other = Counter()
for t in toks:
    b, d = split_bd(t)
    if d == "^":
        if b.isdigit() and len(b) == 1:
            caret_single[b] += 1
            if int(b) % 2 == 0:
                c_even += 1
            else:
                c_odd += 1
        else:
            caret_other[t] += 1
print(f"  Single-digit '^': EVEN={c_even}, ODD={c_odd} | detail={dict(sorted(caret_single.items()))}")
print(f"  Other '^': {dict(caret_other.most_common())}")
print(f"  Single-digit NO diac: {dict(sorted(Counter(split_bd(t)[0] for t in toks if split_bd(t)[0].isdigit() and len(split_bd(t)[0])==1 and split_bd(t)[1]=='').items()))}")
# Binomial p-value for 27/27 even (or extreme)
p_binom = 2 * (0.5 ** (c_even + c_odd))
print(f"  Exact 2-sided binomial p (even vs odd): {p_binom:.3e}")

print("\n=== 5. TEST IF '^' MARKS DIGIT MODIFIED BY +10/+20/+100 OR SUPPRESSES/CHANGES NEIGHBOR ===")
# Distribution of token IMMEDIATELY BEFORE and AFTER '^'
bef_caret = Counter()
aft_caret = Counter()
for v in SEG.values():
    st = [clean(x) for x in v.split()]
    for i, t in enumerate(st):
        b, d = split_bd(t)
        if d == "^" and b.isdigit() and len(b) == 1:
            bef_caret[split_bd(st[i-1])[0] if i > 0 else "BOS"] += 1
            aft_caret[split_bd(st[i+1])[0] if i+1 < len(st) else "EOS"] += 1
print("  Before single '^':", bef_caret.most_common(12))
print("  After  single '^':", aft_caret.most_common(12))
# Check if digit BEFORE single '^' is mostly 2-digit or 1-digit, digit or letter!
bef_cls = Counter(
    "BOS" if i == 0 else ("NUM2" if split_bd(st[i-1])[0].isdigit() and len(split_bd(st[i-1])[0])==2 else ("NUM1" if split_bd(st[i-1])[0].isdigit() else "SYM"))
    for v in SEG.values() for st in [[clean(x) for x in v.split()]]
    for i, t in enumerate(st) if split_bd(t)[1] == "^" and split_bd(t)[0].isdigit() and len(split_bd(t)[0]) == 1
)
aft_cls = Counter(
    "EOS" if i+1 == len(st) else ("NUM2" if split_bd(st[i+1])[0].isdigit() and len(split_bd(st[i+1])[0])==2 else ("NUM1" if split_bd(st[i+1])[0].isdigit() else "SYM"))
    for v in SEG.values() for st in [[clean(x) for x in v.split()]]
    for i, t in enumerate(st) if split_bd(t)[1] == "^" and split_bd(t)[0].isdigit() and len(split_bd(t)[0]) == 1
)
print("  Class before single '^':", dict(bef_cls))
print("  Class after  single '^':", dict(aft_cls))

print("\n=== 6. MODULO-5 / MODULO-4 / MODULO-8 CHECK (SYLLABARY TEST like binasco1592!) ===")
nums2 = [int(split_bd(t)[0]) for t in toks if split_bd(t)[0].isdigit() and len(split_bd(t)[0]) == 2]
for m in [4, 5, 6, 8, 10]:
    c = Counter(n % m for n in nums2)
    exp = len(nums2) / m
    chi2 = sum((c[i] - exp) ** 2 / exp for i in range(m))
    print(f"  mod {m:2d}: {dict(sorted(c.items()))}  chi2={chi2:.2f}")
# Also check exact range of 2-digit numbers
print("  2-digit min/max:", min(nums2), max(nums2), "| unique:", sorted(set(nums2)))

print("\n=== 7. CHECK EMBEDDED C2, C3, C4 EXACT TOKEN COUNTS & REPEATS WITH C1 ===")
c1_set = set(split_bd(t)[0] for k, v in SEG.items() if k.startswith("C1_") for t in v.split())
for k in ["C2", "C3", "C4"]:
    st = [clean(x) for x in SEG[k].split()]
    sb = [split_bd(x)[0] for x in st]
    shared = sum(1 for x in sb if x in c1_set)
    print(f"  {k}: N={len(st)}  base_in_C1={shared}/{len(st)}  tokens={' '.join(st)}")
