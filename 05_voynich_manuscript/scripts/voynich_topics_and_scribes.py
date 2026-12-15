import json, math, os, random, re
from collections import Counter, defaultdict
import numpy as np

SCRATCH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
VDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
OUT_JSON = os.path.join(VDIR, "voynich_topics_scribes.json")


def folio_section_mi(folio_word_counts, folio_sections, min_word_freq=5):
    """
    Compute Montemurro-Zanette style Mutual Information I(Word; Section) in bits,
    restricted to words occurring >= min_word_freq times in the subset.
    """
    word_tot = Counter()
    sec_tot = Counter()
    ws_counts = defaultdict(Counter)
    N = 0
    for f, wc in folio_word_counts.items():
        s = folio_sections[f]
        for w, c in wc.items():
            word_tot[w] += c
            ws_counts[w][s] += c
            sec_tot[s] += c
            N += c

    # Filter to words with freq >= min_word_freq
    N_filt = 0
    sec_filt = Counter()
    kept_words = [w for w, c in word_tot.items() if c >= min_word_freq]
    for w in kept_words:
        for s, c in ws_counts[w].items():
            sec_filt[s] += c
            N_filt += c

    if N_filt < 50 or len(sec_filt) < 2:
        return 0.0, {}

    mi = 0.0
    word_contrib = {}
    for w in kept_words:
        pw = word_tot[w] / N_filt
        contrib = 0.0
        best_s, best_pmi = None, -1e9
        for s, c in ws_counts[w].items():
            pws = c / N_filt
            ps = sec_filt[s] / N_filt
            pmi = math.log2(pws / (pw * ps))
            contrib += pws * pmi
            if pmi > best_pmi and c >= 3:
                best_pmi = pmi
                best_s = s
        mi += contrib
        word_contrib[w] = (contrib, best_s, word_tot[w])

    return mi, word_contrib


def run_topic_mi_test(tokens, label, n_perm=500, min_word_freq=5, seed=42):
    """Folio-level permutation test of Word-Section Mutual Information."""
    folio_wc = defaultdict(Counter)
    folio_sec = {}
    for t in tokens:
        f = t["folio"]
        folio_wc[f][t["w"]] += 1
        folio_sec[f] = t["section"]

    folios = sorted(folio_wc.keys())
    sec_counts = Counter(folio_sec[f] for f in folios)
    # Keep only sections with >= 2 folios in this subset
    valid_secs = {s for s, c in sec_counts.items() if c >= 2}
    folios = [f for f in folios if folio_sec[f] in valid_secs]
    folio_wc = {f: folio_wc[f] for f in folios}
    folio_sec = {f: folio_sec[f] for f in folios}

    if len(valid_secs) < 2 or len(folios) < 6:
        return {"label": label, "skipped": True, "n_folios": len(folios), "sections": dict(sec_counts)}

    obs_mi, w_contrib = folio_section_mi(folio_wc, folio_sec, min_word_freq=min_word_freq)

    # Folio-level permutation: shuffle section labels across whole folios!
    rng = random.Random(seed)
    sec_list = [folio_sec[f] for f in folios]
    null_mis = []
    for _ in range(n_perm):
        shuf = list(sec_list)
        rng.shuffle(shuf)
        shuf_map = dict(zip(folios, shuf))
        m, _ = folio_section_mi(folio_wc, shuf_map, min_word_freq=min_word_freq)
        null_mis.append(m)

    null_arr = np.array(null_mis, dtype=float)
    mu = float(np.mean(null_arr))
    sd = float(np.std(null_arr, ddof=1))
    z = (obs_mi - mu) / sd if sd > 0 else 0.0
    p_emp = (sum(1 for m in null_mis if m >= obs_mi) + 1) / (n_perm + 1)

    top_kw = sorted(w_contrib.items(), key=lambda kv: kv[1][0], reverse=True)[:10]
    top_kw_fmt = [{"word": w, "section": info[1], "freq": info[2], "mi_bits": round(info[0], 5)} for w, info in top_kw]

    return {
        "label": label,
        "n_folios": len(folios),
        "n_tokens": sum(sum(wc.values()) for wc in folio_wc.values()),
        "sections_folios": dict(Counter(folio_sec.values())),
        "obs_MI_bits": round(obs_mi, 5),
        "null_mean_bits": round(mu, 5),
        "null_sd_bits": round(sd, 5),
        "excess_MI_bits": round(obs_mi - mu, 5),
        "z_score": round(z, 2),
        "p_empirical": round(p_emp, 4),
        "top_section_keywords": top_kw_fmt,
    }


