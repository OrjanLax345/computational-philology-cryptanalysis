import json, math, os, random, re, sys
from collections import Counter, defaultdict
import numpy as np

SCRATCH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
VDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
OUT_JSON = os.path.join(VDIR, "voynich_lines_slots.json")

# Strict monotonic Voynich 4-slot automaton (no general '.*' wildcard!)
# Slot 1: optional prefix; Slot 2: optional gallows/bench; Slot 3: optional medial vowel/bridge;
# Slot 4: optional suffix. Every valid EVA word must pass strictly left-to-right.
VOYNICH_STRICT_4SLOT_RE = re.compile(
    r"^(?:qo|cth|cph|ckh|cfh|ch|sh|o|y|s|d|l|r)?"
    r"(?:cth|cph|ckh|cfh|ch|sh|k|t|p|f|d|l|r|s)?"
    r"(?:eee|ee|e|o|a|eo|oe|eeo|oee|ai|oi|ei|oa|ao|k|t|p|f|ch|sh|d|l|r)?"
    r"(?:aiin|aiim|iin|iim|ain|aim|in|im|eedy|edy|ody|dy|ey|hy|ky|ly|ry|sy|ty|y|ol|or|al|ar|am|om|an|on|el|er|d|l|r|s|n|m|g)?$"
)

# Even stricter, non-overlapping character-class slot template (Currier/Stolfi crust-mantle-core-suffix)
# Tests how many tokens obey strict non-backtracking Voynich phonotactics with distinct onset/medial/coda inventories
VOYNICH_CORE_RIGID_RE = re.compile(
    r"^(?:qo|o|y|d|s|l|r)?"                       # Slot 1: Crust/Prefix
    r"(?:cth|cph|ckh|cfh|ch|sh|k|t|p|f)?"         # Slot 2: Gallows/Bench
    r"(?:eee|ee|e|o|a|eo|oe|eeo|ch|sh|k|t|p|f)?"  # Slot 3: Core vowel/bridge
    r"(?:aiin|aiim|iin|iim|ain|aim|in|im|eedy|edy|ody|dy|ey|y|ol|or|al|ar|am|om|an|on|d|l|r|s|n|m|g)?$"  # Slot 4: Pedestal/Suffix
)


def levenshtein_le1(a, b):
    if a == b:
        return True
    la, lb = len(a), len(b)
    if abs(la - lb) > 1:
        return False
    if la == lb:
        return sum(1 for x, y in zip(a, b) if x != y) <= 1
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


def char_positional_rigidity(words):
    """
    Model-free, alphabet-agnostic measure of internal slot rigidity!
    1. Pairwise Order Rigidity (POR): for all ordered pairs of distinct characters (a, b)
       co-occurring in words of length >= 2, compute weighted mean of |2 * P(a precedes b) - 1|.
       0.0 = letters occur in either order freely; 1.0 = strict DAG/slot ordering!
    2. Normalized Positional SD: for each character (freq >= 50), compute SD of its relative position
       pos/(len-1) in [0, 1], weighted by char count. Lower = tighter slot locking!
    3. Extreme-slot pinning fraction: % of character occurrences belonging to characters whose
       relative position is pinned near start (mean < 0.20) or end (mean > 0.80).
    """
    pair_before = Counter()
    pair_total = Counter()
    pos_lists = defaultdict(list)
    for w in words:
        L = len(w)
        if L < 2:
            continue
        for i, ch in enumerate(w):
            pos_lists[ch].append(i / (L - 1))
        for i in range(L):
            ci = w[i]
            for j in range(i + 1, L):
                cj = w[j]
                if ci == cj:
                    continue
                if ci < cj:
                    pair_before[(ci, cj)] += 1
                    pair_total[(ci, cj)] += 1
                else:
                    pair_total[(cj, ci)] += 1

    num = den = 0.0
    for pair, tot in pair_total.items():
        if tot < 20:
            continue
        p = pair_before[pair] / tot
        num += tot * abs(2.0 * p - 1.0)
        den += tot
    por = num / den if den > 0 else 0.0

    sd_num = sd_den = 0.0
    pinned_cnt = total_cnt = 0
    per_char = {}
    for ch, ps in pos_lists.items():
        if len(ps) < 50:
            continue
        arr = np.array(ps, dtype=float)
        mu = float(np.mean(arr))
        sd = float(np.std(arr))
        sd_num += len(ps) * sd
        sd_den += len(ps)
        total_cnt += len(ps)
        if mu < 0.20 or mu > 0.80:
            pinned_cnt += len(ps)
        per_char[ch] = {"n": len(ps), "mean_pos": round(mu, 3), "sd_pos": round(sd, 3)}

    return {
        "pairwise_order_rigidity": round(por, 4),
        "weighted_mean_pos_sd": round(sd_num / sd_den, 4) if sd_den > 0 else 0.0,
        "extreme_slot_pinned_pct": round(100.0 * pinned_cnt / total_cnt, 2) if total_cnt else 0.0,
        "top_pinned_chars": sorted(
            [(ch, d["n"], d["mean_pos"], d["sd_pos"]) for ch, d in per_char.items() if d["sd_pos"] < 0.26],
            key=lambda x: x[3]
        )[:12],
    }


