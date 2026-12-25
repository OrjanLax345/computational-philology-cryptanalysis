#!/usr/bin/env python3
"""Deterministic stdlib-only replay for Cat #4534 (10427.065) & Cat #4533 (10415.037) traffic card & negative audit.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def span_exact_p(n: int, span: int, M: int = 1000) -> float:
    if span == 0:
        return M / (M ** n)
    return ((M - span) * ((span + 1) ** n - 2 * (span ** n) + (span - 1) ** n)) / (M ** n)


def binom_tail(k: int, n: int, p: float = 0.1) -> float:
    return sum(math.comb(n, i) * (p ** i) * ((1 - p) ** (n - i)) for i in range(k, n + 1))


def prob_at_most_k_distinct(n: int, k: int, d: int = 10) -> float:
    def surj(nv: int, j: int) -> int:
        return sum(((-1) ** (j - i)) * math.comb(j, i) * (i ** nv) for i in range(j + 1))
    return sum(math.comb(d, j) * surj(n, j) for j in range(1, k + 1)) / (d ** n)


def main() -> int:
    with (HERE / "cat4534_4533_groups.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    assert len(rows) == 38, f"expected 38 total tokens, got {len(rows)}"

    r34 = [r for r in rows if r["cat_id"] == "4534"]
    r33 = [r for r in rows if r["cat_id"] == "4533"]
    assert len(r34) == 23, len(r34)
    assert len(r33) == 15, len(r33)

    for r in rows:
        tok = r["num_token"]
        assert tok.isdigit() and len(tok) in (4, 5), f"bad token {r['group_id']}: {tok}"
        assert r["d1d2"] == tok[:2], f"d1d2 mismatch {r['group_id']}"
        assert r["d3d4d5"] == tok[2:], f"d3d4d5 mismatch {r['group_id']}"

    toks_34 = [r["num_token"] for r in r34]
    toks_33 = [r["num_token"] for r in r33]
    assert len(set(toks_34)) == 20
    assert len(set(toks_33)) == 12

    p34_all = sorted({int(t[2:]) for t in toks_34})
    p34_5d = sorted({int(t[2:]) for t in toks_34 if len(t) == 5})
    nz5_34 = [t for t in toks_34 if len(t) == 5 and not t.startswith("0")]
    d3_1_34 = sum(1 for t in nz5_34 if t[2] == "1")
    assert d3_1_34 == 10 and len(nz5_34) == 12
    assert p34_all[0] == 15 and p34_all[-1] == 249
    assert p34_5d[0] == 97 and p34_5d[-1] == 249

    p33_all = sorted({int(t[2:]) for t in toks_33})
    assert len(p33_all) == 10 and p33_all[0] == 214 and p33_all[-1] == 404
    assert sorted({str(v)[-1] for v in p33_all}) == ["0", "4", "5", "7"]
    assert toks_33[0:3] == ["38220", "00277", "41390"] == toks_33[4:7]

    # Repeat distance parity check on #4534 (codegroups only vs with clear words)
    pos34 = {}
    for idx, t in enumerate(toks_34, start=1):
        pos34.setdefault(t, []).append(idx)
    deltas = {t: idxs[1] - idxs[0] for t, idxs in pos34.items() if len(idxs) > 1}
    assert deltas == {"02240": 12, "2120": 4, "02249": 6}, deltas

    out = {
        "status": "REPLAY_OK",
        "cat4534_tokens": len(toks_34),
        "cat4534_distinct": len(set(toks_34)),
        "cat4534_d3d4d5_all_span_p": round(span_exact_p(len(p34_all), 234, 1000), 15),
        "cat4534_d3_eq_1_bonf50": round(min(1.0, 50.0 * binom_tail(10, 12, 0.1)), 12),
        "cat4533_tokens": len(toks_33),
        "cat4533_distinct": len(set(toks_33)),
        "cat4533_d3d4d5_span_bonf60": round(min(1.0, 60.0 * span_exact_p(10, 190, 1000)), 12),
        "cat4533_d5_at_most_4_bonf5": round(min(1.0, 5.0 * prob_at_most_k_distinct(10, 4, 10)), 6),
    }
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
