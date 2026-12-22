#!/usr/bin/env python3
"""Reproducible replay script for catalogue #11498 (AHSEDENA XI/481.4/11826 p.108).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    data = json.loads((HERE / "verified_11498.json").read_text(encoding="utf-8"))
    toks = data["encoded_tokens"]
    m = data["metrics"]

    assert len(toks) == m["encoded_tokens_total"]
    assert len({t["norm"] for t in toks}) == m["distinct_normalized_tokens"]
    assert sum(1 for t in toks if t["tier"] == "word_4digit") == m["tier_word_4digit_occ"]
    assert len({t["norm"] for t in toks if t["tier"] == "word_4digit"}) == m["tier_word_4digit_distinct"]
    assert sum(1 for t in toks if t["tier"] == "low_numeric") == m["tier_low_numeric_occ"]
    assert len({t["norm"] for t in toks if t["tier"] == "low_numeric"}) == m["tier_low_numeric_distinct"]
    assert sum(1 for t in toks if t["tier"] == "grammar_c") == m["tier_grammar_c_occ"]
    assert sum(1 for t in toks if t["tier"] == "grammar_qs") == m["tier_grammar_qs_occ"]
    assert sum(1 for t in toks if t["uncertain"]) == m["uncertain_digits_count"]

    tsv_lines = [
        ln for ln in (HERE / "low_tier_crosswalk_11498.tsv").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    rows = list(csv.DictReader(tsv_lines, delimiter="\t"))
    assert len(rows) == m["crosswalk_tsv_rows"]
    tmap = {r["code"] for r in rows}
    for norm in {t["norm"] for t in toks}:
        assert norm in tmap, f"Missing token in TSV: {norm}"

    print(f"REPLAY OK: cat #11498 | {len(toks)} tokens ({m['distinct_normalized_tokens']} distinct) | "
          f"4-digit={m['tier_word_4digit_occ']}, low={m['tier_low_numeric_occ']}, "
          f"c={m['tier_grammar_c_occ']}, qs={m['tier_grammar_qs_occ']} | "
          f"cross-doc low-tier overlaps={m['cross_doc_low_tier_overlaps']} | exact 4-digit witness overlap={m['exact_witness_overlap_count']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
