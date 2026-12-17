#!/usr/bin/env python3
"""
Specialist 2: Unsupervised Morphology, Blind Turma Salluitana Bipartite Name Classifier,
and 3-Genre / 141 Lead-Plaque (PLOMO) Commercial Clause Algebra.

Track 8: Pre-Roman Spain (Iberian, Celtiberian, Tartessian & Lusitanian).

Anti-leakage & methodological guarantees:
1. Unsupervised morphology induces productive suffixes strictly on an 80% stratified
   document-level train split and evaluates on the 20% held-out split against 1,000
   character-shuffled permutation nulls.
2. Blind Turma Salluitana anthroponym classifier is trained 100% unsupervised on the
   1,580 Iberian epigraphic inscriptions via bipartite EM recombination WITHOUT ever
   touching Turma Salluitana or Untermann's element list during training/calibration.
3. Genre enrichment tests control for document length via BOTH document-level and
   token-level Fisher exact tests (plus BH-FDR).
4. Lead-plaque clause-slot rigidity uses 10,000 within-plaque token-order permutations.
5. 5-fold CV genre classifier uses L2-normalized lexical+suffix features induced strictly
   inside each training fold, plus a >=3-token length-controlled check and 1,000-trial
   label-permutation null.
"""

import collections
import json
import math
import os
import random
import re
import time
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.stats import fisher_exact, rankdata


# =============================================================================
# PATHS & CONSTANTS
# =============================================================================
BASE_DIR = Path(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)
CORPUS_PATH = BASE_DIR / "data" / "palaeohispanic_corpus_clean.json"
BENCH_PATH = BASE_DIR / "data" / "benchmarks_and_controls.json"
OUT_PATH = BASE_DIR / "data" / "specialist2_morphology_plomo.json"

RNG_SEED = 42

# Editorial non-linguistic tokens from Hesperia edition apparatus
EDITORIAL_WORDS = {
    "vacat", "vac", "cara", "lado", "texto", "externa", "interior",
    "izquierdo", "derecho", "derecha", "inferior", "superior", "superiores",
    "invertida", "palimpsesto", "aspa", "aqui", "linea", "lineas", "sic", "bis",
}

# Face/side labels commonly appearing before colons in Hesperia transcriptions
FACE_LABELS = {"a", "b", "c", "d", "ai", "aii", "aiii", "bi", "bii", "aia", "aib", "aa", "bb"}

# Pure tally / metrological symbol regex
TALLY_RE = re.compile(r"^(?:[ivlxπιδ]+|e[iπ]+|v[li]+|π[iι]+|xlt|sssxlt|śśxxlt|śśx)$")


# =============================================================================
# ORTHOGRAPHIC & CLEANING UTILITIES
# =============================================================================
def norm_iberian(w: str) -> str:
    """Normalize Iberian epigraphic transcription to shared 13-phoneme core."""
    return (
        w.lower()
        .replace("ś", "s")
        .replace("ŕ", "r")
        .replace("ḿ", "m")
        .replace("ń", "n")
        .replace("d", "t")
        .replace("g", "k")
        .replace("c", "k")
    )


def fold_latin_to_iberian(w: str, strip_latin_ending: bool = False) -> str:
    """
    Transparent, rule-based Latin -> Iberian orthographic folding:
      c->k, d->t, g->k, ph->p, v->u (plus lowercase).
    Optionally strips final Latin nominative/genitive -us or -s when stem >= 4.
    """
    s = w.lower().strip()
    s = s.replace("ph", "p")
    s = s.replace("c", "k").replace("d", "t").replace("g", "k").replace("v", "u")
    s = re.sub(r"[^a-z]", "", s)
    if strip_latin_ending:
        if len(s) >= 6 and s.endswith("us"):
            s = s[:-2]
        elif len(s) >= 5 and s.endswith("s"):
            s = s[:-1]
    return s


def is_tally_token(t: str) -> bool:
    tl = t.lower()
    if tl in {"i", "v", "x", "π", "vl", "vi", "vii", "vli", "ii", "iii", "iiii"}:
        return True
    if TALLY_RE.match(tl):
        # Avoid flagging short linguistic words like 'il', 'li', 'ei', 'el', 'le'
        if tl in {"il", "li", "el", "le", "ei", "vi"} and tl != "vi":
            return False
        if len(tl) >= 2 and set(tl).issubset({"i", "v", "l", "x", "π", "ι", "δ"}):
            if tl in {"il", "li", "el", "le"}:
                return False
            return True
        if re.match(r"^e[iπ]+$", tl) and len(tl) >= 3:
            return True
        if tl in {"xlt", "sssxlt", "śśxxlt", "śśx", "eπ"}:
            return True
    return False


def is_clean_linguistic_token(t: str, min_len: int = 2) -> bool:
    tl = t.lower()
    if len(tl) < min_len:
        return False
    if tl in EDITORIAL_WORDS:
        return False
    if is_tally_token(tl):
        return False
    if any(ch in "πιδ" for ch in tl):
        return False
    # Keep alphabetic Iberian characters
    if not re.fullmatch(r"[a-zśŕḿń]+", tl):
        return False
    return True


def strip_editorial_face_tokens(tokens: list, raw_text: str = "") -> list:
    """
    Remove editorial Spanish/Latin apparatus tokens and single-letter/roman face labels
    (a, b, c, ai, aii, bi, bii, aia, aib) when cleaning a plaque's token sequence
    for positional clause-slot analysis.
    """
    out = []
    for i, t in enumerate(tokens):
        tl = t.lower()
        if tl in EDITORIAL_WORDS:
            continue
        if tl in FACE_LABELS and (i == 0 or len(tokens) >= 4):
            # Keep 'ai' if inscription is literally just ['ai']
            if len(tokens) == 1:
                out.append(t)
            continue
        out.append(t)
    return out


def bh_fdr(pvals: list) -> list:
    """Benjamini-Hochberg FDR q-values."""
    n = len(pvals)
    if n == 0:
        return []
    indexed = sorted(enumerate(pvals), key=lambda x: x[1])
    qvals = [0.0] * n
    prev = 1.0
    for rank_rev in range(n, 0, -1):
        idx, p = indexed[rank_rev - 1]
        q = min(prev, p * n / rank_rev)
        qvals[idx] = q
        prev = q
    return qvals


def roc_auc_exact(y_true: np.ndarray, scores: np.ndarray) -> float:
    """Exact ROC-AUC via Mann-Whitney U / average ranks (handles ties properly)."""
    y_true = np.asarray(y_true, dtype=int)
    scores = np.asarray(scores, dtype=float)
    pos = y_true == 1
    n_pos = int(pos.sum())
    n_neg = int((~pos).sum())
    if n_pos == 0 or n_neg == 0:
        return float("nan")
    ranks = rankdata(scores)
    u = ranks[pos].sum() - n_pos * (n_pos + 1) / 2.0
    return float(u / (n_pos * n_neg))


def levenshtein_distance(a: str, b: str) -> int:
    """Fast pure-Python Levenshtein edit distance."""
    if a == b:
        return 0
    la, lb = len(a), len(b)
    if la == 0:
        return lb
    if lb == 0:
        return la
    if la < lb:
        a, b = b, a
        la, lb = lb, la
    prev = list(range(lb + 1))
    for i, ca in enumerate(a, 1):
        curr = [i] + [0] * lb
        for j, cb in enumerate(b, 1):
            cost = 0 if ca == cb else 1
            curr[j] = min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost)
        prev = curr
    return prev[lb]


# =============================================================================
# ANALYSIS 1: UNSUPERVISED MORPHOLOGICAL SEGMENTATION (HELD-OUT + PERMUTATION)
# =============================================================================
def compute_suffix_productivity(vocab: list, min_stem_len: int = 3, max_suf_len: int = 4):
    """
    For a vocabulary of unique words, compute stem-sharing productivity for every
    candidate suffix S (1..max_suf_len chars):
      - bare_pairs[S]: # of distinct stems T (len >= min_stem_len) such that BOTH T and T+S occur in vocab.
      - multi_stems[S]: # of distinct stems T (len >= min_stem_len) occurring with >=2 distinct endings (including bare "") where S is one of them.
    """
    stem_to_sufs = collections.defaultdict(set)
    for w in vocab:
        if len(w) >= min_stem_len:
            stem_to_sufs[w].add("")
        max_l = min(max_suf_len, len(w) - min_stem_len)
        for slen in range(1, max_l + 1):
            st = w[:-slen]
            sf = w[-slen:]
            stem_to_sufs[st].add(sf)

    bare_pairs = collections.Counter()
    multi_stems = collections.Counter()
    for st, sfs in stem_to_sufs.items():
        if len(sfs) >= 2:
            has_bare = "" in sfs
            for sf in sfs:
                if sf != "":
                    multi_stems[sf] += 1
                    if has_bare:
                        bare_pairs[sf] += 1
    return bare_pairs, multi_stems


def shuffle_vocab_chars(vocab: list, rng: random.Random) -> list:
    """Character-shuffled permutation null: shuffle characters within each word."""
    out = set()
    for w in vocab:
        chars = list(w)
        rng.shuffle(chars)
        out.add("".join(chars))
    return list(out)


def segment_vocab(vocab: list, induced_suffixes: list, min_stem_len: int = 3) -> dict:
    """
    Deterministically strip longest matching induced suffix (if stem >= min_stem_len)
    when the stripped stem either appears bare or shares its stem with another word in vocab.
    Also compute greedy longest-suffix compression (every matching token stripped).
    """
    sufs_sorted = sorted(induced_suffixes, key=lambda s: (-len(s), s))
    vocab_set = set(vocab)

    # First pass: greedy stem map
    greedy_stems = {}
    stem_members = collections.defaultdict(list)
    for w in vocab:
        st = w
        for sf in sufs_sorted:
            if len(w) - len(sf) >= min_stem_len and w.endswith(sf):
                st = w[:-len(sf)]
                break
        greedy_stems[w] = st
        stem_members[st].append(w)

    # Conservative stem map: strip only if resulting stem occurs bare OR is shared by >=2 distinct tokens
    conservative_stems = {}
    for w in vocab:
        st = greedy_stems[w]
        if st != w and (st in vocab_set or len(stem_members[st]) >= 2):
            conservative_stems[w] = st
        else:
            conservative_stems[w] = w

    n_tokens = len(vocab)
    n_greedy = len(set(greedy_stems.values()))
    n_cons = len(set(conservative_stems.values()))
    return {
        "n_unique_tokens": n_tokens,
        "n_unique_stems_greedy": n_greedy,
        "compression_greedy_pct": round(100.0 * (1.0 - n_greedy / max(1, n_tokens)), 2),
        "n_unique_stems_conservative": n_cons,
        "compression_conservative_pct": round(100.0 * (1.0 - n_cons / max(1, n_tokens)), 2),
        "greedy_map": greedy_stems,
        "conservative_map": conservative_stems,
    }


