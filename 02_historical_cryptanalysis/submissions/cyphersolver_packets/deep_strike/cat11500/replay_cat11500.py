#!/usr/bin/env python3
"""Deterministic replay of Cat #11500 structural metrics and companion Ramirez 1876 decryption."""
from __future__ import annotations

import collections
import csv
import json
import math
from pathlib import Path

CIPHERTEXT_TOKENS = [
    33, 18, 44, 28, 71, 4, 98, 28, 7, 71, 4, 28, 20, 38, 8, 33,
    89, 4, 71, 82, 8, 71, 8, 4, 44, 4, 98, 10, 28, 32, 18, 26,
]


def compute_stats(tokens: list[int]) -> dict:
    n = len(tokens)
    cnt = collections.Counter(tokens)
    ic = sum(v * (v - 1) for v in cnt.values()) / (n * (n - 1))

    bigrams = collections.Counter(tuple(tokens[i:i + 2]) for i in range(n - 1))
    rep_bigrams = [
        {"bigram": list(k), "count": v}
        for k, v in sorted(bigrams.items())
        if v > 1
    ]

    units = collections.Counter(x % 10 for x in tokens)
    tens = collections.Counter(x // 10 for x in tokens)
    exp = n / 10.0
    unit_chi2 = sum((units.get(d, 0) - exp) ** 2 / exp for d in range(10))
    tens_chi2 = sum((tens.get(d, 0) - exp) ** 2 / exp for d in range(10))

    pos = collections.defaultdict(list)
    for i, x in enumerate(tokens):
        pos[x].append(i)
    dists = sorted(
        v[i + 1] - v[i]
        for v in pos.values()
        if len(v) > 1
        for i in range(len(v) - 1)
    )
    g = 0
    for d in dists:
        g = math.gcd(g, d)

    return {
        "token_count": n,
        "unique_tokens": len(cnt),
        "min_token": min(tokens),
        "max_token": max(tokens),
        "even_token_count": sum(1 for x in tokens if x % 2 == 0),
        "even_unique_count": sum(1 for x in cnt if x % 2 == 0),
        "odd_unique_tokens": sorted(x for x in cnt if x % 2 == 1),
        "ic": round(ic, 4),
        "repeated_bigrams": rep_bigrams,
        "unit_digit_counts": {str(d): units.get(d, 0) for d in range(10)},
        "unit_digit_chi2_df9": round(unit_chi2, 2),
        "tens_digit_counts": {str(d): tens.get(d, 0) for d in range(10)},
        "tens_digit_chi2_df9": round(tens_chi2, 2),
        "repeat_distances": dists,
        "repeat_distance_gcd": g,
    }


def load_ramirez_tsv(tsv_path: Path) -> tuple[dict[int, str], dict[int, int]]:
    core: dict[int, str] = {}
    counts: dict[int, int] = {}
    with tsv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            code = int(row["code"].strip())
            cnt_val = int(row["count"].strip())
            assert code not in counts, f"Duplicate code {code} in TSV"
            counts[code] = cnt_val
            if row["status"].strip() == "core":
                core[code] = row["plain"].strip()
    return core, counts


def load_ramirez_core_key(tsv_path: Path) -> dict[int, str]:
    core, _ = load_ramirez_tsv(tsv_path)
    return core


def decode_ramirez(tokens: list[int], core: dict[int, str]) -> str:
    return "".join(core.get(x, f"[{x}]") for x in tokens)


def main() -> None:
    here = Path(__file__).resolve().parent
    data = json.loads((here / "cat11500_verified.json").read_text(encoding="utf-8"))

    # 1. Verify Cat #11500 metrics
    stats = compute_stats(data["ciphertext_tokens"])
    assert data["ciphertext_tokens"] == CIPHERTEXT_TOKENS, "Cat #11500 token mismatch"
    assert stats == data["statistics"], f"Stats mismatch:\n{stats}\nvs\n{data['statistics']}"

    # 2. Verify companion Ramirez 1876 key, per-code TSV counts, & deterministic decryption
    core, tsv_counts = load_ramirez_tsv(here / "ramirez1876_key.tsv")
    assert len(core) == 25, f"Expected 25 core Ramirez entries, got {len(core)}"
    ram = data["companion_ramirez_1876"]
    total_toks = 0
    core_hits = 0
    actual_counts: collections.Counter[int] = collections.Counter()
    for tg in ram["telegrams"]:
        toks = tg["tokens"]
        assert len(toks) == tg["token_count"], f"Count mismatch on {tg['id']}"
        dec = decode_ramirez(toks, core)
        assert dec == tg["raw_core_decode"], f"Decode mismatch on {tg['id']}:\n{dec}\nvs\n{tg['raw_core_decode']}"
        total_toks += len(toks)
        core_hits += sum(1 for x in toks if x in core)
        actual_counts.update(toks)

    assert set(tsv_counts.keys()) == set(actual_counts.keys()), "TSV codes != corpus unique codes"
    for code, expected_cnt in tsv_counts.items():
        assert actual_counts[code] > 0, f"Unused TSV code {code}"
        assert expected_cnt == actual_counts[code], (
            f"TSV count mismatch for code {code}: tsv={expected_cnt} != actual={actual_counts[code]}"
        )

    assert total_toks == ram["total_tokens"] == 692
    assert len(actual_counts) == ram["unique_tokens"] == 37
    assert core_hits == ram["core25_coverage_tokens"] == 676

    # 3. Verify 0/6 pencil-gloss agreement between Ramirez core key and Cat #11500
    agreements = 0
    for g in data["contemporary_pencil_glosses"]:
        tok = g["token"]
        if tok in core and core[tok] == g["gloss"]:
            agreements += 1
    assert agreements == 0, f"Unexpected Ramirez/Fuero agreement: {agreements}"

    print(json.dumps({
        "cat11500_stats": stats,
        "ramirez_total_tokens": total_toks,
        "ramirez_core25_coverage": round(core_hits / total_toks, 4),
        "ramirez_vs_fuero_gloss_agreements": agreements,
    }, indent=2))
    print("REPLAY OK: Cat #11500 metrics and all 3 companion Ramirez 1876 decryptions reproduce deterministically.")


if __name__ == "__main__":
    main()
