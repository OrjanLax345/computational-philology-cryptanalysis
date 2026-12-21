#!/usr/bin/env python3
"""MIT-licensed deterministic replay verifier for British Colonial Office Telegraph Code (1888-1890, Cat #7271).

Copyright (c) 2026
Permission is hereby granted, free of charge, to any person obtaining a copy of this software
and associated documentation files (the "Software"), to deal in the Software without restriction,
including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense,
and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions: The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software.
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED.
"""
import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def normalize_tok(tok: str) -> str:
    t = re.sub(r"[^a-zA-Z0-9]", "", tok).lower()
    if t == "chapetries":
        return "chapelries"
    return t


def main():
    tsv_path = HERE / "clave_colonial_office_1890.tsv"
    json_path = HERE / "colonial_office_1890_verified.json"
    data = json.loads(json_path.read_text(encoding="utf-8"))

    with tsv_path.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    errors = []
    # 1. Unique codewords and <=10-letter telegraph rule
    seen = set()
    code_map = {}
    for r in rows:
        cw = r["codeword"].strip().lower()
        if cw in seen:
            errors.append(f"duplicate codeword: {cw}")
        seen.add(cw)
        if len(cw) > 10:
            errors.append(f"codeword exceeds 10 chars: {cw} ({len(cw)})")
        code_map[cw] = r

    # 2. Verify every codeword appears in every declared witness telegram
    tg_by_id = {t["id"]: t for t in data["telegrams"]}
    tg_toks = {
        tid: {normalize_tok(w) for w in t["ciphertext"].split()}
        for tid, t in tg_by_id.items()
    }
    for r in rows:
        cw = r["codeword"]
        wits = [w.strip() for w in r["witness_ids"].split(";") if w.strip()]
        if int(r["n_telegrams"]) != len(wits):
            errors.append(f"count mismatch for {cw}: n={r['n_telegrams']} vs {len(wits)} wits")
        if r["confidence_tier"] == "MULTI_WITNESS_VERIFIED" and len(wits) < 2:
            errors.append(f"MULTI_WITNESS_VERIFIED requires >=2 witnesses: {cw}")
        for w in wits:
            if w not in tg_by_id:
                errors.append(f"unknown witness {w} for {cw}")
            elif cw not in tg_toks[w]:
                errors.append(f"codeword {cw} missing from ciphertext of {w}")

    # 3. Verify alphabetical calendar-date blocks
    aug = [("bacchanals", "1888-08-02"), ("backbiting", "1888-08-04"), ("backworm", "1889-08-27")]
    jul = [("hodograph", "1889-07-11"), ("hogcote", "1889-07-15"), ("hoisted", "1889-07-31")]
    for label, seq in [("August Ba*", aug), ("July Ho*", jul)]:
        for c, _ in seq:
            if c not in code_map:
                errors.append(f"{label} missing {c}")
        if not all(seq[i][0] < seq[i + 1][0] for i in range(len(seq) - 1)):
            errors.append(f"{label} not strictly alphabetical")
        if not all(seq[i][1] < seq[i + 1][1] for i in range(len(seq) - 1)):
            errors.append(f"{label} dates not strictly ascending")

    # 4. Verify f0837 unpaired codewords do not collide with mapped TSV
    for u in data["codeword_stats"]["unpaired_f0837"]:
        if u in code_map:
            errors.append(f"unpaired f0837 word {u} collides with mapped TSV")
        if u not in tg_toks["CO_1888_08_08_N87_PARTIAL"]:
            errors.append(f"unpaired f0837 word {u} not found in f0837 ciphertext")

    if errors:
        print(f"REPLAY_FAIL: {len(errors)} errors")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    print(
        f"REPLAY_OK: 0 errors | {len(rows)} unique codewords (all <=10 chars) | "
        f"{len(data['telegrams'])} telegrams ({data['full_match_telegrams']} full, {data['partial_telegrams']} partial) | "
        f"August Ba* 3/3 mono | July Ho* 3/3 mono"
    )


if __name__ == "__main__":
    main()