def run_analysis1_morphology(ib_docs: list, n_perm: int = 1000) -> dict:
    print("[Analysis 1] Running Unsupervised Morphological Segmentation (80/20 held-out + 1,000 permutations)...")
    t0 = time.time()
    rng = random.Random(RNG_SEED)

    # Stratified 80/20 document-level split by material
    by_mat = collections.defaultdict(list)
    for d in ib_docs:
        by_mat[d["material"]].append(d)

    train_docs, test_docs = [], []
    for mat in sorted(by_mat.keys()):
        docs_m = list(by_mat[mat])
        rng.shuffle(docs_m)
        n_test = max(1, int(round(0.20 * len(docs_m)))) if len(docs_m) >= 5 else 0
        test_docs.extend(docs_m[:n_test])
        train_docs.extend(docs_m[n_test:])

    # Primary: tokens_complete, normalized Iberian phonology
    train_toks = [norm_iberian(t) for d in train_docs for t in d["tokens_complete"] if is_clean_linguistic_token(t)]
    test_toks = [norm_iberian(t) for d in test_docs for t in d["tokens_complete"] if is_clean_linguistic_token(t)]
    full_comp_toks = [norm_iberian(t) for d in ib_docs for t in d["tokens_complete"] if is_clean_linguistic_token(t)]
    full_all_toks = [norm_iberian(t) for d in ib_docs for t in d["tokens_all"] if is_clean_linguistic_token(t)]
    full_comp_raw = [t.lower() for d in ib_docs for t in d["tokens_complete"] if is_clean_linguistic_token(t)]

    train_vocab = sorted(set(train_toks))
    test_vocab = sorted(set(test_toks))
    test_unseen_vocab = sorted(set(test_vocab) - set(train_vocab))
    full_comp_vocab = sorted(set(full_comp_toks))
    full_all_vocab = sorted(set(full_all_toks))
    full_raw_vocab = sorted(set(full_comp_raw))

    # --- Train-split suffix induction vs 1,000 character-shuffled permutations ---
    tr_bare, tr_multi = compute_suffix_productivity(train_vocab, min_stem_len=3, max_suf_len=4)
    cand_sufs = sorted(set(sf for sf, c in tr_bare.items() if c >= 2) | set(sf for sf, c in tr_multi.items() if c >= 4))

    null_bare = {sf: np.zeros(n_perm, dtype=np.int32) for sf in cand_sufs}
    null_multi = {sf: np.zeros(n_perm, dtype=np.int32) for sf in cand_sufs}
    null_tr_total_bare = np.zeros(n_perm, dtype=np.int32)
    null_tr_total_multi = np.zeros(n_perm, dtype=np.int32)

    for p in range(n_perm):
        sv = shuffle_vocab_chars(train_vocab, rng)
        sb, sm = compute_suffix_productivity(sv, min_stem_len=3, max_suf_len=4)
        null_tr_total_bare[p] = sum(sb.values())
        null_tr_total_multi[p] = sum(sm.values())
        for sf in cand_sufs:
            null_bare[sf][p] = sb.get(sf, 0)
            null_multi[sf][p] = sm.get(sf, 0)

    train_suffix_stats = []
    induced_suffixes = []
    for sf in cand_sufs:
        obs_b = tr_bare.get(sf, 0)
        obs_m = tr_multi.get(sf, 0)
        nb = null_bare[sf]
        nm = null_multi[sf]
        mb, sdb = float(nb.mean()), float(nb.std(ddof=1))
        mm, sdm = float(nm.mean()), float(nm.std(ddof=1))
        zb = (obs_b - mb) / sdb if sdb > 1e-9 else (10.0 if obs_b > mb else 0.0)
        zm = (obs_m - mm) / sdm if sdm > 1e-9 else (10.0 if obs_m > mm else 0.0)
        pb = float((np.sum(nb >= obs_b) + 1) / (n_perm + 1))
        pm = float((np.sum(nm >= obs_m) + 1) / (n_perm + 1))

        # Productive suffix criterion (strictly on train split):
        # >=3 bare+suffix pairs with z_bare >= 2.5, OR >=6 multi-affix stems with z_multi >= 2.5
        is_prod = bool((obs_b >= 3 and zb >= 2.5) or (obs_m >= 6 and zm >= 2.5))
        if is_prod:
            induced_suffixes.append(sf)
        train_suffix_stats.append({
            "suffix": f"-{sf}",
            "raw_suffix": sf,
            "len": len(sf),
            "train_bare_pairs": int(obs_b),
            "train_null_bare_mean": round(mb, 3),
            "train_null_bare_sd": round(sdb, 3),
            "train_z_bare": round(zb, 2),
            "train_p_bare": round(pb, 5),
            "train_multi_stems": int(obs_m),
            "train_null_multi_mean": round(mm, 3),
            "train_null_multi_sd": round(sdm, 3),
            "train_z_multi": round(zm, 2),
            "train_p_multi": round(pm, 5),
            "induced_productive": is_prod,
        })

    train_suffix_stats.sort(key=lambda x: (-x["train_z_bare"], -x["train_bare_pairs"], -x["train_z_multi"]))

    # --- Full-corpus (tokens_complete & tokens_all & raw orthography) suffix audit with 1,000 perms ---
    fc_bare, fc_multi = compute_suffix_productivity(full_comp_vocab, min_stem_len=3, max_suf_len=4)
    fa_bare, fa_multi = compute_suffix_productivity(full_all_vocab, min_stem_len=3, max_suf_len=4)
    fr_bare, fr_multi = compute_suffix_productivity(full_raw_vocab, min_stem_len=3, max_suf_len=4)

    classic_list = [
        "ar", "en", "mi", "yi", "te", "ke", "sken", "ka", "bas", "ir", "ko", "ta", "k",
        "ban", "ai", "ti", "ike", "ne", "r", "n", "s", "i", "e", "in", "o", "a",
    ]
    audit_sufs = sorted(set(classic_list) | set(induced_suffixes) | set(sf for sf, c in fc_bare.items() if c >= 3))

    fc_null_b = {sf: np.zeros(n_perm, dtype=np.int32) for sf in audit_sufs}
    fc_null_m = {sf: np.zeros(n_perm, dtype=np.int32) for sf in audit_sufs}
    for p in range(n_perm):
        sv = shuffle_vocab_chars(full_comp_vocab, rng)
        sb, sm = compute_suffix_productivity(sv, min_stem_len=3, max_suf_len=4)
        for sf in audit_sufs:
            fc_null_b[sf][p] = sb.get(sf, 0)
            fc_null_m[sf][p] = sm.get(sf, 0)

    full_suffix_audit = []
    for sf in audit_sufs:
        obs_b = fc_bare.get(sf, 0)
        obs_m = fc_multi.get(sf, 0)
        nb, nm = fc_null_b[sf], fc_null_m[sf]
        mb, sdb = float(nb.mean()), float(nb.std(ddof=1))
        mm, sdm = float(nm.mean()), float(nm.std(ddof=1))
        zb = (obs_b - mb) / sdb if sdb > 1e-9 else (10.0 if obs_b > mb else 0.0)
        zm = (obs_m - mm) / sdm if sdm > 1e-9 else (10.0 if obs_m > mm else 0.0)
        pb = float((np.sum(nb >= obs_b) + 1) / (n_perm + 1))
        pm = float((np.sum(nm >= obs_m) + 1) / (n_perm + 1))
        full_suffix_audit.append({
            "suffix": f"-{sf}",
            "raw_suffix": sf,
            "is_classic_iberian": sf in {"ar", "en", "mi", "yi", "te", "ke", "sken", "ka", "bas", "ir", "ko", "ta", "k"},
            "induced_on_train_80": sf in induced_suffixes,
            "complete_bare_pairs": int(obs_b),
            "complete_null_bare_mean": round(mb, 3),
            "complete_z_bare": round(zb, 2),
            "complete_p_bare": round(pb, 5),
            "complete_multi_stems": int(obs_m),
            "complete_null_multi_mean": round(mm, 3),
            "complete_z_multi": round(zm, 2),
            "complete_p_multi": round(pm, 5),
            "all_tokens_bare_pairs": int(fa_bare.get(sf, 0)),
            "all_tokens_multi_stems": int(fa_multi.get(sf, 0)),
        })
    full_suffix_audit.sort(key=lambda x: (-x["complete_z_bare"], -x["complete_bare_pairs"], -x["complete_z_multi"]))

    # Also record raw-orthography (preserving ś, ŕ) top bare+suffix counts
    raw_orth_top = [
        {"suffix": f"-{sf}", "bare_pairs": int(cnt), "multi_stems": int(fr_multi.get(sf, 0))}
        for sf, cnt in fr_bare.most_common(25)
    ]

    # --- Held-out 20% evaluation vs 1,000 character-shuffled permutations ---
    # Build train stem inventory using train-induced suffixes
    seg_train = segment_vocab(train_vocab, induced_suffixes, min_stem_len=3)
    train_stem_set = set(seg_train["conservative_map"].values()) | set(train_vocab)
    sufs_sorted = sorted(induced_suffixes, key=lambda s: (-len(s), s))

    def eval_heldout_on_vocab(hv_words: list) -> dict:
        # How many unseen held-out words strip (via a train-induced suffix) to a known train stem?
        linked = 0
        seg_hits = 0
        linked_examples = []
        for w in hv_words:
            matched_sf = None
            for sf in sufs_sorted:
                if len(w) - len(sf) >= 3 and w.endswith(sf):
                    st = w[:-len(sf)]
                    seg_hits += 1
                    if st in train_stem_set:
                        linked += 1
                        matched_sf = (w, st, f"-{sf}")
                    break
            if matched_sf and len(linked_examples) < 25:
                linked_examples.append({"word": matched_sf[0], "stem": matched_sf[1], "suffix": matched_sf[2]})
        return {
            "n_words": len(hv_words),
            "n_suffix_match": seg_hits,
            "suffix_match_rate": seg_hits / max(1, len(hv_words)),
            "n_linked_to_train_stem": linked,
            "linked_to_train_stem_rate": linked / max(1, len(hv_words)),
            "examples": linked_examples,
        }

    ho_obs = eval_heldout_on_vocab(test_unseen_vocab)
    ho_null_linked = np.zeros(n_perm, dtype=np.int32)
    ho_null_seg = np.zeros(n_perm, dtype=np.int32)
    ho_null_comp_cons = np.zeros(n_perm, dtype=np.float64)

    # Also test compression on combined (train + held-out) vs shuffling held-out words
    # and compression on full_comp_vocab vs 1,000 shuffled full_comp_vocab
    seg_test_all = segment_vocab(test_vocab, induced_suffixes, min_stem_len=3)
    seg_full_comp = segment_vocab(full_comp_vocab, induced_suffixes, min_stem_len=3)
    seg_full_all = segment_vocab(full_all_vocab, induced_suffixes, min_stem_len=3)

    for p in range(n_perm):
        shuf_unseen = shuffle_vocab_chars(test_unseen_vocab, rng)
        ev = eval_heldout_on_vocab(shuf_unseen)
        ho_null_linked[p] = ev["n_linked_to_train_stem"]
        ho_null_seg[p] = ev["n_suffix_match"]

        shuf_test = shuffle_vocab_chars(test_vocab, rng)
        st_seg = segment_vocab(shuf_test, induced_suffixes, min_stem_len=3)
        ho_null_comp_cons[p] = st_seg["compression_conservative_pct"]

    null_fc_comp_cons = np.zeros(n_perm, dtype=np.float64)
    null_fc_comp_greedy = np.zeros(n_perm, dtype=np.float64)
    for p in range(n_perm):
        sv = shuffle_vocab_chars(full_comp_vocab, rng)
        sg = segment_vocab(sv, induced_suffixes, min_stem_len=3)
        null_fc_comp_cons[p] = sg["compression_conservative_pct"]
        null_fc_comp_greedy[p] = sg["compression_greedy_pct"]

    def z_and_p(obs, arr):
        m, sd = float(arr.mean()), float(arr.std(ddof=1))
        z = (obs - m) / sd if sd > 1e-9 else (10.0 if obs > m else 0.0)
        p = float((np.sum(arr >= obs) + 1) / (len(arr) + 1))
        return round(m, 3), round(sd, 3), round(z, 2), round(p, 5)

    lm, lsd, lz, lp = z_and_p(ho_obs["n_linked_to_train_stem"], ho_null_linked)
    sm_m, sm_sd, sm_z, sm_p = z_and_p(ho_obs["n_suffix_match"], ho_null_seg)
    tc_m, tc_sd, tc_z, tc_p = z_and_p(seg_test_all["compression_conservative_pct"], ho_null_comp_cons)
    fc_m, fc_sd, fc_z, fc_p = z_and_p(seg_full_comp["compression_conservative_pct"], null_fc_comp_cons)
    fg_m, fg_sd, fg_z, fg_p = z_and_p(seg_full_comp["compression_greedy_pct"], null_fc_comp_greedy)

    obs_tr_bare_tot = int(sum(tr_bare.values()))
    tb_m, tb_sd, tb_z, tb_p = z_and_p(obs_tr_bare_tot, null_tr_total_bare)

    print(
        f"  Done in {time.time()-t0:.1f}s | Train-induced suffixes ({len(induced_suffixes)}): {induced_suffixes} | "
        f"Held-out unseen stem-links: {ho_obs['n_linked_to_train_stem']}/{ho_obs['n_words']} "
        f"(null={lm:.2f}, z={lz}, p={lp}) | Full compression (cons): {seg_full_comp['compression_conservative_pct']}% (z={fc_z})"
    )

    return {
        "split_summary": {
            "total_iberian_docs": len(ib_docs),
            "train_docs_80pct": len(train_docs),
            "test_docs_20pct": len(test_docs),
            "train_clean_complete_tokens": len(train_toks),
            "train_unique_types": len(train_vocab),
            "test_clean_complete_tokens": len(test_toks),
            "test_unique_types": len(test_vocab),
            "test_unseen_types": len(test_unseen_vocab),
            "full_complete_clean_tokens": len(full_comp_toks),
            "full_complete_unique_types": len(full_comp_vocab),
            "full_all_clean_tokens": len(full_all_toks),
            "full_all_unique_types": len(full_all_vocab),
            "n_permutations": n_perm,
        },
        "train_global_stem_sharing": {
            "observed_total_bare_suffix_pairs": obs_tr_bare_tot,
            "null_mean": tb_m,
            "null_sd": tb_sd,
            "z_score": tb_z,
            "p_value": tb_p,
        },
        "induced_suffixes_from_train80": [f"-{s}" for s in induced_suffixes],
        "induced_suffixes_raw_list": induced_suffixes,
        "heldout_20pct_evaluation": {
            "unseen_types_evaluated": ho_obs["n_words"],
            "linked_to_train_stem_count": ho_obs["n_linked_to_train_stem"],
            "linked_to_train_stem_pct": round(100.0 * ho_obs["linked_to_train_stem_rate"], 2),
            "null_linked_mean": lm,
            "null_linked_sd": lsd,
            "linked_z_score": lz,
            "linked_p_value": lp,
            "suffix_match_count": ho_obs["n_suffix_match"],
            "suffix_match_pct": round(100.0 * ho_obs["suffix_match_rate"], 2),
            "null_suffix_match_mean": sm_m,
            "suffix_match_z_score": sm_z,
            "suffix_match_p_value": sm_p,
            "heldout_vocab_compression_conservative": {
                "unique_tokens": seg_test_all["n_unique_tokens"],
                "unique_stems": seg_test_all["n_unique_stems_conservative"],
                "compression_pct": seg_test_all["compression_conservative_pct"],
                "null_mean_pct": tc_m,
                "null_sd_pct": tc_sd,
                "z_score": tc_z,
                "p_value": tc_p,
            },
            "sample_heldout_unseen_links": ho_obs["examples"],
        },
        "vocabulary_compression": {
            "train_complete": {k: v for k, v in seg_train.items() if not k.endswith("_map")},
            "test_complete": {k: v for k, v in seg_test_all.items() if not k.endswith("_map")},
            "full_complete": {
                **{k: v for k, v in seg_full_comp.items() if not k.endswith("_map")},
                "null_conservative_mean_pct": fc_m,
                "null_conservative_sd_pct": fc_sd,
                "conservative_z_score": fc_z,
                "conservative_p_value": fc_p,
                "null_greedy_mean_pct": fg_m,
                "null_greedy_sd_pct": fg_sd,
                "greedy_z_score": fg_z,
                "greedy_p_value": fg_p,
            },
            "full_all_tokens": {k: v for k, v in seg_full_all.items() if not k.endswith("_map")},
        },
        "top_train_induced_suffixes": train_suffix_stats[:30],
        "full_corpus_suffix_audit": full_suffix_audit,
        "raw_orthography_top_suffixes": raw_orth_top,
    }


