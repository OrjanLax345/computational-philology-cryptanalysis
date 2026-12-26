#!/usr/bin/env python3
"""Standalone, strictly read-only verifier for Cat #12234 structural analysis.

Target: Soviet six-figure radiogram RAK -> 5SN no. 8302 ('sledite'),
Lwow reception 1511 of 27 November 1921 (CAW-WBH I.301.8.664/3, PDF pp. 112-113).

Properties:
- Zero writes, zero network calls, zero third-party dependencies (stdlib only).
- Self-contained verbatim raw-ink transcription (exits 0 from any directory,
  including when copied alone into a temporary folder).
- Exact (ge + 1) / (N + 1) permutation p-values with N = 5,000 shuffles.
- If cat12234_verified.json sits alongside this script, cross-checks all fields.
"""

import itertools
import json
import math
import pathlib
import random
import re
from collections import Counter, defaultdict

# Verbatim raw-ink transcription from native scans (p. 112: 2648x3976; p. 113: 2567x4186).
# 4x visual spot-check on p. 113 r02 token 1 confirms '4:1066?' (5 digits with Hughes colon ':'),
# yielding 186 strictly clean 6-digit groups + 18 irregular/flagged tokens = 204 total tokens.
P112_ROWS = [
    "079495 226324 328547 004720 954755",
    "662420 644504 280675 629566 477567 325427 744369 854858 033946",
    "908807 457761 775995 217061 597542 865945 034751 665819 884080 289447",
    "996486 678436 444137 604720 834642 996966 658261 628684 375820 578547",
    "815820 044779 666761 894683 4782667? 879861 228521 474222 076959 614841",
    "984820 71347? [gap] 250420 346462 984922",
    "9550268? 678876 228244 658667 375643 307647 985948 038455 6549642?",
    "986966 958261 629873 225746 786637 607120 074140 604627 748668",
    "407220 899186 625148 728847 064720 647540 032064 595593 610868 776174",
    "419346 348051 618438 938881 074635 985268 576644 027708 615636 594222",
    "884466 0388448? 834861 595263 336568 878695 309933 346444 647129",
    '734643 835727 574373 207761 609497 "15146? 715743 028545 858862',
    "666640 984704 356721 879597 207546 694937 644460 834165 804664 524708",
    "238463 719866 379858 724761 975720 856343 732054 994085 388263",
]

P113_ROWS = [
    "035283 585867 774921 717314 666565 952130 524707 500759 675167",
    "4:1066? 326148 074229 [gap] 644860 834642 996966 658261 629567",
    "4051266? 784851 694020 734841 686740 984068 606049 038407 206361 698661",
    "018168 684086 863628 59;8761? 380857 647480 259751 774744 698050",
    "676377 933640 867783 577240 079009 288551 356461 066648 086342",
    "34664? 745003 280321 8051573? 479357 325428 764957 688360 548;204?",
    "296822 70704? 476761 865469 7348877? 674365 774983 426059 915208",
    "475036 578847 74892? 044748 942136 576767 [gap] 879985",
    '375366 784823 615255 "046368? 853643 9:87703? 288920 087474',
    '"88551? 356461',
]

# Six Hughes-tape punctuation/figure-shift tokens tested strictly as a sensitivity check
HUGHES_CLEAN_MAP = {
    '"15146?': "215146",
    "59;8761?": "598761",
    "548;204?": "548204",
    '"046368?': "046368",
    "9:87703?": "987703",
    '"88551?': "288551",
}

KWADRAT_PENCIL_CHECKS = [
    ("079495", "7444"),
    ("226324", "0218"),
    ("328547", "9127"),
    ("004720", "0472"),
    ("954755", "6980"),
    ("662420", "0282"),
    ("644504", "8096"),
]


def parse_tokens(rows):
    raw_items = []
    for row in rows:
        for tok in row.split():
            raw_items.append(tok)
    return raw_items


