#!/usr/bin/env python3
"""Standalone verifier for cat3893 (Baglergaten cattle rib N A219, Tønsberg).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.

Works standalone inside the archive mirror (no packet_manifest.json or raw PDFs required)
via STATIC_WHITELIST fallback. Verifies SHA-256 digests of any local _ia/ files present.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat3893.md",
    "cat3893_verified.json",
    "cat3893_groups.tsv",
    "replay_cat3893.py",
    "verify_cat3893.py",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""):
            h.update(ch)
    return h.hexdigest()


def main() -> int:
    errors: list[str] = []

    mp = HERE / "packet_manifest.json"
    if mp.is_file():
        wl = json.loads(mp.read_text(encoding="utf-8")).get("mirror_whitelist", STATIC_WHITELIST)
        wl_source = "packet_manifest.json"
    else:
        wl = STATIC_WHITELIST
        wl_source = "STATIC_WHITELIST"

    for rel in wl:
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing or empty whitelisted file: {rel}")

    sys.path.insert(0, str(HERE))
    try:
        import replay_cat3893  # type: ignore
    except Exception as exc:
        print(f"FAIL: could not import replay_cat3893: {exc}")
        return 1

    vj_path = HERE / "cat3893_verified.json"
    saved = json.loads(vj_path.read_text(encoding="utf-8"))
    recomputed = replay_cat3893.run_analysis()
    if saved != recomputed:
        diff_keys = [k for k in set(saved) | set(recomputed) if saved.get(k) != recomputed.get(k)]
        errors.append(f"cat3893_verified.json parity mismatch on keys: {sorted(diff_keys)}")

    if saved.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {saved.get('verdict')}")
    if not saved["jotunvillur_tables"]["inverse_matches_forward"]:
        errors.append("jotunvillur inverse table failed forward transpose check")
    if len(saved["nordby_internal_discrepancies"]) != 3:
        errors.append(f"expected 3 Nordby discrepancies, got {len(saved['nordby_internal_discrepancies'])}")

    # Verify M1 (Nordby p.311) yields 0 strings with max consonant run <= 3 on left half
    m1 = next(m for m in saved["search_spaces"]["models"] if m["model"].startswith("M1_"))
    if m1["left_r1_9_max_cons_le3"] != 0:
        errors.append(f"expected M1 left max_cons<=3 == 0, got {m1['left_r1_9_max_cons_le3']}")

    # Verify TSV rows (18 runes)
    tsv_path = HERE / "cat3893_groups.tsv"
    with tsv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    if len(rows) != 18:
        errors.append(f"cat3893_groups.tsv expected 18 rows, got {len(rows)}")
    ids = [r["rune_pos"] for r in rows]
    if len(ids) != len(set(ids)):
        errors.append("cat3893_groups.tsv has duplicate rune_pos values")

    # Verify local _ia/ SHA-256 digests when present
    checked_disk = 0
    for src in saved.get("sources", []):
        lp = HERE / "_ia" / src["file"]
        if lp.is_file():
            checked_disk += 1
            actual = sha256_file(lp)
            if actual != src["sha256"]:
                errors.append(f"SHA-256 mismatch for {src['file']}: {actual} != {src['sha256']}")

    rpt = (HERE / "REPORT_cat3893.md").read_text(encoding="utf-8")
    low_rpt = rpt.lower()
    for src in saved.get("sources", []):
        if src["sha256"] not in low_rpt:
            errors.append(f"REPORT_cat3893.md missing sha256 for {src['file']}")
    if "![" in rpt:
        errors.append("REPORT_cat3893.md contains disallowed markdown image embed")

    if errors:
        print("VERIFY_CAT3893: FAIL")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(
        f"VERIFY_CAT3893: PASS (whitelist={wl_source}, files={len(wl)}, tsv_rows={len(rows)}, "
        f"nb_discrepancies={len(saved['nordby_internal_discrepancies'])}, local_sources={checked_disk}/{len(saved['sources'])})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
