"""
Specialist 3 — 3-Channel Negative-Control Comparative Sieve (Track 8: Pre-Roman Spain)
======================================================================================
Channel A: Basque-Iberian Numeral Permutation Audit (Orduna 2005 / Ferrer i Jane 2009)
           + Hesperia 1,580-inscription Corpus Attestation Audit
Channel B: Core Lexicon, Suffixes & 4-Way Palaeohispanic Corpus Distance Matrix
Channel C: Blind Quantitative Audit of John T. Koch's "Tartessian = Celtic from the West"
           across 55 pure AEMAP stelae (HTML-sanitized in memory; 0 leaked Celtiberian)

Strict scientific neutrality & negative-control discipline:
- Every positive claim must clear Bonferroni correction AND beat all 4 unrelated outgroups
  (Finnish, Japanese, Swahili, Quechua).
- Every negative result, sparsity ceiling, or data-hygiene artifact is reported plainly.
"""

import collections
from functools import lru_cache
import html
import json
import math
import os
import random
import re
import time
import unicodedata
from itertools import combinations

import numpy as np
from scipy.stats import fisher_exact, binomtest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORPUS_PATH = os.path.join(BASE, "data", "palaeohispanic_corpus_clean.json")
BENCH_PATH = os.path.join(BASE, "data", "benchmarks_and_controls.json")
OUT_PATH = os.path.join(BASE, "data", "specialist3_comparative_sieve.json")

SEED = 20261217
RNG = np.random.default_rng(SEED)
PY_RNG = random.Random(SEED)


# =============================================================================
# 0. TEXT NORMALIZATION & IN-MEMORY DATA HYGIENE SANITIZATION
# =============================================================================

def strip_combining_keep_rs(s: str) -> str:
    out = []
    nfd = unicodedata.normalize("NFD", s)
    i = 0
    while i < len(nfd):
        ch = nfd[i]
        comb = []
        j = i + 1
        while j < len(nfd) and unicodedata.category(nfd[j]) == "Mn":
            comb.append(nfd[j])
            j += 1
        if ch in ("r", "R", "s", "S") and "\u0301" in comb:
            out.append(unicodedata.normalize("NFC", ch + "\u0301"))
        else:
            out.append(ch)
        i = j
    return "".join(out)


def ascii_fold(s: str) -> str:
    s = strip_combining_keep_rs(s).lower()
    repl = {
        "ŕ": "r", "ś": "s", "ḿ": "m", "ń": "n", "ñ": "n",
        "ç": "s", "δ": "d", "ι": "i", "π": "p", "φ": "p", "θ": "t",
    }
    for k, v in repl.items():
        s = s.replace(k, v)
    return re.sub(r"[^a-z]", "", s)


def collapse_tartessian_vowels(s: str) -> str:
    """Collapse Southwestern script homorganic redundant vowels after stops: baa->ba, kee->ke, etc."""
    return re.sub(r"([bptdkg])([aeiou])\2+", r"\1\2", s)


def sanitize_tartessian_record(rec: dict) -> tuple[dict, bool]:
    """Sanitize HTML tags/entities (<p>, <sup>, &nbsp;, &middot;) cleanly from raw_text."""
    raw_ins = rec.get("raw_text", "")
    had_html = bool(re.search(r"<[a-z/]|&[a-z]+;", raw_ins, re.I))
    t = html.unescape(raw_ins)
    t = re.sub(r"<[^>]+>", "", t)
    norm = strip_combining_keep_rs(t).lower()
    norm = re.sub(r"\[[^\]]*\]", " ", norm)
    for ch in ("(", ")", "[", "]"):
        norm = norm.replace(ch, "")
    for sep in ("|", "·", "\u0387", "\u00a0", "‑", "-", "•"):
        norm = norm.replace(sep, " ")
    toks_raw = [re.sub(r"[^a-zŕś]", "", w) for w in re.split(r"[\s.:;,/?]+", norm)]
    toks_raw = [w for w in toks_raw if w]
    cont_raw = "".join(toks_raw)
    cont_raw_ascii = ascii_fold(cont_raw)
    cont_col = collapse_tartessian_vowels(cont_raw_ascii)
    toks_col = [collapse_tartessian_vowels(ascii_fold(w)) for w in toks_raw]
    toks_col = [w for w in toks_col if w]
    clean = dict(rec)
    clean["had_html_contamination"] = had_html
    clean["old_collapsed"] = rec.get("scriptio_continua_collapsed", "")
    clean["scriptio_continua_raw"] = cont_raw_ascii
    clean["scriptio_continua_collapsed"] = cont_col
    clean["tokens_koch_raw"] = [ascii_fold(w) for w in toks_raw if ascii_fold(w)]
    clean["tokens_koch_collapsed"] = toks_col
    clean["char_len_raw"] = len(cont_raw_ascii)
    clean["char_len_collapsed"] = len(cont_col)
    return clean, had_html


def is_tally_i_token(tok: str) -> bool:
    return len(tok) >= 3 and set(tok) == {"i"}


# =============================================================================
# 1. TWO INDEPENDENT PHONETIC SIMILARITY METRICS
# =============================================================================

DIGRAPH_MAP = [
    ("tz", "C"), ("tx", "C"), ("ch", "C"), ("ts", "C"),
    ("sh", "S"), ("kw", "K"), ("qu", "K"), ("ll", "L"),
    ("ny", "N"), ("ng", "N"), ("ph", "p"), ("th", "t"), ("kh", "k"),
]

VOWELS = set("aeiou")
FRONT_V = set("ie")
BACK_V = set("ou")
LOW_V = set("a")

# Phonetic broad classes for ASJP-weighted Levenshtein
CLASS_GROUPS = {
    "p": "LAB", "b": "LAB", "f": "LAB", "v": "LAB",
    "t": "COR", "d": "COR",
    "k": "VEL", "g": "VEL", "q": "VEL", "x": "VEL", "K": "VEL",
    "s": "SIB", "z": "SIB", "S": "SIB", "C": "SIB",
    "r": "LIQ", "l": "LIQ", "L": "LIQ",
    "m": "NAS", "n": "NAS", "N": "NAS",
    "w": "GLI", "y": "GLI", "j": "GLI",
    "h": "GLO",
}

MANNER_GROUPS = {
    "p": "STOP", "b": "STOP", "t": "STOP", "d": "STOP", "k": "STOP", "g": "STOP", "q": "STOP", "K": "STOP",
    "f": "FRIC", "v": "FRIC", "s": "FRIC", "z": "FRIC", "S": "FRIC", "C": "FRIC", "x": "FRIC", "h": "FRIC",
    "m": "SON", "n": "SON", "N": "SON", "r": "SON", "l": "SON", "L": "SON", "w": "SON", "y": "SON", "j": "SON",
}

DOLGO_MAP = {
    "p": "P", "b": "P", "f": "P", "v": "P",
    "t": "T", "d": "T",
    "s": "S", "z": "S", "S": "S", "C": "S",
    "k": "K", "g": "K", "q": "K", "x": "K", "K": "K",
    "m": "M",
    "n": "N", "N": "N",
    "r": "R", "l": "R", "L": "R",
    "w": "W",
    "y": "J", "j": "J",
    "h": "",  # Standard Dolgopolsky drops glottal h
}


@lru_cache(maxsize=65536)
def to_phonetic_seq(word: str) -> str:
    w = ascii_fold(word)
    for dg, sym in DIGRAPH_MAP:
        w = w.replace(dg, sym)
    return w


@lru_cache(maxsize=65536)
def sub_cost_asjp(a: str, b: str) -> float:
    if a == b:
        return 0.0
    av, bv = a in VOWELS, b in VOWELS
    if av and bv:
        if (a in FRONT_V and b in FRONT_V) or (a in BACK_V and b in BACK_V):
            return 0.25
        return 0.35
    if av != bv:
        # Glide/vowel close pairs (u/w, i/y)
        if {a, b} in ({"u", "w"}, {"i", "y"}, {"i", "j"}, {"u", "v"}):
            return 0.35
        return 1.0
    ca, cb = CLASS_GROUPS.get(a, "O"), CLASS_GROUPS.get(b, "O")
    if ca == cb:
        return 0.35
    # Labial nasal m <-> labial stop b (Basque hamar / Iberian abar; m/b alternation)
    if {a, b} in ({"m", "b"}, {"m", "p"}, {"n", "t"}, {"n", "d"}, {"n", "r"}, {"n", "l"}, {"r", "t"}, {"r", "d"}):
        return 0.55
    ma, mb = MANNER_GROUPS.get(a, "X"), MANNER_GROUPS.get(b, "Y")
    if ma == mb:
        return 0.70
    return 1.0


def sim_asjp_lev(w1: str, w2: str, h_indel_cost: float = 0.5) -> float:
    """Metric 1: Normalized Phoneme-Class / ASJP-weighted Levenshtein similarity."""
    s1 = to_phonetic_seq(w1)
    s2 = to_phonetic_seq(w2)
    n, m = len(s1), len(s2)
    if n == 0 and m == 0:
        return 1.0
    if n == 0 or m == 0:
        return 0.0
    prev = [0.0] * (m + 1)
    for j in range(1, m + 1):
        prev[j] = prev[j - 1] + (h_indel_cost if s2[j - 1] == "h" else 1.0)
    for i in range(1, n + 1):
        c1 = s1[i - 1]
        del_c = h_indel_cost if c1 == "h" else 1.0
        curr = [prev[0] + del_c] + [0.0] * m
        for j in range(1, m + 1):
            c2 = s2[j - 1]
            ins_c = h_indel_cost if c2 == "h" else 1.0
            sc = sub_cost_asjp(c1, c2)
            curr[j] = min(prev[j] + del_c, curr[j - 1] + ins_c, prev[j - 1] + sc)
        prev = curr
    dist = prev[m]
    denom = max(n, m)
    return max(0.0, 1.0 - dist / denom)


def _plain_lev_sim(a: str, b: str) -> float:
    n, m = len(a), len(b)
    if n == 0 and m == 0:
        return 1.0
    if n == 0 or m == 0:
        return 0.0
    prev = list(range(m + 1))
    for i in range(1, n + 1):
        curr = [i] + [0] * m
        ai = a[i - 1]
        for j in range(1, m + 1):
            cost = 0 if ai == b[j - 1] else 1
            curr[j] = min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost)
        prev = curr
    return 1.0 - prev[m] / max(n, m)


@lru_cache(maxsize=65536)
def dolgo_skeletons(word: str) -> tuple[str, str]:
    s = to_phonetic_seq(word)
    cons = []
    vows = []
    for ch in s:
        if ch in VOWELS:
            if ch in FRONT_V:
                vows.append("I")
            elif ch in BACK_V:
                vows.append("U")
            else:
                vows.append("A")
        else:
            d = DOLGO_MAP.get(ch, "")
            if d:
                cons.append(d)
    # Collapse consecutive identical Dolgopolsky symbols (geminates)
    c_str = re.sub(r"(.)\1+", r"\1", "".join(cons))
    v_str = "".join(vows)
    return c_str, v_str


def sim_dolgo_cv(w1: str, w2: str) -> float:
    """Metric 2: Dolgopolsky Consonant-Skeleton (0.70) + Vowel-Class (0.30) feature similarity."""
    c1, v1 = dolgo_skeletons(w1)
    c2, v2 = dolgo_skeletons(w2)
    if not c1 and not c2:
        return _plain_lev_sim(v1, v2)
    c_sim = _plain_lev_sim(c1, c2) if (c1 and c2) else 0.0
    v_sim = _plain_lev_sim(v1, v2) if (v1 and v2) else (1.0 if (not v1 and not v2) else 0.0)
    return 0.70 * c_sim + 0.30 * v_sim


# =============================================================================
# 2. PERMUTATION ENGINE HELPERS
# =============================================================================

def exact_slot_permutation_stats(mat: np.ndarray, n_trials: int = 10000) -> dict:
    """
    Given an N x N pairwise similarity matrix mat[i, j] = sim(src[i], tgt[j]):
    - Observed score = mean(diag(mat))
    - Monte Carlo null (n_trials random permutations of columns)
    - Exact analytical mean & variance of trace(M[:, pi]) / N
    """
    n = mat.shape[0]
    obs = float(np.trace(mat) / n)
    # Vectorized Monte Carlo permutation
    idx = np.arange(n)
    null_scores = np.empty(n_trials, dtype=np.float64)
    for t in range(n_trials):
        perm = RNG.permutation(n)
        null_scores[t] = mat[idx, perm].mean()
    mc_mean = float(null_scores.mean())
    mc_std = float(null_scores.std(ddof=1))
    mc_z = float((obs - mc_mean) / mc_std) if mc_std > 1e-12 else 0.0
    mc_p = float((1 + np.sum(null_scores >= obs - 1e-12)) / (n_trials + 1))

    # Exact closed-form mean & variance of mean(M[i, pi(i)]) over all N! permutations
    exact_mean = float(mat.sum() / (n * n))
    row_sums = mat.sum(axis=1)
    col_sums = mat.sum(axis=0)
    total_sum = mat.sum()
    # Var(sum M[i, pi(i)]) = (1/(N-1)) * sum_{i,j} (M_ij - r_i/N - c_j/N + S/N^2)^2
    centered = mat - row_sums[:, None] / n - col_sums[None, :] / n + total_sum / (n * n)
    exact_var_sum = float((centered ** 2).sum() / (n - 1)) if n > 1 else 0.0
    exact_std = math.sqrt(exact_var_sum) / n
    exact_z = float((obs - exact_mean) / exact_std) if exact_std > 1e-12 else 0.0

    return {
        "observed": round(obs, 5),
        "mc_null_mean": round(mc_mean, 5),
        "mc_null_std": round(mc_std, 5),
        "mc_z": round(mc_z, 3),
        "mc_p": round(mc_p, 6),
        "exact_perm_mean": round(exact_mean, 5),
        "exact_perm_std": round(exact_std, 5),
        "exact_perm_z": round(exact_z, 3),
        "n_trials": n_trials,
    }


def ngram_counter(strings: list[str], n: int) -> collections.Counter:
    c = collections.Counter()
    for s in strings:
        if len(s) < n:
            continue
        for i in range(len(s) - n + 1):
            c[s[i:i + n]] += 1
    return c


