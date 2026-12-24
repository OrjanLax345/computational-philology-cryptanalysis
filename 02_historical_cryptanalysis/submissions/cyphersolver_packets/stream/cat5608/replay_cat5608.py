#!/usr/bin/env python3
"""Deterministic stdlib-only replay script for Catalogue #5608 (TRAFFIC_CARD_ONLY).

MIT License: Copyright (c) 2026.
"""
from __future__ import annotations

import collections
import json
import math

TOKENS = [
    "Ae", "i", "(2)", "Fro", "(2)", "ée", "ac", "le", "Sr", "(2)", "e",
    "F.", "i", "(2)", "o", "(2)", "P", "roé", "Pm", "so", "(2)", "P.",
]

AZ = "abcdefghijklmnopqrstuvwxyz"
FR_UNI = {
    "e": 17.0, "a": 8.4, "s": 8.1, "i": 7.3, "n": 7.1, "t": 7.1, "r": 6.6,
    "u": 6.2, "l": 5.5, "o": 5.3, "d": 3.7, "c": 3.3, "m": 2.9, "p": 3.0,
    "v": 1.8, "q": 1.4, "f": 1.1, "b": 0.9, "g": 0.9, "h": 0.7, "j": 0.6,
    "x": 0.4, "y": 0.2, "z": 0.3, "w": 0.1, "k": 0.1,
}


def ic_of(seq: str) -> float:
    n = len(seq)
    c = collections.Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def run_stats() -> dict:
    alpha_raw = "".join(ch for t in TOKENS for ch in t if ch.isalpha())
    alpha_norm = alpha_raw.lower().replace("é", "e")
    n = len(alpha_norm)
    assert n == 27

    paren2_prev = [TOKENS[i - 1].rstrip(".")[-1].lower() for i, t in enumerate(TOKENS) if t == "(2)"]
    ior_count = sum(1 for ch in alpha_norm if ch in "ior")
    p_paren2_wo = math.comb(ior_count, len(paren2_prev)) / math.comb(n, len(paren2_prev))
    p_paren2_w = (ior_count / n) ** len(paren2_prev)

    # Repeat-expanded stream (if (2) repeats preceding letter)
    rep_stream = alpha_norm + "".join(paren2_prev)

    # Missing high-frequency French letters {n,t,u,d} and high letters {t..z}
    ntud_mass = sum(FR_UNI[c] for c in "ntud") / 100.0
    p_no_ntud = (1.0 - ntud_mass) ** n
    t_to_z_mass = sum(FR_UNI[c] for c in "tuvwxyz") / 100.0
    p_no_t_to_z = (1.0 - t_to_z_mass) ** n

    # Check 26-letter Caesar / Atbash / Affine footprint coverage
    uniq_norm = sorted(set(alpha_norm))
    best_mass = 0.0
    best_shift = None
    for rev in (False, True):
        for b in range(26):
            mapped = {AZ[((25 - AZ.index(c) if rev else AZ.index(c)) + b) % 26] for c in uniq_norm}
            mass = round(sum(FR_UNI[c] for c in mapped), 1)
            if mass > best_mass:
                best_mass = mass
                best_shift = f"{'R' if rev else 'F'}+{b}"

    # Verify (2) -> X + Caesar sweep reproduces no real French word hit >1 multi-char? Just record count
    vowels = sum(1 for c in alpha_norm if c in "aeiou")
    upper_count = sum(1 for c in alpha_raw if c.isupper())
    acute_count = sum(1 for c in alpha_raw if c == "é")

    return {
        "token_count": len(TOKENS),
        "paren2_count": TOKENS.count("(2)"),
        "alpha_len": n,
        "alpha_norm": alpha_norm,
        "distinct_norm_letters": len(uniq_norm),
        "present_norm_letters": "".join(uniq_norm),
        "distinct_case_accent_symbols": len(set(alpha_raw)),
        "uppercase_count": upper_count,
        "acute_e_count": acute_count,
        "period_count": sum(t.count(".") for t in TOKENS),
        "vowel_count_norm": vowels,
        "vowel_fraction_norm": round(vowels / n, 4),
        "ic_norm_27": round(ic_of(alpha_norm), 6),
        "ic_case_accent_27": round(ic_of(alpha_raw), 6),
        "ic_repeat_expanded_33": round(ic_of(rep_stream), 6),
        "paren2_prev_chars": paren2_prev,
        "ior_count_in_27": ior_count,
        "p_paren2_in_ior_wo_repl": float(f"{p_paren2_wo:.6e}"),
        "p_paren2_in_ior_w_repl": float(f"{p_paren2_w:.6e}"),
        "p_zero_ntud_french": float(f"{p_no_ntud:.6e}"),
        "max_a1z26_value": max(AZ.index(c) + 1 for c in uniq_norm),
        "p_zero_t_to_z_french": float(f"{p_no_t_to_z:.6e}"),
        "top_french_footprint_mass_pct": best_mass,
        "top_french_footprint_shift": best_shift,
    }


if __name__ == "__main__":
    print(json.dumps(run_stats(), indent=2))