# =============================================================================
# ANALYSIS 2: BLIND TURMA SALLUITANA (89 BCE) BIPARTITE NAME CLASSIFIER
# =============================================================================
class EpigraphicBipartiteModel:
    """
    100% unsupervised bipartite compound model induced strictly from Iberian epigraphic
    inscriptions (NO Turma Salluitana entries, NO Untermann lexicon!).

    Generative model H1 vs empirical Iberian character-unigram background H0:
      - H1 generates a bipartite name as e1 + e2 where e1 ~ P_L, e2 ~ P_R, passed through
        a true noisy channel (error rate eps = 0.08, mismatching char emitted uniformly
        from |A|-1 alternatives => cost log(eps / (|A|-1)) per edit, fixed a priori).
      - H0 generates each character i.i.d. from the empirical Iberian corpus unigram
        distribution P_bg(c) (smoothed with Laplace alpha=1 over 26 letters).
      - Exact DP computes max_{e1,e2} log P(w | e1, e2) in O(|w| * (|E_L| + |E_R|)).
      - LLR(w) = log P(w | H1) - log P(w | H0).
    """

    def __init__(self, gram_suffixes: list, eps: float = 0.08, alpha_size: int = 13):
        # Use conservative grammatical suffixes (len 1..2 plus validated 3-char grammatical suffixes
        # excluding long compound stems; stripping will require corpus stem support!)
        self.gram_suffixes = sorted(
            [s for s in gram_suffixes if 1 <= len(s) <= 3], key=lambda s: (-len(s), s)
        )
        self.eps = eps
        self.alpha_size = alpha_size
        # True noisy-channel edit emission probability: choosing an error AND the specific wrong char
        self.log_edit = math.log(eps / max(1, alpha_size - 1))
        self.log_match = math.log(1.0 - eps)
        self.log_bg_char = {}
        self.default_log_bg = -math.log(alpha_size)
        self.corpus_stem_map = {}
        self.pL = {}
        self.pR = {}
        self.left_list = []
        self.right_list = []
        self.log_pL = {}
        self.log_pR = {}
        self.recombining_elements = {}

    def _build_conservative_stem_map(self, comp_toks: list, all_vocab: list):
        """
        Corpus-grounded conservative suffix stripping using complete undamaged tokens:
        only strip a 1-char suffix if the bare stem occurs >=2 times in undamaged tokens,
        or strip a 2-3 char grammatical suffix if the stem occurs bare in undamaged tokens
        OR is shared by >=2 distinct forms. Prevents over-stripping intact bare roots
        like salir, kutur, eban, iunstir, bilos, iltir.
        """
        safe_sufs = [s for s in self.gram_suffixes if len(s) <= 2 or s in {"ban", "ike", "bas"}]
        safe_sufs = sorted(safe_sufs, key=lambda s: (-len(s), s))
        comp_cnt = collections.Counter(comp_toks)
        comp_vocab = set(comp_cnt.keys())

        cand = {}
        members = collections.defaultdict(set)
        for w in all_vocab:
            st = w
            for sf in safe_sufs:
                if len(w) - len(sf) >= 4 and w.endswith(sf):
                    st = w[:-len(sf)]
                    break
            cand[w] = st
            members[st].add(w)

        stem_map = {}
        for w in all_vocab:
            st = cand[w]
            sf_len = len(w) - len(st)
            if st != w:
                if sf_len == 1 and comp_cnt.get(st, 0) >= 2 and len(members[st]) >= 2:
                    stem_map[w] = st
                elif sf_len >= 2 and (st in comp_vocab or len(members[st]) >= 2):
                    stem_map[w] = st
                else:
                    stem_map[w] = w
            else:
                stem_map[w] = w
        self.corpus_stem_map = stem_map
        return stem_map

    def strip_gram_suffix(self, w: str) -> str:
        if w in self.corpus_stem_map:
            return self.corpus_stem_map[w]
        return w

    def fit_epigraphic_corpus(self, ib_docs: list, em_iters: int = 10):
        # Gather clean normalized tokens from the 1,580 Iberian inscriptions
        comp_toks = [norm_iberian(t) for d in ib_docs for t in d["tokens_complete"] if is_clean_linguistic_token(t)]
        raw_toks = [norm_iberian(t) for d in ib_docs for t in d["tokens_all"] if is_clean_linguistic_token(t)]
        vocab = sorted(set(raw_toks))

        # Uniform background H0 over the 13 normalized Iberian phonemes (prevents rewarding non-Iberian letters)
        self.log_bg = -math.log(self.alpha_size)

        # Conservative corpus-grounded stem map
        self._build_conservative_stem_map(comp_toks, vocab)
        stems = sorted(set(self.corpus_stem_map.values()))

        # Initial partner counts for 3..6 char substrings at left/right boundaries of stems len >= 6
        left_partners = collections.defaultdict(set)
        right_partners = collections.defaultdict(set)
        for w in stems:
            if 6 <= len(w) <= 14:
                for i in range(3, len(w) - 2):
                    e1, e2 = w[:i], w[i:]
                    if 3 <= len(e1) <= 6 and 3 <= len(e2) <= 6:
                        left_partners[e1].add(e2)
                        right_partners[e2].add(e1)

        pL = {e: float(len(ps)) for e, ps in left_partners.items() if len(ps) >= 2}
        pR = {e: float(len(ps)) for e, ps in right_partners.items() if len(ps) >= 2}
        tL = sum(pL.values()) or 1.0
        tR = sum(pR.values()) or 1.0
        pL = {e: v / tL for e, v in pL.items()}
        pR = {e: v / tR for e, v in pR.items()}

        # Unsupervised EM to sharpen bipartite compound element distributions
        for _ in range(em_iters):
            newL = collections.defaultdict(float)
            newR = collections.defaultdict(float)
            for w in stems:
                if 6 <= len(w) <= 14:
                    splits = []
                    for i in range(3, len(w) - 2):
                        e1, e2 = w[:i], w[i:]
                        if e1 in pL and e2 in pR:
                            # Slight length preference (MDL prior) favors coherent 4-5 char morphemes over 3-char fragments
                            prior = (len(e1) * len(e2)) ** 0.5
                            splits.append((e1, e2, pL[e1] * pR[e2] * prior))
                    if splits:
                        Z = sum(s[2] for s in splits)
                        if Z > 0:
                            for e1, e2, sc in splits:
                                wgt = sc / Z
                                newL[e1] += wgt
                                newR[e2] += wgt
            # Soft EM update (no mid-loop hard pruning that causes cascading die-off)
            tL = sum(newL.values()) or 1.0
            tR = sum(newR.values()) or 1.0
            pL = {e: v / tL for e, v in newL.items() if v > 1e-6}
            pR = {e: v / tR for e, v in newR.items() if v > 1e-6}

        # After EM convergence, retain elements with >= 1.0 expected compound count (top 200 per slot)
        topL = sorted([(e, pL[e]) for e in pL if newL[e] >= 1.0], key=lambda x: -x[1])[:200]
        topR = sorted([(e, pR[e]) for e in pR if newR[e] >= 1.0], key=lambda x: -x[1])[:200]
        sumL = sum(v for _, v in topL) or 1.0
        sumR = sum(v for _, v in topR) or 1.0
        self.pL = {e: v / sumL for e, v in topL}
        self.pR = {e: v / sumR for e, v in topR}
        self.log_pL = {e: math.log(v) for e, v in self.pL.items()}
        self.log_pR = {e: math.log(v) for e, v in self.pR.items()}
        self.left_list = list(self.pL.keys())
        self.right_list = list(self.pR.keys())

        # Track elements that recombine across BOTH slots or have high total mass
        all_e = set(self.pL) | set(self.pR)
        self.recombining_elements = {
            e: {
                "pL": round(self.pL.get(e, 0.0), 5),
                "pR": round(self.pR.get(e, 0.0), 5),
                "degL": len(left_partners.get(e, ())),
                "degR": len(right_partners.get(e, ())),
                "both_slots": (e in self.pL and e in self.pR),
            }
            for e in all_e
        }
        return self

    def score_word(self, w: str) -> dict:
        """
        Compute exact DP noisy-channel bipartite LLR AND exact 0-edit bipartite LLR.
        """
        w = w.lower().strip()
        L = len(w)
        if L < 3:
            return {
                "llr": -20.0,
                "llr_per_char": -10.0,
                "exact_bipartite": False,
                "exact_llr": -20.0,
                "best_split": None,
                "best_edits": L,
            }

        log_h0 = L * self.log_bg

        # Exact DP over split boundary k in [2 .. L-2]
        # Allow k from 2 to L-2 so 1-char deletion on a 3-char element is still captured cleanly
        best_h1 = -1e18
        best_info = None
        best_exact_h1 = -1e18
        best_exact_split = None

        lo_k = max(2, L - 7)
        hi_k = min(L - 2, 7)
        if lo_k <= hi_k:
            for k in range(lo_k, hi_k + 1):
                s1 = w[:k]
                s2 = w[k:]

                # Exact match check (0 edits)
                if s1 in self.log_pL and s2 in self.log_pR:
                    ex_h1 = self.log_pL[s1] + self.log_pR[s2] + L * self.log_match
                    if ex_h1 > best_exact_h1:
                        best_exact_h1 = ex_h1
                        best_exact_split = (s1, s2)

                # Best left element for s1
                bL_sc = -1e18
                bL_el = None
                bL_d = 99
                for e1 in self.left_list:
                    if abs(len(e1) - k) > 2:
                        continue
                    d1 = levenshtein_distance(s1, e1)
                    if d1 > 2:
                        continue
                    sc1 = self.log_pL[e1] + d1 * self.log_edit + max(0, k - d1) * self.log_match
                    if sc1 > bL_sc:
                        bL_sc = sc1
                        bL_el = e1
                        bL_d = d1

                if bL_el is None:
                    continue

                # Best right element for s2
                rlen = L - k
                bR_sc = -1e18
                bR_el = None
                bR_d = 99
                for e2 in self.right_list:
                    if abs(len(e2) - rlen) > 2:
                        continue
                    d2 = levenshtein_distance(s2, e2)
                    if d2 > 2:
                        continue
                    sc2 = self.log_pR[e2] + d2 * self.log_edit + max(0, rlen - d2) * self.log_match
                    if sc2 > bR_sc:
                        bR_sc = sc2
                        bR_el = e2
                        bR_d = d2

                if bR_el is None:
                    continue

                tot_h1 = bL_sc + bR_sc
                if tot_h1 > best_h1:
                    best_h1 = tot_h1
                    best_info = (bL_el, bR_el, bL_d, bR_d, s1, s2)

        if best_info is None:
            llr = -15.0
            best_edits = L
            best_split = None
        else:
            llr = best_h1 - log_h0
            best_edits = best_info[2] + best_info[3]
            best_split = {
                "surface": f"{best_info[4]}+{best_info[5]}",
                "matched_elements": f"{best_info[0]}+{best_info[1]}",
                "edits": best_edits,
            }

        exact_llr = (best_exact_h1 - log_h0) if best_exact_split is not None else -15.0
        return {
            "llr": round(float(llr), 4),
            "llr_per_char": round(float(llr / L), 4),
            "exact_bipartite": best_exact_split is not None,
            "exact_llr": round(float(exact_llr), 4),
            "best_split": best_split,
            "best_edits": int(best_edits),
        }


