import json, math, os, re
from collections import Counter
import numpy as np

SCRATCH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
VDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
OUT_JSON = os.path.join(VDIR, "voynich_benchmark.json")


def levenshtein_le1(a, b):
    """Fast check whether Levenshtein edit distance(a, b) <= 1."""
    if a == b:
        return True
    la, lb = len(a), len(b)
    if abs(la - lb) > 1:
        return False
    if la == lb:
        diffs = 0
        for ca, cb in zip(a, b):
            if ca != cb:
                diffs += 1
                if diffs > 1:
                    return False
        return True
    # Ensure a is shorter
    if la > lb:
        a, b = b, a
        la, lb = lb, la
    i = j = diffs = 0
    while i < la and j < lb:
        if a[i] == b[j]:
            i += 1
            j += 1
        else:
            diffs += 1
            if diffs > 1:
                return False
            j += 1
    return True


def char_entropies(stream):
    """Compute H1, conditional H2 = H(X_t|X_{t-1}), conditional H3 = H(X_t|X_{t-2},X_{t-1}), and IoC on a character string."""
    n = len(stream)
    if n < 10:
        return {}
    c1 = Counter(stream)
    h1 = -sum((v / n) * math.log2(v / n) for v in c1.values())
    ioc = sum(v * (v - 1) for v in c1.values()) / (n * (n - 1))

    # Bigrams
    c2 = Counter(stream[i:i + 2] for i in range(n - 1))
    n2 = n - 1
    h_joint2 = -sum((v / n2) * math.log2(v / n2) for v in c2.values())
    # Exact conditional H2 = sum P(x) H(Y|X=x)
    by_prev = Counter()
    for bg, cnt in c2.items():
        by_prev[bg[0]] += cnt
    h2_cond = 0.0
    for bg, cnt in c2.items():
        p_xy = cnt / n2
        p_y_given_x = cnt / by_prev[bg[0]]
        h2_cond -= p_xy * math.log2(p_y_given_x)

    # Reverse conditional H2_bwd = H(X_{t-1}|X_t)
    by_next = Counter()
    for bg, cnt in c2.items():
        by_next[bg[1]] += cnt
    h2_bwd = 0.0
    for bg, cnt in c2.items():
        p_xy = cnt / n2
        p_x_given_y = cnt / by_next[bg[1]]
        h2_bwd -= p_xy * math.log2(p_x_given_y)

    # Trigrams: exact H(X_t | X_{t-2}, X_{t-1})
    c3 = Counter(stream[i:i + 3] for i in range(n - 2))
    n3 = n - 2
    by_prev2 = Counter()
    for tg, cnt in c3.items():
        by_prev2[tg[:2]] += cnt
    h3_cond = 0.0
    for tg, cnt in c3.items():
        p_xyz = cnt / n3
        p_z_given_xy = cnt / by_prev2[tg[:2]]
        h3_cond -= p_xyz * math.log2(p_z_given_xy)

    return {
        "n_chars": n,
        "alphabet": len(c1),
        "H1": round(h1, 4),
        "H2_cond": round(h2_cond, 4),
        "H2_bwd": round(h2_bwd, 4),
        "H2_asym_fwd_minus_bwd": round(h2_cond - h2_bwd, 4),
        "H3_cond": round(h3_cond, 4),
        "IoC": round(ioc, 5),
    }


