#!/usr/bin/env python3
"""Deterministic stdlib-only replay script for E17-166 (cat #11880, Διοικητικόν 1922).

Reproduces every quantitative metric on the 20-group (83-digit) ciphertext,
length comparisons against the matched archival plaintext draft E17-164 (Prot. 2476,
20 January 1922, 5:30 PM Julian), digit/prefix statistics, negative classical
cipher checks, and a seeded 100,000-trial Monte Carlo test for 3-digit prefix
and exact-duplicate clustering among the 17 four-digit groups.

No group-level codebook inversion is claimed; verdict is TRAFFIC_CARD_ONLY
(archival plaintext draft matched via Prot. 2476 & doc 3378).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import collections
import json
import math
import random
from typing import Any

TARGET_ID = 11880
CODE_INDICATOR = "Διοικητικόν 1922"
PROTOCOL_NUMBER = 2476
REF_DOC_NUMBER = 3378
MC_SEED = 20261224
MC_TRIALS = 100000

GROUPS: list[str] = [
    "2097", "0804", "5049", "6785", "08005", "8168",
    "1334", "3372", "9431", "5819", "3372", "3448",
    "5781", "3379", "2364", "2915", "2132", "0801",
    "68635", "79368",
]

# Archival plaintext draft E17-164 (object 43992, rep 80243), between
# 'Υπουργ. Στρατιωτικών' and 'stop. Τηλεγραφήσατε ενεργείας σας.'
PT_FULL = "παρακαλούμεν αντικαταστήσετε αμέσως διευθύνοντα γραφείου Σουφλίου Νικ. Κοντόν ον θέσατε διαθέσιμον"
PT_NO_PAR = "αντικαταστήσετε αμέσως διευθύνοντα γραφείου Σουφλίου Νικ. Κοντόν ον θέσατε διαθέσιμον"
G24 = "ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ"

ACCENT_MAP = str.maketrans("ΆΈΉΊΌΎΏΑΕΗΙΟΥΩΣς", "ΑΕΗΙΟΥΩΑΕΗΙΟΥΩΣΣ")


def normalize_greek(s: str) -> str:
    return "".join(ch for ch in s.upper().translate(ACCENT_MAP) if ch.isalpha())


def run_replay() -> dict[str, Any]:
    stream = "".join(GROUPS)
    n_digits = len(stream)
    assert len(GROUPS) == 20
    assert n_digits == 83

    g4 = [g for g in GROUPS if len(g) == 4]
    g5 = [g for g in GROUPS if len(g) == 5]
    assert len(g4) == 17 and len(g5) == 3

    dc = collections.Counter(stream)
    digit_ic = round(sum(v * (v - 1) for v in dc.values()) / (n_digits * (n_digits - 1)), 4)
    digit_ent = round(-sum((v / n_digits) * math.log2(v / n_digits) for v in dc.values()), 4)

    # Prefix and duplicate structure (4-digit groups)
    p3_pairs = sum(
        1 for i in range(len(g4)) for j in range(i + 1, len(g4)) if g4[i][:3] == g4[j][:3]
    )
    exact_pairs = sum(
        1 for i in range(len(g4)) for j in range(i + 1, len(g4)) if g4[i] == g4[j]
    )
    p3_repeats = {
        k: v for k, v in sorted(collections.Counter(g[:3] for g in g4).items()) if v > 1
    }
    exact_repeats = {
        k: v for k, v in sorted(collections.Counter(GROUPS).items()) if v > 1
    }

    # Seeded Monte Carlo baseline for 17 uniform random integers in [0, 9999]
    rng = random.Random(MC_SEED)
    p3_ge = 0
    ex_ge = 0
    for _ in range(MC_TRIALS):
        samp = [rng.randrange(10000) for _ in range(len(g4))]
        c3 = collections.Counter(x // 10 for x in samp)
        cx = collections.Counter(samp)
        if sum(v * (v - 1) // 2 for v in c3.values()) >= p3_pairs:
            p3_ge += 1
        if sum(v * (v - 1) // 2 for v in cx.values()) >= exact_pairs:
            ex_ge += 1
    mc_p_p3 = round((p3_ge + 1) / (MC_TRIALS + 1), 6)
    mc_p_exact = round((ex_ge + 1) / (MC_TRIALS + 1), 6)

    # Pair-split tests (rules out 5x5 Polybius and simple 2-digit A1Z26)
    pairs0 = [stream[i : i + 2] for i in range(0, len(stream) - 1, 2)]
    pairs1 = [stream[i : i + 2] for i in range(1, len(stream) - 1, 2)]
    p0_cnt = collections.Counter(pairs0)
    p0_ic = round(
        sum(v * (v - 1) for v in p0_cnt.values()) / (len(pairs0) * (len(pairs0) - 1)), 4
    )

    # Greek plaintext lengths from E17-164 draft
    pt_full_norm = normalize_greek(PT_FULL)
    pt_nopar_norm = normalize_greek(PT_NO_PAR)

    # Simple additive constant checks (1922, 2476, 3378)
    mod_sub = {
        str(k): [(int(g) - k) % (10 ** len(g)) for g in GROUPS]
        for k in (1922, PROTOCOL_NUMBER, REF_DOC_NUMBER)
    }

    return {
        "target_id": TARGET_ID,
        "code_indicator": CODE_INDICATOR,
        "protocol_number": PROTOCOL_NUMBER,
        "ref_doc_number": REF_DOC_NUMBER,
        "groups": GROUPS,
        "group_count": len(GROUPS),
        "four_digit_count": len(g4),
        "five_digit_count": len(g5),
        "five_digit_groups": g5,
        "total_digits": n_digits,
        "digit_counts": {d: dc[d] for d in "0123456789"},
        "digit_ic": digit_ic,
        "digit_entropy_bits": digit_ent,
        "four_digit_min": min(int(g) for g in g4),
        "four_digit_max": max(int(g) for g in g4),
        "cluster_080x": [g for g in GROUPS if g.startswith("080")],
        "cluster_337x": [g for g in GROUPS if g.startswith("337")],
        "prefix3_pairs_4d": p3_pairs,
        "prefix3_repeats_4d": p3_repeats,
        "exact_duplicate_pairs_4d": exact_pairs,
        "exact_repeats": exact_repeats,
        "mc_seed": MC_SEED,
        "mc_trials": MC_TRIALS,
        "mc_p_prefix3_clustering": mc_p_p3,
        "mc_p_exact_duplicate": mc_p_exact,
        "pair_test_offset0_count": len(pairs0),
        "pair_test_offset0_unique": len(set(pairs0)),
        "pair_test_offset0_ic": p0_ic,
        "pair_test_offset0_max": max(int(p) for p in pairs0),
        "pair_test_offset1_unique": len(set(pairs1)),
        "draft_pt_full_words": len(PT_FULL.split()),
        "draft_pt_full_letters": len(pt_full_norm),
        "draft_pt_nopar_words": len(PT_NO_PAR.split()),
        "draft_pt_nopar_letters": len(pt_nopar_norm),
        "negative_checks": {
            "group_values_mod24": "".join(G24[int(g) % 24] for g in GROUPS),
            "digit_sums_mod24": "".join(G24[sum(int(c) for c in g) % 24] for g in GROUPS),
            "last2_mod24": "".join(G24[int(g[-2:]) % 24] for g in GROUPS),
            "modular_subtractions": mod_sub,
        },
    }


def main() -> int:
    print(json.dumps(run_replay(), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
