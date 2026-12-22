#!/usr/bin/env python3
"""Reproducible token parser and structural audit for catalogue 11497 (traffic card).

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
TRANS_PATH = BASE / "transcription_11497.txt"
WITNESS_TSV = BASE / "codebook_witnesses_11497.tsv"

TOK_RE = re.compile(r"\[([^\]]+)\]")


def parse_transcription() -> dict:
    tokens: list[str] = []
    lines: list[dict] = []
    for raw in TRANS_PATH.read_text(encoding="utf-8").splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        lid, body = raw.split(" ", 1)
        ltoks = TOK_RE.findall(body)
        tokens.extend(ltoks)
        lines.append({"line": lid, "raw": body, "tokens": ltoks})

    norm = [t.rstrip("?") for t in tokens]
    low_num = [t for t in norm if t.isdigit() and int(t) < 1000]
    word_4d = [t for t in norm if t.isdigit() and int(t) >= 1000]
    gram_c = [t for t in norm if "^c" in t]
    gram_q = [t for t in norm if t in ("q", "q^s")]
    uncertain = [t for t in tokens if "?" in t]

    assert len(low_num) + len(word_4d) + len(gram_c) + len(gram_q) == len(tokens)

    # Check exact word-code overlap against sibling Rosetta-stone witness TSV
    wlines = [
        ln for ln in WITNESS_TSV.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    wrows = list(csv.DictReader(wlines, delimiter="\t"))
    w_codes = {r["code"] for r in wrows if r["tier"] in ("word_4digit", "low_numeric")}
    num_set = set(low_num) | set(word_4d)
    overlaps = sorted(num_set & w_codes)

    return {
        "lines": len(lines),
        "total_tokens": len(tokens),
        "distinct_normalized_tokens": len(set(norm)),
        "tier_low_numeric_lt1000": len(low_num),
        "tier_low_numeric_distinct": len(set(low_num)),
        "tier_word_4digit_ge1000": len(word_4d),
        "tier_word_4digit_distinct": len(set(word_4d)),
        "tier_grammar_c": len(gram_c),
        "tier_grammar_c_distinct": len(set(gram_c)),
        "tier_grammar_q_qs": len(gram_q),
        "uncertain_5_or_8_count": len(uncertain),
        "witness_rows": len(wrows),
        "witness_numeric_overlap": overlaps,
        "top_tokens": [[k, v] for k, v in Counter(norm).most_common(12)],
    }


def main() -> int:
    res = parse_transcription()
    print(f"LINES: {res['lines']}")
    print(f"TOKENS: {res['total_tokens']} ({res['distinct_normalized_tokens']} distinct normalized)")
    print(f"  low_numeric (<1000): {res['tier_low_numeric_lt1000']} ({res['tier_low_numeric_distinct']} distinct)")
    print(f"  word_4digit (>=1000): {res['tier_word_4digit_ge1000']} ({res['tier_word_4digit_distinct']} distinct)")
    print(f"  grammar (^c): {res['tier_grammar_c']} ({res['tier_grammar_c_distinct']} distinct)")
    print(f"  grammar (q/q^s): {res['tier_grammar_q_qs']}")
    print(f"  uncertain (?): {res['uncertain_5_or_8_count']}")
    print(f"WITNESSES: {res['witness_rows']} entries; numeric overlap with p.107 = {res['witness_numeric_overlap']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
