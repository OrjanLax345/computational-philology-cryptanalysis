#!/usr/bin/env python3
"""Standalone, read-only verifier for Cat #10582 & Cat #10583 bare-ink audit and structural metrics.

Runs cleanly from any working directory (including %TEMP%) with zero file writes.
"""

from __future__ import annotations

import collections
import json
import math
import random
import sys
from pathlib import Path


EXPECTED_10582_R1 = [15, 9, 17, 2, 22, 15, 8, 21]
EXPECTED_10582_R2 = [
    10, 24, 10, 26, 14, 8, 18, 25, 11, 27, 12, 3, 21,
    26, 24, 22, 21, 15, 20, 15, 9, 13, 26, 14, 3, 12,
    9, 5, 8, 9, 6, 23, 14, 12, 4, 15, 30, 27, 13,
    26, 25, 11, 3,
]
EXPECTED_10583_RUNS = [
    [22, 21, 29, 12, 4, 5],
    [11, 14, 17, 20, 12, 14],
    [23, 18, 20, 23, 21, 20, 12],
    [21, 22, 12, 20, 23, 7, 3, 8, 3, 8],
    [15, 7, 29, 11, 9, 13, 8],
    [11, 27, 20, "m", 21],
]


def calc_ioc(seq: list[int]) -> float:
    n = len(seq)
    c = collections.Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def calc_entropy(seq: list[int]) -> float:
    n = len(seq)
    c = collections.Counter(seq)
    return -sum((v / n) * math.log2(v / n) for v in c.values())


def pearson_r(xs: list[int], ys: list[int]) -> float:
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den > 0 else 0.0


def homogeneity_chi2(s1: list[int], s2: list[int]) -> float:
    c1 = collections.Counter(s1)
    c2 = collections.Counter(s2)
    n1, n2 = len(s1), len(s2)
    nt = n1 + n2
    stat = 0.0
    for i in range(1, 31):
        tot = c1[i] + c2[i]
        if tot == 0:
            continue
        e1 = tot * n1 / nt
        e2 = tot * n2 / nt
        stat += (c1[i] - e1) ** 2 / e1 + (c2[i] - e2) ** 2 / e2
    return stat


