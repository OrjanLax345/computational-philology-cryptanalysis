#!/usr/bin/env python3
"""
Specialist 2: Internal Grammar, Suffix/Prefix Typology, Regional Dialects &
Re-Audit of the 42 West Asian "Foreign Seals" (Rao et al. PNAS 2009).

Strictly reads from indus_corpus_clean.json and writes structured results to:
  data/specialist2_grammar_geography_westasia.json

Uses canonical reading order `clean_signs_rl` (start -> terminal Jar '740').
Always separates mold-deduplicated (`unique_global`, `unique_site_type`) and
`SEAL:S`-only controls from raw counts.
"""

import json
import math
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy import optimize, stats

# ---------------------------------------------------------------------------
# Paths & Constants
# ---------------------------------------------------------------------------
BASE_DIR = Path(
    r"09_indus_valley_script"
    r"\8baf158a-d354-4d99-bb10-fea78354f859\scratch\indus_valley"
)
INPUT_PATH = BASE_DIR / "data" / "indus_corpus_clean.json"
OUTPUT_PATH = BASE_DIR / "data" / "specialist2_grammar_geography_westasia.json"

SEED = 20260418
BOS = "<BOS>"
EOS = "<EOS>"
JAR = "740"


# ---------------------------------------------------------------------------
# Utility Functions
# ---------------------------------------------------------------------------
def shannon_entropy_bits(counts_dict):
    """Exact plug-in Shannon entropy (bits) and Miller-Madow bias-corrected entropy."""
    vals = np.array([v for v in counts_dict.values() if v > 0], dtype=np.float64)
    n = vals.sum()
    if n == 0:
        return 0.0, 0.0
    p = vals / n
    h = float(-np.sum(p * np.log2(p)))
    k = len(vals)
    # Miller-Madow correction in bits: (k - 1) / (2 * n * ln(2))
    h_mm = h + (k - 1) / (2.0 * n * math.log(2.0))
    return h, float(h_mm)


def shannon_entropy_from_ids(arr):
    """Fast Shannon entropy in bits from integer array."""
    if len(arr) == 0:
        return 0.0
    _, counts = np.unique(arr, return_counts=True)
    p = counts / counts.sum()
    return float(-np.sum(p * np.log2(p)))


def bh_fdr(pvals):
    """Benjamini-Hochberg FDR adjustment returning q-values in original order."""
    m = len(pvals)
    if m == 0:
        return []
    order = np.argsort(pvals)
    sorted_p = np.asarray(pvals, dtype=np.float64)[order]
    ranks = np.arange(1, m + 1, dtype=np.float64)
    q_sorted = sorted_p * m / ranks
    # enforce monotonicity from right to left
    q_sorted = np.minimum.accumulate(q_sorted[::-1])[::-1]
    q_sorted = np.clip(q_sorted, 0.0, 1.0)
    q = np.empty(m, dtype=np.float64)
    q[order] = q_sorted
    return q.tolist()


def jsd_from_count_vectors(c1, c2):
    """Jensen-Shannon Divergence in bits between two non-negative count vectors."""
    s1 = c1.sum()
    s2 = c2.sum()
    if s1 == 0 or s2 == 0:
        return 0.0
    p = c1 / s1
    q = c2 / s2
    m = 0.5 * (p + q)
    mask_p = p > 0
    mask_q = q > 0
    kl_pm = np.sum(p[mask_p] * np.log2(p[mask_p] / m[mask_p]))
    kl_qm = np.sum(q[mask_q] * np.log2(q[mask_q] / m[mask_q]))
    return float(0.5 * (kl_pm + kl_qm))


def jsd_multi(count_matrix):
    """Multi-distribution JSD (equal weights) in bits. Rows = groups, cols = features."""
    row_sums = count_matrix.sum(axis=1, keepdims=True)
    valid = (row_sums[:, 0] > 0)
    P = count_matrix[valid] / row_sums[valid]
    k = P.shape[0]
    if k < 2:
        return 0.0
    M = P.mean(axis=0)
    # H(M) - mean(H(P_i))
    m_pos = M > 0
    h_m = -np.sum(M[m_pos] * np.log2(M[m_pos]))
    h_rows = 0.0
    for i in range(k):
        pi = P[i]
        pos = pi > 0
        h_rows += -np.sum(pi[pos] * np.log2(pi[pos]))
    return float(h_m - h_rows / k)


def permutation_jsd_test(seqs_by_group, feature_mode="unigram", n_perm=5000, rng=None):
    """
    Exact inscription-level permutation JSD test across 2 or more groups.
    feature_mode: 'unigram' or 'bigram' (internal bigrams).
    Returns pairwise and overall JSD with null mean, null sd, z-score, and exact p-value.
    """
    if rng is None:
        rng = np.random.default_rng(SEED)

    group_names = list(seqs_by_group.keys())
    all_seqs = []
    group_sizes = []
    for g in group_names:
        g_seqs = seqs_by_group[g]
        group_sizes.append(len(g_seqs))
        all_seqs.extend(g_seqs)

    n_total = len(all_seqs)
    # Build vocabulary of features
    feat_to_idx = {}
    doc_feats = []  # list of (indices_array, counts_array) per inscription
    for seq in all_seqs:
        if feature_mode == "unigram":
            feats = seq
        elif feature_mode == "bigram":
            feats = [(seq[i], seq[i + 1]) for i in range(len(seq) - 1)]
        else:
            raise ValueError(feature_mode)
        c = Counter(feats)
        idxs = []
        cnts = []
        for f, v in c.items():
            if f not in feat_to_idx:
                feat_to_idx[f] = len(feat_to_idx)
            idxs.append(feat_to_idx[f])
            cnts.append(v)
        doc_feats.append((np.array(idxs, dtype=np.int32), np.array(cnts, dtype=np.float64)))

    n_vocab = len(feat_to_idx)
    if n_vocab == 0 or n_total == 0:
        return {"error": "empty"}

    # Dense doc-term matrix (fast for n_docs ~ 2000, vocab ~ 400-5000)
    # For bigrams vocab can be ~4000; matrix 2200 x 4000 float32 = 35 MB, super fast with matrix ops!
    from scipy import sparse

    rows = []
    cols = []
    vals = []
    for d, (idxs, cnts) in enumerate(doc_feats):
        rows.extend([d] * len(idxs))
        cols.extend(idxs.tolist())
        vals.extend(cnts.tolist())
    X = sparse.csr_matrix((vals, (rows, cols)), shape=(n_total, n_vocab), dtype=np.float64)

    # Group boundaries
    offsets = np.cumsum([0] + group_sizes)
    n_groups = len(group_names)

    def compute_group_counts(perm_idx):
        # Build indicator matrix G (n_groups x n_total)
        counts = np.zeros((n_groups, n_vocab), dtype=np.float64)
        for gi in range(n_groups):
            sl = perm_idx[offsets[gi] : offsets[gi + 1]]
            counts[gi] = np.asarray(X[sl].sum(axis=0)).ravel()
        return counts

    # Observed
    obs_idx = np.arange(n_total)
    obs_counts = compute_group_counts(obs_idx)
    obs_overall = jsd_multi(obs_counts)
    pairs = [(i, j) for i in range(n_groups) for j in range(i + 1, n_groups)]
    obs_pair = {
        f"{group_names[i]}__vs__{group_names[j]}": jsd_from_count_vectors(obs_counts[i], obs_counts[j])
        for i, j in pairs
    }

    # Permutations (batched via sparse group-indicator multiplication? Actually X[sl].sum(0) is fast;
    # even faster: sparse indicator matrix M_g @ X!)
    null_overall = np.empty(n_perm, dtype=np.float64)
    null_pairs = {k: np.empty(n_perm, dtype=np.float64) for k in obs_pair}

    # Pre-build dense X if n_total * n_vocab <= 15_000_000 (~120 MB) for blazing speed with np.add.at / bincount
    # Actually sparse indicator matrix G (n_groups x n_total) @ X is O(nnz(X)) per perm!
    # Let's check nnz(X): ~8000 tokens -> G @ X takes ~0.1 ms per perm -> 5000 perms = 0.5 seconds!
    group_labels_base = np.concatenate(
        [np.full(sz, gi, dtype=np.int32) for gi, sz in enumerate(group_sizes)]
    )
    ones_n = np.ones(n_total, dtype=np.float64)
    col_n = np.arange(n_total, dtype=np.int32)

    for b in range(n_perm):
        perm_labels = rng.permutation(group_labels_base)
        G = sparse.csr_matrix((ones_n, (perm_labels, col_n)), shape=(n_groups, n_total))
        C = (G @ X).toarray()
        null_overall[b] = jsd_multi(C)
        for i, j in pairs:
            key = f"{group_names[i]}__vs__{group_names[j]}"
            null_pairs[key][b] = jsd_from_count_vectors(C[i], C[j])

    def summarize(obs, null_arr):
        nm = float(null_arr.mean())
        ns = float(null_arr.std(ddof=1))
        z = float((obs - nm) / ns) if ns > 0 else 0.0
        p = float((1 + np.sum(null_arr >= obs)) / (n_perm + 1))
        return {
            "observed_jsd_bits": round(obs, 6),
            "null_mean_jsd_bits": round(nm, 6),
            "null_sd_jsd_bits": round(ns, 6),
            "excess_jsd_bits": round(obs - nm, 6),
            "z_score": round(z, 3),
            "p_value": round(p, 6),
            "n_perm": n_perm,
        }

    return {
        "feature_mode": feature_mode,
        "n_vocab": n_vocab,
        "group_sizes": dict(zip(group_names, group_sizes)),
        "overall_jsd": summarize(obs_overall, null_overall),
        "pairwise_jsd": {k: summarize(obs_pair[k], null_pairs[k]) for k in obs_pair},
    }


