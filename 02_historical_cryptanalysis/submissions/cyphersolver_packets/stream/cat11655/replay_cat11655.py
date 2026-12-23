#!/usr/bin/env python3
"""Deterministic replay and structural verification for cat11655 (pc_hcp_181).

Recomputes every count, IC, Kasiski distance, step-1 bigram statistic,
periodic IC profile, and fixed-seed permutation p-value directly from
cat11655_groups.tsv and cross-checks against cat11655_verified.json.
Stdlib-only; runs standalone without external corpora or images.

MIT License: Copyright (c) 2026.
"""
from __future__ import annotations

import csv
import json
import math
import random
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def calc_ic(seq: str) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    counts = Counter(seq)
    return sum(v * (v - 1) for v in counts.values()) / (n * (n - 1))


def periodic_ic(seq: str, period: int) -> float:
    vals = []
    for k in range(period):
        sub = seq[k::period]
        if len(sub) >= 2:
            vals.append(calc_ic(sub))
    return sum(vals) / len(vals) if vals else 0.0


def load_cipher_tokens(tsv_path: Path) -> list[str]:
    tokens: list[str] = []
    with tsv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            if row["is_cipher"].strip() == "1":
                tokens.append(row["canonical_ascii"].strip())
    return tokens


def main() -> int:
    tsv_path = HERE / "cat11655_groups.tsv"
    json_path = HERE / "cat11655_verified.json"
    tokens = load_cipher_tokens(tsv_path)
    verified = json.loads(json_path.read_text(encoding="utf-8"))
    st = verified["statistics"]

    full = "".join(tokens)
    alpha = "".join(c for c in full if c.isalpha())
    digits = [c for c in full if c.isdigit()]
    uniq = sorted(set(full))
    uniq_alpha = "".join(c for c in uniq if c.isalpha())
    missing_alpha = "".join(c for c in "abcdefghijklmnopqrstuvwxyz" if c not in uniq_alpha)

    assert tokens == verified["transcription"]["cipher_tokens"], "token mismatch"
    assert full == verified["transcription"]["cipher_stream_canonical"], "stream mismatch"
    assert len(tokens) == st["cipher_token_count"] == 12
    assert [len(t) for t in tokens] == st["cipher_token_lengths"]
    assert len(full) == st["total_chars"] == 47
    assert len(alpha) == st["alpha_chars"] == 41
    assert len(digits) == st["digit_chars"] == 6
    assert len(uniq) == st["unique_symbols"] == 24
    assert uniq_alpha == st["present_alpha"]
    assert missing_alpha == st["missing_alpha"]
    assert dict(Counter(full)) == st["symbol_counts"]

    ic_full = round(calc_ic(full), 6)
    ic_alpha = round(calc_ic(alpha), 6)
    assert abs(ic_full - st["ic_full_47"]) < 1e-5, f"{ic_full} vs {st['ic_full_47']}"
    assert abs(ic_alpha - st["ic_alpha_41"]) < 1e-5, f"{ic_alpha} vs {st['ic_alpha_41']}"

    iso_count = sum(1 for t in tokens if len(set(t)) == len(t))
    assert iso_count == st["isogram_tokens"] == 12

    plus_one = []
    minus_one = []
    tot_bg = 0
    for t in tokens:
        for a, b in zip(t, t[1:]):
            if a.isalpha() and b.isalpha():
                tot_bg += 1
                d = (ord(b) - ord(a)) % 26
                if d == 1:
                    plus_one.append(a + b)
                elif d == 25:
                    minus_one.append(a + b)
    assert tot_bg == st["alpha_bigrams_within_words"] == 28
    assert plus_one == st["plus_one_alpha_bigrams"]
    assert len(minus_one) == st["minus_one_count"] == 0

    lam = tot_bg / 26.0
    poisson_p = 1.0 - sum(math.exp(-lam) * (lam ** k) / math.factorial(k) for k in range(5))
    assert abs(poisson_p - st["poisson_p_ge5_plus_one"]) < 1e-4

    # Digit clustering probabilities (all 6 / 4 independent digits in {13guf, 13g4h5} = 11/47 chars)
    assert abs((11 / 47) ** 6 - st["digit_clustering_prob_6_of_6_in_11_of_47"]) < 1e-5
    assert abs((11 / 47) ** 4 - st["digit_clustering_prob_4_of_4_in_11_of_47"]) < 1e-4

    # Kasiski positions
    for pat, info in st["kasiski_repeats"].items():
        pos = [i for i in range(len(full) - len(pat) + 1) if full[i:i + len(pat)] == pat]
        diffs = [pos[i + 1] - pos[i] for i in range(len(pos) - 1)]
        mod6 = [p % 6 for p in pos]
        assert pos == info["positions"], f"Kasiski {pat}: {pos} vs {info['positions']}"
        assert diffs == info["diffs"]
        assert mod6 == info["mod6"]

    # Periodic IC
    for p_str, exp_ic in st["periodic_ic_full_47"].items():
        obs = round(periodic_ic(full, int(p_str)), 4)
        assert abs(obs - exp_ic) < 5e-4, f"p={p_str}: {obs} vs {exp_ic}"

    # Fixed-seed permutation test for period-6 IC
    rng = random.Random(42)
    obs6 = periodic_ic(full, 6)
    arr = list(full)
    hits = 0
    trials = 10000
    for _ in range(trials):
        rng.shuffle(arr)
        if periodic_ic("".join(arr), 6) >= obs6:
            hits += 1
    pval6 = hits / trials
    assert abs(pval6 - st["permutation_p_value_p6_ic"]) < 1e-4, f"p6 perm mismatch: {pval6} vs {st['permutation_p_value_p6_ic']}"

    # Quick deterministic negative check: all 25 Caesar shifts & Atbash preserve IC = 0.0287
    for s in range(1, 26):
        shifted = "".join(chr(97 + (ord(c) - 97 + s) % 26) for c in alpha)
        assert abs(calc_ic(shifted) - calc_ic(alpha)) < 1e-12
    atb = "".join(chr(97 + (25 - (ord(c) - 97))) for c in alpha)
    assert abs(calc_ic(atb) - calc_ic(alpha)) < 1e-12

    print(
        f"REPLAY PASS: cat11655 tokens={len(tokens)} N={len(full)} unique={len(uniq)} "
        f"IC={ic_full:.6f} alpha_IC={ic_alpha:.6f} p6_IC={obs6:.4f} (perm_10k_p={pval6:.4f}) "
        f"plus1={len(plus_one)}/28 (poisson_p={poisson_p:.5f}) verdict={verified['verdict']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
