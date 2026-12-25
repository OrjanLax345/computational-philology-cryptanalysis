#!/usr/bin/env python3
"""Deterministic replay of statistical and structural analysis for Catalogue #12210.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
TSV_PATH = HERE / "cat12210_tokens.tsv"


def load_tokens(path: Path = TSV_PATH) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    with path.open("r", encoding="utf-8", newline="") as f:
        lines = [ln for ln in f if ln.strip() and not ln.startswith("#")]
    reader = csv.DictReader(lines, delimiter="\t")
    for row in reader:
        rows.append(row)
    return rows


def chi2_p_mc(obs: list[int], exp: list[float], n_iter: int = 20000, seed: int = 42) -> tuple[float, float]:
    stat = sum((o - e) ** 2 / e for o, e in zip(obs, exp))
    tot = sum(obs)
    probs = [e / sum(exp) for e in exp]
    cdf: list[float] = []
    acc = 0.0
    for p in probs:
        acc += p
        cdf.append(acc)
    rng = random.Random(seed)
    ge = 0
    k = len(obs)
    for _ in range(n_iter):
        c = [0] * k
        for _ in range(tot):
            r = rng.random()
            for j, cv in enumerate(cdf):
                if r <= cv:
                    c[j] += 1
                    break
        s = sum((c[j] - exp[j]) ** 2 / exp[j] for j in range(k))
        if s >= stat:
            ge += 1
    return stat, ge / n_iter


def compute_stats(tokens: list[dict[str, str]]) -> dict:
    nums = [t for t in tokens if t["kind"] == "num"]
    alphas = [t for t in tokens if t["kind"] == "alpha"]
    n4 = [t["base"] for t in nums if len(t["base"]) == 4]
    n4_pad = [t["base"].zfill(4) for t in nums]
    all_ch = "".join(t["base"] for t in alphas)

    # Counts
    page_counts = dict(sorted(Counter(t["page"] for t in tokens).items()))
    style_counts = dict(sorted(Counter(t["style"] for t in tokens).items()))
    num_len_counts = {str(k): v for k, v in sorted(Counter(len(t["base"]) for t in nums).items())}
    alpha_shape_counts = {
        f"len{k}_sup{s or 'none'}": v
        for (k, s), v in sorted(Counter((len(t["base"]), t["sup"]) for t in alphas).items())
    }

    # W=0 and I<=2
    n_ch = len(all_ch)
    w_count = all_ch.count("W")
    i_count = all_ch.count("I")
    p_w0 = (25.0 / 26.0) ** n_ch
    p_i_le2 = sum(
        math.comb(n_ch, k) * ((1.0 / 25.0) ** k) * ((24.0 / 25.0) ** (n_ch - k))
        for k in range(i_count + 1)
    )

    # Remaining 24 letters flatness
    a24 = [c for c in "ABCDEFGHJKLMNOPQRSTUVWXYZ" if c != "W"]
    obs24 = [all_ch.count(c) for c in a24]
    exp24 = [sum(obs24) / 24.0] * 24
    chi2_24, p_24 = chi2_p_mc(obs24, exp24, n_iter=5000, seed=42)

    # Digit position chi2 (Bonferroni x4)
    pad_stats = {}
    for pos in range(4):
        obs = [sum(1 for x in n4_pad if int(x[pos]) == d) for d in range(10)]
        exp = [len(n4_pad) / 10.0] * 10
        st, pv = chi2_p_mc(obs, exp, n_iter=20000, seed=100 + pos)
        pad_stats[f"pos{pos}"] = {
            "counts": obs,
            "chi2": round(st, 2),
            "df": 9,
            "raw_p": round(pv, 5),
            "bonferroni_x4_p": round(min(1.0, 4.0 * pv), 5),
        }

    # 1000-bucket histogram
    vals = [int(t["base"]) for t in nums]
    buckets_1000 = {
        f"{lo:04d}-{lo+999:04d}": sum(1 for v in vals if lo <= v < lo + 1000)
        for lo in range(0, 10000, 1000)
    }

    # 4-digit exact repeats vs uniform 1000..9999
    c_n4 = Counter(n4)
    rep_pairs_n4 = sum(v * (v - 1) // 2 for v in c_n4.values())
    lam = math.comb(len(n4), 2) / 9000.0
    p_rep4 = sum(math.exp(-lam) * (lam ** k) / math.factorial(k) for k in range(rep_pairs_n4, 60))

    # 2-letter sup=2 vs sup='' repeat asymmetry (50,000 permutations)
    sup2_bases = [t["base"] for t in alphas if len(t["base"]) == 2 and t["sup"] == "2"]
    sup0_bases = [t["base"] for t in alphas if len(t["base"]) == 2 and t["sup"] == ""]
    rep_sup2 = sum(v * (v - 1) // 2 for v in Counter(sup2_bases).values())
    rep_sup0 = sum(v * (v - 1) // 2 for v in Counter(sup0_bases).values())
    pool = sup2_bases + sup0_bases
    rng = random.Random(42)
    ge_sup = 0
    n_perm = 50000
    for _ in range(n_perm):
        rng.shuffle(pool)
        if sum(v * (v - 1) // 2 for v in Counter(pool[: len(sup2_bases)]).values()) >= rep_sup2:
            ge_sup += 1

    # 2-letter pair order
    p2 = [t["base"] for t in alphas if len(t["base"]) == 2]
    asc = sum(1 for x in p2 if x[0] < x[1])
    eq = sum(1 for x in p2 if x[0] == x[1])
    desc = sum(1 for x in p2 if x[0] > x[1])
    n_ord = asc + desc
    p_ord = 2.0 * sum(math.comb(n_ord, k) * (0.5 ** n_ord) for k in range(min(asc, desc) + 1))

    # 4-digit hi > lo
    hi_gt_lo = sum(1 for x in n4 if int(x[:2]) > int(x[2:]))
    hi_lt_lo = sum(1 for x in n4 if int(x[:2]) < int(x[2:]))
    n_hl = hi_gt_lo + hi_lt_lo
    p_hl = 2.0 * sum(math.comb(n_hl, k) * (0.5 ** n_hl) for k in range(min(hi_gt_lo, hi_lt_lo) + 1))

    # Style runs (excluding single mixed-font compositor slip)
    sseq = [t["style"] for t in tokens if t["style"] in ("I", "R")]
    n1, n2 = sseq.count("I"), sseq.count("R")
    obs_runs = 1 + sum(1 for i in range(len(sseq) - 1) if sseq[i] != sseq[i + 1])
    mu_r = 2.0 * n1 * n2 / (n1 + n2) + 1.0
    var_r = 2.0 * n1 * n2 * (2.0 * n1 * n2 - n1 - n2) / (((n1 + n2) ** 2) * (n1 + n2 - 1))
    z_r = (obs_runs - mu_r) / math.sqrt(var_r)

    # Exact repeated tokens style agreement
    tok_styles: dict[str, list[str]] = {}
    for t in tokens:
        if t["style"] in ("I", "R"):
            tok_styles.setdefault(t["token"], []).append(t["style"])
    rep_toks = {k: v for k, v in tok_styles.items() if len(v) > 1}
    same_style_reps = sum(1 for v in rep_toks.values() if len(set(v)) == 1)

    # Exact bigram repeats
    bigs = Counter((tokens[i]["token"], tokens[i + 1]["token"]) for i in range(len(tokens) - 1))
    rep_bigs = [[k[0], k[1], v] for k, v in sorted(bigs.items()) if v > 1]

    # sup=4 -> next alpha check
    sup4_next = [
        tokens[i + 1]["kind"]
        for i in range(len(tokens) - 1)
        if tokens[i]["kind"] == "alpha" and tokens[i]["sup"] == "4"
    ]
    sup4_alpha = sum(1 for x in sup4_next if x == "alpha")
    p_a = len(alphas) / (len(tokens) - 1)
    p_sup4_raw = p_a ** len(sup4_next)

    # Simple affine attack (312 tests) against French letter frequencies
    fr_freq = {
        "E": 0.147, "A": 0.076, "I": 0.075, "S": 0.079, "N": 0.071, "R": 0.066,
        "T": 0.072, "O": 0.054, "L": 0.055, "U": 0.063, "D": 0.037, "C": 0.033,
        "M": 0.030, "P": 0.025, "V": 0.016, "Q": 0.014, "F": 0.011, "B": 0.009,
        "G": 0.009, "H": 0.007, "J": 0.005, "X": 0.004, "Y": 0.003, "Z": 0.001,
        "K": 0.001, "W": 0.0005,
    }
    az = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    best_fr = max(
        (
            sum(fr_freq[az[(a * (ord(c) - 65) + b) % 26]] for c in all_ch) / len(all_ch),
            a,
            b,
        )
        for a in (1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25)
        for b in range(26)
    )

    # IC of alpha chars
    ic_alpha = sum(v * (v - 1) for v in Counter(all_ch).values()) / (n_ch * (n_ch - 1))

    return {
        "total_tokens": len(tokens),
        "numeric_tokens": len(nums),
        "alpha_tokens": len(alphas),
        "alpha_letters_total": n_ch,
        "page_counts": page_counts,
        "style_counts": style_counts,
        "num_length_counts": num_len_counts,
        "alpha_shape_counts": alpha_shape_counts,
        "buckets_1000": buckets_1000,
        "short_numbers_sorted": sorted(int(t["base"]) for t in nums if len(t["base"]) < 4),
        "alpha_ic": round(ic_alpha, 5),
        "w_count": w_count,
        "w_zero_p_raw": float(f"{p_w0:.3e}"),
        "w_zero_p_bonf_x26": float(f"{min(1.0, 26.0 * p_w0):.3e}"),
        "i_count": i_count,
        "i_le2_p_raw": float(f"{p_i_le2:.3e}"),
        "i_le2_p_bonf_x25": float(f"{min(1.0, 25.0 * p_i_le2):.3e}"),
        "alpha24_flatness": {"chi2": round(chi2_24, 2), "df": 23, "p_mc": round(p_24, 4)},
        "digit_positions_padded": pad_stats,
        "num4_repeat_pairs": rep_pairs_n4,
        "num4_repeat_expected_uniform": round(lam, 2),
        "num4_repeat_poisson_p": float(f"{p_rep4:.3e}"),
        "sup2_vs_sup0_repeats": {
            "sup2_n": len(sup2_bases),
            "sup2_unique": len(set(sup2_bases)),
            "sup2_pairs": rep_sup2,
            "sup0_n": len(sup0_bases),
            "sup0_unique": len(set(sup0_bases)),
            "sup0_pairs": rep_sup0,
            "perm_iterations": n_perm,
            "perm_exceedances": ge_sup,
            "perm_p_upper_bound": round(1.0 / n_perm, 6) if ge_sup == 0 else round(ge_sup / n_perm, 5),
        },
        "two_letter_order": {"asc": asc, "eq": eq, "desc": desc, "two_sided_p": round(p_ord, 5)},
        "num4_hi_vs_lo": {"hi_gt_lo": hi_gt_lo, "hi_lt_lo": hi_lt_lo, "two_sided_p": round(p_hl, 5)},
        "style_runs_excl_mixed": {"runs": obs_runs, "expected": round(mu_r, 1), "z": round(z_r, 2)},
        "repeated_exact_tokens_style": {"total_repeated_types": len(rep_toks), "same_style": same_style_reps},
        "exact_bigram_repeats": rep_bigs,
        "sup4_next_alpha": {
            "alpha": sup4_alpha,
            "total": len(sup4_next),
            "raw_p": round(p_sup4_raw, 4),
            "bonferroni_x6_p": round(min(1.0, 6.0 * p_sup4_raw), 4),
        },
        "best_affine_fr": {"score": round(best_fr[0], 4), "a": best_fr[1], "b": best_fr[2], "trials": 312},
    }


if __name__ == "__main__":
    stats = compute_stats(load_tokens())
    print(json.dumps(stats, indent=2, ensure_ascii=False))