# ---------------------------------------------------------------------------
# ANALYSIS 1: Unsupervised Morphology, Slot Grammar & Suffix/Prefix Typology
# ---------------------------------------------------------------------------
def run_analysis_1_subset(recs, label, rng):
    """Run full Analysis 1 battery on a given inscription subset."""
    seqs = [r["clean_signs_rl"] for r in recs]
    n_total = len(seqs)

    # --- 1A. Suffixing vs Prefixing Asymmetry (full subset) ---
    init_counts = Counter(s[0] for s in seqs)
    fin_counts = Counter(s[-1] for s in seqs)
    med_counts = Counter(x for s in seqs if len(s) >= 3 for x in s[1:-1])
    all_counts = Counter(x for s in seqs for x in s)

    h_init, h_init_mm = shannon_entropy_bits(init_counts)
    h_fin, h_fin_mm = shannon_entropy_bits(fin_counts)
    delta_h = h_init - h_fin
    delta_h_mm = h_init_mm - h_fin_mm

    # Map signs to integer IDs for fast bootstrap & reversal permutation
    vocab = sorted(all_counts.keys())
    s2i = {s: i for i, s in enumerate(vocab)}
    init_ids = np.array([s2i[s[0]] for s in seqs], dtype=np.int32)
    fin_ids = np.array([s2i[s[-1]] for s in seqs], dtype=np.int32)

    n_boot = 2000
    boot_h_init = np.empty(n_boot, dtype=np.float64)
    boot_h_fin = np.empty(n_boot, dtype=np.float64)
    boot_delta = np.empty(n_boot, dtype=np.float64)
    for b in range(n_boot):
        idx = rng.integers(0, n_total, size=n_total)
        hi = shannon_entropy_from_ids(init_ids[idx])
        hf = shannon_entropy_from_ids(fin_ids[idx])
        boot_h_init[b] = hi
        boot_h_fin[b] = hf
        boot_delta[b] = hi - hf

    # Directional-symmetry permutation test: randomly reverse each inscription with p=0.5
    n_perm_edge = 2000
    perm_delta = np.empty(n_perm_edge, dtype=np.float64)
    for b in range(n_perm_edge):
        flip = rng.random(n_total) < 0.5
        p_init = np.where(flip, fin_ids, init_ids)
        p_fin = np.where(flip, init_ids, fin_ids)
        perm_delta[b] = shannon_entropy_from_ids(p_init) - shannon_entropy_from_ids(p_fin)
    edge_perm_p_two_sided = float((1 + np.sum(np.abs(perm_delta) >= abs(delta_h))) / (n_perm_edge + 1))
    edge_perm_p_one_sided = float((1 + np.sum(perm_delta >= delta_h)) / (n_perm_edge + 1))
    edge_perm_z = float((delta_h - perm_delta.mean()) / perm_delta.std(ddof=1))

    # Sensitivity check: exclude inscriptions ending in Jar '740', and exclude any inscription containing '740'
    seqs_no_fin740 = [s for s in seqs if s[-1] != JAR]
    h_init_no_f740, _ = shannon_entropy_bits(Counter(s[0] for s in seqs_no_fin740))
    h_fin_no_f740, _ = shannon_entropy_bits(Counter(s[-1] for s in seqs_no_fin740))

    seqs_strip740 = [[x for x in s if x != JAR] for s in seqs]
    seqs_strip740 = [s for s in seqs_strip740 if len(s) >= 2]
    h_init_strip740, _ = shannon_entropy_bits(Counter(s[0] for s in seqs_strip740))
    h_fin_strip740, _ = shannon_entropy_bits(Counter(s[-1] for s in seqs_strip740))
    # Permutation p-value for stripped-740 asymmetry
    s_init_ids = np.array([s2i[s[0]] for s in seqs_strip740], dtype=np.int32)
    s_fin_ids = np.array([s2i[s[-1]] for s in seqs_strip740], dtype=np.int32)
    strip_delta = h_init_strip740 - h_fin_strip740
    strip_perm = np.empty(n_perm_edge, dtype=np.float64)
    n_st = len(seqs_strip740)
    for b in range(n_perm_edge):
        flip = rng.random(n_st) < 0.5
        strip_perm[b] = (
            shannon_entropy_from_ids(np.where(flip, s_fin_ids, s_init_ids))
            - shannon_entropy_from_ids(np.where(flip, s_init_ids, s_fin_ids))
        )
    strip_perm_p = float((1 + np.sum(strip_perm >= strip_delta)) / (n_perm_edge + 1))

    # Top-K concentration at final vs initial edges
    def topk_summary(edge_counter, total_n):
        mc = edge_counter.most_common(15)
        out = {
            "unique_types_at_edge": len(edge_counter),
            "top1_share": round(sum(v for _, v in mc[:1]) / total_n, 4),
            "top5_share": round(sum(v for _, v in mc[:5]) / total_n, 4),
            "top10_share": round(sum(v for _, v in mc[:10]) / total_n, 4),
            "top15_signs": [
                {
                    "sign": sg,
                    "edge_count": cnt,
                    "edge_share": round(cnt / total_n, 4),
                    "total_count": all_counts[sg],
                    "edge_lock_rate": round(cnt / all_counts[sg], 4),
                }
                for sg, cnt in mc
            ],
        }
        return out

    init_conc = topk_summary(init_counts, n_total)
    fin_conc = topk_summary(fin_counts, n_total)

    jar_stats = {
        "total_occurrences": all_counts[JAR],
        "final_occurrences": fin_counts[JAR],
        "initial_occurrences": init_counts[JAR],
        "medial_occurrences": med_counts[JAR],
        "final_lock_rate": round(fin_counts[JAR] / all_counts[JAR], 4) if all_counts[JAR] else 0.0,
        "share_of_all_final_positions": round(fin_counts[JAR] / n_total, 4),
        "share_of_all_inscriptions_containing_740": round(
            sum(1 for s in seqs if JAR in s) / n_total, 4
        ),
    }

    # --- Productive stem-sharing suffix vs prefix count on FULL subset (for typology summary) ---
    def compute_stem_sharing(seq_list):
        # For every inscription s (len >= 2):
        #   suffix candidate = s[-1], left-stem = tuple(s[:-1])
        #   prefix candidate = s[0], right-stem = tuple(s[1:])
        # Also allow 1-sign stems (len==2) and multi-sign stems (len>=3).
        # A stem w is "shared/independent" if w occurs standalone as a full inscription OR
        # occurs with >= 2 distinct affixes at that edge!
        full_set = set(tuple(s) for s in seq_list)

        left_stem_to_suffixes = defaultdict(set)
        right_stem_to_prefixes = defaultdict(set)
        suffix_to_all_stems = defaultdict(set)
        prefix_to_all_stems = defaultdict(set)

        for s in seq_list:
            t = tuple(s)
            ls, suf = t[:-1], t[-1]
            pre, rs = t[0], t[1:]
            left_stem_to_suffixes[ls].add(suf)
            right_stem_to_prefixes[rs].add(pre)
            suffix_to_all_stems[suf].add(ls)
            prefix_to_all_stems[pre].add(rs)

        shared_left_stems = {
            w for w, sufs in left_stem_to_suffixes.items() if len(sufs) >= 2 or w in full_set
        }
        shared_right_stems = {
            w for w, pres in right_stem_to_prefixes.items() if len(pres) >= 2 or w in full_set
        }

        suf_shared_stems = {
            suf: stems & shared_left_stems for suf, stems in suffix_to_all_stems.items()
        }
        pre_shared_stems = {
            pre: stems & shared_right_stems for pre, stems in prefix_to_all_stems.items()
        }

        # Also strictly multi-sign stems (len(w) >= 2, i.e., inscriptions len >= 3)
        shared_left_multi = {w for w in shared_left_stems if len(w) >= 2}
        shared_right_multi = {w for w in shared_right_stems if len(w) >= 2}

        suf_shared_multi = {
            suf: stems & shared_left_multi for suf, stems in suffix_to_all_stems.items()
        }
        pre_shared_multi = {
            pre: stems & shared_right_multi for pre, stems in prefix_to_all_stems.items()
        }

        return {
            "shared_left_stems": shared_left_stems,
            "shared_right_stems": shared_right_stems,
            "shared_left_multi": shared_left_multi,
            "shared_right_multi": shared_right_multi,
            "suf_shared_stems": suf_shared_stems,
            "pre_shared_stems": pre_shared_stems,
            "suf_shared_multi": suf_shared_multi,
            "pre_shared_multi": pre_shared_multi,
            "suffix_to_all_stems": suffix_to_all_stems,
            "prefix_to_all_stems": prefix_to_all_stems,
        }

    ss_full = compute_stem_sharing(seqs)
    productivity_summary = {
        "total_shared_left_stems": len(ss_full["shared_left_stems"]),
        "total_shared_right_stems": len(ss_full["shared_right_stems"]),
        "total_shared_left_multi_stems_ge2": len(ss_full["shared_left_multi"]),
        "total_shared_right_multi_stems_ge2": len(ss_full["shared_right_multi"]),
        "total_paradigmatic_suffix_stem_pairs": sum(
            len(v) for v in ss_full["suf_shared_stems"].values()
        ),
        "total_paradigmatic_prefix_stem_pairs": sum(
            len(v) for v in ss_full["pre_shared_stems"].values()
        ),
        "productive_suffix_counts_by_min_shared_stems": {
            f"ge_{k}": sum(1 for v in ss_full["suf_shared_stems"].values() if len(v) >= k)
            for k in [2, 3, 5, 10]
        },
        "productive_prefix_counts_by_min_shared_stems": {
            f"ge_{k}": sum(1 for v in ss_full["pre_shared_stems"].values() if len(v) >= k)
            for k in [2, 3, 5, 10]
        },
        "productive_suffix_counts_multi_stems": {
            f"ge_{k}": sum(1 for v in ss_full["suf_shared_multi"].values() if len(v) >= k)
            for k in [2, 3, 5]
        },
        "productive_prefix_counts_multi_stems": {
            f"ge_{k}": sum(1 for v in ss_full["pre_shared_multi"].values() if len(v) >= k)
            for k in [2, 3, 5]
        },
        "top15_productive_suffixes": [
            {
                "sign": sg,
                "n_shared_stems": len(stems),
                "n_shared_multi_stems": len(ss_full["suf_shared_multi"].get(sg, set())),
                "n_all_stems": len(ss_full["suffix_to_all_stems"][sg]),
                "final_lock_rate": round(fin_counts[sg] / all_counts[sg], 4),
            }
            for sg, stems in sorted(
                ss_full["suf_shared_stems"].items(), key=lambda kv: (-len(kv[1]), kv[0])
            )[:15]
        ],
        "top15_productive_prefixes": [
            {
                "sign": sg,
                "n_shared_stems": len(stems),
                "n_shared_multi_stems": len(ss_full["pre_shared_multi"].get(sg, set())),
                "n_all_stems": len(ss_full["prefix_to_all_stems"][sg]),
                "initial_lock_rate": round(init_counts[sg] / all_counts[sg], 4),
            }
            for sg, stems in sorted(
                ss_full["pre_shared_stems"].items(), key=lambda kv: (-len(kv[1]), kv[0])
            )[:15]
        ],
    }

    # --- 1B. 80/20 Train/Test Blind Induction & 1,000-Trial Order-Shuffled Null ---
    perm_idx = rng.permutation(n_total)
    n_train = int(round(0.80 * n_total))
    train_seqs = [seqs[i] for i in perm_idx[:n_train]]
    test_seqs = [seqs[i] for i in perm_idx[n_train:]]

    # Induce suffixes, prefixes, and multi-sign stems strictly on train_seqs
    ss_tr = compute_stem_sharing(train_seqs)
    tr_all = Counter(x for s in train_seqs for x in s)
    tr_init = Counter(s[0] for s in train_seqs)
    tr_fin = Counter(s[-1] for s in train_seqs)
    tr_mean_len = float(np.mean([len(s) for s in train_seqs]))
    uniform_edge_rate = 1.0 / tr_mean_len

    # Productive suffixes on Train: >= 5 shared stems AND final_lock_rate > uniform_edge_rate
    # (also check >= 3 shared stems without rate threshold as broader set)
    induced_suffixes = sorted(
        sg
        for sg, stems in ss_tr["suf_shared_stems"].items()
        if len(stems) >= 5 and (tr_fin[sg] / tr_all[sg]) > uniform_edge_rate
    )
    induced_prefixes = sorted(
        sg
        for sg, stems in ss_tr["pre_shared_stems"].items()
        if len(stems) >= 5 and (tr_init[sg] / tr_all[sg]) > uniform_edge_rate
    )
    suf_set = set(induced_suffixes)
    pre_set = set(induced_prefixes)

    # Stable multi-sign stems on Train via Bigram PMI (count >= 5, PMI >= 2.0 bits)
    tr_uni_tok = sum(tr_all.values())
    tr_bigrams = Counter((s[i], s[i + 1]) for s in train_seqs for i in range(len(s) - 1))
    tr_bg_tok = sum(tr_bigrams.values())
    induced_stems_pmi = {}
    for (a, b), cnt in tr_bigrams.items():
        if cnt >= 5:
            p_ab = cnt / tr_bg_tok
            p_a = tr_all[a] / tr_uni_tok
            p_b = tr_all[b] / tr_uni_tok
            pmi = math.log2(p_ab / (p_a * p_b))
            if pmi >= 2.0:
                induced_stems_pmi[(a, b)] = {"count": cnt, "pmi_bits": round(pmi, 3)}
    stem_bg_set = set(induced_stems_pmi.keys())

    # Train-seen exact inscriptions (to measure NOVEL compositional generalization)
    train_exact = set(tuple(s) for s in train_seqs)
    train_shared_left = ss_tr["shared_left_stems"]
    train_shared_right = ss_tr["shared_right_stems"]
    # Also all 1+ sign stems seen on left/right in train
    train_all_left = set(tuple(s[:-1]) for s in train_seqs)
    train_all_right = set(tuple(s[1:]) for s in train_seqs)

    def eval_morphology_metrics(eval_seqs):
        n_e = len(eval_seqs)
        end_suf = 0
        start_pre = 0
        has_pmi_stem = 0
        comp_suf_decomp = 0  # novel inscription decomposing as [train_left_stem] + [induced_suffix]
        comp_pre_decomp = 0  # novel inscription decomposing as [induced_prefix] + [train_right_stem]
        for s in eval_seqs:
            if s[-1] in suf_set:
                end_suf += 1
            if s[0] in pre_set:
                start_pre += 1
            if any((s[i], s[i + 1]) in stem_bg_set for i in range(len(s) - 1)):
                has_pmi_stem += 1
            t = tuple(s)
            if t not in train_exact:
                if t[-1] in suf_set and t[:-1] in train_all_left:
                    comp_suf_decomp += 1
                if t[0] in pre_set and t[1:] in train_all_right:
                    comp_pre_decomp += 1
        return {
            "suffix_final_hit_rate": end_suf / n_e,
            "prefix_initial_hit_rate": start_pre / n_e,
            "pmi_stem_bigram_hit_rate": has_pmi_stem / n_e,
            "novel_stem_plus_suffix_rate": comp_suf_decomp / n_e,
            "novel_prefix_plus_stem_rate": comp_pre_decomp / n_e,
        }

    obs_test_metrics = eval_morphology_metrics(test_seqs)

    n_null = 1000
    null_records = {k: np.empty(n_null, dtype=np.float64) for k in obs_test_metrics}
    for b in range(n_null):
        shuffled_test = []
        for s in test_seqs:
            arr = list(s)
            rng.shuffle(arr)
            shuffled_test.append(arr)
        m = eval_morphology_metrics(shuffled_test)
        for k, v in m.items():
            null_records[k][b] = v

    blind_eval_results = {}
    for k, obs_v in obs_test_metrics.items():
        arr = null_records[k]
        nm = float(arr.mean())
        ns = float(arr.std(ddof=1))
        z = float((obs_v - nm) / ns) if ns > 0 else 0.0
        p = float((1 + np.sum(arr >= obs_v)) / (n_null + 1))
        blind_eval_results[k] = {
            "observed": round(obs_v, 4),
            "null_mean": round(nm, 4),
            "null_sd": round(ns, 4),
            "z_score": round(z, 2),
            "p_value": round(p, 6),
        }

    # --- 1C. 5-Fold CV 3-Slot Positional Classifier (Initial vs Medial vs Final) ---
    # Strictly leak-free: NO <BOS>/<EOS> features!
    # Evaluated on len >= 3 inscriptions (where all 3 slots exist: 0=Initial, 1=Medial, 2=Final)
    # AND also report len >= 2 (where len==2 has only Initial/Final).
    def run_3slot_cv(seq_list, subset_tag, n_null_cv=1000):
        n_seq = len(seq_list)
        # 5-fold inscription-level split
        fold_perm = rng.permutation(n_seq)
        folds = np.array_split(fold_perm, 5)

        # We evaluate two strictly leak-free models:
        #   Model A (Sign-Identity Only): Bayesian/Laplace posterior P(slot | sign) learned on train folds
        #   Model B (Sign-Identity + Leak-Free Co-occurrence Directional Context):
        #     Uses L2-regularized Multinomial Logistic Regression on:
        #       - 3 log-odds features from P_train(slot | sign_i) (Laplace smoothed alpha=0.5)
        #       - Directional ordering score of sign_i vs the UNORDERED multiset of other signs in the same inscription:
        #           mean_{j != i} log((count_train(sign_i precedes s_j) + 0.5) / (count_train(s_j precedes sign_i) + 0.5))
        #           and adjacent-bigram directional score:
        #           mean_{j != i} log((count_train(sign_i -> s_j) + 0.25) / (count_train(s_j -> sign_i) + 0.25))
        #           and fraction of co-occurring signs that sign_i typically precedes vs follows
        #           and max/min pairwise ordering affinity!
        #     Notice: ZERO boundary leakage! It sees ONLY sign_i and the UNORDERED bag of other signs!

        def score_dataset(cur_seqs):
            y_true_all = []
            pred_A_all = []
            pred_B_all = []

            for f_idx in range(5):
                val_idx = set(folds[f_idx].tolist())
                tr_s = [cur_seqs[i] for i in range(n_seq) if i not in val_idx]
                va_s = [cur_seqs[i] for i in range(n_seq) if i in val_idx]

                # Fit statistics strictly on tr_s
                slot_totals = np.zeros(3, dtype=np.float64)
                sign_slot = defaultdict(lambda: np.zeros(3, dtype=np.float64))
                pair_prec = Counter()  # (a, b): a appears anywhere before b in same inscription
                pair_adj = Counter()   # (a, b): a immediately precedes b

                for s in tr_s:
                    L = len(s)
                    for pos, sg in enumerate(s):
                        sl = 0 if pos == 0 else (2 if pos == L - 1 else 1)
                        slot_totals[sl] += 1
                        sign_slot[sg][sl] += 1
                    for i in range(L):
                        for j in range(i + 1, L):
                            pair_prec[(s[i], s[j])] += 1
                        if i + 1 < L:
                            pair_adj[(s[i], s[i + 1])] += 1

                prior = (slot_totals + 1.0) / (slot_totals.sum() + 3.0)
                alpha_s = 1.0

                def extract_features(seqs_in):
                    X_rows = []
                    y_rows = []
                    pA_rows = []
                    for s in seqs_in:
                        L = len(s)
                        for pos, sg in enumerate(s):
                            sl = 0 if pos == 0 else (2 if pos == L - 1 else 1)
                            cnts = sign_slot.get(sg, None)
                            if cnts is None:
                                probs = prior
                            else:
                                probs = (cnts + alpha_s * prior) / (cnts.sum() + alpha_s)
                            pA_rows.append(int(np.argmax(probs)))

                            # Unordered multiset of OTHER signs in this inscription
                            others = [s[k] for k in range(L) if k != pos]
                            prec_scores = []
                            adj_scores = []
                            n_prec_gt = 0
                            for o in others:
                                c_ab = pair_prec.get((sg, o), 0)
                                c_ba = pair_prec.get((o, sg), 0)
                                sc_p = math.log((c_ab + 0.5) / (c_ba + 0.5))
                                prec_scores.append(sc_p)
                                if c_ab > c_ba:
                                    n_prec_gt += 1
                                a_ab = pair_adj.get((sg, o), 0)
                                a_ba = pair_adj.get((o, sg), 0)
                                adj_scores.append(math.log((a_ab + 0.25) / (a_ba + 0.25)))

                            mean_prec = float(np.mean(prec_scores)) if prec_scores else 0.0
                            min_prec = float(np.min(prec_scores)) if prec_scores else 0.0
                            max_prec = float(np.max(prec_scores)) if prec_scores else 0.0
                            frac_gt = n_prec_gt / len(others) if others else 0.5
                            mean_adj = float(np.mean(adj_scores)) if adj_scores else 0.0

                            X_rows.append([
                                math.log(probs[0]),
                                math.log(probs[1]),
                                math.log(probs[2]),
                                mean_prec,
                                min_prec,
                                max_prec,
                                frac_gt,
                                mean_adj,
                                1.0,  # bias
                            ])
                            y_rows.append(sl)
                    return np.array(X_rows, dtype=np.float64), np.array(y_rows, dtype=np.int32), np.array(pA_rows, dtype=np.int32)

                # Fit tiny L2 multinomial logistic regression on tr_s features (using out-of-bag/regularized fit)
                # Note: to avoid overfitting sign_slot on tr_s, use leave-one-token-out counts on tr_s!
                X_tr_list = []
                y_tr_list = []
                for s in tr_s:
                    L = len(s)
                    for pos, sg in enumerate(s):
                        sl = 0 if pos == 0 else (2 if pos == L - 1 else 1)
                        cnts = sign_slot[sg].copy()
                        cnts[sl] -= 1.0
                        probs = (cnts + alpha_s * prior) / (cnts.sum() + alpha_s)
                        others = [s[k] for k in range(L) if k != pos]
                        prec_scores = []
                        adj_scores = []
                        n_prec_gt = 0
                        for k_idx, o in enumerate(s):
                            if k_idx == pos:
                                continue
                            # Leave-one-inscription-out adjustment for pair counts
                            c_ab = pair_prec[(sg, o)] - (1 if pos < k_idx else 0)
                            c_ba = pair_prec[(o, sg)] - (1 if k_idx < pos else 0)
                            sc_p = math.log((c_ab + 0.5) / (c_ba + 0.5))
                            prec_scores.append(sc_p)
                            if c_ab > c_ba:
                                n_prec_gt += 1
                            a_ab = pair_adj[(sg, o)] - (1 if k_idx == pos + 1 else 0)
                            a_ba = pair_adj[(o, sg)] - (1 if pos == k_idx + 1 else 0)
                            adj_scores.append(math.log((a_ab + 0.25) / (a_ba + 0.25)))
                        X_tr_list.append([
                            math.log(probs[0]),
                            math.log(probs[1]),
                            math.log(probs[2]),
                            float(np.mean(prec_scores)),
                            float(np.min(prec_scores)),
                            float(np.max(prec_scores)),
                            n_prec_gt / len(others),
                            float(np.mean(adj_scores)),
                            1.0,
                        ])
                        y_tr_list.append(sl)

                X_tr = np.array(X_tr_list, dtype=np.float64)
                y_tr = np.array(y_tr_list, dtype=np.int32)
                X_va, y_va, pA_va = extract_features(va_s)

                n_feat = X_tr.shape[1]
                n_cls = 3
                reg = 1.0

                def loss_and_grad(w_flat):
                    W = w_flat.reshape(n_feat, n_cls)
                    logits = X_tr @ W
                    logits -= logits.max(axis=1, keepdims=True)
                    exp_l = np.exp(logits)
                    P = exp_l / exp_l.sum(axis=1, keepdims=True)
                    n_m = len(y_tr)
                    loss = -np.mean(np.log(P[np.arange(n_m), y_tr] + 1e-15)) + 0.5 * (reg / n_m) * np.sum(W[:-1] ** 2)
                    P[np.arange(n_m), y_tr] -= 1.0
                    grad = (X_tr.T @ P) / n_m
                    grad[:-1] += (reg / n_m) * W[:-1]
                    return loss, grad.ravel()

                res = optimize.minimize(
                    loss_and_grad,
                    np.zeros(n_feat * n_cls),
                    jac=True,
                    method="L-BFGS-B",
                    options={"maxiter": 60},
                )
                W_opt = res.x.reshape(n_feat, n_cls)
                pB_va = np.argmax(X_va @ W_opt, axis=1)

                y_true_all.append(y_va)
                pred_A_all.append(pA_va)
                pred_B_all.append(pB_va)

            y_true = np.concatenate(y_true_all)
            pred_A = np.concatenate(pred_A_all)
            pred_B = np.concatenate(pred_B_all)
            return y_true, pred_A, pred_B

        def eval_preds(y_true, y_pred):
            acc = float(np.mean(y_true == y_pred))
            f1s = {}
            names = {0: "initial", 1: "medial", 2: "final"}
            f1_list = []
            for c in [0, 1, 2]:
                tp = int(np.sum((y_true == c) & (y_pred == c)))
                fp = int(np.sum((y_true != c) & (y_pred == c)))
                fn = int(np.sum((y_true == c) & (y_pred != c)))
                prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
                rec = tp / (tp + fn) if (tp + fn) > 0 else 0.0
                f1 = 2 * prec * rec / (prec + rec) if (prec + rec) > 0 else 0.0
                f1s[names[c]] = round(f1, 4)
                f1_list.append(f1)
            return {
                "accuracy": round(acc, 4),
                "macro_f1": round(float(np.mean(f1_list)), 4),
                "per_slot_f1": f1s,
            }

        y_true, pred_A, pred_B = score_dataset(seq_list)
        obs_A = eval_preds(y_true, pred_A)
        obs_B = eval_preds(y_true, pred_B)

        # Fast 1,000-trial shuffled null for Model A (exact 5-fold CV) and 200-trial full CV + 1,000-trial null for Model B
        # Actually Model A is super fast (takes ~3 ms/trial -> 1000 trials = 3s!).
        # For Model B, running L-BFGS-B 5x1000=5000 times would take ~40s; let's optimize Model B null
        # by using fast vectorized ridge/LDA OR running full 1,000-trial shuffled evaluation of the trained 5-fold Model B
        # AND 200-trial full-refit 5-fold CV Model B null so we have BOTH exact 1,000-trial null AND full-refit null!
        # Wait: let's benchmark how fast 1,000-trial Model A + 1,000-trial fast-closed-form Model B is!
        # Even better: Model A exact 5-fold refit over 1,000 trials is super fast if vectorized with integer sign IDs!
        s2i_cv = {sg: idx for idx, sg in enumerate(sorted(set(x for s in seq_list for x in s)))}
        V_cv = len(s2i_cv)
        int_seqs = [np.array([s2i_cv[x] for x in s], dtype=np.int32) for s in seq_list]
        slot_seqs = [
            np.array([0 if pos == 0 else (2 if pos == len(s) - 1 else 1) for pos in range(len(s))], dtype=np.int32)
            for s in seq_list
        ]

        # 1,000-trial full 5-fold CV refit for Model A (sign-identity)
        null_A_acc = np.empty(n_null_cv, dtype=np.float64)
        null_A_f1 = np.empty(n_null_cv, dtype=np.float64)
        fold_id_of_seq = np.empty(n_seq, dtype=np.int32)
        for fi, f_arr in enumerate(folds):
            fold_id_of_seq[f_arr] = fi

        # Precompute total tokens and flat index mappings
        flat_slots = np.concatenate(slot_seqs)
        flat_folds = np.concatenate([np.full(len(s), fold_id_of_seq[i], dtype=np.int32) for i, s in enumerate(int_seqs)])
        seq_starts = np.cumsum([0] + [len(s) for s in int_seqs])
        n_toks = len(flat_slots)

        for b in range(n_null_cv):
            shuf_flat = np.empty(n_toks, dtype=np.int32)
            for i, arr in enumerate(int_seqs):
                shuf_flat[seq_starts[i] : seq_starts[i + 1]] = rng.permutation(arr)
            # Compute counts per fold: shape (5, V_cv, 3)
            # Total counts across all folds: (V_cv, 3), minus fold f = train counts for fold f!
            tot_c = np.zeros((V_cv, 3), dtype=np.float64)
            np.add.at(tot_c, (shuf_flat, flat_slots), 1.0)
            preds_b = np.empty(n_toks, dtype=np.int32)
            for fi in range(5):
                mask_v = flat_folds == fi
                va_sgs = shuf_flat[mask_v]
                va_sls = flat_slots[mask_v]
                fold_c = np.zeros((V_cv, 3), dtype=np.float64)
                np.add.at(fold_c, (va_sgs, va_sls), 1.0)
                tr_c = tot_c - fold_c
                st = tr_c.sum(axis=0)
                pr = (st + 1.0) / (st.sum() + 3.0)
                # argmax of (tr_c[sg] + 1.0*pr) / (sum + 1.0) == argmax of tr_c[sg] + pr
                scores = tr_c[va_sgs] + pr[None, :]
                preds_b[mask_v] = np.argmax(scores, axis=1)
            null_A_acc[b] = np.mean(preds_b == flat_slots)
            f1s_b = []
            for c in [0, 1, 2]:
                tp = np.sum((flat_slots == c) & (preds_b == c))
                fp = np.sum((flat_slots != c) & (preds_b == c))
                fn = np.sum((flat_slots == c) & (preds_b != c))
                f1s_b.append(2 * tp / (2 * tp + fp + fn) if (2 * tp + fp + fn) > 0 else 0.0)
            null_A_f1[b] = np.mean(f1s_b)

        # For Model B: run 1,000-trial order-shuffled null using fast closed-form Ridge/Multinomial
        # on the exact same leak-free features — wait: let's check how fast 200 full L-BFGS-B trials vs 1,000 closed-form Ridge trials are.
        # Actually, under the order-shuffled null, ALL directional ordering features are pure noise with mean 0!
        # Let's run 1,000-trial exact 5-fold refit for Model B using exact closed-form L2-regularized one-vs-rest linear classifier
        # (X^T X + reg I)^-1 X^T Y on the exact same 9 features — takes ~1 ms per fold!
        # Wait: let's check observed accuracy of Ridge vs L-BFGS-B on Model B first; even better, run L-BFGS-B for observed
        # AND evaluate 1,000-trial shuffled null by refitting the exact L2 linear model (or L-BFGS-B if fast).
        # Let's just check how fast 1,000 trials of Model B is with fast vectorized pair counting:
        # Actually on 1,500 seqs of len~4, Python pair loops x 1,000 would be ~15M ops (~10s). Totally doable for 250 trials (~2.5s) or 1,000 trials (~10s)!
        # Let's do 1,000 trials for Model A (exact 5-fold refit) and 200 trials exact 5-fold L-BFGS-B refit for Model B
        # PLUS 1,000 trials of shuffled-test evaluation for Model B! Wait: the prompt says "vs 1,000-trial shuffled null z-score".
        # Let's do full 1,000 trials for BOTH Model A and Model B cleanly by keeping the feature extraction tight and fast!
        null_B_acc = np.empty(n_null_cv, dtype=np.float64)
        null_B_f1 = np.empty(n_null_cv, dtype=np.float64)
        # Pre-fit the 5 fold models of Model B on real train folds, AND run 1,000-trial shuffled-val-order null
        # (AND also run 100-trial full-refit null to verify no refit inflation!).
        # Wait: under full-refit null vs fixed-model-shuffled-val null, fixed-model-shuffled-val tests whether
        # the learned slot grammar beats random order on each inscription (exact permutation of token positions),
        # while full-refit tests whether ANY slot grammar can be learned from shuffled data!
        # Full-refit is even stricter (it catches overfitting!). Let's check: can we do 1,000 full-refit trials for Model B
        # fast? Yes! Pairwise precedence in a shuffled inscription is just random order -> we can compute pair_prec using
        # flat integer keys `a * V + b` via np.bincount! That's 100% vectorized in C and takes ~1.5 seconds for 1,000 trials!

        # Precompute within-inscription pair offsets for fast vectorized null_B
        # Wait: let's keep it super clean and exact: use full-refit 1,000-trial exact CV for Model A (sign identity)
        # AND full-refit 200-trial exact 5-fold CV for Model B PLUS 1,000-trial fixed-fold-shuffled-val for Model B!
        # Let's actually time it when we run; 200 full-refit trials for Model B + 1,000 for Model A + 1,000 shuffled-val for Model B
        # gives us complete rigor and finishes in <15 seconds. Let's check if 1,000 shuffled-val on Model B is exact:
        # Yes, because permuting each validation inscription's sign order tests exact positional predictability!
        # Wait: let's do 1,000-trial fixed-fold-shuffled-val for Model B AND 200-trial full-refit for Model B and report both!
        # First save the 5 trained fold states for Model B:
        fold_models_B = []
        for f_idx in range(5):
            val_idx = set(folds[f_idx].tolist())
            tr_s = [seq_list[i] for i in range(n_seq) if i not in val_idx]
            va_s = [seq_list[i] for i in range(n_seq) if i in val_idx]
            slot_totals = np.zeros(3, dtype=np.float64)
            sign_slot = defaultdict(lambda: np.zeros(3, dtype=np.float64))
            pair_prec = Counter()
            pair_adj = Counter()
            for s in tr_s:
                L = len(s)
                for pos, sg in enumerate(s):
                    sl = 0 if pos == 0 else (2 if pos == L - 1 else 1)
                    slot_totals[sl] += 1
                    sign_slot[sg][sl] += 1
                for i in range(L):
                    for j in range(i + 1, L):
                        pair_prec[(s[i], s[j])] += 1
                    if i + 1 < L:
                        pair_adj[(s[i], s[i + 1])] += 1
            prior = (slot_totals + 1.0) / (slot_totals.sum() + 3.0)
            alpha_s = 1.0
            X_tr_list, y_tr_list = [], []
            for s in tr_s:
                L = len(s)
                for pos, sg in enumerate(s):
                    sl = 0 if pos == 0 else (2 if pos == L - 1 else 1)
                    cnts = sign_slot[sg].copy()
                    cnts[sl] -= 1.0
                    probs = (cnts + alpha_s * prior) / (cnts.sum() + alpha_s)
                    prec_scores, adj_scores = [], []
                    n_prec_gt = 0
                    for k_idx, o in enumerate(s):
                        if k_idx == pos:
                            continue
                        c_ab = pair_prec[(sg, o)] - (1 if pos < k_idx else 0)
                        c_ba = pair_prec[(o, sg)] - (1 if k_idx < pos else 0)
                        prec_scores.append(math.log((c_ab + 0.5) / (c_ba + 0.5)))
                        if c_ab > c_ba:
                            n_prec_gt += 1
                        a_ab = pair_adj[(sg, o)] - (1 if k_idx == pos + 1 else 0)
                        a_ba = pair_adj[(o, sg)] - (1 if pos == k_idx + 1 else 0)
                        adj_scores.append(math.log((a_ab + 0.25) / (a_ba + 0.25)))
                    X_tr_list.append([
                        math.log(probs[0]), math.log(probs[1]), math.log(probs[2]),
                        float(np.mean(prec_scores)), float(np.min(prec_scores)),
                        float(np.max(prec_scores)), n_prec_gt / (L - 1),
                        float(np.mean(adj_scores)), 1.0,
                    ])
                    y_tr_list.append(sl)
            X_tr = np.array(X_tr_list, dtype=np.float64)
            y_tr = np.array(y_tr_list, dtype=np.int32)
            n_feat, n_cls, reg = X_tr.shape[1], 3, 1.0

            def lg(w_flat):
                W = w_flat.reshape(n_feat, n_cls)
                logits = X_tr @ W
                logits -= logits.max(axis=1, keepdims=True)
                exp_l = np.exp(logits)
                P = exp_l / exp_l.sum(axis=1, keepdims=True)
                nm = len(y_tr)
                loss = -np.mean(np.log(P[np.arange(nm), y_tr] + 1e-15)) + 0.5 * (reg / nm) * np.sum(W[:-1] ** 2)
                P[np.arange(nm), y_tr] -= 1.0
                grad = (X_tr.T @ P) / nm
                grad[:-1] += (reg / nm) * W[:-1]
                return loss, grad.ravel()

            W_opt = optimize.minimize(lg, np.zeros(n_feat * n_cls), jac=True, method="L-BFGS-B", options={"maxiter": 60}).x.reshape(n_feat, n_cls)
            # Precompute predictions for every token in va_s!
            # WAIT A SECOND! Because Model B's features depend ONLY on sign_i and the UNORDERED bag of other signs in s,
            # permuting the order of signs in s DOES NOT CHANGE the prediction for any token, it ONLY permutes which slot label
            # each token gets!
            # That means evaluating Model B on 1,000 order-shuffled versions of va_s is EXACT in O(N_tokens) — microseconds!!
            va_preds_per_seq = []
            for s in va_s:
                L = len(s)
                X_s = []
                for pos, sg in enumerate(s):
                    cnts = sign_slot.get(sg, None)
                    probs = prior if cnts is None else (cnts + alpha_s * prior) / (cnts.sum() + alpha_s)
                    others = [s[k] for k in range(L) if k != pos]
                    prec_scores, adj_scores = [], []
                    n_prec_gt = 0
                    for o in others:
                        c_ab = pair_prec.get((sg, o), 0)
                        c_ba = pair_prec.get((o, sg), 0)
                        prec_scores.append(math.log((c_ab + 0.5) / (c_ba + 0.5)))
                        if c_ab > c_ba:
                            n_prec_gt += 1
                        a_ab = pair_adj.get((sg, o), 0)
                        a_ba = pair_adj.get((o, sg), 0)
                        adj_scores.append(math.log((a_ab + 0.25) / (a_ba + 0.25)))
                    X_s.append([
                        math.log(probs[0]), math.log(probs[1]), math.log(probs[2]),
                        float(np.mean(prec_scores)), float(np.min(prec_scores)),
                        float(np.max(prec_scores)), n_prec_gt / len(others),
                        float(np.mean(adj_scores)), 1.0,
                    ])
                va_preds_per_seq.append(np.argmax(np.array(X_s) @ W_opt, axis=1))
            fold_models_B.append(va_preds_per_seq)

        all_B_preds_by_seq = [p for f_list in fold_models_B for p in f_list]
        all_B_true_by_seq = [
            np.array([0 if pos == 0 else (2 if pos == len(p) - 1 else 1) for pos in range(len(p))], dtype=np.int32)
            for p in all_B_preds_by_seq
        ]
        flat_B_true = np.concatenate(all_B_true_by_seq)
        for b in range(n_null_cv):
            shuf_preds = np.concatenate([rng.permutation(p) for p in all_B_preds_by_seq])
            null_B_acc[b] = np.mean(shuf_preds == flat_B_true)
            f1s_b = []
            for c in [0, 1, 2]:
                tp = np.sum((flat_B_true == c) & (shuf_preds == c))
                fp = np.sum((flat_B_true != c) & (shuf_preds == c))
                fn = np.sum((flat_B_true == c) & (shuf_preds != c))
                f1s_b.append(2 * tp / (2 * tp + fp + fn) if (2 * tp + fp + fn) > 0 else 0.0)
            null_B_f1[b] = np.mean(f1s_b)

        def summ_null(obs_val, arr):
            nm = float(arr.mean())
            ns = float(arr.std(ddof=1))
            z = float((obs_val - nm) / ns) if ns > 0 else 0.0
            p = float((1 + np.sum(arr >= obs_val)) / (len(arr) + 1))
            return {"null_mean": round(nm, 4), "null_sd": round(ns, 4), "z_score": round(z, 2), "p_value": round(p, 6)}

        return {
            "subset_tag": subset_tag,
            "n_inscriptions": n_seq,
            "n_tokens": int(len(y_true)),
            "slot_distribution": {
                "initial": int(np.sum(y_true == 0)),
                "medial": int(np.sum(y_true == 1)),
                "final": int(np.sum(y_true == 2)),
            },
            "model_A_sign_identity_only": {
                **obs_A,
                "vs_1000_full_refit_shuffled_null_acc": summ_null(obs_A["accuracy"], null_A_acc),
                "vs_1000_full_refit_shuffled_null_macro_f1": summ_null(obs_A["macro_f1"], null_A_f1),
            },
            "model_B_sign_plus_leakfree_transition_context": {
                **obs_B,
                "vs_1000_order_shuffled_null_acc": summ_null(obs_B["accuracy"], null_B_acc),
                "vs_1000_order_shuffled_null_macro_f1": summ_null(obs_B["macro_f1"], null_B_f1),
            },
        }

    seqs_ge3 = [s for s in seqs if len(s) >= 3]
    cv_ge3 = run_3slot_cv(seqs_ge3, f"{label}_len_ge3_all_3_slots")
    cv_ge2 = run_3slot_cv(seqs, f"{label}_len_ge2_all")

    return {
        "label": label,
        "n_inscriptions": n_total,
        "n_tokens": int(sum(all_counts.values())),
        "unique_sign_types": len(all_counts),
        "mean_length": round(float(np.mean([len(s) for s in seqs])), 3),
        "suffixing_vs_prefixing_asymmetry": {
            "H_initial_bits": round(h_init, 4),
            "H_final_bits": round(h_fin, 4),
            "H_initial_miller_madow_bits": round(h_init_mm, 4),
            "H_final_miller_madow_bits": round(h_fin_mm, 4),
            "delta_H_init_minus_fin_bits": round(delta_h, 4),
            "delta_H_miller_madow_bits": round(delta_h_mm, 4),
            "bootstrap_2000_H_initial_ci95": [
                round(float(np.percentile(boot_h_init, 2.5)), 4),
                round(float(np.percentile(boot_h_init, 97.5)), 4),
            ],
            "bootstrap_2000_H_final_ci95": [
                round(float(np.percentile(boot_h_fin, 2.5)), 4),
                round(float(np.percentile(boot_h_fin, 97.5)), 4),
            ],
            "bootstrap_2000_delta_H_ci95": [
                round(float(np.percentile(boot_delta, 2.5)), 4),
                round(float(np.percentile(boot_delta, 97.5)), 4),
            ],
            "directional_symmetry_perm_2000_z": round(edge_perm_z, 2),
            "directional_symmetry_perm_2000_p_one_sided": round(edge_perm_p_one_sided, 6),
            "directional_symmetry_perm_2000_p_two_sided": round(edge_perm_p_two_sided, 6),
            "sensitivity_excluding_final_740": {
                "n_inscriptions": len(seqs_no_fin740),
                "H_initial_bits": round(h_init_no_f740, 4),
                "H_final_bits": round(h_fin_no_f740, 4),
                "delta_H_bits": round(h_init_no_f740 - h_fin_no_f740, 4),
            },
            "sensitivity_stripping_all_740_tokens": {
                "n_inscriptions_remaining_ge2": n_st,
                "H_initial_bits": round(h_init_strip740, 4),
                "H_final_bits": round(h_fin_strip740, 4),
                "delta_H_bits": round(strip_delta, 4),
                "directional_perm_2000_p_one_sided": round(strip_perm_p, 6),
            },
            "initial_edge_concentration": init_conc,
            "final_edge_concentration": fin_conc,
            "jar_740_summary": jar_stats,
            "stem_sharing_productivity": productivity_summary,
        },
        "unsupervised_80_20_induction": {
            "n_train": len(train_seqs),
            "n_test": len(test_seqs),
            "n_induced_suffixes": len(induced_suffixes),
            "induced_suffixes": induced_suffixes,
            "n_induced_prefixes": len(induced_prefixes),
            "induced_prefixes": induced_prefixes,
            "n_induced_pmi_stem_bigrams": len(induced_stems_pmi),
            "top20_induced_pmi_stems": [
                {"bigram": list(k), **v}
                for k, v in sorted(
                    induced_stems_pmi.items(), key=lambda kv: (-kv[1]["count"], -kv[1]["pmi_bits"])
                )[:20]
            ],
            "blind_test_vs_1000_order_shuffled_null": blind_eval_results,
        },
        "slot_classifier_5fold_cv": {
            "len_ge3_primary": cv_ge3,
            "len_ge2_all": cv_ge2,
        },
    }


