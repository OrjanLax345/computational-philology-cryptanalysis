#!/usr/bin/env python3
"""Deterministic replay script for Catalogue ID 11735 (PT/MPR/AAJA/CX232/0061).

Recomputes token counts, 5-digit group statistics, range-concentration probabilities,
and CX232 companion inventory summaries directly from the shipped TSV files.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import collections
import csv
import itertools
import json
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_tsv(path: Path) -> list[dict[str, str]]:
    lines = [
        ln for ln in path.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    return list(csv.DictReader(lines, delimiter="\t"))


def main() -> int:
    tokens = read_tsv(HERE / "cat11735_tokens.tsv")
    cands = read_tsv(HERE / "cat11735_cx232_candidates.tsv")

    g5 = [r["normalized"] for r in tokens if r["token_type"] == "code_group_5"]
    g3 = [r["normalized"] for r in tokens if r["token_type"] == "num_3"]
    vals = [int(g) for g in g5]
    mn, mx = min(vals), max(vals)

    pos_unique = [len({g[i] for g in g5}) for i in range(5)]
    leading = dict(sorted(collections.Counter(g[0] for g in g5).items()))
    repeats = {k: v for k, v in collections.Counter(g5).items() if v > 1}
    suffix3_repeats = {k: v for k, v in collections.Counter(g[-3:] for g in g5).items() if v > 1}

    # Check 120 digit permutations using exact prefix-concentration score matching escalation_checks.py
    def is_cyclic_rotation(p: tuple[int, ...]) -> bool:
        k_len = len(p)
        return any(all(p[i] == (i + shift) % k_len for i in range(k_len)) for shift in range(k_len))

    def score_perm(p: tuple[int, ...]) -> float:
        weighted = sum((5 - out_pos) * (10 - pos_unique[src_pos]) for out_pos, src_pos in enumerate(p))
        return weighted + (0.05 if is_cyclic_rotation(p) else 0.0)

    def sample_range_prob(w: int, k_n: int, n_tot: int) -> float:
        """Exact discrete P(max - min <= w - 1) for k_n i.i.d. uniform draws from {1..n_tot}."""
        return ((n_tot - w + 1) * (w ** k_n) - (n_tot - w) * ((w - 1) ** k_n)) / (n_tot ** k_n)

    w_span = mx - mn + 1
    id_score = score_perm((0, 1, 2, 3, 4))
    all_perms = list(itertools.permutations(range(5)))
    all_scores = [score_perm(p) for p in all_perms]
    best_p = max(all_perms, key=score_perm)
    best_score = score_perm(best_p)
    mean_s = statistics.mean(all_scores)
    std_s = statistics.pstdev(all_scores)
    z_best = (best_score - mean_s) / std_s if std_s > 0 else 0.0

    # Declared telegraph word count check:
    # 'no608' counts as 2 words ('no' + '608'), 'General-Chefe' counts as 2 words
    word_count_reconciled = len(tokens) + 2

    out = {
        "catalog_id": 11735,
        "tokens_total": len(tokens),
        "word_count_reconciled": word_count_reconciled,
        "code_groups_5digit": g5,
        "count_5digit_groups": len(g5),
        "unique_5digit_groups": len(set(g5)),
        "numeric_tokens_3digit": g3,
        "repeated_groups": repeats,
        "min_5digit": mn,
        "max_5digit": mx,
        "span_inclusive": w_span,
        "mean_5digit": round(statistics.mean(vals), 1),
        "median_5digit": round(statistics.median(vals), 1),
        "leading_digit_counts": leading,
        "pos_unique_counts": pos_unique,
        "suffix_3_repeats": suffix3_repeats,
        "p_sample_range_vs_32k": float(f"{sample_range_prob(w_span, len(g5), 32000):.6e}"),
        "p_sample_range_vs_50k": float(f"{sample_range_prob(w_span, len(g5), 50000):.6e}"),
        "p_sample_range_vs_100k": float(f"{sample_range_prob(w_span, len(g5), 100000):.6e}"),
        "perm120_identity_label": "ABCDE",
        "perm120_identity_score": round(id_score, 2),
        "perm120_best_label": "".join("ABCDE"[i] for i in best_p),
        "perm120_best_score": round(best_score, 2),
        "perm120_z_best": round(z_best, 3),
        "cx232_candidate_rows": len(cands),
        "cx232_palma_rows": sum(1 for r in cands if "palma" in r["category"] or r["category"] == "target"),
        "cx232_unsummarized_rows": sum(1 for r in cands if r["category"] in ("target", "palma_unsummarized", "unsummarized_candidate")),
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