def cosine_sim_counters(c1: collections.Counter, c2: collections.Counter) -> float:
    if not c1 or not c2:
        return 0.0
    keys = set(c1.keys()) & set(c2.keys())
    dot = sum(c1[k] * c2[k] for k in keys)
    n1 = math.sqrt(sum(v * v for v in c1.values()))
    n2 = math.sqrt(sum(v * v for v in c2.values()))
    return float(dot / (n1 * n2)) if (n1 > 0 and n2 > 0) else 0.0


def jsd_counters(c1: collections.Counter, c2: collections.Counter) -> float:
    """Jensen-Shannon Divergence in bits (range [0, 1], base 2)."""
    t1, t2 = sum(c1.values()), sum(c2.values())
    if t1 == 0 or t2 == 0:
        return 1.0
    keys = set(c1.keys()) | set(c2.keys())
    jsd = 0.0
    for k in keys:
        p = c1[k] / t1
        q = c2[k] / t2
        m = 0.5 * (p + q)
        if p > 0:
            jsd += 0.5 * p * math.log2(p / m)
        if q > 0:
            jsd += 0.5 * q * math.log2(q / m)
    return float(max(0.0, min(1.0, jsd)))


# =============================================================================
# 3. CHANNEL A — BASQUE-IBERIAN NUMERAL PERMUTATION & ATTESTATION AUDIT
# =============================================================================

def run_channel_a(ib_records: list[dict], bench: dict) -> dict:
    num_data = bench["numerals"]
    slots = num_data["slots"]
    ib_nums = [num_data["iberian_orduna_ferrer"][s] for s in slots]

    target_langs = [
        "basque_modern",
        "proto_basque_trask_michelena",
        "proto_celtic_control",
        "latin_control",
        "finnish_outgroup",
        "japanese_outgroup",
        "swahili_outgroup",
        "quechua_outgroup",
    ]
    outgroups = ["finnish_outgroup", "japanese_outgroup", "swahili_outgroup", "quechua_outgroup"]

    # Build length-bucketed pool of complete Iberian corpus tokens (excluding numeral stems & tallies)
    num_set = set(ib_nums)
    ib_pool_by_len = collections.defaultdict(list)
    ib_pool_all = []
    for r in ib_records:
        for tok in r["tokens_complete"]:
            f = ascii_fold(tok)
            if not f or is_tally_i_token(f) or len(f) < 2:
                continue
            if f in num_set:
                continue
            ib_pool_by_len[len(f)].append(f)
            ib_pool_all.append(f)
    # Deduplicate to unique types for fairer inventory-matched sampling (also check token-freq weighted)
    ib_types_by_len = {L: sorted(set(ws)) for L, ws in ib_pool_by_len.items()}

    def sample_length_matched_ib_words(target_words: list[str]) -> list[str]:
        sampled = []
        for w in target_words:
            L = len(w)
            cand = ib_types_by_len.get(L) or ib_types_by_len.get(L - 1) or ib_types_by_len.get(L + 1) or ib_pool_all
            sampled.append(cand[int(RNG.integers(0, len(cand)))])
        return sampled

    # Positive control calibration: Proto-Celtic vs Latin numerals
    pc_nums = [num_data["proto_celtic_control"][s] for s in slots]
    lat_nums = [num_data["latin_control"][s] for s in slots]
    pos_ctrl = {}
    for mname, mfn in [("asjp_lev", sim_asjp_lev), ("dolgo_cv", sim_dolgo_cv)]:
        mat = np.array([[mfn(a, b) for b in lat_nums] for a in pc_nums], dtype=np.float64)
        pos_ctrl[mname] = exact_slot_permutation_stats(mat, n_trials=10000)

    # Main 8-language audit across both metrics + both null models (10,000 trials each)
    # Also run strict h_indel_cost=1.0 robustness check on asjp_lev
    results_by_metric = {}
    metrics = [
        ("asjp_lev", lambda a, b: sim_asjp_lev(a, b, h_indel_cost=0.5)),
        ("dolgo_cv", sim_dolgo_cv),
        ("asjp_lev_strict_h1", lambda a, b: sim_asjp_lev(a, b, h_indel_cost=1.0)),
    ]

    # Pre-sample 10,000 sets of 10 length-matched random Iberian words (shared across languages for clean comparison)
    n_null_words = 10000
    rand_ib_word_sets = [sample_length_matched_ib_words(ib_nums) for _ in range(n_null_words)]
    # Precompute similarity cache for speed
    for mname, mfn in metrics:
        lang_res = {}
        # Cache mfn(ib_word, tgt_word) for unique words
        all_tgt_words = sorted({num_data[L][s] for L in target_langs for s in slots})
        all_rand_words = sorted({w for ws in rand_ib_word_sets for w in ws} | set(ib_nums))
        sim_cache = {}
        for rw in all_rand_words:
            for tw in all_tgt_words:
                sim_cache[(rw, tw)] = mfn(rw, tw)

        for lang in target_langs:
            tgt = [num_data[lang][s] for s in slots]
            mat = np.array([[sim_cache[(a, b)] for b in tgt] for a in ib_nums], dtype=np.float64)
            perm_stats = exact_slot_permutation_stats(mat, n_trials=10000)

            # Phonological-inventory-matched random Iberian word null (10,000 trials)
            obs = perm_stats["observed"]
            rw_null = np.empty(n_null_words, dtype=np.float64)
            for t, rws in enumerate(rand_ib_word_sets):
                rw_null[t] = sum(sim_cache[(rws[i], tgt[i])] for i in range(len(slots))) / len(slots)
            rw_mean = float(rw_null.mean())
            rw_std = float(rw_null.std(ddof=1))
            rw_z = float((obs - rw_mean) / rw_std) if rw_std > 1e-12 else 0.0
            rw_p = float((1 + np.sum(rw_null >= obs - 1e-12)) / (n_null_words + 1))

            # Slot-by-slot breakdown
            slot_sims = {
                slots[i]: {
                    "iberian": ib_nums[i],
                    "target": tgt[i],
                    "sim": round(float(mat[i, i]), 4),
                }
                for i in range(len(slots))
            }

            lang_res[lang] = {
                "slot_permutation_null": perm_stats,
                "bonferroni_p_8langs_perm": round(min(1.0, perm_stats["mc_p"] * 8), 6),
                "bonferroni_p_16tests_perm": round(min(1.0, perm_stats["mc_p"] * 16), 6),
                "random_iberian_word_null": {
                    "observed": round(obs, 5),
                    "null_mean": round(rw_mean, 5),
                    "null_std": round(rw_std, 5),
                    "z": round(rw_z, 3),
                    "p": round(rw_p, 6),
                    "bonferroni_p_8langs": round(min(1.0, rw_p * 8), 6),
                    "n_trials": n_null_words,
                },
                "slot_breakdown": slot_sims,
            }

        # Check outgroup clearance for Basque & Proto-Basque
        best_outgroup_obs = max(lang_res[og]["slot_permutation_null"]["observed"] for og in outgroups)
        best_outgroup_z = max(lang_res[og]["slot_permutation_null"]["mc_z"] for og in outgroups)
        results_by_metric[mname] = {
            "languages": lang_res,
            "best_outgroup_obs": round(best_outgroup_obs, 5),
            "best_outgroup_perm_z": round(best_outgroup_z, 3),
            "basque_modern_beats_all_outgroups_and_bonf": (
                lang_res["basque_modern"]["slot_permutation_null"]["observed"] > best_outgroup_obs
                and lang_res["basque_modern"]["bonferroni_p_8langs_perm"] < 0.05
                and lang_res["basque_modern"]["random_iberian_word_null"]["bonferroni_p_8langs"] < 0.05
            ),
            "proto_basque_beats_all_outgroups_and_bonf": (
                lang_res["proto_basque_trask_michelena"]["slot_permutation_null"]["observed"] > best_outgroup_obs
                and lang_res["proto_basque_trask_michelena"]["bonferroni_p_8langs_perm"] < 0.05
                and lang_res["proto_basque_trask_michelena"]["random_iberian_word_null"]["bonferroni_p_8langs"] < 0.05
            ),
        }

    # Sensitivity checks for Basque Modern & Proto-Basque:
    # (1) Leave-one-out slot importance, (2) Excluding 1=ban & 6=sei, (3) PLOMO-attested subset only
    sensitivity = {}
    subsets = {
        "exclude_1_ban_and_6_sei": [i for i, s in enumerate(slots) if s not in ("1", "6")],
        "plomo_attested_8_slots_excl_irur_sei": [i for i, s in enumerate(slots) if s not in ("3", "6")],
        "exact_standalone_attested_7_slots": [i for i, s in enumerate(slots) if s not in ("3", "6", "20")],
        "high_confidence_compound_core_6_slots": [i for i, s in enumerate(slots) if s in ("3", "4", "5", "7", "8", "10", "20")],
    }
    for sub_name, idxs in subsets.items():
        sensitivity[sub_name] = {"slots": [slots[i] for i in idxs]}
        for blang in ("basque_modern", "proto_basque_trask_michelena"):
            sensitivity[sub_name][blang] = {}
            tgt = [num_data[blang][slots[i]] for i in idxs]
            src = [ib_nums[i] for i in idxs]
            for mname, mfn in [("asjp_lev", sim_asjp_lev), ("dolgo_cv", sim_dolgo_cv)]:
                mat = np.array([[mfn(a, b) for b in tgt] for a in src], dtype=np.float64)
                st = exact_slot_permutation_stats(mat, n_trials=10000)
                sensitivity[sub_name][blang][mname] = {
                    "observed": st["observed"],
                    "mc_z": st["mc_z"],
                    "mc_p": st["mc_p"],
                    "bonf_p_8": round(min(1.0, st["mc_p"] * 8), 6),
                }

    # =========================================================================
    # CORPUS ATTESTATION AUDIT inside 1,580 Hesperia Iberian inscriptions
    # =========================================================================
    # Detect epigraphic tally marks cleanly (exclude editorial lacunae like [3], [1-2], [7])
    def has_epigraphic_tally(rec: dict) -> bool:
        raw = rec.get("raw_text", "")
        # Strip bracketed editorial lacunae [3], [1-2], [---], etc.
        no_lac = re.sub(r"\[[^\]]*\]", " ", raw)
        # Check for genuine epigraphic strokes (III+, I I, X, < / lt;, Π, pure-i tally tokens)
        if re.search(r"(?<![A-Za-z])I(?:\s*I){1,}(?![A-Za-z])", no_lac):
            return True
        if re.search(r"I{3,}", no_lac):
            return True
        if re.search(r"Xlt;|lt;|(?<![A-Za-z])X(?:\s*X)*(?![A-Za-z])|Π", no_lac):
            return True
        if any(is_tally_i_token(ascii_fold(t)) for t in rec["tokens_all"]):
            return True
        return False

    def has_salir(rec: dict) -> bool:
        return any("salir" in ascii_fold(t) for t in rec["tokens_all"])

    n_total_ib = len(ib_records)
    plomo_flags = [r.get("material") == "PLOMO" for r in ib_records]
    salir_flags = [has_salir(r) for r in ib_records]
    tally_flags = [has_epigraphic_tally(r) for r in ib_records]
    n_plomos = sum(plomo_flags)
    n_salir = sum(salir_flags)
    n_tally = sum(tally_flags)

    # Known orthographic / dual-system spelling variants in Hesperia
    variant_patterns = {
        "ban": ["ban"],
        "bin": ["bin"],
        "irur": ["irur", "ilur"],
        "laur": ["laur"],
        "borste": ["borste", "boste"],
        "sei": ["sei"],
        "sisbi": ["sisbi"],
        "sorse": ["sorse"],
        "abar": ["abar"],
        "orkei": ["orkei", "orgei", "okei"],
    }

    attestation_per_numeral = {}
    any_non_ban_bin_plomo_flags = [False] * n_total_ib
    for s in slots:
        stem = num_data["iberian_orduna_ferrer"][s]
        pats = variant_patterns[stem]
        exact_tok_all = 0
        exact_tok_comp = 0
        exact_ins = set()
        exact_plomo = set()
        sub_tok_all = 0
        sub_ins = set()
        sub_plomo = set()
        var_ins = set()
        var_plomo = set()
        co_salir_exact = set()
        co_salir_sub = set()
        co_tally_exact = set()
        co_tally_sub = set()
        example_tokens = []
        suspecta_hits = []

        for idx, r in enumerate(ib_records):
            rid = r["id"]
            is_pl = plomo_flags[idx]
            is_sa = salir_flags[idx]
            is_ta = tally_flags[idx]
            toks_all_f = [ascii_fold(t) for t in r["tokens_all"]]
            toks_comp_f = [ascii_fold(t) for t in r["tokens_complete"]]
            hit_ex = False
            hit_sub = False
            hit_var = False
            for raw_t, ft in zip(r["tokens_all"], toks_all_f):
                if ft == stem:
                    exact_tok_all += 1
                    hit_ex = True
                if stem in ft:
                    sub_tok_all += 1
                    hit_sub = True
                    if len(example_tokens) < 8:
                        example_tokens.append({"id": rid, "material": r.get("material"), "token": raw_t})
                if any(p in ft for p in pats):
                    hit_var = True
                    if p_extra := [p for p in pats if p != stem and p in ft]:
                        if len(example_tokens) < 12:
                            example_tokens.append({"id": rid, "material": r.get("material"), "token": raw_t, "variant": p_extra[0]})
            for ft in toks_comp_f:
                if ft == stem:
                    exact_tok_comp += 1
            if hit_ex:
                exact_ins.add(rid)
                if is_pl:
                    exact_plomo.add(rid)
                if is_sa:
                    co_salir_exact.add(rid)
                if is_ta:
                    co_tally_exact.add(rid)
            if hit_sub:
                sub_ins.add(rid)
                if is_pl:
                    sub_plomo.add(rid)
                if is_sa:
                    co_salir_sub.add(rid)
                if is_ta:
                    co_tally_sub.add(rid)
                if "SUSPECTA" in rid.upper():
                    suspecta_hits.append(rid)
            if hit_var:
                var_ins.add(rid)
                if is_pl:
                    var_plomo.add(rid)
                if stem not in ("ban", "bin"):
                    any_non_ban_bin_plomo_flags[idx] = True

        # Fisher's exact test for PLOMO enrichment (substring/variant)
        a_cell = len(var_plomo)
        b_cell = len(var_ins) - a_cell
        c_cell = n_plomos - a_cell
        d_cell = (n_total_ib - n_plomos) - b_cell
        fe_or, fe_p = fisher_exact([[a_cell, b_cell], [c_cell, d_cell]], alternative="greater")

        attestation_per_numeral[f"{s}={stem}"] = {
            "exact_tokens_all": exact_tok_all,
            "exact_tokens_complete": exact_tok_comp,
            "exact_inscriptions": len(exact_ins),
            "exact_plomo_inscriptions": len(exact_plomo),
            "substring_tokens_all": sub_tok_all,
            "substring_inscriptions": len(sub_ins),
            "substring_plomo_inscriptions": len(sub_plomo),
            "variant_inscriptions": len(var_ins),
            "variant_plomo_inscriptions": len(var_plomo),
            "variant_patterns_checked": pats,
            "plomo_enrichment_odds_ratio": round(float(fe_or), 3) if math.isfinite(fe_or) else "inf",
            "plomo_enrichment_fisher_p": round(float(fe_p), 6),
            "cooccurs_salir_exact_ins": len(co_salir_exact),
            "cooccurs_salir_substr_ins": len(co_salir_sub),
            "cooccurs_tally_exact_ins": len(co_tally_exact),
            "cooccurs_tally_substr_ins": len(co_tally_sub),
            "suspecta_hits": suspecta_hits,
            "sample_attestations": example_tokens[:8],
        }

    # Find explicit compound numeral chains (tokens containing >=2 distinct numeral stems/variants)
    compound_chains = []
    core_num_pats = [
        ("20", ["orkei", "orgei"]),
        ("10", ["abar"]),
        ("8", ["sorse"]),
        ("7", ["sisbi"]),
        ("5", ["borste"]),
        ("4", ["laur"]),
        ("3", ["irur"]),
    ]
    for r in ib_records:
        for raw_t in r["tokens_all"]:
            ft = ascii_fold(raw_t)
            matched_vals = []
            for val, ps in core_num_pats:
                if any(p in ft for p in ps):
                    matched_vals.append(val)
            if len(matched_vals) >= 2:
                compound_chains.append({
                    "id": r["id"],
                    "refMLH": r.get("refMLH"),
                    "material": r.get("material"),
                    "token": raw_t,
                    "folded": ft,
                    "numeral_components": matched_vals,
                    "has_salir": has_salir(r),
                    "has_tally": has_epigraphic_tally(r),
                })

    # Overall PLOMO enrichment of non-(ban/bin) numeral variants
    a2 = sum(1 for i in range(n_total_ib) if any_non_ban_bin_plomo_flags[i] and plomo_flags[i])
    b2 = sum(1 for i in range(n_total_ib) if any_non_ban_bin_plomo_flags[i] and not plomo_flags[i])
    c2 = n_plomos - a2
    d2 = (n_total_ib - n_plomos) - b2
    agg_or, agg_p = fisher_exact([[a2, b2], [c2, d2]], alternative="greater")

    # Also salir & tally enrichment on PLOMO
    salir_on_plomo = sum(1 for i in range(n_total_ib) if salir_flags[i] and plomo_flags[i])

    return {
        "positive_control_proto_celtic_vs_latin": pos_ctrl,
        "metrics": results_by_metric,
        "sensitivity_subsets": sensitivity,
        "corpus_attestation_audit": {
            "total_iberian_inscriptions": n_total_ib,
            "total_plomo_lead_plaques": n_plomos,
            "total_salir_inscriptions": n_salir,
            "salir_on_plomo_count": salir_on_plomo,
            "total_epigraphic_tally_inscriptions": n_tally,
            "aggregate_non_ban_bin_plomo_enrichment": {
                "plomo_with_numeral_variant": a2,
                "non_plomo_with_numeral_variant": b2,
                "odds_ratio": round(float(agg_or), 3),
                "fisher_p": round(float(agg_p), 8),
            },
            "per_numeral": attestation_per_numeral,
            "attested_compound_numeral_chains": compound_chains,
        },
    }


