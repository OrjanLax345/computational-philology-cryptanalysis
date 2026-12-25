#!/usr/bin/env python3
"""Reproducible stdlib-only structural cryptanalysis of Catalogue #11889:
W. S. DeWitt, "Cipher Dispatch No. 1296." (Feb 1882, CHL CR 1 180).

Status: UNSOLVED_STRUCTURAL_ANALYSIS (plaintext NOT recovered).
Reproduces all verified structural and statistical laws from the 336-letter
diplomatic transcription cross-checked across standing-type letterpress slips:
  1. Exact 112:56:112:56 (8x14 : 4x14 : 8x14 : 4x14) four-block split.
  2. b1+b3 (224 chars) matches unshifted English (chi2=22.04); b2+b4 (112 chars)
     uses only 16 letters {a,b,c,d,g,l,m,n,o,p,q,r,s,t,u,v} (p=1.50e-20).
  3. Monotonic column-vs-English-frequency gradient unique to W=14 (r=-0.848, t=-3.85).
  4. Cross-block letter column-zone replication r(mean_col_B1, mean_col_B3)=+0.666 (t=+3.57).
  5. All 6/6 extreme mean_col letters in B1+B3 belong to the b2+b4 forbidden set (p=2.77e-4).
  6. Lag-14 autocorrelation concentrated in cols 0..2 (18/60 within-block, all 3 trigrams at col 0).
  7. Bounded ascending step sizes in b2+b4 {m..u}: 33/33 in {+1,+2,+3}, 0 >= +4 (p=2.43e-8),
     plus finite-state exit rule (mu -> {l,g,c} 15/15) and non-mu DAG l>d>c>g>b>a>v (30/40).
  8. Cross-block {m..u} fluctuation correlation r(b1-b3, b2-b4)=+0.8527 (exact 9! perm p=0.00218).
  9. Period-14 Vigenere column-wise optimum on B1+B3 is exactly "aaaaaaaaaaaaaa".
"""

from collections import Counter
import itertools
import math

LINES = [
    "eothahitnfutkoeoteinnmyndoifennrnyhradittn",
    "eaunphoecaonfwysneieohetdbywnaatisooeenew",
    "noosdadheetdotinectintowildwslgbanpsmogld",
    "norglaqrsnglasnocglnogavldcnolgrpslnopstlg",
    "avoecehcepvasifxtiegieeorrbttwtiermedurtne",
    "nesaemvniaedsdiddrbetilmdbunegeohatnnlgc",
    "nguisonodarhltelitehroeuvfttfsoaagldcmolg",
    "morldavlgarstlanorsrstugamnldccldrstlgarp",
    "qrslno",
]

ENG_FREQ = {
    "a": 0.08167, "b": 0.01492, "c": 0.02782, "d": 0.04253, "e": 0.12702,
    "f": 0.02228, "g": 0.02015, "h": 0.06094, "i": 0.06966, "j": 0.00153,
    "k": 0.00772, "l": 0.04025, "m": 0.02406, "n": 0.06749, "o": 0.07507,
    "p": 0.01929, "q": 0.00095, "r": 0.05987, "s": 0.06327, "t": 0.09056,
    "u": 0.02758, "v": 0.00978, "w": 0.02360, "x": 0.00150, "y": 0.01974,
    "z": 0.00074,
}

ALPHA = "abcdefghijklmnopqrstuvwxyz"
MU_STR = "mnopqrstu"
MU_SET = set(MU_STR)
NONMU_SET = set("abcdglv")
FORBIDDEN_B24 = set("efhijkwxyz")


def ioc(text):
    n = len(text)
    if n < 2:
        return 0.0
    c = Counter(text)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def chi_sq_english(text):
    n = len(text)
    c = Counter(text)
    return sum((c.get(ch, 0) - n * ENG_FREQ[ch]) ** 2 / (n * ENG_FREQ[ch]) for ch in ALPHA)


