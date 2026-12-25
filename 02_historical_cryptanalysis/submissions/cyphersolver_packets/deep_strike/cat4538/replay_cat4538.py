#!/usr/bin/env python3
"""Deterministic replay for Cat #4538 (Casa Comum 07218.135, Afonso Costa to Maria Emilia, 27 March 1921).

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import collections
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def printed_to_nypl_pdf(page: int) -> int:
    if 1 <= page <= 214:
        return page + 17
    if 217 <= page <= 238:
        return page + 19
    raise ValueError(f"dc_page out of bounds: {page}")


def decode_nossa_cifra(token: str) -> tuple[str, int, int, int]:
    """Invert Afonso Costa's 'nossa cifra' on the 1890 Diccionario Cryptographico.

    Given 5-digit group d0 d1 d2 d3 d4:
      label = 100*d0 + 10*d2 + d4
      row   = 10*d1 + d3
      Part 1 (white pages 1..214):       label = 957 - 3 * dc_page  (label % 3 == 0)
      Part 2 (yellow geo pages 217..238): label = 826 - 3 * dc_page  (label % 3 == 1)
    """
    assert len(token) == 5 and token.isdigit(), f"bad token: {token!r}"
    d = [int(c) for c in token]
    label = 100 * d[0] + 10 * d[2] + d[4]
    row = 10 * d[1] + d[3]
    rem = label % 3
    if rem == 0:
        dc_page = (957 - label) // 3
        assert 1 <= dc_page <= 214, f"part1 out of range: {token} -> {dc_page}"
        return "part1", label, dc_page, row
    if rem == 1:
        dc_page = (826 - label) // 3
        assert 217 <= dc_page <= 238, f"part2 out of range: {token} -> {dc_page}"
        return "part2_geo", label, dc_page, row
    raise ValueError(f"unsupported label residue mod 3 == {rem}: {token}")


def encode_nossa_cifra(dc_page: int, row: int) -> str:
    """Forward encoder verifying round-trip bijectivity."""
    assert 0 <= row <= 99
    if 1 <= dc_page <= 214:
        label = 957 - 3 * dc_page
    elif 217 <= dc_page <= 238:
        label = 826 - 3 * dc_page
    else:
        raise ValueError(f"dc_page out of bounds: {dc_page}")
    ls = f"{label:03d}"
    rs = f"{row:02d}"
    return ls[0] + rs[0] + ls[1] + rs[1] + ls[2]


def main() -> int:
    with (HERE / "cat4538_decodes.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    assert len(rows) == 42, f"expected 42 rows, got {len(rows)}"

    exact_occ = 0
    slip_occ = 0
    part1_occ = 0
    part2_occ = 0
    raw_counts: collections.Counter[str] = collections.Counter()
    eff_counts: collections.Counter[str] = collections.Counter()

    for r in rows:
        raw_tok = r["raw_token"]
        eff_tok = r["effective_token"]
        raw_counts[raw_tok] += 1
        eff_counts[eff_tok] += 1

        # Verify raw token also decodes cleanly under the rule (even for slips, confirming same page!)
        raw_part, raw_lbl, raw_p, raw_row = decode_nossa_cifra(raw_tok)
        part, lbl, dc_p, dc_row = decode_nossa_cifra(eff_tok)
        assert encode_nossa_cifra(dc_p, dc_row) == eff_tok, f"round-trip failed: {eff_tok}"
        assert encode_nossa_cifra(raw_p, raw_row) == raw_tok, f"raw round-trip failed: {raw_tok}"
        assert part == r["part"], f"{r['occ_id']}: part mismatch"
        assert lbl == int(r["label"]), f"{r['occ_id']}: label mismatch"
        assert dc_p == int(r["dc_page"]), f"{r['occ_id']}: dc_page mismatch"
        assert dc_row == int(r["dc_row"]), f"{r['occ_id']}: dc_row mismatch"
        assert printed_to_nypl_pdf(dc_p) == int(r["pdf_page"]), f"{r['occ_id']}: pdf_page mismatch"

        if part == "part1":
            part1_occ += 1
        else:
            part2_occ += 1

        if r["status"] == "exact":
            assert raw_tok == eff_tok
            assert r["raw_book_entry"] == r["effective_book_entry"]
            exact_occ += 1
        else:
            assert raw_tok != eff_tok
            assert raw_p == dc_p, f"slip changed page unexpectedly: {r['occ_id']}"
            assert sum(a != b for a, b in zip(raw_tok, eff_tok)) == 1, f"slip >1 digit: {r['occ_id']}"
            slip_occ += 1

    assert exact_occ == 40 and slip_occ == 2
    assert part1_occ == 39 and part2_occ == 3

    multi_att = sorted(k for k, v in raw_counts.items() if v >= 2)
    singletons = sorted(k for k, v in raw_counts.items() if v == 1)
    assert len(raw_counts) == 33
    assert len(multi_att) == 7 and len(singletons) == 26
    assert sum(raw_counts.values()) == 42

    out = {
        "status": "REPLAY_OK",
        "total_occurrences": len(rows),
        "distinct_raw_groups": len(raw_counts),
        "exact_occurrences": exact_occ,
        "documented_1digit_slips": slip_occ,
        "part1_occurrences": part1_occ,
        "part2_geo_occurrences": part2_occ,
        "attestation_ge_2x": len(multi_att),
        "attestation_singletons": len(singletons),
        "repeated_groups": {k: raw_counts[k] for k in multi_att},
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
