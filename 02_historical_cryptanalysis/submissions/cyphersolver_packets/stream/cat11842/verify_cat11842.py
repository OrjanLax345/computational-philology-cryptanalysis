#!/usr/bin/env python3
"""Standalone verification script for Cat #11842 (Beverningk & Nieupoort, 18 July 1653).

Works both in the working directory (with packet_manifest.json) and standalone
in the archive mirror (using STATIC_WHITELIST fallback).
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat11842.md",
    "STAGED_ISSUE_CAT11842.md",
    "cat11842_verified.json",
    "cat11842_key.tsv",
    "cat11842_lines.tsv",
    "replay_cat11842.py",
    "verify_cat11842.py",
]


def expected_files() -> list[str]:
    mf = HERE / "packet_manifest.json"
    if mf.is_file():
        data = json.loads(mf.read_text(encoding="utf-8"))
        wl = data.get("mirror_whitelist")
        if isinstance(wl, list) and wl:
            return list(wl)
    return list(STATIC_WHITELIST)


def main() -> int:
    errors: list[str] = []

    for rel in expected_files():
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {rel}")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    data = json.loads((HERE / "cat11842_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 11842:
        errors.append("unexpected catalogue_id")
    if data.get("verdict") != "FULL_BREAK":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    with (HERE / "cat11842_key.tsv").open("r", encoding="utf-8") as f:
        key_rows = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat11842_lines.tsv").open("r", encoding="utf-8") as f:
        line_rows = list(csv.DictReader(f, delimiter="\t"))

    key_map: dict[str, str] = {}
    key_counts: dict[str, int] = {}
    for kr in key_rows:
        code = kr["cipher_code"]
        if code in key_map:
            errors.append(f"duplicate cipher_code in key TSV: {code}")
        key_map[code] = kr["strict_value"]
        key_counts[code] = int(kr["count"])

    all_tokens: list[str] = []
    strict_exact = 0
    for lr in line_rows:
        toks = lr["tokens_separated"].split()
        if len(toks) != int(lr["token_count"]):
            errors.append(f"{lr['segment_id']} token_count mismatch")
        re_decoded = "".join("u" if key_map[t] == "u/v" else key_map[t] for t in toks)
        if re_decoded != lr["strict_decode"]:
            errors.append(f"{lr['segment_id']} strict_decode mismatch: {re_decoded} != {lr['strict_decode']}")
        matches = sum(1 for a, b in zip(re_decoded, lr["editorial_decode"]) if a == b)
        if matches != int(lr["strict_match_count"]):
            errors.append(f"{lr['segment_id']} strict_match_count mismatch")
        strict_exact += matches
        all_tokens.extend(toks)

    cnt = Counter(all_tokens)
    for code, c in key_counts.items():
        if c != cnt[code]:
            errors.append(f"count mismatch for code {code}: key={c} lines={cnt[code]}")
    if sum(key_counts.values()) != len(all_tokens):
        errors.append("total count mismatch between key TSV and lines TSV")

    n = len(all_tokens)
    ic_ct = round(sum(v * (v - 1) for v in cnt.values()) / (n * (n - 1)), 4)
    m = data.get("metrics", {})
    if m.get("total_groups") != n:
        errors.append("metrics.total_groups mismatch")
    if m.get("strict_exact_matches") != strict_exact:
        errors.append("metrics.strict_exact_matches mismatch")
    if m.get("index_of_coincidence_cipher") != ic_ct:
        errors.append(f"IC mismatch: json={m.get('index_of_coincidence_cipher')} calc={ic_ct}")

    staged = (HERE / "STAGED_ISSUE_CAT11842.md").read_text(encoding="utf-8")
    if not staged.startswith("> **STAGED ARCHIVE-ONLY**"):
        errors.append("STAGED_ISSUE_CAT11842.md missing top STAGED ARCHIVE-ONLY banner")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    print(
        f"PASS: cat11842 verified ({len(line_rows)} segments, {n} groups, "
        f"{strict_exact}/{n} strict = {round(100.0 * strict_exact / n, 1)}%, "
        f"IC_ct={ic_ct}, verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
