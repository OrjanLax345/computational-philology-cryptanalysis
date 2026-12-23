#!/usr/bin/env python3
"""Standalone verifier for Catalogue 12036 packet (works with zero external manifest).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import itertools
import json
import math
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = (
    "REPORT_cat12036.md",
    "cat12036_groups.tsv",
    "cat12036_slots.tsv",
    "replay_cat12036.py",
    "verified_cat12036.json",
    "verify_cat12036.py",
)

FORBIDDEN_EXTS = (".png", ".jpg", ".jpeg", ".tif", ".tiff", ".pdf", ".webp", ".bmp", ".gif")


def load_tsv(path: Path) -> list[dict[str, str]]:
    lines = [
        ln for ln in path.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    return list(csv.DictReader(lines, delimiter="\t"))


def main() -> int:
    errors: list[str] = []

    # 1. Whitelist files present and non-empty
    for rel in STATIC_WHITELIST:
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {rel}")
        if p.suffix.lower() in FORBIDDEN_EXTS:
            errors.append(f"binary not allowed: {rel}")
    if errors:
        print("VERIFY FAIL:", "; ".join(errors))
        return 1

    # 2. Load JSON & TSVs
    data = json.loads((HERE / "verified_cat12036.json").read_text(encoding="utf-8"))
    groups_rows = load_tsv(HERE / "cat12036_groups.tsv")
    slots_rows = load_tsv(HERE / "cat12036_slots.tsv")

    seq = [r["group"].strip() for r in slots_rows]
    if seq != data["diplomatic_sequence"]:
        errors.append("slots.tsv sequence != verified_cat12036.json diplomatic_sequence")
    if len(seq) != data["total_groups"] or len(seq) != 93:
        errors.append(f"expected 93 diplomatic groups, got {len(seq)}")
    delta_up = Counter(data["upstream_nara242b_004_sequence"]) - Counter(seq)
    delta_dip = Counter(seq) - Counter(data["upstream_nara242b_004_sequence"])
    if delta_dip or delta_up != Counter({"19436": 1, "01159": 1}):
        errors.append(f"unexpected multiset delta vs upstream_nara242b_004_sequence: dip={delta_dip}, up={delta_up}")

    uniq = sorted(set(seq))
    if len(uniq) != data["unique_groups"] or len(uniq) != 77:
        errors.append(f"expected 77 unique groups, got {len(uniq)}")

    # Check groups.tsv parity & unique keys
    tsv_groups = [r["group"].strip() for r in groups_rows]
    if len(tsv_groups) != len(set(tsv_groups)):
        errors.append("duplicate keys in cat12036_groups.tsv")
    if tsv_groups != uniq:
        errors.append("groups.tsv keys != sorted unique groups")
    freq = Counter(seq)
    for r in groups_rows:
        g = r["group"].strip()
        if int(r["count"]) != freq[g]:
            errors.append(f"count mismatch for {g}")
        if r["d2"] != g[2] or r["d2d3d4"] != g[2:]:
            errors.append(f"digit slice mismatch for {g}")

    # Check slots.tsv unique occ_id
    occ_ids = [r["occ_id"].strip() for r in slots_rows]
    if len(occ_ids) != len(set(occ_ids)):
        errors.append("duplicate occ_id in cat12036_slots.tsv")

    # 3. Independently verify structural findings
    d2_set = sorted({g[2] for g in seq})
    if d2_set != ["1", "2", "3", "4", "5", "6"]:
        errors.append(f"unexpected d2 digit set: {d2_set}")
    if data["d2_allowed_digits"] != d2_set:
        errors.append("d2_allowed_digits mismatch")
    if abs(data["d2_exact_p_1_to_6"] - (0.6 ** len(uniq))) > 1e-22:
        errors.append("d2_exact_p_1_to_6 mismatch")

    # Verify (0,2,3,4) 4-digit pairs
    q0234 = [
        [uniq[i], uniq[j]]
        for i in range(len(uniq))
        for j in range(i + 1, len(uniq))
        if (uniq[i][0], uniq[i][2], uniq[i][3], uniq[i][4])
        == (uniq[j][0], uniq[j][2], uniq[j][3], uniq[j][4])
    ]
    if len(q0234) != 6:
        errors.append(f"expected 6 pairs matching (0,2,3,4), got {len(q0234)}")

    # Verify Hamming-1 pairs
    h1 = [
        (uniq[i], uniq[j])
        for i in range(len(uniq))
        for j in range(i + 1, len(uniq))
        if sum(1 for k in range(5) if uniq[i][k] != uniq[j][k]) == 1
    ]
    if len(h1) != len(data["hamming1_pairs"]) or len(h1) != 8:
        errors.append(f"expected 8 Hamming-1 pairs, got {len(h1)}")

    # Verify 8 scan SHA-256 entries well-formed
    if len(data["scans"]) != 8:
        errors.append(f"expected 8 scans, got {len(data['scans'])}")
    for s in data["scans"]:
        if len(s["sha256"]) != 64 or not all(c in "0123456789abcdef" for c in s["sha256"]):
            errors.append(f"bad sha256 in {s['file']}")

    # 4. Report sanity
    rep = (HERE / "REPORT_cat12036.md").read_text(encoding="utf-8")
    for token in ("TRAFFIC_CARD_ONLY", "336699062", "75811", "43721", "19474", "05286", "MIT License"):
        if token not in rep:
            errors.append(f"REPORT_cat12036.md missing token: {token}")
    if "![" in rep:
        errors.append("REPORT_cat12036.md contains embedded image markdown")

    # 5. Zero bytecode check
    pycache = HERE / "__pycache__"
    if pycache.exists():
        errors.append("__pycache__ directory present")

    if errors:
        print("VERIFY FAIL:")
        for e in errors:
            print(" -", e)
        return 1

    print(
        f"VERIFY PASS: cat12036 | {len(seq)} groups ({len(uniq)} unique) | "
        f"d2={''.join(d2_set)} (p={0.6**len(uniq):.2e}) | "
        f"pos(0,2,3,4)={len(q0234)} pairs | h1={len(h1)} | scans={len(data['scans'])}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
