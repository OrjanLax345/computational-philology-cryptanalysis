#!/usr/bin/env python3
"""Deterministic replay and structural audit for Cat #7183 (HCPortal 1072).

Verifies token counts, strict shape-class inventory, Index of Coincidence,
vertical-stroke slant cluster, and optional local-scan SHA-256 parity.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
GROUPS_TSV = HERE / "cat7183_groups.tsv"
VERIFIED_JSON = HERE / "cat7183_verified.json"


def index_of_coincidence(items: list[str]) -> float:
    n = len(items)
    if n < 2:
        return 0.0
    c = Counter(items)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    with GROUPS_TSV.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    shorthand_rows = [r for r in rows if r["category"] != "plaintext"]
    outline_rows = [r for r in rows if r["category"] in ("outline", "signoff")]
    punct_rows = [r for r in rows if r["category"] == "punct"]
    plain_rows = [r for r in rows if r["category"] == "plaintext"]

    line_counts = Counter(r["line"] for r in shorthand_rows)
    shape_counts = Counter(r["shape_class"] for r in shorthand_rows)
    outline_shapes = [r["shape_class"] for r in outline_rows]

    ic_all_36 = index_of_coincidence([r["shape_class"] for r in shorthand_rows])
    ic_outlines_33 = index_of_coincidence(outline_shapes)
    singletons = sum(1 for v in shape_counts.values() if v == 1)

    angles = [float(r["angle_deg"]) for r in rows if r["angle_deg"] != "none"]
    vert_cluster = [
        float(r["angle_deg"])
        for r in rows
        if r["token_id"] in ("L1-05", "L1-08", "L3-01", "L3-02", "L3-08")
    ]
    vert_mean = sum(vert_cluster) / len(vert_cluster)
    vert_std = (sum((a - vert_mean) ** 2 for a in vert_cluster) / len(vert_cluster)) ** 0.5

    # Check local scan hashes if _ia/ is present (absent in archive mirror).
    vdata = json.loads(VERIFIED_JSON.read_text(encoding="utf-8"))
    ia_dir = HERE / "_ia"
    sha_checked = 0
    sha_matched = 0
    if ia_dir.is_dir():
        for entry in vdata.get("source_scans", []):
            p = ia_dir / entry["file"]
            if p.is_file():
                sha_checked += 1
                if sha256_file(p) == entry["sha256"]:
                    sha_matched += 1

    print(f"Cat #7183 (HCPortal 1072) replay summary")
    print(f"  Total TSV rows: {len(rows)} (shorthand+punct={len(shorthand_rows)}, outlines+signoff={len(outline_rows)}, punct={len(punct_rows)}, plaintext={len(plain_rows)})")
    print(f"  Line counts (L1..L5): {dict(sorted(line_counts.items()))}")
    print(f"  Distinct strict shape classes (L1..L5): {len(shape_counts)} (singletons={singletons})")
    print(f"  IC (all 36 shorthand+punct tokens): {ic_all_36:.4f}")
    print(f"  IC (33 outlines+signoff only): {ic_outlines_33:.4f}")
    print(f"  Measured stroke angles: {len(angles)}; vertical cluster mean={vert_mean:.2f} deg, sd={vert_std:.2f} deg")
    print(f"  Repeated shape classes: { {k: v for k, v in sorted(shape_counts.items()) if v > 1} }")
    if sha_checked:
        print(f"  Local _ia/ SHA-256 parity: {sha_matched}/{sha_checked}")
        if sha_matched != sha_checked:
            return 1
    else:
        print("  Local _ia/ not bundled (expected in archive mirror).")

    m = vdata["metrics"]
    assert m["total_shorthand_and_punct_tokens"] == len(shorthand_rows)
    assert m["outline_and_signoff_tokens"] == len(outline_rows)
    assert m["punct_tokens"] == len(punct_rows)
    assert m["distinct_shape_classes_strict"] == len(shape_counts)
    assert m["singletons_strict"] == singletons
    assert abs(m["ioc_strict_36"] - round(ic_all_36, 4)) < 1e-9
    assert abs(m["ioc_outlines_33"] - round(ic_outlines_33, 4)) < 1e-9
    assert abs(m["vertical_cluster_mean_deg"] - round(vert_mean, 2)) < 1e-9
    print("REPLAY OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