# =============================================================================
# 4. CHANNEL B — CORE LEXICON, SUFFIXES & 4-WAY CORPUS DISTANCE MATRIX
# =============================================================================

def run_channel_b(ib_records, cb_records, lu_records, ta_records, bench) -> dict:
    core_rows = bench["core_lexicon"]
    lang_names = ["basque", "proto_celtic", "latin", "finnish", "japanese", "swahili", "quechua"]
    outgroups = ["finnish", "japanese", "swahili", "quechua"]

    # Map concept -> {lang: word}
    concept_map = {}
    lexicon_by_lang = {L: [] for L in lang_names}
    for row in core_rows:
        concept = row[0]
        concept_map[concept] = {}
        for idx, L in enumerate(lang_names):
            concept_map[concept][L] = row[idx + 1]
            lexicon_by_lang[L].append(row[idx + 1])

    # Positive control on 65-word core lexicon: Proto-Celtic vs Latin (10,000-trial slot permutation)
    pc_lex = lexicon_by_lang["proto_celtic"]
    lat_lex = lexicon_by_lang["latin"]
    pos_ctrl_lex = {}
    for mname, mfn in [("asjp_lev", sim_asjp_lev), ("dolgo_cv", sim_dolgo_cv)]:
        mat = np.array([[mfn(a, b) for b in lat_lex] for a in pc_lex], dtype=np.float64)
        pos_ctrl_lex[mname] = exact_slot_permutation_stats(mat, n_trials=10000)

    # -------------------------------------------------------------------------
    # B1: Matched-Concept Core Lexicon Scoring (excluding numerals & anthroponyms!)
    # -------------------------------------------------------------------------
    # Strict consensus non-anthroponym set (4 undisputed concepts)
    strict_4 = [
        ("iltir", "city_town"),
        ("salir", "silver"),
        ("ekiar", "make_do"),
        ("seltar", "grave_tomb"),
    ]
    # Including eban under both competing funerary hypotheses ('stone' vs 'son_child') + ars='city_town'
    consensus_with_eban_stone = strict_4 + [("eban", "stone")]
    consensus_with_eban_son = strict_4 + [("eban", "son_child")]
    # Expanded contextual set including proposed_vasconic (beles='black', biskar='mountain') — clearly labeled!
    expanded_with_proposed = strict_4 + [("eban", "stone"), ("beles", "black"), ("biskar", "mountain")]

    concept_sets = {
        "strict_consensus_4_non_anthroponym": strict_4,
        "consensus_5_eban_as_stone": consensus_with_eban_stone,
        "consensus_5_eban_as_son": consensus_with_eban_son,
        "expanded_7_incl_beles_biskar_proposed": expanded_with_proposed,
    }

    # Also build Proto-Basque control words for the matched concepts (Michelena/Trask reconstructions)
    proto_basque_matched = {
        "city_town": "ili",      # Pre-Basque *ili -> iri
        "silver": "zilar",       # Proto-Basque *zilar (possibly Wanderwort)
        "make_do": "egin",       # Proto-Basque *egin
        "grave_tomb": "hobi",    # Proto-Basque *hobi / hilobi
        "stone": "harri",        # Proto-Basque *harri / *karri
        "son_child": "seme",     # Aquitanian SEMBE- / *senbe
        "black": "bel",          # Pre-Basque *bel-tz (Aquitanian BELEX)
        "mountain": "mendi",     # Note: core_lexicon concept is mountain=mendi (not bizkar 'ridge')
    }

    # Length-matched Iberian complete corpus types for random-word null
    anthro_set = set(bench["untermann_anthroponym_elements"])
    num_set = set(bench["numerals"]["iberian_orduna_ferrer"].values())
    ib_clean_types_by_len = collections.defaultdict(list)
    ib_clean_types_all = []
    ib_freq_counter = collections.Counter()
    for r in ib_records:
        for t in r["tokens_complete"]:
            f = ascii_fold(t)
            if not f or is_tally_i_token(f) or len(f) < 3:
                continue
            ib_freq_counter[f] += 1
    for f in sorted(ib_freq_counter.keys()):
        if f not in num_set:
            ib_clean_types_by_len[len(f)].append(f)
            ib_clean_types_all.append(f)

    n_concepts = len(core_rows)
    b1_results = {}
    for set_name, pairs in concept_sets.items():
        k = len(pairs)
        ib_words = [p[0] for p in pairs]
        c_names = [p[1] for p in pairs]
        b1_results[set_name] = {"pairs": pairs, "metrics": {}}

        for mname, mfn in [("asjp_lev", sim_asjp_lev), ("dolgo_cv", sim_dolgo_cv)]:
            lang_out = {}
            for lang in lang_names:
                all_lang_words = lexicon_by_lang[lang]  # 65 words
                matched_tgt = [concept_map[c][lang] for c in c_names]
                obs_sims = [mfn(ib_words[i], matched_tgt[i]) for i in range(k)]
                obs_mean = float(np.mean(obs_sims))

                # 10,000-trial concept-permutation null: sample k distinct random concepts from 65-word lexicon
                # Precompute k x 65 matrix!
                mat_k65 = np.array([[mfn(ib_words[i], w) for w in all_lang_words] for i in range(k)], dtype=np.float64)
                null_c = np.empty(10000, dtype=np.float64)
                row_idx = np.arange(k)
                for t in range(10000):
                    cols = RNG.choice(n_concepts, size=k, replace=False)
                    null_c[t] = mat_k65[row_idx, cols].mean()
                nc_mean = float(null_c.mean())
                nc_std = float(null_c.std(ddof=1))
                nc_z = float((obs_mean - nc_mean) / nc_std) if nc_std > 1e-12 else 0.0
                nc_p = float((1 + np.sum(null_c >= obs_mean - 1e-12)) / 10001)

                # 10,000-trial random length-matched Iberian corpus word null
                null_w = np.empty(10000, dtype=np.float64)
                # Precompute similarity of each target word to candidate pool of matching length
                cand_sims = []
                for i in range(k):
                    L = len(ib_words[i])
                    cands = ib_clean_types_by_len.get(L) or ib_clean_types_by_len.get(L - 1) or ib_clean_types_all
                    cand_sims.append(np.array([mfn(cw, matched_tgt[i]) for cw in cands], dtype=np.float64))
                for t in range(10000):
                    s_sum = 0.0
                    for i in range(k):
                        arr = cand_sims[i]
                        s_sum += arr[int(RNG.integers(0, len(arr)))]
                    null_w[t] = s_sum / k
                nw_mean = float(null_w.mean())
                nw_std = float(null_w.std(ddof=1))
                nw_z = float((obs_mean - nw_mean) / nw_std) if nw_std > 1e-12 else 0.0
                nw_p = float((1 + np.sum(null_w >= obs_mean - 1e-12)) / 10001)

                lang_out[lang] = {
                    "observed": round(obs_mean, 5),
                    "pair_sims": {f"{ib_words[i]}={c_names[i]}({matched_tgt[i]})": round(obs_sims[i], 4) for i in range(k)},
                    "concept_perm_null": {
                        "mean": round(nc_mean, 5), "std": round(nc_std, 5),
                        "z": round(nc_z, 3), "p": round(nc_p, 6),
                        "bonf_p_7": round(min(1.0, nc_p * 7), 6),
                    },
                    "random_ib_word_null": {
                        "mean": round(nw_mean, 5), "std": round(nw_std, 5),
                        "z": round(nw_z, 3), "p": round(nw_p, 6),
                        "bonf_p_7": round(min(1.0, nw_p * 7), 6),
                    },
                }

            # Also evaluate Proto-Basque reconstruction for the same concept set (for reference)
            pb_tgt = [proto_basque_matched[c] for c in c_names]
            pb_obs = float(np.mean([mfn(ib_words[i], pb_tgt[i]) for i in range(k)]))
            best_og = max(lang_out[og]["observed"] for og in outgroups)
            b1_results[set_name]["metrics"][mname] = {
                "languages": lang_out,
                "proto_basque_ref_observed": round(pb_obs, 5),
                "proto_basque_pair_sims": {f"{ib_words[i]}={c_names[i]}({pb_tgt[i]})": round(mfn(ib_words[i], pb_tgt[i]), 4) for i in range(k)},
                "best_outgroup_obs": round(best_og, 5),
                "basque_clears_bonf_and_outgroups": (
                    lang_out["basque"]["observed"] > best_og
                    and lang_out["basque"]["concept_perm_null"]["bonf_p_7"] < 0.05
                    and lang_out["basque"]["random_ib_word_null"]["bonf_p_7"] < 0.05
                ),
            }

    # -------------------------------------------------------------------------
    # B2: Whole-Lexicon Best-Match Sieve (unaligned 65-word search, 10,000-trial null)
    # -------------------------------------------------------------------------
    # Set 1: Non-numeral, non-anthroponym contextual Iberian stems from benchmarks
    contextual_non_num_non_anthro = [
        x["word"] for x in bench["iberian_contextual_words"]
        if "numeral" not in x["status"] and x["word"] not in ("ban", "beles")
    ]
    # Set 2: Top 50 frequent complete Iberian stems (len >= 4, excluding Untermann anthroponyms & numerals)
    top50_non_anthro = []
    for w, cnt in ib_freq_counter.most_common(500):
        if len(w) < 4:
            continue
        if w in num_set or w in anthro_set:
            continue
        # Exclude obvious compound personal names made of 2 Untermann elements
        if any(w.startswith(a) and w[len(a):] in anthro_set for a in anthro_set if len(a) >= 3 and len(w) > len(a) + 2):
            continue
        top50_non_anthro.append(w)
        if len(top50_non_anthro) >= 50:
            break

    b2_results = {}
    for sname, stems in [
        ("contextual_11_non_num_non_anthro", contextual_non_num_non_anthro),
        ("corpus_top50_non_anthro_stems", top50_non_anthro),
    ]:
        b2_results[sname] = {"n_stems": len(stems), "stems_sample": stems[:15], "metrics": {}}
        for mname, mfn in [("asjp_lev", sim_asjp_lev), ("dolgo_cv", sim_dolgo_cv)]:
            lang_sieve = {}
            # Precompute best-match score for each stem against each language's 65-word lexicon
            # AND compare against a 10,000-trial character-shuffled null of the exact same stems!
            n_shuf_pool = 50
            shuffled_pools = []
            for st in stems:
                chars = list(st)
                shufs = []
                for _ in range(n_shuf_pool):
                    PY_RNG.shuffle(chars)
                    shufs.append("".join(chars))
                shuffled_pools.append(shufs)

            for lang in lang_names:
                lex = lexicon_by_lang[lang]
                obs_bests = []
                top_matches = []
                for st in stems:
                    sims = [(mfn(st, lw), lw, core_rows[idx][0]) for idx, lw in enumerate(lex)]
                    best_s, best_w, best_c = max(sims, key=lambda x: x[0])
                    obs_bests.append(best_s)
                    top_matches.append((st, best_w, best_c, round(best_s, 4)))
                obs_mean = float(np.mean(obs_bests))

                # Precompute best-match scores for the n_shuf_pool shuffled variants of each stem
                shuf_best_mat = np.zeros((len(stems), n_shuf_pool), dtype=np.float64)
                for i, shufs in enumerate(shuffled_pools):
                    for j, sh in enumerate(shufs):
                        shuf_best_mat[i, j] = max(mfn(sh, lw) for lw in lex)
                # 10,000-trial Monte Carlo null picking 1 shuffled variant per stem
                rand_cols = RNG.integers(0, n_shuf_pool, size=(10000, len(stems)))
                row_idx = np.arange(len(stems))[None, :]
                null_means = shuf_best_mat[row_idx, rand_cols].mean(axis=1)
                n_mean = float(null_means.mean())
                n_std = float(null_means.std(ddof=1))
                z_val = float((obs_mean - n_mean) / n_std) if n_std > 1e-12 else 0.0
                p_val = float((1 + np.sum(null_means >= obs_mean - 1e-12)) / 10001)

                top_matches.sort(key=lambda x: -x[3])
                lang_sieve[lang] = {
                    "mean_best_match": round(obs_mean, 5),
                    "shuf_null_mean": round(n_mean, 5),
                    "shuf_null_std": round(n_std, 5),
                    "z_vs_shuffled": round(z_val, 3),
                    "p_vs_shuffled": round(p_val, 6),
                    "bonf_p_7": round(min(1.0, p_val * 7), 6),
                    "top_5_hits": top_matches[:5],
                }

            # Also check Basque minus best outgroup (paired across stems!)
            best_og_name = max(outgroups, key=lambda og: lang_sieve[og]["mean_best_match"])
            best_og_score = lang_sieve[best_og_name]["mean_best_match"]
            b2_results[sname]["metrics"][mname] = {
                "languages": lang_sieve,
                "best_outgroup": best_og_name,
                "best_outgroup_score": round(best_og_score, 5),
                "basque_beats_all_outgroups": lang_sieve["basque"]["mean_best_match"] > best_og_score,
                "basque_clears_bonf_and_outgroups": (
                    lang_sieve["basque"]["mean_best_match"] > best_og_score
                    and lang_sieve["basque"]["bonf_p_7"] < 0.05
                ),
            }

    # -------------------------------------------------------------------------
    # B3: 4-Way Palaeohispanic Corpus Distance Matrix
    # -------------------------------------------------------------------------
    def lu_fold(s: str) -> str:
        # Fold Latin consonantal/vocalic v -> u for fair epigraphic comparison
        return ascii_fold(s).replace("v", "u")

    corpora_docs = {
        "IBERIAN": [
            "".join(ascii_fold(t) for t in r["tokens_all"] if not is_tally_i_token(ascii_fold(t)))
            for r in ib_records
        ],
        "CELTIBERIAN": [
            "".join(ascii_fold(t) for t in r["tokens_all"])
            for r in cb_records
        ],
        "LUSITANIAN": [
            "".join(lu_fold(t) for t in r["tokens_all"])
            for r in lu_records
        ],
        "TARTESSIAN_RAW": [r["scriptio_continua_raw"] for r in ta_records],
        "TARTESSIAN_COLLAPSED": [r["scriptio_continua_collapsed"] for r in ta_records],
    }
    # Filter empty strings
    corpora_docs = {k: [s for s in v if len(s) >= 2] for k, v in corpora_docs.items()}

    corpora_tokens = {
        "IBERIAN": [ascii_fold(t) for r in ib_records for t in r["tokens_complete"]
                    if len(ascii_fold(t)) >= 4 and not is_tally_i_token(ascii_fold(t))],
        "CELTIBERIAN": [ascii_fold(t) for r in cb_records for t in r["tokens_complete"] if len(ascii_fold(t)) >= 4],
        "LUSITANIAN": [lu_fold(t) for r in lu_records for t in r["tokens_complete"] if len(lu_fold(t)) >= 4],
        "TARTESSIAN_RAW": [w for r in ta_records for w in r["tokens_koch_raw"] if len(w) >= 4],
        "TARTESSIAN_COLLAPSED": [w for r in ta_records for w in r["tokens_koch_collapsed"] if len(w) >= 4],
    }

    cnames = list(corpora_docs.keys())
    ng2 = {k: ngram_counter(corpora_docs[k], 2) for k in cnames}
    ng3 = {k: ngram_counter(corpora_docs[k], 3) for k in cnames}
    suf2 = {k: collections.Counter(t[-2:] for t in corpora_tokens[k]) for k in cnames}
    suf3 = {k: collections.Counter(t[-3:] for t in corpora_tokens[k]) for k in cnames}
    types4 = {k: set(corpora_tokens[k]) for k in cnames}

    matrix_pairs = {}
    for c1, c2 in combinations(cnames, 2):
        shared = sorted(types4[c1] & types4[c2])
        union_n = len(types4[c1] | types4[c2])
        min_n = min(len(types4[c1]), len(types4[c2]))
        key = f"{c1}__vs__{c2}"
        matrix_pairs[key] = {
            "char_2gram_cosine": round(cosine_sim_counters(ng2[c1], ng2[c2]), 4),
            "char_2gram_jsd": round(jsd_counters(ng2[c1], ng2[c2]), 4),
            "char_3gram_cosine": round(cosine_sim_counters(ng3[c1], ng3[c2]), 4),
            "char_3gram_jsd": round(jsd_counters(ng3[c1], ng3[c2]), 4),
            "suffix_2char_cosine": round(cosine_sim_counters(suf2[c1], suf2[c2]), 4),
            "suffix_2char_jsd": round(jsd_counters(suf2[c1], suf2[c2]), 4),
            "suffix_3char_cosine": round(cosine_sim_counters(suf3[c1], suf3[c2]), 4),
            "suffix_3char_jsd": round(jsd_counters(suf3[c1], suf3[c2]), 4),
            "shared_stem_types_ge4": len(shared),
            "jaccard_stem_ge4": round(len(shared) / union_n, 5) if union_n else 0.0,
            "overlap_coeff_stem_ge4": round(len(shared) / min_n, 5) if min_n else 0.0,
            "shared_stems_sample": shared[:25],
        }

    # Vectorized document-level 500-trial bootstrap 95% CIs on Tartessian vs IB / CB / LU (2-gram & 3-gram)
    boot_ci = {}
    boot_keys = ["IBERIAN", "CELTIBERIAN", "LUSITANIAN", "TARTESSIAN_COLLAPSED", "TARTESSIAN_RAW"]

    def build_doc_ngram_matrix(docs_dict, n):
        vocab = sorted({g for k in boot_keys for g in ngram_counter(docs_dict[k], n).keys()})
        v2i = {g: i for i, g in enumerate(vocab)}
        mats = {}
        for k in boot_keys:
            M = np.zeros((len(docs_dict[k]), len(vocab)), dtype=np.float32)
            for row_i, d in enumerate(docs_dict[k]):
                for pos in range(len(d) - n + 1):
                    M[row_i, v2i[d[pos:pos + n]]] += 1.0
            mats[k] = M
        return mats

    mat2 = build_doc_ngram_matrix(corpora_docs, 2)
    mat3 = build_doc_ngram_matrix(corpora_docs, 3)

    def vec_cos_jsd(v1: np.ndarray, v2: np.ndarray) -> tuple[float, float]:
        n1 = float(np.linalg.norm(v1))
        n2 = float(np.linalg.norm(v2))
        cos = float(np.dot(v1, v2) / (n1 * n2)) if (n1 > 0 and n2 > 0) else 0.0
        s1, s2 = float(v1.sum()), float(v2.sum())
        if s1 == 0 or s2 == 0:
            return cos, 1.0
        p = v1 / s1
        q = v2 / s2
        m = 0.5 * (p + q)
        mask_p = p > 0
        mask_q = q > 0
        jsd = 0.5 * float(np.sum(p[mask_p] * np.log2(p[mask_p] / m[mask_p]))) + 0.5 * float(np.sum(q[mask_q] * np.log2(q[mask_q] / m[mask_q])))
        return cos, max(0.0, min(1.0, jsd))

    n_boot = 500
    for ta_var in ("TARTESSIAN_COLLAPSED", "TARTESSIAN_RAW"):
        boot_ci[ta_var] = {}
        n_ta = mat2[ta_var].shape[0]
        for ref in ("IBERIAN", "CELTIBERIAN", "LUSITANIAN"):
            n_ref = mat2[ref].shape[0]
            c2_vals, j2_vals, c3_vals, j3_vals = [], [], [], []
            for _ in range(n_boot):
                ti = RNG.integers(0, n_ta, size=n_ta)
                ri = RNG.integers(0, n_ref, size=n_ref)
                c2, j2 = vec_cos_jsd(mat2[ta_var][ti].sum(axis=0), mat2[ref][ri].sum(axis=0))
                c3, j3 = vec_cos_jsd(mat3[ta_var][ti].sum(axis=0), mat3[ref][ri].sum(axis=0))
                c2_vals.append(c2); j2_vals.append(j2)
                c3_vals.append(c3); j3_vals.append(j3)
            boot_ci[ta_var][ref] = {
                "char_2gram_cosine_95ci": [round(float(np.percentile(c2_vals, 2.5)), 4), round(float(np.percentile(c2_vals, 97.5)), 4)],
                "char_2gram_jsd_95ci": [round(float(np.percentile(j2_vals, 2.5)), 4), round(float(np.percentile(j2_vals, 97.5)), 4)],
                "char_3gram_cosine_95ci": [round(float(np.percentile(c3_vals, 2.5)), 4), round(float(np.percentile(c3_vals, 97.5)), 4)],
                "char_3gram_jsd_95ci": [round(float(np.percentile(j3_vals, 2.5)), 4), round(float(np.percentile(j3_vals, 97.5)), 4)],
            }

    corpus_summary = {
        k: {
            "n_docs": len(corpora_docs[k]),
            "total_chars": sum(len(s) for s in corpora_docs[k]),
            "n_complete_tokens_ge4": len(corpora_tokens[k]),
            "n_unique_types_ge4": len(types4[k]),
            "top_10_suf2": suf2[k].most_common(10),
            "top_10_suf3": suf3[k].most_common(10),
        }
        for k in cnames
    }

    return {
        "positive_control_core_lexicon_pc_vs_latin": pos_ctrl_lex,
        "b1_matched_concept_lexicon": b1_results,
        "b2_whole_lexicon_best_match_sieve": b2_results,
        "b3_four_way_corpus_distance": {
            "corpus_summary": corpus_summary,
            "pairwise_distances": matrix_pairs,
            "bootstrap_95ci_tartessian": boot_ci,
        },
    }