def ic_scaled(seq, alpha):
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return alpha * sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def chi2_two(c1, c2, n1, n2):
    val = 0.0
    for d in "0123456789":
        tot = c1[d] + c2[d]
        if tot > 0:
            e1 = tot * n1 / (n1 + n2)
            e2 = tot * n2 / (n1 + n2)
            val += (c1[d] - e1) ** 2 / e1 + (c2[d] - e2) ** 2 / e2
    return val


def count_phase_repeats(run_list, mask_set):
    bp = defaultdict(list)
    for ri, r in enumerate(run_list):
        for i in range(len(r) - 1):
            if (ri, i) in mask_set or (ri, i + 1) in mask_set:
                continue
            bp[(r[i], r[i + 1])].append(i % 3)
    same_p = 0
    diff_p = 0
    for phs in bp.values():
        for a, b in itertools.combinations(phs, 2):
            if a == b:
                same_p += 1
            else:
                diff_p += 1
    return same_p, diff_p


def adjacency_context_test(run_list, mask_set, n_perm, rng):
    lc, rc, cnt = defaultdict(Counter), defaultdict(Counter), Counter()
    for ri, r in enumerate(run_list):
        for i, tok in enumerate(r):
            if (ri, i) in mask_set:
                continue
            v = int(tok)
            cnt[v] += 1
            if i > 0 and (ri, i - 1) not in mask_set:
                lc[v][int(r[i - 1])] += 1
            if i + 1 < len(r) and (ri, i + 1) not in mask_set:
                rc[v][int(r[i + 1])] += 1

    def csim(a, b):
        def cs(c1, c2):
            ks = set(c1) & set(c2)
            if not ks:
                return 0.0
            d1 = sum(v * v for v in c1.values())
            d2 = sum(v * v for v in c2.values())
            return sum(c1[k] * c2[k] for k in ks) / math.sqrt(d1 * d2)
        return 0.5 * (cs(lc[a], lc[b]) + cs(rc[a], rc[b]))

    active = sorted(t for t, v in cnt.items() if v >= 3)
    idx_of = {t: i for i, t in enumerate(active)}
    mat = [[0.0] * len(active) for _ in range(len(active))]
    for i, a in enumerate(active):
        for j in range(i + 1, len(active)):
            mat[i][j] = mat[j][i] = csim(a, active[j])

    edges = []
    seen = set()
    for x in active:
        y = (x + 1) % 100
        if y in idx_of:
            pr = (min(idx_of[x], idx_of[y]), max(idx_of[x], idx_of[y]))
            if pr not in seen:
                seen.add(pr)
                edges.append(pr)

    obs = sum(mat[i][j] for i, j in edges) / len(edges)
    perm = list(range(len(active)))
    ge = 0
    nulls = []
    for _ in range(n_perm):
        rng.shuffle(perm)
        val = sum(mat[perm[i]][perm[j]] for i, j in edges) / len(edges)
        nulls.append(val)
        if val >= obs:
            ge += 1
    mu = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((v - mu) ** 2 for v in nulls) / len(nulls))
    return {
        "n_edges": len(edges),
        "obs": round(obs, 4),
        "null_mean": round(mu, 4),
        "z": round((obs - mu) / (sd + 1e-12), 2),
        "ge": ge,
        "p_exact": round((ge + 1) / (n_perm + 1), 5),
    }


