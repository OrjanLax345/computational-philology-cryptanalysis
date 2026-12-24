#!/usr/bin/env python3
"""Deterministic replay of statistical and structural metrics for Cat #11953."""
from __future__ import annotations

import collections
import json
from pathlib import Path

CIPHER_RUNS = [
    [2, 47, 10, 12],
    [28, 55, 15],
    [11, 17],
    [35, 59],
    [45, 3, 6, 2, 28, 63, 3],
    [12, 16],
    [48, 20, 44, 17, 11, 1],
]


def compute_stats(runs: list[list[int]]) -> dict:
    tokens = [x for r in runs for x in r]
    n = len(tokens)
    cnt = collections.Counter(tokens)
    ic = sum(v * (v - 1) for v in cnt.values()) / (n * (n - 1))
    uniq = sorted(cnt.keys())
    adj = [[uniq[i], uniq[i + 1]] for i in range(len(uniq) - 1) if uniq[i + 1] - uniq[i] <= 2]
    freq2 = sorted(k for k, v in cnt.items() if v == 2)
    return {
        "token_count": n,
        "run_count": len(runs),
        "run_lengths": [len(r) for r in runs],
        "unique_tokens": len(uniq),
        "min_token": min(uniq),
        "max_token": max(uniq),
        "ic": round(ic, 4),
        "tokens_freq_2": freq2,
        "adjacent_pairs_diff_le_2": adj,
        "adjacent_pair_count": len(adj),
    }


def main() -> None:
    here = Path(__file__).resolve().parent
    data = json.loads((here / "cat11953_verified.json").read_text(encoding="utf-8"))
    assert data["cipher_runs"] == CIPHER_RUNS
    flat = [x for r in CIPHER_RUNS for x in r]
    assert data["ciphertext_tokens"] == flat
    stats = compute_stats(data["cipher_runs"])
    print(json.dumps(stats, indent=2))
    assert stats == data["statistics"], f"Stats mismatch:\n{stats}\nvs\n{data['statistics']}"
    print("REPLAY OK: all Cat #11953 statistics reproduce exactly.")


if __name__ == "__main__":
    main()
