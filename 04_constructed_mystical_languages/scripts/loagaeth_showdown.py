import json, math, os, re, random
from collections import Counter
import numpy as np

BASE = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\enochian_work"
CORPUS = json.load(open(os.path.join(BASE, "enochian_corpus.json"), encoding="utf-8"))
LOAG = json.load(open(os.path.join(BASE, "loagaeth_parsed.json"), encoding="utf-8"))
DEE_ENG = open(os.path.join(BASE, "dee_1584_english.txt"), encoding="utf-8").read().split()
OUT_PATH = os.path.join(BASE, "loagaeth_showdown_report.json")


def clean_alpha(s):
    return re.sub(r"[^a-z]", "", (s or "").lower())


def char_ngram_dist(strings, n=2):
    cnt = Counter()
    for s in strings:
        s = clean_alpha(s)
        if len(s) < n:
            continue
        for i in range(len(s) - n + 1):
            cnt[s[i:i+n]] += 1
    tot = sum(cnt.values()) + 1e-12
    return {k: v / tot for k, v in cnt.items()}, cnt


def jsd(p, q):
    """Jensen-Shannon divergence in bits (0 = identical, 1 = completely disjoint)."""
    keys = set(p) | set(q)
    m = {k: 0.5 * (p.get(k, 0.0) + q.get(k, 0.0)) for k in keys}
    def kl(a, b):
        return sum(v * math.log2(v / b[k]) for k, v in a.items() if v > 0 and b.get(k, 0) > 0)
    return round(0.5 * kl(p, m) + 0.5 * kl(q, m), 5)


def bigram_perplexity(train_strings, test_strings):
    """Laplace-smoothed character bigram perplexity of test_strings under train_strings LM."""
    alpha = "abcdefghijklmnopqrstuvwxyz"
    bi = Counter()
    uni = Counter()
    for s in train_strings:
        s = "^" + clean_alpha(s) + "$"
        for i in range(len(s) - 1):
            bi[(s[i], s[i+1])] += 1
            uni[s[i]] += 1
    V = 28
    logp = 0.0
    n_ev = 0
    for s in test_strings:
        s = "^" + clean_alpha(s) + "$"
        for i in range(len(s) - 1):
            p = (bi[(s[i], s[i+1])] + 0.5) / (uni[s[i]] + 0.5 * V)
            logp -= math.log2(p)
            n_ev += 1
    return round(2.0 ** (logp / max(1, n_ev)), 3)