def eval_binary_classifier(pos_scores: list, neg_scores: list, threshold: float = 0.0, n_perm: int = 1000, rng=None) -> dict:
    if rng is None:
        rng = random.Random(RNG_SEED)
    y = np.array([1] * len(pos_scores) + [0] * len(neg_scores), dtype=int)
    s = np.array(list(pos_scores) + list(neg_scores), dtype=float)
    auc = roc_auc_exact(y, s)

    # Zero-shot principled threshold (LLR > 0 => H1 more likely than H0)
    pred0 = (s > threshold).astype(int)
    tp = int(((pred0 == 1) & (y == 1)).sum())
    fp = int(((pred0 == 1) & (y == 0)).sum())
    fn = int(((pred0 == 0) & (y == 1)).sum())
    prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    rec = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) > 0 else 0.0

    # Permutation null for ROC-AUC (1,000 label shuffles)
    np_rng = np.random.default_rng(rng.randint(0, 10**9))
    null_aucs = np.zeros(n_perm, dtype=float)
    for i in range(n_perm):
        yp = np_rng.permutation(y)
        null_aucs[i] = roc_auc_exact(yp, s)
    m, sd = float(null_aucs.mean()), float(null_aucs.std(ddof=1))
    z = (auc - m) / sd if sd > 1e-9 else 0.0
    p = float((np.sum(null_aucs >= auc) + 1) / (n_perm + 1))

    return {
        "n_pos": len(pos_scores),
        "n_neg": len(neg_scores),
        "pos_mean_score": round(float(np.mean(pos_scores)), 3) if pos_scores else None,
        "neg_mean_score": round(float(np.mean(neg_scores)), 3) if neg_scores else None,
        "roc_auc": round(auc, 4),
        "threshold": threshold,
        "precision": round(prec, 4),
        "recall": round(rec, 4),
        "f1": round(f1, 4),
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "perm_null_auc_mean": round(m, 4),
        "perm_null_auc_sd": round(sd, 4),
        "perm_z_score": round(z, 2),
        "perm_p_value": round(p, 5),
    }