def label_vs_prose_test(tokens, n_perm=500, seed=42):
    """
    Test whether illustration labels (is_label) on a folio share significantly more
    vocabulary with running prose (is_prose) on their OWN folio than with prose on
    OTHER folios in the SAME section!
    """
    f_prose = defaultdict(Counter)
    f_label = defaultdict(Counter)
    f_sec = {}
    for t in tokens:
        f = t["folio"]
        f_sec[f] = t["section"]
        if t["is_prose"]:
            f_prose[f][t["w"]] += 1
        elif t["is_label"]:
            f_label[f][t["w"]] += 1

    # Folios with >= 3 label tokens and >= 20 prose tokens
    paired = [f for f in sorted(f_sec.keys()) if sum(f_label[f].values()) >= 3 and sum(f_prose[f].values()) >= 20]

    # Global IDF weighting across all prose folios so rare specific words count more than 'daiin'
    df = Counter()
    for f, pc in f_prose.items():
        for w in pc:
            df[w] += 1
    n_docs = max(1, len(f_prose))
    idf = {w: math.log((n_docs + 1) / (c + 1)) + 1.0 for w, c in df.items()}

    def score_pair(lbl_c, prs_c):
        if not lbl_c or not prs_c:
            return 0.0, 0.0
        # 1. Token-level hit rate: fraction of label tokens appearing in that folio's prose
        hits = sum(cnt for w, cnt in lbl_c.items() if w in prs_c)
        hit_rate = hits / sum(lbl_c.values())
        # 2. IDF-weighted Jaccard / cosine similarity
        num = sum(lbl_c[w] * prs_c[w] * (idf.get(w, 1.0) ** 2) for w in lbl_c if w in prs_c)
        d1 = math.sqrt(sum((cnt * idf.get(w, 1.0)) ** 2 for w, cnt in lbl_c.items()))
        d2 = math.sqrt(sum((cnt * idf.get(w, 1.0)) ** 2 for w, cnt in prs_c.items()))
        cos = num / (d1 * d2) if (d1 > 0 and d2 > 0) else 0.0
        return hit_rate, cos

    # Group paired folios by section (only sections with >= 3 paired folios can be permuted within section!)
    by_sec = defaultdict(list)
    for f in paired:
        by_sec[f_sec[f]].append(f)
    perm_secs = {s: fs for s, fs in by_sec.items() if len(fs) >= 3}
    eval_folios = [f for fs in perm_secs.values() for f in fs]

    obs_hits, obs_cos = [], []
    for f in eval_folios:
        hr, cs = score_pair(f_label[f], f_prose[f])
        obs_hits.append(hr)
        obs_cos.append(cs)
    obs_hr_mean = float(np.mean(obs_hits))
    obs_cos_mean = float(np.mean(obs_cos))

    rng = random.Random(seed)
    null_hr, null_cos = [], []
    for _ in range(n_perm):
        hrs, css = [], []
        for s, fs in perm_secs.items():
            shuf = list(fs)
            rng.shuffle(shuf)
            for f_lbl, f_prs in zip(fs, shuf):
                hr, cs = score_pair(f_label[f_lbl], f_prose[f_prs])
                hrs.append(hr)
                css.append(cs)
        null_hr.append(float(np.mean(hrs)))
        null_cos.append(float(np.mean(css)))

    nhr = np.array(null_hr)
    ncs = np.array(null_cos)
    z_hr = (obs_hr_mean - float(np.mean(nhr))) / float(np.std(nhr, ddof=1)) if np.std(nhr) > 0 else 0.0
    z_cos = (obs_cos_mean - float(np.mean(ncs))) / float(np.std(ncs, ddof=1)) if np.std(ncs) > 0 else 0.0

    return {
        "n_paired_folios_total": len(paired),
        "n_eval_folios_within_section": len(eval_folios),
        "sections_included": {s: len(fs) for s, fs in perm_secs.items()},
        "obs_label_in_own_prose_pct": round(100.0 * obs_hr_mean, 2),
        "null_same_section_pct": round(100.0 * float(np.mean(nhr)), 2),
        "z_hit_rate": round(z_hr, 2),
        "obs_tfidf_cosine": round(obs_cos_mean, 4),
        "null_tfidf_cosine": round(float(np.mean(ncs)), 4),
        "z_tfidf_cosine": round(z_cos, 2),
        "p_empirical_cosine": round((sum(1 for x in null_cos if x >= obs_cos_mean) + 1) / (n_perm + 1), 4),
    }