# =============================================================================
# 5. CHANNEL C — BLIND AUDIT OF JOHN T. KOCH'S "TARTESSIAN = CELTIC"
# =============================================================================

def phonotactic_profile(strings: list[str]) -> dict:
    s = "".join(strings)
    n = len(s)
    if n == 0:
        return {}
    vows = set("aeiou")
    stops = set("bptdkgqc")
    sonor = set("mnlr")
    sibil = set("szx")
    v_cnt = sum(1 for ch in s if ch in vows)
    st_cnt = sum(1 for ch in s if ch in stops)
    so_cnt = sum(1 for ch in s if ch in sonor)
    si_cnt = sum(1 for ch in s if ch in sibil)
    p_cnt = s.count("p")
    m_cnt = s.count("m")
    f_cnt = s.count("f")
    r_cnt = s.count("r")
    n_cnt = s.count("n")
    # Transitions within each doc
    tot_tr = 0
    cv_tr = 0
    cc_tr = 0
    vv_tr = 0
    for doc in strings:
        for i in range(len(doc) - 1):
            a_v = doc[i] in vows
            b_v = doc[i + 1] in vows
            tot_tr += 1
            if (not a_v) and b_v:
                cv_tr += 1
            elif (not a_v) and (not b_v):
                cc_tr += 1
            elif a_v and b_v:
                vv_tr += 1
    return {
        "total_chars": n,
        "vowel_rate": round(v_cnt / n, 4),
        "stop_rate": round(st_cnt / n, 4),
        "sonorant_rate": round(so_cnt / n, 4),
        "sibilant_rate": round(si_cnt / n, 4),
        "p_rate": round(p_cnt / n, 5),
        "p_count": p_cnt,
        "m_rate": round(m_cnt / n, 4),
        "f_rate": round(f_cnt / n, 5),
        "r_rate": round(r_cnt / n, 4),
        "n_rate": round(n_cnt / n, 4),
        "cv_transition_rate": round(cv_tr / tot_tr, 4) if tot_tr else 0.0,
        "cc_cluster_rate": round(cc_tr / tot_tr, 4) if tot_tr else 0.0,
        "vv_hiatus_rate": round(vv_tr / tot_tr, 4) if tot_tr else 0.0,
    }


def phonotactic_vec(prof: dict) -> np.ndarray:
    keys = [
        "vowel_rate", "stop_rate", "sonorant_rate", "sibilant_rate",
        "p_rate", "m_rate", "f_rate", "r_rate", "n_rate",
        "cv_transition_rate", "cc_cluster_rate", "vv_hiatus_rate",
    ]
    return np.array([prof[k] for k in keys], dtype=np.float64)


