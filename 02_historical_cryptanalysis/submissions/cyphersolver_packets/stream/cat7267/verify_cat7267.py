#!/usr/bin/env python3
"""Standalone verification script for cat7267 (Imst in Tirol 1904 postcard).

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

import replay_cat7267  # noqa: E402

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat7267.md",
    "cat7267_groups.tsv",
    "cat7267_verified.json",
    "replay_cat7267.py",
    "verify_cat7267.py",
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

    data = json.loads((HERE / "cat7267_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 7267:
        errors.append(f"unexpected catalogue_id: {data.get('catalogue_id')}")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    with (HERE / "cat7267_groups.tsv").open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    seen_ids: set[str] = set()
    for r in rows:
        gid = r["group_id"]
        if gid in seen_ids:
            errors.append(f"duplicate group_id: {gid}")
        seen_ids.add(gid)
        tok = r["raw_ink_pair"]
        if len(tok) != 2 or not tok.isdigit():
            errors.append(f"{gid}: expected 2-digit pair, got {tok!r}")
        if tok[0] != r["d1"] or tok[1] != r["d2"]:
            errors.append(f"{gid}: d1/d2 mismatch against {tok!r}")

    rep = replay_cat7267.run_replay()
    m = data["metrics"]
    for key in ("token_count", "distinct_tokens", "word_count", "ioc_pairs", "ioc_d1", "ioc_d2", "d2_eq_2_count", "d2_eq_2_pct"):
        if m.get(key) != rep[key]:
            errors.append(f"metrics.{key} mismatch: json={m.get(key)} replay={rep[key]}")
    if m.get("token_counts") != rep["token_counts"]:
        errors.append("metrics.token_counts mismatch")
    if m.get("d1_counts") != rep["d1_counts"]:
        errors.append("metrics.d1_counts mismatch")
    if m.get("d2_counts") != rep["d2_counts"]:
        errors.append("metrics.d2_counts mismatch")
    if m.get("confidence_counts") != rep["confidence_counts"]:
        errors.append("metrics.confidence_counts mismatch")
    if m.get("line_word_lengths") != rep["line_word_lengths"]:
        errors.append("metrics.line_word_lengths mismatch")
    if not rep["l2_prefix_repeat"]["exact_match"]:
        errors.append("L2 W1/W4 prefix repeat mismatch")

    # Verify local scan SHA-256 digests when _ia/ is present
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
        f"PASS: cat7267 verified ({rep['token_count']} tokens, {rep['distinct_tokens']} distinct, "
        f"{rep['word_count']} words, IoC={rep['ioc_pairs']}, IoC_d2={rep['ioc_d2']}, "
        f"d2=2={rep['d2_eq_2_count']}/{rep['token_count']}, ia_sha_checked={ia_checked}, "
        f"verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