def main() -> int:
    here = Path(__file__).resolve().parent
    json_path = here / "cat10582_verified.json"
    if not json_path.is_file():
        print(f"ERROR: missing {json_path.name}", file=sys.stderr)
        return 1

    data = json.loads(json_path.read_text(encoding="utf-8"))
    assert data["verdict"] == "UNSOLVED_STRUCTURAL_ANALYSIS", f"Unexpected verdict: {data['verdict']}"
    assert data["catalogue_ids"] == [10582, 10583]

    # 1. Verify exact token streams in JSON against canonical bare-ink sequences
    runs_82 = [r["tokens"] for r in data["verified_bare_ink_transcriptions"]["cat10582"]["runs"]]
    runs_83 = [r["tokens"] for r in data["verified_bare_ink_transcriptions"]["cat10583"]["runs"]]
    assert runs_82 == [EXPECTED_10582_R1, EXPECTED_10582_R2], "Mismatch in #10582 runs"
    assert runs_83 == EXPECTED_10583_RUNS, "Mismatch in #10583 runs"

    n82 = [t for r in runs_82 for t in r if isinstance(t, int)]
    n83 = [t for r in runs_83 for t in r if isinstance(t, int)]
    lit83 = [t for r in runs_83 for t in r if not isinstance(t, int)]
    all_num = n82 + n83

    assert len(n82) == 51
    assert len(n83) == 40
    assert lit83 == ["m"]
    assert len(all_num) == 91
    assert max(all_num) == 30
    assert min(all_num) == 2  # index 1 absent after correcting L7p5 OCR '1' -> bare-ink '6'

    # 2. Verify symbol attestation and frequency table
    c1 = collections.Counter(n82)
    c2 = collections.Counter(n83)
    ct = collections.Counter(all_num)
    missing = [i for i in range(1, 31) if ct[i] == 0]
    shared = [i for i in range(1, 31) if c1[i] > 0 and c2[i] > 0]
    only_82 = [i for i in range(1, 31) if c1[i] > 0 and c2[i] == 0]
    only_83 = [i for i in range(1, 31) if c1[i] == 0 and c2[i] > 0]
    ge2 = sum(1 for v in ct.values() if v >= 2)
    singletons = sum(1 for v in ct.values() if v == 1)

    m = data["structural_metrics"]
    assert len(ct) == m["active_distinct_symbols_primary"] == 26
    assert ge2 == m["attested_ge_2x_primary"] == 23
    assert singletons == m["singletons_primary"] == 3
    assert missing == m["missing_indices_primary"] == [1, 16, 19, 28]
    assert shared == m["shared_indices_both_notices"]
    assert only_82 == m["only_10582_indices"]
    assert only_83 == m["only_10583_indices"]

    # 3. Verify IoC, Shannon entropy, and lag-1 adjacent-repeat rate
    ioc_82 = calc_ioc(n82)
    ioc_83 = calc_ioc(n83)
    ioc_all = calc_ioc(all_num)
    ent_all = calc_entropy(all_num)
    assert abs(ioc_82 - m["ioc_10582"]) < 1e-3
    assert abs(ioc_83 - m["ioc_10583"]) < 1e-3
    assert abs(ioc_all - m["ioc_combined"]) < 1e-3
    assert abs(ent_all - m["entropy_combined_bits"]) < 1e-2

    # Split runs at non-integer clear tokens (e.g., literal 'm' in 10583.R6) so pairs across 'm' are not treated as adjacent
    num_segments: list[list[int]] = []
    for r in (runs_82 + runs_83):
        seg: list[int] = []
        for t in r:
            if isinstance(t, int):
                seg.append(t)
            else:
                if seg:
                    num_segments.append(seg)
                    seg = []
        if seg:
            num_segments.append(seg)
    lag1_hits = sum(1 for seg in num_segments for i in range(len(seg) - 1) if seg[i] == seg[i + 1])
    lag1_pairs = sum(max(0, len(seg) - 1) for seg in num_segments)
    assert lag1_hits == m["lag1_adjacent_repeats"] == 0
    assert lag1_pairs == m["lag1_adjacent_pairs"] == 82

    # 4. Verify cross-notice Pearson r (with 10,000-trial permutation test) & homogeneity chi2
    v1 = [c1[i] for i in range(1, 31)]
    v2 = [c2[i] for i in range(1, 31)]
    r_obs = pearson_r(v1, v2)
    assert abs(r_obs - m["cross_notice_pearson_r"]) < 1e-3

    rng = random.Random(42)
    ge_r = 0
    for _ in range(10000):
        p2 = v2[:]
        rng.shuffle(p2)
        if pearson_r(v1, p2) >= r_obs:
            ge_r += 1
    p_r = (ge_r + 1) / 10001.0

    chi2_obs = homogeneity_chi2(n82, n83)
    assert abs(chi2_obs - m["cross_notice_homogeneity_chi2"]) < 1e-2

    # 5. Verify key structural patterns within short runs
    assert runs_82[0][0] == runs_82[0][5] == 15
    assert runs_83[1][1] == runs_83[1][5] == 14
    assert runs_83[2][0] == runs_83[2][3] == 23
    assert runs_83[2][2] == runs_83[2][5] == 20
    assert runs_83[3][6:10] == [3, 8, 3, 8]
    assert runs_83[5][3] == "m"

    # 6. Verify all 52 distinct mod-26 shifts (26 forward + 26 reverse) produce no French clear-text match
    shifts_checked = 0
    for direction in (1, -1):
        for shift in range(26):
            decoded = "".join(
                chr(97 + ((direction * (t - 1) + shift) % 26))
                for t in n82
            )
            shifts_checked += 1
            assert "bonjour" not in decoded and "lettre" not in decoded and "dimanche" not in decoded
    assert shifts_checked == data["cryptanalysis_summary"]["non_homophonic_shifts_mod26"]["tested"] == 52

    print("CAT #10582 & #10583 VERIFICATION PASSED (READ-ONLY)")
    print(f"  Verdict:           {data['verdict']}")
    print(f"  Tokens:            #10582={len(n82)}, #10583={len(n83)} numeric + 1 literal 'm', total={len(all_num)}")
    print(f"  Active symbols:    {len(ct)}/30 ({ge2} attested >=2x, {singletons} singletons); missing={missing}")
    print(f"  IoC / Entropy:     IoC(#10582)={ioc_82:.4f}, IoC(#10583)={ioc_83:.4f}, IoC(all)={ioc_all:.4f}, H={ent_all:.3f} bits")
    print(f"  Lag-1 repeats:     {lag1_hits}/{lag1_pairs} (0.0%)")
    print(f"  Cross-notice r:    r={r_obs:.4f} (10k perm p={p_r:.4f}); homogeneity chi2={chi2_obs:.2f}")
    print(f"  OCR errata logged: {len(data['gallica_ocr_errata'])} confirmed; {len(data['residual_ink_ambiguities'])} residual ink ambiguities")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
