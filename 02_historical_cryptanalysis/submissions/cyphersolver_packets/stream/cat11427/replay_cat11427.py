#!/usr/bin/env python3
"""Read-only deterministic replay checker for cat #11427 (CDLIV Libro 4, Aug 1895).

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
    parser = argparse.ArgumentParser(description="Deterministic replay for cat #11427.")
    parser.add_argument("--write", action="store_true", help="Unused (read-only by default).")
    _ = parser.parse_args(argv)

    errors: list[str] = []
    vj = json.loads((HERE / "cat11427_verified.json").read_text(encoding="utf-8"))
    if vj.get("cat_id") != 11427:
        errors.append(f"bad cat_id: {vj.get('cat_id')}")
    if vj.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"bad verdict: {vj.get('verdict')}")

    with (HERE / "cat11427_tokens.tsv").open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    toks = vj["tokens"]
    if len(rows) != len(toks):
        errors.append(f"TSV rows {len(rows)} != JSON tokens {len(toks)}")
    for jrow, trow in zip(toks, rows):
        if int(trow["pos"]) != jrow["pos"] or trow["token"] != jrow["token"]:
            errors.append(f"token mismatch at pos {jrow['pos']}")
        if trow["classification"] != jrow["classification"] or trow["strict_decode"] != jrow["strict_decode"]:
            errors.append(f"decode mismatch at pos {jrow['pos']}")

    n_total = len(toks)
    n_clear = sum(1 for r in toks if r["classification"] == "clear_spanish_or_name")
    n_exact = sum(1 for r in toks if r["classification"] == "exact_key_decode")
    n_open = sum(1 for r in toks if r["classification"] == "open_codeword")
    n_code = n_exact + n_open
    exact_u = len({r["token_norm"] for r in toks if r["classification"] == "exact_key_decode"})
    code_u = len({r["token_norm"] for r in toks if r["classification"] != "clear_spanish_or_name"})

    st = vj["stats"]
    if (n_total, n_clear, n_exact, n_open, exact_u, code_u) != (
        st["total_body_tokens"],
        st["clear_tokens"],
        st["exact_key_occurrences"],
        st["open_codeword_occurrences"],
        st["exact_key_unique_types"],
        st["total_code_unique_types"],
    ):
        errors.append("summary stats mismatch")

    ksize = st["combined_hacienda_key_entries"]
    for key, val in [
        ("binomial_occ_3_of_17_p_10k", binom_sf(n_exact, n_code, ksize / 10000.0)),
        ("binomial_occ_3_of_17_p_20k", binom_sf(n_exact, n_code, ksize / 20000.0)),
        ("binomial_occ_3_of_17_p_50k", binom_sf(n_exact, n_code, ksize / 50000.0)),
        ("binomial_uniq_2_of_16_p_10k", binom_sf(exact_u, code_u, ksize / 10000.0)),
        ("binomial_uniq_2_of_16_p_20k", binom_sf(exact_u, code_u, ksize / 20000.0)),
        ("binomial_uniq_2_of_16_p_50k", binom_sf(exact_u, code_u, ksize / 50000.0)),
    ]:
        if not math.isclose(st[key], val, rel_tol=1e-4, abs_tol=1e-18):
            errors.append(f"binomial mismatch {key}: json={st[key]} recomputed={val}")

    for md_name in ("HACIENDA_CAT11427_REPORT.md",):
        txt = (HERE / md_name).read_text(encoding="utf-8")
        if "![" in txt:
            errors.append(f"image embed found in {md_name}")
        for scan in vj["source_scans"]:
            if scan["sha256"] not in txt:
                errors.append(f"missing sha256 in {md_name}: {scan['file']}")

    if errors:
        for e in errors:
            print("ERROR:", e)
        print(f"REPLAY_FAIL: {len(errors)} errors")
        return 1

    print(
        f"REPLAY_OK: 0 errors (strict={n_clear+n_exact}/{n_total}, exact_code={n_exact}/{n_code}, "
        f"uniq={exact_u}/{code_u}, scans={len(vj['source_scans'])})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