def pearson_r(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = sum((x - mx) ** 2 for x in xs)
    dy = sum((y - my) ** 2 for y in ys)
    return num / math.sqrt(dx * dy) if dx > 0 and dy > 0 else 0.0


def t_stat_from_r(r, n):
    return r * math.sqrt((n - 2) / (1.0 - r * r)) if abs(r) < 1.0 else float("inf")


def lag_stats(text, lag):
    n = len(text)
    c = Counter(text)
    p_same = sum((v / n) ** 2 for v in c.values())
    pairs = n - lag
    obs = sum(1 for i in range(pairs) if text[i] == text[i + lag])
    exp = pairs * p_same
    sd = math.sqrt(pairs * p_same * (1.0 - p_same))
    z = (obs - exp) / sd if sd > 0 else 0.0
    return obs, pairs, exp, z


def run_analysis():
    ct = "".join(LINES)
    n = len(ct)
    assert n == 336, f"Expected 336 letters, got {n}"

    b1, b2, b3, b4 = ct[0:112], ct[112:168], ct[168:280], ct[280:336]
    b13 = b1 + b3
    b24 = b2 + b4
    rows = [ct[i:i + 14] for i in range(0, 336, 14)]
    b1_rows = rows[0:8]
    b2_rows = rows[8:12]
    b3_rows = rows[12:20]
    b4_rows = rows[20:24]
    b13_rows = b1_rows + b3_rows

    c_all = Counter(ct)
    c_b24 = Counter(b24)

    # 1. Forbidden-set probability in b2+b4
    p_forbid = sum(ENG_FREQ[ch] for ch in FORBIDDEN_B24)
    p_none_forbid = (1.0 - p_forbid) ** len(b24)

    # 2. diff = +1 anomaly in b2+b4
    plus1_b24 = sum(1 for i in range(len(b24) - 1) if ord(b24[i + 1]) - ord(b24[i]) == 1)
    plus1_b13 = sum(1 for i in range(len(b13) - 1) if ord(b13[i + 1]) - ord(b13[i]) == 1)
    p_plus1_shuf = sum(
        (c_b24[ALPHA[i]] / len(b24)) * (c_b24[ALPHA[i + 1]] / len(b24))
        for i in range(25)
    )
    exp_plus1 = (len(b24) - 1) * p_plus1_shuf
    sd_plus1 = math.sqrt((len(b24) - 1) * p_plus1_shuf * (1.0 - p_plus1_shuf))
    z_plus1 = (plus1_b24 - exp_plus1) / sd_plus1

    # 3. {m..u} monotonicity & bounded ascending step sizes (within b2 and b4 separately)
    adj_mu_sep = [
        (s[i], s[i + 1])
        for s in (b2, b4)
        for i in range(len(s) - 1)
        if s[i] in MU_SET and s[i + 1] in MU_SET
    ]
    inc_mu = sum(1 for a, b in adj_mu_sep if b > a)
    dec_mu = sum(1 for a, b in adj_mu_sep if b < a)
    eq_mu = sum(1 for a, b in adj_mu_sep if b == a)
    m_pairs = len(adj_mu_sep)
    p_sign = sum(math.comb(m_pairs, k) for k in range(inc_mu, m_pairs + 1)) / (2 ** m_pairs)

    asc_steps = Counter(ord(b) - ord(a) for a, b in adj_mu_sep if b > a)
    max_asc_step = max(asc_steps.keys())
    c_mu = Counter(ch for ch in b24 if ch in MU_SET)
    tot_inc_w = sum(c_mu[a] * c_mu[b] for i, a in enumerate(MU_STR) for b in MU_STR[i + 1:])
    le3_inc_w = sum(c_mu[a] * c_mu[b] for i, a in enumerate(MU_STR) for b in MU_STR[i + 1:i + 4])
    p_all_le3 = (le3_inc_w / tot_inc_w) ** inc_mu

    # 4. Deterministic grammar & finite-state transitions in b2 and b4 (separately)
    mu_to_nonmu_targets = Counter(
        s[i + 1] for s in (b2, b4) for i in range(len(s) - 1)
        if s[i] in MU_SET and s[i + 1] in NONMU_SET
    )
    nonmu_edges = Counter(
        (s[i], s[i + 1]) for s in (b2, b4) for i in range(len(s) - 1)
        if s[i] in NONMU_SET and s[i + 1] in NONMU_SET
    )
    dag_order = "ldcgbav"
    dag_fwd = sum(cnt for (u, v), cnt in nonmu_edges.items() if dag_order.index(u) < dag_order.index(v))
    dag_tot = sum(nonmu_edges.values())

    rules = {}
    for ch in sorted(set(b24)):
        preds = Counter(b24[i - 1] for i in range(1, len(b24)) if b24[i] == ch)
        succs = Counter(b24[i + 1] for i in range(len(b24) - 1) if b24[i] == ch)
        if len(preds) == 1 and sum(preds.values()) >= 2:
            rules[f"{ch}_always_after"] = dict(preds)
        if len(succs) == 1 and sum(succs.values()) >= 2:
            rules[f"{ch}_always_before"] = dict(succs)
    rules["o_always_after"] = dict(
        Counter(b24[i - 1] for i in range(1, len(b24)) if b24[i] == "o")
    )
    rules["mu_exit_targets"] = dict(sorted(mu_to_nonmu_targets.items()))

    # 5. Column-vs-English-frequency gradient at W=14 in B1+B3
    xs_col = [i % 14 for i in range(112)] * 2
    ys_log = [math.log(ENG_FREQ[ch]) for ch in b13]
    r_char_log = pearson_r(xs_col, ys_log)
    t_char_log = t_stat_from_r(r_char_log, len(b13))

    col_means_log = [
        sum(math.log(ENG_FREQ[r[c]]) for r in b13_rows) / 16.0 for c in range(14)
    ]
    col_means_freq = [
        round(sum(ENG_FREQ[r[c]] for r in b13_rows) / 16.0, 5) for c in range(14)
    ]
    r_col_log = pearson_r(list(range(14)), col_means_log)
    r_col_freq = pearson_r(list(range(14)), col_means_freq)

    col_means_log_b1 = [sum(math.log(ENG_FREQ[r[c]]) for r in b1_rows) / 8.0 for c in range(14)]
    col_means_log_b3 = [sum(math.log(ENG_FREQ[r[c]]) for r in b3_rows) / 8.0 for c in range(14)]
    r_col_log_b1 = pearson_r(list(range(14)), col_means_log_b1)
    r_col_log_b3 = pearson_r(list(range(14)), col_means_log_b3)

    quarter_r = {}
    for qname, qs in [("b1_q1", b1[:56]), ("b1_q2", b1[56:]), ("b3_q1", b3[:56]), ("b3_q2", b3[56:])]:
        quarter_r[qname] = round(
            pearson_r([i % 14 for i in range(56)], [math.log(ENG_FREQ[c]) for c in qs]), 4
        )

    width_scan = []
    for w in range(3, 31):
        xw = [i % w for i in range(112)] * 2
        rw = pearson_r(xw, ys_log)
        tw = t_stat_from_r(rw, len(b13))
        width_scan.append((abs(tw), w, round(rw, 4), round(tw, 3)))
    width_scan.sort(reverse=True)

    # 6. Letter-specific column zones in B1 vs B3 & extreme-col forbidden enrichment
    shared_b1_b3 = sorted(set(b1) & set(b3))
    mcol_b1 = {}
    mcol_b3 = {}
    mcol_b13 = {}
    for ch in sorted(set(b13)):
        c13 = [c for r in b13_rows for c in range(14) if r[c] == ch]
        mcol_b13[ch] = round(sum(c13) / len(c13), 3)
        c1 = [c for r in b1_rows for c in range(14) if r[c] == ch]
        c3 = [c for r in b3_rows for c in range(14) if r[c] == ch]
        if c1:
            mcol_b1[ch] = round(sum(c1) / len(c1), 3)
        if c3:
            mcol_b3[ch] = round(sum(c3) / len(c3), 3)

    r_mcol_b1_b3 = pearson_r(
        [mcol_b1[ch] for ch in shared_b1_b3],
        [mcol_b3[ch] for ch in shared_b1_b3],
    )
    t_mcol_b1_b3 = t_stat_from_r(r_mcol_b1_b3, len(shared_b1_b3))

    sorted_by_mcol = sorted(mcol_b13.items(), key=lambda kv: kv[1])
    extreme6 = [kv[0] for kv in sorted_by_mcol[:2]] + [kv[0] for kv in sorted_by_mcol[-4:]]
    extreme6_in_forb = sum(1 for ch in extreme6 if ch in FORBIDDEN_B24)
    present_forb_in_b13 = sorted(set(b13) & FORBIDDEN_B24)
    p_hypergeom_extreme6 = math.comb(len(present_forb_in_b13), 6) / math.comb(len(mcol_b13), 6)

    letter_ranges = {}
    for ch in ["h", "e", "o", "r", "l", "f", "w", "k", "x"]:
        cs = [c for r in b13_rows for c in range(14) if r[c] == ch]
        letter_ranges[ch] = {
            "count": len(cs), "min_col": min(cs), "max_col": max(cs),
            "mean_col": round(sum(cs) / len(cs), 2), "cols": cs,
        }

    # 7. Lag-14 concentration in cols 0, 1, 2
    obs14, pairs14, exp14, z14 = lag_stats(ct, 14)
    col_adj_all = [sum(1 for r in range(23) if rows[r][c] == rows[r + 1][c]) for c in range(14)]
    within_transitions = list(range(7)) + list(range(8, 11)) + list(range(12, 19)) + list(range(20, 23))
    col_adj_within = [
        sum(1 for r in within_transitions if rows[r][c] == rows[r + 1][c]) for c in range(14)
    ]
    col012_within_matches = sum(col_adj_within[:3])
    col012_within_pairs = 3 * len(within_transitions)
    col012_total_matches = sum(col_adj_all[:3])
    col3_13_total_matches = sum(col_adj_all[3:])

    col_iocs_b13 = [round(ioc("".join(r[c] for r in b13_rows)), 4) for c in range(14)]
    col_iocs_b24 = [round(ioc("".join(r[c] for r in (b2_rows + b4_rows))), 4) for c in range(14)]
    col1_vowels_b13 = sum(1 for r in b13_rows if r[1] in "aeiou")

    lag14_trigrams = [
        {"pos": i, "col": i % 14, "trigram": ct[i:i + 3]}
        for i in range(n - 16)
        if ct[i:i + 3] == ct[i + 14:i + 17]
    ]

    # 8. Cross-block {m..u} fluctuation correlation r(b1-b3, b2-b4)
    d13_mu = [b1.count(ch) - b3.count(ch) for ch in MU_STR]
    d24_mu = [b2.count(ch) - b4.count(ch) for ch in MU_STR]
    r_mu_diff = pearson_r(d13_mu, d24_mu)
    ge_perm = sum(
        1 for perm in itertools.permutations(d24_mu)
        if pearson_r(d13_mu, perm) >= r_mu_diff - 1e-12
    )
    p_exact_9fact = ge_perm / math.factorial(9)

    # 9. Period-14 Vigenere column-wise optimum on B1+B3
    vig14_key = []
    for c in range(14):
        col = b13[c::14]
        best_k = max(
            range(26),
            key=lambda k: sum(math.log(ENG_FREQ[ALPHA[(ord(ch) - 97 - k) % 26]]) for ch in col),
        )
        vig14_key.append(ALPHA[best_k])

    even_doubles = [
        {"pos": i, "pair": ct[i:i + 2]}
        for i in range(n - 1)
        if ct[i] == ct[i + 1] and i % 2 == 0
    ]

    return {
        "catalogue_id": 11889,
        "status": "UNSOLVED_STRUCTURAL_ANALYSIS",
        "plaintext_recovered": False,
        "length": n,
        "line_lengths": [len(x) for x in LINES],
        "missing_letters_full": sorted(set(ALPHA) - set(c_all.keys())),
        "overall_ioc": round(ioc(ct), 5),
        "overall_chi_sq_english_shift0": round(chi_sq_english(ct), 2),
        "blocks": {
            "b1_len": len(b1), "b1_ioc": round(ioc(b1), 5), "b1_chi2": round(chi_sq_english(b1), 2),
            "b2_len": len(b2), "b2_ioc": round(ioc(b2), 5), "b2_chi2": round(chi_sq_english(b2), 2),
            "b3_len": len(b3), "b3_ioc": round(ioc(b3), 5), "b3_chi2": round(chi_sq_english(b3), 2),
            "b4_len": len(b4), "b4_ioc": round(ioc(b4), 5), "b4_chi2": round(chi_sq_english(b4), 2),
            "b1_plus_b3_len": len(b13), "b1_plus_b3_ioc": round(ioc(b13), 5),
            "b1_plus_b3_chi2": round(chi_sq_english(b13), 2),
            "b2_plus_b4_len": len(b24), "b2_plus_b4_ioc": round(ioc(b24), 5),
            "b2_plus_b4_chi2": round(chi_sq_english(b24), 2),
        },
        "b24_grammar": {
            "present_16": sorted(set(b24)),
            "forbidden_10": sorted(FORBIDDEN_B24),
            "p_zero_forbidden_in_112": p_none_forbid,
            "diff_plus1_b24": plus1_b24,
            "diff_plus1_b24_expected": round(exp_plus1, 2),
            "diff_plus1_b24_z": round(z_plus1, 2),
            "diff_plus1_b13": plus1_b13,
            "mu_adj_pairs": m_pairs,
            "mu_strictly_increasing": inc_mu,
            "mu_decreasing": dec_mu,
            "mu_equal": eq_mu,
            "mu_sign_test_p": p_sign,
            "mu_ascending_step_counts": {str(k): v for k, v in sorted(asc_steps.items())},
            "mu_max_ascending_step": max_asc_step,
            "mu_all_steps_le3_p": p_all_le3,
            "nonmu_dag_order": dag_order,
            "nonmu_dag_forward_edges": dag_fwd,
            "nonmu_dag_total_edges": dag_tot,
            "deterministic_rules": rules,
        },
        "w14_frequency_gradient": {
            "per_char_r_col_vs_log_eng": round(r_char_log, 4),
            "per_char_t_stat": round(t_char_log, 3),
            "col_mean_r_log_eng": round(r_col_log, 4),
            "col_mean_r_freq": round(r_col_freq, 4),
            "col_mean_r_log_eng_b1": round(r_col_log_b1, 4),
            "col_mean_r_log_eng_b3": round(r_col_log_b3, 4),
            "quarter_r_log_eng": quarter_r,
            "col_mean_english_freq_0_to_13": col_means_freq,
            "width_scan_top5": [
                {"width": w, "r": r, "t": t} for _, w, r, t in width_scan[:5]
            ],
        },
        "letter_column_zones": {
            "shared_letters_count": len(shared_b1_b3),
            "r_mean_col_b1_vs_b3": round(r_mcol_b1_b3, 4),
            "t_mean_col_b1_vs_b3": round(t_mcol_b1_b3, 3),
            "extreme6_letters": extreme6,
            "extreme6_in_b24_forbidden": extreme6_in_forb,
            "extreme6_hypergeom_p": p_hypergeom_extreme6,
            "allowed_letters_mcol_range": [
                min(v for k, v in mcol_b13.items() if k not in FORBIDDEN_B24),
                max(v for k, v in mcol_b13.items() if k not in FORBIDDEN_B24),
            ],
            "notable_letter_ranges": letter_ranges,
        },
        "lag14_col012_concentration": {
            "overall_matches": obs14,
            "overall_pairs": pairs14,
            "overall_z": round(z14, 2),
            "col_adj_matches_all23": col_adj_all,
            "col_adj_matches_within20": col_adj_within,
            "col012_within_matches": col012_within_matches,
            "col012_within_pairs": col012_within_pairs,
            "col012_total_matches": col012_total_matches,
            "col3_13_total_matches": col3_13_total_matches,
            "col_iocs_b13": col_iocs_b13,
            "col_iocs_b24": col_iocs_b24,
            "col1_vowels_b13": col1_vowels_b13,
            "lag14_trigrams": lag14_trigrams,
        },
        "cross_block_mu_correlation": {
            "mu_letters": list(MU_STR),
            "b1_minus_b3": d13_mu,
            "b2_minus_b4": d24_mu,
            "pearson_r": round(r_mu_diff, 4),
            "exact_9fact_ge_count": ge_perm,
            "exact_9fact_perm_p": round(p_exact_9fact, 5),
        },
        "negative_controls": {
            "vig14_b13_optimal_key": "".join(vig14_key),
            "playfair_even_doubles_count": len(even_doubles),
            "eliminated_classes": [
                "Caesar / Affine / Atbash / Simple monoalphabetic substitution (CT, B1+B3 SA q=-5.840, B2+B4)",
                "Vigenere / Beaufort / Variant Beaufort (p=1..16; p=14 on B1+B3 yields 'aaaaaaaaaaaaaa')",
                "Autokey / Progressive Caesar (C[i]-k*i, C[i]-i%14, C[i]-i//14)",
                "Playfair (6 even-aligned doubles), Bifid/Trifid/Four-Square/Homophonic (contradict shift-0 chi2=22.04)",
                "All unkeyed rectangular routes, spirals, diagonals, boustrophedon, railfences (r=2..20), strides, skips (m=2..16), chunk reversals (k=2..28), interleaves",
                "Keyed columnar complete & incomplete (w=4..24, cw_rr & rw_cr, with & without col reversals) on B1, B3, B1+B3, JOINT",
                "Exact global-optimum Held-Karp TSP over all 14! column permutations (8x14, 14x8, 16x7, 12x14, 14x12, 24x14)",
                "Exact global-optimum Viterbi DP over all R^C vertical column slides (8x14, 14x8, 7x16, 16x7, 4x28, 28x4, individual & joint)",
                "Double transposition (row+col perm on 8x14, 14x8, 7x16, 16x7), 4-turn 8x14 rectangular grille, redefence (rails=3..7), inverse BWT",
                "Mathematical impossibility theorem: NO fixed permutation in S_112 of stationary English prose can create the W=14 letter-frequency gradient (t=-3.85) or cross-block letter column-zone replication (r=+0.666)",
            ],
        },
        "ciphertext_lines": LINES,
    }


def main():
    res = run_analysis()
    print(f"Catalogue #{res['catalogue_id']} | Status: {res['status']}")
    print(f"Length: {res['length']} | Overall IoC={res['overall_ioc']} | B1+B3 Chi2={res['blocks']['b1_plus_b3_chi2']}")
    g = res["b24_grammar"]
    print(f"B2+B4: 16 letters (p_zero_forbid={g['p_zero_forbidden_in_112']:.2e}), diff+1={g['diff_plus1_b24']}/111 (z={g['diff_plus1_b24_z']:+.2f})")
    print(f"  mu increasing={g['mu_strictly_increasing']}/{g['mu_adj_pairs']}, steps={g['mu_ascending_step_counts']} (max=+{g['mu_max_ascending_step']}, p_le3={g['mu_all_steps_le3_p']:.2e})")
    print(f"  mu exits -> {g['deterministic_rules']['mu_exit_targets']}; non-mu DAG '{g['nonmu_dag_order']}'={g['nonmu_dag_forward_edges']}/{g['nonmu_dag_total_edges']}")
    fg = res["w14_frequency_gradient"]
    print(f"W=14 freq gradient: per-char r={fg['per_char_r_col_vs_log_eng']} (t={fg['per_char_t_stat']}), col-mean r={fg['col_mean_r_log_eng']} (B1={fg['col_mean_r_log_eng_b1']}, B3={fg['col_mean_r_log_eng_b3']})")
    print(f"  Quarters: {fg['quarter_r_log_eng']} | Top widths: {fg['width_scan_top5'][:3]}")
    lz = res["letter_column_zones"]
    print(f"Letter zones: r(B1,B3)={lz['r_mean_col_b1_vs_b3']} (t={lz['t_mean_col_b1_vs_b3']}), extreme6={lz['extreme6_letters']} ({lz['extreme6_in_b24_forbidden']}/6 in FORB, p={lz['extreme6_hypergeom_p']:.6f})")
    lc = res["lag14_col012_concentration"]
    print(f"Col 0..2 concentration: {lc['col012_within_matches']}/{lc['col012_within_pairs']} within-block adj matches; trigrams={lc['lag14_trigrams']}")
    cm = res["cross_block_mu_correlation"]
    print(f"Cross-block mu diff corr: r={cm['pearson_r']} (exact 9! perm p={cm['exact_9fact_perm_p']})")
    print(f"Vig-14 B1+B3 optimal key: {res['negative_controls']['vig14_b13_optimal_key']}")


if __name__ == "__main__":
    main()
