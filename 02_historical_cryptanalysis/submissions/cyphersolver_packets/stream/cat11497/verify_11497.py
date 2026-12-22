#!/usr/bin/env python3
"""Standalone MIT verifier for catalogue 11497 (TRAFFIC_CARD_ONLY) packet.

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
import replay_11497 as R  # noqa: E402


def main() -> int:
    vj = json.loads((BASE / "verified_11497.json").read_text(encoding="utf-8"))
    stats = R.parse_transcription()

    assert vj["catalogue_id"] == 11497
    assert vj["verdict"] == "TRAFFIC_CARD_ONLY"
    assert vj["method"] == "not solved"
    assert vj["metrics"] == stats
    assert stats["lines"] == 12
    assert stats["total_tokens"] == 51
    assert stats["witness_numeric_overlap"] == []

    # Check codebook_witnesses_11497.tsv hygiene (unique keys, non-empty glosses)
    wlines = [
        ln for ln in (BASE / "codebook_witnesses_11497.tsv").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    rows = list(csv.DictReader(wlines, delimiter="\t"))
    assert len(rows) == 21
    seen = set()
    for r in rows:
        k = r["code"].strip()
        assert k and k not in seen, f"duplicate/empty code {k!r}"
        seen.add(k)
        assert r["gloss"].strip(), f"empty gloss for {k}"

    print("VERIFY_11497: PASS (12 lines, 51 tokens [13 low + 22 4-digit + 5 ^c + 11 q/q^s], 21 witness entries, 0 exact overlap)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
