#!/usr/bin/env python3
"""Deterministic replay and structural audit for Cat #11482 (Tolentino 1878 telegrams).

Verifies token counts, underlined-group tally, bimodal range split (1..299 vs
1000..8749), cross-telegram overlap (p19 vs p55), and optional local PDF SHA-256.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
GROUPS_TSV = HERE / "cat11482_groups.tsv"
VERIFIED_JSON = HERE / "cat11482_verified.json"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    with GROUPS_TSV.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    p19 = [r for r in rows if r["telegram"] == "p19_1878_04_21"]
    p55 = [r for r in rows if r["telegram"] == "p55_1878_07_18"]
    p55_ul = [r for r in p55 if r["underlined"] == "yes"]

    p19_nums = [int(r["base_num"]) for r in p19 if int(r["base_num"]) > 0]
    p55_nums = [int(r["base_num"]) for r in p55 if int(r["base_num"]) > 0]
    all_nums = p19_nums + p55_nums

    shared = sorted(set(p19_nums) & set(p55_nums))
    low = sum(1 for x in all_nums if x < 300)
    mid = sum(1 for x in all_nums if 300 <= x < 1000)
    high = sum(1 for x in all_nums if x >= 1000)
    max_num = max(all_nums)
    low_pct = round(100.0 * low / len(all_nums), 1)

    vdata = json.loads(VERIFIED_JSON.read_text(encoding="utf-8"))
    m = vdata["metrics"]
    assert m["total_cipher_tokens"] == len(rows)
    assert m["p19_tokens"] == len(p19)
    assert m["p55_tokens"] == len(p55)
    assert m["p55_underlined_tokens"] == len(p55_ul)
    assert m["p19_numeric_tokens"] == len(p19_nums)
    assert m["p55_numeric_tokens"] == len(p55_nums)
    assert m["shared_base_numbers_p19_p55"] == shared
    assert m["low_band_lt_300_count"] == low
    assert m["low_band_lt_300_pct"] == low_pct
    assert m["mid_band_300_999_count"] == mid
    assert m["high_band_ge_1000_count"] == high
    assert m["max_base_number"] == max_num

    # Check local _ia/ PDF SHA-256 parity if present (absent in archive mirror).
    ia_dir = HERE / "_ia"
    sha_checked = 0
    sha_matched = 0
    if ia_dir.is_dir():
        for entry in vdata["source_scans"]:
            p = ia_dir / entry["file"]
            if p.is_file():
                sha_checked += 1
                if sha256_file(p) == entry["sha256"]:
                    sha_matched += 1
        assert sha_matched == sha_checked

    c55 = Counter(p55_nums)
    reps55 = {k: v for k, v in sorted(c55.items()) if v > 1}
    print(f"Cat #11482 replay summary")
    print(f"  Total cipher tokens: {len(rows)} (p19={len(p19)}, p55={len(p55)}, p55_underlined={len(p55_ul)})")
    print(f"  Numeric groups: {len(all_nums)} (p19={len(p19_nums)}, p55={len(p55_nums)}, max={max_num})")
    print(f"  Bimodal range split: <300={low} ({low_pct}%), 300-999={mid}, >=1000={high}")
    print(f"  Shared base numbers (p19 & p55): {shared}")
    print(f"  Repeated base numbers in p55: {reps55}")
    if sha_checked:
        print(f"  Local _ia/ SHA-256 parity: {sha_matched}/{sha_checked}")
    else:
        print("  Local _ia/ not bundled (expected in archive mirror).")
    print("REPLAY OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