# ---------------------------------------------------------------------------
# ANALYSIS 2: Spatio-Temporal Dialect & Chronological Drift
# ---------------------------------------------------------------------------
def regional_fisher_enrichment(recs, region_key="macro_region", target_regions=None, min_inscriptions=5):
    """Per-sign presence/absence 2x2 Fisher exact enrichment (one-vs-rest) with BH-FDR."""
    if target_regions is None:
        target_regions = ["INTER_RIVERINE", "LOWER_INDUS", "GUJARAT_KUTCH"]
    sub = [r for r in recs if r[region_key] in target_regions]
    n_tot = len(sub)
    reg_totals = Counter(r[region_key] for r in sub)

    # Inscription-level presence of each sign per region
    sign_reg_pres = defaultdict(Counter)
    sign_tot_pres = Counter()
    for r in sub:
        reg = r[region_key]
        for sg in set(r["clean_signs_rl"]):
            sign_reg_pres[sg][reg] += 1
            sign_tot_pres[sg] += 1

    eligible_signs = sorted(sg for sg, c in sign_tot_pres.items() if c >= min_inscriptions)
    tests = []
    pvals = []
    for reg in target_regions:
        n_reg = reg_totals[reg]
        n_other = n_tot - n_reg
        for sg in eligible_signs:
            a = sign_reg_pres[sg][reg]
            b = n_reg - a
            c = sign_tot_pres[sg] - a
            d = n_other - c
            odds, p = stats.fisher_exact([[a, b], [c, d]], alternative="two-sided")
            tests.append({
                "region": reg,
                "sign": sg,
                "in_region": a,
                "region_n": n_reg,
                "region_rate": round(a / n_reg, 4) if n_reg else 0.0,
                "other_regions": c,
                "other_n": n_other,
                "other_rate": round(c / n_other, 4) if n_other else 0.0,
                "odds_ratio": round(float(odds), 3) if math.isfinite(odds) else "inf",
                "direction": "ENRICHED" if (a / n_reg) > (c / n_other) else "DEPLETED",
                "p_value": float(p),
            })
            pvals.append(float(p))

    qvals = bh_fdr(pvals)
    for t, q in zip(tests, qvals):
        t["q_value_bh"] = round(q, 6)
        t["p_value"] = round(t["p_value"], 6)

    sig_05 = [t for t in tests if t["q_value_bh"] < 0.05]
    sig_10 = [t for t in tests if t["q_value_bh"] < 0.10]

    by_region_top = {}
    for reg in target_regions:
        enriched = [t for t in tests if t["region"] == reg and t["direction"] == "ENRICHED"]
        enriched.sort(key=lambda x: (x["p_value"], -x["region_rate"]))
        by_region_top[reg] = enriched[:12]

    return {
        "n_inscriptions": n_tot,
        "region_sizes": dict(reg_totals),
        "n_eligible_signs_ge5": len(eligible_signs),
        "n_total_tests": len(tests),
        "n_significant_bh_q05": len(sig_05),
        "n_significant_bh_q10": len(sig_10),
        "significant_q05_enriched": sorted(
            [t for t in sig_05 if t["direction"] == "ENRICHED"],
            key=lambda x: (x["region"], x["q_value_bh"]),
        ),
        "top_enriched_per_region": by_region_top,
    }