def sliding_window_root_hits(docs: list[str], roots: list[str]) -> dict:
    """Count total substring hits, covered character fraction, and unique roots hit across unsegmented continua."""
    total_chars = sum(len(d) for d in docs)
    total_hits = 0
    covered_chars = 0
    unique_roots_hit = set()
    root_counts = collections.Counter()
    for d in docs:
        mask = bytearray(len(d))
        for rt in roots:
            start = 0
            L = len(rt)
            while True:
                pos = d.find(rt, start)
                if pos == -1:
                    break
                total_hits += 1
                unique_roots_hit.add(rt)
                root_counts[rt] += 1
                for k in range(pos, pos + L):
                    mask[k] = 1
                start = pos + 1
        covered_chars += sum(mask)
    return {
        "total_hits": total_hits,
        "hits_per_1000_chars": round(1000.0 * total_hits / total_chars, 3) if total_chars else 0.0,
        "char_coverage_frac": round(covered_chars / total_chars, 4) if total_chars else 0.0,
        "unique_roots_hit": len(unique_roots_hit),
        "n_roots_tested": len(roots),
        "top_roots": root_counts.most_common(12),
    }


def compile_root_ending_matcher(root_set: set[str], ending_set: set[str]):
    """Precompile fast matchers for identical root-substring & suffix checks."""
    roots_ge3 = [rt for rt in root_set if len(rt) >= 3]
    root_re = re.compile("|".join(re.escape(rt) for rt in sorted(roots_ge3, key=len, reverse=True))) if roots_ge3 else None
    ends_by_len = collections.defaultdict(set)
    for en in ending_set:
        if len(en) >= 2:
            ends_by_len[len(en)].add(en)
    end_lens = sorted(ends_by_len.keys())
    return root_set, roots_ge3, root_re, ends_by_len, end_lens


def greedy_dp_celtic_chop_fast(s: str, matcher, min_len: int = 2, max_len: int = 10) -> tuple[int, int, int]:
    """
    Fast exact DP segmenter simulating a Celtic-seeking editor ('petitio principii' test).
    Precomputes root hit intervals once per string for ~50x speedup with identical results.
    """
    n = len(s)
    if n == 0:
        return 0, 0, 0
    root_set, roots_ge3, _root_re, ends_by_len, end_lens = matcher

    # Find all root spans (start, end) in s once
    spans = []
    for rt in roots_ge3:
        L = len(rt)
        pos = s.find(rt)
        while pos != -1:
            spans.append((pos, pos + L))
            pos = s.find(rt, pos + 1)

    # Precompute ending flags at each position i (prefix s[:i] ends with an ending of len eL)
    # end_at[i] stores minimum ending length matching s[:i], or 999 if none
    end_min_len = [999] * (n + 1)
    for eL in end_lens:
        eset_L = ends_by_len[eL]
        for i in range(eL, n + 1):
            if end_min_len[i] == 999 and s[i - eL:i] in eset_L:
                end_min_len[i] = eL

    neg_inf = -1e9
    dp = [neg_inf] * (n + 1)
    back = [-1] * (n + 1)
    dp[0] = 0.0
    for i in range(1, n + 1):
        lo = max(0, i - max_len)
        hi = max(0, i - min_len) if i >= min_len else 0
        emin = end_min_len[i]
        # Filter spans that end <= i
        for j in range(lo, hi + 1):
            pj = dp[j]
            if pj <= -1e8:
                continue
            L = i - j
            has_r = False
            if spans:
                for a, b in spans:
                    if a >= j and b <= i:
                        has_r = True
                        break
            if not has_r and L < 3 and s[j:i] in root_set:
                has_r = True
            has_e = (emin <= L)
            sc = (1.0 if has_r else 0.0) + (0.6 if has_e else 0.0) + (0.05 if 3 <= L <= 6 else 0.0)
            cand = pj + sc
            if cand > dp[i]:
                dp[i] = cand
                back[i] = j
        if back[i] == -1 and dp[i - 1] > -1e8:
            dp[i] = dp[i - 1] - 0.1
            back[i] = i - 1

    n_tok = 0
    r_hits = 0
    e_hits = 0
    cur = n
    while cur > 0:
        prev = back[cur]
        if prev < 0:
            prev = cur - 1
        L = cur - prev
        n_tok += 1
        has_r = False
        for a, b in spans:
            if a >= prev and b <= cur:
                has_r = True
                break
        if not has_r and L < 3 and s[prev:cur] in root_set:
            has_r = True
        if has_r:
            r_hits += 1
        if end_min_len[cur] <= L:
            e_hits += 1
        cur = prev
    return n_tok, r_hits, e_hits


