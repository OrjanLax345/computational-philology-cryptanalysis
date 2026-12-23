#!/usr/bin/env python3
"""Standalone verifier for the Bryggen B660 (runes 20-29) packet.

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
    "REPORT_cat3698.md",
    "cat3698_groups.tsv",
    "cat3698_verified.json",
    "replay_cat3698.py",
    "verify_cat3698.py",
]

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
import replay_cat3698  # noqa: E402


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

    # Verify TSV rows: 10 rune positions + 1 lacuna row = 11 rows, zero duplicates.
    tsv_p = BASE / "cat3698_groups.tsv"
    seen: set[str] = set()
    rows = 0
    with tsv_p.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            rows += 1
            uid = row["pos_id"].strip()
            if uid in seen:
                errors.append(f"duplicate_pos_id: {uid}")
            seen.add(uid)
    if rows != 11:
        errors.append(f"unexpected_tsv_rows: {rows} != 11")

    # Verify exact replay parity against cat3698_verified.json.
    vj = json.loads((BASE / "cat3698_verified.json").read_text(encoding="utf-8"))
    fresh = replay_cat3698.run_all()
    for key, val in fresh.items():
        if vj.get(key) != val:
            errors.append(f"replay_mismatch: {key}")

    # Verify SHA-256 hashes inline in report and on disk when local files exist.
    rep = (BASE / "REPORT_cat3698.md").read_text(encoding="utf-8").lower()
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
        print("VERIFY_CAT3698: FAIL")
        for e in errors:
            print("  -", e)
        return 1

    print(
        f"VERIFY_CAT3698: PASS "
        f"(positions=10+lacuna, values=12, segB_perms={fresh['segment_anagrams']['segB_rataruþþ_perm_count']}, "
        f"verdict={fresh['verdict']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
