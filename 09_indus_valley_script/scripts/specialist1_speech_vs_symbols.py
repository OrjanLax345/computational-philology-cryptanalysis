#!/usr/bin/env python3
"""
Specialist 1: Speech vs. Non-Linguistic Symbols
Rao et al. (2009) vs. Farmer-Sproat-Witzel (2004/2014) + Iconography & Artifact Coupling
Track 9: Indus Valley Script

STRICT COMPLIANCE:
- Reads master Indus corpus + local bundle control corpora (read-only).
- Reports ALL Indus metrics on:
    (a) Complete intact len>=2 (n=3,315)
    (b) Mold-deduplicated unique_global (n=2,082)
    (c) SEAL:S unique_site_type (n=1,210)
    (d) TAB:B/I/C tablets (both raw len>=2 and unique_site_type deduplicated)
  plus unique_site_type all (n=2,284) and SEAL:S raw (n=1,264) & unique_global (n=1,119).
- Uses canonical reading order `clean_signs_rl` (terminal Jar '740' at END).
- Exact Indus-length-matched benchmark suite: real ancient epigraphic corpora
  (Meroitic, Iberian, Celtiberian, Sanskrit + Linear A/B reference) vs.
  4 explicit non-linguistic simulators (Sim A Heraldic 4-Slot, Sim B Taxonomic Commodity,
  Sim C Order-1 Markov fitted to Indus SEAL:S, Sim D Zipfian Shuffled Bag).
- Text <-> Carved Animal Iconography & Artifact Type MI with 5,000-trial
  inscription-level label-permutation nulls + per-sign Fisher exact tests with BH-FDR.
"""

import json
import math
import os
import re
import time
from collections import Counter, defaultdict

import numpy as np
from scipy.stats import fisher_exact

BASE = r"09_indus_valley_script"
INDUS_PATH = os.path.join(BASE, r"scratch\indus_valley\data\indus_corpus_clean.json")
MERO_PATH = os.path.join(BASE, r"philology-cryptanalysis-bundle\07_meroitic_kush\data\meroitic_corpus_clean.json")
PALAEO_PATH = os.path.join(BASE, r"philology-cryptanalysis-bundle\08_palaeohispanic_iberian\data\palaeohispanic_corpus_clean.json")
MW_PATH = os.path.join(BASE, r"scratch\indus_valley\raw\mw.json")
LINEAR_A_MORPH_PATH = os.path.join(BASE, r"philology-cryptanalysis-bundle\06_minoan_linear_a\data\linear_a_morphology.json")
OUT_JSON = os.path.join(BASE, r"scratch\indus_valley\data\specialist1_speech_vs_symbols.json")

SEED = 42


# ---------------------------------------------------------------------------
# Helpers: Entropy, OOS Cross-Entropy, POR, Repetition, Zipf/Heaps/Hapax
# ---------------------------------------------------------------------------

def shannon_entropy_from_counts(counts):
    arr = np.asarray(list(counts), dtype=np.float64)
    arr = arr[arr > 0]
    total = arr.sum()
    if total <= 0:
        return 0.0
    p = arr / total
    return float(-np.sum(p * np.log2(p)))


def compute_entropy_battery(seqs, n_folds=5, n_asym_perm=1000, seed=SEED):
    """
    Computes H1 (MLE, Miller-Madow), H2 forward & backward (MLE, Miller-Madow,
    and 5-fold Witten-Bell out-of-sample cross-entropy), H2/H1 ratios,
    directional asymmetry (with 1,000-trial within-inscription shuffle null),
    and positional entropy profile H(init), H(medial), H(final).
    """
    rng = np.random.default_rng(seed)
    seqs = [list(s) for s in seqs if len(s) >= 2]
    n_seqs = len(seqs)
    if n_seqs == 0:
        return {}

    uni = Counter()
    bg = Counter()
    left_c = Counter()
    right_c = Counter()
    init_c = Counter()
    med_c = Counter()
    fin_c = Counter()

    for s in seqs:
        uni.update(s)
        init_c[s[0]] += 1
        fin_c[s[-1]] += 1
        if len(s) >= 3:
            med_c.update(s[1:-1])
        for i in range(len(s) - 1):
            a, b = s[i], s[i + 1]
            bg[(a, b)] += 1
            left_c[a] += 1
            right_c[b] += 1

    N_tok = sum(uni.values())
    V = len(uni)
    N_bg = sum(bg.values())
    K_bg = len(bg)
    K_left = len(left_c)
    K_right = len(right_c)

    H1_mle = shannon_entropy_from_counts(uni.values())
    H1_mm = H1_mle + (V - 1) / (2.0 * N_tok * math.log(2.0))

    H_joint = shannon_entropy_from_counts(bg.values())
    H_left = shannon_entropy_from_counts(left_c.values())
    H_right = shannon_entropy_from_counts(right_c.values())

    H2_fwd_mle = H_joint - H_left
    H2_bwd_mle = H_joint - H_right

    H2_fwd_mm = H2_fwd_mle + (K_bg - K_left) / (2.0 * N_bg * math.log(2.0))
    H2_bwd_mm = H2_bwd_mle + (K_bg - K_right) / (2.0 * N_bg * math.log(2.0))

    # Directional asymmetry: H(X_t | X_{t-1}) - H(X_{t-1} | X_t) = H_right - H_left
    asym_mle = H2_fwd_mle - H2_bwd_mle
    asym_mm = H2_fwd_mm - H2_bwd_mm

    # 1,000-trial within-inscription shuffle null for directional asymmetry & MLE H2/H1
    # Note: shuffling within each inscription keeps exact unigram counts (H1 fixed)
    # and exact sequence lengths. For asymmetry, H_right - H_left depends ONLY on
    # which element lands first vs last in each inscription!
    # Wait: let's verify! In any sequence of length L,
    # count_left(x) = count_total(x) - I(x is last)
    # count_right(x) = count_total(x) - I(x is first)
    # So shuffling each inscription gives exact fast null for asymmetry!
    # We also run 200 full-shuffle trials for MLE H2/H1 sparsity baseline.
    vocab_list = list(uni.keys())
    s2i = {s: i for i, s in enumerate(vocab_list)}
    seq_ids = [np.array([s2i[x] for x in s], dtype=np.int32) for s in seqs]
    tot_counts = np.array([uni[s] for s in vocab_list], dtype=np.int64)

    asym_null = np.empty(n_asym_perm, dtype=np.float64)
    for t in range(n_asym_perm):
        # In a uniform random permutation of each sequence of length L,
        # (first, last) is simply a random ordered pair of distinct indices (i, j)!
        c_first = np.zeros(V, dtype=np.int64)
        c_last = np.zeros(V, dtype=np.int64)
        for arr in seq_ids:
            L = len(arr)
            i = rng.integers(0, L)
            j = rng.integers(0, L - 1)
            if j >= i:
                j += 1
            c_first[arr[i]] += 1
            c_last[arr[j]] += 1
        cl = tot_counts - c_last
        cr = tot_counts - c_first
        pl = cl[cl > 0] / N_bg
        pr = cr[cr > 0] / N_bg
        hl = -np.sum(pl * np.log2(pl))
        hr = -np.sum(pr * np.log2(pr))
        asym_null[t] = hr - hl

    asym_null_mean = float(asym_null.mean())
    asym_null_std = float(asym_null.std(ddof=1)) if asym_null.std(ddof=1) > 0 else 1e-9
    asym_z = float((asym_mle - asym_null_mean) / asym_null_std)
    asym_p_two = float((1 + np.sum(np.abs(asym_null - asym_null_mean) >= abs(asym_mle - asym_null_mean))) / (n_asym_perm + 1))

    # 100 full within-inscription shuffle trials for MLE H2/H1 finite-sample null
    n_h2_shuf = 100
    h2_shuf_vals = np.empty(n_h2_shuf, dtype=np.float64)
    for t in range(n_h2_shuf):
        s_bg = Counter()
        s_left = Counter()
        for arr in seq_ids:
            perm = rng.permutation(arr)
            for k in range(len(perm) - 1):
                a, b = int(perm[k]), int(perm[k + 1])
                s_bg[(a, b)] += 1
                s_left[a] += 1
        h2_shuf_vals[t] = shannon_entropy_from_counts(s_bg.values()) - shannon_entropy_from_counts(s_left.values())
    h2_shuf_mean = float(h2_shuf_vals.mean())
    h2_shuf_std = float(h2_shuf_vals.std(ddof=1)) if h2_shuf_vals.std(ddof=1) > 0 else 1e-9
    h2_vs_shuf_z = float((H2_fwd_mle - h2_shuf_mean) / h2_shuf_std)

    # 5-fold Cross-Validated Out-of-Sample Cross-Entropy (Witten-Bell smoothed)
    idx = rng.permutation(n_seqs)
    folds = np.array_split(idx, n_folds)
    V_global = max(V, 2)

    oos_h1_fwd_sum, oos_h2_fwd_sum = 0.0, 0.0
    oos_h1_bwd_sum, oos_h2_bwd_sum = 0.0, 0.0
    oos_bg_n = 0

    for f_idx in range(n_folds):
        test_set = set(folds[f_idx].tolist())
        tr_uni = Counter()
        tr_fwd_bg = Counter()
        tr_fwd_ctx = Counter()
        tr_fwd_types = defaultdict(set)
        tr_bwd_bg = Counter()
        tr_bwd_ctx = Counter()
        tr_bwd_types = defaultdict(set)

        for i in range(n_seqs):
            if i in test_set:
                continue
            s = seqs[i]
            tr_uni.update(s)
            for k in range(len(s) - 1):
                a, b = s[k], s[k + 1]
                tr_fwd_bg[(a, b)] += 1
                tr_fwd_ctx[a] += 1
                tr_fwd_types[a].add(b)
                tr_bwd_bg[(b, a)] += 1
                tr_bwd_ctx[b] += 1
                tr_bwd_types[b].add(a)

        N_tr = sum(tr_uni.values())
        V_tr = len(tr_uni)
        n_unseen = max(1, V_global - V_tr)
        # Exact Witten-Bell unigram probability summing to 1 over V_global
        p_unseen = (V_tr / (N_tr + V_tr)) / n_unseen if N_tr > 0 else 1.0 / V_global

        def p_uni(tok):
            c = tr_uni.get(tok, 0)
            if c > 0:
                return c / (N_tr + V_tr)
            return p_unseen

        def p_wb(target, ctx, bg_cnt, ctx_cnt, ctx_types):
            cx = ctx_cnt.get(ctx, 0)
            pu = p_uni(target)
            if cx == 0:
                return pu
            tx = len(ctx_types[ctx])
            cxy = bg_cnt.get((ctx, target), 0)
            return (cxy / (cx + tx)) + (tx / (cx + tx)) * pu

        for i in folds[f_idx]:
            s = seqs[i]
            for k in range(len(s) - 1):
                a, b = s[k], s[k + 1]
                oos_h1_fwd_sum += -math.log2(p_uni(b))
                oos_h2_fwd_sum += -math.log2(p_wb(b, a, tr_fwd_bg, tr_fwd_ctx, tr_fwd_types))
                oos_h1_bwd_sum += -math.log2(p_uni(a))
                oos_h2_bwd_sum += -math.log2(p_wb(a, b, tr_bwd_bg, tr_bwd_ctx, tr_bwd_types))
                oos_bg_n += 1

    H1_oos_fwd = oos_h1_fwd_sum / oos_bg_n
    H2_oos_fwd = oos_h2_fwd_sum / oos_bg_n
    H1_oos_bwd = oos_h1_bwd_sum / oos_bg_n
    H2_oos_bwd = oos_h2_bwd_sum / oos_bg_n

    return {
        "n_inscriptions": n_seqs,
        "n_tokens": N_tok,
        "n_bigrams": N_bg,
        "vocab_size": V,
        "mean_length": round(N_tok / n_seqs, 3),
        "H1_mle": round(H1_mle, 4),
        "H1_mm": round(H1_mm, 4),
        "H2_fwd_mle": round(H2_fwd_mle, 4),
        "H2_fwd_mm": round(H2_fwd_mm, 4),
        "H2_bwd_mle": round(H2_bwd_mle, 4),
        "H2_bwd_mm": round(H2_bwd_mm, 4),
        "H2_over_H1_mle": round(H2_fwd_mle / H1_mle, 4) if H1_mle > 0 else 0.0,
        "H2_over_H1_mm": round(H2_fwd_mm / H1_mm, 4) if H1_mm > 0 else 0.0,
        "H2_shuf_null_mle": round(h2_shuf_mean, 4),
        "H2_shuf_null_over_H1": round(h2_shuf_mean / H1_mle, 4) if H1_mle > 0 else 0.0,
        "H2_compression_vs_shuf_bits": round(h2_shuf_mean - H2_fwd_mle, 4),
        "H2_vs_shuf_z": round(h2_vs_shuf_z, 2),
        "H1_oos_fwd": round(H1_oos_fwd, 4),
        "H2_oos_fwd": round(H2_oos_fwd, 4),
        "H2_over_H1_oos": round(H2_oos_fwd / H1_oos_fwd, 4) if H1_oos_fwd > 0 else 0.0,
        "H1_oos_bwd": round(H1_oos_bwd, 4),
        "H2_oos_bwd": round(H2_oos_bwd, 4),
        "H2_bwd_over_H1_oos": round(H2_oos_bwd / H1_oos_bwd, 4) if H1_oos_bwd > 0 else 0.0,
        "dir_asym_mle_fwd_minus_bwd": round(asym_mle, 4),
        "dir_asym_mm_fwd_minus_bwd": round(asym_mm, 4),
        "dir_asym_oos_fwd_minus_bwd": round(H2_oos_fwd - H2_oos_bwd, 4),
        "dir_asym_null_mean": round(asym_null_mean, 5),
        "dir_asym_null_std": round(asym_null_std, 5),
        "dir_asym_z": round(asym_z, 2),
        "dir_asym_p_two_sided": round(asym_p_two, 5),
        "H_initial": round(shannon_entropy_from_counts(init_c.values()), 4),
        "H_medial": round(shannon_entropy_from_counts(med_c.values()), 4) if med_c else None,
        "H_final": round(shannon_entropy_from_counts(fin_c.values()), 4),
    }


