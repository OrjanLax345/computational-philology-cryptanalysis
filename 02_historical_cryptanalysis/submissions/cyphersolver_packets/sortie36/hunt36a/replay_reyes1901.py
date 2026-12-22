#!/usr/bin/env python3
"""Standalone deterministic verifier for CEHM-Carso DLI-1.35 Reyes 1901 packet.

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
    data = json.loads((BASE / "reyes1901_verified.json").read_text(encoding="utf-8"))
    runs = load_tsv(BASE / "reyes1901_runs.tsv")
    key_rows = load_tsv(BASE / "reyes1901_proposed_key.tsv")
    key_map = {r["code"]: r["proposed_letter"] for r in key_rows}

    if len(runs) != 8 or len(data["runs"]) != 8:
        errors.append(f"Expected 8 runs, got tsv={len(runs)} json={len(data['runs'])}")

    total_toks = sum(len(r["tokens"]) for r in data["runs"])
    legible = [t for r in data["runs"] for t in r["tokens"] if t.isdigit()]
    distinct = sorted(set(legible))
    if total_toks != 56 or len(legible) != 55 or len(distinct) != 34:
        errors.append(f"Token counts mismatch: total={total_toks} legible={len(legible)} distinct={len(distinct)}")

    by_id = {r["run_id"]: r for r in data["runs"]}
    rc = by_id["R16965_C"]["tokens"]
    rb = by_id["R16967_B"]["tokens"]
    uc = [int(t) % 10 for t in rc]
    ub = [int(t) % 10 for t in rb]
    if uc != ub or uc != [7, 3, 0, 3, 7, 0, 1]:
        errors.append(f"Mod-10 swap check failed: {uc} vs {ub}")
    p_val = 10.0 ** (-len(uc))
    if abs(p_val - 1e-7) > 1e-12:
        errors.append(f"Unexpected p_val={p_val}")

    # Verify proposed high-plausibility decode for R16965_C and R16967_B
    dec_c = "".join(key_map.get(t, "?") for t in rc)
    dec_b = "".join(key_map.get(t, "?") for t in rb)
    if dec_c != "NARANJO" or dec_b != "NARANJO":
        errors.append(f"NARANJO decode mismatch: R16965_C={dec_c} R16967_B={dec_b}")

    # Verify tentative hypothesis decode for R16965_B
    dec_t = "".join(key_map.get(t, "?") for t in by_id["R16965_B"]["tokens"])
    if dec_t != "TREVIÑO":
        errors.append(f"TREVIÑO tentative decode mismatch: {dec_t}")

    # Verify explicit 16992_A tension under {4,5,6} F2 hypothesis
    f2_map = {(int(k) % 10): v for k, v in key_map.items() if int(k) // 10 in (4, 5, 6)}
    r6 = by_id["R16992_A"]["tokens"]
    dec_r6_f2 = "".join(f2_map.get(int(t) % 10, "?") if int(t) // 10 in (4, 5, 6) else key_map.get(t, "?") for t in r6)
    if dec_r6_f2 != "??NÑNA?":
        errors.append(f"Expected 16992_A F2 tension '??NÑNA?', got {dec_r6_f2!r}")

    # Verify key separation of R16968_A ending in 20
    if by_id["R16968_A"]["tokens"][-1] != "20" or key_map.get("20") != "J":
        errors.append("R16968_A 20=J incompatibility check failed")

    # Verify 9 prior key cross-checks present and all non-coherent
    cc = data["cross_checks_col0_only"]
    if len(cc) != 9 or any(c["coherent_spanish"] for c in cc):
        errors.append(f"Cross-check table mismatch: n={len(cc)}")

    # Verify 21 source scans carry 64-hex SHA-256
    scans = data["source_scans"]
    if len(scans) != 21 or any(len(s["sha256"]) != 64 for s in scans):
        errors.append(f"Source scan inventory mismatch: n={len(scans)}")

    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        return 1

    print(f"Runs: {len(runs)} | Tokens: {total_toks} ({len(legible)} legible, {len(distinct)} distinct)")
    print(f"Mod-10 exact swap (R16965_C vs R16967_B): {uc} | p={p_val:.1e}")
    print(f"Proposed NARANJO: R16965_C={dec_c}, R16967_B={dec_b}")
    print(f"Tentative TREVIÑO: R16965_B={dec_t} (flagged R16992_A F2 tension={dec_r6_f2})")
    print(f"Prior keys excluded (col-0 only): {len(cc)}/9")
    print(f"Source scans SHA-256 entries: {len(scans)}")
    print("REPLAY_OK: 0 errors")
    return 0


if __name__ == "__main__":
    sys.exit(main())
