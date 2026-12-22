#!/usr/bin/env python3
"""Read-only deterministic replay checker for cat #11428 (CDLIV Libro 4, 27 Aug 1895).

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
    parser = argparse.ArgumentParser(description="Deterministic replay for cat #11428.")
    parser.add_argument("--write", action="store_true", help="Unused (read-only by default).")
    _ = parser.parse_args(argv)

    errors: list[str] = []
    vj = json.loads((HERE / "cat11428_verified.json").read_text(encoding="utf-8"))
    if vj.get("cat_id") != 11428:
        errors.append(f"bad cat_id: {vj.get('cat_id')}")
    if vj.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"bad verdict: {vj.get('verdict')}")

    with (HERE / "cat11428_tokens.tsv").open("r", encoding="utf-8", newline="") as f:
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
    n_clear = sum(1 for r in toks if r["classification"] == "clear_spanish")
    n_conf = sum(1 for r in toks if r["classification"] == "exact_key_decode")
    n_prov = sum(1 for r in toks if r["classification"] == "exact_key_provisional")
    n_open = sum(1 for r in toks if r["classification"] == "open_codeword")
    n_exact = n_conf + n_prov
    n_code = n_exact + n_open

    st = vj["stats"]
    if (n_total, n_clear, n_conf, n_prov, n_open, n_code) != (
        st["total_body_tokens"],
        st["clear_tokens"],
        st["exact_key_confirmed_count"],
        st["exact_key_provisional_count"],
        st["open_codeword_count"],
        st["total_code_occurrences"],
    ):
        errors.append("summary stats mismatch")

    ksize = st["combined_hacienda_key_entries"]
    for key, val in [
        ("binomial_4_of_21_p_10k", binom_sf(n_exact, n_code, ksize / 10000.0)),
        ("binomial_4_of_21_p_20k", binom_sf(n_exact, n_code, ksize / 20000.0)),
        ("binomial_4_of_21_p_50k", binom_sf(n_exact, n_code, ksize / 50000.0)),
        ("binomial_3_of_21_p_10k", binom_sf(n_conf, n_code, ksize / 10000.0)),
        ("binomial_3_of_21_p_20k", binom_sf(n_conf, n_code, ksize / 20000.0)),
        ("binomial_3_of_21_p_50k", binom_sf(n_conf, n_code, ksize / 50000.0)),
    ]:
        if not math.isclose(st[key], val, rel_tol=1e-4, abs_tol=1e-18):
            errors.append(f"binomial mismatch {key}: json={st[key]} recomputed={val}")

    rep_txt = (HERE / "HACIENDA_CAT11428_REPORT.md").read_text(encoding="utf-8")
    if "![" in rep_txt:
        errors.append("image embed found in report")
    for scan in vj["source_scans"]:
        if scan["sha256"] not in rep_txt:
            errors.append(f"missing sha256 in report: {scan['file']}")

    if errors:
        for e in errors:
            print("ERROR:", e)
        print(f"REPLAY_FAIL: {len(errors)} errors")
        return 1

    print(
        f"REPLAY_OK: 0 errors (total={n_total}, clear={n_clear}, exact={n_exact} "
        f"[{n_conf} conf + {n_prov} prov], code={n_code}, scans={len(vj['source_scans'])})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
