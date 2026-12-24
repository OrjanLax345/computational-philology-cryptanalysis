#!/usr/bin/env python3
"""Deterministic stdlib-only replay verifier for cat11426 (CDLIV Libro7.168).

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
    verified = json.loads((HERE / "cat11426_verified.json").read_text(encoding="utf-8"))
    with (HERE / "cat11426_tokens.tsv").open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))

    if len(rows) != 10:
        errors.append(f"Expected 10 token rows, got {len(rows)}")

    expected_exact = {"sabio": "que", "pleno": "para", "cultivo": "cambio"}
    found_exact = {}
    clear_n = 0
    open_n = 0
    for row in rows:
        cls = row["token_class"]
        if cls == "exact_key_decode":
            found_exact[row["canonical"]] = row["strict_decode"]
        elif cls == "clear_spanish":
            clear_n += 1
        elif cls == "open_codeword":
            open_n += 1
        else:
            errors.append(f"Unexpected token_class: {cls!r}")

    if found_exact != expected_exact:
        errors.append(f"Exact decode mismatch: {found_exact!r} != {expected_exact!r}")
    if clear_n != 1:
        errors.append(f"Expected 1 clear Spanish token, got {clear_n}")
    if open_n != 6:
        errors.append(f"Expected 6 open codewords, got {open_n}")

    # Verify binomial upper-tail p-values recorded in verified JSON
    for label, K in (("key_frozen_K90", 90), ("combined_K225", 225)):
        rec = verified["binomial_significance"][label]
        for key, N in (("p_10k", 10000), ("p_20k", 20000), ("p_50k", 50000)):
            calc = binom_tail(3, 9, K / N)
            if abs(calc - rec[key]) > 1e-9:
                errors.append(f"Binomial mismatch {label}.{key}: calc={calc:.8e} rec={rec[key]:.8e}")

    # Verify key counts match metrics
    m = verified["metrics"]
    if (m["body_tokens_total"], m["clear_spanish_tokens"], m["coded_tokens_total"],
            m["exact_key_decoded_tokens"], m["open_codewords"]) != (10, 1, 9, 3, 6):
        errors.append(f"Metrics tuple mismatch: {m}")

    if errors:
        print("REPLAY_FAIL:", len(errors), "errors")
        for e in errors:
            print("  -", e)
        return 1

    print("REPLAY_OK: 0 errors (tokens=10, exact=3/9, clear=1, open=6)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
