#!/usr/bin/env python3
"""Read-only structural and statistical verifier for Cat #2327.

Archival source: Archivio di Stato di Firenze (ASF), Mediceo del Principato 406,
c. 615r-v (December 1551; recto PAD image id=547952, verso blank id=547953).
Attribution: Google Gemini (via Google Antigravity).

Strictly read-only and standard-library only: runs standalone from any directory
(including a temporary directory with no sibling files required). If a sibling
`cat2327_verified.json` is present in the same directory, its key numerical fields
are also cross-checked against live recomputation without writing any files.
"""

from collections import Counter
import hashlib
import json
import math
import os
import random
import sys

# Exact 19-line diplomatic transcription of ASF MdP 406, c. 615r (2000x2829 px).
# 19 lines x 7 groups = 133 groups (132 four-letter groups + final 5-letter 'xubin')
# totaling 533 pure lowercase letters from a 22-letter Renaissance Italian alphabet.
# Two bare-ink 4x-zoom corrections applied relative to initial draft reading:
#   - L05G3: 'qgol' (closed lower loop on 2nd glyph 'g', distinct from straight 'q')
#   - L15G5: 'hqgl' (closed lower loop on 3rd glyph 'g', distinct from straight 'q')
# Scribal capitalization and marginal marks recorded separately below.
LINES = [
    "bczm pdfe zxcb riab xdqz qpoo lmya",
    "lbuq cntr nily fecu tgdb aubc npez",
    "lpiz bgel mbqb ndep bctd oubi xdyo",
    "cnrp lxdu xboa yzup rbdm qmop biar",
    "prbb eqxb qgol brpl mgyb yalo oydz",
    "bspy uzaf napy qtsb xuyg adyp psqf",
    "mmuh zqcr poga cass gqtr rgsu mair",
    "ubdu zlrc lfqh qaro dcpe eruu troc",
    "qfab lrye aaen rour pacm elgo edfy",
    "urcf rcah sycu ffut amip flby onqz",
    "trpt yrxy oabn fdfb grxi lldi tmas",
    "fzly mmdh npoa gyrb puqx tdss syue",
    "hsdp lnps rdai bbzm gubg bxpd qmrq",
    "nrxq oxrc umuq nxnt higg pugm rsxs",
    "heeo szzd ooxb stdf hqgl tnhr elmf",
    "duxq zbho ffye srhl payz nsmy baoo",
    "zcpc tmus rydy iczh xasr zbss osro",
    "mncb zufl uolz hblc tosm ropl xtup",
    "ftzt ppin ozhi pacc yxfs fzli xubin",
]

CAPITALS = [
    {"char": "B", "pos": 0, "line": 1, "group": 1, "pos_in_group": 0, "group_text": "Bczm"},
    {"char": "E", "pos": 70, "line": 3, "group": 4, "pos_in_group": 2, "group_text": "ndEp"},
    {"char": "L", "pos": 490, "line": 18, "group": 4, "pos_in_group": 2, "group_text": "hbLc"},
]

BARE_INK_CORRECTIONS = [
    {"line": 5, "group": 3, "pos": 121, "mod7": 2, "initial": "qqol", "verified": "qgol"},
    {"line": 15, "group": 5, "pos": 410, "mod7": 4, "initial": "hqql", "verified": "hqgl"},
]

GROUPS = [g for line in LINES for g in line.split()]
CT = "".join(GROUPS)
N = len(CT)
ALPHA = sorted(set(CT))
A = len(ALPHA)
ALPHA_STR = "".join(ALPHA)
A_IDX = {ch: i for i, ch in enumerate(ALPHA)}
CT_IDX = [A_IDX[ch] for ch in CT]


def ic_idx(seq):
    n = len(seq)
    if n < 2:
        return 0.0
    cnt = [0] * A
    for x in seq:
        cnt[x] += 1
    return sum(v * (v - 1) for v in cnt) / (n * (n - 1))