def compute_por(seqs, min_cooc=5, n_perm=1000, seed=SEED):
    """
    Pairwise Positional Order Rigidity (POR):
    Across all unordered distinct sign pairs (A,B) co-occurring >= min_cooc times
    within inscriptions, computes:
      - por_mean: unweighted mean of max(c(A<B), c(B<A)) / tot(A,B)  in [0.5, 1.0]
      - por_weighted: count-weighted mean of max(c(A<B), c(B<A)) / tot(A,B) in [0.5, 1.0]
      - por_scaled_01: 2 * por_weighted - 1  in [0.0, 1.0] (Linear A scale)
    Plus exact 1,000-trial within-inscription order-shuffled permutation null!
    """
    rng = np.random.default_rng(seed)
    seqs = [list(s) for s in seqs if len(s) >= 2]
    pair_ab = Counter()
    pair_tot = Counter()

    for s in seqs:
        L = len(s)
        for i in range(L):
            a = s[i]
            for j in range(i + 1, L):
                b = s[j]
                if a == b:
                    continue
                if a < b:
                    pair_ab[(a, b)] += 1
                    pair_tot[(a, b)] += 1
                else:
                    pair_tot[(b, a)] += 1

    qual_pairs = [p for p, tot in pair_tot.items() if tot >= min_cooc]
    n_qual = len(qual_pairs)
    if n_qual == 0:
        return {
            "min_cooc": min_cooc,
            "n_qualifying_pairs": 0,
            "total_pair_instances": 0,
            "por_mean": None,
            "por_weighted": None,
            "por_scaled_01": None,
        }

    p2idx = {p: idx for idx, p in enumerate(qual_pairs)}
    tots = np.array([pair_tot[p] for p in qual_pairs], dtype=np.float64)
    obs_ab = np.array([pair_ab[p] for p in qual_pairs], dtype=np.float64)
    obs_max = np.maximum(obs_ab, tots - obs_ab)
    por_mean_obs = float(np.mean(obs_max / tots))
    por_w_obs = float(np.sum(obs_max) / np.sum(tots))
    por_01_obs = float(2.0 * por_w_obs - 1.0)

    # Pre-extract per-inscription qualifying pair index tuples (i_pos, j_pos, p_idx, is_ab_dir)
    # Using exact uniform random permutation via i.i.d. U(0,1) ranks per inscription!
    doc_events = []
    for s in seqs:
        L = len(s)
        ev = []
        for i in range(L):
            a = s[i]
            for j in range(i + 1, L):
                b = s[j]
                if a == b:
                    continue
                if a < b:
                    p = (a, b)
                    pidx = p2idx.get(p)
                    if pidx is not None:
                        ev.append((i, j, pidx))
                else:
                    p = (b, a)
                    pidx = p2idx.get(p)
                    if pidx is not None:
                        # swap order so (first_pos, second_pos) corresponds to (min_sign, max_sign)
                        ev.append((j, i, pidx))
        if ev:
            doc_events.append((L, ev))

    # Run n_perm exact permutations vectorized across trials (batching if needed)
    null_ab = np.zeros((n_perm, n_qual), dtype=np.int32)
    for L, ev in doc_events:
        # ranks shape: (n_perm, L)
        ranks = rng.random((n_perm, L))
        for pos_a, pos_b, pidx in ev:
            null_ab[:, pidx] += (ranks[:, pos_a] < ranks[:, pos_b])

    null_max = np.maximum(null_ab, tots[None, :] - null_ab)
    null_por_mean = np.mean(null_max / tots[None, :], axis=1)
    null_por_w = np.sum(null_max, axis=1) / np.sum(tots)

    nm_mean, nm_std = float(null_por_mean.mean()), float(null_por_mean.std(ddof=1))
    nw_mean, nw_std = float(null_por_w.mean()), float(null_por_w.std(ddof=1))

    z_mean = float((por_mean_obs - nm_mean) / (nm_std if nm_std > 0 else 1e-9))
    z_w = float((por_w_obs - nw_mean) / (nw_std if nw_std > 0 else 1e-9))
    p_mean = float((1 + np.sum(null_por_mean >= por_mean_obs)) / (n_perm + 1))

    # Top most rigid frequent pairs for inspection
    top_pairs = sorted(
        qual_pairs,
        key=lambda p: (pair_tot[p], max(pair_ab[p], pair_tot[p] - pair_ab[p]) / pair_tot[p]),
        reverse=True,
    )[:15]
    top_pair_info = []
    for a, b in top_pairs:
        cab = pair_ab[(a, b)]
        cba = pair_tot[(a, b)] - cab
        if cab >= cba:
            first, second, cnt = a, b, cab
        else:
            first, second, cnt = b, a, cba
        top_pair_info.append({
            "order": f"{first} -> {second}",
            "dominant_count": int(cnt),
            "total": int(pair_tot[(a, b)]),
            "rigidity": round(cnt / pair_tot[(a, b)], 4),
        })

    return {
        "min_cooc": min_cooc,
        "n_qualifying_pairs": n_qual,
        "total_pair_instances": int(np.sum(tots)),
        "por_mean": round(por_mean_obs, 4),
        "por_mean_null": round(nm_mean, 4),
        "por_mean_null_std": round(nm_std, 4),
        "por_mean_z": round(z_mean, 2),
        "por_mean_p": round(p_mean, 5),
        "por_weighted": round(por_w_obs, 4),
        "por_weighted_null": round(nw_mean, 4),
        "por_weighted_z": round(z_w, 2),
        "por_scaled_01": round(por_01_obs, 4),
        "top_frequent_pairs": top_pair_info,
    }