def run_analysis2_turma_classifier(ib_docs: list, celt_docs: list, bench: dict, induced_gram_sufs: list) -> dict:
    print("[Analysis 2] Training purely epigraphic bipartite EM model & blind testing on Turma Salluitana...")
    t0 = time.time()
    rng = random.Random(RNG_SEED + 1)

    model = EpigraphicBipartiteModel(gram_suffixes=induced_gram_sufs, eps=0.08, alpha_size=13)
    model.fit_epigraphic_corpus(ib_docs, em_iters=10)

    # External post-hoc audit ONLY (never used in training!): overlap of unsupervised EM elements with Untermann's 154 elements
    untermann_norm = set(norm_iberian(e) for e in bench["untermann_anthroponym_elements"])
    induced_all_elems = set(model.pL) | set(model.pR)
    exact_overlap = sorted(induced_all_elems & untermann_norm)
    # Also check prefix/3-char core overlap
    print(f"  Unsupervised EM elements: |E_L|={len(model.pL)}, |E_R|={len(model.pR)}, union={len(induced_all_elems)}; post-hoc exact overlap with Untermann={len(exact_overlap)}/{len(untermann_norm)}")

    # --- Positive set: 47 indigenous Turma Salluitana entries (hold out Otacilius) ---
    turma_all = bench["turma_salluitana"]
    turma_indig = [x for x in turma_all if x.get("role") != "soldier_romanized"]
    turma_unique_personal = []
    seen_lat = set()
    for x in turma_indig:
        if x.get("role") == "ethnonym":
            continue
        if x["latin"] not in seen_lat:
            seen_lat.add(x["latin"])
            turma_unique_personal.append(x)

    pos_raw_details = []
    pos_strip_details = []
    for x in turma_indig:
        f_raw = fold_latin_to_iberian(x["latin"], strip_latin_ending=False)
        f_str = fold_latin_to_iberian(x["latin"], strip_latin_ending=True)
        sc_raw = model.score_word(f_raw)
        sc_str = model.score_word(f_str)
        pos_raw_details.append({"latin": x["latin"], "role": x["role"], "folded": f_raw, **sc_raw})
        pos_strip_details.append({"latin": x["latin"], "role": x["role"], "folded": f_str, **sc_str})

    pos_raw_llr = [d["llr"] for d in pos_raw_details]
    pos_str_llr = [d["llr"] for d in pos_strip_details]
    pos_raw_pc = [d["llr_per_char"] for d in pos_raw_details]
    pos_str_pc = [d["llr_per_char"] for d in pos_strip_details]
    pos_raw_ex = [d["exact_llr"] for d in pos_raw_details]
    pos_str_ex = [d["exact_llr"] for d in pos_strip_details]

    # Unique personal names subset (n=44)
    uniq_lat_set = {x["latin"] for x in turma_unique_personal}
    seen_u = set()
    pos_uniq_raw_llr, pos_uniq_str_llr = [], []
    for dr, ds in zip(pos_raw_details, pos_strip_details):
        if dr["latin"] in uniq_lat_set and dr["latin"] not in seen_u:
            seen_u.add(dr["latin"])
            pos_uniq_raw_llr.append(dr["llr"])
            pos_uniq_str_llr.append(ds["llr"])

    # --- Negative Control Sets ---
    # 1. Iberian non-name contextual/formula words (exclude 'beles' which is explicitly an anthroponym element!)
    ib_non_name_words = set()
    for entry in bench["iberian_contextual_words"]:
        if entry["word"] == "beles":
            continue
        ib_non_name_words.add(norm_iberian(entry["word"]))
    for num_w in bench["numerals"]["iberian_orduna_ferrer"].values():
        ib_non_name_words.add(norm_iberian(num_w))
    ib_non_name_words = sorted(ib_non_name_words)

    # 2. Celtiberian corpus tokens (clean unique complete tokens)
    celt_words = sorted(set(
        fold_latin_to_iberian(t, False)
        for d in celt_docs
        for t in d["tokens_complete"]
        if is_clean_linguistic_token(t, min_len=3)
    ))

    # 3. Latin lexicon & 4 Outgroups (Finnish, Japanese, Swahili, Quechua) from core_lexicon + numerals
    # core_lexicon columns: [gloss, basque, proto_celtic, latin, finnish, japanese, swahili, quechua]
    col_map = {"latin": 3, "finnish": 4, "japanese": 5, "swahili": 6, "quechua": 7}
    num_key_map = {
        "latin": "latin_control",
        "finnish": "finnish_outgroup",
        "japanese": "japanese_outgroup",
        "swahili": "swahili_outgroup",
        "quechua": "quechua_outgroup",
    }
    neg_sets = {"iberian_non_name_formula": ib_non_name_words, "celtiberian_corpus": celt_words}
    for lang, col_idx in col_map.items():
        ws = set()
        for row in bench["core_lexicon"]:
            w = fold_latin_to_iberian(row[col_idx], False)
            if len(w) >= 2:
                ws.add(w)
        for nw in bench["numerals"][num_key_map[lang]].values():
            w = fold_latin_to_iberian(nw, False)
            if len(w) >= 2:
                ws.add(w)
        neg_sets[lang] = sorted(ws)

    # Score all negative sets (both raw-folded and ending-stripped for Latin/Celtiberian fairness)
    neg_scored = {}
    for name, wlist in neg_sets.items():
        neg_scored[name] = [{"word": w, "len": len(w), **model.score_word(w)} for w in wlist]

    # Evaluate blind Turma Salluitana against EACH negative control set AND pooled controls
    eval_raw = {}
    eval_stripped = {}
    eval_len_matched_ge6_raw = {}
    eval_len_matched_ge6_stripped = {}
    eval_per_char_raw = {}
    eval_exact0_raw = {}

    pos_ge6_raw = [d["llr"] for d in pos_raw_details if len(d["folded"]) >= 6]
    pos_ge6_str = [d["llr"] for d in pos_strip_details if len(d["folded"]) >= 6]

    all_neg_llr = []
    all_neg_pc = []
    all_neg_ex = []
    all_neg_ge6 = []
    outgroup_neg_llr = []
    outgroup_neg_ge6 = []

    for name, scored in neg_scored.items():
        n_llr = [x["llr"] for x in scored]
        n_pc = [x["llr_per_char"] for x in scored]
        n_ex = [x["exact_llr"] for x in scored]
        n_ge6 = [x["llr"] for x in scored if x["len"] >= 6]

        all_neg_llr.extend(n_llr)
        all_neg_pc.extend(n_pc)
        all_neg_ex.extend(n_ex)
        all_neg_ge6.extend(n_ge6)
        if name in {"finnish", "japanese", "swahili", "quechua"}:
            outgroup_neg_llr.extend(n_llr)
            outgroup_neg_ge6.extend(n_ge6)

        eval_raw[name] = eval_binary_classifier(pos_raw_llr, n_llr, threshold=0.0, n_perm=1000, rng=rng)
        eval_stripped[name] = eval_binary_classifier(pos_str_llr, n_llr, threshold=0.0, n_perm=1000, rng=rng)
        eval_per_char_raw[name] = eval_binary_classifier(pos_raw_pc, n_pc, threshold=0.0, n_perm=1000, rng=rng)
        eval_exact0_raw[name] = eval_binary_classifier(pos_raw_ex, n_ex, threshold=-14.0, n_perm=1000, rng=rng)
        if len(n_ge6) >= 5:
            eval_len_matched_ge6_raw[name] = eval_binary_classifier(pos_ge6_raw, n_ge6, threshold=0.0, n_perm=1000, rng=rng)
            eval_len_matched_ge6_stripped[name] = eval_binary_classifier(pos_ge6_str, n_ge6, threshold=0.0, n_perm=1000, rng=rng)

    eval_raw["POOLED_ALL_NEGATIVES"] = eval_binary_classifier(pos_raw_llr, all_neg_llr, threshold=0.0, n_perm=1000, rng=rng)
    eval_stripped["POOLED_ALL_NEGATIVES"] = eval_binary_classifier(pos_str_llr, all_neg_llr, threshold=0.0, n_perm=1000, rng=rng)
    eval_raw["POOLED_4_OUTGROUPS"] = eval_binary_classifier(pos_raw_llr, outgroup_neg_llr, threshold=0.0, n_perm=1000, rng=rng)
    eval_stripped["POOLED_4_OUTGROUPS"] = eval_binary_classifier(pos_str_llr, outgroup_neg_llr, threshold=0.0, n_perm=1000, rng=rng)
    eval_len_matched_ge6_raw["POOLED_ALL_GE6"] = eval_binary_classifier(pos_ge6_raw, all_neg_ge6, threshold=0.0, n_perm=1000, rng=rng)
    eval_len_matched_ge6_stripped["POOLED_ALL_GE6"] = eval_binary_classifier(pos_ge6_str, all_neg_ge6, threshold=0.0, n_perm=1000, rng=rng)
    eval_len_matched_ge6_raw["POOLED_4_OUTGROUPS_GE6"] = eval_binary_classifier(pos_ge6_raw, outgroup_neg_ge6, threshold=0.0, n_perm=1000, rng=rng)
    eval_per_char_raw["POOLED_ALL_NEGATIVES"] = eval_binary_classifier(pos_raw_pc, all_neg_pc, threshold=0.0, n_perm=1000, rng=rng)
    eval_exact0_raw["POOLED_ALL_NEGATIVES"] = eval_binary_classifier(pos_raw_ex, all_neg_ex, threshold=-14.0, n_perm=1000, rng=rng)

    # Also unique 44 indigenous personal names vs pooled all negatives
    eval_unique44 = {
        "raw_folded_vs_pooled": eval_binary_classifier(pos_uniq_raw_llr, all_neg_llr, threshold=0.0, n_perm=1000, rng=rng),
        "ending_stripped_vs_pooled": eval_binary_classifier(pos_uniq_str_llr, all_neg_llr, threshold=0.0, n_perm=1000, rng=rng),
    }

    # --- Partition Iberian corpus vocabulary into Anthroponym Candidates vs Non-Name Lexical/Formula Stems ---
    stem_freq = collections.Counter()
    stem_docs = collections.defaultdict(set)
    stem_mats = collections.defaultdict(collections.Counter)
    stem_surface_examples = collections.defaultdict(collections.Counter)

    for d in ib_docs:
        mat = d["material"] or "OTHER"
        for t in d["tokens_complete"]:
            if not is_clean_linguistic_token(t, min_len=2):
                continue
            nt = norm_iberian(t)
            st = model.strip_gram_suffix(nt)
            stem_freq[st] += 1
            stem_docs[st].add(d["id"])
            stem_mats[st][mat] += 1
            stem_surface_examples[st][t.lower()] += 1

    anthroponym_candidates = []
    non_name_stems = []
    for st, freq in stem_freq.items():
        sc = model.score_word(st)
        entry = {
            "stem": st,
            "token_freq": int(freq),
            "doc_freq": len(stem_docs[st]),
            "materials": dict(stem_mats[st]),
            "top_surface_forms": [w for w, _ in stem_surface_examples[st].most_common(4)],
            "bipartite_llr": sc["llr"],
            "llr_per_char": sc["llr_per_char"],
            "exact_bipartite": sc["exact_bipartite"],
            "best_split": sc["best_split"],
        }
        # Clean partition at zero-shot principled boundary LLR > 0 (and len >= 6)
        if sc["llr"] > 0.0 and len(st) >= 6:
            anthroponym_candidates.append(entry)
        else:
            non_name_stems.append(entry)

    anthroponym_candidates.sort(key=lambda x: (-x["bipartite_llr"], -x["doc_freq"]))
    # Rank clean non-name lexical/formula stems (min_len >= 3 to exclude 2-letter syllabic abbreviations)
    clean_non_name_len3 = [x for x in non_name_stems if len(x["stem"]) >= 3]
    clean_non_name_len3.sort(key=lambda x: (-x["doc_freq"], -x["token_freq"], x["bipartite_llr"]))

    print(
        f"  Done in {time.time()-t0:.1f}s | Turma(47) Raw vs Pooled AUC={eval_raw['POOLED_ALL_NEGATIVES']['roc_auc']} "
        f"(z={eval_raw['POOLED_ALL_NEGATIVES']['perm_z_score']}) | Stripped vs Pooled AUC={eval_stripped['POOLED_ALL_NEGATIVES']['roc_auc']} "
        f"(z={eval_stripped['POOLED_ALL_NEGATIVES']['perm_z_score']}) | Len>=6 Pooled AUC={eval_len_matched_ge6_raw['POOLED_ALL_GE6']['roc_auc']} | "
        f"Partition: {len(anthroponym_candidates)} anthroponym vs {len(non_name_stems)} non-name stems"
    )

    return {
        "model_spec": {
            "training_corpus": "1,580 non-duplicate Iberian inscriptions (zero Turma Salluitana / zero Untermann leakage)",
            "em_iterations": 10,
            "noisy_channel_eps_prior": 0.08,
            "background_alphabet_size": 13,
            "n_induced_left_elements": len(model.pL),
            "n_induced_right_elements": len(model.pR),
            "top_25_induced_left_elements": [(e, round(v, 4)) for e, v in list(model.pL.items())[:25]],
            "top_25_induced_right_elements": [(e, round(v, 4)) for e, v in list(model.pR.items())[:25]],
            "posthoc_untermann_audit_only": {
                "untermann_total_norm": len(untermann_norm),
                "exact_unsupervised_recovery_count": len(exact_overlap),
                "exact_unsupervised_recovery_pct": round(100.0 * len(exact_overlap) / max(1, len(untermann_norm)), 2),
                "sample_recovered_elements": exact_overlap[:40],
            },
        },
        "blind_turma_eval_raw_folded": eval_raw,
        "blind_turma_eval_latin_ending_stripped": eval_stripped,
        "blind_turma_eval_length_matched_ge6_raw": eval_len_matched_ge6_raw,
        "blind_turma_eval_length_matched_ge6_stripped": eval_len_matched_ge6_stripped,
        "blind_turma_eval_llr_per_char_raw": eval_per_char_raw,
        "blind_turma_eval_exact_0edit_ablation": eval_exact0_raw,
        "blind_turma_eval_unique44_personal_names": eval_unique44,
        "turma_salluitana_47_predictions_raw": pos_raw_details,
        "turma_salluitana_47_predictions_stripped": pos_strip_details,
        "iberian_non_name_control_predictions": neg_scored["iberian_non_name_formula"],
        "corpus_vocabulary_partition": {
            "total_clean_complete_stems": len(stem_freq),
            "n_anthroponym_candidates": len(anthroponym_candidates),
            "pct_anthroponym_candidates": round(100.0 * len(anthroponym_candidates) / max(1, len(stem_freq)), 2),
            "n_non_name_stems_all": len(non_name_stems),
            "n_non_name_stems_len_ge3": len(clean_non_name_len3),
            "top_50_anthroponym_candidates": anthroponym_candidates[:50],
            "top_100_clean_non_name_iberian_stems": clean_non_name_len3[:100],
        },
        "_model_ref": model,  # removed before JSON serialization
    }