def within_word_entropies(words):
    """Compute character conditional H2_fwd and H2_bwd strictly inside words (using ^ start and $ end sentinels)."""
    c2 = Counter()
    c1_prev = Counter()
    c1_next = Counter()
    c1_raw = Counter()
    n2 = 0
    n_raw = 0
    for w in words:
        if not w:
            continue
        for ch in w:
            c1_raw[ch] += 1
            n_raw += 1
        s = "^" + w + "$"
        for i in range(len(s) - 1):
            bg = s[i:i + 2]
            c2[bg] += 1
            c1_prev[bg[0]] += 1
            c1_next[bg[1]] += 1
            n2 += 1
    h1_raw = -sum((v / n_raw) * math.log2(v / n_raw) for v in c1_raw.values())
    ioc_raw = sum(v * (v - 1) for v in c1_raw.values()) / (n_raw * (n_raw - 1))
    h2_fwd = -sum((cnt / n2) * math.log2(cnt / c1_prev[bg[0]]) for bg, cnt in c2.items())
    h2_bwd = -sum((cnt / n2) * math.log2(cnt / c1_next[bg[1]]) for bg, cnt in c2.items())

    # Strictly internal bigrams (excluding ^ and $)
    c2_in = Counter()
    p_in = Counter()
    q_in = Counter()
    n_in = 0
    for w in words:
        for i in range(len(w) - 1):
            bg = w[i:i + 2]
            c2_in[bg] += 1
            p_in[bg[0]] += 1
            q_in[bg[1]] += 1
            n_in += 1
    h2_in_fwd = -sum((cnt / n_in) * math.log2(cnt / p_in[bg[0]]) for bg, cnt in c2_in.items()) if n_in else 0.0
    h2_in_bwd = -sum((cnt / n_in) * math.log2(cnt / q_in[bg[1]]) for bg, cnt in c2_in.items()) if n_in else 0.0

    # Strictly internal trigrams
    c3_in = Counter()
    p3_in = Counter()
    n3_in = 0
    for w in words:
        for i in range(len(w) - 2):
            tg = w[i:i + 3]
            c3_in[tg] += 1
            p3_in[tg[:2]] += 1
            n3_in += 1
    h3_in = -sum((cnt / n3_in) * math.log2(cnt / p3_in[tg[:2]]) for tg, cnt in c3_in.items()) if n3_in else 0.0

    return {
        "n_letters": n_raw,
        "letter_alphabet": len(c1_raw),
        "H1_letters": round(h1_raw, 4),
        "IoC_letters": round(ioc_raw, 5),
        "H2_internal_fwd": round(h2_in_fwd, 4),
        "H2_internal_bwd": round(h2_in_bwd, 4),
        "H2_internal_asym": round(h2_in_fwd - h2_in_bwd, 4),
        "H3_internal": round(h3_in, 4),
        "H2_bounded_fwd": round(h2_fwd, 4),
        "H2_bounded_bwd": round(h2_bwd, 4),
    }