def run_channel_c(ib_records, cb_records, lu_records, ta_records, bench) -> dict:
    def lu_fold(s: str) -> str:
        return ascii_fold(s).replace("v", "u")

    # Build continua for all reference languages
    ib_docs = ["".join(ascii_fold(t) for t in r["tokens_all"] if not is_tally_i_token(ascii_fold(t))) for r in ib_records]
    ib_docs = [d for d in ib_docs if len(d) >= 2]
    cb_docs = ["".join(ascii_fold(t) for t in r["tokens_all"]) for r in cb_records]
    cb_docs = [d for d in cb_docs if len(d) >= 2]
    lu_docs = ["".join(lu_fold(t) for t in r["tokens_all"]) for r in lu_records]
    lu_docs = [d for d in lu_docs if len(d) >= 2]

    ta_raw_docs = [r["scriptio_continua_raw"] for r in ta_records]
    ta_col_docs = [r["scriptio_continua_collapsed"] for r in ta_records]

    # Lexicon-based continua for 4 outgroups + Basque + Proto-Celtic + Latin (65 core words + 10 numerals)
    core_rows = bench["core_lexicon"]
    lex_langs = ["basque", "proto_celtic", "latin", "finnish", "japanese", "swahili", "quechua"]
    num_key_map = {
        "basque": "basque_modern",
        "proto_celtic": "proto_celtic_control",
        "latin": "latin_control",
        "finnish": "finnish_outgroup",
        "japanese": "japanese_outgroup",
        "swahili": "swahili_outgroup",
        "quechua": "quechua_outgroup",
    }
    outgroups = ["finnish", "japanese", "swahili", "quechua"]
    lex_words_by_lang = {}
    for idx, L in enumerate(lex_langs):
        ws = [ascii_fold(row[idx + 1]) for row in core_rows]
        ws += [ascii_fold(v) for v in bench["numerals"][num_key_map[L]].values()]
        lex_words_by_lang[L] = [w for w in ws if len(w) >= 2]

    # -------------------------------------------------------------------------
    # TEST 1: UNSEGMENTED SCRIPTIO CONTINUA (ZERO EDITORIAL BIAS)
    # -------------------------------------------------------------------------
    ref_continua = {
        "CELTIBERIAN": cb_docs,
        "LUSITANIAN": lu_docs,
        "IBERIAN": ib_docs,
        "BASQUE_LEX": ["".join(lex_words_by_lang["basque"])],
        "PROTO_CELTIC_LEX": ["".join(lex_words_by_lang["proto_celtic"])],
        "LATIN_LEX": ["".join(lex_words_by_lang["latin"])],
        "FINNISH_OUTGROUP": ["".join(lex_words_by_lang["finnish"])],
        "JAPANESE_OUTGROUP": ["".join(lex_words_by_lang["japanese"])],
        "SWAHILI_OUTGROUP": ["".join(lex_words_by_lang["swahili"])],
        "QUECHUA_OUTGROUP": ["".join(lex_words_by_lang["quechua"])],
    }

    # (1a) Character 2-gram & 3-gram similarity + length-matched subsampling check (450 chars)
    # and (1b) Phonotactic profile distance
    ta_profiles = {
        "TARTESSIAN_RAW": phonotactic_profile(ta_raw_docs),
        "TARTESSIAN_COLLAPSED": phonotactic_profile(ta_col_docs),
    }
    ref_profiles = {k: phonotactic_profile(v) for k, v in ref_continua.items()}

    test1_ngram_phono = {}
    for ta_name, ta_docs in [("TARTESSIAN_RAW", ta_raw_docs), ("TARTESSIAN_COLLAPSED", ta_col_docs)]:
        ta_ng2 = ngram_counter(ta_docs, 2)
        ta_ng3 = ngram_counter(ta_docs, 3)
        ta_pvec = phonotactic_vec(ta_profiles[ta_name])
        comp = {}
        for rname, rdocs in ref_continua.items():
            rng2 = ngram_counter(rdocs, 2)
            rng3 = ngram_counter(rdocs, 3)
            rpvec = phonotactic_vec(ref_profiles[rname])
            l2_dist = float(np.linalg.norm(ta_pvec - rpvec))
            # Also length-matched (~450-char) 200-trial subsampled 2-gram/3-gram JSD so large corpora aren't unfairly advantaged
            r_concat = "".join(rdocs)
            if len(r_concat) > 500:
                sub_c2, sub_j2, sub_c3, sub_j3 = [], [], [], []
                for _ in range(200):
                    st = int(RNG.integers(0, len(r_concat) - 450))
                    sl = r_concat[st:st + 450]
                    sc2 = ngram_counter([sl], 2)
                    sc3 = ngram_counter([sl], 3)
                    sub_c2.append(cosine_sim_counters(ta_ng2, sc2))
                    sub_j2.append(jsd_counters(ta_ng2, sc2))
                    sub_c3.append(cosine_sim_counters(ta_ng3, sc3))
                    sub_j3.append(jsd_counters(ta_ng3, sc3))
                lm_c2, lm_j2, lm_c3, lm_j3 = float(np.mean(sub_c2)), float(np.mean(sub_j2)), float(np.mean(sub_c3)), float(np.mean(sub_j3))
            else:
                lm_c2 = cosine_sim_counters(ta_ng2, rng2)
                lm_j2 = jsd_counters(ta_ng2, rng2)
                lm_c3 = cosine_sim_counters(ta_ng3, rng3)
                lm_j3 = jsd_counters(ta_ng3, rng3)

            comp[rname] = {
                "char_2gram_cosine": round(cosine_sim_counters(ta_ng2, rng2), 4),
                "char_2gram_jsd": round(jsd_counters(ta_ng2, rng2), 4),
                "char_3gram_cosine": round(cosine_sim_counters(ta_ng3, rng3), 4),
                "char_3gram_jsd": round(jsd_counters(ta_ng3, rng3), 4),
                "len450_matched_2gram_cosine": round(lm_c2, 4),
                "len450_matched_2gram_jsd": round(lm_j2, 4),
                "len450_matched_3gram_cosine": round(lm_c3, 4),
                "len450_matched_3gram_jsd": round(lm_j3, 4),
                "phonotactic_l2_dist": round(l2_dist, 4),
                "ref_chars": ref_profiles[rname]["total_chars"],
            }
        test1_ngram_phono[ta_name] = {
            "tartessian_profile": ta_profiles[ta_name],
            "comparisons": comp,
            "ranking_by_2gram_cosine": sorted(comp.keys(), key=lambda k: -comp[k]["char_2gram_cosine"]),
            "ranking_by_3gram_cosine": sorted(comp.keys(), key=lambda k: -comp[k]["char_3gram_cosine"]),
            "ranking_by_phonotactic_l2": sorted(comp.keys(), key=lambda k: comp[k]["phonotactic_l2_dist"]),
        }

    # (1c) Sliding-Window Root Hit Rate (ZERO segmentation bias!) + 2,000-trial permutation nulls
    koch_roots_all = [ascii_fold(w) for w in bench["koch_celtic_tartessian_benchmark"]["proto_celtic_roots"] if len(ascii_fold(w)) >= 3]
    # Remove Koch's Tartessian-circular stems (literally extracted from SW stelae!) for an independent non-circular test
    tartessian_circular = {"narke", "bar", "barto", "tero", "kalt", "bant", "ali", "lugo", "niro", "bosta"}
    koch_roots_noncircular = [w for w in koch_roots_all if w not in tartessian_circular]

    # Symmetric 65-word core-lexicon root lists (len >= 3, unique) across all 7 languages!
    sym_root_lists = {
        "KOCH_PROTO_CELTIC_FULL_49": sorted(set(koch_roots_all)),
        "KOCH_PROTO_CELTIC_NONCIRCULAR_39": sorted(set(koch_roots_noncircular)),
    }
    for L in lex_langs:
        # Use len >= 3 roots from core_lexicon (normalize length across languages cleanly)
        sym_root_lists[f"CORELEX_{L.upper()}"] = sorted({ascii_fold(w) for w in lex_words_by_lang[L] if len(ascii_fold(w)) >= 3})

    # Also top-50 complete stems (len 3..6) from real Celtiberian, Iberian, Lusitanian corpora
    for cname, recs, fold_fn in [("CELTIBERIAN_TOP50", cb_records, ascii_fold), ("IBERIAN_TOP50", ib_records, ascii_fold), ("LUSITANIAN_TOP50", lu_records, lu_fold)]:
        cnt = collections.Counter(fold_fn(t) for r in recs for t in r["tokens_complete"]
                                  if 3 <= len(fold_fn(t)) <= 6 and not is_tally_i_token(fold_fn(t)))
        sym_root_lists[cname] = [w for w, _ in cnt.most_common(50)]

    # Pre-generate 2,000 character-order shuffled versions of Tartessian_Collapsed & Tartessian_Raw
    n_perm_c1 = 2000
    ta_col_shufs = []
    for _ in range(n_perm_c1):
        sh_docs = []
        for d in ta_col_docs:
            ch = list(d)
            PY_RNG.shuffle(ch)
            sh_docs.append("".join(ch))
        ta_col_shufs.append(sh_docs)

    # Also build 2,000 length-matched slices from Iberian, Celtiberian, and Lusitanian continua for corpus-control null!
    ta_col_total_len = sum(len(d) for d in ta_col_docs)
    ib_concat = "".join(ib_docs)
    cb_concat = "".join(cb_docs)
    lu_concat = "".join(lu_docs)

    def sample_matched_docs_from_concat(concat_s: str, target_lens: list[int]) -> list[str]:
        L_tot = len(concat_s)
        out = []
        for tl in target_lens:
            if tl >= L_tot:
                out.append(concat_s)
            else:
                st = int(RNG.integers(0, L_tot - tl))
                out.append(concat_s[st:st + tl])
        return out

    ta_col_lens = [len(d) for d in ta_col_docs]

    sliding_results = {}
    for rlist_name, rlist in sym_root_lists.items():
        obs_col = sliding_window_root_hits(ta_col_docs, rlist)
        obs_raw = sliding_window_root_hits(ta_raw_docs, rlist)

        # 2,000-trial character-order permutation null on Tartessian_Collapsed
        # Fast inner loop using total hit count
        null_hits = np.empty(n_perm_c1, dtype=np.float64)
        for t in range(n_perm_c1):
            h = 0
            for d in ta_col_shufs[t]:
                for rt in rlist:
                    pos = d.find(rt)
                    while pos != -1:
                        h += 1
                        pos = d.find(rt, pos + 1)
            null_hits[t] = h
        nm = float(null_hits.mean())
        ns = float(null_hits.std(ddof=1))
        obs_h = obs_col["total_hits"]
        z_shuf = float((obs_h - nm) / ns) if ns > 1e-12 else 0.0
        p_shuf = float((1 + np.sum(null_hits >= obs_h)) / (n_perm_c1 + 1))

        # Corpus-shuffled control: how often do these EXACT same roots hit length-matched IBERIAN & CELTIBERIAN continua?
        ib_hits_ctrl = np.empty(500, dtype=np.float64)
        cb_hits_ctrl = np.empty(500, dtype=np.float64)
        for t in range(500):
            ib_sl = sample_matched_docs_from_concat(ib_concat, ta_col_lens)
            cb_sl = sample_matched_docs_from_concat(cb_concat, ta_col_lens)
            hi = 0
            for d in ib_sl:
                for rt in rlist:
                    pos = d.find(rt)
                    while pos != -1:
                        hi += 1
                        pos = d.find(rt, pos + 1)
            ib_hits_ctrl[t] = hi
            hc = 0
            for d in cb_sl:
                for rt in rlist:
                    pos = d.find(rt)
                    while pos != -1:
                        hc += 1
                        pos = d.find(rt, pos + 1)
            cb_hits_ctrl[t] = hc

        ib_m, ib_s = float(ib_hits_ctrl.mean()), float(ib_hits_ctrl.std(ddof=1))
        z_vs_ib = float((obs_h - ib_m) / ib_s) if ib_s > 1e-12 else 0.0
        p_vs_ib = float((1 + np.sum(ib_hits_ctrl >= obs_h)) / 501)

        cb_m, cb_s = float(cb_hits_ctrl.mean()), float(cb_hits_ctrl.std(ddof=1))
        z_vs_cb = float((obs_h - cb_m) / cb_s) if cb_s > 1e-12 else 0.0

        # Normalize hits per 1000 chars per root (so lists of slightly different sizes are directly comparable!)
        hits_per_1k_per_root = obs_col["hits_per_1000_chars"] / max(1, len(rlist))
        sliding_results[rlist_name] = {
            "n_roots": len(rlist),
            "mean_root_len": round(float(np.mean([len(w) for w in rlist])), 2),
            "tartessian_collapsed": obs_col,
            "tartessian_raw": {
                "total_hits": obs_raw["total_hits"],
                "hits_per_1000_chars": obs_raw["hits_per_1000_chars"],
                "char_coverage_frac": obs_raw["char_coverage_frac"],
                "unique_roots_hit": obs_raw["unique_roots_hit"],
            },
            "hits_per_1000chars_per_root": round(hits_per_1k_per_root, 4),
            "char_order_perm_null_2000": {
                "null_mean_hits": round(nm, 2),
                "null_std_hits": round(ns, 2),
                "z": round(z_shuf, 3),
                "p": round(p_shuf, 6),
                "bonf_p_12lists": round(min(1.0, p_shuf * len(sym_root_lists)), 6),
            },
            "vs_iberian_length_matched_null_500": {
                "iberian_mean_hits": round(ib_m, 2),
                "iberian_std_hits": round(ib_s, 2),
                "ta_z_above_iberian": round(z_vs_ib, 3),
                "ta_p_above_iberian": round(p_vs_ib, 6),
            },
            "vs_celtiberian_length_matched_ref_500": {
                "celtiberian_mean_hits": round(cb_m, 2),
                "celtiberian_std_hits": round(cb_s, 2),
                "ta_z_vs_celtiberian": round(z_vs_cb, 3),
            },
        }

    # -------------------------------------------------------------------------
    # TEST 2: KOCH'S OWN SEGMENTATION vs RANDOM-CHOP & GREEDY-CHOP NULL
    # -------------------------------------------------------------------------
    koch_toks = [w for r in ta_records for w in r["tokens_koch_collapsed"] if len(w) >= 2]
    koch_toks_all = [w for r in ta_records for w in r["tokens_koch_collapsed"] if len(w) >= 1]
    koch_lens = [len(w) for w in koch_toks_all]

    # Reference token inventories & suffixes
    cb_tok_set = {ascii_fold(t) for r in cb_records for t in r["tokens_complete"] if len(ascii_fold(t)) >= 3}
    ib_tok_set = {ascii_fold(t) for r in ib_records for t in r["tokens_complete"] if len(ascii_fold(t)) >= 3 and not is_tally_i_token(ascii_fold(t))}
    lu_tok_set = {lu_fold(t) for r in lu_records for t in r["tokens_complete"] if len(lu_fold(t)) >= 3}
    koch_endings = [ascii_fold(e) for e in bench["koch_celtic_tartessian_benchmark"]["celtic_case_verb_endings"] if len(ascii_fold(e)) >= 2]
    # Remove Koch's Tartessian-circular verbal endings (ke, ken, keni, nai) for a non-circular ending check too!
    noncirc_celtic_endings = [e for e in koch_endings if e not in ("ke", "ken", "keni", "nai")]

    cb_suf2_top = {s for s, _ in collections.Counter(t[-2:] for t in cb_tok_set if len(t) >= 4).most_common(15)}
    ib_suf2_top = {s for s, _ in collections.Counter(t[-2:] for t in ib_tok_set if len(t) >= 4).most_common(15)}
    lu_suf2_top = {s for s, _ in collections.Counter(t[-2:] for t in lu_tok_set if len(t) >= 4).most_common(15)}

    def eval_token_list_matches(toks: list[str], root_set: set[str], end_set: set[str]) -> dict:
        n = len(toks)
        if n == 0:
            return {"n_tokens": 0, "exact_root_rate": 0.0, "substr_root_rate": 0.0, "ending_rate": 0.0}
        exact_r = sum(1 for t in toks if t in root_set)
        sub_r = sum(1 for t in toks if (t in root_set) or any(rt in t for rt in root_set if len(rt) >= 3))
        end_h = sum(1 for t in toks if any(t.endswith(en) for en in end_set if len(en) <= len(t)))
        return {
            "n_tokens": n,
            "exact_root_hits": exact_r,
            "exact_root_rate": round(exact_r / n, 4),
            "substr_root_hits": sub_r,
            "substr_root_rate": round(sub_r / n, 4),
            "ending_hits": end_h,
            "ending_rate": round(end_h / n, 4),
        }

    # Measure Koch's segmented tokens against all reference languages
    koch_seg_vs_refs = {}
    ref_lex_sets = {
        "KOCH_PROTO_CELTIC_FULL": (set(koch_roots_all), set(koch_endings)),
        "KOCH_PROTO_CELTIC_NONCIRCULAR": (set(koch_roots_noncircular), set(noncirc_celtic_endings)),
        "CELTIBERIAN_CORPUS": (cb_tok_set, cb_suf2_top),
        "IBERIAN_CORPUS": (ib_tok_set, ib_suf2_top),
        "LUSITANIAN_CORPUS": (lu_tok_set, lu_suf2_top),
    }
    for L in lex_langs:
        rset = {w for w in lex_words_by_lang[L] if len(w) >= 3}
        eset = {w[-2:] for w in rset if len(w) >= 4}
        ref_lex_sets[f"CORELEX_{L.upper()}"] = (rset, eset)

    for rname, (rset, eset) in ref_lex_sets.items():
        res = eval_token_list_matches(koch_toks, rset, eset)
        # Also compute mean best-match ASJP fuzzy similarity (>= 0.75 hit rate)
        if len(rset) <= 100:
            fuzzy_hits = 0
            best_sims = []
            for t in koch_toks:
                if len(t) < 3:
                    continue
                bs = max(sim_asjp_lev(t, rw) for rw in rset)
                best_sims.append(bs)
                if bs >= 0.75:
                    fuzzy_hits += 1
            res["fuzzy_ge075_rate_toklen_ge3"] = round(fuzzy_hits / max(1, len(best_sims)), 4)
            res["mean_best_asjp_sim"] = round(float(np.mean(best_sims)), 4) if best_sims else 0.0
        koch_seg_vs_refs[rname] = res

    # 1,000-trial Random-Chop Null AND 1,000-trial Greedy-Chop (Petitio Principii) Null!
    def random_chop_string(s: str, len_pool: list[int]) -> list[str]:
        out = []
        i = 0
        n = len(s)
        while i < n:
            L = len_pool[int(RNG.integers(0, len(len_pool)))]
            out.append(s[i:i + L])
            i += L
        return [w for w in out if len(w) >= 2]

    n_chop_trials = 1000
    full_rset = set(koch_roots_all)
    full_eset = set(koch_endings)
    nc_rset = set(koch_roots_noncircular)
    nc_eset = set(noncirc_celtic_endings)

    full_matcher = compile_root_ending_matcher(full_rset, full_eset)
    nc_matcher = compile_root_ending_matcher(nc_rset, nc_eset)

    def eval_tokens_fast(toks: list[str], matcher) -> tuple[float, float]:
        n = len(toks)
        if n == 0:
            return 0.0, 0.0
        rset, _r3, root_re, ends_by_len, end_lens = matcher
        rh = 0
        eh = 0
        for tok in toks:
            if (tok in rset) or (root_re is not None and root_re.search(tok) is not None):
                rh += 1
            L = len(tok)
            for eL in end_lens:
                if eL <= L and tok[L - eL:] in ends_by_len[eL]:
                    eh += 1
                    break
        return rh / n, eh / n

    # Observed Koch rates
    obs_koch_full = eval_token_list_matches(koch_toks, full_rset, full_eset)
    obs_koch_nc = eval_token_list_matches(koch_toks, nc_rset, nc_eset)

    # Greedy-DP chop on REAL Tartessian collapsed stelae (ceiling of what a greedy segmenter finds on real Tartessian)
    def run_greedy_on_docs(docs: list[str], matcher) -> tuple[float, float]:
        tot_tok, tot_r, tot_e = 0, 0, 0
        for d in docs:
            nt, nr, ne = greedy_dp_celtic_chop_fast(d, matcher)
            tot_tok += nt
            tot_r += nr
            tot_e += ne
        return (tot_r / tot_tok if tot_tok else 0.0), (tot_e / tot_tok if tot_tok else 0.0)

    greedy_ta_full_r, greedy_ta_full_e = run_greedy_on_docs(ta_col_docs, full_matcher)
    greedy_ta_nc_r, greedy_ta_nc_e = run_greedy_on_docs(ta_col_docs, nc_matcher)

    # Run 1,000 trials of Random-Chop & Greedy-Chop on:
    # (A) Length-matched slices of NON-IE IBERIAN scriptio continua!
    # (B) Character-shuffled Tartessian strings!
    # (C) Random-Chop on REAL Tartessian strings (to isolate segmentation effect from string content!)
    rc_ta_full_r, rc_ta_full_e = np.empty(n_chop_trials), np.empty(n_chop_trials)
    rc_ib_full_r, rc_ib_full_e = np.empty(n_chop_trials), np.empty(n_chop_trials)
    rc_sh_full_r, rc_sh_full_e = np.empty(n_chop_trials), np.empty(n_chop_trials)

    gc_ib_full_r, gc_ib_full_e = np.empty(n_chop_trials), np.empty(n_chop_trials)
    gc_sh_full_r, gc_sh_full_e = np.empty(n_chop_trials), np.empty(n_chop_trials)

    rc_ta_nc_r, rc_ta_nc_e = np.empty(n_chop_trials), np.empty(n_chop_trials)
    gc_ib_nc_r, gc_ib_nc_e = np.empty(n_chop_trials), np.empty(n_chop_trials)
    gc_sh_nc_r, gc_sh_nc_e = np.empty(n_chop_trials), np.empty(n_chop_trials)

    for t in range(n_chop_trials):
        # 1. Random-chop on real Tartessian
        toks_rc_ta = [w for d in ta_col_docs for w in random_chop_string(d, koch_lens)]
        rc_ta_full_r[t], rc_ta_full_e[t] = eval_tokens_fast(toks_rc_ta, full_matcher)
        rc_ta_nc_r[t], rc_ta_nc_e[t] = eval_tokens_fast(toks_rc_ta, nc_matcher)

        # 2. Sample length-matched non-IE Iberian continua
        ib_docs_sl = sample_matched_docs_from_concat(ib_concat, ta_col_lens)
        toks_rc_ib = [w for d in ib_docs_sl for w in random_chop_string(d, koch_lens)]
        rc_ib_full_r[t], rc_ib_full_e[t] = eval_tokens_fast(toks_rc_ib, full_matcher)
        gc_ib_full_r[t], gc_ib_full_e[t] = run_greedy_on_docs(ib_docs_sl, full_matcher)
        gc_ib_nc_r[t], gc_ib_nc_e[t] = run_greedy_on_docs(ib_docs_sl, nc_matcher)

        # 3. Shuffled Tartessian strings
        sh_docs = ta_col_shufs[t]
        toks_rc_sh = [w for d in sh_docs for w in random_chop_string(d, koch_lens)]
        rc_sh_full_r[t], rc_sh_full_e[t] = eval_tokens_fast(toks_rc_sh, full_matcher)
        gc_sh_full_r[t], gc_sh_full_e[t] = run_greedy_on_docs(sh_docs, full_matcher)
        gc_sh_nc_r[t], gc_sh_nc_e[t] = run_greedy_on_docs(sh_docs, nc_matcher)

    def summarize_null_vs_obs(obs_val: float, arr: np.ndarray) -> dict:
        m = float(arr.mean())
        s = float(arr.std(ddof=1))
        z = float((obs_val - m) / s) if s > 1e-12 else 0.0
        p = float((1 + np.sum(arr >= obs_val - 1e-12)) / (len(arr) + 1))
        return {
            "observed": round(obs_val, 4),
            "null_mean": round(m, 4),
            "null_std": round(s, 4),
            "z": round(z, 3),
            "p": round(p, 6),
        }

    chop_audit = {
        "n_trials": n_chop_trials,
        "koch_observed_full_celtic": obs_koch_full,
        "koch_observed_noncircular_celtic": obs_koch_nc,
        "greedy_dp_on_real_tartessian": {
            "full_root_rate": round(greedy_ta_full_r, 4),
            "full_ending_rate": round(greedy_ta_full_e, 4),
            "noncircular_root_rate": round(greedy_ta_nc_r, 4),
            "noncircular_ending_rate": round(greedy_ta_nc_e, 4),
        },
        "full_celtic_list": {
            "koch_vs_random_chop_real_tartessian": {
                "root_rate": summarize_null_vs_obs(obs_koch_full["substr_root_rate"], rc_ta_full_r),
                "ending_rate": summarize_null_vs_obs(obs_koch_full["ending_rate"], rc_ta_full_e),
            },
            "koch_vs_random_chop_nonIE_iberian": {
                "root_rate": summarize_null_vs_obs(obs_koch_full["substr_root_rate"], rc_ib_full_r),
                "ending_rate": summarize_null_vs_obs(obs_koch_full["ending_rate"], rc_ib_full_e),
            },
            "koch_vs_random_chop_shuffled_tartessian": {
                "root_rate": summarize_null_vs_obs(obs_koch_full["substr_root_rate"], rc_sh_full_r),
                "ending_rate": summarize_null_vs_obs(obs_koch_full["ending_rate"], rc_sh_full_e),
            },
            "koch_vs_GREEDY_chop_nonIE_iberian": {
                "root_rate": summarize_null_vs_obs(obs_koch_full["substr_root_rate"], gc_ib_full_r),
                "ending_rate": summarize_null_vs_obs(obs_koch_full["ending_rate"], gc_ib_full_e),
            },
            "koch_vs_GREEDY_chop_shuffled_tartessian": {
                "root_rate": summarize_null_vs_obs(obs_koch_full["substr_root_rate"], gc_sh_full_r),
                "ending_rate": summarize_null_vs_obs(obs_koch_full["ending_rate"], gc_sh_full_e),
            },
            "greedy_real_tartessian_vs_GREEDY_nonIE_iberian": {
                "root_rate": summarize_null_vs_obs(greedy_ta_full_r, gc_ib_full_r),
                "ending_rate": summarize_null_vs_obs(greedy_ta_full_e, gc_ib_full_e),
            },
            "petitio_principii_inflation_factor_on_iberian": {
                "root_inflation_greedy_over_random": round(float(gc_ib_full_r.mean() / max(1e-9, rc_ib_full_r.mean())), 2),
                "ending_inflation_greedy_over_random": round(float(gc_ib_full_e.mean() / max(1e-9, rc_ib_full_e.mean())), 2),
            },
        },
        "noncircular_celtic_list": {
            "koch_vs_random_chop_real_tartessian": {
                "root_rate": summarize_null_vs_obs(obs_koch_nc["substr_root_rate"], rc_ta_nc_r),
                "ending_rate": summarize_null_vs_obs(obs_koch_nc["ending_rate"], rc_ta_nc_e),
            },
            "koch_vs_GREEDY_chop_nonIE_iberian": {
                "root_rate": summarize_null_vs_obs(obs_koch_nc["substr_root_rate"], gc_ib_nc_r),
                "ending_rate": summarize_null_vs_obs(obs_koch_nc["ending_rate"], gc_ib_nc_e),
            },
            "koch_vs_GREEDY_chop_shuffled_tartessian": {
                "root_rate": summarize_null_vs_obs(obs_koch_nc["substr_root_rate"], gc_sh_nc_r),
                "ending_rate": summarize_null_vs_obs(obs_koch_nc["ending_rate"], gc_sh_nc_e),
            },
            "greedy_real_tartessian_vs_GREEDY_nonIE_iberian": {
                "root_rate": summarize_null_vs_obs(greedy_ta_nc_r, gc_ib_nc_r),
                "ending_rate": summarize_null_vs_obs(greedy_ta_nc_e, gc_ib_nc_e),
            },
        },
    }

    # -------------------------------------------------------------------------
    # TEST 3: TARTESSIAN FORMULAIC CORE AUDIT (55 HTML-SANITIZED STELAE)
    # -------------------------------------------------------------------------
    narke_re = re.compile(r"(n?a?rk(?:e(?:nt?i+|n(?:ai|ii|i)?|ti+|li)?|nt?i+)|narnti)")
    bare_re = re.compile(r"((?:te(?:a|ro)?|ro)?ba(?:e?re(?:n|ii)?|e))")
    bo_re = re.compile(r"([a-z]{2,}(?:obo|ibo|bo))")
    uarban_re = re.compile(r"uarban|uaban|arban")

    narke_hits = []
    bare_hits = []
    bo_hits = []
    uarban_hits = []

    narke_variants = collections.Counter()
    bare_variants = collections.Counter()
    both_stelae = []
    bare_before_narke = 0
    narke_before_bare = 0

    for r in ta_records:
        s = r["scriptio_continua_collapsed"]
        L = max(1, len(s))
        rid = r["id"]
        rmlh = r["refMLH"]

        # Exact narke-family scan
        nm = list(re.finditer(r"(?:narke(?:ntii|nti|nai|nii|ni|ti|li|n)?|narnti|arkenii|arken|rkenti)", s))
        for m in nm:
            form = m.group(0)
            pos = m.start() / L
            narke_variants[form] += 1
            narke_hits.append({
                "id": rid, "refMLH": rmlh, "form": form,
                "norm_pos": round(pos, 3),
                "left_ctx": s[max(0, m.start() - 8):m.start()],
                "right_ctx": s[m.end():m.end() + 8],
            })

        # Exact bare-family scan
        bm = list(re.finditer(r"(?:terobare|teabare|tebare|robare|robae|baere|baren|bareii|bare)", s))
        for m in bm:
            form = m.group(0)
            pos = m.start() / L
            bare_variants[form] += 1
            bare_hits.append({
                "id": rid, "refMLH": rmlh, "form": form,
                "norm_pos": round(pos, 3),
                "left_ctx": s[max(0, m.start() - 8):m.start()],
                "right_ctx": s[m.end():m.end() + 8],
            })

        # -bo / -obo / -ibo token-final (Koch segmented) AND raw boo/oboo/iboo scan
        raw_s = r["scriptio_continua_raw"]
        bo_toks = [w for w in r["tokens_koch_collapsed"] if len(w) >= 3 and (w.endswith("obo") or w.endswith("ibo") or w.endswith("ebo") or w.endswith("bo"))]
        if bo_toks or re.search(r"boo", raw_s):
            bo_hits.append({
                "id": rid, "refMLH": rmlh,
                "collapsed_bo_tokens": bo_toks,
                "has_raw_boo": bool(re.search(r"boo", raw_s)),
            })

        if uarban_re.search(s):
            uarban_hits.append({"id": rid, "refMLH": rmlh, "match": uarban_re.search(s).group(0)})

        if nm and bm:
            b_pos = bm[0].start()
            n_pos = nm[0].start()
            both_stelae.append({
                "id": rid, "refMLH": rmlh,
                "bare_form": bm[0].group(0), "narke_form": nm[0].group(0),
                "order": "bare_before_narke" if b_pos < n_pos else "narke_before_bare",
                "gap_chars": (n_pos - bm[0].end()) if b_pos < n_pos else (b_pos - nm[0].end()),
            })
            if b_pos < n_pos:
                bare_before_narke += 1
            else:
                narke_before_bare += 1

    n_both = bare_before_narke + narke_before_bare
    order_binom_p = float(binomtest(bare_before_narke, n_both, 0.5, alternative="two-sided").pvalue) if n_both > 0 else 1.0

    # Paradigmatic Ending Morphological Audit:
    # Attested non-zero suffixes on the narke paradigm + recurrent nominal endings on stelae:
    # Verbal narke suffixes: -n, -ni/-nii, -nti, -nai, -ti, -li  (plus bare stem -e)
    # Nominal putative dative/case suffixes: -bo, -obo, -ibo, -os, -on
    ta_paradigm_endings = ["n", "ni", "nti", "nai", "ti", "li", "bo", "obo", "ibo", "os", "on"]
    ta_paradigm_multi = [e for e in ta_paradigm_endings if len(e) >= 2]  # 10 multi-char endings

    # Evaluate exact corpus frequency (share of word-final endings in complete tokens len >= 4)
    # AND permutation test vs random 10-ending sets drawn from Tartessian's own 2-3 char substrings!
    corpus_tok_pools = {
        "CELTIBERIAN": [ascii_fold(t) for r in cb_records for t in r["tokens_complete"] if len(ascii_fold(t)) >= 4],
        "LUSITANIAN": [lu_fold(t) for r in lu_records for t in r["tokens_complete"] if len(lu_fold(t)) >= 4],
        "IBERIAN": [ascii_fold(t) for r in ib_records for t in r["tokens_complete"] if len(ascii_fold(t)) >= 4 and not is_tally_i_token(ascii_fold(t))],
        "BASQUE_LEX": [w for w in lex_words_by_lang["basque"] if len(w) >= 3],
        "PROTO_CELTIC_LEX": [w for w in lex_words_by_lang["proto_celtic"] if len(w) >= 3],
        "LATIN_LEX": [w for w in lex_words_by_lang["latin"] if len(w) >= 3],
        "FINNISH_OUTGROUP": [w for w in lex_words_by_lang["finnish"] if len(w) >= 3],
        "JAPANESE_OUTGROUP": [w for w in lex_words_by_lang["japanese"] if len(w) >= 3],
        "SWAHILI_OUTGROUP": [w for w in lex_words_by_lang["swahili"] if len(w) >= 3],
        "QUECHUA_OUTGROUP": [w for w in lex_words_by_lang["quechua"] if len(w) >= 3],
    }

    # Build pool of all attested 2-char and 3-char substrings in Tartessian collapsed stelae (matched to lengths of ta_paradigm_multi!)
    ta_2grams = list(ngram_counter(ta_col_docs, 2).keys())
    ta_3grams = list(ngram_counter(ta_col_docs, 3).keys())
    ta_end_lens = [len(e) for e in ta_paradigm_multi]

    paradigm_audit = {}
    for ref_name, ref_toks in corpus_tok_pools.items():
        n_rt = max(1, len(ref_toks))
        per_end_rates = {}
        for end in ta_paradigm_multi:
            c = sum(1 for t in ref_toks if t.endswith(end))
            per_end_rates[end] = round(c / n_rt, 4)
        obs_cov = sum(1 for t in ref_toks if any(t.endswith(e) for e in ta_paradigm_multi)) / n_rt
        obs_mean_rate = float(np.mean(list(per_end_rates.values())))
        obs_types_attested = sum(1 for v in per_end_rates.values() if v > 0)

        # 10,000-trial null: pick random Tartessian 2-grams/3-grams matched to the exact lengths of ta_paradigm_multi!
        # Precompute suffix counts in ref_toks for fast lookup
        ref_suf2 = collections.Counter(t[-2:] for t in ref_toks if len(t) >= 2)
        ref_suf3 = collections.Counter(t[-3:] for t in ref_toks if len(t) >= 3)
        r2_arr = np.array([ref_suf2[g] / n_rt for g in ta_2grams], dtype=np.float64)
        r3_arr = np.array([ref_suf3[g] / n_rt for g in ta_3grams], dtype=np.float64)
        n2 = sum(1 for L in ta_end_lens if L == 2)
        n3 = sum(1 for L in ta_end_lens if L == 3)
        null_rates = np.empty(10000, dtype=np.float64)
        for t in range(10000):
            i2 = RNG.choice(len(ta_2grams), size=n2, replace=False)
            i3 = RNG.choice(len(ta_3grams), size=n3, replace=False)
            null_rates[t] = (r2_arr[i2].sum() + r3_arr[i3].sum()) / len(ta_paradigm_multi)
        nm, ns = float(null_rates.mean()), float(null_rates.std(ddof=1))
        z_end = float((obs_mean_rate - nm) / ns) if ns > 1e-12 else 0.0
        p_end = float((1 + np.sum(null_rates >= obs_mean_rate - 1e-12)) / 10001)

        paradigm_audit[ref_name] = {
            "n_ref_tokens": len(ref_toks),
            "attested_endings_out_of_10": obs_types_attested,
            "token_coverage_any_paradigm_ending": round(obs_cov, 4),
            "mean_ending_rate": round(obs_mean_rate, 5),
            "null_mean_rate": round(nm, 5),
            "null_std_rate": round(ns, 5),
            "z_vs_random_ta_ngrams": round(z_end, 3),
            "p_vs_random_ta_ngrams": round(p_end, 6),
            "bonf_p_10": round(min(1.0, p_end * len(corpus_tok_pools)), 6),
            "per_ending_rates": per_end_rates,
        }

    # Explicit breakdown of the narke verbal endings ONLY (-ni, -nti, -nai, -ti, -li) vs nominal (-bo, -obo, -ibo, -os, -on)
    # Check Proto-Celtic textbook morphological matches vs corpus frequencies
    narke_stelae_ids = sorted({h["id"] for h in narke_hits})
    bare_stelae_ids = sorted({h["id"] for h in bare_hits})
    bo_stelae_ids = sorted({h["id"] for h in bo_hits})
    uarban_stelae_ids = sorted({h["id"] for h in uarban_hits})

    formula_audit = {
        "n_stelae_total": len(ta_records),
        "narke_family": {
            "stelae_count": len(narke_stelae_ids),
            "stelae_pct": round(100.0 * len(narke_stelae_ids) / len(ta_records), 1),
            "total_occurrences": len(narke_hits),
            "mean_norm_position": round(float(np.mean([h["norm_pos"] for h in narke_hits])), 3) if narke_hits else None,
            "variants": dict(narke_variants.most_common()),
            "occurrences": narke_hits,
        },
        "bare_family": {
            "stelae_count": len(bare_stelae_ids),
            "stelae_pct": round(100.0 * len(bare_stelae_ids) / len(ta_records), 1),
            "total_occurrences": len(bare_hits),
            "mean_norm_position": round(float(np.mean([h["norm_pos"] for h in bare_hits])), 3) if bare_hits else None,
            "variants": dict(bare_variants.most_common()),
            "occurrences": bare_hits,
        },
        "bo_obo_ibo_family": {
            "stelae_count": len(bo_stelae_ids),
            "stelae_pct": round(100.0 * len(bo_stelae_ids) / len(ta_records), 1),
            "stelae_with_raw_boo": sum(1 for h in bo_hits if h["has_raw_boo"]),
            "occurrences": bo_hits,
        },
        "uarban_family": {
            "stelae_count": len(uarban_stelae_ids),
            "stelae_pct": round(100.0 * len(uarban_stelae_ids) / len(ta_records), 1),
            "occurrences": uarban_hits,
        },
        "bare_narke_cooccurrence_and_order": {
            "stelae_with_both": n_both,
            "bare_before_narke": bare_before_narke,
            "narke_before_bare": narke_before_bare,
            "order_binomial_p": round(order_binom_p, 6),
            "details": both_stelae,
        },
        "paradigmatic_ending_audit_10000_perm": paradigm_audit,
    }

    return {
        "test1_unsegmented_scriptio_continua": {
            "ngram_and_phonotactics": test1_ngram_phono,
            "sliding_window_root_scan": sliding_results,
        },
        "test2_koch_segmentation_vs_chop_nulls": {
            "koch_segmented_tokens_total_ge2": len(koch_toks),
            "koch_segmented_vs_reference_languages": koch_seg_vs_refs,
            "random_and_greedy_chop_audit": chop_audit,
        },
        "test3_formulaic_core_audit": formula_audit,
    }


