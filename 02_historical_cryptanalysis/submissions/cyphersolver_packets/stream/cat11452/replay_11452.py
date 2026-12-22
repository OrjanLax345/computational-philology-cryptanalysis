#!/usr/bin/env python3
"""Standalone MIT replay script for catalogue 11452 (TRAFFIC_CARD_ONLY).

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent


def load_tsv(name: str) -> list[dict[str, str]]:
    lines = [
        ln for ln in (BASE / name).read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    return list(csv.DictReader(lines, delimiter="\t"))


def ic(seq: list[int]) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def compute_stats() -> dict:
    toks = load_tsv("tokens_11452.tsv")
    freqs = load_tsv("frequencies_11452.tsv")
    flat = [int(r["token"]) for r in toks]
    segs = sorted({r["segment"] for r in toks})
    counts = Counter(flat)

    # Verify frequencies_11452.tsv parity
    assert len(freqs) == len(counts)
    for fr in freqs:
        assert counts[int(fr["token"])] == int(fr["count"])

    return {
        "segments": len(segs),
        "total_tokens": len(flat),
        "unique_tokens": len(counts),
        "min_token": min(flat),
        "max_token": max(flat),
        "contested_stroke_tokens": sum(1 for r in toks if r["alt_reading"].strip()),
        "ic_full": round(ic(flat), 4),
        "ic_units": round(ic([x % 10 for x in flat]), 4),
        "ic_tens": round(ic([x // 10 for x in flat]), 4),
        "row_1_01_26_unique": len({x for x in flat if 1 <= x <= 26}),
        "row_2_27_52_unique": len({x for x in flat if 27 <= x <= 52}),
        "row_3_53_78_unique": len({x for x in flat if 53 <= x <= 78}),
        "row_4_79_99_unique": len({x for x in flat if 79 <= x <= 99}),
        "repeated_bigrams": ["38-84 (S1[1-2], S7[1-2])", "50-57 (S7[5-6], S8[4-5])"],
    }


def main() -> int:
    s = compute_stats()
    print(
        f"REPLAY_11452: {s['segments']} segments, {s['total_tokens']} tokens, "
        f"{s['unique_tokens']} unique ({s['min_token']:02d}..{s['max_token']:02d}), "
        f"IC={s['ic_full']:.4f} (units={s['ic_units']:.4f}, tens={s['ic_tens']:.4f}), "
        f"contested={s['contested_stroke_tokens']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