def folio_order_key(f):
    m = re.match(r"f(\d+)([rv])(\d*)", f)
    if not m:
        return (9999, 0, 0)
    return (int(m.group(1)), 0 if m.group(2) == "r" else 1, int(m.group(3)) if m.group(3) else 0)


def quire_bifolio_continuity(tokens):
    """
    Compare TF-IDF cosine similarity across:
      1. Same-leaf recto/verso (fNr vs fNv)
      2. Adjacent sequential pages across leaves (fNv vs f(N+1)r, same quire)
      3. Conjugate bifolio pairs (same physical parchment sheet 'bifolium', different leaf!)
      4. Same-quire non-adjacent, non-conjugate pairs (SAME section & SAME scribe controlled!)
      5. Cross-quire same-section & same-scribe pairs
    """
    f_wc = defaultdict(Counter)
    f_meta = {}
    for t in tokens:
        f = t["folio"]
        f_wc[f][t["w"]] += 1
        if f not in f_meta:
            f_meta[f] = {
                "section": t["section"],
                "scribe": t["scribe"],
                "lang": t["lang"],
                "quire": t["quire"],
                "bifolium": t["bifolium"],
            }

    # Keep folios with >= 30 tokens
    folios = [f for f in sorted(f_wc.keys(), key=folio_order_key) if sum(f_wc[f].values()) >= 30]
    df = Counter()
    for f in folios:
        for w in f_wc[f]:
            df[w] += 1
    N = len(folios)
    idf = {w: math.log((N + 1) / (c + 1)) + 1.0 for w, c in df.items()}

    vecs = {}
    norms = {}
    for f in folios:
        v = {w: c * idf[w] for w, c in f_wc[f].items()}
        vecs[f] = v
        norms[f] = math.sqrt(sum(x * x for x in v.values()))

    def cos(f1, f2):
        v1, v2 = vecs[f1], vecs[f2]
        if len(v1) > len(v2):
            v1, v2 = v2, v1
        dot = sum(val * v2[w] for w, val in v1.items() if w in v2)
        return dot / (norms[f1] * norms[f2]) if norms[f1] > 0 and norms[f2] > 0 else 0.0

    def leaf_num(f):
        m = re.match(r"f(\d+)", f)
        return int(m.group(1)) if m else -1

    buckets_all = defaultdict(list)
    buckets_ctrl = defaultdict(list)  # Strictly SAME section AND SAME scribe!

    for i in range(len(folios)):
        f1 = folios[i]
        m1 = f_meta[f1]
        l1 = leaf_num(f1)
        for j in range(i + 1, len(folios)):
            f2 = folios[j]
            m2 = f_meta[f2]
            l2 = leaf_num(f2)
            sim = cos(f1, f2)
            same_sec_scribe = (m1["section"] == m2["section"] and m1["scribe"] == m2["scribe"])

            if l1 == l2 and l1 != -1:
                cat = "1_same_leaf_recto_verso"
            elif j == i + 1 and m1["quire"] and m1["quire"] == m2["quire"]:
                cat = "2_adjacent_opening_same_quire"
            elif m1["bifolium"] and m1["bifolium"] == m2["bifolium"] and l1 != l2:
                cat = "3_conjugate_bifolio_sheet"
            elif m1["quire"] and m1["quire"] == m2["quire"]:
                cat = "4_same_quire_non_adj_non_conj"
            else:
                cat = "5_cross_quire"

            buckets_all[cat].append(sim)
            if same_sec_scribe:
                buckets_ctrl[cat].append(sim)

    def summarize(b):
        res = {}
        for k in sorted(b.keys()):
            arr = np.array(b[k], dtype=float)
            res[k] = {
                "n_pairs": len(arr),
                "mean_cosine": round(float(np.mean(arr)), 4),
                "sd": round(float(np.std(arr, ddof=1)), 4) if len(arr) > 1 else 0.0,
                "se": round(float(np.std(arr, ddof=1) / math.sqrt(len(arr))), 4) if len(arr) > 1 else 0.0,
            }
        return res

    # Welch t-tests on controlled (same-section, same-scribe) pairs
    def welch_z(a, b):
        if len(a) < 5 or len(b) < 5:
            return None
        ma, mb = np.mean(a), np.mean(b)
        se = math.sqrt(np.var(a, ddof=1) / len(a) + np.var(b, ddof=1) / len(b))
        return round(float((ma - mb) / se), 2) if se > 0 else 0.0

    ctrl_tests = {
        "same_leaf_vs_same_quire_z": welch_z(buckets_ctrl["1_same_leaf_recto_verso"], buckets_ctrl["4_same_quire_non_adj_non_conj"]),
        "adjacent_vs_same_quire_z": welch_z(buckets_ctrl["2_adjacent_opening_same_quire"], buckets_ctrl["4_same_quire_non_adj_non_conj"]),
        "conjugate_bifolio_vs_same_quire_z": welch_z(buckets_ctrl["3_conjugate_bifolio_sheet"], buckets_ctrl["4_same_quire_non_adj_non_conj"]),
        "same_quire_vs_cross_quire_z": welch_z(buckets_ctrl["4_same_quire_non_adj_non_conj"], buckets_ctrl["5_cross_quire"]),
    }

    return {
        "all_pairs": summarize(buckets_all),
        "controlled_same_section_same_scribe": summarize(buckets_ctrl),
        "controlled_welch_z": ctrl_tests,
    }