def spatial_2d_priming(tables, n_perm=300):
    """
    Measure Horizontal (r,c)->(r,c+1), Vertical (r,c)->(r+1,c), and Diagonal (r,c)->(r+1,c+1)
    exact-cell & first-letter repetition rates inside the 49x49 Loagaeth tables vs N=300 2D permutations.
    """
    rng = random.Random(77)
    h_obs_list, v_obs_list, d_obs_list = [], [], []
    h_z_list, v_z_list, d_z_list = [], [], []
    table_details = []

    # Also test row-level character bigram entropy vs column-level character bigram entropy!
    row_h2s, col_h2s = [], []

    for t in tables:
        grid = [[clean_alpha(c) for c in row] for row in t["grid"]]
        # Keep only rectangular core (rows with >= mode_cols - 2 cells)
        mc = t["mode_cols"]
        rect = [r[:mc] for r in grid if len(r) >= mc]
        if len(rect) < 20 or mc < 20:
            continue
        R, C = len(rect), mc

        # Row-stream vs Col-stream H2 conditional entropy (on single-letter tables, real horizontal text has LOWER H2 along rows than down columns!)
        row_strs = ["".join(row) for row in rect]
        col_strs = ["".join(rect[r][c] for r in range(R)) for c in range(C)]
        def stream_h2(strs):
            c1, c2 = Counter(), Counter()
            for s in strs:
                for i in range(len(s)):
                    c1[s[i]] += 1
                    if i + 1 < len(s):
                        c2[s[i:i+2]] += 1
            t1, t2 = sum(c1.values()), sum(c2.values())
            if t1 < 10 or t2 < 10: return 4.5
            h1 = -sum((v/t1)*math.log2(v/t1) for v in c1.values())
            h2j = -sum((v/t2)*math.log2(v/t2) for v in c2.values())
            return h2j - h1
        rh2 = stream_h2(row_strs)
        ch2 = stream_h2(col_strs)
        row_h2s.append(rh2)
        col_h2s.append(ch2)

        # Adjacency match rates (first char match, exact cell match)
        def adj_rates(mat):
            hm = sum(1 for r in range(R) for c in range(C - 1) if mat[r][c] and mat[r][c] == mat[r][c+1]) / (R * (C - 1))
            vm = sum(1 for r in range(R - 1) for c in range(C) if mat[r][c] and mat[r][c] == mat[r+1][c]) / ((R - 1) * C)
            dm = sum(1 for r in range(R - 1) for c in range(C - 1) if mat[r][c] and mat[r][c] == mat[r+1][c+1]) / ((R - 1) * (C - 1))
            return hm, vm, dm

        obs_h, obs_v, obs_d = adj_rates(rect)
        # Fast vectorized-ish flat shuffle permutation (exact marginal preservation!)
        flat = [rect[r][c] for r in range(R) for c in range(C)]
        ph, pv, pd = [], [], []
        for _ in range(n_perm):
            rng.shuffle(flat)
            # Reconstruct slices quickly
            hm = sum(1 for r in range(R) for c in range(C - 1) if flat[r*C+c] and flat[r*C+c] == flat[r*C+c+1]) / (R * (C - 1))
            vm = sum(1 for r in range(R - 1) for c in range(C) if flat[r*C+c] and flat[r*C+c] == flat[(r+1)*C+c]) / ((R - 1) * C)
            dm = sum(1 for r in range(R - 1) for c in range(C - 1) if flat[r*C+c] and flat[r*C+c] == flat[(r+1)*C+c+1]) / ((R - 1) * (C - 1))
            ph.append(hm); pv.append(vm); pd.append(dm)

        zh = (obs_h - np.mean(ph)) / (np.std(ph) + 1e-9)
        zv = (obs_v - np.mean(pv)) / (np.std(pv) + 1e-9)
        zd = (obs_d - np.mean(pd)) / (np.std(pd) + 1e-9)
        h_obs_list.append(obs_h); v_obs_list.append(obs_v); d_obs_list.append(obs_d)
        h_z_list.append(float(zh)); v_z_list.append(float(zv)); d_z_list.append(float(zd))
        table_details.append({
            "label": t["label"], "R": R, "C": C, "mean_cell_len": round(t["n_chars"]/max(1,t["n_cells"]), 2),
            "row_H2": round(rh2, 3), "col_H2": round(ch2, 3), "row_minus_col_H2": round(rh2 - ch2, 3),
            "z_horiz": round(float(zh), 2), "z_vert": round(float(zv), 2), "z_diag": round(float(zd), 2),
        })

    return {
        "n_rect_tables_tested": len(table_details),
        "mean_row_H2": round(float(np.mean(row_h2s)), 4),
        "mean_col_H2": round(float(np.mean(col_h2s)), 4),
        "row_lower_than_col_count": f"{sum(1 for r,c in zip(row_h2s, col_h2s) if r < c)}/{len(row_h2s)}",
        "mean_z_horizontal_repeat": round(float(np.mean(h_z_list)), 2),
        "mean_z_vertical_repeat": round(float(np.mean(v_z_list)), 2),
        "mean_z_diagonal_repeat": round(float(np.mean(d_z_list)), 2),
        "max_z_horiz": round(max(h_z_list), 2) if h_z_list else 0,
        "max_z_vert": round(max(v_z_list), 2) if v_z_list else 0,
        "tables": table_details,
    }


