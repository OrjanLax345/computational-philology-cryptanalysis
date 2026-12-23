#!/usr/bin/env python3
"""Standalone verifier for the DR 246 (Sj 27) Roskilde bronze amulet packet.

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
    "REPORT_cat3713.md",
    "cat3713_groups.tsv",
    "cat3713_verified.json",
    "replay_cat3713.py",
    "verify_cat3713.py",
]

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
import replay_cat3713  # noqa: E402


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    errors: list[str] = []

    # 1. Check required packet files exist (manifest-free standalone check).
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

    # 2. Verify cat3713_groups.tsv structure and exact unit counts (13 A + 15 B = 28).
    tsv_p = BASE / "cat3713_groups.tsv"
    seen_ids: set[str] = set()
    face_counts = {"A": 0, "B": 0}
    with tsv_p.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            uid = row["unit_id"].strip()
            if uid in seen_ids:
                errors.append(f"duplicate_unit_id: {uid}")
            seen_ids.add(uid)
            face = row["face"].strip()
            if face in face_counts:
                face_counts[face] += 1
            else:
                errors.append(f"invalid_face: {uid}={face}")
    if face_counts != {"A": 13, "B": 15}:
        errors.append(f"unexpected_face_counts: {face_counts}")

    # 3. Verify exact replay parity against cat3713_verified.json.
    vj_p = BASE / "cat3713_verified.json"
    vj = json.loads(vj_p.read_text(encoding="utf-8"))
    fresh = replay_cat3713.run_all()
    for key, val in fresh.items():
        if vj.get(key) != val:
            errors.append(f"replay_mismatch: {key}")

    # 4. Verify SHA-256 hashes against any local archival files present (optional in mirror).
    report_txt = (BASE / "REPORT_cat3713.md").read_text(encoding="utf-8").lower()
    for entry in vj.get("source_hashes", []):
        sha = entry["sha256"].lower()
        if sha not in report_txt:
            errors.append(f"sha256_missing_in_report: {entry['file']}")
        local_ia = BASE / "_ia" / entry["file"]
        local_cache = BASE.parents[1] / "_runology_cache" / entry["file"] if len(BASE.parents) >= 2 else None
        target = local_ia if local_ia.is_file() else (local_cache if local_cache and local_cache.is_file() else None)
        if target is not None:
            actual = sha256_file(target)
            if actual != sha:
                errors.append(f"sha256_disk_mismatch: {entry['file']} {actual[:12]}!={sha[:12]}")

    if errors:
        print("VERIFY_CAT3713: FAIL")
        for e in errors:
            print("  -", e)
        return 1

    print(
        f"VERIFY_CAT3713: PASS "
        f"(units=13A+15B=28, evals={fresh['total_hypothesis_evaluations']}, "
        f"verdict={fresh['verdict']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