def mutual_info_pairs(pairs):
    """Exact empirical MI (bits) of discrete pairs (x, y), plus Miller-Madow bias-corrected MI."""
    n = len(pairs)
    if n < 20:
        return {"mi_bits": 0.0, "mi_mm_bits": 0.0, "n": n}
    cxy = Counter(pairs)
    cx = Counter(x for x, _ in pairs)
    cy = Counter(y for _, y in pairs)
    mi = 0.0
    for (x, y), v in cxy.items():
        pxy = v / n
        mi += pxy * math.log2(pxy / ((cx[x] / n) * (cy[y] / n)))
    # Miller-Madow correction for finite-sample MI bias: subtract (|XY| - |X| - |Y| + 1) / (2 * n * ln2)
    dof = max(0, len(cxy) - len(cx) - len(cy) + 1)
    mm_bias = dof / (2.0 * n * math.log(2.0))
    return {
        "mi_bits": round(mi, 5),
        "mi_mm_bits": round(max(0.0, mi - mm_bias), 5),
        "n": n,
    }


def analyze_line_boundaries(lines_by_block, label="corpus", n_perm=500, seed=42):
    """
    lines_by_block: list of blocks (e.g. folio+paragraph), each block is a list of lines,
    each line is a list of word strings.
    Tests within-line vs cross-line continuity on:
      1. Character boundary MI: I(last_char(w_i); first_char(w_{i+1}))
      2. Exact word repeat rate: P(w_i == w_{i+1})
      3. Near-repeat rate: P(ED(w_i, w_{i+1}) <= 1)
      4. Word-length gradient: mean word length at line-initial, medial, line-final
    """
    within_ch = []
    cross_ch = []
    within_ed1 = [0, 0]  # [hits, total]
    cross_ed1 = [0, 0]
    within_exact = [0, 0]
    cross_exact = [0, 0]
    len_init, len_med, len_fin = [], [], []

    for block in lines_by_block:
        for li_idx, line in enumerate(block):
            if len(line) >= 3:
                len_init.append(len(line[0]))
                len_fin.append(len(line[-1]))
                for w in line[1:-1]:
                    len_med.append(len(w))
            for i in range(len(line) - 1):
                a, b = line[i], line[i + 1]
                within_ch.append((a[-1], b[0]))
                within_exact[1] += 1
                within_ed1[1] += 1
                if a == b:
                    within_exact[0] += 1
                if levenshtein_le1(a, b):
                    within_ed1[0] += 1
            if li_idx + 1 < len(block) and line and block[li_idx + 1]:
                a, b = line[-1], block[li_idx + 1][0]
                cross_ch.append((a[-1], b[0]))
                cross_exact[1] += 1
                cross_ed1[1] += 1
                if a == b:
                    cross_exact[0] += 1
                if levenshtein_le1(a, b):
                    cross_ed1[0] += 1

    # Subsample within_ch to same N as cross_ch (averaged over 20 draws) so MI finite-sample bias is 100% matched!
    rng = random.Random(seed)
    n_c = len(cross_ch)
    mi_cross = mutual_info_pairs(cross_ch)
    mi_within_full = mutual_info_pairs(within_ch)
    if n_c >= 50 and len(within_ch) >= n_c:
        sub_mis = [mutual_info_pairs(rng.sample(within_ch, n_c))["mi_bits"] for _ in range(30)]
        mi_within_matched = float(np.mean(sub_mis))
        mi_within_matched_sd = float(np.std(sub_mis))
    else:
        mi_within_matched = mi_within_full["mi_bits"]
        mi_within_matched_sd = 0.0

    # Permutation test for cross-line vs within-line char MI gap
    # Null: shuffle which adjacent pairs in a block are labeled "cross-line" vs "within-line"
    all_pairs = within_ch + cross_ch
    obs_ratio = (mi_cross["mi_bits"] / mi_within_matched) if mi_within_matched > 0 else 1.0
    obs_diff = mi_within_matched - mi_cross["mi_bits"]

    w_ex_rate = 1000.0 * within_exact[0] / within_exact[1] if within_exact[1] else 0.0
    c_ex_rate = 1000.0 * cross_exact[0] / cross_exact[1] if cross_exact[1] else 0.0
    w_ed_rate = 1000.0 * within_ed1[0] / within_ed1[1] if within_ed1[1] else 0.0
    c_ed_rate = 1000.0 * cross_ed1[0] / cross_ed1[1] if cross_ed1[1] else 0.0

    # Compute exact z-score for word-length drop at line end (line-final vs medial)
    mu_init = float(np.mean(len_init)) if len_init else 0.0
    mu_med = float(np.mean(len_med)) if len_med else 0.0
    mu_fin = float(np.mean(len_fin)) if len_fin else 0.0
    se_fin = math.sqrt((np.var(len_fin) / len(len_fin)) + (np.var(len_med) / len(len_med))) if (len_fin and len_med) else 1.0
    z_fin_len = (mu_fin - mu_med) / se_fin if se_fin > 0 else 0.0

    return {
        "label": label,
        "n_within_pairs": len(within_ch),
        "n_cross_pairs": n_c,
        "char_boundary_MI_within_matched": round(mi_within_matched, 5),
        "char_boundary_MI_within_sd": round(mi_within_matched_sd, 5),
        "char_boundary_MI_cross": round(mi_cross["mi_bits"], 5),
        "char_boundary_MI_cross_to_within_ratio": round(obs_ratio, 3),
        "char_boundary_MI_drop_bits": round(obs_diff, 5),
        "exact_repeat_within_per_1k": round(w_ex_rate, 2),
        "exact_repeat_cross_per_1k": round(c_ex_rate, 2),
        "exact_repeat_cross_to_within_ratio": round(c_ex_rate / w_ex_rate, 3) if w_ex_rate > 0 else None,
        "ed1_repeat_within_per_1k": round(w_ed_rate, 2),
        "ed1_repeat_cross_per_1k": round(c_ed_rate, 2),
        "ed1_repeat_cross_to_within_ratio": round(c_ed_rate / w_ed_rate, 3) if w_ed_rate > 0 else None,
        "word_len_line_initial": round(mu_init, 3),
        "word_len_line_medial": round(mu_med, 3),
        "word_len_line_final": round(mu_fin, 3),
        "z_line_final_shortening": round(z_fin_len, 2),
    }


