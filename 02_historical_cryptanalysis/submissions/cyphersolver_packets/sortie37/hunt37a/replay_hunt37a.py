#!/usr/bin/env python3
"""Standalone deterministic verifier for Molina 1906 + Carranza 1913 packet.

MIT License: Copyright (c) 2026.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent


def load_tsv(path: Path) -> list[dict[str, str]]:
    lines = [
        ln for ln in path.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    return list(csv.DictReader(lines, delimiter="\t"))


def main() -> int:
    errors: list[str] = []
    data = json.loads((BASE / "hunt37a_verified.json").read_text(encoding="utf-8"))
    krows = load_tsv(BASE / "molina1906_key.tsv")
    trows = load_tsv(BASE / "molina1906_telegrams.tsv")
    crows = load_tsv(BASE / "carranza1913_runs.tsv")

    key_map = {r["code"]: r["value"] for r in krows}
    if len(krows) != 46:
        errors.append(f"Expected 46 key rows, got {len(krows)}")

    # 1. Verify strict alphabetical monotonicity on syllabary (<=332)
    alpha = sorted((int(r["code"]), r["value"]) for r in krows if r["section"] == "syllabary")
    for (k1, v1), (k2, v2) in zip(alpha, alpha[1:]):
        if not (v1 < v2):
            errors.append(f"Alphabetical violation: {k1}={v1} >= {k2}={v2}")

    # 2. Verify exact deterministic decode of every Molina telegram line
    total_toks = 0
    decoded_toks = 0
    by_line = {r["line_id"]: r for r in data["part2_molina1906"]["lines"]}
    for tr in trows:
        rec = by_line[tr["line_id"]]
        toks = [t for t in tr["raw_cipher"].replace(".", " ").replace("-", " ").split() if t.isdigit()]
        if toks != rec["tokens"]:
            errors.append(f"Token mismatch on {tr['line_id']}")
        dec = " ".join(key_map.get(t, f"[{t}]") for t in toks)
        if dec != tr["decoded_strict"] or dec != rec["decoded_strict"]:
            errors.append(f"Decode mismatch on {tr['line_id']}: {dec!r} vs {tr['decoded_strict']!r}")
        total_toks += len(toks)
        decoded_toks += sum(1 for t in toks if t in key_map)

    # 3. Verify 15/15 exact crib on mol_100_p1
    m100_toks = by_line["M100_L1"]["tokens"] + by_line["M100_L2"]["tokens"] + by_line["M100_L3"]["tokens"]
    m100_join = "".join(key_map[t] for t in m100_toks)
    if m100_join.lower() != "deseoaud.unfelizviajeparis":
        errors.append(f"mol_100 crib mismatch: {m100_join}")

    # 4. Verify counts on Carranza 1913 recon
    if len(crows) != 3 or data["part1_carranza1913"]["total_tokens"] != 18:
        errors.append(f"Carranza 1913 recon mismatch: runs={len(crows)}")

    # 5. Verify 33 source scans carry 64-hex SHA-256
    scans = data["source_scans"]
    if len(scans) != 33 or any(len(s["sha256"]) != 64 for s in scans):
        errors.append(f"Source scans mismatch: n={len(scans)}")

    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        return 1

    print(f"Molina key: {len(krows)} entries | alphabetical violations: 0 (n={len(alpha)})")
    print(f"Molina decode: {decoded_toks}/{total_toks} ({100.0*decoded_toks/total_toks:.1f}%) | mol_100 crib: 15/15 exact")
    print(f"Carranza 1913 recon: {len(crows)} runs / 18 tokens (unsolved)")
    print(f"Source scans SHA-256 entries: {len(scans)}")
    print("REPLAY_OK: 0 errors")
    return 0


if __name__ == "__main__":
    sys.exit(main())
