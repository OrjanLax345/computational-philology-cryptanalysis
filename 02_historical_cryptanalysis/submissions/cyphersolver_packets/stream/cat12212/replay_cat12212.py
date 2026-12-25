#!/usr/bin/env python3
"""Reproducible statistical analysis for Catalogue #12212.

Richelieu to the baron du Tour, 1 March 1617 (Avenel VII, no. XXVIII, pp. 355-357;
BnF Francais 20651, f. 101v).

Attribution: Analysis and transcription assisted by Google Gemini (via Google Antigravity).
License: MIT.
"""
import json
import math
import random
import sys
from collections import Counter

CIPHER_NUMS = [
    10, 59, 2, 44, 61, 64, 13, 16, 31, 63, 42, 28, 40, 3, 8, 28, 16, 64, 8,
    30, 47, 4, 10, 28, 13, 16, 38, 44, 19, 10, 13, 54, 13, 47, 11, 8, 64, 4, 13,
    44, 63, 54,
]

FR_FREQ = {
    "E": 0.1471, "A": 0.0764, "I": 0.0753, "S": 0.0795, "N": 0.0710, "R": 0.0669,
    "T": 0.0724, "O": 0.0580, "L": 0.0546, "U": 0.0631, "D": 0.0367, "C": 0.0326,
    "M": 0.0297, "P": 0.0252, "V": 0.0184, "Q": 0.0136, "F": 0.0107, "B": 0.0090,
    "G": 0.0087, "H": 0.0074, "J": 0.0061, "X": 0.0043, "Y": 0.0031, "Z": 0.0013,
    "K": 0.0005, "W": 0.0004,
}


def ic(seq):
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def run_replay():
    n = len(CIPHER_NUMS)
    c = Counter(CIPHER_NUMS)
    uniq = sorted(c.keys())
    obs_ic = ic(CIPHER_NUMS)
    max_gap = max(uniq[i + 1] - uniq[i] - 1 for i in range(len(uniq) - 1))
    even_count = sum(1 for x in CIPHER_NUMS if x % 2 == 0)
    p_even_two = 2.0 * sum(math.comb(n, k) * (0.5 ** n) for k in range(even_count, n + 1))

    # 20,000 Monte Carlo trials (seed=42) vs uniform 2..64 and plain French 1-gram
    rng = random.Random(42)
    trials = 20000
    unif_ge_ic = unif_le_u = unif_ge_gap = 0
    fr_a = list(FR_FREQ.keys())
    fr_w = [FR_FREQ[k] for k in fr_a]
    fr_le_ic = fr_ge_u = 0
    for _ in range(trials):
        s = [rng.randint(2, 64) for _ in range(n)]
        cs = Counter(s)
        su = sorted(cs.keys())
        mg = max((su[i + 1] - su[i] - 1 for i in range(len(su) - 1)), default=0)
        sic = sum(v * (v - 1) for v in cs.values()) / (n * (n - 1))
        if sic >= obs_ic - 1e-12:
            unif_ge_ic += 1
        if len(cs) <= len(uniq):
            unif_le_u += 1
        if mg >= max_gap:
            unif_ge_gap += 1

        fs = rng.choices(fr_a, weights=fr_w, k=n)
        cf = Counter(fs)
        fic = sum(v * (v - 1) for v in cf.values()) / (n * (n - 1))
        if fic <= obs_ic + 1e-12:
            fr_le_ic += 1
        if len(cf) >= len(uniq):
            fr_ge_u += 1

    # Periodic IC p=2..8 with 5,000 shuffles & Bonferroni x7
    periodic = []
    for p in range(2, 9):
        cols = [CIPHER_NUMS[r::p] for r in range(p) if len(CIPHER_NUMS[r::p]) > 1]
        obs_p = sum(ic(col) for col in cols) / len(cols)
        arr = CIPHER_NUMS[:]
        ge = 0
        for _ in range(5000):
            rng.shuffle(arr)
            cs = [arr[r::p] for r in range(p) if len(arr[r::p]) > 1]
            mp = sum(ic(col) for col in cs) / len(cs)
            if mp >= obs_p - 1e-12:
                ge += 1
        rp = ge / 5000.0
        periodic.append({
            "period": p,
            "mean_ic": round(obs_p, 4),
            "perm_p": round(rp, 4),
            "bonferroni_p_x7": round(min(1.0, rp * 7.0), 4),
        })

    # Period-2 even vs odd positions overlap test
    s_ev, s_od = set(CIPHER_NUMS[0::2]), set(CIPHER_NUMS[1::2])
    obs_ov = len(s_ev & s_od)
    le_ov = 0
    arr = CIPHER_NUMS[:]
    for _ in range(20000):
        rng.shuffle(arr)
        if len(set(arr[0::2]) & set(arr[1::2])) <= obs_ov:
            le_ov += 1

    rep_bg = {f"{k[0]}-{k[1]}": v for k, v in Counter(
        (CIPHER_NUMS[i], CIPHER_NUMS[i + 1]) for i in range(n - 1)
    ).items() if v > 1}

    return {
        "length": n,
        "unique_values": len(uniq),
        "min_value": uniq[0],
        "max_value": uniq[-1],
        "sorted_unique": uniq,
        "ic": round(obs_ic, 5),
        "even_count": even_count,
        "odd_count": n - even_count,
        "even_two_sided_binom_p": round(p_even_two, 5),
        "max_interior_gap": max_gap,
        "repeated_bigrams": rep_bg,
        "mc_20k_seed42": {
            "unif_2_64_p_ic_ge": round(unif_ge_ic / trials, 5),
            "unif_2_64_p_uniq_le": round(unif_le_u / trials, 5),
            "unif_2_64_p_gap_ge": round(unif_ge_gap / trials, 5),
            "french_1gram_p_ic_le": round(fr_le_ic / trials, 5),
            "french_1gram_p_uniq_ge": round(fr_ge_u / trials, 5),
        },
        "periodic_ic_p2_to_p8": periodic,
        "p2_vocab_overlap": obs_ov,
        "p2_vocab_overlap_perm_p": round(le_ov / 20000.0, 5),
    }


if __name__ == "__main__":
    r = run_replay()
    if "--json" in sys.argv:
        print(json.dumps(r, indent=2, ensure_ascii=False))
    else:
        print(f"len={r['length']}, unique={r['unique_values']} ({r['min_value']}..{r['max_value']}), IC={r['ic']}")
        print(f"MC 20k vs unif 2..64: p(IC)={r['mc_20k_seed42']['unif_2_64_p_ic_ge']}, p(uniq)={r['mc_20k_seed42']['unif_2_64_p_uniq_le']}, p(gap>=8)={r['mc_20k_seed42']['unif_2_64_p_gap_ge']}")
        print(f"MC 20k vs French 1-gram: p(IC<=)={r['mc_20k_seed42']['french_1gram_p_ic_le']}, p(uniq>=)={r['mc_20k_seed42']['french_1gram_p_uniq_ge']}")
        print(f"Repeated bigrams: {r['repeated_bigrams']} | Even: {r['even_count']}/{r['length']} (two-sided p={r['even_two_sided_binom_p']})")
        print(f"p=2 overlap={r['p2_vocab_overlap']}/22 (perm p={r['p2_vocab_overlap_perm_p']})")
        for row in r["periodic_ic_p2_to_p8"]:
            print(f"  p={row['period']}: IC={row['mean_ic']:.4f}, raw_p={row['perm_p']:.4f}, Bonf_x7={row['bonferroni_p_x7']:.4f}")