def main():
    v = json.load(open(os.path.join(VDIR, "voynich_parsed.json"), encoding="utf-8"))
    toks = v["tokens"]

    # 1. Topic MI tests (Global, Currier A, Currier B, and strictly WITHIN each Davis scribe!)
    topic_tests = {}
    subsets = [
        ("Global_All_8_Sections", toks),
        ("Currier_A_Only", [t for t in toks if t["lang"] == "A"]),
        ("Currier_B_Only", [t for t in toks if t["lang"] == "B"]),
        ("Within_Scribe_1_H_P_T", [t for t in toks if t["scribe"] == "1"]),
        ("Within_Scribe_2_B_H_C", [t for t in toks if t["scribe"] == "2"]),
        ("Within_Scribe_3_S_H_P_C", [t for t in toks if t["scribe"] == "3"]),
        ("Within_Scribe_4_A_Z_C", [t for t in toks if t["scribe"] == "4"]),
    ]
    for lbl, sub in subsets:
        topic_tests[lbl] = run_topic_mi_test(sub, lbl, n_perm=500, min_word_freq=5, seed=42)

    # 2. Label vs Prose Test
    lbl_res = label_vs_prose_test(toks, n_perm=500, seed=42)

    # 3. Quire & Bifolio Continuity Test
    qb_res = quire_bifolio_continuity(toks)

    out = {
        "topic_MI_tests": topic_tests,
        "label_vs_prose": lbl_res,
        "quire_bifolio_continuity": qb_res,
    }
    json.dump(out, open(OUT_JSON, "w", encoding="utf-8"), indent=2)

    print("=== WORKSTREAM 4A: MONTEMURRO-ZANETTE TOPIC MI (FOLIO-LEVEL PERMUTATIONS, N=500) ===")
    for lbl, r in topic_tests.items():
        if r.get("skipped"):
            print(f"  {lbl:<28}: SKIPPED ({r['sections']})")
        else:
            print(
                f"  {lbl:<28}: {r['n_folios']:>3} folios, secs={r['sections_folios']} | "
                f"obs={r['obs_MI_bits']:.4f} vs null={r['null_mean_bits']:.4f} +/- {r['null_sd_bits']:.4f} "
                f"-> z = {r['z_score']:>+6.2f} (p={r['p_empirical']:.4f})"
            )

    print("\n=== WORKSTREAM 4B: ILLUSTRATION LABEL vs OWN-FOLIO PROSE (WITHIN-SECTION SHUFFLE, N=500) ===")
    print(f"  Eval folios: {lbl_res['n_eval_folios_within_section']} ({lbl_res['sections_included']})")
    print(f"  Label-in-own-prose hit rate: {lbl_res['obs_label_in_own_prose_pct']:.2f}% vs null {lbl_res['null_same_section_pct']:.2f}% (z = {lbl_res['z_hit_rate']:+.2f})")
    print(f"  TF-IDF cosine similarity:    {lbl_res['obs_tfidf_cosine']:.4f} vs null {lbl_res['null_tfidf_cosine']:.4f} (z = {lbl_res['z_tfidf_cosine']:+.2f}, p = {lbl_res['p_empirical_cosine']:.4f})")

    print("\n=== WORKSTREAM 4C: QUIRE & BIFOLIO CONTINUITY (CONTROLLED: SAME SECTION & SAME SCRIBE) ===")
    for k, d in qb_res["controlled_same_section_same_scribe"].items():
        print(f"  {k:<32}: n={d['n_pairs']:>4}, mean_cos={d['mean_cosine']:.4f} +/- {d['se']:.4f}")
    print(f"  Controlled Welch z-scores: {qb_res['controlled_welch_z']}")


if __name__ == "__main__":
    main()