def compute_repetition_battery(seqs, n_iid_mc=500, seed=SEED):
    """
    Farmer-Sproat-Witzel Sign Repetition Rate:
    - Any repeated sign (len(set(s)) < len(s)), overall (L>=2), L>=4, and by L=2,3,4,5,6,7+
    - Adjacent double-sign rate (XX)
    - Non-adjacent-only repeat rate
    - Exact i.i.d. unigram-matched null (birthday paradox baseline) with z-score
      to test active anti-repetition (heraldic taboo) vs positive repetition!
    """
    rng = np.random.default_rng(seed)
    seqs = [list(s) for s in seqs if len(s) >= 2]
    n_seqs = len(seqs)
    if n_seqs == 0:
        return {}

    def summarize(subset):
        if not subset:
            return {"n": 0, "any_repeat_pct": None, "adj_double_pct": None, "non_adj_only_pct": None}
        n = len(subset)
        any_r = sum(1 for s in subset if len(set(s)) < len(s))
        adj_r = sum(1 for s in subset if any(s[i] == s[i + 1] for i in range(len(s) - 1)))
        non_adj_only = sum(
            1 for s in subset
            if (len(set(s)) < len(s)) and not any(s[i] == s[i + 1] for i in range(len(s) - 1))
        )
        return {
            "n": n,
            "any_repeat_pct": round(100.0 * any_r / n, 2),
            "adj_double_pct": round(100.0 * adj_r / n, 2),
            "non_adj_only_pct": round(100.0 * non_adj_only / n, 2),
        }

    overall = summarize(seqs)
    ge4 = summarize([s for s in seqs if len(s) >= 4])
    by_len = {}
    for L in (2, 3, 4, 5, 6):
        by_len[f"L={L}"] = summarize([s for s in seqs if len(s) == L])
    by_len["L>=7"] = summarize([s for s in seqs if len(s) >= 7])

    # i.i.d. unigram-matched Monte Carlo null (exact unigram distribution & exact length distribution)
    uni = Counter(x for s in seqs for x in s)
    probs = np.array(list(uni.values()), dtype=np.float64)
    probs /= probs.sum()
    cdf = np.cumsum(probs)
    cdf[-1] = 1.0
    lengths = np.array([len(s) for s in seqs], dtype=np.int32)
    V = len(probs)

    # Exact analytical probability of any repeat for a given length L is hard for large V,
    # so 500 fast vectorized MC trials give super-accurate mean & std for both any_repeat and adj_double!
    # Also exact analytical expected adjacent double rate:
    # P(no adj double in length L) = sum_x p_x (1 - p_x)^{L-1} ... actually Markov approx, MC is exact!
    mc_any = np.empty(n_iid_mc, dtype=np.float64)
    mc_adj = np.empty(n_iid_mc, dtype=np.float64)
    mc_any_ge4 = np.empty(n_iid_mc, dtype=np.float64)

    # Group lengths for vectorized sampling
    len_counts = Counter(lengths.tolist())
    n_ge4 = sum(c for L, c in len_counts.items() if L >= 4)

    for t in range(n_iid_mc):
        any_tot = 0
        adj_tot = 0
        any_ge4_tot = 0
        for L, cnt in len_counts.items():
            u = rng.random((cnt, L))
            draws = np.searchsorted(cdf, u)
            # Check adjacent doubles
            adj_mask = np.any(draws[:, :-1] == draws[:, 1:], axis=1)
            adj_tot += int(adj_mask.sum())
            # Check any repeat: sort along axis=1 and check adjacent equality
            s_draws = np.sort(draws, axis=1)
            any_mask = np.any(s_draws[:, :-1] == s_draws[:, 1:], axis=1)
            any_cnt = int(any_mask.sum())
            any_tot += any_cnt
            if L >= 4:
                any_ge4_tot += any_cnt
        mc_any[t] = 100.0 * any_tot / n_seqs
        mc_adj[t] = 100.0 * adj_tot / n_seqs
        mc_any_ge4[t] = 100.0 * any_ge4_tot / n_ge4 if n_ge4 > 0 else 0.0

    def z_stat(obs, arr):
        m = float(arr.mean())
        sd = float(arr.std(ddof=1)) if arr.std(ddof=1) > 0 else 1e-9
        return round(m, 2), round(sd, 2), round(float((obs - m) / sd), 2)

    iid_any_m, iid_any_sd, iid_any_z = z_stat(overall["any_repeat_pct"], mc_any)
    iid_adj_m, iid_adj_sd, iid_adj_z = z_stat(overall["adj_double_pct"], mc_adj)
    iid_ge4_m, iid_ge4_sd, iid_ge4_z = z_stat(ge4["any_repeat_pct"] or 0.0, mc_any_ge4) if n_ge4 > 0 else (None, None, None)

    return {
        "overall_L_ge2": overall,
        "L_ge4": ge4,
        "by_length": by_len,
        "iid_unigram_null": {
            "any_repeat_pct_mean": iid_any_m,
            "any_repeat_pct_std": iid_any_sd,
            "any_repeat_z_vs_iid": iid_any_z,
            "adj_double_pct_mean": iid_adj_m,
            "adj_double_pct_std": iid_adj_sd,
            "adj_double_z_vs_iid": iid_adj_z,
            "L_ge4_any_repeat_pct_mean": iid_ge4_m,
            "L_ge4_any_repeat_z_vs_iid": iid_ge4_z,
        },
    }


