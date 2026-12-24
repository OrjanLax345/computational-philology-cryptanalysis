#!/usr/bin/env python3
"""Standalone verification script for Le Figaro B4 notice #5960 (1890-09-28).

Works both in the working directory (with packet_manifest.json) and standalone
in the archive mirror (using STATIC_WHITELIST fallback). Asserts exact parity
between cat5960_verified.json, cat5960_groups.tsv, and replay_cat5960.run_replay().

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

import replay_cat5960  # noqa: E402

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat5960.md",
    "cat5960_verified.json",
    "cat5960_groups.tsv",
    "replay_cat5960.py",
    "verify_cat5960.py",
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

    data = json.loads((HERE / "cat5960_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 5960:
        errors.append("unexpected catalogue_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")
    if data.get("plaintext_recovered") is not None:
        errors.append("TRAFFIC_CARD_ONLY must keep plaintext_recovered=null")

    with (HERE / "cat5960_groups.tsv").open("r", encoding="utf-8") as f:
        lines = [ln for ln in f if ln.strip() and not ln.lstrip().startswith("#")]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    tsv_tokens = [r["raw_token"] for r in rows]

    rep = replay_cat5960.run_replay()
    m = data.get("metrics", {})
    rj = data.get("reproduced_in_replay", {})

    if tsv_tokens != rep["target_tokens"]:
        errors.append(f"TSV tokens mismatch: {tsv_tokens} != {rep['target_tokens']}")

    parity = [
        ("metrics.target_token_count", m.get("target_token_count"), rep["target_token_count"]),
        ("metrics.catalogue_total_b4_notices", m.get("catalogue_total_b4_notices"), rep["catalogue_total_b4_notices"]),
        ("metrics.transcribed_1889_1892_count", m.get("transcribed_1889_1892_count"), rep["transcribed_1889_1892_count"]),
        ("metrics.layer2_distinct_trigrams", m.get("layer2_distinct_trigrams"), rep["layer2_distinct_trigrams"]),
        ("metrics.layer2_cvc_count", m.get("layer2_cvc_count"), rep["layer2_cvc_count"]),
        ("reproduced_in_replay.target_tokens", rj.get("target_tokens"), rep["target_tokens"]),
        ("reproduced_in_replay.catalogue_year_counts", rj.get("catalogue_year_counts"), rep["catalogue_year_counts"]),
        ("reproduced_in_replay.layer1_ld_counts", rj.get("layer1_ld_counts"), rep["layer1_ld_counts"]),
        ("reproduced_in_replay.layer2_trigram_counts", rj.get("layer2_trigram_counts"), rep["layer2_trigram_counts"]),
        ("reproduced_in_replay.layer2_cvc_tokens", rj.get("layer2_cvc_tokens"), rep["layer2_cvc_tokens"]),
        ("reproduced_in_replay.layer2_non_cvc_tokens", rj.get("layer2_non_cvc_tokens"), rep["layer2_non_cvc_tokens"]),
        ("reproduced_in_replay.mer_and_merci_cooccurrence_dates", rj.get("mer_and_merci_cooccurrence_dates"), rep["mer_and_merci_cooccurrence_dates"]),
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
        f"PASS: cat5960 verified ({len(expected_files())} files, {len(rows)} tokens, "
        f"{rep['catalogue_total_b4_notices']} B4 catalogue notices, "
        f"{rep['layer2_cvc_count']}/{rep['layer2_distinct_trigrams']} CVC trigrams, "
        f"verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
