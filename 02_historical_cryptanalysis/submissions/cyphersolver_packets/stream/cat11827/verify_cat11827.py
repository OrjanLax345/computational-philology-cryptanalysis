#!/usr/bin/env python3
"""Standalone verification script for catalogue #11827 (Col. G. Alvarez to T. Mastache, 22 Apr 1920).

Works both with packet_manifest.json and standalone in an archive mirror
using STATIC_WHITELIST fallback.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import replay_cat11827  # noqa: E402

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat11827.md",
    "cat11827_groups.tsv",
    "cat11827_key.tsv",
    "cat11827_verified.json",
    "replay_cat11827.py",
    "verify_cat11827.py",
]


def expected_files() -> list[str]:
    mf = HERE / "packet_manifest.json"
    if mf.is_file():
        data = json.loads(mf.read_text(encoding="utf-8"))
        wl = data.get("mirror_whitelist")
        if isinstance(wl, list) and wl:
            return list(wl)
    return list(STATIC_WHITELIST)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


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

    data = json.loads((HERE / "cat11827_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 11827:
        errors.append(f"unexpected catalogue_id: {data.get('catalogue_id')}")
    if data.get("verdict") != "PARTIAL_BREAK":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    with (HERE / "cat11827_groups.tsv").open("r", encoding="utf-8") as f:
        grows = list(csv.DictReader(f, delimiter="\t"))
    seen_ids = set()
    for r in grows:
        tid = r["token_id"]
        if tid in seen_ids:
            errors.append(f"duplicate token_id: {tid}")
        seen_ids.add(tid)

    with (HERE / "cat11827_key.tsv").open("r", encoding="utf-8") as f:
        krows = list(csv.DictReader(f, delimiter="\t"))
    if len(krows) != 25:
        errors.append(f"expected 25 key rows, got {len(krows)}")
    if len({r["code"] for r in krows}) != 25 or len({r["plaintext"] for r in krows}) != 25:
        errors.append("key table is not bijective over 25 entries")

    rep = replay_cat11827.run_replay()
    m = data["metrics"]
    for key, val in rep.items():
        if m.get(key) != val:
            errors.append(f"metrics.{key} mismatch: json={m.get(key)} replay={val}")

    ia_checked = 0
    for src in data.get("sources", []):
        local = HERE / "_ia" / src["file"]
        if local.is_file():
            ia_checked += 1
            actual = sha256_file(local)
            if actual != src["sha256"]:
                errors.append(f"sha256 mismatch for {src['file']}: {actual} != {src['sha256']}")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    print(
        f"PASS: cat11827 verified ({rep['body_tokens']} body tokens, {rep['clean_pairs']} clean + "
        f"{rep['clipped_pairs']} clipped pairs, col_match={rep['crib_core_col_matches']}/{rep['crib_core_chars']}, "
        f"d_mn={rep['d_mn_swap_core']}, p_d2_vs_d1={rep['p_d2_vs_d1_core']}, "
        f"runs_z={rep['runs_test_d02']['z_score']}, ia_sha_checked={ia_checked}, verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
