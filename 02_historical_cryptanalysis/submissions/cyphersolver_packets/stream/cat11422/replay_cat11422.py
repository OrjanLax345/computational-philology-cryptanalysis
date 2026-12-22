#!/usr/bin/env python3
"""Read-only deterministic replay checker for cat #11422 (CDLIV Libro 6, Feb 1894).

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def binom_sf(k: int, n: int, p: float) -> float:
    return sum(math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i)) for i in range(k, n + 1))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Deterministic replay for cat #11422.")
    parser.add_argument("--write", action="store_true", help="Unused (kept read-only by default).")
    _ = parser.parse_args(argv)

    errors: list[str] = []
    vj_path = HERE / "cat11422_verified.json"
    tsv_path = HERE / "codebook_matrix_cat11422.tsv"
    rep_path = HERE / "CASLOB_CAT11422_REPORT.md"

    vj = json.loads(vj_path.read_text(encoding="utf-8"))
    if vj.get("cat_id") != 11422:
        errors.append(f"unexpected cat_id: {vj.get('cat_id')}")
    if vj.get("queue_verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected queue_verdict: {vj.get('queue_verdict')}")

    rare_7 = vj["rare_test_sets"]["cat11422_7"]
    prior_19 = vj["rare_test_sets"]["prior_caslob_19_from_10821_10822"]
    comb_25 = vj["rare_test_sets"]["combined_caslob_25_unique"]
    expected_comb = list(dict.fromkeys(prior_19 + rare_7))
    if comb_25 != expected_comb or len(comb_25) != 25:
        errors.append(f"combined rare set mismatch: len={len(comb_25)} expected={len(expected_comb)}")

    matrix = vj["codebook_matrix"]
    with tsv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    if len(rows) != len(matrix):
        errors.append(f"TSV row count {len(rows)} != JSON matrix {len(matrix)}")
    for jrow, trow in zip(matrix, rows):
        if jrow["source_id"] != trow["source_id"]:
            errors.append(f"row order mismatch: {jrow['source_id']} != {trow['source_id']}")
        if int(trow["cat11422_hits"]) != jrow["cat11422_hits"]:
            errors.append(f"hit mismatch for {jrow['source_id']}")
        if int(trow["combined_caslob_hits"]) != jrow["combined_caslob_hits"]:
            errors.append(f"combined hit mismatch for {jrow['source_id']}")

    abc = next(r for r in matrix if r["source_id"] == "ABC_4ed_1881")
    ps = vj["binomial_significance"]
    checks = [
        ("cat11422_vs_p0_05", binom_sf(abc["cat11422_hits"], 7, 0.05)),
        ("cat11422_vs_wu1901_p0_105", binom_sf(abc["cat11422_hits"], 7, 0.105)),
        ("cat11422_vs_p0_25", binom_sf(abc["cat11422_hits"], 7, 0.25)),
        ("combined_vs_wu1901_p0_105", binom_sf(abc["combined_caslob_hits"], 25, 0.105)),
        ("combined_vs_p0_25", binom_sf(abc["combined_caslob_hits"], 25, 0.25)),
    ]
    for key, val in checks:
        if not math.isclose(ps[key], val, rel_tol=1e-4, abs_tol=1e-18):
            errors.append(f"binomial mismatch {key}: json={ps[key]} recomputed={val}")

    rep_txt = rep_path.read_text(encoding="utf-8")
    for scan in vj["source_scans"]:
        if scan["sha256"] not in rep_txt:
            errors.append(f"missing sha256 in report: {scan['file']}")
    if "![" in rep_txt:
        errors.append("image embed found in report")

    if errors:
        for e in errors:
            print("ERROR:", e)
        print(f"REPLAY_FAIL: {len(errors)} errors")
        return 1

    print(
        f"REPLAY_OK: 0 errors (ABC_4ed_1881={abc['cat11422_hits']}/7, "
        f"combined={abc['combined_caslob_hits']}/25, scans={len(vj['source_scans'])}, sources={len(matrix)})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
