#!/usr/bin/env python3
"""Deterministic replay of statistical and sibling-key tests for Catalogue #12205.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
import math
import random
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
TSV_PATH = HERE / "cat12205_tokens.tsv"

# Armorer-Ormonde 1656 key reconstructed from Clarendon III nos. 342 (p. 122) & 370 (p. 130)
# (visually checked on scans n141 and n149; Cooper/Gilby/Hopton/Sydneham/Musgrave/Pyle)
# plus no. 336 OCR (Ihon Burk / Blubeard)
ARMORER_342_370 = {
    3: "A", 4: "A", 5: "A",
    6: "B", 7: "B",
    9: "C",
    11: "D",
    14: "E", 15: "E", 16: "E",
    21: "G",
    23: "H",
    25: "I",
    30: "K",
    31: "L", 32: "L",
    34: "M",
    36: "N",
    39: "O", 40: "O",
    43: "P", 45: "P",
    49: "R", 50: "R",
    51: "S", 52: "S",
    54: "T",
    57: "U", 58: "U", 59: "U",
    67: "Y",
}

EN_FREQ = {
    "E": 12.7, "T": 9.1, "A": 8.2, "O": 7.5, "I": 7.0, "N": 6.7, "S": 6.3, "H": 6.1,
    "R": 6.0, "D": 4.3, "L": 4.0, "C": 2.8, "U": 2.8, "M": 2.4, "W": 2.4, "F": 2.2,
    "G": 2.0, "Y": 2.0, "P": 1.9, "B": 1.5, "V": 1.0, "K": 0.8, "J": 0.2, "X": 0.2,
    "Q": 0.1, "Z": 0.1,
}


def load_tokens(path: Path = TSV_PATH) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        lines = [ln for ln in f if ln.strip() and not ln.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def compute_stats(rows: list[dict[str, str]]) -> dict:
    name_rows = [r for r in rows if r["kind"] == "name_letter"]
    code_rows = [r for r in rows if r["kind"] == "code_word"]
    vals = [int(r["value"]) for r in name_rows]
    names: dict[str, list[int]] = {}
    for r in name_rows:
        names.setdefault(r["segment"], []).append(int(r["value"]))

    bins = [sum(1 for x in vals if lo <= x < lo + 20) for lo in range(0, 100, 20)]
    exp = len(vals) / 5.0
    chi2 = sum((o - exp) ** 2 / exp for o in bins)
    rng = random.Random(42)
    ge = 0
    for _ in range(20000):
        sim = [0] * 5
        for _ in range(len(vals)):
            sim[rng.randrange(5)] += 1
        if sum((o - exp) ** 2 / exp for o in sim) >= chi2:
            ge += 1

    c_1d = sum(1 for x in vals if x < 10)
    p_1d = sum(math.comb(len(vals), k) * (0.09 ** k) * (0.91 ** (len(vals) - k)) for k in range(c_1d, len(vals) + 1))

    c_one = names["C_one"]
    c_one_le9 = sum(1 for x in c_one if x <= 9)
    p_cone_raw = sum(math.comb(len(c_one), k) * (0.09 ** k) * (0.91 ** (len(c_one) - k)) for k in range(c_one_le9, len(c_one) + 1))

    rep_pairs = sum(v * (v - 1) // 2 for v in Counter(vals).values())
    lam = math.comb(len(vals), 2) / 99.0
    p_rep = sum(math.exp(-lam) * (lam ** k) / math.factorial(k) for k in range(rep_pairs, 50))

    # Apply Armorer 342/370 table
    armorer_decodes = {
        k: " ".join(ARMORER_342_370.get(n, f"[{n}]") for n in seq)
        for k, seq in names.items()
    }
    armorer_mapped = sum(1 for x in vals if x in ARMORER_342_370)

    # Affine mod 26/25/24 sweeps
    affine = {}
    for label, alph in [
        ("AZ26", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"),
        ("NOJ25", "ABCDEFGHIKLMNOPQRSTUVWXYZ"),
        ("NOJV24", "ABCDEFGHIKLMNOPQRSTUWXYZ"),
    ]:
        m = len(alph)
        best = (-1.0, 0, 0, "", "")
        trials = 0
        for a in range(1, m):
            if math.gcd(a, m) != 1:
                continue
            for b in range(m):
                trials += 1
                sc = sum(EN_FREQ[alph[(a * n + b) % m]] for n in vals) / len(vals)
                if sc > best[0]:
                    e = "".join(alph[(a * n + b) % m] for n in names["E_county"])
                    c = "".join(alph[(a * n + b) % m] for n in names["C_one"])
                    best = (sc, a, b, e, c)
        affine[label] = {
            "trials": trials,
            "best_score": round(best[0], 2),
            "a": best[1],
            "b": best[2],
            "E_county": best[3],
            "C_one": best[4],
        }

    return {
        "total_rows": len(rows),
        "name_groups": len(name_rows),
        "code_groups": len(code_rows),
        "unique_name_values": len(set(vals)),
        "min_name_value": min(vals),
        "max_name_value": max(vals),
        "bins_20wide": bins,
        "bins_chi2": round(chi2, 2),
        "bins_mc_p": round(ge / 20000.0, 4),
        "single_digit_count": c_1d,
        "single_digit_p": round(p_1d, 4),
        "c_one_le9": c_one_le9,
        "c_one_le9_raw_p": float(f"{p_cone_raw:.3e}"),
        "c_one_le9_bonf_x7_p": float(f"{min(1.0, 7.0 * p_cone_raw):.3e}"),
        "repeat_pairs": rep_pairs,
        "repeat_expected_uniform_99": round(lam, 2),
        "repeat_poisson_p": round(p_rep, 4),
        "armorer_mapped_tokens": armorer_mapped,
        "armorer_decodes": armorer_decodes,
        "affine_sweeps": affine,
    }


if __name__ == "__main__":
    print(json.dumps(compute_stats(load_tokens()), indent=2))
