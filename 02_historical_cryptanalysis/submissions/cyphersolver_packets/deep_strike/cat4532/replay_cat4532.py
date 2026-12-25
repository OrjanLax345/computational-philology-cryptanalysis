#!/usr/bin/env python3
"""Deterministic replay for Cat #4532 (23/23), Cat #4536 p3 (6/7 + 1 literal), and 1932 10426.097 (2/2).

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def printed_to_nypl_pdf(page: int) -> int:
    if 1 <= page <= 214:
        return page + 17
    if 217 <= page <= 238:
        return page + 19
    raise ValueError(f"page out of bounds: {page}")


def decode_1934_rule(token: str) -> tuple[int, int]:
    """Invert code = rev(row) || (rev(page) + 11)."""
    row = int(token[1] + token[0])
    ps = token[2:]
    v = int(ps) - 11
    assert v >= 0, f"negative page after -11: {token}"
    if len(ps) == 3 and (v >= 100 or ps.startswith("0")):
        vs = f"{v:03d}"
    else:
        vs = f"{v:02d}"
    page = int(vs[::-1])
    return page, row


def decode_1935_p3_blunder_rule(token: str) -> tuple[int, int]:
    """Invert code = rev(row) || rev(page + 11)."""
    row = int(token[1] + token[0])
    ps = token[2:]
    page = int(ps[::-1]) - 11
    return page, row


def decode_1932_rule(token: str) -> tuple[int, int]:
    """Invert code = r_units || (page + 100) || r_tens."""
    assert len(token) == 5
    row = int(token[4] + token[0])
    page = int(token[1:4]) - 100
    return page, row


def main() -> int:
    with (HERE / "cat4532_decodes.tsv").open(encoding="utf-8") as f:
        r32 = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    assert len(r32) == 23, len(r32)

    exact_32 = 0
    slip_32 = 0
    cells_32 = set()
    for r in r32:
        p, row = decode_1934_rule(r["effective_token"])
        assert p == int(r["dc_page"]), f"{r['group_id']}: {p} != {r['dc_page']}"
        assert row == int(r["dc_row"]), f"{r['group_id']}: {row} != {r['dc_row']}"
        assert printed_to_nypl_pdf(p) == int(r["pdf_page"]), f"{r['group_id']}: pdf_page"
        cells_32.add((p, row))
        if r["status"] == "exact":
            assert r["raw_token"] == r["effective_token"]
            exact_32 += 1
        else:
            slip_32 += 1
    assert exact_32 == 22 and slip_32 == 1

    with (HERE / "cat4536_p3_decodes.tsv").open(encoding="utf-8") as f:
        r36 = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    assert len(r36) == 7, len(r36)
    p3_context_ok = 0
    for r in r36:
        p, row = decode_1935_p3_blunder_rule(r["raw_token"])
        assert p == int(r["dc_page"]), f"{r['group_id']}: {p} != {r['dc_page']}"
        assert row == int(r["dc_row"]), f"{r['group_id']}: {row} != {r['dc_row']}"
        assert printed_to_nypl_pdf(p) == int(r["pdf_page"]), f"{r['group_id']}: pdf_page"
        if r["status"] == "exact_rev_of_p_plus_11":
            p3_context_ok += 1
    assert p3_context_ok == 6

    # Verify 1932 rule on uncatalogued 10426.097 (Accuso a recepcao nota 1200)
    assert decode_1932_rule("91035") == (3, 59)
    assert decode_1932_rule("72516") == (151, 67)
    # Verify 1932 Rosetta Stone 10426.098 (Bolama, Avisar, Familia, Estaremos, Meio-dia)
    assert decode_1932_rule("53201") == (220, 15)
    assert decode_1932_rule("61255") == (25, 56)

    out = {
        "status": "REPLAY_OK",
        "cat4532_exact": exact_32,
        "cat4532_documented_slip": slip_32,
        "cat4532_total": len(r32),
        "cat4532_unique_cells": len(cells_32),
        "cat4536_p3_context_resolved": f"{p3_context_ok}/{len(r36)}",
        "uncat_10426_097_verified": "2/2",
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
