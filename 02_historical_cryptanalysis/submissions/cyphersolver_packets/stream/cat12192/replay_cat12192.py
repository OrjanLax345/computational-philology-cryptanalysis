#!/usr/bin/env python3
"""Self-contained replay script for Cat #12192 statistical checks.

MIT License — Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import json
import random
from collections import Counter

# Verbatim cipher-symbol stream from AHSEDENA XI/481.4/11636, PDF p. 331 (folio 271),
# excluding the leading prefix "O."/"C." and trailing clear-text conjunction "y".
# Paleographic note: the 4 occurrences of "q" share an identical left-crossing tail loop
# (reading "q" or possibly "g", consistent throughout). Every "5" has a flat separate
# top bar distinct from the curved "3" (matched against "3" in header "el 3 de").
LINE_1_TOKENS = ["o", "y", "1", "5", "l", "2", "8", "z", "y", "p", "s", "l", "p", "ñ"]
LINE_2_TOKENS = ["y", "1", "5", "y", "7", "ñ", "o", "s", "l", "t", "m", "y", "q", "x", "d", "q"]
LINE_3_TOKENS = ["d", "y", "7", "3", "8", "1", "p", "s", "l", "e", "4", "5", "q", "x", "3", "2", "q", "ñ"]
CIPHERTEXT_TOKENS = LINE_1_TOKENS + LINE_2_TOKENS + LINE_3_TOKENS

RAW_DIGIT_RUNS = ["15", "28", "15", "7", "7381", "45", "32"]
AB37 = "abcdefghijklmnñopqrstuvwxyz0123456789"


def compute_ic(tokens: list[str]) -> float:
    n = len(tokens)
    if n < 2:
        return 0.0
    counts = Counter(tokens)
    return sum(c * (c - 1) for c in counts.values()) / (n * (n - 1))


def compute_stats(tokens: list[str]) -> dict:
    counts = Counter(tokens)
    letters = [t for t in tokens if not t.isdigit()]
    digits = [t for t in tokens if t.isdigit()]
    bigrams = Counter(" ".join(tokens[i:i + 2]) for i in range(len(tokens) - 1))
    trigrams = Counter(" ".join(tokens[i:i + 3]) for i in range(len(tokens) - 2))
    trans = Counter((a.isdigit(), b.isdigit()) for a, b in zip(tokens, tokens[1:]))
    return {
        "total_tokens": len(tokens),
        "unique_symbols": len(counts),
        "letter_count": len(letters),
        "unique_letters": len(set(letters)),
        "digit_count": len(digits),
        "unique_digits": len(set(digits)),
        "index_of_coincidence": round(compute_ic(tokens), 6),
        "letter_subset_ic": round(compute_ic(letters), 6),
        "digit_subset_ic": round(compute_ic(digits), 6),
        "symbol_frequencies": dict(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))),
        "repeated_bigrams": dict(sorted((k, v) for k, v in bigrams.items() if v > 1)),
        "repeated_trigrams": dict(sorted((k, v) for k, v in trigrams.items() if v > 1)),
        "transitions": {
            "letter_to_letter": trans[(False, False)],
            "letter_to_digit": trans[(False, True)],
            "digit_to_letter": trans[(True, False)],
            "digit_to_digit": trans[(True, True)],
        },
        "present_digits": sorted(set(digits)),
        "missing_digits": [d for d in "0123456789" if d not in set(digits)],
        "present_letters": sorted(set(letters)),
    }


def period_ic_test(tokens: list[str], min_p: int = 2, max_p: int = 12, trials: int = 2000, seed: int = 123) -> dict:
    def mean_col_ic(seq: list[str], p: int) -> float:
        ics = []
        for k in range(p):
            col = seq[k::p]
            if len(col) > 1:
                ics.append(compute_ic(col))
        return sum(ics) / len(ics) if ics else 0.0

    obs = {p: mean_col_ic(tokens, p) for p in range(min_p, max_p + 1)}
    max_p_val = max(obs, key=obs.get)
    max_obs = obs[max_p_val]

    rng = random.Random(seed)
    exceed_raw = {p: 0 for p in range(min_p, max_p + 1)}
    exceed_max = 0
    buf = tokens[:]
    for _ in range(trials):
        rng.shuffle(buf)
        mx = 0.0
        for p in range(min_p, max_p + 1):
            v = mean_col_ic(buf, p)
            if v >= obs[p]:
                exceed_raw[p] += 1
            if v > mx:
                mx = v
        if mx >= max_obs:
            exceed_max += 1

    return {
        "trials": trials,
        "seed": seed,
        "periods_tested": [min_p, max_p],
        "max_period": max_p_val,
        "max_period_ic": round(max_obs, 4),
        "p_look_elsewhere": round(exceed_max / trials, 4),
        "by_period": {
            str(p): {"obs_ic": round(obs[p], 4), "p_raw": round(exceed_raw[p] / trials, 4)}
            for p in range(min_p, max_p + 1)
        },
    }


def main() -> None:
    stats = compute_stats(CIPHERTEXT_TOKENS)
    pic = period_ic_test(CIPHERTEXT_TOKENS)
    print(json.dumps({"ciphertext": " ".join(CIPHERTEXT_TOKENS), "statistics": stats, "period_ic_test": pic}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