def run():
    calls = CORPUS["calls"]
    call_toks = [t for c in calls for t in c["tokens"]]
    call_uniq = set(call_toks)
    dee_toks = DEE_ENG[:15000]

    # Classify Loagaeth tables: single-letter grids vs multi-letter word grids!
    single_tables = []
    word_tables = []
    for t in LOAG["tables"]:
        avg_len = t["n_chars"] / max(1, t["n_cells"])
        if avg_len < 1.5:
            single_tables.append(t)
        else:
            word_tables.append(t)

    # Extract streams
    loag_single_rows = ["".join(clean_alpha(c) for c in row) for t in single_tables for row in t["grid"]]
    loag_word_cells = [clean_alpha(c) for t in word_tables for row in t["grid"] for c in row if len(clean_alpha(c)) >= 2]
    loag_all_rows = ["".join(clean_alpha(c) for c in row) for t in LOAG["tables"] for row in t["grid"]]

    # 1. Vocabulary overlap (on word tables & dictionary)
    loag_word_uniq = set(loag_word_cells)
    dict_uniq = set(v["norm"] for v in CORPUS["dictionary"].values() if len(v["norm"]) >= 3)
    call_uniq3 = set(w for w in call_uniq if len(w) >= 3)
    loag_uniq3 = set(w for w in loag_word_uniq if len(w) >= 3)
    overlap_calls = sorted(call_uniq3 & loag_uniq3)
    jaccard_calls = round(len(overlap_calls) / max(1, len(call_uniq3 | loag_uniq3)), 4)

    # Also check how many Call words (>=4 chars) appear as substrings inside Loagaeth rows!
    big_row_blob = " ".join(loag_all_rows)
    call_ge4 = sorted(w for w in call_uniq if len(w) >= 4)
    substr_hits = [w for w in call_ge4 if w in big_row_blob]
    # Permutation control: shuffle characters inside each Loagaeth row and count how many Call words (>=4 chars) appear by pure chance!
    rng = random.Random(99)
    null_hits = []
    for _ in range(50):
        shuf_rows = []
        for r in loag_all_rows:
            lst = list(r)
            rng.shuffle(lst)
            shuf_rows.append("".join(lst))
        sb = " ".join(shuf_rows)
        null_hits.append(sum(1 for w in call_ge4 if w in sb))
    z_substr = round((len(substr_hits) - float(np.mean(null_hits))) / (float(np.std(null_hits)) + 1e-9), 2)

    # 2. Unigram & Bigram JSD + Perplexity showdown
    p1_calls, _ = char_ngram_dist(call_toks, 1)
    p2_calls, _ = char_ngram_dist(call_toks, 2)
    p1_calls_A, _ = char_ngram_dist(call_toks[:len(call_toks)//2], 1)
    p2_calls_A, _ = char_ngram_dist(call_toks[:len(call_toks)//2], 2)
    p1_calls_B, _ = char_ngram_dist(call_toks[len(call_toks)//2:], 1)
    p2_calls_B, _ = char_ngram_dist(call_toks[len(call_toks)//2:], 2)

    p1_loag_s, _ = char_ngram_dist(loag_single_rows, 1)
    p2_loag_s, _ = char_ngram_dist(loag_single_rows, 2)
    p1_loag_w, _ = char_ngram_dist(loag_word_cells, 1)
    p2_loag_w, _ = char_ngram_dist(loag_word_cells, 2)
    p1_dee, _ = char_ngram_dist(dee_toks, 1)
    p2_dee, _ = char_ngram_dist(dee_toks, 2)

    jsd_matrix = {
        "Calls_splitHalf_baseline": {"JSD_1gram": jsd(p1_calls_A, p1_calls_B), "JSD_2gram": jsd(p2_calls_A, p2_calls_B)},
        "Calls_vs_Loagaeth_SingleLetterTables": {"JSD_1gram": jsd(p1_calls, p1_loag_s), "JSD_2gram": jsd(p2_calls, p2_loag_s)},
        "Calls_vs_Loagaeth_WordTables": {"JSD_1gram": jsd(p1_calls, p1_loag_w), "JSD_2gram": jsd(p2_calls, p2_loag_w)},
        "Loagaeth_Single_vs_WordTables": {"JSD_1gram": jsd(p1_loag_s, p1_loag_w), "JSD_2gram": jsd(p2_loag_s, p2_loag_w)},
        "Calls_vs_Dee1584English": {"JSD_1gram": jsd(p1_calls, p1_dee), "JSD_2gram": jsd(p2_calls, p2_dee)},
        "Loagaeth_Single_vs_Dee1584English": {"JSD_1gram": jsd(p1_loag_s, p1_dee), "JSD_2gram": jsd(p2_loag_s, p2_dee)},
    }

    ppl = {
        "Calls_on_Calls_splitHalf": bigram_perplexity(call_toks[:len(call_toks)//2], call_toks[len(call_toks)//2:]),
        "Calls_LM_on_Loagaeth_WordTables": bigram_perplexity(call_toks, loag_word_cells[:3000]),
        "Calls_LM_on_Dee1584English": bigram_perplexity(call_toks, dee_toks[:3000]),
        "Dee1584English_LM_on_Calls": bigram_perplexity(dee_toks, call_toks),
        "Dee1584English_LM_on_Loagaeth_WordTables": bigram_perplexity(dee_toks, loag_word_cells[:3000]),
    }

    # 3. 2D Spatial Priming & Row-vs-Column Entropy across ALL rectangular Loagaeth tables
    spatial = spatial_2d_priming(LOAG["tables"], n_perm=250)

    rep = {
        "loagaeth_structure": {
            "total_tables": len(LOAG["tables"]),
            "single_letter_tables": len(single_tables),
            "multi_letter_word_tables": len(word_tables),
            "word_table_labels": [t["label"] for t in word_tables],
            "total_word_cells": len(loag_word_cells),
            "unique_word_cells": len(loag_word_uniq),
        },
        "vocab_overlap": {
            "calls_uniq_ge3": len(call_uniq3),
            "loagaeth_word_uniq_ge3": len(loag_uniq3),
            "exact_overlap_count": len(overlap_calls),
            "jaccard": jaccard_calls,
            "overlap_samples": overlap_calls[:25],
            "call_ge4_substring_in_loagaeth_rows": len(substr_hits),
            "null_shuf_mean": round(float(np.mean(null_hits)), 1),
            "null_shuf_sd": round(float(np.std(null_hits)), 1),
            "z_substring_enrichment": z_substr,
            "substring_samples": substr_hits[:25],
        },
        "jsd_showdown": jsd_matrix,
        "perplexity_showdown": ppl,
        "spatial_2d_priming": spatial,
    }
    json.dump(rep, open(OUT_PATH, "w", encoding="utf-8"), indent=2)

    print("=== WORKSTREAM 4: LIBER LOAGAETH (1583) vs 48 CALLS (1584) SHOWDOWN ===")
    print(f"Loagaeth Table Split: {len(single_tables)} single-letter grids | {len(word_tables)} multi-letter word grids ({len(loag_word_cells)} word cells, {len(loag_word_uniq)} unique)")
    print(f"Exact Vocab Overlap (>=3 chars): {len(overlap_calls)} shared words (Jaccard={jaccard_calls:.4f}) | samples={overlap_calls[:15]}")
    print(f"Call words (>=4 chars) as substrings in Loagaeth rows: {len(substr_hits)}/{len(call_ge4)} vs shuf null {np.mean(null_hits):.1f}+-{np.std(null_hits):.1f} (z={z_substr:+.2f}s!)")
    print("\n--- JENSEN-SHANNON DIVERGENCE (0=identical, 1=disjoint) ---")
    for k, v in jsd_matrix.items():
        print(f"  {k:<38}: 1-gram={v['JSD_1gram']:.4f} | 2-gram={v['JSD_2gram']:.4f}")
    print("\n--- BIGRAM CROSS-ENTROPY PERPLEXITY ---")
    for k, v in ppl.items():
        print(f"  {k:<42}: {v:.2f}")
    print("\n--- 2D SPATIAL AUTOCORRELATION & ROW-VS-COL ENTROPY IN 49x49 TABLES ---")
    print(f"  Rect tables tested:     {spatial['n_rect_tables_tested']}")
    print(f"  Mean Row H2 vs Col H2:  Row={spatial['mean_row_H2']:.4f} bits vs Col={spatial['mean_col_H2']:.4f} bits (Row < Col in {spatial['row_lower_than_col_count']} tables!)")
    print(f"  Mean Z-repeat (H/V/D):  Horiz={spatial['mean_z_horizontal_repeat']:+.2f}s (max {spatial['max_z_horiz']:+.2f}s) | Vert={spatial['mean_z_vertical_repeat']:+.2f}s (max {spatial['max_z_vert']:+.2f}s) | Diag={spatial['mean_z_diagonal_repeat']:+.2f}s")


if __name__ == "__main__":
    run()