def compute_zipf_heaps_hapax(seqs, n_heaps_shuf=20, seed=SEED):
    rng = np.random.default_rng(seed)
    seqs = [list(s) for s in seqs if len(s) >= 2]
    uni = Counter(x for s in seqs for x in s)
    N = sum(uni.values())
    V = len(uni)
    if V < 3:
        return {}

    freqs = np.array(sorted(uni.values(), reverse=True), dtype=np.float64)
    ranks = np.arange(1, V + 1, dtype=np.float64)

    def fit_zipf(r_arr, f_arr):
        lr = np.log10(r_arr)
        lf = np.log10(f_arr)
        slope, intercept = np.polyfit(lr, lf, 1)
        pred = slope * lr + intercept
        ss_res = np.sum((lf - pred) ** 2)
        ss_tot = np.sum((lf - lf.mean()) ** 2)
        r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0
        return round(float(-slope), 4), round(float(r2), 4)

    zipf_all, r2_all = fit_zipf(ranks, freqs)
    top_k = min(100, V)
    zipf_top100, r2_top100 = fit_zipf(ranks[:top_k], freqs[:top_k])

    # Heaps' law beta across 20 random orderings of inscriptions
    betas = []
    n_seqs = len(seqs)
    checkpoints = np.unique(np.linspace(max(10, n_seqs // 25), n_seqs, 40, dtype=int))
    for _ in range(n_heaps_shuf):
        order = rng.permutation(n_seqs)
        seen = set()
        tok_n = 0
        xs, ys = [], []
        cp_set = set(checkpoints.tolist())
        for step, idx in enumerate(order, 1):
            s = seqs[idx]
            seen.update(s)
            tok_n += len(s)
            if step in cp_set:
                xs.append(math.log10(tok_n))
                ys.append(math.log10(len(seen)))
        if len(xs) >= 3:
            b, _ = np.polyfit(xs, ys, 1)
            betas.append(float(b))

    n_hapax = sum(1 for c in uni.values() if c == 1)
    return {
        "vocab_size": V,
        "n_tokens": N,
        "ttr": round(V / N, 4),
        "zipf_alpha_all": zipf_all,
        "zipf_r2_all": r2_all,
        "zipf_alpha_top100": zipf_top100,
        "zipf_r2_top100": r2_top100,
        "heaps_beta_mean": round(float(np.mean(betas)), 4) if betas else None,
        "heaps_beta_std": round(float(np.std(betas, ddof=1)), 4) if len(betas) > 1 else 0.0,
        "n_hapax": n_hapax,
        "hapax_type_share": round(n_hapax / V, 4),
        "hapax_token_share": round(n_hapax / N, 4),
    }


def full_profile(seqs, label, n_por_perm=1000, n_asym_perm=1000, seed=SEED):
    ent = compute_entropy_battery(seqs, n_folds=5, n_asym_perm=n_asym_perm, seed=seed)
    por = compute_por(seqs, min_cooc=5, n_perm=n_por_perm, seed=seed + 1)
    rep = compute_repetition_battery(seqs, n_iid_mc=500, seed=seed + 2)
    zhh = compute_zipf_heaps_hapax(seqs, n_heaps_shuf=20, seed=seed + 3)
    return {
        "label": label,
        "entropy": ent,
        "por": por,
        "repetition": rep,
        "zipf_heaps_hapax": zhh,
    }


# ---------------------------------------------------------------------------
# Analysis 2: Exact Indus-Length-Matched Real Languages & 4 Simulators
# ---------------------------------------------------------------------------

def sample_nonoverlapping_windows(stream_list, target_lengths, seed=SEED):
    """
    Given a list of real inscription sequences (words, chars, or syllables),
    extracts non-overlapping contiguous chunks matching `target_lengths`
    (shuffling the target lengths and inscription order cleanly without ever
    crossing inscription boundaries!). If the corpus has fewer tokens than needed
    for all 1,210 sequences, stops cleanly without duplicating any text!
    """
    rng = np.random.default_rng(seed)
    t_lens = list(target_lengths)
    rng.shuffle(t_lens)

    # Maintain pool of remaining contiguous segments from each inscription
    # Shuffle inscriptions first
    segs = [list(s) for s in stream_list if len(s) >= 2]
    rng.shuffle(segs)

    out = []
    # Sort target lengths descending? No, preserve exact empirical length proportions!
    # Greedy match from pool without crossing inscription boundaries
    for L in t_lens:
        # Find all segments with length >= L
        eligible = [i for i, seg in enumerate(segs) if len(seg) >= L]
        if not eligible:
            continue
        pick = eligible[int(rng.integers(0, len(eligible)))]
        seg = segs[pick]
        # Take prefix of length L (preserving natural phrase/word start structure!)
        out.append(seg[:L])
        rem = seg[L:]
        if len(rem) >= 2:
            segs[pick] = rem
        else:
            segs.pop(pick)
    return out


def sample_concatenated_word_chunks(word_unit_lists, target_lengths, seed=SEED):
    """
    For lexicon/headword corpora (like Sanskrit mw.json where individual dictionary
    headwords are 1-5 aksharas long), concatenates distinct real words (without
    replacement!) until reaching exact target length L (trimming last word only if
    needed, or picking words whose lengths sum to L).
    """
    rng = np.random.default_rng(seed)
    pool = [list(w) for w in word_unit_lists if len(w) >= 1]
    rng.shuffle(pool)
    by_len = defaultdict(list)
    for w in pool:
        by_len[len(w)].append(w)

    t_lens = list(target_lengths)
    rng.shuffle(t_lens)
    out = []
    idx = 0
    for L in t_lens:
        # Prefer exact single word of length L if available (~natural short inscription)
        if by_len[L]:
            out.append(by_len[L].pop())
            continue
        # Otherwise combine 2+ distinct words without replacement to hit exact length L
        chunk = []
        attempts = 0
        while len(chunk) < L and attempts < 50:
            attempts += 1
            need = L - len(chunk)
            avail_lens = [k for k, lst in by_len.items() if lst and k <= need]
            if not avail_lens:
                avail_lens = [k for k, lst in by_len.items() if lst]
                if not avail_lens:
                    break
                k = min(avail_lens)
                w = by_len[k].pop()
                chunk.extend(w[:need])
            else:
                # pick a random available length <= need (preferring exact match)
                if need in avail_lens and rng.random() < 0.7:
                    k = need
                else:
                    k = avail_lens[int(rng.integers(0, len(avail_lens)))]
                chunk.extend(by_len[k].pop())
        if len(chunk) == L:
            out.append(chunk)
    return out


def segment_iberian_semisyllabic(word):
    """
    Segments a transliterated Iberian word into approximate Levantino
    semi-syllabic signs: stop + vowel -> CV syllabogram (ka, ke, ki, ko, ku,
    ta, te, ti, to, tu, ba, be, bi, bo, bu, etc.), all other letters -> single sign.
    """
    stops = set("kbdgptc")
    vowels = set("aeiou")
    w = re.sub(r"[^a-z]", "", word.lower())
    signs = []
    i = 0
    while i < len(w):
        if w[i] in stops and i + 1 < len(w) and w[i + 1] in vowels:
            signs.append(w[i : i + 2])
            i += 2
        else:
            signs.append(w[i])
            i += 1
    return signs


def segment_devanagari_aksharas(word):
    """
    Splits a Devanagari Sanskrit word into orthographic aksharas (syllabic clusters:
    optional C+virama chain + base C/V + optional vowel matra/anusvara/visarga).
    """
    VIRAMA = "\u094d"
    # Match: (consonant + virama)* + (consonant or independent vowel) + (dependent signs/matras/marks)*
    pattern = re.compile(
        r"(?:[\u0915-\u0939\u0958-\u095f]\u094d)*"
        r"[\u0904-\u0939\u0958-\u0961]"
        r"[\u0900-\u0903\u093a-\u094c\u094e-\u0957\u0962-\u0963]*"
    )
    return pattern.findall(word)


def build_simulators(seals_ust, seed=SEED):
    """
    Builds 4 explicit non-linguistic simulators matched to Indus SEAL:S unique_site_type
    exact length distribution (n=1,210) and vocabulary size (V=506):
      Sim A: Sproat-style Rigid 4-Slot Heraldic Emblem Grammar
             ([Clan/Deity] + [Sub-emblem] + [Title/Modifier] + [Terminal Marker],
              fixed disjoint slot order, no within-badge emblem repetition)
      Sim B: Administrative Commodity-Tag Taxonomic Code
             ([Category] + [Category-Specific Subtype] + [Qualifier] + [Quantity/Unit])
      Sim C: Order-1 Markov Generator fitted directly to Indus SEAL:S bigrams
      Sim D: Zipfian Shuffled Bag-of-Signs Null (i.i.d. draws from exact SEAL:S unigrams)
    """
    rng = np.random.default_rng(seed)
    target_lengths = [len(s) for s in seals_ust]
    n_seqs = len(target_lengths)

    uni = Counter(x for s in seals_ust for x in s)
    vocab = sorted(uni.keys())
    V = len(vocab)  # 506

    def zipf_probs(k, alpha=1.25):
        r = np.arange(1, k + 1, dtype=np.float64)
        p = 1.0 / (r ** alpha)
        return p / p.sum()

    # --- Sim A: Sproat Rigid 4-Slot Heraldic Emblem Grammar ---
    # Disjoint slot inventories totaling V=506:
    # Slot 1 (Initial Clan/Institution): 120 signs
    # Slot 2 (Medial Personal/Lineage Emblem): 220 signs
    # Slot 3 (Title / Secondary Attribute): 140 signs
    # Slot 4 (Terminal Status Marker, strongly peaked like Jar '740'): 26 signs
    s1 = [f"S1_{i:03d}" for i in range(120)]
    s2 = [f"S2_{i:03d}" for i in range(220)]
    s3 = [f"S3_{i:03d}" for i in range(140)]
    s4 = [f"S4_{i:03d}" for i in range(V - 480)]  # 26 signs
    p1 = zipf_probs(len(s1), 1.15)
    p2 = zipf_probs(len(s2), 1.10)
    p3 = zipf_probs(len(s3), 1.15)
    p4 = zipf_probs(len(s4), 1.65)  # top terminal ~38% like Jar 740

    sim_a = []
    for L in target_lengths:
        if L == 2:
            # Slot 1 + Slot 4 (or Slot 2 + Slot 4)
            if rng.random() < 0.7:
                seq = [s1[rng.choice(len(s1), p=p1)], s4[rng.choice(len(s4), p=p4)]]
            else:
                seq = [s2[rng.choice(len(s2), p=p2)], s4[rng.choice(len(s4), p=p4)]]
        elif L == 3:
            seq = [
                s1[rng.choice(len(s1), p=p1)],
                s2[rng.choice(len(s2), p=p2)],
                s4[rng.choice(len(s4), p=p4)],
            ]
        else:
            # 1 from Slot 1, k2 from Slot 2 (without replacement), k3 from Slot 3 (without replacement), 1 from Slot 4
            rem = L - 2
            k2 = max(1, int(round(rem * 0.55)))
            k3 = rem - k2
            c1 = [s1[rng.choice(len(s1), p=p1)]]
            c2 = [s2[i] for i in rng.choice(len(s2), size=min(k2, len(s2)), replace=False, p=p2)]
            c3 = [s3[i] for i in rng.choice(len(s3), size=min(k3, len(s3)), replace=False, p=p3)] if k3 > 0 else []
            c4 = [s4[rng.choice(len(s4), p=p4)]]
            seq = c1 + c2 + c3 + c4
        sim_a.append(seq)

    # Also build Sim A_with_rep (same 4 slots, independent within-slot draws WITH replacement)
    # to isolate the exact effect of heraldic anti-repetition!
    sim_a_rep = []
    for L in target_lengths:
        if L == 2:
            seq = [s1[rng.choice(len(s1), p=p1)], s4[rng.choice(len(s4), p=p4)]]
        elif L == 3:
            seq = [s1[rng.choice(len(s1), p=p1)], s2[rng.choice(len(s2), p=p2)], s4[rng.choice(len(s4), p=p4)]]
        else:
            rem = L - 2
            k2 = max(1, int(round(rem * 0.55)))
            k3 = rem - k2
            c1 = [s1[rng.choice(len(s1), p=p1)]]
            c2 = [s2[i] for i in rng.choice(len(s2), size=k2, replace=True, p=p2)]
            c3 = [s3[i] for i in rng.choice(len(s3), size=k3, replace=True, p=p3)] if k3 > 0 else []
            c4 = [s4[rng.choice(len(s4), p=p4)]]
            seq = c1 + c2 + c3 + c4
        sim_a_rep.append(seq)

    # --- Sim B: Administrative Commodity-Tag Taxonomic Code ---
    # 24 Categories -> each category governs a specific cluster of ~14 Subtypes (total 336)
    # plus 116 Qualifiers/Locations + 30 Quantity/Unit signs (total 506).
    n_cat = 24
    cats = [f"CAT_{i:02d}" for i in range(n_cat)]
    p_cat = zipf_probs(n_cat, 1.15)
    sub_per_cat = 14
    sub_pools = [[f"SUB_{c:02d}_{j:02d}" for j in range(sub_per_cat)] for c in range(n_cat)]
    p_sub = zipf_probs(sub_per_cat, 1.25)
    n_qual = 116
    quals = [f"QAL_{i:03d}" for i in range(n_qual)]
    p_qual = zipf_probs(n_qual, 1.20)
    n_unit = V - n_cat - n_cat * sub_per_cat - n_qual  # 30
    units = [f"UNT_{i:02d}" for i in range(n_unit)]
    p_unit = zipf_probs(n_unit, 1.45)

    sim_b = []
    for L in target_lengths:
        c_idx = int(rng.choice(n_cat, p=p_cat))
        cat_tok = cats[c_idx]
        if L == 2:
            # Category + Unit or Category + Subtype
            if rng.random() < 0.6:
                seq = [cat_tok, units[rng.choice(n_unit, p=p_unit)]]
            else:
                seq = [cat_tok, sub_pools[c_idx][rng.choice(sub_per_cat, p=p_sub)]]
        elif L == 3:
            seq = [
                cat_tok,
                sub_pools[c_idx][rng.choice(sub_per_cat, p=p_sub)],
                units[rng.choice(n_unit, p=p_unit)],
            ]
        else:
            # Category + 1-2 Category-specific Subtypes + (L-3 or L-4) Qualifiers + Quantity/Unit
            n_s = 1 if L <= 5 else 2
            subs = [sub_pools[c_idx][i] for i in rng.choice(sub_per_cat, size=n_s, replace=False, p=p_sub)]
            n_q = L - 2 - n_s
            qs = [quals[i] for i in rng.choice(n_qual, size=min(n_q, n_qual), replace=False, p=p_qual)] if n_q > 0 else []
            u_tok = units[rng.choice(n_unit, p=p_unit)]
            seq = [cat_tok] + subs + qs + [u_tok]
        sim_b.append(seq)

    # --- Sim C: Order-1 Markov Generator fitted to Indus SEAL:S bigrams ---
    init_c = Counter(s[0] for s in seals_ust)
    init_keys = list(init_c.keys())
    init_p = np.array([init_c[k] for k in init_keys], dtype=np.float64)
    init_p /= init_p.sum()

    trans = defaultdict(Counter)
    for s in seals_ust:
        for i in range(len(s) - 1):
            trans[s[i]][s[i + 1]] += 1
    trans_probs = {}
    for k, ctr in trans.items():
        ks = list(ctr.keys())
        ps = np.array([ctr[x] for x in ks], dtype=np.float64)
        ps /= ps.sum()
        trans_probs[k] = (ks, ps)

    uni_keys = list(uni.keys())
    uni_p = np.array([uni[k] for k in uni_keys], dtype=np.float64)
    uni_p /= uni_p.sum()

    sim_c = []
    for L in target_lengths:
        cur = init_keys[rng.choice(len(init_keys), p=init_p)]
        seq = [cur]
        for _ in range(L - 1):
            if cur in trans_probs:
                ks, ps = trans_probs[cur]
                cur = ks[rng.choice(len(ks), p=ps)]
            else:
                cur = uni_keys[rng.choice(len(uni_keys), p=uni_p)]
            seq.append(cur)
        sim_c.append(seq)

    # --- Sim D: Zipfian Shuffled Bag-of-Signs Null (i.i.d. from exact SEAL:S unigrams) ---
    sim_d = []
    for L in target_lengths:
        draws = rng.choice(len(uni_keys), size=L, replace=True, p=uni_p)
        sim_d.append([uni_keys[i] for i in draws])

    return {
        "SimA_Heraldic_4Slot_NoRep": sim_a,
        "SimA2_Heraldic_4Slot_WithRep": sim_a_rep,
        "SimB_Admin_Commodity_Code": sim_b,
        "SimC_Markov1_Indus_Fitted": sim_c,
        "SimD_Zipfian_Bag_IID": sim_d,
    }


# ---------------------------------------------------------------------------
# Analysis 3: Text <-> Iconography & Artifact Type MI + Fisher BH-FDR
# ---------------------------------------------------------------------------

def clean_animal_class(symbol_raw):
    s = (symbol_raw or "").strip()
    if s.startswith("Bull1"):
        return "UNICORN"
    if s == "Gaur":
        return "SHORT_HORNED_BULL"
    if s in ("Zebu", "Bult"):
        return "ZEBU"
    if s == "Elep":
        return "ELEPHANT"
    if s == "Rhin":
        return "RHINO"
    if s == "Tigr":
        return "TIGER"
    if s == "Buff":
        return "WATER_BUFFALO"
    if s in ("Mult", "Comp", "CompBull") or s.startswith("Comp"):
        return "COMPOSITE"
    if s in ("None", "-", ""):
        return "NONE"
    return "OTHER_RARE"


def bh_fdr(pvals):
    """Exact Benjamini-Hochberg FDR q-values."""
    m = len(pvals)
    if m == 0:
        return []
    order = np.argsort(pvals)
    qvals = np.empty(m, dtype=np.float64)
    prev = 1.0
    for rank_idx in range(m - 1, -1, -1):
        i = order[rank_idx]
        rank = rank_idx + 1
        q = min(prev, pvals[i] * m / rank)
        qvals[i] = q
        prev = q
    return qvals.tolist()


def compute_mi_permutation(records, label_fn, mode="token", n_perm=5000, seed=SEED):
    """
    Vectorized Mutual Information I(Sign; Class), NMI, Uncertainty Coefficient U(Class|Sign),
    and Cramer's V with EXACT inscription-level label permutation (n_perm=5,000)!
    mode='token': token counts per inscription; mode='presence': binary sign presence per inscription.
    """
    rng = np.random.default_rng(seed)
    docs = []
    labels = []
    for r in records:
        lbl = label_fn(r)
        if lbl is None:
            continue
        docs.append(r["clean_signs_rl"])
        labels.append(lbl)

    n_docs = len(docs)
    classes = sorted(set(labels))
    C = len(classes)
    c2i = {c: i for i, c in enumerate(classes)}
    y = np.array([c2i[l] for l in labels], dtype=np.int32)

    vocab = sorted(set(x for d in docs for x in d))
    V = len(vocab)
    s2i = {s: i for i, s in enumerate(vocab)}

    # Build (n_docs, V) matrix M
    M = np.zeros((n_docs, V), dtype=np.float64)
    for idx, d in enumerate(docs):
        if mode == "presence":
            for s in set(d):
                M[idx, s2i[s]] = 1.0
        else:
            for s in d:
                M[idx, s2i[s]] += 1.0

    # Precompute column sums K_s and total N (invariant under inscription label permutation!)
    K_s = M.sum(axis=0)  # shape (V,)
    N = float(K_s.sum())
    log2_K_s = np.where(K_s > 0, np.log2(np.maximum(K_s, 1e-30)), 0.0)
    H_S = float(-np.sum((K_s[K_s > 0] / N) * np.log2(K_s[K_s > 0] / N)))

    def stats_from_labels(y_vec):
        # Contingency matrix T of shape (C, V)
        T = np.zeros((C, V), dtype=np.float64)
        np.add.at(T, y_vec, M)
        R_c = T.sum(axis=1)  # shape (C,)
        # MI
        nz = T > 0
        # I = (1/N) * sum_{T>0} T * (log2(T) + log2(N) - log2(R_c) - log2(K_s))
        log2_R = np.where(R_c > 0, np.log2(np.maximum(R_c, 1e-30)), 0.0)
        mi_mat = np.where(
            nz,
            T * (np.log2(np.maximum(T, 1e-30)) + math.log2(N) - log2_R[:, None] - log2_K_s[None, :]),
            0.0,
        )
        mi = float(mi_mat.sum() / N)
        # H(Class)
        p_c = R_c[R_c > 0] / N
        H_C = float(-np.sum(p_c * np.log2(p_c)))
        # Chi-square & Cramer's V
        E = np.outer(R_c, K_s) / N
        chi2 = float(np.sum(np.where(E > 0, (T - E) ** 2 / E, 0.0)))
        denom = N * min(C - 1, V - 1)
        v = math.sqrt(chi2 / denom) if denom > 0 else 0.0
        return mi, H_C, chi2, v

    mi_obs, H_C_obs, chi2_obs, v_obs = stats_from_labels(y)

    # 5,000 exact inscription-level permutations (vectorized one-hot matmul is even faster!)
    # Check size: (C, n_docs) @ (n_docs, V)
    # Wait: using np.bincount / matmul with (C, n_docs) or simple loop over 5,000 permutations
    # Let's use one-hot matrix Y_oh of shape (n_docs, C) -> T = Y_oh[perm].T @ M
    # Even better: pre-allocate M_f32 for ultra-fast BLAS GEMM!
    M_f32 = M.astype(np.float32)
    K_s_f = K_s.astype(np.float64)
    log2_N = math.log2(N)
    inv_N = 1.0 / N
    min_dim = min(C - 1, V - 1)

    mi_null = np.empty(n_perm, dtype=np.float64)
    v_null = np.empty(n_perm, dtype=np.float64)

    Y_base = np.zeros((n_docs, C), dtype=np.float32)
    Y_base[np.arange(n_docs), y] = 1.0

    for t in range(n_perm):
        perm = rng.permutation(n_docs)
        # T = Y_base[perm].T @ M_f32 -> shape (C, V)
        T = (Y_base[perm].T @ M_f32).astype(np.float64)
        R_c = T.sum(axis=1)
        log2_R = np.where(R_c > 0, np.log2(np.maximum(R_c, 1e-30)), 0.0)
        nz = T > 0
        # Compute MI only on nonzero entries
        r_idx, c_idx = np.nonzero(nz)
        t_nz = T[r_idx, c_idx]
        mi_val = float(np.sum(t_nz * (np.log2(t_nz) + log2_N - log2_R[r_idx] - log2_K_s[c_idx])) * inv_N)
        mi_null[t] = mi_val

        # Chi2 = N * (sum_{T>0} T^2 / (R_c * K_s) - 1) — super fast identity!
        chi2_val = N * (float(np.sum((t_nz * t_nz) / (R_c[r_idx] * K_s_f[c_idx]))) - 1.0)
        v_null[t] = math.sqrt(max(0.0, chi2_val) / (N * min_dim)) if min_dim > 0 else 0.0

    mi_mean = float(mi_null.mean())
    mi_std = float(mi_null.std(ddof=1)) if mi_null.std(ddof=1) > 0 else 1e-9
    mi_z = float((mi_obs - mi_mean) / mi_std)
    mi_p = float((1 + np.sum(mi_null >= mi_obs)) / (n_perm + 1))

    v_mean = float(v_null.mean())
    v_std = float(v_null.std(ddof=1)) if v_null.std(ddof=1) > 0 else 1e-9
    v_z = float((v_obs - v_mean) / v_std)
    v_p = float((1 + np.sum(v_null >= v_obs)) / (n_perm + 1))

    class_counts = dict(Counter(labels))
    nmi_min = mi_obs / min(H_S, H_C_obs) if min(H_S, H_C_obs) > 0 else 0.0
    nmi_geo = 2.0 * mi_obs / (H_S + H_C_obs) if (H_S + H_C_obs) > 0 else 0.0
    u_class_given_sign = mi_obs / H_C_obs if H_C_obs > 0 else 0.0
    excess_mi = mi_obs - mi_mean
    excess_u_class = excess_mi / H_C_obs if H_C_obs > 0 else 0.0

    return {
        "mode": mode,
        "n_inscriptions": n_docs,
        "n_observations": int(N),
        "n_classes": C,
        "n_signs": V,
        "class_counts": class_counts,
        "H_sign_bits": round(H_S, 4),
        "H_class_bits": round(H_C_obs, 4),
        "MI_obs_bits": round(mi_obs, 5),
        "MI_null_mean_bits": round(mi_mean, 5),
        "MI_null_std_bits": round(mi_std, 5),
        "MI_excess_bits": round(excess_mi, 5),
        "MI_z": round(mi_z, 2),
        "MI_p_perm": round(mi_p, 5),
        "NMI_min": round(nmi_min, 5),
        "NMI_sym": round(nmi_geo, 5),
        "U_class_given_sign": round(u_class_given_sign, 5),
        "U_class_given_sign_excess": round(excess_u_class, 5),
        "chi2": round(chi2_obs, 2),
        "cramers_V": round(v_obs, 4),
        "cramers_V_null_mean": round(v_mean, 4),
        "cramers_V_z": round(v_z, 2),
        "cramers_V_p_perm": round(v_p, 5),
    }


def fisher_screen_binary(records, pos_mask_fn, min_doc_freq=5, top_n=20):
    """
    Per-sign two-sided Fisher's exact test (inscription-level presence/absence)
    with BH-FDR correction across all signs appearing in >= min_doc_freq inscriptions.
    """
    n_total = len(records)
    pos_flags = [bool(pos_mask_fn(r)) for r in records]
    n_pos = sum(pos_flags)
    n_neg = n_total - n_pos

    sign_pos = Counter()
    sign_neg = Counter()
    for r, is_pos in zip(records, pos_flags):
        for s in set(r["clean_signs_rl"]):
            if is_pos:
                sign_pos[s] += 1
            else:
                sign_neg[s] += 1

    all_signs = sorted(set(sign_pos.keys()) | set(sign_neg.keys()))
    tested = []
    for s in all_signs:
        a = sign_pos[s]
        b = sign_neg[s]
        if a + b < min_doc_freq:
            continue
        c = n_pos - a
        d = n_neg - b
        odds, p = fisher_exact([[a, b], [c, d]], alternative="two-sided")
        rate_pos = a / n_pos if n_pos > 0 else 0.0
        rate_neg = b / n_neg if n_neg > 0 else 0.0
        tested.append({
            "sign": s,
            "in_pos": a,
            "in_neg": b,
            "total_docs": a + b,
            "rate_pos_pct": round(100.0 * rate_pos, 2),
            "rate_neg_pct": round(100.0 * rate_neg, 2),
            "odds_ratio": round(float(odds), 3) if math.isfinite(odds) else "inf",
            "direction": "ENRICHED" if rate_pos >= rate_neg else "DEPLETED",
            "p_raw": float(p),
        })

    qvals = bh_fdr([x["p_raw"] for x in tested])
    for x, q in zip(tested, qvals):
        x["q_fdr"] = round(q, 6)
        x["p_raw"] = round(x["p_raw"], 6)

    tested.sort(key=lambda x: (x["q_fdr"], x["p_raw"]))
    sig_05 = [x for x in tested if x["q_fdr"] < 0.05]
    sig_10 = [x for x in tested if x["q_fdr"] < 0.10]

    return {
        "n_total": n_total,
        "n_pos": n_pos,
        "n_neg": n_neg,
        "n_signs_tested": len(tested),
        "n_sig_fdr_05": len(sig_05),
        "n_sig_fdr_10": len(sig_10),
        "sig_fdr_05": sig_05[:top_n],
        "top_hits": tested[:top_n],
    }


def main():
    t0 = time.time()
    print("=== SPECIALIST 1: SPEECH vs NON-LINGUISTIC SYMBOLS (INDUS VALLEY SCRIPT) ===")

    # -----------------------------------------------------------------------
    # Load Master Indus Corpus
    # -----------------------------------------------------------------------
    with open(INDUS_PATH, "r", encoding="utf-8") as f:
        indus_data = json.load(f)
    recs = indus_data["records"]

    # Strict complete intact len>=2 subsets
    sc2 = [r for r in recs if r.get("is_strict_complete") and r.get("n_signs_clean", 0) >= 2]
    ug2 = [r for r in sc2 if r.get("is_unique_global")]
    ust2 = [r for r in sc2 if r.get("is_unique_site_type")]

    seals_raw = [r for r in sc2 if r.get("type") == "SEAL:S"]
    seals_ust = [r for r in ust2 if r.get("type") == "SEAL:S"]
    seals_ug = [r for r in ug2 if r.get("type") == "SEAL:S"]

    tabs_raw = [r for r in sc2 if r.get("type") in ("TAB:B", "TAB:I", "TAB:C")]
    tabs_ust = [r for r in ust2 if r.get("type") in ("TAB:B", "TAB:I", "TAB:C")]
    tabs_ug = [r for r in ug2 if r.get("type") in ("TAB:B", "TAB:I", "TAB:C")]

    print(f"Loaded Indus splits: sc2={len(sc2)}, ug2={len(ug2)}, ust2={len(ust2)}, "
          f"SEAL:S_ust={len(seals_ust)}, SEAL:S_raw={len(seals_raw)}, "
          f"TAB_raw={len(tabs_raw)}, TAB_ust={len(tabs_ust)}")

    # Sanity verification of canonical reading order clean_signs_rl
    jar_first = sum(1 for r in sc2 if r["clean_signs_rl"][0] == "740")
    jar_last = sum(1 for r in sc2 if r["clean_signs_rl"][-1] == "740")
    assert jar_last > 100 * jar_first, f"Reading order check failed: 740 first={jar_first}, last={jar_last}"

    # -----------------------------------------------------------------------
    # ANALYSIS 1: 6-Axis Entropy, Order Rigidity & Repetition Battery
    # -----------------------------------------------------------------------
    print("\n[1/3] Running 6-Axis Entropy, Order Rigidity & Repetition Battery across Indus splits...")
    indus_splits = {
        "Indus_Complete_All_len2": [r["clean_signs_rl"] for r in sc2],
        "Indus_Unique_Global": [r["clean_signs_rl"] for r in ug2],
        "Indus_Unique_SiteType": [r["clean_signs_rl"] for r in ust2],
        "Indus_SEAL_S_Unique_SiteType": [r["clean_signs_rl"] for r in seals_ust],
        "Indus_SEAL_S_Unique_Global": [r["clean_signs_rl"] for r in seals_ug],
        "Indus_SEAL_S_All": [r["clean_signs_rl"] for r in seals_raw],
        "Indus_Tablets_BIC_All": [r["clean_signs_rl"] for r in tabs_raw],
        "Indus_Tablets_BIC_Unique_SiteType": [r["clean_signs_rl"] for r in tabs_ust],
    }

    analysis1 = {}
    for k, seqs in indus_splits.items():
        analysis1[k] = full_profile(seqs, k, n_por_perm=1000, n_asym_perm=1000, seed=SEED)
        p = analysis1[k]
        print(
            f"  {k:<36} n={p['entropy']['n_inscriptions']:>4} V={p['entropy']['vocab_size']:>3} "
            f"H1={p['entropy']['H1_mle']:.2f} H2/H1(MLE)={p['entropy']['H2_over_H1_mle']:.3f} "
            f"H2/H1(OOS)={p['entropy']['H2_over_H1_oos']:.3f} "
            f"dH={p['entropy']['dir_asym_mle_fwd_minus_bwd']:+.3f}(z={p['entropy']['dir_asym_z']:+.1f}) "
            f"POR={p['por']['por_mean']:.4f}(z={p['por']['por_mean_z']:+.1f}) "
            f"Rep={p['repetition']['overall_L_ge2']['any_repeat_pct']:.1f}%(iid={p['repetition']['iid_unigram_null']['any_repeat_pct_mean']:.1f}%,z={p['repetition']['iid_unigram_null']['any_repeat_z_vs_iid']:+.1f}) "
            f"XX={p['repetition']['overall_L_ge2']['adj_double_pct']:.1f}%"
        )

    # -----------------------------------------------------------------------
    # ANALYSIS 2: Exact Indus-Length-Matched Benchmark Suite
    # -----------------------------------------------------------------------
    print("\n[2/3] Running Exact Indus-Length-Matched Benchmark Suite (Real Languages vs 4 Simulators)...")
    target_lengths = [len(r["clean_signs_rl"]) for r in seals_ust]

    # Load Meroitic
    with open(MERO_PATH, "r", encoding="utf-8") as f:
        mero_recs = json.load(f)["inscriptions"]
    mero_word_streams = [r["tokens"] for r in mero_recs if len(r.get("tokens", [])) >= 2]
    mero_char_streams = [list("".join(r["tokens"])) for r in mero_recs if len("".join(r.get("tokens", []))) >= 2]

    # Load Iberian & Celtiberian
    with open(PALAEO_PATH, "r", encoding="utf-8") as f:
        palaeo_all = json.load(f)["hesperia_all"]
    iber_recs = [r for r in palaeo_all if r.get("group", "").startswith("IBERIAN") and not r.get("is_long_duplicate")]
    celt_recs = [r for r in palaeo_all if r.get("group") == "CELTIBERIAN" and not r.get("is_long_duplicate")]

    iber_word_streams = [r["tokens_all"] for r in iber_recs if len(r.get("tokens_all", [])) >= 2]
    iber_char_streams = [list(re.sub(r"[^a-z]", "", "".join(r["tokens_all"]).lower())) for r in iber_recs]
    iber_char_streams = [s for s in iber_char_streams if len(s) >= 2]
    iber_semisyl_streams = []
    for r in iber_recs:
        seq = []
        for w in r.get("tokens_all", []):
            seq.extend(segment_iberian_semisyllabic(w))
        if len(seq) >= 2:
            iber_semisyl_streams.append(seq)

    celt_word_streams = [r["tokens_all"] for r in celt_recs if len(r.get("tokens_all", [])) >= 2]
    celt_char_streams = [list(re.sub(r"[^a-z]", "", "".join(r["tokens_all"]).lower())) for r in celt_recs]
    celt_char_streams = [s for s in celt_char_streams if len(s) >= 2]

    # Load Sanskrit mw.json (both SLP1 phonemes AND Devanagari aksharas/syllables!)
    with open(MW_PATH, "r", encoding="utf-8") as f:
        mw = json.load(f)
    skt_slp1_words = [list(re.sub(r"[^a-zA-Z]", "", k)) for k in mw.keys() if len(re.sub(r"[^a-zA-Z]", "", k)) >= 1]
    # Extract unique Devanagari words from mw.json entries for akshara-level Sanskrit control
    dev_words_seen = set()
    skt_akshara_words = []
    for k, vals in mw.items():
        for v in vals:
            for m in re.findall(r"[\u0900-\u097F]+", v):
                if m not in dev_words_seen:
                    aks = segment_devanagari_aksharas(m)
                    if len(aks) >= 1:
                        dev_words_seen.add(m)
                        skt_akshara_words.append(aks)

    real_controls = {
        "Meroitic_Words_Matched": sample_nonoverlapping_windows(mero_word_streams, target_lengths, seed=SEED),
        "Meroitic_Chars_Matched": sample_nonoverlapping_windows(mero_char_streams, target_lengths, seed=SEED + 10),
        "Iberian_Words_Matched": sample_nonoverlapping_windows(iber_word_streams, target_lengths, seed=SEED + 20),
        "Iberian_SemiSyl_Matched": sample_nonoverlapping_windows(iber_semisyl_streams, target_lengths, seed=SEED + 25),
        "Iberian_Chars_Matched": sample_nonoverlapping_windows(iber_char_streams, target_lengths, seed=SEED + 30),
        "Celtiberian_Words_Matched": sample_nonoverlapping_windows(celt_word_streams, target_lengths, seed=SEED + 40),
        "Celtiberian_Chars_Matched": sample_nonoverlapping_windows(celt_char_streams, target_lengths, seed=SEED + 50),
        "Sanskrit_SLP1_Chars_Matched": sample_concatenated_word_chunks(skt_slp1_words, target_lengths, seed=SEED + 60),
        "Sanskrit_Devanagari_Aksharas_Matched": sample_concatenated_word_chunks(skt_akshara_words, target_lengths, seed=SEED + 70),
    }

    sim_controls = build_simulators([r["clean_signs_rl"] for r in seals_ust], seed=SEED + 100)

    analysis2 = {
        "target_length_distribution_source": "Indus_SEAL_S_Unique_SiteType (n=1,210)",
        "real_languages": {},
        "non_linguistic_simulators": {},
        "linear_a_b_bundle_reference": {},
    }

    # Include Linear A & B reference directly from local bundle JSON
    if os.path.exists(LINEAR_A_MORPH_PATH):
        with open(LINEAR_A_MORPH_PATH, "r", encoding="utf-8") as f:
            la_m = json.load(f)
        analysis2["linear_a_b_bundle_reference"] = la_m.get("reduplication_and_por", {})

    print("  --- Real Ancient Epigraphic Languages (Length-Matched) ---")
    for name, seqs in real_controls.items():
        prof = full_profile(seqs, name, n_por_perm=1000, n_asym_perm=1000, seed=SEED)
        analysis2["real_languages"][name] = prof
        e, po, rp = prof["entropy"], prof["por"], prof["repetition"]
        por_s = f"{po['por_mean']:.4f}(z={po['por_mean_z']:+.1f})" if po["por_mean"] is not None else "N/A"
        print(
            f"  {name:<38} n={e['n_inscriptions']:>4} V={e['vocab_size']:>4} "
            f"H1={e['H1_mle']:.2f} H2/H1(MLE)={e['H2_over_H1_mle']:.3f} OOS={e['H2_over_H1_oos']:.3f} "
            f"dH={e['dir_asym_mle_fwd_minus_bwd']:+.3f} POR={por_s:<16} "
            f"Rep={rp['overall_L_ge2']['any_repeat_pct']:.1f}%(iid={rp['iid_unigram_null']['any_repeat_pct_mean']:.1f}%,z={rp['iid_unigram_null']['any_repeat_z_vs_iid']:+.1f}) "
            f"XX={rp['overall_L_ge2']['adj_double_pct']:.1f}%"
        )

    print("  --- 4 Non-Linguistic Simulators (Length & Vocab Matched) ---")
    for name, seqs in sim_controls.items():
        prof = full_profile(seqs, name, n_por_perm=1000, n_asym_perm=1000, seed=SEED)
        analysis2["non_linguistic_simulators"][name] = prof
        e, po, rp = prof["entropy"], prof["por"], prof["repetition"]
        por_s = f"{po['por_mean']:.4f}(z={po['por_mean_z']:+.1f})" if po["por_mean"] is not None else "N/A"
        print(
            f"  {name:<38} n={e['n_inscriptions']:>4} V={e['vocab_size']:>4} "
            f"H1={e['H1_mle']:.2f} H2/H1(MLE)={e['H2_over_H1_mle']:.3f} OOS={e['H2_over_H1_oos']:.3f} "
            f"dH={e['dir_asym_mle_fwd_minus_bwd']:+.3f} POR={por_s:<16} "
            f"Rep={rp['overall_L_ge2']['any_repeat_pct']:.1f}%(iid={rp['iid_unigram_null']['any_repeat_pct_mean']:.1f}%,z={rp['iid_unigram_null']['any_repeat_z_vs_iid']:+.1f}) "
            f"XX={rp['overall_L_ge2']['adj_double_pct']:.1f}%"
        )

    # -----------------------------------------------------------------------
    # ANALYSIS 3: Text <-> Animal Iconography & Artifact Type MI
    # -----------------------------------------------------------------------
    print("\n[3/3] Running Text <-> Animal Iconography & Artifact Type Mutual Information (5,000 perms)...")

    # Clean animal grouping audit on SEAL:S unique_site_type (n=1,210)
    raw_sym_counts = dict(Counter(r.get("symbol_raw") for r in seals_ust))
    clean_anim_counts = dict(Counter(clean_animal_class(r.get("symbol_raw")) for r in seals_ust))
    print("  SEAL:S ust2 clean animal classes:", clean_anim_counts)

    MAJOR_8_ANIMALS = {
        "UNICORN", "SHORT_HORNED_BULL", "ZEBU", "ELEPHANT",
        "RHINO", "TIGER", "WATER_BUFFALO", "COMPOSITE"
    }

    seals_ust_major8 = [r for r in seals_ust if clean_animal_class(r.get("symbol_raw")) in MAJOR_8_ANIMALS]
    seals_ug_major8 = [r for r in seals_ug if clean_animal_class(r.get("symbol_raw")) in MAJOR_8_ANIMALS]
    seals_raw_major8 = [r for r in seals_raw if clean_animal_class(r.get("symbol_raw")) in MAJOR_8_ANIMALS]

    animal_mi = {
        "SEAL_S_ust2_all10_token": compute_mi_permutation(
            seals_ust, lambda r: clean_animal_class(r.get("symbol_raw")), mode="token", n_perm=5000, seed=SEED
        ),
        "SEAL_S_ust2_all10_presence": compute_mi_permutation(
            seals_ust, lambda r: clean_animal_class(r.get("symbol_raw")), mode="presence", n_perm=5000, seed=SEED + 1
        ),
        "SEAL_S_ust2_major8_token": compute_mi_permutation(
            seals_ust_major8, lambda r: clean_animal_class(r.get("symbol_raw")), mode="token", n_perm=5000, seed=SEED + 2
        ),
        "SEAL_S_ust2_major8_presence": compute_mi_permutation(
            seals_ust_major8, lambda r: clean_animal_class(r.get("symbol_raw")), mode="presence", n_perm=5000, seed=SEED + 3
        ),
        "SEAL_S_ug2_major8_token": compute_mi_permutation(
            seals_ug_major8, lambda r: clean_animal_class(r.get("symbol_raw")), mode="token", n_perm=5000, seed=SEED + 4
        ),
        "SEAL_S_raw_major8_token": compute_mi_permutation(
            seals_raw_major8, lambda r: clean_animal_class(r.get("symbol_raw")), mode="token", n_perm=5000, seed=SEED + 5
        ),
        "SEAL_S_ust2_unicorn_vs_other_animals": compute_mi_permutation(
            seals_ust_major8,
            lambda r: "UNICORN" if clean_animal_class(r.get("symbol_raw")) == "UNICORN" else "NON_UNICORN_ANIMAL",
            mode="token",
            n_perm=5000,
            seed=SEED + 6,
        ),
        "SEAL_S_ust2_initial_sign_vs_major8": compute_mi_permutation(
            [{"clean_signs_rl": [r["clean_signs_rl"][0]], "symbol_raw": r["symbol_raw"]} for r in seals_ust_major8],
            lambda r: clean_animal_class(r.get("symbol_raw")),
            mode="token",
            n_perm=5000,
            seed=SEED + 7,
        ),
        "SEAL_S_ust2_final_sign_vs_major8": compute_mi_permutation(
            [{"clean_signs_rl": [r["clean_signs_rl"][-1]], "symbol_raw": r["symbol_raw"]} for r in seals_ust_major8],
            lambda r: clean_animal_class(r.get("symbol_raw")),
            mode="token",
            n_perm=5000,
            seed=SEED + 8,
        ),
    }

    for k, v in animal_mi.items():
        print(
            f"  [Animal MI] {k:<38} n={v['n_inscriptions']:>4} MI={v['MI_obs_bits']:.5f} "
            f"(null={v['MI_null_mean_bits']:.5f}, excess={v['MI_excess_bits']:+.5f}, "
            f"z={v['MI_z']:+.2f}, p={v['MI_p_perm']:.5f}) "
            f"U_exc={100*v['U_class_given_sign_excess']:+.2f}% V={v['cramers_V']:.4f}(z={v['cramers_V_z']:+.2f})"
        )

    # Per-sign Fisher exact tests with BH-FDR across animals (SEAL:S ust2)
    animal_fisher = {}
    # 1) Unicorn vs all other major animals
    animal_fisher["UNICORN_vs_OTHER_ANIMALS"] = fisher_screen_binary(
        seals_ust_major8, lambda r: clean_animal_class(r.get("symbol_raw")) == "UNICORN", min_doc_freq=5
    )
    # 2) Each major animal vs rest (within all SEAL:S ust2)
    for anim in sorted(MAJOR_8_ANIMALS) + ["NONE"]:
        animal_fisher[f"{anim}_vs_REST"] = fisher_screen_binary(
            seals_ust, lambda r, a=anim: clean_animal_class(r.get("symbol_raw")) == a, min_doc_freq=5
        )
    for k, v in animal_fisher.items():
        top_str = ", ".join(
            f"{x['sign']}({x['direction'][:3]} {x['rate_pos_pct']}% vs {x['rate_neg_pct']}%, q={x['q_fdr']:.4f})"
            for x in v["sig_fdr_05"][:4]
        ) or "NONE (q<0.05)"
        print(f"  [Animal Fisher] {k:<26} sig(q<0.05)={v['n_sig_fdr_05']:>2} | {top_str}")

    # Artifact Type <-> Text MI across the 6 major artifact types
    MAJOR_6_TYPES = {"SEAL:S", "SEAL:R", "TAB:B", "TAB:I", "TAB:C", "POT:T:g"}
    art_raw = [r for r in sc2 if r.get("type") in MAJOR_6_TYPES]
    art_ust = [r for r in ust2 if r.get("type") in MAJOR_6_TYPES]
    art_ug = [r for r in ug2 if r.get("type") in MAJOR_6_TYPES]

    artifact_mi = {
        "Artifact6_Raw_All_token": compute_mi_permutation(
            art_raw, lambda r: r["type"], mode="token", n_perm=5000, seed=SEED + 20
        ),
        "Artifact6_Unique_SiteType_token": compute_mi_permutation(
            art_ust, lambda r: r["type"], mode="token", n_perm=5000, seed=SEED + 21
        ),
        "Artifact6_Unique_SiteType_presence": compute_mi_permutation(
            art_ust, lambda r: r["type"], mode="presence", n_perm=5000, seed=SEED + 22
        ),
        "Artifact6_Unique_Global_token": compute_mi_permutation(
            art_ug, lambda r: r["type"], mode="token", n_perm=5000, seed=SEED + 23
        ),
    }

    for k, v in artifact_mi.items():
        print(
            f"  [Artifact MI] {k:<36} n={v['n_inscriptions']:>4} MI={v['MI_obs_bits']:.5f} "
            f"(null={v['MI_null_mean_bits']:.5f}, excess={v['MI_excess_bits']:+.5f}, "
            f"z={v['MI_z']:+.2f}, p={v['MI_p_perm']:.5f}) "
            f"U_exc={100*v['U_class_given_sign_excess']:+.2f}% V={v['cramers_V']:.4f}(z={v['cramers_V_z']:+.2f})"
        )

    # Per-sign Fisher exact tests for Artifact Types (on unique_site_type deduplicated!)
    artifact_fisher = {}
    seals_vs_tabs_ust = [r for r in ust2 if r.get("type") in ("SEAL:S", "SEAL:R", "TAB:B", "TAB:I", "TAB:C")]
    artifact_fisher["SEALS_vs_TABLETS_ust2"] = fisher_screen_binary(
        seals_vs_tabs_ust, lambda r: r.get("type") in ("SEAL:S", "SEAL:R"), min_doc_freq=5, top_n=25
    )
    seals_vs_tabs_raw = [r for r in sc2 if r.get("type") in ("SEAL:S", "SEAL:R", "TAB:B", "TAB:I", "TAB:C")]
    artifact_fisher["SEALS_vs_TABLETS_raw"] = fisher_screen_binary(
        seals_vs_tabs_raw, lambda r: r.get("type") in ("SEAL:S", "SEAL:R"), min_doc_freq=5, top_n=25
    )
    for tname in ("SEAL:S", "SEAL:R", "TAB:B", "TAB:I", "TAB:C", "POT:T:g"):
        artifact_fisher[f"{tname}_vs_REST_ust2"] = fisher_screen_binary(
            art_ust, lambda r, tn=tname: r.get("type") == tn, min_doc_freq=5, top_n=15
        )

    # Explicit spot-check of key genre signs (032, 033, 034, 700, 740, 002, 220, 390, 520, 820)
    key_signs = ["032", "033", "034", "700", "740", "002", "220", "390", "520", "820", "400", "176"]
    genre_sign_table = {}
    for s in key_signs:
        row = {}
        for tname in ("SEAL:S", "SEAL:R", "TAB:B", "TAB:I", "TAB:C", "POT:T:g"):
            sub_ust = [r for r in art_ust if r["type"] == tname]
            sub_raw = [r for r in art_raw if r["type"] == tname]
            c_ust = sum(1 for r in sub_ust if s in r["clean_signs_rl"])
            c_raw = sum(1 for r in sub_raw if s in r["clean_signs_rl"])
            row[tname] = {
                "ust_docs": c_ust,
                "ust_pct": round(100.0 * c_ust / len(sub_ust), 2) if sub_ust else 0.0,
                "raw_docs": c_raw,
                "raw_pct": round(100.0 * c_raw / len(sub_raw), 2) if sub_raw else 0.0,
            }
        genre_sign_table[s] = row

    print("\n  [Seals vs Tablets Fisher ust2] sig(q<0.05) =", artifact_fisher["SEALS_vs_TABLETS_ust2"]["n_sig_fdr_05"])
    for x in artifact_fisher["SEALS_vs_TABLETS_ust2"]["sig_fdr_05"][:12]:
        print(f"    sign {x['sign']}: {x['direction']:<8} Seals={x['rate_pos_pct']:>5.1f}% vs Tabs={x['rate_neg_pct']:>5.1f}% (OR={x['odds_ratio']}, q={x['q_fdr']:.6f})")

    # -----------------------------------------------------------------------
    # Save Full Structured Results
    # -----------------------------------------------------------------------
    out = {
        "meta": {
            "specialist": "Specialist 1: Speech vs. Non-Linguistic Symbols (Rao 2009 vs. Farmer-Sproat-Witzel 2014 + Iconography Coupling)",
            "seed": SEED,
            "reading_order": "clean_signs_rl (canonical reading order, terminal Jar '740' at end: 928 final vs 6 initial in strict_complete len>=2)",
            "indus_split_counts": {k: len(v) for k, v in indus_splits.items()},
            "runtime_seconds": round(time.time() - t0, 2),
        },
        "analysis1_indus_6axis_battery": analysis1,
        "analysis2_length_matched_benchmark": analysis2,
        "analysis3_iconography_and_artifact_mi": {
            "symbol_raw_counts_SEAL_S_ust2": raw_sym_counts,
            "clean_animal_class_counts_SEAL_S_ust2": clean_anim_counts,
            "animal_mi": animal_mi,
            "animal_fisher_bh_fdr": animal_fisher,
            "artifact_mi": artifact_mi,
            "artifact_fisher_bh_fdr": artifact_fisher,
            "genre_sign_prevalence_table": genre_sign_table,
        },
    }

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(f"\nSaved structured results to {OUT_JSON} ({os.path.getsize(OUT_JSON):,} bytes) in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