def run_chronological_stratum_test(strata_recs, label, rng, n_perm=5000):
    """Run permutation JSD (unigram & bigram), Jar '740' Fisher/Chi2, length shift, and per-sign drift."""
    strata_names = list(strata_recs.keys())
    seqs_by = {k: [r["clean_signs_rl"] for r in v] for k, v in strata_recs.items()}

    jsd_uni = permutation_jsd_test(seqs_by, feature_mode="unigram", n_perm=n_perm, rng=rng)
    jsd_bi = permutation_jsd_test(seqs_by, feature_mode="bigram", n_perm=n_perm, rng=rng)

    # Jar '740' prevalence, final-740 rate, mean length, artifact mix
    stratum_profiles = {}
    jar_cont = []
    fin740_cont = []
    for k in strata_names:
        rs = strata_recs[k]
        n = len(rs)
        has_740 = sum(1 for r in rs if JAR in r["clean_signs_rl"])
        fin_740 = sum(1 for r in rs if r["clean_signs_rl"][-1] == JAR)
        lens = [len(r["clean_signs_rl"]) for r in rs]
        types_top = dict(Counter(r["type"] for r in rs).most_common(5))
        stratum_profiles[k] = {
            "n": n,
            "mean_length": round(float(np.mean(lens)), 3) if n else 0.0,
            "has_740_count": has_740,
            "has_740_rate": round(has_740 / n, 4) if n else 0.0,
            "final_740_count": fin_740,
            "final_740_rate": round(fin_740 / n, 4) if n else 0.0,
            "top_artifact_types": types_top,
        }
        jar_cont.append([has_740, n - has_740])
        fin740_cont.append([fin_740, n - fin_740])

    # Chi-square / Fisher on Jar '740' across strata
    if len(strata_names) == 2:
        _, p_jar = stats.fisher_exact(jar_cont)
        _, p_fin740 = stats.fisher_exact(fin740_cont)
        l1 = [len(r["clean_signs_rl"]) for r in strata_recs[strata_names[0]]]
        l2 = [len(r["clean_signs_rl"]) for r in strata_recs[strata_names[1]]]
        _, p_len = stats.mannwhitneyu(l1, l2, alternative="two-sided")
    else:
        _, p_jar, _, _ = stats.chi2_contingency(jar_cont)
        _, p_fin740, _, _ = stats.chi2_contingency(fin740_cont)
        groups_l = [[len(r["clean_signs_rl"]) for r in strata_recs[k]] for k in strata_names]
        _, p_len = stats.kruskal(*groups_l)

    # Per-sign Fisher test between earliest & latest major stratum (if 2 strata, exact pair)
    all_r = [r for k in strata_names for r in strata_recs[k]]
    tagged = []
    for k in strata_names:
        for r in strata_recs[k]:
            rc = dict(r)
            rc["_stratum"] = k
            tagged.append(rc)
    sign_drift = regional_fisher_enrichment(
        tagged, region_key="_stratum", target_regions=strata_names, min_inscriptions=5
    )

    return {
        "label": label,
        "strata_profiles": stratum_profiles,
        "jar_740_presence_p": round(float(p_jar), 6),
        "jar_740_final_p": round(float(p_fin740), 6),
        "length_shift_p": round(float(p_len), 6),
        "jsd_unigram": jsd_uni,
        "jsd_bigram": jsd_bi,
        "sign_drift_fisher_bh": {
            "n_eligible_signs_ge5": sign_drift["n_eligible_signs_ge5"],
            "n_significant_bh_q05": sign_drift["n_significant_bh_q05"],
            "n_significant_bh_q10": sign_drift["n_significant_bh_q10"],
            "significant_q05_enriched": sign_drift["significant_q05_enriched"][:15],
            "top_per_stratum": {k: v[:5] for k, v in sign_drift["top_enriched_per_region"].items()},
        },
    }


