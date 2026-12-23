#!/usr/bin/env python3
"""Standalone verification script for Cat #12076.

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
    "REPORT_cat12076.md",
    "cat12076_verified.json",
    "cat12076_sheets.tsv",
    "cat12076_transcript_s4_s11.tsv",
    "cat12076_mi8_corpus.tsv",
    "replay_cat12076.py",
    "verify_cat12076.py",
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

    data = json.loads((HERE / "cat12076_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 12076:
        errors.append("unexpected catalogue_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")
    if data.get("upstream_action") != "archive_mirror_only":
        errors.append(f"unexpected upstream_action: {data.get('upstream_action')}")

    with (HERE / "cat12076_sheets.tsv").open("r", encoding="utf-8") as f:
        sheets = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat12076_transcript_s4_s11.tsv").open("r", encoding="utf-8") as f:
        tx_rows = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat12076_mi8_corpus.tsv").open("r", encoding="utf-8") as f:
        mi8_rows = list(csv.DictReader(f, delimiter="\t"))

    printed = sum(int(s["printed_groups"]) for s in sheets)
    struck = sum(int(s["struck_out"]) for s in sheets)
    active = sum(int(s["active_groups"]) for s in sheets)
    if printed - struck != active:
        errors.append("sheet printed - struck != active")

    raw_toks: list[str] = []
    for tr in tx_rows:
        toks = tr["tokens_separated"].split()
        if len(toks) != int(tr["group_count"]):
            errors.append(f"sheet {tr['sheet']} row {tr['row']} group_count mismatch")
        raw_toks.extend(toks)

    clean_toks = [t.rstrip("?") for t in raw_toks]
    doubt_cnt = sum(1 for t in raw_toks if t.endswith("?"))
    clear_cnt = len(raw_toks) - doubt_cnt
    counts = Counter(clean_toks)

    m = data.get("metrics", {})
    checks = [
        ("surviving_sheets", len(sheets)),
        ("total_printed_groups", printed),
        ("struck_out_groups_sheet_8", struck),
        ("total_active_groups", active),
        ("transcribed_sample_groups", len(raw_toks)),
        ("transcribed_clear_groups", clear_cnt),
        ("transcribed_doubtful_groups", doubt_cnt),
        ("sample_unique_groups", len(counts)),
        ("og257187_mi8_26040_snippets", sum(1 for r in mi8_rows if r["family"] == "26040")),
        ("og257187_mi8_13040_snippets", sum(1 for r in mi8_rows if r["family"] == "13040")),
    ]
    for k, expected in checks:
        if m.get(k) != expected:
            errors.append(f"metrics.{k} mismatch: json={m.get(k)} calc={expected}")

    neg = data.get("negative_checks", {})
    if neg.get("codebook_26040_held_in_pdf"):
        errors.append("unexpected codebook_26040_held_in_pdf=True")
    if neg.get("sheets_1_to_3_found_in_pdf"):
        errors.append("unexpected sheets_1_to_3_found_in_pdf=True")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    print(
        f"PASS: cat12076 verified ({len(sheets)} sheets, {printed} printed / {active} active, "
        f"{len(raw_toks)} sample groups [{clear_cnt} clear, {doubt_cnt} doubtful], "
        f"{len(mi8_rows)} MI-8 corpus entries, verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
