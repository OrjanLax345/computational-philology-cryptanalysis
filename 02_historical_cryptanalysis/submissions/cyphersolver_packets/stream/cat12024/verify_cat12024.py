#!/usr/bin/env python3
"""Standalone verification script for Cat #12024.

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
    "REPORT_cat12024.md",
    "cat12024_verified.json",
    "cat12024_messages.tsv",
    "cat12024_codegroups.tsv",
    "cat12024_parallels.tsv",
    "replay_cat12024.py",
    "verify_cat12024.py",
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

    data = json.loads((HERE / "cat12024_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 12024:
        errors.append("unexpected catalogue_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")
    if data.get("upstream_action") != "archive_mirror_only":
        errors.append(f"unexpected upstream_action: {data.get('upstream_action')}")

    with (HERE / "cat12024_messages.tsv").open("r", encoding="utf-8") as f:
        msg_rows = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat12024_codegroups.tsv").open("r", encoding="utf-8") as f:
        cg_rows = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat12024_parallels.tsv").open("r", encoding="utf-8") as f:
        par_rows = list(csv.DictReader(f, delimiter="\t"))

    counts: Counter[str] = Counter()
    total_tokens = 0
    for mr in msg_rows:
        toks = mr["tokens_separated"].split()
        if len(toks) != int(mr["token_count"]):
            errors.append(f"msg {mr['msg_id']} token_count mismatch")
        for t in toks:
            if t != "5555":
                val = int(t)
                if not (52000 <= val <= 59999):
                    errors.append(f"token out of 52000-59999 range in {mr['msg_id']}: {t}")
            counts[t] += 1
        total_tokens += len(toks)

    seen_cg: set[str] = set()
    cg_total = 0
    for cr in cg_rows:
        cg = cr["codegroup"]
        if cg in seen_cg:
            errors.append(f"duplicate codegroup in TSV: {cg}")
        seen_cg.add(cg)
        c = int(cr["count"])
        if c != counts[cg]:
            errors.append(f"count mismatch for {cg}: tsv={c} msgs={counts[cg]}")
        cg_total += c

    if cg_total != total_tokens:
        errors.append(f"total mismatch: codegroups={cg_total} msgs={total_tokens}")

    for pr in par_rows:
        toks = pr["tokens_sk"].split()
        if len(toks) != int(pr["sk_groups"]):
            errors.append(f"parallel {pr['pair_id']} sk_groups mismatch")

    m = data.get("metrics", {})
    if m.get("extended_sofia_segments") != len(msg_rows):
        errors.append("metrics.extended_sofia_segments mismatch")
    if m.get("total_sofia_token_occurrences") != total_tokens:
        errors.append("metrics.total_sofia_token_occurrences mismatch")
    if m.get("unique_sofia_tokens_including_5555") != len(counts):
        errors.append("metrics.unique_sofia_tokens_including_5555 mismatch")
    if m.get("parallel_sk_pairs_recovered") != len(par_rows):
        errors.append("metrics.parallel_sk_pairs_recovered mismatch")

    neg = data.get("negative_and_structural_tests", {})
    if neg.get("p4_const_additive_diff_hits"):
        errors.append("unexpected constant additive diff hit on P4")
    if neg.get("p4_const_additive_sum_hits"):
        errors.append("unexpected constant additive sum hit on P4")
    if not neg.get("numeric_block_59800_plus_n_exact"):
        errors.append("59800+n linearity check failed")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    print(
        f"PASS: cat12024 verified ({len(msg_rows)} segments, {total_tokens} tokens, "
        f"{len(counts)} unique tokens, {len(par_rows)} S.K. Turkei parallels, verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