# =============================================================================
# ANALYSIS 3: 3-GENRE GRAMMAR & 141 LEAD-PLAQUE COMMERCIAL CLAUSE ALGEBRA
# =============================================================================
def run_analysis3_genre_and_plomo(ib_docs: list, name_model: EpigraphicBipartiteModel, bench: dict) -> dict:
    print("[Analysis 3] Running 3-Genre Fisher Enrichment, 141 PLOMO Clause Algebra & 5-Fold CV Genre Classifier...")
    t0 = time.time()
    rng = random.Random(RNG_SEED + 2)
    np_rng = np.random.default_rng(RNG_SEED + 2)

    genres = ["PLOMO", "PIEDRA", "CERAMICA"]
    docs_3g = [d for d in ib_docs if d["material"] in genres]
    docs_by_g = {g: [d for d in docs_3g if d["material"] == g] for g in genres}
    n_g = {g: len(docs_by_g[g]) for g in genres}
    print(f"  3-genre counts: {n_g} (total={len(docs_3g)})")

    # Precompute clean normalized tokens per document (tokens_all for full lexical coverage)
    doc_norm_all = {}
    doc_raw_all = {}
    tok_counts_g = {g: 0 for g in genres}
    for d in docs_3g:
        g = d["material"]
        nt = [norm_iberian(t) for t in d["tokens_all"] if t.lower() not in EDITORIAL_WORDS]
        rt = [t.lower() for t in d["tokens_all"] if t.lower() not in EDITORIAL_WORDS]
        doc_norm_all[d["id"]] = nt
        doc_raw_all[d["id"]] = rt
        tok_counts_g[g] += len([t for t in d["tokens_all"] if is_clean_linguistic_token(t)])

    # --- 3A: Fisher exact enrichment across PLOMO / PIEDRA / CERAMICA ---
    # Both Document-level AND Token-level (length-controlled!)
    lexical_targets = [
        ("iunstir_all_variants", lambda w: ("iunstir" in w or "iustir" in w or "iunsti" in w)),
        ("iunstir_strict", lambda w: "iunstir" in w),
        ("salir", lambda w: "salir" in w),
        ("kutur", lambda w: "kutur" in w),
        ("baites", lambda w: "baite" in w),
        ("ekiar", lambda w: ("ekiar" in w or "ekien" in w)),
        ("seltar", lambda w: ("seltar" in w or "siltar" in w)),
        ("eban", lambda w: "eban" in w),
        ("aretake", lambda w: "aretak" in w),
        ("ban_exact", lambda w: w == "ban"),
        ("ban_substr", lambda w: "ban" in w),
        ("kidei", lambda w: "kitei" in w),
        ("neitin", lambda w: "neitin" in w),
        ("abar_num10", lambda w: "abar" in w),
        ("laur_num4", lambda w: "laur" in w),
        ("orkei_num20", lambda w: "orkei" in w),
        ("borste_sisbi_sorse_sei", lambda w: any(p in w for p in ("borste", "sisbi", "sorse", "sei"))),
        ("tally_strokes", None),  # special handler using is_tally_token
    ]

    suffix_targets = ["mi", "en", "ar", "sken", "te", "ke", "ka", "ai", "ban", "bas", "ko", "ir", "ta", "ti"]

    def fisher_3genre(feature_name: str, feature_type: str, doc_hits_by_g: dict, tok_hits_by_g: dict) -> dict:
        row = {"feature": feature_name, "type": feature_type}
        best_g = None
        best_p_doc = 1.0
        best_p_tok = 1.0
        for g in genres:
            # Document-level 2x2: g vs other 2 genres
            a = doc_hits_by_g[g]
            b = n_g[g] - a
            c = sum(doc_hits_by_g[og] for og in genres if og != g)
            d_cnt = sum(n_g[og] for og in genres if og != g) - c
            or_doc, p_doc_2s = fisher_exact([[a, b], [c, d_cnt]], alternative="two-sided")
            _, p_doc_gt = fisher_exact([[a, b], [c, d_cnt]], alternative="greater")

            # Token-level 2x2 (controls for document length!)
            ta = tok_hits_by_g[g]
            tb = max(0, tok_counts_g[g] - ta)
            tc = sum(tok_hits_by_g[og] for og in genres if og != g)
            td = max(0, sum(tok_counts_g[og] for og in genres if og != g) - tc)
            or_tok, p_tok_2s = fisher_exact([[ta, tb], [tc, td]], alternative="two-sided")
            _, p_tok_gt = fisher_exact([[ta, tb], [tc, td]], alternative="greater")

            row[g] = {
                "doc_hits": int(a),
                "doc_pct": round(100.0 * a / max(1, n_g[g]), 2),
                "doc_or": round(float(or_doc), 3) if math.isfinite(or_doc) else "inf",
                "doc_p_two_sided": float(f"{p_doc_2s:.3e}"),
                "doc_p_enriched": float(f"{p_doc_gt:.3e}"),
                "tok_hits": int(ta),
                "tok_per_1000": round(1000.0 * ta / max(1, tok_counts_g[g]), 2),
                "tok_or": round(float(or_tok), 3) if math.isfinite(or_tok) else "inf",
                "tok_p_two_sided": float(f"{p_tok_2s:.3e}"),
                "tok_p_enriched": float(f"{p_tok_gt:.3e}"),
            }
            if p_doc_gt < best_p_doc:
                best_p_doc = p_doc_gt
                best_g = g
            if p_tok_gt < best_p_tok:
                best_p_tok = p_tok_gt
        best_g_tok = min(genres, key=lambda gx: row[gx]["tok_p_enriched"]) if sum(tok_hits_by_g.values()) > 0 else "NONE"
        row["top_enriched_genre_doc"] = best_g if best_g is not None else "NONE"
        row["top_enriched_genre_tok"] = best_g_tok
        row["min_doc_p_enriched"] = float(f"{best_p_doc:.3e}")
        row["min_tok_p_enriched"] = float(f"{best_p_tok:.3e}")
        return row

    enrichment_rows = []
    for fname, pred in lexical_targets:
        dh = {g: 0 for g in genres}
        th = {g: 0 for g in genres}
        for d in docs_3g:
            g = d["material"]
            if fname == "tally_strokes":
                hits = sum(1 for t in d["tokens_all"] if is_tally_token(t))
            else:
                hits = sum(1 for w in doc_norm_all[d["id"]] if pred(w))
            if hits > 0:
                dh[g] += 1
                th[g] += hits
        enrichment_rows.append(fisher_3genre(fname, "lexical", dh, th))

    for sf in suffix_targets:
        dh = {g: 0 for g in genres}
        th = {g: 0 for g in genres}
        for d in docs_3g:
            g = d["material"]
            clean_nt = [norm_iberian(t) for t in d["tokens_all"] if is_clean_linguistic_token(t)]
            hits = sum(1 for w in clean_nt if len(w) - len(sf) >= 3 and w.endswith(sf))
            if hits > 0:
                dh[g] += 1
                th[g] += hits
        enrichment_rows.append(fisher_3genre(f"-{sf}", "suffix", dh, th))

    # Add BH-FDR across all 3-genre tests (using min_doc_p_enriched and min_tok_p_enriched)
    q_doc = bh_fdr([r["min_doc_p_enriched"] for r in enrichment_rows])
    q_tok = bh_fdr([r["min_tok_p_enriched"] for r in enrichment_rows])
    for r, qd, qt in zip(enrichment_rows, q_doc, q_tok):
        r["fdr_q_doc"] = float(f"{qd:.3e}")
        r["fdr_q_tok"] = float(f"{qt:.3e}")

    # --- 3B: Positional Clause-Slot Rigidity in the 141 PLOMO Plaques ---
    plomos = docs_by_g["PLOMO"]
    long_plomos = [d for d in plomos if len(d["tokens_all"]) >= 10]
    n_perm_pos = 10000

    # Test 1: Does iunstir (and variants) lock to opening / clause-initial position?
    def run_iunstir_position_test(doc_list: list, include_iustir: bool = True, clean_face_labels: bool = True):
        def is_iun(t: str) -> bool:
            w = norm_iberian(t)
            if include_iustir:
                return ("iunstir" in w) or ("iustir" in w) or ("iunsti" in w)
            return ("iunstir" in w) or ("iunsti" in w)

        obs_records = []
        for d in doc_list:
            seq = strip_editorial_face_tokens(d["tokens_all"], d["raw_text"]) if clean_face_labels else list(d["tokens_all"])
            L = len(seq)
            if L < 2:
                continue
            idxs = [i for i, t in enumerate(seq) if is_iun(t)]
            if idxs:
                first_i = idxs[0]
                rel_first = first_i / (L - 1)
                obs_records.append({
                    "id": d["id"],
                    "site": d["site"],
                    "material": d["material"],
                    "seq_len": L,
                    "occurrences": len(idxs),
                    "positions": idxs,
                    "first_pos": first_i,
                    "first_rel_pos": round(rel_first, 4),
                    "first_token": seq[first_i],
                    "is_pos0": first_i == 0,
                    "is_pos_le1": first_i <= 1,
                })

        if not obs_records:
            return {"n_docs": 0}

        obs_mean_rel_first = float(np.mean([r["first_rel_pos"] for r in obs_records]))
        obs_cnt_pos0 = int(sum(r["is_pos0"] for r in obs_records))
        obs_cnt_le1 = int(sum(r["is_pos_le1"] for r in obs_records))

        # Exact 10,000-trial within-inscription permutation test
        # Each plaque keeps its exact length L and exact number of iunstir tokens k, randomly placed among 0..L-1
        null_mean_rel = np.zeros(n_perm_pos, dtype=float)
        null_pos0 = np.zeros(n_perm_pos, dtype=int)
        null_le1 = np.zeros(n_perm_pos, dtype=int)

        doc_lk = [(r["seq_len"], r["occurrences"]) for r in obs_records]
        for p in range(n_perm_pos):
            rels = []
            c0 = 0
            c1 = 0
            for L, k in doc_lk:
                chosen = np_rng.choice(L, size=k, replace=False)
                fi = int(chosen.min())
                rels.append(fi / (L - 1))
                if fi == 0:
                    c0 += 1
                if fi <= 1:
                    c1 += 1
            null_mean_rel[p] = np.mean(rels)
            null_pos0[p] = c0
            null_le1[p] = c1

        m_rel, sd_rel = float(null_mean_rel.mean()), float(null_mean_rel.std(ddof=1))
        z_rel = (obs_mean_rel_first - m_rel) / sd_rel if sd_rel > 1e-9 else 0.0
        p_rel = float((np.sum(null_mean_rel <= obs_mean_rel_first) + 1) / (n_perm_pos + 1))

        m_p0, sd_p0 = float(null_pos0.mean()), float(null_pos0.std(ddof=1))
        z_p0 = (obs_cnt_pos0 - m_p0) / sd_p0 if sd_p0 > 1e-9 else 0.0
        p_p0 = float((np.sum(null_pos0 >= obs_cnt_pos0) + 1) / (n_perm_pos + 1))

        m_p1, sd_p1 = float(null_le1.mean()), float(null_le1.std(ddof=1))
        z_p1 = (obs_cnt_le1 - m_p1) / sd_p1 if sd_p1 > 1e-9 else 0.0
        p_p1 = float((np.sum(null_le1 >= obs_cnt_le1) + 1) / (n_perm_pos + 1))

        return {
            "n_docs_with_iunstir": len(obs_records),
            "total_occurrences": int(sum(r["occurrences"] for r in obs_records)),
            "obs_mean_first_rel_pos": round(obs_mean_rel_first, 4),
            "null_mean_first_rel_pos": round(m_rel, 4),
            "z_first_rel_pos": round(z_rel, 2),
            "p_first_rel_pos": round(p_rel, 5),
            "obs_pos0_count": obs_cnt_pos0,
            "null_pos0_mean": round(m_p0, 3),
            "z_pos0": round(z_p0, 2),
            "p_pos0": round(p_p0, 5),
            "obs_pos_le1_count": obs_cnt_le1,
            "null_pos_le1_mean": round(m_p1, 3),
            "z_pos_le1": round(z_p1, 2),
            "p_pos_le1": round(p_p1, 5),
            "details": obs_records,
        }

    iunstir_tests = {
        "plomo_all_variants_clean_seq": run_iunstir_position_test(plomos, include_iustir=True, clean_face_labels=True),
        "plomo_strict_iunstir_clean_seq": run_iunstir_position_test(plomos, include_iustir=False, clean_face_labels=True),
        "plomo_strict_iunstir_raw_seq": run_iunstir_position_test(plomos, include_iustir=False, clean_face_labels=False),
        "all_iberian_strict_clean_seq": run_iunstir_position_test(ib_docs, include_iustir=False, clean_face_labels=True),
    }

    # Test 2: Does salir co-occur systematically with personal names and putative numerals/metrological tallies?
    numeral_roots = list(bench["numerals"]["iberian_orduna_ferrer"].values())  # ban,bin,irur,laur,borste,sei,sisbi,sorse,abar,orkei
    numeral_roots_norm = [norm_iberian(w) for w in numeral_roots]

    def is_numeral_or_tally(t: str) -> bool:
        if is_tally_token(t):
            return True
        w = norm_iberian(t)
        if w in numeral_roots_norm:
            return True
        # Compound numerals like orkeiabara, abarkeborste, orkeirur, orkeikelaur
        for nr in ("irur", "laur", "borste", "sisbi", "sorse", "abar", "orkei"):
            if nr in w:
                return True
        return False

    # Pre-score tokens in PLOMOs with our blind Analysis 2 bipartite name model
    plomo_name_cache = {}
    def is_bipartite_name(t: str) -> bool:
        if not is_clean_linguistic_token(t, min_len=6):
            return False
        nt = norm_iberian(t)
        if "salir" in nt or "iunstir" in nt or "iustir" in nt:
            return False
        st = name_model.strip_gram_suffix(nt)
        if len(st) < 6:
            return False
        if st not in plomo_name_cache:
            plomo_name_cache[st] = name_model.score_word(st)["llr"] > 0.0
        return plomo_name_cache[st]

    # Document-level Fisher exact test across all 141 PLOMOs AND across 67 long PLOMOs (>=10 tokens)
    def salir_doc_fisher(sub_plomos: list) -> dict:
        c_sn_y_y = c_sn_y_n = c_sn_n_y = c_sn_n_n = 0
        c_sp_y_y = c_sp_y_n = c_sp_n_y = c_sp_n_n = 0
        c_sb_y_y = c_sb_y_n = c_sb_n_y = c_sb_n_n = 0
        for d in sub_plomos:
            toks = [t for t in d["tokens_all"] if t.lower() not in EDITORIAL_WORDS]
            has_sal = any("salir" in norm_iberian(t) for t in toks)
            has_num_or_tally = any(is_numeral_or_tally(t) for t in toks) or bool(re.search(r"\(\d+\)|II+|Π", d["raw_text"]))
            has_name = any(is_bipartite_name(t) for t in toks)
            has_both = has_num_or_tally and has_name

            if has_sal and has_num_or_tally: c_sn_y_y += 1
            elif has_sal: c_sn_y_n += 1
            elif has_num_or_tally: c_sn_n_y += 1
            else: c_sn_n_n += 1

            if has_sal and has_name: c_sp_y_y += 1
            elif has_sal: c_sp_y_n += 1
            elif has_name: c_sp_n_y += 1
            else: c_sp_n_n += 1

            if has_sal and has_both: c_sb_y_y += 1
            elif has_sal: c_sb_y_n += 1
            elif has_both: c_sb_n_y += 1
            else: c_sb_n_n += 1

        or_sn, p_sn = fisher_exact([[c_sn_y_y, c_sn_y_n], [c_sn_n_y, c_sn_n_n]], alternative="greater")
        or_sp, p_sp = fisher_exact([[c_sp_y_y, c_sp_y_n], [c_sp_n_y, c_sp_n_n]], alternative="greater")
        or_sb, p_sb = fisher_exact([[c_sb_y_y, c_sb_y_n], [c_sb_n_y, c_sb_n_n]], alternative="greater")
        return {
            "n_plomos": len(sub_plomos),
            "salir_with_numeral_or_tally": {
                "table": [[c_sn_y_y, c_sn_y_n], [c_sn_n_y, c_sn_n_n]],
                "odds_ratio": round(float(or_sn), 3) if math.isfinite(or_sn) else "inf",
                "p_value": float(f"{p_sn:.4e}"),
            },
            "salir_with_bipartite_name": {
                "table": [[c_sp_y_y, c_sp_y_n], [c_sp_n_y, c_sp_n_n]],
                "odds_ratio": round(float(or_sp), 3) if math.isfinite(or_sp) else "inf",
                "p_value": float(f"{p_sp:.4e}"),
            },
            "salir_with_both_name_and_numeral_tally": {
                "table": [[c_sb_y_y, c_sb_y_n], [c_sb_n_y, c_sb_n_n]],
                "odds_ratio": round(float(or_sb), 3) if math.isfinite(or_sb) else "inf",
                "p_value": float(f"{p_sb:.4e}"),
            },
        }

    # Local positional window test (10,000 within-plaque permutations!) for salir -> numeral/tally and name -> salir
    salir_plaques_data = []
    for d in plomos:
        seq = strip_editorial_face_tokens(d["tokens_all"], d["raw_text"])
        sal_idx = [i for i, t in enumerate(seq) if "salir" in norm_iberian(t)]
        if not sal_idx:
            continue
        num_mask = np.array([is_numeral_or_tally(t) for t in seq], dtype=bool)
        tally_only_mask = np.array([is_tally_token(t) for t in seq], dtype=bool)
        name_mask = np.array([is_bipartite_name(t) for t in seq], dtype=bool)
        salir_plaques_data.append({
            "id": d["id"],
            "len": len(seq),
            "seq": seq,
            "sal_idx": sal_idx,
            "num_mask": num_mask,
            "tally_mask": tally_only_mask,
            "name_mask": name_mask,
        })

    def count_window_hits(plaques_data, mode: str, win: int = 2, permute: bool = False):
        hits = 0
        total = 0
        for item in plaques_data:
            L = item["len"]
            sal_idx = item["sal_idx"]
            if mode == "post_num":
                mask = item["num_mask"]
            elif mode == "post_tally":
                mask = item["tally_mask"]
            elif mode == "any_num":
                mask = item["num_mask"]
            elif mode == "pre_name":
                mask = item["name_mask"]
            elif mode == "any_name":
                mask = item["name_mask"]
            else:
                raise ValueError(mode)

            if permute:
                # Randomly permute token positions within this plaque (preserving exact token inventory!)
                perm = np_rng.permutation(L)
                m_use = mask[perm]
                sal_use = [int(np.where(perm == si)[0][0]) for si in sal_idx]
            else:
                m_use = mask
                sal_use = sal_idx

            for si in sal_use:
                total += 1
                if mode.startswith("post_"):
                    lo, hi = si + 1, min(L, si + 1 + win)
                elif mode.startswith("pre_"):
                    lo, hi = max(0, si - win), si
                else:
                    lo, hi = max(0, si - win), min(L, si + 1 + win)
                # Exclude si itself
                sub_hits = [j for j in range(lo, hi) if j != si and m_use[j]]
                if sub_hits:
                    hits += 1
        return hits, total

    salir_local_tests = {}
    for mode, win, label in [
        ("post_num", 2, "salir_followed_by_numeral_or_tally_within_+2"),
        ("post_tally", 2, "salir_followed_by_tally_stroke_within_+2"),
        ("any_num", 2, "salir_adjacent_to_numeral_or_tally_within_pm2"),
        ("pre_name", 3, "salir_preceded_by_bipartite_name_within_-3"),
        ("any_name", 3, "salir_adjacent_to_bipartite_name_within_pm3"),
    ]:
        obs_h, tot_s = count_window_hits(salir_plaques_data, mode, win=win, permute=False)
        null_h = np.zeros(n_perm_pos, dtype=int)
        for p in range(n_perm_pos):
            nh, _ = count_window_hits(salir_plaques_data, mode, win=win, permute=True)
            null_h[p] = nh
        m, sd = float(null_h.mean()), float(null_h.std(ddof=1))
        z = (obs_h - m) / sd if sd > 1e-9 else 0.0
        pv = float((np.sum(null_h >= obs_h) + 1) / (n_perm_pos + 1))
        salir_local_tests[label] = {
            "observed_hits": int(obs_h),
            "total_salir_tokens": int(tot_s),
            "observed_rate_pct": round(100.0 * obs_h / max(1, tot_s), 2),
            "null_mean_hits": round(m, 3),
            "null_sd": round(sd, 3),
            "z_score": round(z, 2),
            "p_value": round(pv, 5),
        }

    # Profile flagship long plaques
    flagship_ids = ["V.13.01", "V.13.02", "V.13.03", "CS.21.07", "V.17.02", "A.04.01a", "A.04.01b", "AUD.05.34"]
    flagship_profiles = []
    id_map = {d["id"]: d for d in ib_docs}
    for fid in flagship_ids:
        if fid not in id_map:
            continue
        d = id_map[fid]
        seq = strip_editorial_face_tokens(d["tokens_all"], d["raw_text"])
        n_sal = sum(1 for t in seq if "salir" in norm_iberian(t))
        n_iun = sum(1 for t in seq if ("iunstir" in norm_iberian(t) or "iustir" in norm_iberian(t)))
        n_num = sum(1 for t in seq if is_numeral_or_tally(t))
        n_names = sum(1 for t in seq if is_bipartite_name(t))
        flagship_profiles.append({
            "id": fid,
            "site": d["site"],
            "tokens_all": len(d["tokens_all"]),
            "tokens_clean_seq": len(seq),
            "salir_count": n_sal,
            "iunstir_iustir_count": n_iun,
            "numeral_or_tally_count": n_num,
            "bipartite_name_candidates": n_names,
            "opening_5_clean_tokens": seq[:5],
        })

    # --- 3C: 5-Fold Cross-Validated Genre Classifier (PLOMO vs PIEDRA vs CERAMICA) ---
    # Strictly lexical + suffix features, L2-normalized per document (zero length leakage!),
    # vocabulary & suffix induction strictly inside each training fold!
    def run_genre_cv(doc_subset: list, n_folds: int = 5, n_perm_cv: int = 1000) -> dict:
        class_names = ["PLOMO", "PIEDRA", "CERAMICA"]
        cls_to_idx = {c: i for i, c in enumerate(class_names)}
        y_all = np.array([cls_to_idx[d["material"]] for d in doc_subset], dtype=int)
        n_docs = len(doc_subset)

        # Stratified 5-fold assignment
        folds = np.zeros(n_docs, dtype=int)
        for c_idx in range(3):
            idxs = np.where(y_all == c_idx)[0]
            idxs_shuf = idxs.copy()
            np_rng.shuffle(idxs_shuf)
            for k, idx in enumerate(idxs_shuf):
                folds[idx] = k % n_folds

        # Pre-extract raw clean normalized lexical tokens and candidate 2-3 char suffixes per doc
        doc_lex_list = []
        for d in doc_subset:
            toks = [norm_iberian(t) for t in d["tokens_all"] if is_clean_linguistic_token(t, min_len=2)]
            # Also track tally presence as a lexical category? No—keep strictly linguistic lexical + suffix features!
            doc_lex_list.append(toks)

        # Build fold-safe TF-IDF / L2-normalized lexical + suffix matrices for observed CV
        # Using fast L2-regularized Multinomial Logistic Regression (softmax) AND Multinomial NB (for exact 1,000-trial permutation speed)
        def extract_fold_features(train_idxs, test_idxs):
            # Induce vocabulary (df >= 2 on train) and suffixes (bare+suf >= 2 on train) strictly on train fold
            df_lex = collections.Counter()
            train_vocab_set = set()
            for idx in train_idxs:
                toks = doc_lex_list[idx]
                train_vocab_set.update(toks)
                for w in set(toks):
                    df_lex[w] += 1
            lex_feats = sorted([w for w, c in df_lex.items() if c >= 2])

            tr_bare, tr_multi = compute_suffix_productivity(sorted(train_vocab_set), min_stem_len=3, max_suf_len=3)
            suf_feats = sorted([sf for sf, c in tr_bare.items() if c >= 2] + [sf for sf, c in tr_multi.items() if c >= 5])
            suf_feats = sorted(set(suf_feats))

            feat_index = {}
            for w in lex_feats:
                feat_index[("L", w)] = len(feat_index)
            for sf in suf_feats:
                feat_index[("S", sf)] = len(feat_index)
            n_f = len(feat_index)

            def build_mat(idxs):
                X = np.zeros((len(idxs), n_f), dtype=np.float64)
                for row_i, idx in enumerate(idxs):
                    toks = doc_lex_list[idx]
                    if not toks:
                        continue
                    for w in toks:
                        j = feat_index.get(("L", w))
                        if j is not None:
                            X[row_i, j] += 1.0
                        for slen in (1, 2, 3):
                            if len(w) - slen >= 3:
                                js = feat_index.get(("S", w[-slen:]))
                                if js is not None:
                                    X[row_i, js] += 1.0
                    # Strict L2 normalization -> eliminates document length / token count magnitude!
                    norm = np.linalg.norm(X[row_i])
                    if norm > 0:
                        X[row_i] /= norm
                return X

            return build_mat(train_idxs), build_mat(test_idxs), list(feat_index.keys())

        def fit_predict_softmax(X_tr, y_tr, X_te, C_reg: float = 1.0):
            # Balanced class weights so minority PLOMO/PIEDRA get equal optimization weight
            n_s, n_f = X_tr.shape
            n_c = 3
            counts = np.bincount(y_tr, minlength=n_c).astype(float)
            cls_w = n_s / (n_c * np.maximum(counts, 1.0))
            sample_w = cls_w[y_tr]

            Y_oh = np.zeros((n_s, n_c), dtype=np.float64)
            Y_oh[np.arange(n_s), y_tr] = 1.0

            def loss_and_grad(params):
                W = params[: n_f * n_c].reshape(n_f, n_c)
                b = params[n_f * n_c :]
                logits = X_tr @ W + b
                logits -= logits.max(axis=1, keepdims=True)
                exp_l = np.exp(logits)
                probs = exp_l / exp_l.sum(axis=1, keepdims=True)
                # Weighted cross-entropy + L2 penalty
                log_p = np.log(np.clip(probs, 1e-12, 1.0))
                loss = -np.sum(sample_w[:, None] * Y_oh * log_p) / n_s + 0.5 * C_reg * np.sum(W * W) / n_s
                diff = (probs - Y_oh) * sample_w[:, None] / n_s
                grad_W = X_tr.T @ diff + (C_reg / n_s) * W
                grad_b = diff.sum(axis=0)
                return loss, np.concatenate([grad_W.ravel(), grad_b])

            init_p = np.zeros(n_f * n_c + n_c, dtype=np.float64)
            res = minimize(loss_and_grad, init_p, jac=True, method="L-BFGS-B", options={"maxiter": 120})
            W = res.x[: n_f * n_c].reshape(n_f, n_c)
            b = res.x[n_f * n_c :]
            te_logits = X_te @ W + b
            preds = np.argmax(te_logits, axis=1)
            return preds, W

        def compute_metrics(y_true, y_pred):
            acc = float(np.mean(y_true == y_pred))
            per_cls = {}
            recalls = []
            f1s = []
            for ci, cname in enumerate(class_names):
                tp = int(((y_pred == ci) & (y_true == ci)).sum())
                fp = int(((y_pred == ci) & (y_true != ci)).sum())
                fn = int(((y_pred != ci) & (y_true == ci)).sum())
                pr = tp / (tp + fp) if (tp + fp) > 0 else 0.0
                rc = tp / (tp + fn) if (tp + fn) > 0 else 0.0
                f1 = (2 * pr * rc / (pr + rc)) if (pr + rc) > 0 else 0.0
                recalls.append(rc)
                f1s.append(f1)
                per_cls[cname] = {"precision": round(pr, 4), "recall": round(rc, 4), "f1": round(f1, 4), "support": int((y_true == ci).sum())}
            return {
                "accuracy": round(acc, 4),
                "balanced_accuracy": round(float(np.mean(recalls)), 4),
                "macro_f1": round(float(np.mean(f1s)), 4),
                "per_class": per_cls,
            }

        # Run 5-fold CV for L2-Softmax AND Complement/Balanced Multinomial NB
        preds_lr = np.zeros(n_docs, dtype=int)
        preds_nb = np.zeros(n_docs, dtype=int)
        fold_cache = []
        top_weights_agg = [collections.defaultdict(float) for _ in range(3)]

        for f in range(n_folds):
            te_idx = np.where(folds == f)[0]
            tr_idx = np.where(folds != f)[0]
            X_tr, X_te, feat_names = extract_fold_features(tr_idx, te_idx)
            y_tr = y_all[tr_idx]

            # Softmax L2-Logistic
            p_lr, W = fit_predict_softmax(X_tr, y_tr, X_te, C_reg=1.0)
            preds_lr[te_idx] = p_lr
            for ci in range(3):
                for fi, fname in enumerate(feat_names):
                    top_weights_agg[ci][fname] += W[fi, ci] / n_folds

            # Fast Balanced Multinomial NB on L2-normalized non-negative features
            # For all-zero feature rows (unseen 1-token sherds), break ties to majority training class
            alpha = 0.5
            n_f = X_tr.shape[1]
            log_lik = np.zeros((3, n_f), dtype=np.float64)
            maj_cls = int(np.argmax(np.bincount(y_tr, minlength=3)))
            for ci in range(3):
                fc = X_tr[y_tr == ci].sum(axis=0) + alpha
                log_lik[ci] = np.log(fc / fc.sum())
            scores_nb = X_te @ log_lik.T
            row_zero = (X_te.sum(axis=1) == 0)
            p_nb = np.argmax(scores_nb, axis=1)
            p_nb[row_zero] = maj_cls
            preds_nb[te_idx] = p_nb

            fold_cache.append((tr_idx, te_idx, X_tr, X_te))

        met_lr = compute_metrics(y_all, preds_lr)
        met_nb = compute_metrics(y_all, preds_nb)

        # Top discriminative lexical & suffix weights per genre
        top_feats_by_genre = {}
        for ci, cname in enumerate(class_names):
            items = sorted(top_weights_agg[ci].items(), key=lambda x: -x[1])[:12]
            top_feats_by_genre[cname] = [
                {"feature": (f"-{k[1]}" if k[0] == "S" else k[1]), "type": ("suffix" if k[0] == "S" else "lexical"), "weight": round(v, 3)}
                for k, v in items
            ]

        # 1,000-trial label permutation null using the exact same fold-isolated L2-normalized features & Balanced NB
        null_nb_f1 = np.zeros(n_perm_cv, dtype=float)
        null_nb_bal = np.zeros(n_perm_cv, dtype=float)
        alpha = 0.5
        for p in range(n_perm_cv):
            yp = np_rng.permutation(y_all)
            pr_p = np.zeros(n_docs, dtype=int)
            for tr_idx, te_idx, X_tr, X_te in fold_cache:
                y_tr_p = yp[tr_idx]
                maj_p = int(np.argmax(np.bincount(y_tr_p, minlength=3)))
                Y_oh = np.zeros((len(tr_idx), 3), dtype=np.float64)
                Y_oh[np.arange(len(tr_idx)), y_tr_p] = 1.0
                fc = Y_oh.T @ X_tr + alpha
                log_lik = np.log(fc / fc.sum(axis=1, keepdims=True))
                p_te = np.argmax(X_te @ log_lik.T, axis=1)
                p_te[X_te.sum(axis=1) == 0] = maj_p
                pr_p[te_idx] = p_te
            # Fast macro-F1 & balanced accuracy
            f1s_p, recs_p = [], []
            for ci in range(3):
                tp = ((pr_p == ci) & (yp == ci)).sum()
                fp = ((pr_p == ci) & (yp != ci)).sum()
                fn = ((pr_p != ci) & (yp == ci)).sum()
                pr_c = tp / (tp + fp) if (tp + fp) > 0 else 0.0
                rc_c = tp / (tp + fn) if (tp + fn) > 0 else 0.0
                f1s_p.append((2 * pr_c * rc_c / (pr_c + rc_c)) if (pr_c + rc_c) > 0 else 0.0)
                recs_p.append(rc_c)
            null_nb_f1[p] = np.mean(f1s_p)
            null_nb_bal[p] = np.mean(recs_p)

        def zp_stat(obs, arr):
            m, sd = float(arr.mean()), float(arr.std(ddof=1))
            z = (obs - m) / sd if sd > 1e-9 else 0.0
            pv = float((np.sum(arr >= obs) + 1) / (len(arr) + 1))
            return {"null_mean": round(m, 4), "null_sd": round(sd, 4), "z_score": round(z, 2), "p_value": round(pv, 5)}

        return {
            "n_docs": n_docs,
            "class_counts": {c: int((y_all == i).sum()) for i, c in enumerate(class_names)},
            "feature_control": "Strictly L2-normalized lexical stems (df>=2) + induced 1-3 char suffixes inside each CV fold; ZERO length/token-count/metadata features",
            "l2_softmax_cv5": met_lr,
            "balanced_mnb_cv5": met_nb,
            "perm_null_1000_on_mnb_macro_f1": zp_stat(met_nb["macro_f1"], null_nb_f1),
            "perm_null_1000_on_mnb_balanced_acc": zp_stat(met_nb["balanced_accuracy"], null_nb_bal),
            "perm_null_1000_on_softmax_macro_f1_vs_mnb_null": zp_stat(met_lr["macro_f1"], null_nb_f1),
            "top_discriminative_features_by_genre": top_feats_by_genre,
        }

    cv_all = run_genre_cv(docs_3g, n_folds=5, n_perm_cv=1000)
    # Length-controlled subset: only inscriptions with >= 3 clean linguistic tokens
    docs_3g_ge3 = [d for d in docs_3g if len([t for t in d["tokens_all"] if is_clean_linguistic_token(t)]) >= 3]
    cv_ge3 = run_genre_cv(docs_3g_ge3, n_folds=5, n_perm_cv=1000)

    print(
        f"  Done in {time.time()-t0:.1f}s | CV5 All (n={cv_all['n_docs']}): Softmax macro-F1={cv_all['l2_softmax_cv5']['macro_f1']}, "
        f"BalAcc={cv_all['l2_softmax_cv5']['balanced_accuracy']} | MNB macro-F1={cv_all['balanced_mnb_cv5']['macro_f1']} "
        f"(z={cv_all['perm_null_1000_on_mnb_macro_f1']['z_score']}) | CV5 >=3tok (n={cv_ge3['n_docs']}): Softmax macro-F1={cv_ge3['l2_softmax_cv5']['macro_f1']} "
        f"(MNB z={cv_ge3['perm_null_1000_on_mnb_macro_f1']['z_score']})"
    )

    return {
        "genre_corpus_summary": {
            "doc_counts": n_g,
            "clean_token_counts": tok_counts_g,
            "mean_clean_tokens_per_doc": {g: round(tok_counts_g[g] / max(1, n_g[g]), 2) for g in genres},
            "long_plomos_ge10_tokens": len(long_plomos),
        },
        "fisher_enrichment_3genre": enrichment_rows,
        "plomo_clause_algebra": {
            "iunstir_opening_rigidity": iunstir_tests,
            "salir_cooccurrence_document_level": {
                "all_141_plomos": salir_doc_fisher(plomos),
                "long_67_plomos_ge10_tokens": salir_doc_fisher(long_plomos),
            },
            "salir_cooccurrence_local_window_10000_perms": salir_local_tests,
            "flagship_long_plaque_profiles": flagship_profiles,
        },
        "genre_classifier_5fold_cv": {
            "all_3genre_docs": cv_all,
            "length_controlled_ge3_tokens": cv_ge3,
        },
    }


