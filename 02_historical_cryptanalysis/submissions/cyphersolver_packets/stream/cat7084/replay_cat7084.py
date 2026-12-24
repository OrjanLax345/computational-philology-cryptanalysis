#!/usr/bin/env python3
"""Standalone replay script for Catalogue #7084 (Zemczug 5-digit radiogram, L.dz. 1489)."""
import csv
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    with open(os.path.join(HERE, "cat7084_groups.tsv"), encoding="utf-8") as fp:
        grows = list(csv.DictReader(fp, delimiter="\t"))
    with open(os.path.join(HERE, "cat7084_zemczug_folder.tsv"), encoding="utf-8") as fp:
        frows = list(csv.DictReader(fp, delimiter="\t"))

    assert len(grows) == 25, len(grows)
    assert len(frows) == 14, len(frows)
    matches = sum(1 for r in grows if r["group_p3_110"] == r["group_p4_016"] == r["consensus"])
    assert matches == 25, matches

    gs = [r["consensus"] for r in grows]
    s = "".join(gs)
    assert len(s) == 125
    c = Counter(s)

    hd1 = []
    for i in range(len(gs)):
        for j in range(i + 1, len(gs)):
            if sum(1 for a, b in zip(gs[i], gs[j]) if a != b) <= 1:
                hd1.append((f"g{i+1:02d}:{gs[i]}", f"g{j+1:02d}:{gs[j]}"))
    assert len(hd1) == 1 and hd1[0] == ("g01:08640", "g25:08680"), hd1

    out = {
        "groups_total": len(grows),
        "digits_total": len(s),
        "cross_witness_exact_match": f"{matches}/{len(grows)}",
        "folder_items": len(frows),
        "near_repeats_hd1": hd1,
        "digit_counts": {d: c[d] for d in "0123456789"},
    }
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