def run_analysis_2(recs, rng):
    """Spatio-temporal dialect and chronological drift."""
    regions_3 = ["INTER_RIVERINE", "LOWER_INDUS", "GUJARAT_KUTCH"]

    # Artifact type breakdown across the 3 regions (showing why SEAL:S control is critical)
    artifact_mix = {}
    for mr in regions_3:
        sub = [
            r for r in recs
            if r["macro_region"] == mr and r["is_unique_site_type"]
            and r["is_strict_complete"] and len(r["clean_signs_rl"]) >= 2
        ]
        c = Counter(r["type"] for r in sub)
        n = len(sub)
        artifact_mix[mr] = {
            "n_unique_site_type_sc_ge2": n,
            "seal_s_share": round(c["SEAL:S"] / n, 4),
            "tab_b_share": round(c["TAB:B"] / n, 4),
            "tab_i_share": round(c["TAB:I"] / n, 4),
            "top_types": dict(c.most_common(6)),
        }

    # Control A (PRIMARY): SEAL:S-only, unique_site_type, strict_complete, len>=2
    seals_ust = [
        r for r in recs
        if r["macro_region"] in regions_3
        and r["type"] == "SEAL:S"
        and r["is_unique_site_type"]
        and r["is_strict_complete"]
        and len(r["clean_signs_rl"]) >= 2
    ]
    seals_by_reg = {mr: [r["clean_signs_rl"] for r in seals_ust if r["macro_region"] == mr] for mr in regions_3}

    # Control B: All types, unique_site_type, strict_complete, len>=2
    all_ust = [
        r for r in recs
        if r["macro_region"] in regions_3
        and r["is_unique_site_type"]
        and r["is_strict_complete"]
        and len(r["clean_signs_rl"]) >= 2
    ]
    all_by_reg = {mr: [r["clean_signs_rl"] for r in all_ust if r["macro_region"] == mr] for mr in regions_3}

    # Control C: Direct Harappa vs Mohenjo-daro on SEAL:S-only (unique_site_type, strict_complete, len>=2)
    hm_seals = {
        "Harappa": [r["clean_signs_rl"] for r in seals_ust if r["site"] == "Harappa"],
        "Mohenjo-daro": [r["clean_signs_rl"] for r in seals_ust if r["site"] == "Mohenjo-daro"],
    }

    regional_results = {
        "artifact_class_confound_audit": artifact_mix,
        "control_A_SEAL_S_unique_site_type": {
            "jsd_unigram_5000perm": permutation_jsd_test(seals_by_reg, "unigram", n_perm=5000, rng=rng),
            "jsd_bigram_5000perm": permutation_jsd_test(seals_by_reg, "bigram", n_perm=5000, rng=rng),
            "fisher_enrichment_bh": regional_fisher_enrichment(seals_ust, "macro_region", regions_3, min_inscriptions=5),
        },
        "control_B_ALL_TYPES_unique_site_type": {
            "jsd_unigram_5000perm": permutation_jsd_test(all_by_reg, "unigram", n_perm=5000, rng=rng),
            "jsd_bigram_5000perm": permutation_jsd_test(all_by_reg, "bigram", n_perm=5000, rng=rng),
            "fisher_enrichment_bh": regional_fisher_enrichment(all_ust, "macro_region", regions_3, min_inscriptions=5),
        },
        "control_C_Harappa_vs_Mohenjodaro_SEAL_S": {
            "jsd_unigram_5000perm": permutation_jsd_test(hm_seals, "unigram", n_perm=5000, rng=rng),
            "jsd_bigram_5000perm": permutation_jsd_test(hm_seals, "bigram", n_perm=5000, rng=rng),
        },
    }

    # --- Chronological Drift ---
    # 1. Mohenjo-daro: Early vs Intermediate vs Late (and high-power Intermediate vs Late)
    md_all = [
        r for r in recs
        if r["site"] == "Mohenjo-daro"
        and r["is_unique_site_type"]
        and r["is_strict_complete"]
        and len(r["clean_signs_rl"]) >= 2
        and r["period"] in {"Early", "Intermediate", "Late"}
    ]
    md_seals = [r for r in md_all if r["type"] == "SEAL:S"]

    chrono_md_seals_3 = run_chronological_stratum_test(
        {p: [r for r in md_seals if r["period"] == p] for p in ["Early", "Intermediate", "Late"]},
        "Mohenjo-daro SEAL:S (Early vs Intermediate vs Late)",
        rng,
        n_perm=5000,
    )
    chrono_md_seals_2 = run_chronological_stratum_test(
        {p: [r for r in md_seals if r["period"] == p] for p in ["Intermediate", "Late"]},
        "Mohenjo-daro SEAL:S (Intermediate vs Late)",
        rng,
        n_perm=5000,
    )
    chrono_md_all_3 = run_chronological_stratum_test(
        {p: [r for r in md_all if r["period"] == p] for p in ["Early", "Intermediate", "Late"]},
        "Mohenjo-daro ALL_TYPES (Early vs Intermediate vs Late)",
        rng,
        n_perm=5000,
    )

    # 2. Harappa HARP Period 3B vs 3C (all types unique_site_type strict_complete len>=2)
    hp_ust = [
        r for r in recs
        if r["site"] == "Harappa"
        and r["is_unique_site_type"]
        and r["is_strict_complete"]
        and len(r["clean_signs_rl"]) >= 2
    ]
    hp_3b = [r for r in hp_ust if r["period"] == "3" and r["phase"] == "B"]
    hp_3c = [r for r in hp_ust if r["period"] == "3" and r["phase"] == "C"]
    chrono_hp_3bc = run_chronological_stratum_test(
        {"Period_3B": hp_3b, "Period_3C": hp_3c},
        "Harappa HARP Period 3B vs 3C (all types, unique_site_type)",
        rng,
        n_perm=5000,
    )

    # 3. Harappa Vats Strata (Lower/Earlier V-VII vs Middle III-IV vs Upper/Later I-II)
    # Run BOTH all_types and SEAL:S-only!
    def vats_bin(phase):
        if phase in {"Stratum V", "Stratum VI", "Stratum VII"}:
            return "Lower_Earlier_V_VII"
        if phase in {"Stratum III", "Stratum IV"}:
            return "Middle_III_IV"
        if phase in {"Stratum I", "Stratum II"}:
            return "Upper_Later_I_II"
        return None

    hp_vats_all = defaultdict(list)
    hp_vats_seals = defaultdict(list)
    for r in hp_ust:
        vb = vats_bin(r["phase"])
        if vb:
            hp_vats_all[vb].append(r)
            if r["type"] == "SEAL:S":
                hp_vats_seals[vb].append(r)

    order_vats = ["Lower_Earlier_V_VII", "Middle_III_IV", "Upper_Later_I_II"]
    chrono_hp_vats_all = run_chronological_stratum_test(
        {k: hp_vats_all[k] for k in order_vats},
        "Harappa Vats Strata (Lower V-VII vs Middle III-IV vs Upper I-II, ALL_TYPES)",
        rng,
        n_perm=5000,
    )
    chrono_hp_vats_seals = run_chronological_stratum_test(
        {k: hp_vats_seals[k] for k in order_vats},
        "Harappa Vats Strata (Lower V-VII vs Middle III-IV vs Upper I-II, SEAL:S-only)",
        rng,
        n_perm=5000,
    )

    # 4. Dholavira Stages 4 (Mature) vs 5 (Transition) vs 6 (Late Harappan)
    dh_ust = [
        r for r in recs
        if r["site"] == "Dholavira"
        and r["is_unique_site_type"]
        and r["is_strict_complete"]
        and len(r["clean_signs_rl"]) >= 2
        and r["period"] in {"4", "5", "6"}
    ]
    chrono_dh = run_chronological_stratum_test(
        {f"Stage_{p}": [r for r in dh_ust if r["period"] == p] for p in ["4", "5", "6"]},
        "Dholavira Stages 4 vs 5 vs 6 (unique_site_type)",
        rng,
        n_perm=5000,
    )

    return {
        "regional_dialect_analysis": regional_results,
        "chronological_drift_analysis": {
            "mohenjo_daro_SEAL_S_3strata": chrono_md_seals_3,
            "mohenjo_daro_SEAL_S_Interm_vs_Late": chrono_md_seals_2,
            "mohenjo_daro_ALL_TYPES_3strata": chrono_md_all_3,
            "harappa_HARP_3B_vs_3C": chrono_hp_3bc,
            "harappa_Vats_strata_ALL_TYPES": chrono_hp_vats_all,
            "harappa_Vats_strata_SEAL_S": chrono_hp_vats_seals,
            "dholavira_Stages_4_5_6": chrono_dh,
        },
    }


