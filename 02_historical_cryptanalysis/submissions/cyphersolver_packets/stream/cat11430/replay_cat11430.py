#!/usr/bin/env python3
"""Deterministic stdlib-only replay verifier for cat11430 (CDLIV Libro4.591).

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
    verified = json.loads((HERE / "cat11430_verified.json").read_text(encoding="utf-8"))
    with (HERE / "cat11430_tokens.tsv").open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))

    if len(rows) != 9:
        errors.append(f"Expected 9 token rows, got {len(rows)}")

    expected_exact = {"abrego": "Ud.", "crimenes": "Bonos", "raton": "plazo"}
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
    if clear_n != 4 or open_n != 2:
        errors.append(f"Unexpected counts: clear={clear_n}, open={open_n}")

    # Verify matched table/count binomial upper tails
    bs = verified["binomial_significance"]
    for label, k, K in (
        ("key_frozen_2of5_K90", 2, 90),
        ("clave_hacienda_3of5_K185", 3, 185),
        ("combined_3of5_K225", 3, 225),
    ):
        for pkey, N in (("p_10k", 10000), ("p_20k", 20000), ("p_50k", 50000)):
            calc = binom_tail(k, 5, K / N)
            rec = bs[label][pkey]
            if abs(calc - rec) > 1e-9:
                errors.append(f"Binomial mismatch {label}.{pkey}: calc={calc:.8e} rec={rec:.8e}")

    sens = binom_tail(3, 6, 225 / 10000)
    if abs(sens - bs["sensitivity_n6_combined_3of6_K225_p10k"]) > 1e-9:
        errors.append(f"Sensitivity mismatch: calc={sens:.8e} rec={bs['sensitivity_n6_combined_3of6_K225_p10k']:.8e}")

    m = verified["metrics"]
    if (m["body_tokens_total"], m["clear_spanish_tokens"], m["coded_tokens_total"],
            m["exact_key_decoded_tokens"], m["open_codewords"]) != (9, 4, 5, 3, 2):
        errors.append(f"Metrics mismatch: {m}")

    if errors:
        print("REPLAY_FAIL:", len(errors), "errors")
        for e in errors:
            print("  -", e)
        return 1

    print("REPLAY_OK: 0 errors (tokens=9, exact=3/5, clear=4, open=2)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