def cross_slot_cosine_test(a_list, b_list, n_perm, rng):
    a_int = [int(x) for x in a_list]
    b_int = [int(x) for x in b_list]

    def cos100(xs, ys):
        cx, cy = Counter(xs), Counter(ys)
        num = sum(cx[k] * cy[k] for k in range(100))
        dx = sum(v * v for v in cx.values())
        dy = sum(v * v for v in cy.values())
        return num / (math.sqrt(dx * dy) + 1e-12)

    obs = cos100(a_int, b_int)
    ge = 0
    nulls = []
    for _ in range(n_perm):
        rp = [list(range(10)) for _ in range(10)]
        for row in rp:
            rng.shuffle(row)
        bp = [(x // 10) * 10 + rp[x // 10][x % 10] for x in b_int]
        val = cos100(a_int, bp)
        nulls.append(val)
        if val >= obs:
            ge += 1
    return {
        "obs": round(obs, 4),
        "null_mean": round(sum(nulls) / len(nulls), 4),
        "ge": ge,
        "p_exact": round((ge + 1) / (n_perm + 1), 5),
    }


def compute_all(n_perm=5000, seed=20261226):
    p112_raw = parse_tokens(P112_ROWS)
    p113_raw = parse_tokens(P113_ROWS)
    p112_toks = [t for t in p112_raw if t != "[gap]"]
    p113_toks = [t for t in p113_raw if t != "[gap]"]
    all_toks = p112_toks + p113_toks

    p112_clean = [t for t in p112_toks if len(t) == 6 and t.isdigit()]
    p113_clean = [t for t in p113_toks if len(t) == 6 and t.isdigit()]
    clean = p112_clean + p113_clean

    # Unbroken clean runs (never bridging across [gap] or irregular tokens)
    runs = []
    cur = []
    for tok in p112_raw + p113_raw:
        if len(tok) == 6 and tok.isdigit():
            cur.extend([tok[0:2], tok[2:4], tok[4:6]])
        else:
            if cur:
                runs.append(cur)
                cur = []
    if cur:
        runs.append(cur)

    # Verify Polish Bureau Kwadrat-rule pencil notes on p. 112 rows 1-2
    for grp, exp in KWADRAT_PENCIL_CHECKS:
        a, b, c, d, e, f = [int(x) for x in grp]
        got = f"{(b - a) % 10}{(c - f) % 10}{(d - a) % 10}{(e - f) % 10}"
        assert got == exp, f"Kwadrat pencil mismatch {grp}: {got} != {exp}"

    s1 = [g[0:2] for g in clean]
    s2 = [g[2:4] for g in clean]
    s3 = [g[4:6] for g in clean]
    all_pairs = [g[i : i + 2] for g in clean for i in (0, 2, 4)]
    pairs_2345 = [g[i : i + 2] for g in clean for i in (1, 3)]
    pairs_kwad = [
        f"{(int(g[1]) - int(g[0])) % 10}{(int(g[2]) - int(g[5])) % 10}" for g in clean
    ] + [
        f"{(int(g[3]) - int(g[0])) % 10}{(int(g[4]) - int(g[5])) % 10}" for g in clean
    ]

    p1 = Counter(g[0] for g in clean)
    p2 = Counter(g[1] for g in clean)
    p3 = Counter(g[2] for g in clean)
    p4 = Counter(g[3] for g in clean)
    p5 = Counter(g[4] for g in clean)
    p6 = Counter(g[5] for g in clean)

    ones_by_slot = [p1["1"], p3["1"], p5["1"]]
    even_by_slot = [
        sum(p1[d] for d in "02468"),
        sum(p3[d] for d in "02468"),
        sum(p5[d] for d in "02468"),
    ]

    # Verify k=00 maximizes global even-tens across all 100 mod-100 shifts
    all_ints = [int(x) for x in all_pairs]
    max_even_shift = max(
        sum(1 for v in all_ints if (((v + k) % 100) // 10) % 2 == 0)
        for k in range(100)
    )
    assert sum(even_by_slot) == max_even_shift

    tens_chi2 = {
        "p1_p3": round(chi2_two(p1, p3, len(clean), len(clean)), 2),
        "p1_p5": round(chi2_two(p1, p5, len(clean), len(clean)), 2),
        "p3_p5": round(chi2_two(p3, p5, len(clean), len(clean)), 2),
    }
    ones_chi2 = {
        "p2_p4": round(chi2_two(p2, p4, len(clean), len(clean)), 2),
        "p2_p6": round(chi2_two(p2, p6, len(clean), len(clean)), 2),
        "p4_p6": round(chi2_two(p4, p6, len(clean), len(clean)), 2),
    }
    sheet_chi2 = [
        round(
            chi2_two(
                Counter(g[i] for g in p112_clean),
                Counter(g[i] for g in p113_clean),
                len(p112_clean),
                len(p113_clean),
            ),
            2,
        )
        for i in range(6)
    ]

    # Exact in-phase repeat checks
    joined_all = " ".join(all_toks)
    assert joined_all.count("834642 996966 658261 62") == 2
    assert "986966 958261 62" in joined_all
    assert "288551 356461" in joined_all
    assert '"88551? 356461' in joined_all

    # Locate the 3x repeat spans programmatically inside unbroken runs
    rep_pos = set()
    for ri, r in enumerate(runs):
        for i in range(len(r) - 6):
            if r[i + 1 : i + 3] == ["69", "66"] and r[i + 4 : i + 7] == ["82", "61", "62"]:
                start = max(0, i - 3) if (i >= 3 and r[i - 3 : i] == ["83", "46", "42"]) else i
                for k in range(start, i + 7):
                    rep_pos.add((ri, k))
    assert len(rep_pos) == 27

    # Slot-specific symbol inventory
    slot_sym_cnt = Counter((sl, g[2 * sl : 2 * sl + 2]) for g in clean for sl in range(3))

    # Deterministic N=5,000 permutation tests
    rng = random.Random(seed)
    ic_s1 = ic_scaled(s1, 100)
    ic_s2 = ic_scaled(s2, 100)
    ic_s3 = ic_scaled(s3, 100)
    obs_ic_range = max(ic_s1, ic_s2, ic_s3) - min(ic_s1, ic_s2, ic_s3)

    pool = list(all_pairs)
    ge_ic_range = 0
    for _ in range(n_perm):
        rng.shuffle(pool)
        a, b, c = pool[: len(clean)], pool[len(clean) : 2 * len(clean)], pool[2 * len(clean) :]
        d = max(ic_scaled(a, 100), ic_scaled(b, 100), ic_scaled(c, 100)) - min(
            ic_scaled(a, 100), ic_scaled(b, 100), ic_scaled(c, 100)
        )
        if d >= obs_ic_range:
            ge_ic_range += 1

    run_lens = [len(r) for r in runs]
    obs_bigs = [(r[i], r[i + 1]) for r in runs for i in range(len(r) - 1)]
    obs_bic = ic_scaled(obs_bigs, 10000)

    trans_obs = {0: [], 1: [], 2: []}
    for r in runs:
        for i in range(len(r) - 1):
            trans_obs[i % 3].append((r[i], r[i + 1]))
    obs_t_bic = {k: ic_scaled(v, 10000) for k, v in trans_obs.items()}

    # Lag-1 self-repeats: both exact slot-analytical and global-pooled expectations
    obs_l1 = sum(1 for a, b in obs_bigs if a == b)
    c1, c2, c3, ca = Counter(s1), Counter(s2), Counter(s3), Counter(all_pairs)
    n_c = len(clean)
    exp_l1_slot = (
        len(trans_obs[0]) * sum(c1[k] * c2[k] for k in ca) / (n_c * n_c)
        + len(trans_obs[1]) * sum(c2[k] * c3[k] for k in ca) / (n_c * n_c)
        + len(trans_obs[2]) * sum(c3[k] * c1[k] for k in ca) / (n_c * n_c)
    )
    n_p = len(all_pairs)
    exp_l1_global = len(obs_bigs) * sum(v * (v - 1) for v in ca.values()) / (n_p * (n_p - 1))

    obs_sp, obs_dp = count_phase_repeats(runs, set())
    obs_sp_ex, obs_dp_ex = count_phase_repeats(runs, rep_pos)

    null_bic, null_l1 = [], []
    null_t = {0: [], 1: [], 2: []}
    null_sp, null_dp, null_sp_ex, null_dp_ex = [], [], [], []
    for _ in range(n_perm):
        a, b, c = list(s1), list(s2), list(s3)
        rng.shuffle(a)
        rng.shuffle(b)
        rng.shuffle(c)
        flat = [x for trip in zip(a, b, c) for x in trip]
        pos = 0
        nr = []
        for rl in run_lens:
            nr.append(flat[pos : pos + rl])
            pos += rl
        nb = [(r[i], r[i + 1]) for r in nr for i in range(len(r) - 1)]
        null_bic.append(ic_scaled(nb, 10000))
        null_l1.append(sum(1 for x, y in nb if x == y))
        nt = {0: [], 1: [], 2: []}
        for r in nr:
            for i in range(len(r) - 1):
                nt[i % 3].append((r[i], r[i + 1]))
        for k in (0, 1, 2):
            null_t[k].append(ic_scaled(nt[k], 10000))
        sp0, dp0 = count_phase_repeats(nr, set())
        sp1, dp1 = count_phase_repeats(nr, rep_pos)
        null_sp.append(sp0)
        null_dp.append(dp0)
        null_sp_ex.append(sp1)
        null_dp_ex.append(dp1)

    def summarize_perm(nulls, obs_val):
        ge = sum(1 for x in nulls if x >= obs_val)
        return {
            "obs": round(obs_val, 2),
            "null_mean": round(sum(nulls) / len(nulls), 2),
            "ge": ge,
            "p_exact": round((ge + 1) / (len(nulls) + 1), 5),
        }

    adj_full = adjacency_context_test(runs, set(), n_perm, rng)
    adj_excl = adjacency_context_test(runs, rep_pos, n_perm, rng)

    # Cross-slot cosine tests (row-shuffled-ones null, N=2000 for speed)
    cos_12 = cross_slot_cosine_test(s1, s2, 2000, rng)
    cos_13 = cross_slot_cosine_test(s1, s3, 2000, rng)
    cos_23 = cross_slot_cosine_test(s2, s3, 2000, rng)

    # 192-group Hughes-punctuation-cleaned sensitivity check
    clean192 = [
        HUGHES_CLEAN_MAP.get(t, t)
        for t in all_toks
        if len(HUGHES_CLEAN_MAP.get(t, t)) == 6 and HUGHES_CLEAN_MAP.get(t, t).isdigit()
    ]
    p1_192 = Counter(g[0] for g in clean192)
    p3_192 = Counter(g[2] for g in clean192)
    p5_192 = Counter(g[4] for g in clean192)

    return {
        "catalogue_id": 12234,
        "verdict": "UNSOLVED_STRUCTURAL_ANALYSIS",
        "attribution": "Google Gemini (via Google Antigravity)",
        "n_perm": n_perm,
        "seed": seed,
        "counts": {
            "total_tokens": len(all_toks),
            "p112_tokens": len(p112_toks),
            "p113_tokens": len(p113_toks),
            "clean_6digit_groups": len(clean),
            "p112_clean": len(p112_clean),
            "p113_clean": len(p113_clean),
            "irregular_tokens": len(all_toks) - len(clean),
            "unbroken_runs": len(runs),
            "total_pairs": len(all_pairs),
            "unbroken_bigrams": len(obs_bigs),
            "distinct_pairs_global": len(ca),
            "distinct_pairs_by_slot": [len(c1), len(c2), len(c3)],
            "slot_specific_symbols": len(slot_sym_cnt),
            "slot_specific_singletons": sum(1 for v in slot_sym_cnt.values() if v == 1),
            "slot_specific_le_2": sum(1 for v in slot_sym_cnt.values() if v <= 2),
        },
        "tens_profile": {
            "p1": {d: p1[d] for d in "0123456789"},
            "p3": {d: p3[d] for d in "0123456789"},
            "p5": {d: p5[d] for d in "0123456789"},
            "ones_digit_1x_by_slot": ones_by_slot,
            "ones_digit_1x_total": sum(ones_by_slot),
            "even_tens_by_slot": even_by_slot,
            "even_tens_total": sum(even_by_slot),
            "even_tens_pct_by_slot": [round(100.0 * v / len(clean), 1) for v in even_by_slot],
            "even_tens_pct_total": round(100.0 * sum(even_by_slot) / len(all_pairs), 1),
        },
        "homogeneity": {
            "tens_chi2_df9": tens_chi2,
            "ones_chi2_df9": ones_chi2,
            "sheet_p112_vs_p113_chi2_df9": sheet_chi2,
        },
        "pair_ics_x100": {
            "all_123456": round(ic_scaled(all_pairs, 100), 3),
            "s1": round(ic_s1, 3),
            "s2": round(ic_s2, 3),
            "s3": round(ic_s3, 3),
            "cross_2345": round(ic_scaled(pairs_2345, 100), 3),
            "kwadrat_rule": round(ic_scaled(pairs_kwad, 100), 3),
            "slot_ic_range": round(obs_ic_range, 3),
            "slot_ic_range_ge": ge_ic_range,
            "slot_ic_range_p_exact": round((ge_ic_range + 1) / (n_perm + 1), 5),
        },
        "bigram_ic_x10000": {
            "all_unbroken": summarize_perm(null_bic, obs_bic),
            "s1_to_s2": summarize_perm(null_t[0], obs_t_bic[0]),
            "s2_to_s3": summarize_perm(null_t[1], obs_t_bic[1]),
            "s3_to_next_s1": summarize_perm(null_t[2], obs_t_bic[2]),
        },
        "lag1_self_repeats": {
            "obs": obs_l1,
            "slot_analytical_exp": round(exp_l1_slot, 2),
            "slot_mc_mean": round(sum(null_l1) / len(null_l1), 2),
            "global_pooled_exp": round(exp_l1_global, 2),
        },
        "phase_bigram_repeats": {
            "full_same_phase": summarize_perm(null_sp, obs_sp),
            "full_diff_phase": summarize_perm(null_dp, obs_dp),
            "excl_repeat_same_phase": summarize_perm(null_sp_ex, obs_sp_ex),
            "excl_repeat_diff_phase": summarize_perm(null_dp_ex, obs_dp_ex),
        },
        "adjacent_code_context_sim": {
            "full_unbroken": adj_full,
            "excl_repeat": adj_excl,
        },
        "cross_slot_cosine_row_null": {
            "s1_s2": cos_12,
            "s1_s3": cos_13,
            "s2_s3": cos_23,
        },
        "hughes_cleaned_sensitivity_192": {
            "clean_groups": len(clean192),
            "ones_digit_1x_by_slot": [p1_192["1"], p3_192["1"], p5_192["1"]],
            "even_tens_by_slot": [
                sum(p1_192[d] for d in "02468"),
                sum(p3_192[d] for d in "02468"),
                sum(p5_192[d] for d in "02468"),
            ],
        },
    }


def main():
    res = compute_all(n_perm=5000, seed=20261226)
    c = res["counts"]
    tp = res["tens_profile"]
    hm = res["homogeneity"]
    ics = res["pair_ics_x100"]
    bic = res["bigram_ic_x10000"]
    l1 = res["lag1_self_repeats"]
    ph = res["phase_bigram_repeats"]
    adj = res["adjacent_code_context_sim"]

    # Hard structural assertions
    assert c["total_tokens"] == 204
    assert c["clean_6digit_groups"] == 186 and c["p112_clean"] == 118 and c["p113_clean"] == 68
    assert c["total_pairs"] == 558 and c["slot_specific_symbols"] == 192
    assert tp["ones_digit_1x_by_slot"] == [0, 0, 2]
    assert tp["even_tens_by_slot"] == [113, 121, 141]
    assert all(v > 45.0 for v in hm["tens_chi2_df9"].values())
    assert all(v < 16.92 for v in hm["sheet_p112_vs_p113_chi2_df9"])
    assert ics["slot_ic_range_p_exact"] < 0.01
    assert bic["all_unbroken"]["p_exact"] < 0.005
    assert ph["excl_repeat_same_phase"]["p_exact"] < 0.02
    assert ph["excl_repeat_diff_phase"]["p_exact"] > 0.50
    assert adj["excl_repeat"]["p_exact"] < 0.005

    # Optional parity check if cat12234_verified.json sits alongside this script
    here = pathlib.Path(__file__).resolve().parent
    json_path = here / "cat12234_verified.json"
    if json_path.is_file():
        saved = json.loads(json_path.read_text(encoding="utf-8"))
        for key in (
            "counts",
            "tens_profile",
            "homogeneity",
            "pair_ics_x100",
            "bigram_ic_x10000",
            "lag1_self_repeats",
            "phase_bigram_repeats",
            "adjacent_code_context_sim",
            "cross_slot_cosine_row_null",
            "hughes_cleaned_sensitivity_192",
        ):
            assert saved.get(key) == res[key], f"JSON mismatch in {key}"
        json_note = " | JSON parity: EXACT"
    else:
        json_note = " | standalone mode (no JSON alongside)"

    print(
        f"OK Cat #12234 verified ({res['verdict']}): "
        f"{c['total_tokens']} tokens ({c['p112_clean']} p112 + {c['p113_clean']} p113 = "
        f"{c['clean_6digit_groups']} clean, {c['irregular_tokens']} irregular, "
        f"{c['unbroken_runs']} runs){json_note}"
    )
    print(
        f"  Pair IC (x100): all={ics['all_123456']:.3f} ({c['distinct_pairs_global']} dist) | "
        f"s1={ics['s1']:.3f} s2={ics['s2']:.3f} s3={ics['s3']:.3f} "
        f"(range={ics['slot_ic_range']:.3f}, p={ics['slot_ic_range_p_exact']:.5f}) | "
        f"Kwadrat IC={ics['kwadrat_rule']:.3f}"
    )
    print(
        f"  1x pairs: {tp['ones_digit_1x_by_slot']} (total {tp['ones_digit_1x_total']}/558 = "
        f"{100*tp['ones_digit_1x_total']/558:.2f}%) | Even tens: {tp['even_tens_by_slot']} "
        f"({tp['even_tens_pct_by_slot']}%, total {tp['even_tens_pct_total']:.1f}%)"
    )
    print(
        f"  Tens chi2 (df=9): {hm['tens_chi2_df9']} | Ones chi2: {hm['ones_chi2_df9']} | "
        f"Sheet p112 vs p113: {hm['sheet_p112_vs_p113_chi2_df9']}"
    )
    print(
        f"  Bigram IC (x10000, N=5000): all={bic['all_unbroken']['obs']:.2f} vs "
        f"{bic['all_unbroken']['null_mean']:.2f} (p={bic['all_unbroken']['p_exact']:.5f}); "
        f"s1->s2 p={bic['s1_to_s2']['p_exact']:.5f}, s2->s3 p={bic['s2_to_s3']['p_exact']:.5f}, "
        f"s3->s1' p={bic['s3_to_next_s1']['p_exact']:.5f}"
    )
    print(
        f"  Lag-1 self-repeats: obs={l1['obs']} vs slot-analytical={l1['slot_analytical_exp']:.2f} "
        f"(slot-MC={l1['slot_mc_mean']:.2f}, global-pooled={l1['global_pooled_exp']:.2f})"
    )
    print(
        f"  Phase repeats (excl 3x span): same={ph['excl_repeat_same_phase']['obs']:.0f} vs "
        f"{ph['excl_repeat_same_phase']['null_mean']:.2f} "
        f"(p={ph['excl_repeat_same_phase']['p_exact']:.5f}) | "
        f"diff={ph['excl_repeat_diff_phase']['obs']:.0f} vs "
        f"{ph['excl_repeat_diff_phase']['null_mean']:.2f} "
        f"(p={ph['excl_repeat_diff_phase']['p_exact']:.5f})"
    )
    print(
        f"  Adjacent (x,x+1) sim (excl 3x span): obs={adj['excl_repeat']['obs']:.4f} vs "
        f"{adj['excl_repeat']['null_mean']:.4f} (z={adj['excl_repeat']['z']:+.2f}, "
        f"p={adj['excl_repeat']['p_exact']:.5f}, n={adj['excl_repeat']['n_edges']})"
    )


if __name__ == "__main__":
    main()
