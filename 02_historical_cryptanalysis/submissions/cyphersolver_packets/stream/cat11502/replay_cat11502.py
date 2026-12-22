#!/usr/bin/env python3
"""Standalone MIT replay diagnostics for Catalogue #11502 (AHSEDENA exp. 9924, p. 107).

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def ic(seq: list[int]) -> float:
    c = Counter(seq)
    n = len(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1)) if n > 1 else 0.0


def main() -> int:
    data = json.loads((HERE / "cat11502_verified.json").read_text(encoding="utf-8"))
    toks = [int(t["raw_code"]) for t in data["tokens"]]
    st = data["statistics"]
    assert len(toks) == st["token_count"] == 72
    assert len(set(toks)) == st["distinct_codes"] == 36
    assert min(toks) == st["min_code"] == 12
    assert max(toks) == st["max_code"] == 99
    assert round(ic(toks), 4) == st["ic_raw"]
    assert all(x // 10 != 6 for x in toks), "6x decade unexpectedly present"

    c1 = [int(x) for x in data["segments"]["c1"]]
    c2 = [int(x) for x in data["segments"]["c2"]]
    assert len(c1) == 13 and len(set(c1)) == 13
    assert len(c2) == 7 and len(set(c2)) == 7

    for m, exp in st["mod_m_ic"].items():
        got = round(ic([x % int(m) for x in toks]), 4)
        assert got == exp, f"mod {m} IC mismatch: {got} != {exp}"

    print(f"REPLAY_OK: 72 tokens, 36 unique, IC={ic(toks):.4f}, 6x absent, c1=13/13 uniq, c2=7/7 uniq (TRAFFIC_CARD_ONLY).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
