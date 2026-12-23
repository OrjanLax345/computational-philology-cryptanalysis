#!/usr/bin/env python3
"""Standalone verification script for Cat #7189 (HCPortal 1434 / pc_hcp_115).

Works both with packet_manifest.json and standalone in the archive mirror
using STATIC_WHITELIST fallback.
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
    "REPORT_cat7189.md",
    "cat7189_verified.json",
    "cat7189_groups.tsv",
    "replay_cat7189.py",
    "verify_cat7189.py",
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

    data = json.loads((HERE / "cat7189_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 7189 or data.get("hcportal_id") != 1434:
        errors.append("unexpected catalogue_id / hcportal_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    with (HERE / "cat7189_groups.tsv").open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    seen_ids: set[str] = set()
    seq = ""
    for r in rows:
        gid = r["group_id"]
        if gid in seen_ids:
            errors.append(f"duplicate group_id: {gid}")
        seen_ids.add(gid)
        tok = r["raw_ink_group"]
        if len(tok) != int(r["letter_count"]):
            errors.append(f"{gid} letter_count mismatch")
        expected_m13 = ",".join(str((ord(c) - 65) % 13) for c in tok)
        if r["mod13_vals"] != expected_m13:
            errors.append(f"{gid} mod13_vals mismatch: {r['mod13_vals']} != {expected_m13}")
        expected_mask = ",".join("1" if ord(c) - 65 >= 13 else "0" for c in tok)
        if r["upper_half_mask"] != expected_mask:
            errors.append(f"{gid} upper_half_mask mismatch")
        seq += tok

    if seq != data["transcription"]["concatenated_ciphertext"]:
        errors.append("ciphertext mismatch between TSV and verified.json")

    cnt = Counter(seq)
    n = len(seq)
    ic = round(sum(v * (v - 1) for v in cnt.values()) / (n * (n - 1)), 4)
    in_m13 = sum(1 for c in seq if (ord(c) - 65) % 13 < 8)
    m = data["metrics"]
    if m["transcribed_letters"] != n:
        errors.append("metrics.transcribed_letters mismatch")
    if m["distinct_letters"] != len(cnt):
        errors.append("metrics.distinct_letters mismatch")
    if m["index_of_coincidence"] != ic:
        errors.append(f"IC mismatch: json={m['index_of_coincidence']} calc={ic}")
    if m["tokens_in_mod13_0_to_7"] != in_m13:
        errors.append(f"mod13 count mismatch: json={m['tokens_in_mod13_0_to_7']} calc={in_m13}")
    if m["letter_counts"] != dict(sorted(cnt.items())):
        errors.append("metrics.letter_counts mismatch")

    sys.path.insert(0, str(HERE))
    try:
        import replay_cat7189  # type: ignore

        rstats = replay_cat7189.run_stats()
        parity_pairs = [
            ("ic_full", "index_of_coincidence"),
            ("ic_no_aaaa", "index_of_coincidence_no_aaaa"),
            ("ic_no_a", "index_of_coincidence_no_a"),
            ("tokens_in_mod13_0_to_7", "tokens_in_mod13_0_to_7"),
            ("p_mod13_cluster_raw", "p_mod13_cluster_raw"),
            ("p_mod13_cluster_bonferroni_13", "p_mod13_cluster_bonferroni_13"),
            ("p_pure_transposition_no_ILRDM", "p_pure_transposition_no_ilrdm"),
        ]
        for rk, mk in parity_pairs:
            if rstats.get(rk) != m.get(mk):
                errors.append(f"replay parity mismatch {rk}: replay={rstats.get(rk)} json={m.get(mk)}")
    finally:
        if str(HERE) in sys.path:
            sys.path.remove(str(HERE))

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    print(
        f"PASS: cat7189 verified ({len(rows)} groups, {n} letters, "
        f"{len(cnt)} distinct, IC={ic}, mod13_0_7={in_m13}/{n}, verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
