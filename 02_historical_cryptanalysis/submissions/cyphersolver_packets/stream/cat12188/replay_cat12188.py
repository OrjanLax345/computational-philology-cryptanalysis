#!/usr/bin/env python3
"""Self-contained replay script for Cat #12188 statistical checks.

MIT License — Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import json
import math
import random
from collections import Counter

# Verbatim 12 comma-separated words transcribed from 5x native-resolution crops of
# AHSEDENA XI/481.4/14609, vol. 19, PDF p. 94. Trailing commas wrap to the next line;
# the three leading "/" characters appearing in some transcripts are line-final commas.
CIPHER_WORDS = [
    ["*", "99", "∧", "10", "33", "17", "70", "×"],          # w1  (line 1)
    ["55", "69"],                                            # w2  (line 1)
    ["53", "35", "72", "11", "42", "92", "34"],              # w3  (line 1)
    ["64", "88", "58", "97", "67", "77", "36"],              # w4  (line 2)
    ["55", "*"],                                             # w5  (line 2)
    ["%", "25", "✗", "48", "73", "×", "88", "89", "34"],     # w6  (line 2)
    ["13", "84", "59", "♁"],                                 # w7  (line 3)
    ["55", "86"],                                            # w8  (line 3)
    ["44", "90", "43", "×", "16", "#", "29"],                # w9  (line 3)
    ["*", "=", "✗", "17", "40", "53"],                       # w10 (line 4)
    ["86", "28", "76", "67"],                                # w11 (line 4)
    ["H", "÷", "φ", "30", "70", "⊙", "♁", "∧", "15", "∩"],   # w12 (line 4)
]


def compute_ic(tokens: list[str]) -> float:
    n = len(tokens)
    if n < 2:
        return 0.0
    counts = Counter(tokens)
    return sum(c * (c - 1) for c in counts.values()) / (n * (n - 1))


def fisher_upper(a: int, b: int, c: int, d: int) -> float:
    n = a + b + c + d
    r1, r2, c1 = a + b, c + d, a + c
    p = 0.0
    for x in range(a, min(r1, c1) + 1):
        z = c1 - x
        if r2 - z < 0:
            continue
        p += (math.comb(r1, x) * math.comb(r2, z)) / math.comb(n, c1)
    return p


def binom_tail(k: int, n: int, p: float) -> float:
    return sum(math.comb(n, i) * (p ** i) * ((1 - p) ** (n - i)) for i in range(k, n + 1))


def compute_stats(words: list[list[str]]) -> dict:
    flat = [t for w in words for t in w]
    counts = Counter(flat)
    nums = [t for t in flat if t.isdigit()]
    syms = [t for t in flat if not t.isdigit()]
    doubles_uniq = sorted(t for t in set(nums) if t[0] == t[1])
    doubles_occ = [t for t in nums if t[0] == t[1]]
    tens = Counter(t[0] for t in nums)
    ones = Counter(t[1] for t in nums)
    chi_tens = sum((tens.get(str(d), 0) - len(nums) / 9) ** 2 / (len(nums) / 9) for d in range(1, 10))
    chi_ones = sum((ones.get(str(d), 0) - len(nums) / 10) ** 2 / (len(nums) / 10) for d in range(10))
    # Analytic exact multiset probability that all 3 two-unit words start with the same token
    n_tok = len(flat)
    tri_ways = sum(math.perm(c, 3) for c in counts.values() if c >= 3)
    p_55_init = tri_ways / math.perm(n_tok, 3)
    # Fisher test for word 12 non-numeric concentration (7/10 vs 13/58)
    p_w12_raw = fisher_upper(7, 3, 13, 45)
    return {
        "total_tokens": len(flat),
        "word_count": len(words),
        "word_lengths": [len(w) for w in words],
        "unique_tokens": len(counts),
        "numeric_tokens": len(nums),
        "unique_numeric": len(set(nums)),
        "symbol_tokens": len(syms),
        "unique_symbols": len(set(syms)),
        "symbol_alphabet": sorted(set(syms)),
        "index_of_coincidence": round(compute_ic(flat), 6),
        "repeated_tokens": dict(sorted((k, v) for k, v in counts.items() if v >= 2)),
        "numeric_min": min(int(x) for x in nums),
        "numeric_max": max(int(x) for x in nums),
        "double_digits_unique": doubles_uniq,
        "double_digits_occurrences": len(doubles_occ),
        "double_digits_binom_p": round(binom_tail(len(doubles_occ), len(nums), 0.10), 6),
        "tens_counts": dict(sorted(tens.items())),
        "ones_counts": dict(sorted(ones.items())),
        "tens_chi2_df8": round(chi_tens, 4),
        "ones_chi2_df9": round(chi_ones, 4),
        "two_letter_word_initial_triple_p_analytic": float(f"{p_55_init:.6e}"),
        "word12_symbols_fisher_p_raw": round(p_w12_raw, 6),
        "word12_symbols_fisher_p_bonf12": round(min(1.0, p_w12_raw * 12), 6),
    }


def main() -> None:
    stats = compute_stats(CIPHER_WORDS)
    # Confirm MC matches analytic triple-start probability
    flat = [t for w in CIPHER_WORDS for t in w]
    rng = random.Random(42)
    hits = 0
    buf = flat[:]
    for _ in range(50000):
        rng.shuffle(buf)
        if buf[8] == buf[24] == buf[39]:
            hits += 1
    stats["two_letter_word_initial_triple_mc_hits_50k"] = hits
    print(json.dumps({"words": CIPHER_WORDS, "statistics": stats}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