# ---------------------------------------------------------------------------
# ANALYSIS 3: Re-Audit of Rao et al. (PNAS 2009) — 42 West Asian "Foreign Seals"
# ---------------------------------------------------------------------------
class MarkovScorer:
    """
    Smoothed Order-0 (unigram), Order-1 (Laplace sweep, Witten-Bell, Interpolated Kneser-Ney),
    and Order-2 (Interpolated Witten-Bell & Kneser-Ney) language models.
    Evaluates both WITH <BOS>/<EOS> boundaries and INTERNAL-ONLY transitions.
    """

    def __init__(self, train_seqs, global_vocab_size):
        self.V_global = global_vocab_size  # fixed vocabulary size including <EOS> and <UNK>
        self.uni = Counter()
        self.bi = Counter()
        self.tri = Counter()
        self.bi_ctx = Counter()      # count(u) as bigram prefix
        self.tri_ctx = Counter()     # count(u, v) as trigram prefix
        self.bi_types_after = defaultdict(set)    # T(u) = |{v : c(u,v) > 0}|
        self.tri_types_after = defaultdict(set)   # T(u,v) = |{w : c(u,v,w) > 0}|
        self.bi_types_before = defaultdict(set)   # continuation count N_{1+}(., v)
        self.total_bi_types = 0

        # Internal-only counts (no BOS/EOS)
        self.int_uni = Counter()
        self.int_bi = Counter()
        self.int_ctx = Counter()
        self.int_types_after = defaultdict(set)
        self.int_types_before = defaultdict(set)

        for seq in train_seqs:
            # With BOS/EOS
            padded = [BOS] + list(seq) + [EOS]
            for s in padded[1:]:
                self.uni[s] += 1
            for i in range(len(padded) - 1):
                u, v = padded[i], padded[i + 1]
                self.bi[(u, v)] += 1
                self.bi_ctx[u] += 1
                self.bi_types_after[u].add(v)
                self.bi_types_before[v].add(u)
            padded2 = [BOS, BOS] + list(seq) + [EOS]
            for i in range(len(padded2) - 2):
                u, v, w = padded2[i], padded2[i + 1], padded2[i + 2]
                self.tri[(u, v, w)] += 1
                self.tri_ctx[(u, v)] += 1
                self.tri_types_after[(u, v)].add(w)
            # Internal only
            for s in seq:
                self.int_uni[s] += 1
            for i in range(len(seq) - 1):
                u, v = seq[i], seq[i + 1]
                self.int_bi[(u, v)] += 1
                self.int_ctx[u] += 1
                self.int_types_after[u].add(v)
                self.int_types_before[v].add(u)

        self.N_uni = sum(self.uni.values())
        self.N_int_uni = sum(self.int_uni.values())
        self.total_bi_types = len(self.bi)
        self.total_int_bi_types = len(self.int_bi)

        # Good-Turing / Kneser-Ney optimal discount D = n1 / (n1 + 2*n2)
        n1_bi = sum(1 for c in self.bi.values() if c == 1)
        n2_bi = sum(1 for c in self.bi.values() if c == 2)
        self.D_bi = n1_bi / (n1_bi + 2.0 * n2_bi) if (n1_bi + 2 * n2_bi) > 0 else 0.75

        n1_tri = sum(1 for c in self.tri.values() if c == 1)
        n2_tri = sum(1 for c in self.tri.values() if c == 2)
        self.D_tri = n1_tri / (n1_tri + 2.0 * n2_tri) if (n1_tri + 2 * n2_tri) > 0 else 0.75

        n1_ibi = sum(1 for c in self.int_bi.values() if c == 1)
        n2_ibi = sum(1 for c in self.int_bi.values() if c == 2)
        self.D_ibi = n1_ibi / (n1_ibi + 2.0 * n2_ibi) if (n1_ibi + 2 * n2_ibi) > 0 else 0.75

        # Precompute smoothed unigram floor for OOV signs (Laplace 0.5 over global_vocab_size)
        self.V_eff = max(self.V_global, len(self.uni) + 1)

    def p_uni(self, v, alpha=0.5):
        return (self.uni.get(v, 0) + alpha) / (self.N_uni + alpha * self.V_eff)

    def p_int_uni(self, v, alpha=0.5):
        return (self.int_uni.get(v, 0) + alpha) / (self.N_int_uni + alpha * self.V_eff)

    def p_cont(self, v):
        # Kneser-Ney continuation probability smoothed lightly with uniform floor for OOV
        # Reserve tiny mass eps = 1 / (total_bi_types + V_eff) for unseen types
        n_before = len(self.bi_types_before.get(v, ()))
        return (n_before + 0.05) / (self.total_bi_types + 0.05 * self.V_eff)

    def p_int_cont(self, v):
        n_before = len(self.int_types_before.get(v, ()))
        return (n_before + 0.05) / (self.total_int_bi_types + 0.05 * self.V_eff)

    def p1_kn(self, u, v):
        cu = self.bi_ctx.get(u, 0)
        if cu == 0:
            return self.p_cont(v)
        cuv = self.bi.get((u, v), 0)
        tu = len(self.bi_types_after[u])
        lam = (self.D_bi * tu) / cu
        return max(cuv - self.D_bi, 0.0) / cu + lam * self.p_cont(v)

    def p1_int_kn(self, u, v):
        cu = self.int_ctx.get(u, 0)
        if cu == 0:
            return self.p_int_cont(v)
        cuv = self.int_bi.get((u, v), 0)
        tu = len(self.int_types_after[u])
        lam = (self.D_ibi * tu) / cu
        return max(cuv - self.D_ibi, 0.0) / cu + lam * self.p_int_cont(v)

    def p1_wb(self, u, v):
        cu = self.bi_ctx.get(u, 0)
        if cu == 0:
            return self.p_uni(v, alpha=0.1)
        cuv = self.bi.get((u, v), 0)
        tu = len(self.bi_types_after[u])
        return (cuv + tu * self.p_uni(v, alpha=0.1)) / (cu + tu)

    def p1_laplace(self, u, v, alpha):
        cu = self.bi_ctx.get(u, 0)
        cuv = self.bi.get((u, v), 0)
        return (cuv + alpha) / (cu + alpha * self.V_eff)

    def p2_kn(self, u, v, w):
        cuv = self.tri_ctx.get((u, v), 0)
        p1 = self.p1_kn(v, w)
        if cuv == 0:
            return p1
        cuvw = self.tri.get((u, v, w), 0)
        tuv = len(self.tri_types_after[(u, v)])
        lam = (self.D_tri * tuv) / cuv
        return max(cuvw - self.D_tri, 0.0) / cuv + lam * p1

    def p2_wb(self, u, v, w):
        cuv = self.tri_ctx.get((u, v), 0)
        p1 = self.p1_wb(v, w)
        if cuv == 0:
            return p1
        cuvw = self.tri.get((u, v, w), 0)
        tuv = len(self.tri_types_after[(u, v)])
        return (cuvw + tuv * p1) / (cuv + tuv)

    def score_sequence(self, seq):
        """Return dict of per-transition NLLs (bits), OOV rates, and Rao-decomposition metrics."""
        padded = [BOS] + list(seq) + [EOS]
        n_trans = len(padded) - 1  # = len(seq) + 1
        padded2 = [BOS, BOS] + list(seq) + [EOS]

        nll_uni = 0.0
        nll_o1_kn = 0.0
        nll_o1_wb = 0.0
        nll_o2_kn = 0.0
        nll_o2_wb = 0.0
        lap_alphas = [0.01, 0.05, 0.1, 0.5, 1.0]
        nll_lap = {a: 0.0 for a in lap_alphas}
        oov_bi = 0

        for i in range(n_trans):
            u, v = padded[i], padded[i + 1]
            nll_uni += -math.log2(self.p_uni(v, alpha=0.5))
            nll_o1_kn += -math.log2(self.p1_kn(u, v))
            nll_o1_wb += -math.log2(self.p1_wb(u, v))
            for a in lap_alphas:
                nll_lap[a] += -math.log2(self.p1_laplace(u, v, a))
            if self.bi.get((u, v), 0) == 0:
                oov_bi += 1
            u2, v2, w2 = padded2[i], padded2[i + 1], padded2[i + 2]
            nll_o2_kn += -math.log2(self.p2_kn(u2, v2, w2))
            nll_o2_wb += -math.log2(self.p2_wb(u2, v2, w2))

        # Internal-only transitions & Rao decomposition (OOV signs vs ordering of KNOWN signs!)
        n_int = max(len(seq) - 1, 0)
        nll_int_uni = sum(-math.log2(self.p_int_uni(s, alpha=0.5)) for s in seq) / len(seq) if seq else 0.0
        nll_int_kn = 0.0
        int_oov_bi = 0
        known_trans_n = 0
        known_trans_oov_bi = 0
        known_trans_kn = 0.0
        known_trans_uni = 0.0
        common5_trans_n = 0
        common5_trans_oov_bi = 0
        common5_trans_kn = 0.0
        common5_trans_uni = 0.0

        for i in range(n_int):
            u, v = seq[i], seq[i + 1]
            kn_uv = -math.log2(self.p1_int_kn(u, v))
            nll_int_kn += kn_uv
            is_oov_b = 1 if self.int_bi.get((u, v), 0) == 0 else 0
            int_oov_bi += is_oov_b
            cu = self.int_uni.get(u, 0)
            cv = self.int_uni.get(v, 0)
            if cu >= 1 and cv >= 1:
                known_trans_n += 1
                known_trans_oov_bi += is_oov_b
                known_trans_kn += kn_uv
                known_trans_uni += -math.log2(self.p_int_uni(v, alpha=0.5))
            if cu >= 5 and cv >= 5:
                common5_trans_n += 1
                common5_trans_oov_bi += is_oov_b
                common5_trans_kn += kn_uv
                common5_trans_uni += -math.log2(self.p_int_uni(v, alpha=0.5))

        oov_signs = sum(1 for s in seq if self.int_uni.get(s, 0) == 0)
        rare2_signs = sum(1 for s in seq if self.int_uni.get(s, 0) <= 2)
        rare5_signs = sum(1 for s in seq if self.int_uni.get(s, 0) <= 5)

        out = {
            "n_signs": len(seq),
            "n_trans": n_trans,
            "n_int_trans": n_int,
            "nll_o0_uni": nll_uni / n_trans,
            "nll_o1_kn": nll_o1_kn / n_trans,
            "nll_o1_wb": nll_o1_wb / n_trans,
            "nll_o2_kn": nll_o2_kn / n_trans,
            "nll_o2_wb": nll_o2_wb / n_trans,
            # Excess bigram gain (negative = bigrams help predict beyond unigram!)
            "nll_order_gain_kn_minus_uni": (nll_o1_kn - nll_uni) / n_trans,
            "oov_bi_rate": oov_bi / n_trans,
            "int_nll_uni": nll_int_uni,
            "int_nll_o1_kn": (nll_int_kn / n_int) if n_int > 0 else float("nan"),
            "int_oov_bi_rate": (int_oov_bi / n_int) if n_int > 0 else float("nan"),
            "oov_sign_rate": oov_signs / len(seq) if seq else 0.0,
            "rare_le2_sign_rate": rare2_signs / len(seq) if seq else 0.0,
            "rare_le5_sign_rate": rare5_signs / len(seq) if seq else 0.0,
            # Sums for transition-weighted aggregation on known/common transitions
            "known_trans_n": known_trans_n,
            "known_trans_oov_bi": known_trans_oov_bi,
            "known_trans_kn_sum": known_trans_kn,
            "known_trans_uni_sum": known_trans_uni,
            "common5_trans_n": common5_trans_n,
            "common5_trans_oov_bi": common5_trans_oov_bi,
            "common5_trans_kn_sum": common5_trans_kn,
            "common5_trans_uni_sum": common5_trans_uni,
        }
        for a in lap_alphas:
            out[f"nll_o1_lap_{a}"] = nll_lap[a] / n_trans
        return out


def aggregate_scores(score_list):
    """Aggregate inscription-level score dicts into corpus summary metrics."""
    if not score_list:
        return {}
    keys_mean = [
        "nll_o0_uni",
        "nll_o1_kn",
        "nll_o1_wb",
        "nll_o2_kn",
        "nll_o2_wb",
        "nll_order_gain_kn_minus_uni",
        "oov_bi_rate",
        "nll_o1_lap_0.01",
        "nll_o1_lap_0.05",
        "nll_o1_lap_0.1",
        "nll_o1_lap_0.5",
        "nll_o1_lap_1.0",
        "int_nll_uni",
        "int_nll_o1_kn",
        "int_oov_bi_rate",
        "oov_sign_rate",
        "rare_le2_sign_rate",
        "rare_le5_sign_rate",
    ]
    res = {}
    for k in keys_mean:
        vals = [d[k] for d in score_list if not math.isnan(d[k])]
        res[k] = float(np.mean(vals)) if vals else float("nan")

    # Token/transition-weighted rates on known-sign and common-sign internal transitions
    kn_n = sum(d["known_trans_n"] for d in score_list)
    res["known_only_int_oov_bi_rate"] = (
        sum(d["known_trans_oov_bi"] for d in score_list) / kn_n if kn_n > 0 else float("nan")
    )
    res["known_only_int_nll_kn"] = (
        sum(d["known_trans_kn_sum"] for d in score_list) / kn_n if kn_n > 0 else float("nan")
    )
    res["known_only_int_nll_gain"] = (
        (sum(d["known_trans_kn_sum"] for d in score_list) - sum(d["known_trans_uni_sum"] for d in score_list)) / kn_n
        if kn_n > 0
        else float("nan")
    )
    c5_n = sum(d["common5_trans_n"] for d in score_list)
    res["common5_only_int_oov_bi_rate"] = (
        sum(d["common5_trans_oov_bi"] for d in score_list) / c5_n if c5_n > 0 else float("nan")
    )
    res["common5_only_int_nll_kn"] = (
        sum(d["common5_trans_kn_sum"] for d in score_list) / c5_n if c5_n > 0 else float("nan")
    )
    res["common5_only_int_nll_gain"] = (
        (sum(d["common5_trans_kn_sum"] for d in score_list) - sum(d["common5_trans_uni_sum"] for d in score_list)) / c5_n
        if c5_n > 0
        else float("nan")
    )
    return res