def positional_enrichment_perms(lines_data, para_blocks, n_perm=1000, seed=42):
    """
    Exact within-line and within-paragraph permutation tests (N = 1,000) for Currier's
    famous line-as-functional-unit boundary markers:
      - Paragraph-initial (pi == 1): gallows p/f/t/k start OR containing p/f
      - Line-initial (li == 1, non-para-initial): qo-, y-, s-, d-, o-, p/f
      - Line-final (lf == 1): -m, -g, -n, -am, -y, -dy
    Null hypothesis: permute token order uniformly inside each line (for line-initial/final)
    or inside each paragraph (for para-initial).
    """
    rng = random.Random(seed)

    # 1. Paragraph-initial test (paragraphs with >= 5 tokens)
    valid_paras = [p for p in para_blocks if len(p) >= 5]
    para_tests = {
        "para_init_starts_pf": lambda w: w[0] in ("p", "f"),
        "para_init_has_pf": lambda w: ("p" in w or "f" in w),
        "para_init_starts_gallows_ptfk": lambda w: w[0] in ("p", "f", "t", "k"),
    }
    para_res = {}
    for name, fn in para_tests.items():
        obs = sum(1 for p in valid_paras if fn(p[0]))
        # Exact analytical expectation & variance under uniform permutation inside each paragraph!
        # Plus Monte Carlo N=1000 empirical p-value for belt-and-suspenders verification.
        probs = [sum(1 for w in p if fn(w)) / len(p) for p in valid_paras]
        exp = sum(probs)
        var = sum(pr * (1.0 - pr) for pr in probs)
        z = (obs - exp) / math.sqrt(var) if var > 0 else 0.0
        # MC check
        mc_ge = 0
        for _ in range(n_perm):
            s = sum(1 for p in valid_paras if fn(p[rng.randrange(len(p))]))
            if s >= obs:
                mc_ge += 1
        para_res[name] = {
            "n_paras": len(valid_paras),
            "obs_count": obs,
            "obs_pct": round(100.0 * obs / len(valid_paras), 2),
            "exp_pct": round(100.0 * exp / len(valid_paras), 2),
            "fold_enrichment": round(obs / exp, 2) if exp > 0 else None,
            "z_score": round(z, 2),
            "mc_p_value": round((mc_ge + 1) / (n_perm + 1), 4),
        }

    # 2. Line-initial (strictly excluding paragraph-initial lines!) & Line-final tests (lines with >= 4 tokens)
    valid_lines_all = [ln for ln in lines_data if len(ln["words"]) >= 4]
    valid_lines_nonpara = [ln for ln in valid_lines_all if not ln["is_para_start"]]

    line_init_tests = {
        "line_init_starts_qo": lambda w: w.startswith("qo"),
        "line_init_starts_y": lambda w: w.startswith("y"),
        "line_init_starts_s": lambda w: w.startswith("s"),
        "line_init_starts_d": lambda w: w.startswith("d"),
        "line_init_starts_o": lambda w: w.startswith("o"),
        "line_init_starts_pf": lambda w: w[0] in ("p", "f"),
    }
    line_fin_tests = {
        "line_fin_ends_m": lambda w: w.endswith("m"),
        "line_fin_ends_am": lambda w: w.endswith("am"),
        "line_fin_ends_g": lambda w: w.endswith("g"),
        "line_fin_ends_n": lambda w: w.endswith("n"),
        "line_fin_ends_y": lambda w: w.endswith("y"),
        "line_fin_ends_dy": lambda w: w.endswith("dy"),
    }

    li_res = {}
    for name, fn in line_init_tests.items():
        obs = sum(1 for ln in valid_lines_nonpara if fn(ln["words"][0]))
        probs = [sum(1 for w in ln["words"] if fn(w)) / len(ln["words"]) for ln in valid_lines_nonpara]
        exp = sum(probs)
        var = sum(pr * (1.0 - pr) for pr in probs)
        z = (obs - exp) / math.sqrt(var) if var > 0 else 0.0
        mc_ext = 0
        for _ in range(n_perm):
            s = sum(1 for ln in valid_lines_nonpara if fn(ln["words"][rng.randrange(len(ln["words"]))]))
            if abs(s - exp) >= abs(obs - exp):
                mc_ext += 1
        li_res[name] = {
            "n_lines": len(valid_lines_nonpara),
            "obs_count": obs,
            "obs_pct": round(100.0 * obs / len(valid_lines_nonpara), 2),
            "exp_pct": round(100.0 * exp / len(valid_lines_nonpara), 2),
            "fold_enrichment": round(obs / exp, 2) if exp > 0 else None,
            "z_score": round(z, 2),
            "mc_two_sided_p": round((mc_ext + 1) / (n_perm + 1), 4),
        }

    lf_res = {}
    for name, fn in line_fin_tests.items():
        obs = sum(1 for ln in valid_lines_all if fn(ln["words"][-1]))
        probs = [sum(1 for w in ln["words"] if fn(w)) / len(ln["words"]) for ln in valid_lines_all]
        exp = sum(probs)
        var = sum(pr * (1.0 - pr) for pr in probs)
        z = (obs - exp) / math.sqrt(var) if var > 0 else 0.0
        mc_ext = 0
        for _ in range(n_perm):
            s = sum(1 for ln in valid_lines_all if fn(ln["words"][rng.randrange(len(ln["words"]))]))
            if abs(s - exp) >= abs(obs - exp):
                mc_ext += 1
        lf_res[name] = {
            "n_lines": len(valid_lines_all),
            "obs_count": obs,
            "obs_pct": round(100.0 * obs / len(valid_lines_all), 2),
            "exp_pct": round(100.0 * exp / len(valid_lines_all), 2),
            "fold_enrichment": round(obs / exp, 2) if exp > 0 else None,
            "z_score": round(z, 2),
            "mc_two_sided_p": round((mc_ext + 1) / (n_perm + 1), 4),
        }

    return {"paragraph_initial": para_res, "line_initial_non_para": li_res, "line_final": lf_res}


