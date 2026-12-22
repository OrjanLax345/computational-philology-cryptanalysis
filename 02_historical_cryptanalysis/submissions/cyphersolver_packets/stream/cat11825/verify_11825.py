#!/usr/bin/env python3
"""Standalone MIT verifier for catalogue 11825 (MCIE) packet.

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
import replay_11825 as R  # noqa: E402


def main() -> int:
    vj = json.loads((BASE / "verified_11825.json").read_text(encoding="utf-8"))
    res = R.write_outputs(write_files=False)

    assert vj["catalogue_id"] == 11825
    assert vj["key"]["row_key_letters"] == "MCIE"
    assert vj["key"]["row_starts"] == [1, 27, 53, 79]
    assert vj["metrics"]["total_tokens"] == res["total_tokens"] == 372
    assert vj["metrics"]["distinct_codes"] == res["distinct_codes"] == 54
    assert vj["metrics"]["cipher_words_total"] == res["cipher_words_total"] == 72
    assert vj["metrics"]["cipher_words_read"] == res["cipher_words_read"] == 58
    assert vj["metrics"]["cipher_words_holes"] == res["cipher_words_holes"] == 14
    assert vj["strict_decoded"] == res["strict_decoded"]
    assert vj["metrics"]["forward_reencryption_exact"] == "372/372"

    # Verify active key TSV has 54 unique codes, each occurring >= 1 time in transcription
    _, toks = R.load_tokens()
    tok_counts = Counter(toks)
    lines = [
        ln for ln in (BASE / "key_11825.tsv").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    assert len(rows) == 54, f"expected 54 active codes, got {len(rows)}"
    seen = set()
    ge2, s1 = 0, 0
    for row in rows:
        code = int(row["code"])
        assert code not in seen, f"duplicate code {code:02d}"
        seen.add(code)
        actual_cnt = tok_counts[code]
        assert actual_cnt >= 1, f"zero-occurrence code {code:02d}"
        assert actual_cnt == int(row["count"]), f"count mismatch on {code:02d}"
        val, rno = R.mcie_decode(code)
        assert val == row["value"] and str(rno) == row["row"]
        if actual_cnt >= 2:
            ge2 += 1
        else:
            s1 += 1
    assert ge2 == 40 and s1 == 14, f"unexpected split: {ge2}/{s1}"

    # Verify full 100-code table is bijective within each row (26 letters per row, 22 in row 4)
    flines = [
        ln for ln in (BASE / "key_11825_full100.tsv").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    frows = list(csv.DictReader(flines, delimiter="\t"))
    assert len(frows) == 100
    by_row: dict[str, set[str]] = {}
    for row in frows:
        by_row.setdefault(row["row"], set()).add(row["value"])
    assert len(by_row["1"]) == 26
    assert len(by_row["2"]) == 26
    assert len(by_row["3"]) == 26
    assert len(by_row["4"]) == 22

    # Verify word audit TSV matches exact segment count and status tallies
    wlines = [
        ln for ln in (BASE / "word_audit_11825.tsv").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    wrows = list(csv.DictReader(wlines, delimiter="\t"))
    assert len(wrows) == 72
    assert sum(1 for r in wrows if r["status"] == "read") == 58
    assert sum(1 for r in wrows if r["status"] == "hole") == 14

    print("VERIFY_11825: PASS (372 tokens, 54 active codes [40 >=2x + 14 1x], 72 words [58 read / 14 holes], MCIE 4-row table bijective per row)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