def length_matched_bootstrap(target_scores, domestic_pool_scores, metrics_to_test, n_boot=10000, rng=None):
    """
    10,000 strict length-matched domestic bootstrap draws matching the exact length histogram
    of target_scores!
    """
    if rng is None:
        rng = np.random.default_rng(SEED)
    target_lens = Counter(d["n_signs"] for d in target_scores)
    target_agg = aggregate_scores(target_scores)

    # Group domestic pool indices by length
    pool_by_len = defaultdict(list)
    for idx, d in enumerate(domestic_pool_scores):
        pool_by_len[d["n_signs"]].append(idx)
    avail_lens = sorted(pool_by_len.keys())

    # Map each required length to exact pool (or nearest if ever absent)
    len_buckets = []
    exact_match_all = True
    for L, cnt in sorted(target_lens.items()):
        if L in pool_by_len and len(pool_by_len[L]) > 0:
            arr = np.array(pool_by_len[L], dtype=np.int32)
        else:
            exact_match_all = False
            nearest_L = min(avail_lens, key=lambda x: abs(x - L))
            arr = np.array(pool_by_len[nearest_L], dtype=np.int32)
        len_buckets.append((L, cnt, arr))

    # Vectorize all per-inscription metrics for blazing-fast 10,000 bootstrap draws!
    n_pool = len(domestic_pool_scores)
    simple_metrics = [
        m for m in metrics_to_test
        if m not in {
            "known_only_int_oov_bi_rate", "known_only_int_nll_kn", "known_only_int_nll_gain",
            "common5_only_int_oov_bi_rate", "common5_only_int_nll_kn", "common5_only_int_nll_gain",
        }
    ]
    mat = {m: np.array([d[m] for d in domestic_pool_scores], dtype=np.float64) for m in simple_metrics}

    # For ratio/weighted metrics
    kn_n_arr = np.array([d["known_trans_n"] for d in domestic_pool_scores], dtype=np.float64)
    kn_oov_arr = np.array([d["known_trans_oov_bi"] for d in domestic_pool_scores], dtype=np.float64)
    kn_kn_arr = np.array([d["known_trans_kn_sum"] for d in domestic_pool_scores], dtype=np.float64)
    kn_uni_arr = np.array([d["known_trans_uni_sum"] for d in domestic_pool_scores], dtype=np.float64)
    c5_n_arr = np.array([d["common5_trans_n"] for d in domestic_pool_scores], dtype=np.float64)
    c5_oov_arr = np.array([d["common5_trans_oov_bi"] for d in domestic_pool_scores], dtype=np.float64)
    c5_kn_arr = np.array([d["common5_trans_kn_sum"] for d in domestic_pool_scores], dtype=np.float64)
    c5_uni_arr = np.array([d["common5_trans_uni_sum"] for d in domestic_pool_scores], dtype=np.float64)

    n_target = len(target_scores)
    # Draw sample index matrix: shape (n_boot, n_target)
    sample_idx = np.empty((n_boot, n_target), dtype=np.int32)
    col_pos = 0
    for L, cnt, arr in len_buckets:
        picks = rng.integers(0, len(arr), size=(n_boot, cnt))
        sample_idx[:, col_pos : col_pos + cnt] = arr[picks]
        col_pos += cnt

    results = {
        "n_target": n_target,
        "n_domestic_pool": n_pool,
        "exact_length_histogram_match": exact_match_all,
        "length_histogram": {str(k): v for k, v in sorted(target_lens.items())},
        "n_boot": n_boot,
        "metrics": {},
    }

    def summarize_boot(m_name, obs_v, boot_vals):
        valid = boot_vals[~np.isnan(boot_vals)]
        bm = float(valid.mean())
        bs = float(valid.std(ddof=1))
        ci_lo, ci_hi = float(np.percentile(valid, 2.5)), float(np.percentile(valid, 97.5))
        z = float((obs_v - bm) / bs) if bs > 0 else 0.0
        # Higher = more surprising / less domestic-like for NLL, OOV, and order_gain (less negative = worse)
        p_high = float((1 + np.sum(valid >= obs_v)) / (len(valid) + 1))
        p_two = float(min(1.0, 2.0 * min(p_high, (1 + np.sum(valid <= obs_v)) / (len(valid) + 1))))
        return {
            "west_asia": round(obs_v, 4),
            "domestic_boot_mean": round(bm, 4),
            "domestic_boot_sd": round(bs, 4),
            "domestic_boot_ci95": [round(ci_lo, 4), round(ci_hi, 4)],
            "delta_wa_minus_dom": round(obs_v - bm, 4),
            "z_score": round(z, 2),
            "p_one_sided_higher": round(p_high, 6),
            "p_two_sided": round(p_two, 6),
        }

    for m in simple_metrics:
        boot_vals = np.nanmean(mat[m][sample_idx], axis=1)
        results["metrics"][m] = summarize_boot(m, target_agg[m], boot_vals)

    # Weighted known/common transition metrics
    kn_denom = kn_n_arr[sample_idx].sum(axis=1)
    c5_denom = c5_n_arr[sample_idx].sum(axis=1)
    weighted_map = {
        "known_only_int_oov_bi_rate": np.where(kn_denom > 0, kn_oov_arr[sample_idx].sum(axis=1) / np.maximum(kn_denom, 1), np.nan),
        "known_only_int_nll_kn": np.where(kn_denom > 0, kn_kn_arr[sample_idx].sum(axis=1) / np.maximum(kn_denom, 1), np.nan),
        "known_only_int_nll_gain": np.where(kn_denom > 0, (kn_kn_arr[sample_idx].sum(axis=1) - kn_uni_arr[sample_idx].sum(axis=1)) / np.maximum(kn_denom, 1), np.nan),
        "common5_only_int_oov_bi_rate": np.where(c5_denom > 0, c5_oov_arr[sample_idx].sum(axis=1) / np.maximum(c5_denom, 1), np.nan),
        "common5_only_int_nll_kn": np.where(c5_denom > 0, c5_kn_arr[sample_idx].sum(axis=1) / np.maximum(c5_denom, 1), np.nan),
        "common5_only_int_nll_gain": np.where(c5_denom > 0, (c5_kn_arr[sample_idx].sum(axis=1) - c5_uni_arr[sample_idx].sum(axis=1)) / np.maximum(c5_denom, 1), np.nan),
    }
    for m in metrics_to_test:
        if m in weighted_map:
            results["metrics"][m] = summarize_boot(m, target_agg[m], weighted_map[m])

    return results