def pooled_ic_idx(seq, p):
    num = 0
    den = 0
    n = len(seq)
    for c in range(p):
        cnt = [0] * A
        m = 0
        for i in range(c, n, p):
            cnt[seq[i]] += 1
            m += 1
        num += sum(v * (v - 1) for v in cnt)
        den += m * (m - 1)
    return num / den if den > 0 else 0.0


def hom_chi2_idx(seq, p, global_counts):
    n = len(seq)
    chi2 = 0.0
    for c in range(p):
        cnt = [0] * A
        m = 0
        for i in range(c, n, p):
            cnt[seq[i]] += 1
            m += 1
        inv_n = m / n
        for k in range(A):
            e = global_counts[k] * inv_n
            if e > 0.0:
                d = cnt[k] - e
                chi2 += d * d / e
    return chi2


def col_counts_mod7(seq):
    cols = [[0] * A for _ in range(7)]
    lens = [0] * 7
    for i, x in enumerate(seq):
        c = i % 7
        cols[c][x] += 1
        lens[c] += 1
    return cols, lens


def chi2_two_counts(c1, n1, c2, n2):
    nt = n1 + n2
    f1 = n1 / nt
    f2 = n2 / nt
    chi2 = 0.0
    for k in range(A):
        tot = c1[k] + c2[k]
        if tot:
            e1 = tot * f1
            e2 = tot * f2
            d1 = c1[k] - e1
            d2 = c2[k] - e2
            chi2 += d1 * d1 / e1 + d2 * d2 / e2
    return chi2


def max_21pair_chi2(seq, global_counts):
    cols, lens = col_counts_mod7(seq)
    n = len(seq)
    best = 0.0
    best_pair = (0, 1)
    for i in range(7):
        ci = cols[i]
        ni = lens[i]
        for j in range(i + 1, 7):
            cj = cols[j]
            n1 = ni + lens[j]
            n2 = n - n1
            f1 = n1 / n
            f2 = n2 / n
            chi2 = 0.0
            for k in range(A):
                tot = global_counts[k]
                if tot:
                    v1 = ci[k] + cj[k]
                    v2 = tot - v1
                    e1 = tot * f1
                    e2 = tot * f2
                    d1 = v1 - e1
                    d2 = v2 - e2
                    chi2 += d1 * d1 / e1 + d2 * d2 / e2
            if chi2 > best:
                best = chi2
                best_pair = (i, j)
    return best, best_pair


def cross_ic_counts(c1, n1, c2, n2):
    return sum(c1[k] * c2[k] for k in range(A)) / (n1 * n2)


def lag_mult7_rate(seq, max_lag=56):
    n = len(seq)
    m = 0
    t = 0
    for k in range(7, max_lag + 1, 7):
        for i in range(n - k):
            if seq[i] == seq[i + k]:
                m += 1
        t += n - k
    return m, t, m / t


def quarterly_chi2(seq, global_counts):
    cuts = [(0, 133), (133, 266), (266, 399), (399, len(seq))]
    n = len(seq)
    chi2 = 0.0
    for a, b in cuts:
        cnt = [0] * A
        for i in range(a, b):
            cnt[seq[i]] += 1
        frac = (b - a) / n
        for k in range(A):
            e = global_counts[k] * frac
            d = cnt[k] - e
            chi2 += d * d / e
    return chi2


def max_edge_absence(seq):
    n = len(seq)
    first = [n] * A
    last = [-1] * A
    for i, x in enumerate(seq):
        if first[x] == n:
            first[x] = i
        last[x] = i
    best = 0
    for k in range(A):
        if first[k] > best:
            best = first[k]
        suf = n - 1 - last[k]
        if suf > best:
            best = suf
    return best


