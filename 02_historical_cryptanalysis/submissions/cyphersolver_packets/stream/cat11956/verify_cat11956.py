#!/usr/bin/env python3
"""Standalone verification script for cat11956 (Limantour to Herzberg Effectenbank, 7 July 1893).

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

import replay_cat11956  # noqa: E402

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat11956.md",
    "cat11956_groups.tsv",
    "cat11956_codebooks.tsv",
    "cat11956_verified.json",
    "replay_cat11956.py",
    "verify_cat11956.py",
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

    data = json.loads((HERE / "cat11956_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 11956:
        errors.append(f"unexpected catalogue_id: {data.get('catalogue_id')}")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    with (HERE / "cat11956_groups.tsv").open("r", encoding="utf-8") as f:
        grows = list(csv.DictReader(f, delimiter="\t"))
    seen_ids = set()
    for r in grows:
        tid = r["token_id"]
        if tid in seen_ids:
            errors.append(f"duplicate token_id: {tid}")
        seen_ids.add(tid)

    rep = replay_cat11956.run_replay()
    m = data["metrics"]
    for key in (
        "total_tokens",
        "category_counts",
        "codeword_occurrences",
        "codeword_distinct",
        "repeated_codewords",
        "op_or_occurrences",
        "op_or_distinct",
        "p_op_or_at_002",
        "p_op_or_at_005",
        "moreing_1888_exact",
        "moreing_1891_exact",
        "moreing_union_exact",
        "codebooks_tested",
        "max_single_codebook_hits",
    ):
        if m.get(key) != rep[key]:
            errors.append(f"metrics.{key} mismatch: json={m.get(key)} replay={rep[key]}")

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
        f"PASS: cat11956 verified ({rep['total_tokens']} tokens, {rep['codeword_occurrences']} cw occ / "
        f"{rep['codeword_distinct']} distinct, op/or={rep['op_or_occurrences']}/{rep['codeword_occurrences']} "
        f"(p={rep['p_op_or_at_002']}), codebooks={rep['codebooks_tested']}, max_hit={rep['max_single_codebook_hits']}/13, "
        f"moreing_union={rep['moreing_union_exact']}/13, ia_sha_checked={ia_checked}, verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