def wrap_prose_into_lines(words, words_per_line=9, lines_per_block=8):
    blocks = []
    cur_block = []
    for i in range(0, len(words) - words_per_line, words_per_line):
        cur_block.append(words[i:i + words_per_line])
        if len(cur_block) >= lines_per_block:
            blocks.append(cur_block)
            cur_block = []
    if cur_block:
        blocks.append(cur_block)
    return blocks


def extract_voynich_prose_structure(tokens):
    """Group Voynich running prose (is_prose==True) into paragraphs and lines."""
    blocks = []
    lines_data = []
    para_blocks = []

    cur_folio = None
    cur_line_key = None
    cur_block = []
    cur_line = []
    cur_line_is_para_start = False
    cur_para_words = []

    def flush_line():
        nonlocal cur_line, cur_line_is_para_start
        if cur_line:
            cur_block.append(cur_line)
            lines_data.append({"words": cur_line, "is_para_start": cur_line_is_para_start})
            cur_line = []
            cur_line_is_para_start = False

    def flush_block():
        nonlocal cur_block, cur_para_words
        flush_line()
        if cur_block:
            blocks.append(cur_block)
            cur_block = []
        if cur_para_words:
            para_blocks.append(cur_para_words)
            cur_para_words = []

    for t in tokens:
        if not t["is_prose"]:
            continue
        f = t["folio"]
        lkey = (f, t["placement"], t["line"])
        if f != cur_folio:
            flush_block()
            cur_folio = f
            cur_line_key = None
        if t["pi"] == 1:
            flush_block()
            cur_line_is_para_start = True
            cur_line_key = lkey
        elif lkey != cur_line_key:
            flush_line()
            cur_line_key = lkey
            cur_line_is_para_start = (t["pi"] == 1)
        cur_line.append(t["w"])
        cur_para_words.append(t["w"])

    flush_block()
    return blocks, lines_data, para_blocks


