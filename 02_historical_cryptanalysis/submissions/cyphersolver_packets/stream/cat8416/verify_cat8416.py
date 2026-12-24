#!/usr/bin/env python3
"""Standalone verification script for Le Figaro BMA notice #8416 (1890-05-07).

Works both in the working directory (with packet_manifest.json) and standalone
in the archive mirror (using STATIC_WHITELIST fallback). Asserts exact parity
between cat8416_verified.json, cat8416_groups.tsv, and replay_cat8416.run_replay().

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

import replay_cat8416  # noqa: E402

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat8416.md",
    "cat8416_verified.json",
    "cat8416_groups.tsv",
    "replay_cat8416.py",
    "verify_cat8416.py",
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

    data = json.loads((HERE / "cat8416_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 8416:
        errors.append("unexpected catalogue_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")
    if data.get("plaintext_recovered") is not None:
        errors.append("TRAFFIC_CARD_ONLY must not claim plaintext_recovered")

    # Verify TSV matches target raw tokens
    with (HERE / "cat8416_groups.tsv").open("r", encoding="utf-8") as f:
        lines = [ln for ln in f if ln.strip() and not ln.lstrip().startswith("#")]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    if len(rows) != 9:
        errors.append(f"expected 9 TSV rows, got {len(rows)}")
    payload_rows = [r for r in rows if r["category"] == "numeric_run"]
    tsv_groups = [r["raw_token"] for r in payload_rows]
    tsv_lens = [int(r["run_length"]) for r in payload_rows]
    tsv_sums = [int(r["digit_sum"]) for r in payload_rows]

    # Run deterministic replay and check full parity
    rep = replay_cat8416.run_replay()
    rep_json = data.get("reproduced_in_replay", {})
    exp_json = data.get("additional_exploratory_sweeps", {})
    m = data.get("metrics", {})

    if tsv_groups != rep["groups"]:
        errors.append(f"TSV groups mismatch: {tsv_groups} != {rep['groups']}")
    if tsv_lens != rep["group_lengths"]:
        errors.append(f"TSV lengths mismatch: {tsv_lens} != {rep['group_lengths']}")
    if tsv_sums != rep["group_sums"]:
        errors.append(f"TSV sums mismatch: {tsv_sums} != {rep['group_sums']}")

    parity_pairs = [
        ("metrics.cat8416_core_digits", m.get("cat8416_core_digits"), rep["core_length"]),
        ("metrics.cat8416_total_digit_sum", m.get("cat8416_total_digit_sum"), rep["total_digit_sum"]),
        ("metrics.cat8416_nine_count", m.get("cat8416_nine_count"), rep["cat8416_nine_count"]),
        ("metrics.corpus_notices_transcribed", m.get("corpus_notices_transcribed"), rep["corpus_notices"]),
        ("metrics.corpus_digits_total", m.get("corpus_digits_total"), rep["corpus_digits_total"]),
        ("metrics.core_1359_share", m.get("core_1359_share"), rep["core_1359_share"]),
        ("metrics.pure_digit_notices", m.get("pure_digit_notices"), rep["pure_notices"]),
        ("metrics.pure_stream_digits", m.get("pure_stream_digits"), rep["pure_stream_digits"]),
        ("metrics.pure_stream_entropy_bits", m.get("pure_stream_entropy_bits"), rep["pure_stream_entropy_bits"]),
        ("metrics.pure_stream_ic_3sym", m.get("pure_stream_ic_3sym"), rep["pure_stream_ic_3sym"]),
        ("metrics.unimodal_pure_notices", m.get("unimodal_pure_notices"), rep["unimodal_pure"]),
        ("metrics.framed_1_to_1_pure_notices", m.get("framed_1_to_1_pure_notices"), rep["framed_1_to_1_pure"]),
        ("metrics.rank_palindromic_pure_notices", m.get("rank_palindromic_pure_notices"), rep["rank_palindromic_pure"]),
        ("metrics.length_palindromic_pure_notices", m.get("length_palindromic_pure_notices"), rep["length_palindromic_pure"]),
        ("metrics.mc_seed", m.get("mc_seed"), rep["mc_seed"]),
        ("metrics.mc_trials", m.get("mc_trials"), rep["mc_trials"]),
        ("metrics.mc_p_unimodal", m.get("mc_p_unimodal"), rep["mc_p_unimodal"]),
        ("metrics.mc_p_frame_1_to_1", m.get("mc_p_frame_1_to_1"), rep["mc_p_frame_1_to_1"]),
        ("metrics.bma_series_count", m.get("bma_series_count"), rep["bma_count"]),
        ("metrics.bma_leading_3_or_S", m.get("bma_leading_3_or_S"), rep["bma_leading_3_or_S"]),
        ("metrics.bma_ending_1_run", m.get("bma_ending_1_run"), rep["bma_ending_1_run"]),
        ("metrics.bma_pre_18900220_nines", m.get("bma_pre_18900220_nines"), rep["bma_pre_18900220_nines"]),
        ("reproduced_in_replay.core_digits", rep_json.get("core_digits"), rep["core_digits"]),
        ("reproduced_in_replay.groups", rep_json.get("groups"), rep["groups"]),
        ("reproduced_in_replay.group_lengths", rep_json.get("group_lengths"), rep["group_lengths"]),
        ("reproduced_in_replay.group_sums", rep_json.get("group_sums"), rep["group_sums"]),
        ("reproduced_in_replay.digit_counts", rep_json.get("digit_counts"), rep["digit_counts"]),
        ("reproduced_in_replay.bma_digit_counts", rep_json.get("bma_digit_counts"), rep["bma_digit_counts"]),
        ("reproduced_in_replay.transitions", rep_json.get("transitions"), rep["transitions"]),
        ("reproduced_in_replay.max_run_lengths", rep_json.get("max_run_lengths"), rep["max_run_lengths"]),
        ("reproduced_in_replay.first_159_digit_counts", rep_json.get("first_159_digit_counts"), rep["first_159_digit_counts"]),
        ("reproduced_in_replay.last_159_digit_counts", rep_json.get("last_159_digit_counts"), rep["last_159_digit_counts"]),
        ("reproduced_in_replay.bma_weekdays", rep_json.get("bma_weekdays"), rep["bma_weekdays"]),
        ("reproduced_in_replay.negative_checks_cat8416", rep_json.get("negative_checks_cat8416"), rep["negative_checks_cat8416"]),
        ("additional_exploratory_sweeps", exp_json, rep["exploratory_sweeps"]),
    ]
    for label, got, exp in parity_pairs:
        if got != exp:
            errors.append(f"parity mismatch for {label}: json={got} replay={exp}")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    print(
        f"PASS: cat8416 verified ({len(expected_files())} files, {len(rows)} TSV tokens, "
        f"{rep['corpus_notices']} corpus notices, {rep['corpus_digits_total']} digits, "
        f"IC={rep['pure_stream_ic_3sym']}, p_uni={rep['mc_p_unimodal']}, "
        f"verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
