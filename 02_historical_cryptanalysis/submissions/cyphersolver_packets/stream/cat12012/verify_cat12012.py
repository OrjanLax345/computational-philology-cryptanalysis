#!/usr/bin/env python3
"""Standalone verification script for Cat #12012.

Works both in the local workspace (with packet_manifest.json) and standalone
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
    "REPORT_cat12012.md",
    "cat12012_verified.json",
    "cat12012_messages.tsv",
    "cat12012_groups.tsv",
    "replay_cat12012.py",
    "verify_cat12012.py",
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

    data = json.loads((HERE / "cat12012_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 12012:
        errors.append("unexpected catalogue_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")
    if data.get("upstream_action") != "archive_mirror_only":
        errors.append(f"unexpected upstream_action: {data.get('upstream_action')}")

    with (HERE / "cat12012_messages.tsv").open("r", encoding="utf-8") as f:
        msg_rows = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat12012_groups.tsv").open("r", encoding="utf-8") as f:
        grp_rows = list(csv.DictReader(f, delimiter="\t"))

    all_toks = 0
    excl_sp_nord = 0
    body_counts: Counter[str] = Counter()
    for mr in msg_rows:
        toks = mr["tokens_separated"].split()
        if len(toks) != int(mr["token_count"]):
            errors.append(f"msg {mr['msg_id']} token_count mismatch")
        all_toks += len(toks)
        excl_sp_nord += sum(1 for t in toks if t not in ("sp", "nord"))
        body = [t for t in toks if t not in ("sp", "nord") and not t.startswith("ß")]
        if len(body) != int(mr["body_count"]):
            errors.append(f"msg {mr['msg_id']} body_count mismatch")
        body_counts.update(body)

    seen_g: set[str] = set()
    g_total = 0
    for gr in grp_rows:
        g = gr["group"]
        if g in seen_g:
            errors.append(f"duplicate group in TSV: {g}")
        seen_g.add(g)
        c = int(gr["count"])
        if c != body_counts[g]:
            errors.append(f"count mismatch for {g}: tsv={c} msgs={body_counts[g]}")
        g_total += c

    if g_total != sum(body_counts.values()):
        errors.append("body total mismatch")

    m = data.get("metrics", {})
    checks = [
        ("messages", len(msg_rows)),
        ("total_tokens_with_sp_and_nord", all_toks),
        ("total_tokens_excl_sp_and_nord", excl_sp_nord),
        ("total_4letter_body_groups", g_total),
        ("unique_body_groups", len(body_counts)),
    ]
    for k, expected in checks:
        if m.get(k) != expected:
            errors.append(f"metrics.{k} mismatch: json={m.get(k)} calc={expected}")

    neg = data.get("negative_checks", {})
    if neg.get("meaning_column_filled_ff104_107"):
        errors.append("unexpected meaning_column_filled_ff104_107=True")
    if neg.get("clear_copy_in_gefechtsbericht_or_ktb"):
        errors.append("unexpected clear_copy_in_gefechtsbericht_or_ktb=True")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    print(
        f"PASS: cat12012 verified ({len(msg_rows)} msgs, {all_toks} tokens [{excl_sp_nord} excl sp/nord], "
        f"{g_total} body groups [{len(body_counts)} unique], pos0_IC={m['position_stats']['pos_0']['ic']}, "
        f"verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
