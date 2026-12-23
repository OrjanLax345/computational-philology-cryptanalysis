#!/usr/bin/env python3
"""Standalone verifier for the Repslagaren cattle bone (DR EM85;460A) packet.

Works standalone inside the archive mirror without packet_manifest.json via STATIC_WHITELIST.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat3890.md",
    "cat3890_groups.tsv",
    "cat3890_verified.json",
    "replay_cat3890.py",
    "verify_cat3890.py",
]

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
import replay_cat3890  # noqa: E402


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    errors: list[str] = []

    manifest_p = BASE / "packet_manifest.json"
    if manifest_p.is_file():
        m = json.loads(manifest_p.read_text(encoding="utf-8"))
        wl = m.get("mirror_whitelist", STATIC_WHITELIST)
    else:
        wl = STATIC_WHITELIST

    for rel in wl:
        p = BASE / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing_or_empty: {rel}")

    # Verify TSV: 10 A + 10 B = 20 rows, zero duplicates.
    tsv_p = BASE / "cat3890_groups.tsv"
    seen: set[str] = set()
    fc = {"A": 0, "B": 0}
    with tsv_p.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            uid = row["unit_id"].strip()
            if uid in seen:
                errors.append(f"duplicate_unit_id: {uid}")
            seen.add(uid)
            face = row["face"].strip()
            if face in fc:
                fc[face] += 1
            else:
                errors.append(f"invalid_face: {uid}={face}")
    if fc != {"A": 10, "B": 10}:
        errors.append(f"unexpected_face_counts: {fc}")

    # Verify replay parity.
    vj = json.loads((BASE / "cat3890_verified.json").read_text(encoding="utf-8"))
    fresh = replay_cat3890.run_all()
    for key, val in fresh.items():
        if vj.get(key) != val:
            errors.append(f"replay_mismatch: {key}")

    # Verify SHA-256 inline and on disk when present.
    rep = (BASE / "REPORT_cat3890.md").read_text(encoding="utf-8").lower()
    for entry in vj.get("source_hashes", []):
        sha = entry["sha256"].lower()
        if sha not in rep:
            errors.append(f"sha256_missing_in_report: {entry['file']}")
        local_ia = BASE / "_ia" / entry["file"]
        local_cache = BASE.parents[1] / "_runology_cache" / entry["file"] if len(BASE.parents) >= 2 else None
        target = local_ia if local_ia.is_file() else (local_cache if local_cache and local_cache.is_file() else None)
        if target is not None:
            actual = sha256_file(target)
            if actual != sha:
                errors.append(f"sha256_disk_mismatch: {entry['file']} {actual[:12]}!={sha[:12]}")

    if errors:
        print("VERIFY_CAT3890: FAIL")
        for e in errors:
            print("  -", e)
        return 1

    print(
        f"VERIFY_CAT3890: PASS "
        f"(units=10A+10B=20, hybrid_trials={fresh['face_b_binary_and_hybrid']['hybrid_total_trials']}, "
        f"distinct={fresh['face_b_binary_and_hybrid']['hybrid_distinct_count']}, "
        f"verdict={fresh['verdict']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
