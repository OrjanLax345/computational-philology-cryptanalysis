#!/usr/bin/env python3
"""Deterministic stdlib-only replay verifier for cat11429 (CDLIV Libro4.589).

MIT License: Copyright (c) 2026 OrjanLax345.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def binom_tail(k_min: int, n: int, p: float) -> float:
    return sum(math.comb(n, k) * (p ** k) * ((1.0 - p) ** (n - k)) for k in range(k_min, n + 1))


def main() -> int:
    errors: list[str] = []
    verified = json.loads((HERE / "cat11429_verified.json").read_text(encoding="utf-8"))
    with (HERE / "cat11429_tokens.tsv").open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))

    if len(rows) != 11:
        errors.append(f"Expected 11 token rows, got {len(rows)}")

    counts = {"clear_spanish": 0, "clear_spanish_probable": 0, "open_codeword": 0}
    for row in rows:
        cls = row["token_class"]
        if cls in counts:
            counts[cls] += 1
        else:
            errors.append(f"Unexpected token_class: {cls!r}")

    if counts != {"clear_spanish": 5, "clear_spanish_probable": 1, "open_codeword": 5}:
        errors.append(f"Class count mismatch: {counts}")

    m = verified["metrics"]
    if (m["body_tokens_total"], m["clear_spanish_tokens"], m["clear_spanish_probable_tokens"],
            m["coded_tokens_total"], m["exact_key_decoded_tokens"], m["open_codewords"]) != (11, 5, 1, 5, 0, 5):
        errors.append(f"Metrics mismatch: {m}")

    # Verify neighbor #11430 (Libro4.591) matched table/count binomial p-values
    nb = verified["neighbor_coded_discoveries"][1]
    checks = [
        ("p_10k_kf_2of5_K90", binom_tail(2, 5, 90 / 10000)),
        ("p_10k_clave_3of5_K185", binom_tail(3, 5, 185 / 10000)),
        ("p_10k_combined_3of5_K225", binom_tail(3, 5, 225 / 10000)),
    ]
    for key, calc in checks:
        rec_p = nb[key]
        if abs(calc - rec_p) > 1e-9:
            errors.append(f"Neighbor 591 {key} mismatch: calc={calc:.8e} rec={rec_p:.8e}")

    if errors:
        print("REPLAY_FAIL:", len(errors), "errors")
        for e in errors:
            print("  -", e)
        return 1

    print("REPLAY_OK: 0 errors (tokens=11, clear=5+1_probable, open=5, exact=0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