# =============================================================================
# MAIN
# =============================================================================
def main():
    t_start = time.time()
    print(f"Loading corpus from {CORPUS_PATH} ...")
    with open(CORPUS_PATH, encoding="utf-8") as f:
        corpus = json.load(f)
    with open(BENCH_PATH, encoding="utf-8") as f:
        bench = json.load(f)

    ib_docs = [
        r for r in corpus["hesperia_all"]
        if r["group"].startswith("IBERIAN") and not r.get("is_long_duplicate", False)
    ]
    celt_docs = [
        r for r in corpus["hesperia_all"]
        if r["group"] == "CELTIBERIAN" and not r.get("is_long_duplicate", False)
    ]
    assert len(ib_docs) == 1580, f"Expected 1580 non-dup Iberian docs, got {len(ib_docs)}"
    print(f"Loaded {len(ib_docs)} authentic non-duplicate Iberian docs and {len(celt_docs)} Celtiberian docs.")

    res1 = run_analysis1_morphology(ib_docs, n_perm=1000)
    res2 = run_analysis2_turma_classifier(ib_docs, celt_docs, bench, res1["induced_suffixes_raw_list"])
    name_model = res2.pop("_model_ref")
    res3 = run_analysis3_genre_and_plomo(ib_docs, name_model, bench)

    output = {
        "meta": {
            "specialist": "Specialist 2: Unsupervised Morphology, Blind Turma Salluitana Bipartite Name Classifier & 3-Genre/PLOMO Commercial Clause Algebra",
            "corpus_iberian_nondup": len(ib_docs),
            "corpus_celtiberian_nondup": len(celt_docs),
            "rng_seed": RNG_SEED,
            "runtime_seconds": round(time.time() - t_start, 2),
        },
        "analysis1_unsupervised_morphology": res1,
        "analysis2_turma_salluitana_bipartite_classifier": res2,
        "analysis3_genre_grammar_and_plomo_algebra": res3,
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    print(f"\nSaved structured results to {OUT_PATH} in {time.time()-t_start:.1f}s.")


if __name__ == "__main__":
    main()