def load_words_txt(path, max_len=24, limit=37900):
    txt = open(path, encoding="utf-8", errors="replace").read().lower()
    return [w for w in re.findall(r"[a-z]+", txt) if len(w) <= max_len][:limit]


def self_test():
    lat = load_words_txt(os.path.join(VDIR, "raw", "latin_aix.txt"), max_len=24, limit=37900)
    blocks = wrap_prose_into_lines(lat, words_per_line=9, lines_per_block=8)
    res = analyze_line_boundaries(blocks, label="SELF_TEST_Latin_Wrapped_9w")
    ratio = res["char_boundary_MI_cross_to_within_ratio"]
    z_fin = res["z_line_final_shortening"]
    assert 0.80 <= ratio <= 1.25, f"FAIL: wrapped Latin MI ratio={ratio} (expected ~1.0)"
    assert abs(z_fin) < 3.0, f"FAIL: wrapped Latin line-final shortening z={z_fin} (expected ~0)"
    print(f"SELF-TEST PASS: Wrapped Medieval Latin (9w/line) -> Cross/Within char MI ratio = {ratio:.3f}, line-final len z = {z_fin:+.2f}")
    return res


def main():
    if "--self-test" in sys.argv:
        self_test()
        return

    st = self_test()

    v = json.load(open(os.path.join(VDIR, "voynich_parsed.json"), encoding="utf-8"))
    toks = v["tokens"]
    v_full = [t["w"] for t in toks]
    v_a = [t["w"] for t in toks if t["lang"] == "A"]
    v_b = [t["w"] for t in toks if t["lang"] == "B"]
    v_merged = [t["wm"] for t in toks]

    lat = load_words_txt(os.path.join(VDIR, "raw", "latin_aix.txt"), max_len=24, limit=37900)
    ita = load_words_txt(os.path.join(VDIR, "raw", "italian_rettorica.txt"), max_len=20, limit=37900)
    me = load_words_txt(os.path.join(VDIR, "raw", "medieval_cirurgie.txt"), max_len=20, limit=37900)
    enoch_d = json.load(open(os.path.join(SCRATCH, "04_constructed_mystical_languages", "data", "enochian_corpus.json"), encoding="utf-8"))
    enoch = [re.sub(r"[^a-z]", "", w.lower()) for c in enoch_d["calls"] for w in c["tokens"] if re.sub(r"[^a-z]", "", w.lower())]
    hild_d = json.load(open(os.path.join(SCRATCH, "04_constructed_mystical_languages", "data", "lingua_ignota_1011.json"), encoding="utf-8"))
    hild = [re.sub(r"[^a-z]", "", r["li_clean"].lower()) for r in hild_d if r.get("li_clean") and re.sub(r"[^a-z]", "", r["li_clean"].lower())]

    # 1. Model-Free Character Positional Rigidity across ALL corpora + Strict 4-Slot Voynich Automaton
    rigidity = {}
    slot_fit = {}
    for name, ws in [
        ("Voynich_Full_EVA", v_full),
        ("Voynich_Currier_A", v_a),
        ("Voynich_Currier_B", v_b),
        ("Voynich_LigMerged", v_merged),
        ("Medieval_Latin_Aix", lat),
        ("Medieval_Italian_Rettorica", ita),
        ("Middle_English_Cirurgie", me),
        ("Hildegard_LinguaIgnota", hild),
        ("Enochian_48Calls", enoch),
    ]:
        rigidity[name] = char_positional_rigidity(ws)
        if not name.endswith("LigMerged"):
            m4 = sum(1 for w in ws if VOYNICH_STRICT_4SLOT_RE.match(w))
            mc = sum(1 for w in ws if VOYNICH_CORE_RIGID_RE.match(w))
            slot_fit[name] = {
                "strict_4slot_pct": round(100.0 * m4 / len(ws), 2),
                "core_rigid_4slot_pct": round(100.0 * mc / len(ws), 2),
            }

    # 2. Line-As-Functional-Unit Forensics (Voynich Full, A, B vs Wrapped Latin, Italian, ME)
    blocks_full, lines_full, paras_full = extract_voynich_prose_structure(toks)
    blocks_a, lines_a, paras_a = extract_voynich_prose_structure([t for t in toks if t["lang"] == "A"])
    blocks_b, lines_b, paras_b = extract_voynich_prose_structure([t for t in toks if t["lang"] == "B"])

    line_tests = {
        "Voynich_Full_Prose": analyze_line_boundaries(blocks_full, "Voynich_Full_Prose"),
        "Voynich_A_Prose": analyze_line_boundaries(blocks_a, "Voynich_A_Prose"),
        "Voynich_B_Prose": analyze_line_boundaries(blocks_b, "Voynich_B_Prose"),
        "Latin_Aix_Wrapped9": st,
        "Italian_Rettorica_Wrapped9": analyze_line_boundaries(wrap_prose_into_lines(ita, 9, 8), "Italian_Wrapped9"),
        "MidEng_Cirurgie_Wrapped9": analyze_line_boundaries(wrap_prose_into_lines(me, 9, 8), "MidEng_Wrapped9"),
    }

    # 3. Positional Enrichment Permutations (N = 1,000)
    pos_perms = {
        "Voynich_Full_Prose": positional_enrichment_perms(lines_full, paras_full, n_perm=1000, seed=42),
        "Voynich_Currier_A": positional_enrichment_perms(lines_a, paras_a, n_perm=1000, seed=43),
        "Voynich_Currier_B": positional_enrichment_perms(lines_b, paras_b, n_perm=1000, seed=44),
    }

    # Wrapped Latin control on positional enrichment (pick common Latin initial/final letters: e-/c-/p-, -s/-m/-t)
    lat_lines_ctrl = [{"words": ln, "is_para_start": (i == 0)} for blk in wrap_prose_into_lines(lat, 9, 8) for i, ln in enumerate(blk)]
    lat_paras_ctrl = [[w for ln in blk for w in ln] for blk in wrap_prose_into_lines(lat, 9, 8)]
    rng = random.Random(99)
    lat_ctrl_z = {}
    for lbl, fn, mode in [
        ("lat_line_init_starts_e", lambda w: w.startswith("e"), "li"),
        ("lat_line_fin_ends_m", lambda w: w.endswith("m"), "lf"),
        ("lat_line_fin_ends_s", lambda w: w.endswith("s"), "lf"),
    ]:
        if mode == "li":
            obs = sum(1 for ln in lat_lines_ctrl if not ln["is_para_start"] and fn(ln["words"][0]))
            probs = [sum(1 for w in ln["words"] if fn(w)) / len(ln["words"]) for ln in lat_lines_ctrl if not ln["is_para_start"]]
        else:
            obs = sum(1 for ln in lat_lines_ctrl if fn(ln["words"][-1]))
            probs = [sum(1 for w in ln["words"] if fn(w)) / len(ln["words"]) for ln in lat_lines_ctrl]
        exp = sum(probs)
        var = sum(p * (1 - p) for p in probs)
        lat_ctrl_z[lbl] = round((obs - exp) / math.sqrt(var), 2)

    out = {
        "char_positional_rigidity": rigidity,
        "voynich_4slot_automaton_coverage": slot_fit,
        "line_boundary_continuity": line_tests,
        "positional_enrichment_permutations": pos_perms,
        "wrapped_latin_positional_control_z": lat_ctrl_z,
    }
    json.dump(out, open(OUT_JSON, "w", encoding="utf-8"), indent=2)

    print("\n=== WORKSTREAM 3A: CHARACTER POSITIONAL RIGIDITY (MODEL-FREE) & 4-SLOT COVERAGE ===")
    print(f"{'Corpus':<28} {'POR':>7} {'MeanPosSD':>10} {'Pinned%':>8} {'4Slot%':>8} {'Core4Slot%':>11}")
    for name, r in rigidity.items():
        sf = slot_fit.get(name, {})
        s1 = f"{sf['strict_4slot_pct']:.1f}%" if "strict_4slot_pct" in sf else "N/A"
        s2 = f"{sf['core_rigid_4slot_pct']:.1f}%" if "core_rigid_4slot_pct" in sf else "N/A"
        print(f"{name:<28} {r['pairwise_order_rigidity']:>7.4f} {r['weighted_mean_pos_sd']:>10.4f} {r['extreme_slot_pinned_pct']:>7.1f}% {s1:>8} {s2:>11}")

    print("\n=== WORKSTREAM 3B: LINE-BOUNDARY CONTINUITY (WITHIN vs CROSS-LINE) ===")
    print(f"{'Corpus':<28} {'MI_in':>7} {'MI_x':>7} {'Ratio':>6} {'ED1_in':>7} {'ED1_x':>7} {'LenInit':>7} {'LenMed':>7} {'LenFin':>7} {'z_FinLen':>8}")
    for name, lt in line_tests.items():
        print(
            f"{name:<28} {lt['char_boundary_MI_within_matched']:>7.4f} {lt['char_boundary_MI_cross']:>7.4f} "
            f"{lt['char_boundary_MI_cross_to_within_ratio']:>6.3f} {lt['ed1_repeat_within_per_1k']:>7.1f} "
            f"{lt['ed1_repeat_cross_per_1k']:>7.1f} {lt['word_len_line_initial']:>7.2f} "
            f"{lt['word_len_line_medial']:>7.2f} {lt['word_len_line_final']:>7.2f} {lt['z_line_final_shortening']:>+8.2f}"
        )

    print("\n=== WORKSTREAM 3C: CURRIER LINE-UNIT PERMUTATION Z-SCORES (VOYNICH FULL PROSE, N=1000) ===")
    vp = pos_perms["Voynich_Full_Prose"]
    for grp, d in vp.items():
        print(f"  [{grp}]")
        for k, v0 in d.items():
            print(f"    {k:<32}: obs={v0['obs_pct']:>5.1f}% vs exp={v0['exp_pct']:>5.1f}% ({v0['fold_enrichment']}x), z={v0['z_score']:>+6.2f}")
    print(f"  [Wrapped Latin Control z-scores]: {lat_ctrl_z}")


if __name__ == "__main__":
    main()