def zipf_and_heaps(words, is_running_text=True):
    n = len(words)
    freqs = Counter(words)
    v = len(freqs)
    out = {
        "n_tokens": n,
        "n_types": v,
        "ttr": round(v / n, 4) if n else 0.0,
        "hapax_ratio_types": round(sum(1 for c in freqs.values() if c == 1) / v, 4) if v else 0.0,
    }
    # Zipf power-law slope on ranks 5..min(500, V//2)
    sorted_f = sorted(freqs.values(), reverse=True)
    r_max = min(500, max(20, v // 2))
    if is_running_text and len(sorted_f) >= 25:
        r_min = 5
        ranks = np.arange(r_min, min(r_max, len(sorted_f)) + 1, dtype=float)
        ys = np.array(sorted_f[r_min - 1: r_min - 1 + len(ranks)], dtype=float)
        lx, ly = np.log(ranks), np.log(ys)
        slope, intercept = np.polyfit(lx, ly, 1)
        pred = slope * lx + intercept
        ss_res = float(np.sum((ly - pred) ** 2))
        ss_tot = float(np.sum((ly - np.mean(ly)) ** 2))
        r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0
        out["zipf_alpha"] = round(float(-slope), 4)
        out["zipf_r2"] = round(float(r2), 4)
    else:
        out["zipf_alpha"] = None
        out["zipf_r2"] = None

    # Heaps' law V(N) ~ K * N^beta
    if is_running_text and n >= 500:
        pts = np.unique(np.geomspace(200, n, 25).astype(int))
        seen = set()
        ns, vs = [], []
        idx = 0
        for p in pts:
            while idx < p:
                seen.add(words[idx])
                idx += 1
            ns.append(p)
            vs.append(len(seen))
        beta, _ = np.polyfit(np.log(ns), np.log(vs), 1)
        out["heaps_beta"] = round(float(beta), 4)
    else:
        out["heaps_beta"] = None

    # Word length distribution (binomial symmetry test!)
    lens = np.array([len(w) for w in words], dtype=float)
    mu = float(np.mean(lens))
    sd = float(np.std(lens, ddof=1)) if len(lens) > 1 else 0.0
    var = sd ** 2
    skew = float(np.mean(((lens - mu) / sd) ** 3)) if sd > 0 else 0.0
    kurt = float(np.mean(((lens - mu) / sd) ** 4) - 3.0) if sd > 0 else 0.0
    out["word_len"] = {
        "mean": round(mu, 3),
        "sd": round(sd, 3),
        "var_to_mean": round(var / mu, 3) if mu > 0 else 0.0,
        "skewness": round(skew, 3),
        "excess_kurtosis": round(kurt, 3),
        "max": int(np.max(lens)),
    }

    # Consecutive repeats (exact and edit-distance <= 1)
    if is_running_text and n > 10:
        exact_rep = sum(1 for i in range(n - 1) if words[i] == words[i + 1])
        near_rep = sum(1 for i in range(n - 1) if words[i] != words[i + 1] and levenshtein_le1(words[i], words[i + 1]))
        out["consec_exact_per_1k"] = round(1000.0 * exact_rep / (n - 1), 3)
        out["consec_ed1_per_1k"] = round(1000.0 * near_rep / (n - 1), 3)
        out["consec_exact_or_ed1_per_1k"] = round(1000.0 * (exact_rep + near_rep) / (n - 1), 3)
    else:
        out["consec_exact_per_1k"] = None
        out["consec_ed1_per_1k"] = None
        out["consec_exact_or_ed1_per_1k"] = None

    return out


def analyze_corpus(name, words, is_running_text=True):
    stream = " ".join(words)
    res = {
        "name": name,
        "is_running_text": is_running_text,
        "stream_with_spaces": char_entropies(stream),
        "within_word": within_word_entropies(words),
        "lexical": zipf_and_heaps(words, is_running_text=is_running_text),
    }
    return res


def load_words_txt(path, max_len=20, limit=None):
    txt = open(path, encoding="utf-8", errors="replace").read().lower()
    ws = [w for w in re.findall(r"[a-z]+", txt) if len(w) <= max_len]
    if limit is not None:
        ws = ws[:limit]
    return ws


def main():
    v = json.load(open(os.path.join(VDIR, "voynich_parsed.json"), encoding="utf-8"))
    toks = v["tokens"]

    v_full = [t["w"] for t in toks]
    v_a = [t["w"] for t in toks if t["lang"] == "A"]
    v_b = [t["w"] for t in toks if t["lang"] == "B"]
    v_merged_full = [t["wm"] for t in toks]
    v_merged_a = [t["wm"] for t in toks if t["lang"] == "A"]
    v_merged_b = [t["wm"] for t in toks if t["lang"] == "B"]

    # Historical European controls (matched N = 37,900 where available!)
    lat_aix = load_words_txt(os.path.join(VDIR, "raw", "latin_aix.txt"), max_len=24, limit=37900)
    ita_ret = load_words_txt(os.path.join(VDIR, "raw", "italian_rettorica.txt"), max_len=20, limit=None)
    me_cir = load_words_txt(os.path.join(VDIR, "raw", "medieval_cirurgie.txt"), max_len=20, limit=37900)
    spa_pic = load_words_txt(os.path.join(VDIR, "raw", "latin_picatrix.txt"), max_len=20, limit=37900)

    # Local prior-work controls: Hildegard Lingua Ignota, Enochian 48 Calls, Liber Loagaeth
    hild = json.load(open(os.path.join(SCRATCH, "04_constructed_mystical_languages", "data", "lingua_ignota_1011.json"), encoding="utf-8"))
    hild_words = [re.sub(r"[^a-z]", "", r["li_clean"].lower()) for r in hild if r.get("li_clean")]
    hild_words = [w for w in hild_words if w]

    enoch = json.load(open(os.path.join(SCRATCH, "04_constructed_mystical_languages", "data", "enochian_corpus.json"), encoding="utf-8"))
    enoch_words = []
    for c in enoch["calls"]:
        enoch_words.extend([re.sub(r"[^a-z]", "", w.lower()) for w in c["tokens"] if re.sub(r"[^a-z]", "", w.lower())])

    # Liber Loagaeth: cell-level tokens in row-major order (spoken glossolalia)
    loag = json.load(open(os.path.join(SCRATCH, "04_constructed_mystical_languages", "data", "loagaeth_parsed.json"), encoding="utf-8"))
    loag_cells = []
    loag_row_stream = []
    for tbl in loag["tables"]:
        for row in tbl.get("grid", []):
            row_clean = []
            for cell in row:
                c = re.sub(r"[^a-z]", "", str(cell).lower())
                if c:
                    loag_cells.append(c)
                    row_clean.append(c)
            if row_clean:
                loag_row_stream.append("".join(row_clean))

    # Also build matched-N (11,405 tokens) subsample of Latin/ME/Voynich B for fair Heaps/TTR comparison
    corpora = [
        ("Voynich_Full_EVA", v_full, True),
        ("Voynich_Currier_A_EVA", v_a, True),
        ("Voynich_Currier_B_EVA", v_b, True),
        ("Voynich_Full_LigMerged", v_merged_full, True),
        ("Voynich_A_LigMerged", v_merged_a, True),
        ("Voynich_B_LigMerged", v_merged_b, True),
        ("Medieval_Latin_Aix_37.9k", lat_aix, True),
        ("Medieval_Italian_Rettorica_31.6k", ita_ret, True),
        ("Middle_English_Cirurgie_37.9k", me_cir, True),
        ("Medieval_Spanish_Picatrix_37.9k", spa_pic, True),
        ("Hildegard_LinguaIgnota_Lexicon", hild_words, False),
        ("Enochian_48Calls_1584", enoch_words, True),
        ("Liber_Loagaeth_RowStream_1583", loag_row_stream, True),
        ("Liber_Loagaeth_Cells_1583", loag_cells, True),
    ]

    results = {}
    for name, ws, is_run in corpora:
        results[name] = analyze_corpus(name, ws, is_running_text=is_run)

    # Size-matched 11,400-token comparison (Currier A size) for apples-to-apples Zipf/Heaps/TTR
    matched_n = 11400
    matched = {}
    for name, ws in [
        ("Voynich_A_11.4k", v_a[:matched_n]),
        ("Voynich_B_11.4k", v_b[:matched_n]),
        ("Latin_Aix_11.4k", lat_aix[:matched_n]),
        ("Italian_Rettorica_11.4k", ita_ret[:matched_n]),
        ("MidEng_Cirurgie_11.4k", me_cir[:matched_n]),
        ("Spanish_Picatrix_11.4k", spa_pic[:matched_n]),
    ]:
        matched[name] = analyze_corpus(name, ws, is_running_text=True)

    out = {"full": results, "matched_11400": matched}
    json.dump(out, open(OUT_JSON, "w", encoding="utf-8"), indent=2)

    print("=== WORKSTREAM 2: 7-WAY COMPARATIVE FINGERPRINT BENCHMARK ===")
    hdr = f"{'Corpus':<32} {'N':>6} {'Alph':>4} {'H1':>5} {'H2_in':>6} {'H2_sp':>6} {'H3_sp':>6} {'Asym':>6} {'IoC':>6} {'Zipf':>5} {'Heaps':>5} {'Len':>5} {'SD':>4} {'Skew':>5} {'Rep/1k':>6} {'ED1/1k':>6}"
    print(hdr)
    print("-" * len(hdr))
    for name, r in results.items():
        sw = r["stream_with_spaces"]
        ww = r["within_word"]
        lx = r["lexical"]
        wl = lx["word_len"]
        z = f"{lx['zipf_alpha']:.2f}" if lx["zipf_alpha"] is not None else "  N/A"
        hp = f"{lx['heaps_beta']:.2f}" if lx["heaps_beta"] is not None else "  N/A"
        rp = f"{lx['consec_exact_per_1k']:.1f}" if lx["consec_exact_per_1k"] is not None else "   N/A"
        ed = f"{lx['consec_ed1_per_1k']:.1f}" if lx["consec_ed1_per_1k"] is not None else "   N/A"
        print(
            f"{name:<32} {lx['n_tokens']:>6} {ww['letter_alphabet']:>4} "
            f"{ww['H1_letters']:>5.2f} {ww['H2_internal_fwd']:>6.2f} {sw['H2_cond']:>6.2f} {sw['H3_cond']:>6.2f} "
            f"{ww['H2_internal_asym']:>+6.2f} {ww['IoC_letters']:>6.4f} {z:>5} {hp:>5} "
            f"{wl['mean']:>5.2f} {wl['sd']:>4.2f} {wl['skewness']:>+5.2f} {rp:>6} {ed:>6}"
        )


if __name__ == "__main__":
    main()