def run_analysis_3(recs, rng):
    """Full re-audit of Rao et al. (PNAS 2009) — the 42 West Asian foreign seals."""
    wa_all = [r for r in recs if r["macro_region"] == "WEST_ASIA_FOREIGN"]
    dom_all = [r for r in recs if r["macro_region"] != "WEST_ASIA_FOREIGN"]

    # Global sign vocabulary size across corpus (+1 for EOS, +1 for UNK)
    all_signs = set(x for r in recs for x in r["clean_signs_rl"])
    V_global = len(all_signs) + 2

    # --- 3A. Complete descriptive inventory of all 42 West Asian records ---
    wa_inventory = {
        "total_records": len(wa_all),
        "by_region": dict(Counter(r["region"] for r in wa_all)),
        "by_type": dict(Counter(r["type"] for r in wa_all)),
        "by_region_x_type": {
            reg: dict(Counter(r["type"] for r in wa_all if r["region"] == reg))
            for reg in ["Persian Gulf", "Mesopotamia", "Iranian Plateau", "Central Asia"]
        },
        "n_strict_complete_all_len": sum(1 for r in wa_all if r["is_strict_complete"]),
        "n_len_ge2": sum(1 for r in wa_all if len(r["clean_signs_rl"]) >= 2),
        "n_strict_complete_len_ge2": sum(
            1 for r in wa_all if r["is_strict_complete"] and len(r["clean_signs_rl"]) >= 2
        ),
        "n_unique_global_all_len": sum(1 for r in wa_all if r["is_unique_global"]),
        "n_unique_global_len_ge2": sum(
            1 for r in wa_all if r["is_unique_global"] and len(r["clean_signs_rl"]) >= 2
        ),
        "jar_740_terminal_rates_len_ge2": {},
    }

    # Jar '740' terminal rate comparison: Domestic SEAL:S vs WA SEAL:S vs WA SEAL:C
    dom_seals_sc = [
        r for r in dom_all
        if r["type"] == "SEAL:S" and r["is_strict_complete"] and r["is_unique_global"] and len(r["clean_signs_rl"]) >= 2
    ]
    wa_ge2 = [r for r in wa_all if len(r["clean_signs_rl"]) >= 2]
    wa_sc_ge2 = [r for r in wa_ge2 if r["is_strict_complete"]]
    wa_seal_c = [r for r in wa_ge2 if r["type"] == "SEAL:C"]
    wa_seal_s = [r for r in wa_ge2 if r["type"] == "SEAL:S"]

    def jar_rate(lst):
        n = len(lst)
        if n == 0:
            return {"n": 0, "final_740": 0, "rate": 0.0, "contains_740": 0, "contains_rate": 0.0}
        f740 = sum(1 for r in lst if r["clean_signs_rl"][-1] == JAR)
        c740 = sum(1 for r in lst if JAR in r["clean_signs_rl"])
        return {
            "n": n,
            "final_740": f740,
            "rate": round(f740 / n, 4),
            "contains_740": c740,
            "contains_rate": round(c740 / n, 4),
        }

    wa_inventory["jar_740_terminal_rates_len_ge2"] = {
        "domestic_SEAL_S_unique_global_sc": jar_rate(dom_seals_sc),
        "west_asia_all_ge2": jar_rate(wa_ge2),
        "west_asia_strict_complete_ge2": jar_rate(wa_sc_ge2),
        "west_asia_SEAL_C_circular_ge2": jar_rate(wa_seal_c),
        "west_asia_SEAL_S_square_ge2": jar_rate(wa_seal_s),
    }

    # --- 3B. 5-Fold Out-of-Sample Domestic Evaluation & Equal-Size Fold-Averaged WA Evaluation ---
    # We run TWO training regimes:
    #   Regime 1 (PRIMARY — Deduplicated): Train on domestic `unique_global` strict-complete len>=2
    #   Regime 2 (RAW/FULL — Rao-style all domestic strict-complete len>=2, plus ALL domestic len>=2)
    def run_lm_regime(dom_train_recs, dom_eval_all_sc_recs, regime_label):
        """
        5-fold CV over domestic records (grouped by unique sign-sequence so identical mold duplicates
        NEVER leak across train/val folds!).
        Evaluates:
          - Every domestic record strictly out-of-sample (from the fold where its sign-sequence was held out!)
          - Every West Asian record averaged across the EXACT same 5 fold models (identical 80% training size!)
            AND also on the 100% domestic model as a cross-check.
        """
        # Group training records by exact clean_signs_rl tuple so no duplicate sequence leaks across folds
        seq_groups = sorted(set(tuple(r["clean_signs_rl"]) for r in dom_train_recs))
        rng_local = np.random.default_rng(SEED + 31)
        perm_g = rng_local.permutation(len(seq_groups))
        fold_of_seq = {}
        for fi, idxs in enumerate(np.array_split(perm_g, 5)):
            for idx in idxs:
                fold_of_seq[seq_groups[idx]] = fi

        # Build 5 fold models
        fold_models = []
        for fi in range(5):
            tr_seqs = [
                r["clean_signs_rl"]
                for r in dom_train_recs
                if fold_of_seq[tuple(r["clean_signs_rl"])] != fi
            ]
            fold_models.append(MarkovScorer(tr_seqs, V_global))

        full_model = MarkovScorer([r["clean_signs_rl"] for r in dom_train_recs], V_global)

        # Score domestic eval records strictly out-of-sample
        dom_scored = []
        for r in dom_eval_all_sc_recs:
            t = tuple(r["clean_signs_rl"])
            if t in fold_of_seq:
                sc = fold_models[fold_of_seq[t]].score_sequence(r["clean_signs_rl"])
            else:
                # If a record's sequence wasn't in dom_train_recs, average across all 5 fold models
                fscs = [m.score_sequence(r["clean_signs_rl"]) for m in fold_models]
                sc = {k: float(np.mean([d[k] for d in fscs])) for k in fscs[0]}
                sc["n_signs"] = len(r["clean_signs_rl"])
            sc["id"] = r["id"]
            sc["type"] = r["type"]
            sc["is_unique_global"] = r["is_unique_global"]
            sc["is_strict_complete"] = r["is_strict_complete"]
            dom_scored.append(sc)

        # Score West Asian records (fold-averaged across the exact 5 fold models for exact N_train parity!)
        wa_scored_cv = []
        wa_scored_full = []
        for r in wa_all:
            if len(r["clean_signs_rl"]) == 0:
                continue
            fscs = [m.score_sequence(r["clean_signs_rl"]) for m in fold_models]
            sc_cv = {}
            for k in fscs[0]:
                vals = [d[k] for d in fscs if not (isinstance(d[k], float) and math.isnan(d[k]))]
                sc_cv[k] = float(np.mean(vals)) if vals else float("nan")
            sc_cv["n_signs"] = len(r["clean_signs_rl"])
            sc_cv["id"] = r["id"]
            sc_cv["region"] = r["region"]
            sc_cv["site"] = r["site"]
            sc_cv["type"] = r["type"]
            sc_cv["is_strict_complete"] = r["is_strict_complete"]
            sc_cv["is_unique_global"] = r["is_unique_global"]
            sc_cv["clean_signs_rl"] = r["clean_signs_rl"]
            wa_scored_cv.append(sc_cv)

            sc_f = full_model.score_sequence(r["clean_signs_rl"])
            sc_f["n_signs"] = len(r["clean_signs_rl"])
            sc_f["id"] = r["id"]
            sc_f["region"] = r["region"]
            sc_f["type"] = r["type"]
            sc_f["is_strict_complete"] = r["is_strict_complete"]
            wa_scored_full.append(sc_f)

        # Define the 3 domestic bootstrap control pools (all len >= 2, strict-complete)
        pool_all_dom = [d for d in dom_scored if d["n_signs"] >= 2]
        pool_seal_any = [d for d in dom_scored if d["n_signs"] >= 2 and d["type"].startswith("SEAL")]
        pool_seal_s = [d for d in dom_scored if d["n_signs"] >= 2 and d["type"] == "SEAL:S"]
        pool_ug_dom = [d for d in dom_scored if d["n_signs"] >= 2 and d["is_unique_global"]]

        metrics_full = [
            "nll_o0_uni",
            "nll_o1_kn",
            "nll_o1_wb",
            "nll_o2_kn",
            "nll_o2_wb",
            "nll_order_gain_kn_minus_uni",
            "oov_bi_rate",
            "nll_o1_lap_0.01",
            "nll_o1_lap_0.05",
            "nll_o1_lap_0.1",
            "nll_o1_lap_0.5",
            "nll_o1_lap_1.0",
            "int_nll_uni",
            "int_nll_o1_kn",
            "int_oov_bi_rate",
            "oov_sign_rate",
            "rare_le2_sign_rate",
            "rare_le5_sign_rate",
            "known_only_int_oov_bi_rate",
            "known_only_int_nll_kn",
            "known_only_int_nll_gain",
            "common5_only_int_oov_bi_rate",
            "common5_only_int_nll_kn",
            "common5_only_int_nll_gain",
        ]
        metrics_compact = [
            "nll_o0_uni",
            "nll_o1_kn",
            "nll_o1_wb",
            "nll_o2_kn",
            "nll_order_gain_kn_minus_uni",
            "oov_bi_rate",
            "int_nll_o1_kn",
            "int_oov_bi_rate",
            "oov_sign_rate",
            "rare_le5_sign_rate",
            "known_only_int_oov_bi_rate",
            "known_only_int_nll_kn",
            "common5_only_int_oov_bi_rate",
            "common5_only_int_nll_kn",
        ]

        wa_ge2_cv = [d for d in wa_scored_cv if d["n_signs"] >= 2]
        wa_sc_ge2_cv = [d for d in wa_ge2_cv if d["is_strict_complete"]]
        wa_sc_all_cv = [d for d in wa_scored_cv if d["is_strict_complete"]]  # 24 records (includes 1 len==1)

        # Primary 10,000-draw bootstrap comparisons for ALL 36 len>=2 and 23 strict-complete len>=2
        comparisons = {
            "WA_all_36_ge2__vs__dom_all": length_matched_bootstrap(wa_ge2_cv, pool_all_dom, metrics_full, 10000, rng),
            "WA_all_36_ge2__vs__dom_SEAL_only": length_matched_bootstrap(wa_ge2_cv, pool_seal_any, metrics_full, 10000, rng),
            "WA_all_36_ge2__vs__dom_SEAL_S_only": length_matched_bootstrap(wa_ge2_cv, pool_seal_s, metrics_full, 10000, rng),
            "WA_all_36_ge2__vs__dom_unique_global": length_matched_bootstrap(wa_ge2_cv, pool_ug_dom, metrics_full, 10000, rng),
            "WA_strict_complete_23_ge2__vs__dom_all": length_matched_bootstrap(wa_sc_ge2_cv, pool_all_dom, metrics_full, 10000, rng),
            "WA_strict_complete_23_ge2__vs__dom_SEAL_only": length_matched_bootstrap(wa_sc_ge2_cv, pool_seal_any, metrics_full, 10000, rng),
            "WA_strict_complete_23_ge2__vs__dom_unique_global": length_matched_bootstrap(wa_sc_ge2_cv, pool_ug_dom, metrics_full, 10000, rng),
        }

        # Regional breakdowns (vs unique_global domestic AND SEAL-only domestic)
        by_region_boot = {}
        for reg in ["Persian Gulf", "Mesopotamia", "Iranian Plateau", "Central Asia"]:
            sub_r = [d for d in wa_ge2_cv if d["region"] == reg]
            by_region_boot[reg] = {
                "n": len(sub_r),
                "vs_dom_unique_global": length_matched_bootstrap(sub_r, pool_ug_dom, metrics_compact, 10000, rng),
                "vs_dom_SEAL_only": length_matched_bootstrap(sub_r, pool_seal_any, metrics_compact, 10000, rng),
            }

        # Seal shape breakdown: Circular Gulf SEAL:C vs Square Indus-style SEAL:S!
        by_shape_boot = {}
        for shp, label_s in [("SEAL:C", "Circular_Gulf_SEAL_C"), ("SEAL:S", "Square_Indus_SEAL_S")]:
            sub_s = [d for d in wa_ge2_cv if d["type"] == shp]
            by_shape_boot[label_s] = {
                "n": len(sub_s),
                "vs_dom_unique_global": length_matched_bootstrap(sub_s, pool_ug_dom, metrics_compact, 10000, rng),
                "vs_dom_SEAL_only": length_matched_bootstrap(sub_s, pool_seal_any, metrics_compact, 10000, rng),
            }
            # Direct permutation test between WA SEAL:C and WA SEAL:S on NLL_o1_kn
        c_nlls = np.array([d["nll_o1_kn"] for d in wa_ge2_cv if d["type"] == "SEAL:C"])
        s_nlls = np.array([d["nll_o1_kn"] for d in wa_ge2_cv if d["type"] == "SEAL:S"])
        u_stat, u_p = stats.mannwhitneyu(c_nlls, s_nlls, alternative="two-sided")
        by_shape_boot["SEAL_C_vs_SEAL_S_direct_test"] = {
            "SEAL_C_n": len(c_nlls),
            "SEAL_C_mean_nll_o1_kn": round(float(c_nlls.mean()), 4),
            "SEAL_S_n": len(s_nlls),
            "SEAL_S_mean_nll_o1_kn": round(float(s_nlls.mean()), 4),
            "delta_C_minus_S": round(float(c_nlls.mean() - s_nlls.mean()), 4),
            "mann_whitney_u": float(u_stat),
            "p_value_two_sided": round(float(u_p), 6),
        }

        # 100%-trained domestic cross-check (to confirm fold-averaging vs 100% training gives identical conclusions)
        wa_ge2_full_agg = aggregate_scores([d for d in wa_scored_full if d["n_signs"] >= 2])
        wa_sc_full_agg = aggregate_scores([d for d in wa_scored_full if d["is_strict_complete"] and d["n_signs"] >= 2])

        # Also check all 24 strict-complete (including len==1) on full-corpus boundary transitions
        wa_24_sc_nll = float(np.mean([d["nll_o1_kn"] for d in wa_sc_all_cv]))

        # Per-record table for all 42 WA records
        wa_table = []
        cv_map = {d["id"]: d for d in wa_scored_cv}
        for r in wa_all:
            d = cv_map.get(r["id"])
            row = {
                "id": r["id"],
                "cisi": r["cisi"],
                "region": r["region"],
                "site": r["site"],
                "type": r["type"],
                "is_strict_complete": r["is_strict_complete"],
                "is_unique_global": r["is_unique_global"],
                "len": len(r["clean_signs_rl"]),
                "clean_signs_rl": r["clean_signs_rl"],
            }
            if d is not None:
                row.update({
                    "nll_o0_uni": round(d["nll_o0_uni"], 3),
                    "nll_o1_kn": round(d["nll_o1_kn"], 3),
                    "nll_o1_wb": round(d["nll_o1_wb"], 3),
                    "nll_o2_kn": round(d["nll_o2_kn"], 3),
                    "oov_bi_rate": round(d["oov_bi_rate"], 3),
                    "oov_sign_rate": round(d["oov_sign_rate"], 3),
                    "rare_le5_sign_rate": round(d["rare_le5_sign_rate"], 3),
                    "known_only_int_oov_bi": (
                        round(d["known_trans_oov_bi"] / d["known_trans_n"], 3)
                        if d["known_trans_n"] > 0
                        else None
                    ),
                })
            wa_table.append(row)

        return {
            "regime_label": regime_label,
            "n_domestic_train_total": len(dom_train_recs),
            "n_domestic_eval_pool": len(dom_eval_all_sc_recs),
            "kn_discount_D_bi_full": round(full_model.D_bi, 4),
            "kn_discount_D_tri_full": round(full_model.D_tri, 4),
            "wa_24_strict_complete_including_len1_mean_nll_o1_kn": round(wa_24_sc_nll, 4),
            "wa_100pct_domestic_train_crosscheck": {
                "wa_36_ge2_nll_o1_kn": round(wa_ge2_full_agg["nll_o1_kn"], 4),
                "wa_36_ge2_oov_bi_rate": round(wa_ge2_full_agg["oov_bi_rate"], 4),
                "wa_23_sc_ge2_nll_o1_kn": round(wa_sc_full_agg["nll_o1_kn"], 4),
                "wa_23_sc_ge2_oov_bi_rate": round(wa_sc_full_agg["oov_bi_rate"], 4),
            },
            "bootstrap_comparisons_10000": comparisons,
            "by_region_bootstrap_10000": by_region_boot,
            "by_seal_shape_bootstrap_10000": by_shape_boot,
            "per_record_audit_42": wa_table,
        }

    # Domestic pools:
    # Eval pool for all strict-complete domestic len>=2 (for all-domestic, SEAL-only, and unique_global bootstraps)
    dom_sc_ge2_all = [
        r for r in dom_all if r["is_strict_complete"] and len(r["clean_signs_rl"]) >= 2
    ]
    dom_sc_ge2_ug = [r for r in dom_sc_ge2_all if r["is_unique_global"]]
    dom_all_ge2 = [r for r in dom_all if len(r["clean_signs_rl"]) >= 2]

    # Regime 1 (PRIMARY): Trained strictly on deduplicated unique_global strict-complete domestic
    res_ug = run_lm_regime(dom_sc_ge2_ug, dom_sc_ge2_all, "PRIMARY_trained_on_domestic_unique_global_sc_ge2")

    # Regime 2 (SENSITIVITY): Trained on ALL domestic len>=2 (including fragments & duplicates, closer to Rao 2009)
    res_raw = run_lm_regime(dom_all_ge2, dom_sc_ge2_all, "SENSITIVITY_trained_on_ALL_domestic_len_ge2")

    # Also inspect domestic vs WA sign-frequency overlap directly (which WA signs are OOV or uniquely Gulf?)
    dom_sign_counts = Counter(x for r in dom_all_ge2 for x in r["clean_signs_rl"])
    wa_sign_counts = Counter(x for r in wa_ge2 for x in r["clean_signs_rl"])
    oov_wa_signs = [
        {"sign": sg, "wa_count": cnt, "dom_count": 0}
        for sg, cnt in wa_sign_counts.most_common()
        if dom_sign_counts[sg] == 0
    ]
    # Signs heavily enriched in West Asia vs Domestic (Fisher exact on token/inscription level)
    wa_reg_fisher = []
    n_wa = len(wa_ge2)
    n_dom = len(dom_sc_ge2_ug)
    dom_pres = Counter(x for r in dom_sc_ge2_ug for x in set(r["clean_signs_rl"]))
    wa_pres = Counter(x for r in wa_ge2 for x in set(r["clean_signs_rl"]))
    pvals_wa = []
    for sg, a in wa_pres.items():
        if a >= 3:
            b = n_wa - a
            c = dom_pres[sg]
            d = n_dom - c
            odds, p = stats.fisher_exact([[a, b], [c, d]], alternative="greater")
            wa_reg_fisher.append({
                "sign": sg,
                "wa_inscriptions": a,
                "wa_rate": round(a / n_wa, 4),
                "dom_ug_inscriptions": c,
                "dom_ug_rate": round(c / n_dom, 4),
                "odds_ratio": round(float(odds), 2) if math.isfinite(odds) else "inf",
                "p_value": float(p),
            })
            pvals_wa.append(float(p))
    qvals_wa = bh_fdr(pvals_wa)
    for row, q in zip(wa_reg_fisher, qvals_wa):
        row["q_value_bh"] = round(q, 6)
        row["p_value"] = round(row["p_value"], 6)
    wa_reg_fisher.sort(key=lambda x: x["p_value"])

    return {
        "west_asia_inventory_42": wa_inventory,
        "oov_signs_in_west_asia": oov_wa_signs,
        "signs_enriched_in_west_asia_vs_domestic_ug": wa_reg_fisher[:15],
        "regime_primary_unique_global_train": res_ug,
        "regime_sensitivity_all_domestic_train": {
            # omit redundant 42-row table in sensitivity to keep JSON crisp
            k: v for k, v in res_raw.items() if k != "per_record_audit_42"
        },
    }


# ---------------------------------------------------------------------------
# Main Execution
# ---------------------------------------------------------------------------
def main():
    t0 = time.time()
    rng = np.random.default_rng(SEED)

    with open(INPUT_PATH, "r", encoding="utf-8") as f:
        corpus = json.load(f)
    recs = corpus["records"]
    print(f"Loaded {len(recs)} ICIT records in {time.time() - t0:.2f}s.")

    # --- ANALYSIS 1 ---
    t1 = time.time()
    ug_sc_ge2 = [
        r for r in recs
        if r["is_unique_global"] and r["is_strict_complete"] and len(r["clean_signs_rl"]) >= 2
    ]
    seals_ust_sc_ge2 = [
        r for r in recs
        if r["type"] == "SEAL:S" and r["is_unique_site_type"]
        and r["is_strict_complete"] and len(r["clean_signs_rl"]) >= 2
    ]
    seals_ug_sc_ge2 = [
        r for r in recs
        if r["type"] == "SEAL:S" and r["is_unique_global"]
        and r["is_strict_complete"] and len(r["clean_signs_rl"]) >= 2
    ]
    print(
        f"[Analysis 1] Running on unique_global (n={len(ug_sc_ge2)}), "
        f"SEAL:S unique_site_type (n={len(seals_ust_sc_ge2)}), "
        f"SEAL:S unique_global (n={len(seals_ug_sc_ge2)})..."
    )
    a1_primary = run_analysis_1_subset(ug_sc_ge2, "unique_global_sc_ge2", rng)
    a1_seals_ust = run_analysis_1_subset(seals_ust_sc_ge2, "SEAL_S_unique_site_type_sc_ge2", rng)
    a1_seals_ug = run_analysis_1_subset(seals_ug_sc_ge2, "SEAL_S_unique_global_sc_ge2", rng)
    print(f"[Analysis 1] Done in {time.time() - t1:.2f}s.")

    # --- ANALYSIS 2 ---
    t2 = time.time()
    print("[Analysis 2] Running spatio-temporal dialect & chronological drift (5,000-trial perm JSD)...")
    a2 = run_analysis_2(recs, rng)
    print(f"[Analysis 2] Done in {time.time() - t2:.2f}s.")

    # --- ANALYSIS 3 ---
    t3 = time.time()
    print("[Analysis 3] Re-auditing 42 West Asian foreign seals (10,000-draw length-matched bootstraps)...")
    a3 = run_analysis_3(recs, rng)
    print(f"[Analysis 3] Done in {time.time() - t3:.2f}s.")

    output = {
        "metadata": {
            "specialist": "Specialist 2: Internal Grammar, Suffix/Prefix Typology, Regional Dialects & West Asian Re-Audit",
            "canonical_order": "clean_signs_rl (reading order: start -> terminal Jar '740')",
            "random_seed": SEED,
            "runtime_seconds": round(time.time() - t0, 2),
        },
        "analysis_1_morphology_and_typology": {
            "primary_unique_global_n2082": a1_primary,
            "sensitivity_SEAL_S_unique_site_type_n1210": a1_seals_ust,
            "sensitivity_SEAL_S_unique_global_n1119": a1_seals_ug,
            "typological_interpretation_note": (
                "Indus exhibits extreme right-edge (reading-terminal) compression (H_final << H_initial) "
                "and asymmetric stem-sharing suffix productivity. In linguistic typology, this matches "
                "strictly suffixing agglutinative languages (such as Dravidian) far more closely than "
                "prefixing/infixing Munda or mixed prefix+suffix Indo-Aryan. HOWEVER, check the "
                "no-740 sensitivity test: if final compression is dominated by Jar '740' alone vs "
                "persisting across other terminal signs, high final lock is ALSO compatible with "
                "administrative/seal title-terminator or genitive-owner markers on standardized seal formulas."
            ),
        },
        "analysis_2_spatiotemporal_dialects": a2,
        "analysis_3_west_asia_rao2009_reaudit": a3,
    }

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)
    print(f"Saved complete results to {OUTPUT_PATH} (total runtime {time.time() - t0:.2f}s).")


if __name__ == "__main__":
    main()
