#!/usr/bin/env python3
"""Deterministic replay for Cat #4535 (7/7) & Cat #4536 p4 (11/11) 100% Full Breaks + pooled cluster #4533/#4534.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def parse_group(num_token: str, layout: str) -> tuple[int, int]:
    if layout == "p_first":
        return int(num_token[:-2]), int(num_token[-2:])
    if layout == "r_first":
        return int(num_token[2:]), int(num_token[:2])
    raise ValueError(f"unsupported layout: {layout}")


def printed_to_nypl_pdf(page: int) -> int:
    if 1 <= page <= 214:
        return page + 17
    if 217 <= page <= 238:
        return page + 19
    raise ValueError(f"page out of 1890 Diccionario Cryptographico bounds: {page}")


def span_exact_p(n: int, span: int, M: int = 1000) -> float:
    if span == 0:
        return M / (M ** n)
    return ((M - span) * ((span + 1) ** n - 2 * (span ** n) + (span - 1) ** n)) / (M ** n)


def binom_tail(k: int, n: int, p: float = 0.1) -> float:
    return sum(math.comb(n, i) * (p ** i) * ((1 - p) ** (n - i)) for i in range(k, n + 1))


def main() -> int:
    with (HERE / "cat4535_4536_decodes.tsv").open(encoding="utf-8") as f:
        dec_rows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    with (HERE / "cat4535_groups.tsv").open(encoding="utf-8") as f:
        grp_rows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))

    assert len(dec_rows) == 18, len(dec_rows)
    assert len(grp_rows) == 63, len(grp_rows)

    cat4535_dec = []
    cat4536_dec = []
    unique_cells = set()
    for r in dec_rows:
        p, row = parse_group(r["num_token"], r["layout"])
        assert p == int(r["dc_page"]), f"page mismatch {r['group_id']}: {p} != {r['dc_page']}"
        assert row == int(r["dc_row"]), f"row mismatch {r['group_id']}: {row} != {r['dc_row']}"
        assert printed_to_nypl_pdf(p) == int(r["pdf_page"]), f"pdf_page mismatch {r['group_id']}"
        unique_cells.add((p, row))
        if r["cat_id"] == "4535":
            cat4535_dec.append(r["reading"])
        elif r["cat_id"] == "4536":
            cat4536_dec.append(r["reading"])

    assert len(cat4535_dec) == 7
    assert len(cat4536_dec) == 11
    assert len(unique_cells) == 17

    s4535 = {(r["dc_page"], r["dc_row"], r["suffix"]) for r in dec_rows if r["cat_id"] == "4535"}
    s4536 = {(r["dc_page"], r["dc_row"], r["suffix"]) for r in dec_rows if r["cat_id"] == "4536"}
    shared = sorted(s4535 & s4536)

    nz5_4534 = [r["num_token"] for r in grp_rows if r["doc_id"] == "cat4534" and len(r["num_token"]) == 5 and not r["num_token"].startswith("0")]
    nz5_p4 = [r["num_token"] for r in grp_rows if r["doc_id"] == "cat4536_p4" and len(r["num_token"]) == 5 and not r["num_token"].startswith("0")]
    d3_1_4534 = sum(1 for t in nz5_4534 if t[2] == "1")
    d3_1_p4 = sum(1 for t in nz5_p4 if t[2] == "1")

    p_4533 = sorted({int(r["num_token"][2:]) for r in grp_rows if r["doc_id"] == "cat4533"})
    p_4534 = sorted({int(r["num_token"][2:]) for r in grp_rows if r["doc_id"] == "cat4534" and len(r["num_token"]) == 5})
    p_4536 = sorted({int(r["num_token"][2:]) for r in grp_rows if r["doc_id"] == "cat4536_p4" and len(r["num_token"]) == 5})

    out = {
        "status": "REPLAY_OK",
        "cat4535_decoded": "7/7",
        "cat4536_p4_decoded": "11/11",
        "total_full_break_groups": len(dec_rows),
        "unique_book_cells": len(unique_cells),
        "shared_cell_and_suffix_4535_p4": [list(x) for x in shared],
        "cat4535_phrase": " ".join(cat4535_dec),
        "cat4536_p4_phrase": " ".join(cat4536_dec),
        "total_pooled_groups": len(grp_rows),
        "d3_eq_1_pooled": f"{d3_1_4534 + d3_1_p4}/{len(nz5_4534) + len(nz5_p4)}",
        "d3_eq_1_bonf50": round(50.0 * binom_tail(d3_1_4534 + d3_1_p4, len(nz5_4534) + len(nz5_p4)), 15),
        "span_4533": {"n": len(p_4533), "min": p_4533[0], "max": p_4533[-1], "span": p_4533[-1] - p_4533[0], "bonf60": round(60.0 * span_exact_p(len(p_4533), p_4533[-1] - p_4533[0]), 9)},
        "span_4534_5d": {"n": len(p_4534), "min": p_4534[0], "max": p_4534[-1], "span": p_4534[-1] - p_4534[0], "bonf60": round(60.0 * span_exact_p(len(p_4534), p_4534[-1] - p_4534[0]), 11)},
        "span_4536_5d": {"n": len(p_4536), "min": p_4536[0], "max": p_4536[-1], "span": p_4536[-1] - p_4536[0], "bonf60": round(60.0 * span_exact_p(len(p_4536), p_4536[-1] - p_4536[0]), 8)},
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