# =============================================================================
# MAIN EXECUTION
# =============================================================================

def main():
    t0 = time.time()
    print("[Specialist 3] Loading master corpus and benchmarks...", flush=True)
    corpus = json.load(open(CORPUS_PATH, encoding="utf-8"))
    bench = json.load(open(BENCH_PATH, encoding="utf-8"))

    ib_records = [r for r in corpus["hesperia_all"] if r["group"].startswith("IBERIAN") and not r.get("is_long_duplicate")]
    cb_records = [r for r in corpus["hesperia_all"] if r["group"] == "CELTIBERIAN" and not r.get("is_long_duplicate")]
    lu_records = corpus["lusitanian"]

    # In-memory HTML sanitization of all 55 Tartessian stelae
    ta_records = []
    html_sanitized_ids = []
    old_p_count = 0
    new_p_count = 0
    for r in corpus["tartessian"]:
        old_p_count += r.get("scriptio_continua_collapsed", "").count("p")
        cr, had_html = sanitize_tartessian_record(r)
        new_p_count += cr["scriptio_continua_collapsed"].count("p")
        ta_records.append(cr)
        if had_html:
            html_sanitized_ids.append({
                "id": cr["id"], "refMLH": cr["refMLH"],
                "raw_text": cr["raw_text"],
                "before": cr["old_collapsed"],
                "after": cr["scriptio_continua_collapsed"],
            })

    hygiene_audit = {
        "iberian_nondup_count": len(ib_records),
        "celtiberian_nondup_count": len(cb_records),
        "lusitanian_count": len(lu_records),
        "tartessian_pure_count": len(ta_records),
        "tartessian_leaked_celtiberian_remaining": sum(1 for r in ta_records if "celtiberian" in (r.get("script", "") + " " + r.get("koch_language_label", "")).lower()),
        "tartessian_html_contaminated_records_fixed_in_memory": len(html_sanitized_ids),
        "tartessian_p_count_before_html_fix": old_p_count,
        "tartessian_p_count_after_html_fix": new_p_count,
        "tartessian_total_chars_raw_after_fix": sum(r["char_len_raw"] for r in ta_records),
        "tartessian_total_chars_collapsed_after_fix": sum(r["char_len_collapsed"] for r in ta_records),
        "iberian_pure_i_tally_tokens_excluded_from_lexicon": sum(
            1 for r in ib_records for t in r["tokens_complete"] if is_tally_i_token(ascii_fold(t))
        ),
        "html_sanitized_records": html_sanitized_ids,
    }
    print(f"  Hygiene: IB={len(ib_records)}, CB={len(cb_records)}, LU={len(lu_records)}, TA={len(ta_records)} "
          f"(fixed {len(html_sanitized_ids)}/55 HTML-tainted Tartessian records; /p/ count {old_p_count} -> {new_p_count})", flush=True)

    print("[Channel A] Running Basque-Iberian Numeral Permutation Audit & Corpus Attestation Audit...", flush=True)
    ch_a = run_channel_a(ib_records, bench)

    print("[Channel B] Running Core Lexicon, Suffixes & 4-Way Corpus Distance Matrix...", flush=True)
    ch_b = run_channel_b(ib_records, cb_records, lu_records, ta_records, bench)

    print("[Channel C] Running Blind Audit of Koch's 'Tartessian = Celtic from the West'...", flush=True)
    ch_c = run_channel_c(ib_records, cb_records, lu_records, ta_records, bench)

    elapsed = round(time.time() - t0, 2)
    output = {
        "meta": {
            "specialist": "Specialist 3 — 3-Channel Negative-Control Comparative Sieve",
            "seed": SEED,
            "runtime_seconds": elapsed,
            "outgroups": ["finnish", "japanese", "swahili", "quechua"],
            "bonferroni_rule": "Every positive claim must clear Bonferroni-adjusted p < 0.05 AND beat all 4 unrelated outgroups.",
        },
        "data_hygiene_audit": hygiene_audit,
        "channel_a_numerals": ch_a,
        "channel_b_core_lexicon_and_corpus_distance": ch_b,
        "channel_c_tartessian_celtic_audit": ch_c,
    }

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    print(f"[Specialist 3] Done in {elapsed}s! Saved to {OUT_PATH}")

    # Print crisp executive console summary for verification
    print("\n================ EXECUTIVE SUMMARY ================")
    print("POSITIVE CONTROL (Proto-Celtic vs Latin Numerals):")
    for m, v in ch_a["positive_control_proto_celtic_vs_latin"].items():
        print(f"  {m:10s}: obs={v['observed']:.4f}, z={v['mc_z']:+.2f}, p={v['mc_p']:.6f}")

    print("\nCHANNEL A — IBERIAN NUMERALS vs 8 LANGUAGES:")
    for m in ("asjp_lev", "dolgo_cv", "asjp_lev_strict_h1"):
        print(f"  [{m}]")
        for L, v in ch_a["metrics"][m]["languages"].items():
            sp = v["slot_permutation_null"]
            rw = v["random_iberian_word_null"]
            print(f"    {L:30s}: obs={sp['observed']:.4f} | perm z={sp['mc_z']:+5.2f} p={sp['mc_p']:.5f} (Bonf8={v['bonferroni_p_8langs_perm']:.5f}) | randIB z={rw['z']:+5.2f} p={rw['p']:.5f}")

    print("\nCHANNEL A — ATTESTATION SUMMARY:")
    att = ch_a["corpus_attestation_audit"]
    print(f"  salir: {att['total_salir_inscriptions']} ins ({att['salir_on_plomo_count']} PLOMO) | tally ins: {att['total_epigraphic_tally_inscriptions']}")
    print(f"  Agg non-(ban/bin) PLOMO enrichment: OR={att['aggregate_non_ban_bin_plomo_enrichment']['odds_ratio']}, p={att['aggregate_non_ban_bin_plomo_enrichment']['fisher_p']}")
    print(f"  Attested compound numeral chains: {len(att['attested_compound_numeral_chains'])}")
    for cc in att["attested_compound_numeral_chains"]:
        print(f"    {cc['id']} ({cc['material']}): {cc['token']} -> {cc['numeral_components']} (salir={cc['has_salir']}, tally={cc['has_tally']})")

    print("\nCHANNEL B1 — MATCHED-CONCEPT CORE LEXICON (Strict 4 vs Expanded 7):")
    for sname in ("strict_consensus_4_non_anthroponym", "consensus_5_eban_as_stone", "expanded_7_incl_beles_biskar_proposed"):
        print(f"  [{sname}]")
        for m in ("asjp_lev", "dolgo_cv"):
            b = ch_b["b1_matched_concept_lexicon"][sname]["metrics"][m]
            bq = b["languages"]["basque"]
            print(f"    {m:8s}: Basque={bq['observed']:.4f} (perm z={bq['concept_perm_null']['z']:+.2f}, Bonf7={bq['concept_perm_null']['bonf_p_7']:.4f}; randIB z={bq['random_ib_word_null']['z']:+.2f}, Bonf7={bq['random_ib_word_null']['bonf_p_7']:.4f}) | ProtoBq={b['proto_basque_ref_observed']:.4f} | BestOG={b['best_outgroup_obs']:.4f} | PASS={b['basque_clears_bonf_and_outgroups']}")

    print("\nCHANNEL B2 — WHOLE-LEXICON BEST-MATCH SIEVE:")
    for sname in ("contextual_11_non_num_non_anthro", "corpus_top50_non_anthro_stems"):
        print(f"  [{sname}]")
        for m in ("asjp_lev", "dolgo_cv"):
            b = ch_b["b2_whole_lexicon_best_match_sieve"][sname]["metrics"][m]
            bq = b["languages"]["basque"]
            print(f"    {m:8s}: Basque={bq['mean_best_match']:.4f} (z={bq['z_vs_shuffled']:+.2f}, Bonf7={bq['bonf_p_7']:.4f}) | BestOG={b['best_outgroup']}({b['best_outgroup_score']:.4f}) | PASS={b['basque_clears_bonf_and_outgroups']}")

    print("\nCHANNEL B3 — 4-WAY CORPUS DISTANCE (Key pairs):")
    pw = ch_b["b3_four_way_corpus_distance"]["pairwise_distances"]
    for k in ("IBERIAN__vs__CELTIBERIAN", "IBERIAN__vs__LUSITANIAN", "CELTIBERIAN__vs__LUSITANIAN",
              "IBERIAN__vs__TARTESSIAN_COLLAPSED", "CELTIBERIAN__vs__TARTESSIAN_COLLAPSED", "LUSITANIAN__vs__TARTESSIAN_COLLAPSED"):
        v = pw[k]
        print(f"  {k:38s}: 2g_cos={v['char_2gram_cosine']:.3f} 2g_jsd={v['char_2gram_jsd']:.3f} | 3g_cos={v['char_3gram_cosine']:.3f} 3g_jsd={v['char_3gram_jsd']:.3f} | suf2_cos={v['suffix_2char_cosine']:.3f} | shared>=4={v['shared_stem_types_ge4']}")

    print("\nCHANNEL C — TEST 1 (Unsegmented Scriptio Continua — Tartessian Collapsed):")
    t1 = ch_c["test1_unsegmented_scriptio_continua"]["ngram_and_phonotactics"]["TARTESSIAN_COLLAPSED"]
    print(f"  2-gram cosine rank: {t1['ranking_by_2gram_cosine'][:6]}")
    print(f"  3-gram cosine rank: {t1['ranking_by_3gram_cosine'][:6]}")
    print(f"  Phonotactic L2 rank: {t1['ranking_by_phonotactic_l2'][:6]}")
    print("  Sliding-window root scan (Tartessian Collapsed):")
    for rname, rv in ch_c["test1_unsegmented_scriptio_continua"]["sliding_window_root_scan"].items():
        cp = rv["char_order_perm_null_2000"]
        ibc = rv["vs_iberian_length_matched_null_500"]
        print(f"    {rname:35s}: hits={rv['tartessian_collapsed']['total_hits']:3d} ({rv['hits_per_1000chars_per_root']:.3f}/1k/rt) | shuf z={cp['z']:+5.2f} p={cp['p']:.4f} | vs_IB z={ibc['ta_z_above_iberian']:+5.2f} (IB_mean={ibc['iberian_mean_hits']:.1f})")

    print("\nCHANNEL C — TEST 2 (Koch Segmentation vs Random-Chop & Greedy-Chop Null):")
    ca = ch_c["test2_koch_segmentation_vs_chop_nulls"]["random_and_greedy_chop_audit"]
    for block in ("full_celtic_list", "noncircular_celtic_list"):
        print(f"  [{block}]")
        for k, v in ca[block].items():
            if "root_rate" in v:
                print(f"    {k:46s}: root obs={v['root_rate']['observed']:.3f} vs null={v['root_rate']['null_mean']:.3f} (z={v['root_rate']['z']:+5.2f}, p={v['root_rate']['p']:.4f}) | end obs={v['ending_rate']['observed']:.3f} vs null={v['ending_rate']['null_mean']:.3f} (z={v['ending_rate']['z']:+5.2f}, p={v['ending_rate']['p']:.4f})")

    print("\nCHANNEL C — TEST 3 (Formulaic Core & Paradigmatic Endings):")
    f3 = ch_c["test3_formulaic_core_audit"]
    print(f"  narke: {f3['narke_family']['stelae_count']}/55 ({f3['narke_family']['stelae_pct']}%), pos={f3['narke_family']['mean_norm_position']} | variants={f3['narke_family']['variants']}")
    print(f"  bare : {f3['bare_family']['stelae_count']}/55 ({f3['bare_family']['stelae_pct']}%), pos={f3['bare_family']['mean_norm_position']} | variants={f3['bare_family']['variants']}")
    print(f"  -bo  : {f3['bo_obo_ibo_family']['stelae_count']}/55 ({f3['bo_obo_ibo_family']['stelae_pct']}%) | uarban: {f3['uarban_family']['stelae_count']}/55")
    bn = f3["bare_narke_cooccurrence_and_order"]
    print(f"  bare+narke co-occur: {bn['stelae_with_both']} stelae (bare_before_narke={bn['bare_before_narke']}, narke_before_bare={bn['narke_before_bare']}, binom p={bn['order_binomial_p']:.5f})")
    print("  Paradigmatic ending audit (10,000 perm):")
    for rname, pv in f3["paradigmatic_ending_audit_10000_perm"].items():
        print(f"    {rname:18s}: attested={pv['attested_endings_out_of_10']:2d}/10 | cov={pv['token_coverage_any_paradigm_ending']:.3f} | z={pv['z_vs_random_ta_ngrams']:+5.2f} p={pv['p_vs_random_ta_ngrams']:.5f} (Bonf10={pv['bonf_p_10']:.5f})")


if __name__ == "__main__":
    main()