def compute_all(seed=20261226):
    assert len(LINES) == 19
    assert len(GROUPS) == 133
    assert all(len(g) == 4 for g in GROUPS[:132])
    assert GROUPS[-1] == "xubin" and len(GROUPS[-1]) == 5
    assert N == 533
    assert A == 22 and ALPHA_STR == "abcdefghilmnopqrstuxyz"

    for cap in CAPITALS:
        assert CT[cap["pos"]] == cap["char"].lower()
        assert cap["pos"] % 7 == 0

    gcounts = [0] * A
    for x in CT_IDX:
        gcounts[x] += 1

    overall_ic = ic_idx(CT_IDX)
    unif_chi2 = sum((gcounts[k] - N / A) ** 2 / (N / A) for k in range(A))

    ic_p7 = pooled_ic_idx(CT_IDX, 7)
    ic_p14 = pooled_ic_idx(CT_IDX, 14)
    chi2_mod7 = hom_chi2_idx(CT_IDX, 7, gcounts)
    m7_56, t7_56, r7_56 = lag_mult7_rate(CT_IDX, 56)
    m7_21, t7_21, r7_21 = lag_mult7_rate(CT_IDX, 21)

    # Individual short multiples of 7
    short_lags = {}
    for k in (7, 14, 21, 28, 35, 42, 49, 56):
        mk = sum(1 for i in range(N - k) if CT_IDX[i] == CT_IDX[i + k])
        dk = N - k
        short_lags[str(k)] = {"matches": mk, "pairs": dk, "rate": round(mk / dk, 5)}

    # Non-7 lags 1..6 vs 63..105 mult-7
    m1_6 = sum(sum(1 for i in range(N - k) if CT_IDX[i] == CT_IDX[i + k]) for k in range(1, 7))
    t1_6 = sum(N - k for k in range(1, 7))
    m63_105 = sum(sum(1 for i in range(N - k) if CT_IDX[i] == CT_IDX[i + k]) for k in range(63, 106, 7))
    t63_105 = sum(N - k for k in range(63, 106, 7))

    # Per-column mod 7 structure
    cols_cnt, cols_len = col_counts_mod7(CT_IDX)
    c01_cnt = [cols_cnt[0][k] + cols_cnt[1][k] for k in range(A)]
    c01_len = cols_len[0] + cols_len[1]
    c26_cnt = [gcounts[k] - c01_cnt[k] for k in range(A)]
    c26_len = N - c01_len
    c01_seq = [CT_IDX[i] for i in range(N) if i % 7 in (0, 1)]
    c26_seq = [CT_IDX[i] for i in range(N) if i % 7 not in (0, 1)]

    chi2_c01_vs_c26 = chi2_two_counts(c01_cnt, c01_len, c26_cnt, c26_len)
    chi2_c0_vs_c1 = chi2_two_counts(cols_cnt[0], cols_len[0], cols_cnt[1], cols_len[1])
    xic_c0_c1 = cross_ic_counts(cols_cnt[0], cols_len[0], cols_cnt[1], cols_len[1])
    max21_val, max21_pair = max_21pair_chi2(CT_IDX, gcounts)
    assert max21_pair == (0, 1) and abs(max21_val - chi2_c01_vs_c26) < 1e-9

    iqxy_idx = [A_IDX[ch] for ch in "iqxy"]
    aiqxy_idx = [A_IDX[ch] for ch in "aiqxy"]
    iqxy_c01 = sum(c01_cnt[k] for k in iqxy_idx)
    iqxy_c26 = sum(c26_cnt[k] for k in iqxy_idx)
    aiqxy_c01 = sum(c01_cnt[k] for k in aiqxy_idx)
    aiqxy_c26 = sum(c26_cnt[k] for k in aiqxy_idx)
    iqxy_by_col = [sum(cols_cnt[c][k] for k in iqxy_idx) for c in range(7)]

    # 4-offset replication across 28 = 4 x 7 line structure
    four_offsets = []
    for off in (0, 7, 14, 21):
        seg = "".join(CT[l * 28 + off : l * 28 + off + 7] for l in range(19))
        s01 = "".join(seg[i] for i in range(len(seg)) if i % 7 in (0, 1))
        s26 = "".join(seg[i] for i in range(len(seg)) if i % 7 not in (0, 1))
        q01 = sum(s01.count(ch) for ch in "iqxy")
        q26 = sum(s26.count(ch) for ch in "iqxy")
        four_offsets.append({
            "offset": f"{off}-{off + 1}",
            "c01_iqxy": q01,
            "c01_n": len(s01),
            "c01_pct": round(100.0 * q01 / len(s01), 1),
            "c26_iqxy": q26,
            "c26_n": len(s26),
            "c26_pct": round(100.0 * q26 / len(s26), 1),
        })

    # Independent split-half replication (L01-10 = 0..280 vs L11-19 = 280..533)
    split_halves = {}
    for label, a, b in [("L01_L10", 0, 280), ("L11_L19", 280, N)]:
        sub = CT_IDX[a:b]
        sc, sl = col_counts_mod7(sub)
        s01_c = [sc[0][k] + sc[1][k] for k in range(A)]
        s01_n = sl[0] + sl[1]
        s26_c = [sum(sc[c][k] for c in range(2, 7)) for k in range(A)]
        s26_n = sum(sl[2:])
        q01 = sum(s01_c[k] for k in iqxy_idx)
        q26 = sum(s26_c[k] for k in iqxy_idx)
        split_halves[label] = {
            "chi2_c01_vs_c26": round(chi2_two_counts(s01_c, s01_n, s26_c, s26_n), 2),
            "c01_iqxy": q01,
            "c01_n": s01_n,
            "c01_pct": round(100.0 * q01 / s01_n, 1),
            "c26_iqxy": q26,
            "c26_n": s26_n,
            "c26_pct": round(100.0 * q26 / s26_n, 1),
        }

    # Split-half phase alignment (h1 = 0..266 = 38*7, h2 = 266..533)
    h1c, h1l = col_counts_mod7(CT_IDX[:266])
    h2c, h2l = col_counts_mod7(CT_IDX[266:])
    diag_xic = sum(cross_ic_counts(h1c[c], h1l[c], h2c[c], h2l[c]) for c in range(7)) / 7.0
    off_xic = sum(
        cross_ic_counts(h1c[i], h1l[i], h2c[j], h2l[j])
        for i in range(7) for j in range(7) if i != j
    ) / 42.0

    # Consecutive doubles (even vs odd offset)
    d_pos = [sum(1 for g in GROUPS[:132] if g[j] == g[j + 1]) for j in range(3)]
    d_cross = sum(1 for i in range(len(GROUPS) - 1) if GROUPS[i][-1] == GROUPS[i + 1][0])
    d_last = sum(1 for j in range(len(GROUPS[-1]) - 1) if GROUPS[-1][j] == GROUPS[-1][j + 1])
    total_doubles = sum(d_pos) + d_cross + d_last
    even_doubles = sum(1 for i in range(0, N - 1, 2) if CT[i] == CT[i + 1])
    odd_doubles = sum(1 for i in range(1, N - 1, 2) if CT[i] == CT[i + 1])
    assert even_doubles + odd_doubles == total_doubles

    # Macro non-stationarity stats
    obs_qchi = quarterly_chi2(CT_IDX, gcounts)
    obs_edge = max_edge_absence(CT_IDX)
    first_s = CT.find("s")
    first_h = CT.find("h")
    q1_b = CT[:133].count("b")

    # Blind p=2..28 IC scan (verifying IC(p=7) alone does not survive blind scan)
    ic_by_p = {p: pooled_ic_idx(CT_IDX, p) for p in range(2, 29)}
    max_ic_2_28 = max(ic_by_p.values())

    # Deterministic Monte Carlo tests (seed=20261226)
    rng = random.Random(seed)
    arr = CT_IDX[:]

    # 1) Global frequency-preserving shuffles (T_global = 2000)
    T_global = 2000
    ge_r7_56 = 0
    ge_max21 = 0
    ge_blind_ic = 0
    ge_chi7 = 0
    ge_qchi = 0
    ge_edge = 0
    le_l1_6 = 0
    for _ in range(T_global):
        rng.shuffle(arr)
        if lag_mult7_rate(arr, 56)[2] >= r7_56:
            ge_r7_56 += 1
        if max_21pair_chi2(arr, gcounts)[0] >= max21_val:
            ge_max21 += 1
        if hom_chi2_idx(arr, 7, gcounts) >= chi2_mod7:
            ge_chi7 += 1
        if max(pooled_ic_idx(arr, p) for p in range(2, 29)) >= ic_p7:
            ge_blind_ic += 1
        if quarterly_chi2(arr, gcounts) >= obs_qchi:
            ge_qchi += 1
        if max_edge_absence(arr) >= obs_edge:
            ge_edge += 1
        m16 = sum(sum(1 for i in range(N - k) if arr[i] == arr[i + k]) for k in range(1, 7))
        if m16 <= m1_6:
            le_l1_6 += 1

    # 2) Within-column shuffle test holding c0..c6 column counts 100% fixed (T_within = 5000)
    T_within = 5000
    col_lists = [CT_IDX[c::7] for c in range(7)]
    obs_w_all = m7_21
    obs_w_c01 = sum(
        sum(1 for j in range(len(col_lists[c]) - dk) if col_lists[c][j] == col_lists[c][j + dk])
        for c in (0, 1) for dk in (1, 2, 3)
    )
    obs_w_c26 = obs_w_all - obs_w_c01
    den_w_c01 = sum(len(col_lists[c]) - dk for c in (0, 1) for dk in (1, 2, 3))
    den_w_c26 = t7_21 - den_w_c01

    ge_w_all = 0
    ge_w_c01 = 0
    ge_w_c26 = 0
    scols = [cl[:] for cl in col_lists]
    for _ in range(T_within):
        m01 = 0
        m26 = 0
        for c in range(7):
            cl = scols[c]
            rng.shuffle(cl)
            L = len(cl)
            mc = 0
            for j in range(L - 1):
                if cl[j] == cl[j + 1]:
                    mc += 1
            for j in range(L - 2):
                if cl[j] == cl[j + 2]:
                    mc += 1
            for j in range(L - 3):
                if cl[j] == cl[j + 3]:
                    mc += 1
            if c < 2:
                m01 += mc
            else:
                m26 += mc
        if m01 + m26 >= obs_w_all:
            ge_w_all += 1
        if m01 >= obs_w_c01:
            ge_w_c01 += 1
        if m26 >= obs_w_c26:
            ge_w_c26 += 1

    ct_sha256 = hashlib.sha256(CT.encode("ascii")).hexdigest()

    return {
        "target_id": "cat2327",
        "verdict": "UNSOLVED_STRUCTURAL_ANALYSIS",
        "attribution": "Google Gemini (via Google Antigravity)",
        "archival_source": {
            "archive": "Archivio di Stato di Firenze (ASF)",
            "fonds": "Mediceo del Principato",
            "filza": 406,
            "folio": "c. 615r-v",
            "date": "1551-12",
            "recto_pad_id": 547952,
            "verso_pad_id": 547953,
            "adjacent_folios": {
                "c614r_pad_id": 547950,
                "c616r_pad_id": 547954,
                "c616r_endorsement": "Altopascio al 18 di d.bre 51",
            },
        },
        "transcription": {
            "lines": LINES,
            "groups_total": len(GROUPS),
            "four_letter_groups": 132,
            "final_group": GROUPS[-1],
            "length": N,
            "alphabet_size": A,
            "alphabet": ALPHA_STR,
            "ct_sha256": ct_sha256,
            "bare_ink_corrections": BARE_INK_CORRECTIONS,
            "capitals": CAPITALS,
            "all_capitals_mod7_zero": all(c["pos"] % 7 == 0 for c in CAPITALS),
            "marginal_marks": [
                {"line": 4, "after_group": 3, "mark": "//"},
                {"line": 4, "after_group": 7, "mark": "double-cross"},
                {"line": 5, "after_group": 7, "mark": "x"},
                {"line": 7, "after_group": 7, "mark": "dash"},
            ],
        },
        "letter_counts": {ALPHA[k]: gcounts[k] for k in range(A)},
        "basic_stats": {
            "overall_ic": round(overall_ic, 5),
            "uniform_ic": round(1.0 / A, 5),
            "uniformity_chi2": round(unif_chi2, 2),
            "uniformity_df": A - 1,
            "consecutive_doubles_total": total_doubles,
            "even_offset_doubles": even_doubles,
            "odd_offset_doubles": odd_doubles,
            "doubles_by_group_pos": {"p0_1": d_pos[0], "p1_2": d_pos[1], "p2_3": d_pos[2], "cross": d_cross},
        },
        "period7_structure": {
            "pooled_ic_p7": round(ic_p7, 5),
            "pooled_ic_p14": round(ic_p14, 5),
            "homogeneity_chi2_mod7": round(chi2_mod7, 2),
            "homogeneity_df": 6 * (A - 1),
            "per_column_ic": [round(ic_idx(CT_IDX[c::7]), 5) for c in range(7)],
            "per_column_n": cols_len,
            "per_column_iqxy": iqxy_by_col,
            "c0_vs_c1_chi2": round(chi2_c0_vs_c1, 2),
            "xic_c0_c1": round(xic_c0_c1, 5),
            "c01_ic": round(ic_idx(c01_seq), 5),
            "c26_ic": round(ic_idx(c26_seq), 5),
            "chi2_c01_vs_c26": round(chi2_c01_vs_c26, 2),
            "max_21pair_pair": list(max21_pair),
            "iqxy_c01": {"count": iqxy_c01, "n": c01_len, "pct": round(100.0 * iqxy_c01 / c01_len, 1)},
            "iqxy_c26": {"count": iqxy_c26, "n": c26_len, "pct": round(100.0 * iqxy_c26 / c26_len, 1)},
            "aiqxy_c01": {"count": aiqxy_c01, "n": c01_len, "pct": round(100.0 * aiqxy_c01 / c01_len, 1)},
            "aiqxy_c26": {"count": aiqxy_c26, "n": c26_len, "pct": round(100.0 * aiqxy_c26 / c26_len, 1)},
            "four_offset_replication": four_offsets,
            "split_half_replication": split_halves,
            "split_half_phase_xic": {
                "aligned_diag": round(diag_xic, 5),
                "off_diag": round(off_xic, 5),
                "diff": round(diag_xic - off_xic, 5),
            },
        },
        "autocorrelation_and_nonstationarity": {
            "lags_7_to_56_step7": {"matches": m7_56, "pairs": t7_56, "rate": round(r7_56, 5)},
            "lags_7_14_21_all": {"matches": m7_21, "pairs": t7_21, "rate": round(r7_21, 5)},
            "lags_7_14_21_c01": {"matches": obs_w_c01, "pairs": den_w_c01, "rate": round(obs_w_c01 / den_w_c01, 5)},
            "lags_7_14_21_c26": {"matches": obs_w_c26, "pairs": den_w_c26, "rate": round(obs_w_c26 / den_w_c26, 5)},
            "lags_63_to_105_step7": {"matches": m63_105, "pairs": t63_105, "rate": round(m63_105 / t63_105, 5)},
            "lags_1_to_6_non7": {"matches": m1_6, "pairs": t1_6, "rate": round(m1_6 / t1_6, 5)},
            "short_mult7_lags": short_lags,
            "quarterly_chi2": round(obs_qchi, 2),
            "quarterly_df": 3 * (A - 1),
            "max_edge_absence": obs_edge,
            "first_s_pos": first_s,
            "first_h_pos": first_h,
            "q1_b_count": q1_b,
        },
        "monte_carlo": {
            "seed": seed,
            "global_shuffles": T_global,
            "within_col_shuffles": T_within,
            "lag7_56_ge": ge_r7_56,
            "lag7_56_p": round(ge_r7_56 / T_global, 4),
            "max_21pair_ge": ge_max21,
            "max_21pair_p": round(ge_max21 / T_global, 4),
            "hom_chi2_mod7_ge": ge_chi7,
            "hom_chi2_mod7_p": round(ge_chi7 / T_global, 4),
            "blind_ic_p2_28_ge": ge_blind_ic,
            "blind_ic_p2_28_p": round(ge_blind_ic / T_global, 4),
            "quarterly_chi2_ge": ge_qchi,
            "quarterly_chi2_p": round(ge_qchi / T_global, 4),
            "max_edge_absence_ge": ge_edge,
            "max_edge_absence_p": round(ge_edge / T_global, 4),
            "lags_1_6_le": le_l1_6,
            "lags_1_6_p": round(le_l1_6 / T_global, 4),
            "within_col_lag7_14_21_all_ge": ge_w_all,
            "within_col_lag7_14_21_all_p": round(ge_w_all / T_within, 4),
            "within_col_lag7_14_21_c01_ge": ge_w_c01,
            "within_col_lag7_14_21_c01_p": round(ge_w_c01 / T_within, 4),
            "within_col_lag7_14_21_c26_ge": ge_w_c26,
            "within_col_lag7_14_21_c26_p": round(ge_w_c26 / T_within, 4),
        },
    }


