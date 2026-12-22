#!/usr/bin/env python3
"""Read-only reproducible statistical replay for catalogue 11856 (HAB 236.10 Extrav., f. 55r).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALPHA = "abcdefghijklmnopqrstuvwxyz"
GERMAN_FREQ = {
    "e":17.4,"n":9.8,"i":7.6,"s":7.3,"r":7.0,"a":6.5,"t":6.2,"d":5.1,"h":4.8,"u":4.4,
    "l":3.4,"c":3.1,"g":3.0,"m":2.5,"o":2.5,"b":1.9,"w":1.9,"f":1.7,"k":1.2,"z":1.1,
    "p":0.8,"v":0.7,"j":0.3,"y":0.04,"x":0.03,"q":0.02,
}


def calc_ic(t: str) -> float:
    c = Counter(t)
    n = len(t)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Recompute statistics for catalogue 11856 (read-only by default).")
    p.add_argument("--write", action="store_true", help="Write recomputed stats to replay_summary_cat11856.json.")
    args = p.parse_args(argv)

    data = json.loads((HERE / "cat11856_verified.json").read_text(encoding="utf-8"))
    lines = data["lines"]
    raw_nospace = "".join(r["raw_spaced"].replace(" ", "") for r in lines)
    norm = raw_nospace.replace("ü", "u").replace("ö", "o").replace("ÿ", "y")
    n = len(norm)
    cnt = Counter(norm)
    ic_val = round(calc_ic(norm), 5)
    chi_de = round(sum((cnt[ch] - n * GERMAN_FREQ[ch] / 100.0) ** 2 / (n * GERMAN_FREQ[ch] / 100.0) for ch in ALPHA), 1)
    ent = round(-sum((v / n) * math.log2(v / n) for v in cnt.values()), 3)
    doubles = sum(1 for i in range(n - 1) if norm[i] == norm[i + 1])

    m = data["metrics"]
    assert n == m["total_chars"], f"char count mismatch: {n} != {m['total_chars']}"
    assert len(cnt) == m["unique_normalized_letters"], "unique count mismatch"
    assert ic_val == m["ic_raw_norm"], f"IC mismatch: {ic_val} != {m['ic_raw_norm']}"
    assert chi_de == m["chi2_by_lang"]["German"], f"German chi2 mismatch: {chi_de} != {m['chi2_by_lang']['German']}"
    assert ent == m["entropy_bits"], f"entropy mismatch: {ent} != {m['entropy_bits']}"
    assert doubles == m["doubles_count"], f"doubles mismatch: {doubles} != {m['doubles_count']}"
    assert sum(len(r["raw_spaced"].split()) for r in lines) == m["word_groups"], "word group mismatch"
    assert len(data["tests_run"]) == m["negative_tests_run"], "tests count mismatch"

    summary = {"total_chars": n, "unique": len(cnt), "ic_raw_norm": ic_val, "chi2_german": chi_de, "entropy_bits": ent, "doubles": doubles}
    if args.write:
        (HERE / "replay_summary_cat11856.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")

    print(f"OK: replay_cat11856.py (chars={n}, uniq={len(cnt)}, IC={ic_val:.5f}, DE_chi2={chi_de}, H={ent}, write={args.write})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
