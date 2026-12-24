#!/usr/bin/env python3
"""Standalone verification script for E17-166 (cat #11880, Διοικητικόν 1922).

Works both in the working directory (with packet_manifest.json) and standalone
in the archive mirror (using STATIC_WHITELIST fallback). Asserts exact parity
between cat11880_verified.json, cat11880_groups.tsv, and replay_cat11880.run_replay().

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import replay_cat11880  # noqa: E402

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat11880.md",
    "cat11880_verified.json",
    "cat11880_groups.tsv",
    "replay_cat11880.py",
    "verify_cat11880.py",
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

    data = json.loads((HERE / "cat11880_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 11880:
        errors.append("unexpected catalogue_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")
    if data.get("plaintext_recovered") is not None:
        errors.append("TRAFFIC_CARD_ONLY must keep plaintext_recovered=null")

    with (HERE / "cat11880_groups.tsv").open("r", encoding="utf-8") as f:
        lines = [ln for ln in f if ln.strip() and not ln.lstrip().startswith("#")]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    tsv_groups = [r["raw_group"] for r in rows]
    tsv_counts = [int(r["digit_count"]) for r in rows]

    rep = replay_cat11880.run_replay()
    m = data.get("metrics", {})
    rj = data.get("reproduced_in_replay", {})

    if tsv_groups != rep["groups"]:
        errors.append(f"TSV groups mismatch: {tsv_groups} != {rep['groups']}")
    if tsv_counts != [len(g) for g in rep["groups"]]:
        errors.append("TSV digit_count mismatch")

    parity = [
        ("metrics.group_count", m.get("group_count"), rep["group_count"]),
        ("metrics.four_digit_count", m.get("four_digit_count"), rep["four_digit_count"]),
        ("metrics.five_digit_count", m.get("five_digit_count"), rep["five_digit_count"]),
        ("metrics.total_digits", m.get("total_digits"), rep["total_digits"]),
        ("metrics.digit_ic", m.get("digit_ic"), rep["digit_ic"]),
        ("metrics.digit_entropy_bits", m.get("digit_entropy_bits"), rep["digit_entropy_bits"]),
        ("metrics.four_digit_min", m.get("four_digit_min"), rep["four_digit_min"]),
        ("metrics.four_digit_max", m.get("four_digit_max"), rep["four_digit_max"]),
        ("metrics.prefix3_pairs_4d", m.get("prefix3_pairs_4d"), rep["prefix3_pairs_4d"]),
        ("metrics.exact_duplicate_pairs_4d", m.get("exact_duplicate_pairs_4d"), rep["exact_duplicate_pairs_4d"]),
        ("metrics.mc_seed", m.get("mc_seed"), rep["mc_seed"]),
        ("metrics.mc_trials", m.get("mc_trials"), rep["mc_trials"]),
        ("metrics.mc_p_prefix3_clustering", m.get("mc_p_prefix3_clustering"), rep["mc_p_prefix3_clustering"]),
        ("metrics.mc_p_exact_duplicate", m.get("mc_p_exact_duplicate"), rep["mc_p_exact_duplicate"]),
        ("metrics.draft_pt_full_words", m.get("draft_pt_full_words"), rep["draft_pt_full_words"]),
        ("metrics.draft_pt_full_letters", m.get("draft_pt_full_letters"), rep["draft_pt_full_letters"]),
        ("metrics.draft_pt_nopar_words", m.get("draft_pt_nopar_words"), rep["draft_pt_nopar_words"]),
        ("metrics.draft_pt_nopar_letters", m.get("draft_pt_nopar_letters"), rep["draft_pt_nopar_letters"]),
        ("reproduced_in_replay.groups", rj.get("groups"), rep["groups"]),
        ("reproduced_in_replay.five_digit_groups", rj.get("five_digit_groups"), rep["five_digit_groups"]),
        ("reproduced_in_replay.digit_counts", rj.get("digit_counts"), rep["digit_counts"]),
        ("reproduced_in_replay.cluster_080x", rj.get("cluster_080x"), rep["cluster_080x"]),
        ("reproduced_in_replay.cluster_337x", rj.get("cluster_337x"), rep["cluster_337x"]),
        ("reproduced_in_replay.prefix3_repeats_4d", rj.get("prefix3_repeats_4d"), rep["prefix3_repeats_4d"]),
        ("reproduced_in_replay.exact_repeats", rj.get("exact_repeats"), rep["exact_repeats"]),
        ("reproduced_in_replay.pair_test_offset0_count", rj.get("pair_test_offset0_count"), rep["pair_test_offset0_count"]),
        ("reproduced_in_replay.pair_test_offset0_unique", rj.get("pair_test_offset0_unique"), rep["pair_test_offset0_unique"]),
        ("reproduced_in_replay.pair_test_offset0_ic", rj.get("pair_test_offset0_ic"), rep["pair_test_offset0_ic"]),
        ("reproduced_in_replay.pair_test_offset0_max", rj.get("pair_test_offset0_max"), rep["pair_test_offset0_max"]),
        ("reproduced_in_replay.pair_test_offset1_unique", rj.get("pair_test_offset1_unique"), rep["pair_test_offset1_unique"]),
        ("reproduced_in_replay.negative_checks", rj.get("negative_checks"), rep["negative_checks"]),
    ]
    for label, got, exp in parity:
        if got != exp:
            errors.append(f"parity mismatch for {label}: json={got} replay={exp}")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    print(
        f"PASS: cat11880 verified ({len(expected_files())} files, {len(rows)} groups, "
        f"{rep['total_digits']} digits, p_prefix3={rep['mc_p_prefix3_clustering']}, "
        f"verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