def main():
    res = compute_all(seed=20261226)
    tr = res["transcription"]
    bs = res["basic_stats"]
    p7 = res["period7_structure"]
    ac = res["autocorrelation_and_nonstationarity"]
    mc = res["monte_carlo"]

    print(f"Cat #2327 (ASF MdP 406, c. 615r, Dec 1551) — {res['verdict']}")
    print(f"Length: {tr['length']} chars ({tr['four_letter_groups']}x4 + '{tr['final_group']}'), "
          f"Alphabet ({tr['alphabet_size']}): {tr['alphabet']}, SHA-256: {tr['ct_sha256'][:16]}...")
    print(f"Overall IC: {bs['overall_ic']:.5f} (uniform={bs['uniform_ic']:.5f}), "
          f"Uniformity chi2={bs['uniformity_chi2']:.2f} (df={bs['uniformity_df']})")
    print(f"Doubles: total={bs['consecutive_doubles_total']} "
          f"(even={bs['even_offset_doubles']} vs odd={bs['odd_offset_doubles']})")
    print(f"Capitals (B pos 0, E pos 70, L pos 490): all mod 7 == 0 -> {tr['all_capitals_mod7_zero']}")

    print("\n--- Period-7 Two-Regime Structure (Anchored Headlines) ---")
    print(f"Pooled IC(p=7)={p7['pooled_ic_p7']:.5f} (blind p=2..28 perm p={mc['blind_ic_p2_28_p']:.4f}; not significant alone)")
    print(f"Homogeneity chi2(mod 7)={p7['homogeneity_chi2_mod7']:.2f} (df={p7['homogeneity_df']}, perm p={mc['hom_chi2_mod7_p']:.4f})")
    print(f"Autocorrelation lags 7..56 (step 7): {ac['lags_7_to_56_step7']['matches']}/{ac['lags_7_to_56_step7']['pairs']} "
          f"= {ac['lags_7_to_56_step7']['rate']:.5f} (perm p={mc['lag7_56_ge']}/{mc['global_shuffles']} = {mc['lag7_56_p']:.4f})")
    print(f"c0 vs c1 homogeneity: chi2={p7['c0_vs_c1_chi2']:.2f} (df=21), xIC(c0,c1)={p7['xic_c0_c1']:.5f}")
    print(f"c0+c1 vs c2..c6: chi2={p7['chi2_c01_vs_c26']:.2f} (df=21), "
          f"look-elsewhere max_21pair perm p={mc['max_21pair_ge']}/{mc['global_shuffles']} = {mc['max_21pair_p']:.4f}")
    print(f"  iqxy:  c0+c1 = {p7['iqxy_c01']['count']}/{p7['iqxy_c01']['n']} ({p7['iqxy_c01']['pct']:.1f}%) "
          f"vs c2..c6 = {p7['iqxy_c26']['count']}/{p7['iqxy_c26']['n']} ({p7['iqxy_c26']['pct']:.1f}%)")
    print(f"  aiqxy: c0+c1 = {p7['aiqxy_c01']['count']}/{p7['aiqxy_c01']['n']} ({p7['aiqxy_c01']['pct']:.1f}%) "
          f"vs c2..c6 = {p7['aiqxy_c26']['count']}/{p7['aiqxy_c26']['n']} ({p7['aiqxy_c26']['pct']:.1f}%)")
    print("  4-offset replication (28 = 4x7):")
    for row in p7["four_offset_replication"]:
        print(f"    offset {row['offset']}: c0+c1={row['c01_iqxy']}/{row['c01_n']} ({row['c01_pct']:.1f}%) "
              f"vs c2..c6={row['c26_iqxy']}/{row['c26_n']} ({row['c26_pct']:.1f}%)")
    for lbl, h in p7["split_half_replication"].items():
        print(f"  split-half {lbl}: chi2={h['chi2_c01_vs_c26']:.2f}, "
              f"iqxy c0+c1={h['c01_iqxy']}/{h['c01_n']} ({h['c01_pct']:.1f}%) "
              f"vs c2..c6={h['c26_iqxy']}/{h['c26_n']} ({h['c26_pct']:.1f}%)")

    print("\n--- Short-Range Local Coincidence & Macro Non-Stationarity ---")
    print(f"Short-range lags 7,14,21 (ALL):    {ac['lags_7_14_21_all']['matches']}/{ac['lags_7_14_21_all']['pairs']} "
          f"= {ac['lags_7_14_21_all']['rate']:.5f} (within-col shuffle p={mc['within_col_lag7_14_21_all_ge']}/{mc['within_col_shuffles']} = {mc['within_col_lag7_14_21_all_p']:.4f})")
    print(f"Short-range lags 7,14,21 (c2..c6): {ac['lags_7_14_21_c26']['matches']}/{ac['lags_7_14_21_c26']['pairs']} "
          f"= {ac['lags_7_14_21_c26']['rate']:.5f} (within-col shuffle p={mc['within_col_lag7_14_21_c26_ge']}/{mc['within_col_shuffles']} = {mc['within_col_lag7_14_21_c26_p']:.4f})")
    print(f"Medium-range lags 63..105 (step7): {ac['lags_63_to_105_step7']['matches']}/{ac['lags_63_to_105_step7']['pairs']} "
          f"= {ac['lags_63_to_105_step7']['rate']:.5f}")
    print(f"Non-7 lags 1..6 depletion:         {ac['lags_1_to_6_non7']['matches']}/{ac['lags_1_to_6_non7']['pairs']} "
          f"= {ac['lags_1_to_6_non7']['rate']:.5f} (perm p={mc['lags_1_6_p']:.4f})")
    print(f"Quarterly hom_chi2={ac['quarterly_chi2']:.2f} (df={ac['quarterly_df']}, perm p={mc['quarterly_chi2_p']:.4f}); "
          f"max edge absence={ac['max_edge_absence']} (perm p={mc['max_edge_absence_p']:.4f}); "
          f"first 's'={ac['first_s_pos']}, first 'h'={ac['first_h_pos']}, Q1 'b'={ac['q1_b_count']}")

    # Strict internal assertions
    assert p7["max_21pair_pair"] == [0, 1]
    assert p7["iqxy_c01"]["count"] == 6 and p7["iqxy_c26"]["count"] == 79
    assert bs["consecutive_doubles_total"] == 25
    assert ac["first_s_pos"] == 141 and ac["first_h_pos"] == 171 and ac["q1_b_count"] == 19
    assert mc["max_21pair_p"] < 0.01
    assert mc["lag7_56_p"] < 0.01
    assert mc["within_col_lag7_14_21_all_p"] < 0.01

    # Optional read-only cross-check if sibling cat2327_verified.json exists
    sib = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cat2327_verified.json")
    if os.path.isfile(sib):
        with open(sib, "r", encoding="utf-8") as fh:
            saved = json.load(fh)
        for sec in ("transcription", "letter_counts", "basic_stats", "period7_structure",
                    "autocorrelation_and_nonstationarity", "monte_carlo"):
            assert saved[sec] == res[sec], f"Mismatch in JSON section '{sec}'"
        print("\nSibling cat2327_verified.json cross-check: 100% EXACT MATCH.")
    else:
        print("\nStandalone mode (no sibling JSON present): all assertions PASSED.")


if __name__ == "__main__":
    main()
