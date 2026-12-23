#!/usr/bin/env python3
"""Standalone verification script for Cat #11656 (HCPortal 1493 / pc_hcp_174).

Works both with packet_manifest.json and standalone in the archive mirror
using STATIC_WHITELIST fallback. Verifies direct replay_cat11656.run_stats() parity.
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
    "REPORT_cat11656.md",
    "cat11656_verified.json",
    "cat11656_groups.tsv",
    "replay_cat11656.py",
    "verify_cat11656.py",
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

    data = json.loads((HERE / "cat11656_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 11656 or data.get("hcportal_id") != 1493:
        errors.append("unexpected catalogue_id / hcportal_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    with (HERE / "cat11656_groups.tsv").open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    seen: set[str] = set()
    seq = ""
    tsv_segs = []
    for r in rows:
        sid = r["seg_id"]
        if sid in seen:
            errors.append(f"duplicate seg_id: {sid}")
        seen.add(sid)
        tok = r["raw_tokens"]
        if len(tok) != int(r["token_count"]):
            errors.append(f"{sid} token_count mismatch")
        tsv_segs.append((sid, r["line"], tok))
        seq += tok

    cnt = Counter(seq)
    n = len(seq)
    ic = round(sum(v * (v - 1) for v in cnt.values()) / (n * (n - 1)), 4)
    m = data["metrics"]
    if m["segment_count"] != len(rows):
        errors.append("metrics.segment_count mismatch")
    if m["transcribed_tokens"] != n:
        errors.append("metrics.transcribed_tokens mismatch")
    if m["distinct_classes"] != len(cnt):
        errors.append("metrics.distinct_classes mismatch")
    if m["index_of_coincidence"] != ic:
        errors.append(f"IC mismatch: json={m['index_of_coincidence']} calc={ic}")
    if m["token_counts"] != dict(sorted(cnt.items())):
        errors.append("metrics.token_counts mismatch")

    sys.path.insert(0, str(HERE))
    try:
        import replay_cat11656  # type: ignore

        if replay_cat11656.SEGMENTS != tsv_segs:
            errors.append("TSV segments do not match replay_cat11656.SEGMENTS")
        rstats = replay_cat11656.run_stats()
        for key in (
            "segment_count",
            "transcribed_tokens",
            "distinct_classes",
            "index_of_coincidence",
            "repeated_6gram_count",
            "repeated_4gram_count",
            "repeated_3gram_count",
            "repeated_2gram_count",
            "token_counts",
        ):
            if rstats.get(key) != m.get(key):
                errors.append(f"replay parity mismatch {key}: replay={rstats.get(key)} json={m.get(key)}")
    finally:
        if str(HERE) in sys.path:
            sys.path.remove(str(HERE))

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    print(
        f"PASS: cat11656 verified ({len(rows)} segments, {n} tokens, "
        f"{len(cnt)} classes, IC={ic}, 6gram_repeats={m['repeated_6gram_count']}, verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
