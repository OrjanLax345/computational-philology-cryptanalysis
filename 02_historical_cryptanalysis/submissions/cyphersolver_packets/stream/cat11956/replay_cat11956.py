#!/usr/bin/env python3
"""Deterministic replay of token accounting, codebook overlap, and op-/or- clustering for cat11956.

Reads cat11956_groups.tsv and cat11956_codebooks.tsv directly (stdlib only).
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_tsv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open("r", encoding="utf-8") as f:
        lines = [ln for ln in f if ln.strip() and not ln.lstrip().startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def binom_tail(n: int, k_min: int, p: float) -> float:
    return sum(math.comb(n, k) * (p ** k) * ((1.0 - p) ** (n - k)) for k in range(k_min, n + 1))


def run_replay() -> dict:
    groups = load_tsv("cat11956_groups.tsv")
    cbooks = load_tsv("cat11956_codebooks.tsv")

    cat_counts = dict(sorted(Counter(r["category"] for r in groups).items()))
    cw_rows = [r for r in groups if r["category"] == "CODEWORD"]
    cw_distinct = sorted(set(r["normalized"] for r in cw_rows))
    cw_freqs = dict(sorted(Counter(r["normalized"] for r in cw_rows).items()))

    op_or_occ = [r["normalized"] for r in cw_rows if r["normalized"].startswith(("op", "or"))]
    op_or_dist = sorted(set(op_or_occ))

    m88_hits = sorted(set(r["normalized"] for r in cw_rows if r["moreing_1888"] == "1"))
    m91_hits = sorted(set(r["normalized"] for r in cw_rows if r["moreing_1891"] == "1"))
    m_union = sorted(set(m88_hits) | set(m91_hits))

    top_cb = sorted(cbooks, key=lambda r: (-int(r["exact_hits"]), int(r["uniq_words"])))
    max_single_hits = int(top_cb[0]["exact_hits"]) if top_cb else 0
    max_single_books = [r["codebook_file"] for r in top_cb if int(r["exact_hits"]) == max_single_hits]

    return {
        "total_tokens": len(groups),
        "category_counts": cat_counts,
        "codeword_occurrences": len(cw_rows),
        "codeword_distinct": len(cw_distinct),
        "codeword_list": cw_distinct,
        "repeated_codewords": {k: v for k, v in cw_freqs.items() if v > 1},
        "op_or_occurrences": len(op_or_occ),
        "op_or_distinct": len(op_or_dist),
        "op_or_words": op_or_dist,
        "p_op_or_at_002": float(f"{binom_tail(len(cw_rows), len(op_or_occ), 0.02):.3e}"),
        "p_op_or_at_005": float(f"{binom_tail(len(cw_rows), len(op_or_occ), 0.05):.3e}"),
        "moreing_1888_exact": len(m88_hits),
        "moreing_1891_exact": len(m91_hits),
        "moreing_union_exact": len(m_union),
        "codebooks_tested": len(cbooks),
        "max_single_codebook_hits": max_single_hits,
        "max_single_codebooks": max_single_books,
        "plaintext_recovered": False,
        "verdict": "TRAFFIC_CARD_ONLY",
    }


def main() -> int:
    print(json.dumps(run_replay(), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
