#!/usr/bin/env python3
"""Standalone verification script for Cat #11865 (Mainz Hs I 229, f. 75v).

Works both with packet_manifest.json and standalone in the archive mirror
using STATIC_WHITELIST fallback. Verifies direct replay_cat11865.run_stats() parity.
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
    "REPORT_cat11865.md",
    "cat11865_verified.json",
    "cat11865_groups.tsv",
    "replay_cat11865.py",
    "verify_cat11865.py",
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

    data = json.loads((HERE / "cat11865_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 11865:
        errors.append("unexpected catalogue_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    with (HERE / "cat11865_groups.tsv").open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    seen: set[str] = set()
    tsv_words: list[str] = []
    for r in rows:
        wid = r["word_id"]
        if wid in seen:
            errors.append(f"duplicate word_id: {wid}")
        seen.add(wid)
        cw = r["clean_token"]
        if len(cw) != int(r["letter_count"]):
            errors.append(f"{wid} letter_count mismatch")
        tsv_words.append(cw)

    seq = "".join(tsv_words)
    cnt = Counter(seq)
    n = len(seq)
    ic = round(sum(v * (v - 1) for v in cnt.values()) / (n * (n - 1)), 4)
    m = data["metrics"]
    if m["word_count"] != len(tsv_words):
        errors.append("metrics.word_count mismatch")
    if m["transcribed_letters"] != n:
        errors.append("metrics.transcribed_letters mismatch")
    if m["distinct_letters"] != len(cnt):
        errors.append("metrics.distinct_letters mismatch")
    if m["index_of_coincidence"] != ic:
        errors.append(f"IC mismatch: json={m['index_of_coincidence']} calc={ic}")
    if m["letter_counts"] != dict(sorted(cnt.items())):
        errors.append("metrics.letter_counts mismatch")

    sys.path.insert(0, str(HERE))
    try:
        import replay_cat11865  # type: ignore

        if replay_cat11865.WORDS != tsv_words:
            errors.append("TSV words do not match replay_cat11865.WORDS")
        rstats = replay_cat11865.run_stats()
        for key in (
            "word_count",
            "transcribed_letters",
            "distinct_letters",
            "missing_letters",
            "index_of_coincidence",
            "top5_share",
            "top6_share",
            "mef_stem_count",
            "meff_stem_count",
            "exact_word_repeats",
            "letter_counts",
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
        f"PASS: cat11865 verified ({len(tsv_words)} words, {n} letters, "
        f"{len(cnt)} distinct, IC={ic}, mef={m['mef_stem_count']}, verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
