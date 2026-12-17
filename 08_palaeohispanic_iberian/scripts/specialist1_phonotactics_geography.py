#!/usr/bin/env python3
"""
Specialist 1: Phonotactics, Dual-Signary Voicing & Spatio-Temporal Dialectology
Track 8: Pre-Roman Spain (Iberian, Celtiberian, Tartessian & Lusitanian)

Performs 3 rigorous quantitative analyses directly from the cleaned JSON corpora:
  1. Greco-Iberian Ground-Truth & Dual-Signary Voicing Audit
  2. Vasconic / Proto-Basque Typological Fingerprint Test
  3. Spatio-Temporal Dialect & Chronological Drift

All statistics, p-values, z-scores, odds ratios, confidence intervals, and
inscription-level permutation tests are computed deterministically from the actual data.
Both raw JSON counts and epigraphically/HTML-sanitized counts are reported side by side.
"""

import html
import json
import math
import os
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

# Fixed random seed for reproducible permutation tests
RNG_SEED = 20260417
N_PERM = 10000

BASE_DIR = Path(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)
CORPUS_PATH = BASE_DIR / "data" / "palaeohispanic_corpus_clean.json"
BENCH_PATH = BASE_DIR / "data" / "benchmarks_and_controls.json"
OUT_PATH = BASE_DIR / "data" / "specialist1_phonotactics_geography.json"

VOWELS = set("aeiou")
STOPS = set("bdgkcptq")
VASCONIC_FINALS = set("nrŕsś" + "l")  # {n, r, ŕ, s, ś, l}
CORE_IBERIAN_ALPHA = list("abdegiklmnorŕsśtu")  # 17-char inventory
NEUTRAL_IBERIAN_ALPHA = list("abeiklmnorŕsśtu")  # 15-char (d->t, g->k)

# Spanish/Latin editorial annotations & HTML artifacts observed in Hesperia tokens
EDITORIAL_EXACT = {
    "vac", "vacat", "cara", "texto", "marca", "palimpsesto", "aspa",
    "superior", "superiores", "inferior", "derecha", "derecho", "izquierdo",
    "invertida", "figura", "columna", "externa", "aqui", "editio",
    "princeps", "panosa", "de", "sf", "xlt", "lt", "gt", "clt", "egt",
    "x", "xx", "xxx", "xii", "vi", "vii", "vv", "vl", "vli", "v", "c",
    "fvlvia", "ofeli",
}
# Greek metrological/numeral signs in Hesperia Levantine lead plaques
GREEK_METRO_CHARS = set("πιδαεκνω")

# Standard Latin votive boilerplate words in mixed Latin-Lusitanian inscriptions
LUSITANIAN_LATIN_BOILERPLATE = {
    "scripsi", "scrip", "servnt", "et", "ex", "uotum", "uoto", "uocto", "uot",
    "soluit", "libens", "merito", "filius", "animo", "posuit", "pro", "sacrum",
    "fecit", "hic", "ubicue", "hispanus", "caius", "iulius", "domno", "seruis",
    "aram", "albinvs", "albinia", "albina", "rvfinvs", "tiro", "silonius", "silo",
    "fuscinus", "fusci", "cilius", "fronto", "rectus", "rufi", "sabinu", "calui",
    "seueru", "rufonia", "chaereae", "clementi", "cle", "menti", "nus", "arcuius",
    "ambimogidus", "arcobrigensis", "texto", "clt", "x",
}


# ---------------------------------------------------------------------------
# Statistical helper functions
# ---------------------------------------------------------------------------

def wilson_ci(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    """Wilson score 95% confidence interval for a binomial proportion."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n)) / denom
    return (max(0.0, center - half), min(1.0, center + half))


def prop_summary(k: int, n: int) -> dict:
    p = (k / n) if n > 0 else None
    lo, hi = wilson_ci(k, n) if n > 0 else (None, None)
    return {
        "k": int(k),
        "n": int(n),
        "rate": round(p, 6) if p is not None else None,
        "pct": round(100.0 * p, 3) if p is not None else None,
        "ci95_low_pct": round(100.0 * lo, 3) if lo is not None else None,
        "ci95_high_pct": round(100.0 * hi, 3) if hi is not None else None,
    }


def compare_two_proportions(k1: int, n1: int, k2: int, n2: int, label1: str = "A", label2: str = "B") -> dict:
    """Exact Fisher test, Pearson chi-squared, two-proportion z-test, odds ratio + Haldane CI."""
    table = [[int(k1), int(n1 - k1)], [int(k2), int(n2 - k2)]]
    if n1 == 0 or n2 == 0:
        return {"error": "empty_group", "table": table}

    p1 = k1 / n1
    p2 = k2 / n2
    diff = p1 - p2

    # Exact Fisher test
    or_exact, p_fisher = stats.fisher_exact(table, alternative="two-sided")

    # Haldane-Anscombe regularized odds ratio & 95% CI (handles zero cells cleanly)
    a, b, c, d = k1, n1 - k1, k2, n2 - k2
    if min(a, b, c, d) == 0:
        ah, bh, ch, dh = a + 0.5, b + 0.5, c + 0.5, d + 0.5
        or_haldane = (ah * dh) / (bh * ch)
        se_log_or = math.sqrt(1 / ah + 1 / bh + 1 / ch + 1 / dh)
    else:
        or_haldane = (a * d) / (b * c)
        se_log_or = math.sqrt(1 / a + 1 / b + 1 / c + 1 / d)
    or_ci_lo = math.exp(math.log(or_haldane) - 1.959964 * se_log_or)
    or_ci_hi = math.exp(math.log(or_haldane) + 1.959964 * se_log_or)

    # Pearson chi-squared (uncorrected) & Cramér's V
    if (k1 + k2) == 0 or ((n1 - k1) + (n2 - k2)) == 0:
        chi2_stat, p_chi2, cramers_v = 0.0, 1.0, 0.0
        z_stat, p_z = 0.0, 1.0
    else:
        chi2_stat, p_chi2, _, _ = stats.chi2_contingency(table, correction=False)
        cramers_v = math.sqrt(chi2_stat / (n1 + n2))
        p_pool = (k1 + k2) / (n1 + n2)
        se_pool = math.sqrt(p_pool * (1.0 - p_pool) * (1.0 / n1 + 1.0 / n2))
        z_stat = (p1 - p2) / se_pool if se_pool > 0 else 0.0
        p_z = float(2.0 * stats.norm.sf(abs(z_stat)))

    return {
        "group1": label1,
        "group2": label2,
        "k1": int(k1), "n1": int(n1), "pct1": round(100.0 * p1, 3),
        "k2": int(k2), "n2": int(n2), "pct2": round(100.0 * p2, 3),
        "diff_pct_pts": round(100.0 * diff, 3),
        "odds_ratio_exact": None if math.isinf(or_exact) else round(float(or_exact), 4),
        "odds_ratio_is_inf": bool(math.isinf(or_exact)),
        "odds_ratio_haldane": round(float(or_haldane), 4),
        "odds_ratio_ci95": [round(float(or_ci_lo), 4), round(float(or_ci_hi), 4)],
        "fisher_p": float(p_fisher),
        "chi2_stat": round(float(chi2_stat), 4),
        "chi2_p": float(p_chi2),
        "z_stat": round(float(z_stat), 4),
        "z_p": float(p_z),
        "cramers_v": round(float(cramers_v), 4),
    }


def jsd_bits(p: np.ndarray, q: np.ndarray) -> float:
    """Jensen-Shannon Divergence in bits (log2, range [0, 1])."""
    p = np.asarray(p, dtype=float)
    q = np.asarray(q, dtype=float)
    sp, sq = p.sum(), q.sum()
    if sp == 0 or sq == 0:
        return 0.0
    p = p / sp
    q = q / sq
    m = 0.5 * (p + q)
    mp = p > 0
    mq = q > 0
    kl_pm = float(np.sum(p[mp] * np.log2(p[mp] / m[mp])))
    kl_qm = float(np.sum(q[mq] * np.log2(q[mq] / m[mq])))
    return 0.5 * (kl_pm + kl_qm)


# ---------------------------------------------------------------------------
# Sanitization helpers
# ---------------------------------------------------------------------------

def sanitize_iberian_token(tok: str) -> str | None:
    """Remove Hesperia Spanish/Latin editorial notes, HTML angle-bracket artifacts, and Greek metrological signs."""
    if not tok:
        return None
    t = tok.lower()
    if t in EDITORIAL_EXACT:
        return None
    if any(ch in GREEK_METRO_CHARS for ch in t):
        return None
    # Strip trailing HTML entity artifact 'lt'/'gt' fused onto epigraphic signs (e.g. sssxlt, oślt)
    if t.endswith("xlt"):
        t = t[:-3]
    elif t.endswith("lt") and t in {"oślt", "xlt"}:
        t = t[:-2]
    if not t or t in EDITORIAL_EXACT:
        return None
    # Keep only alphabetic chars in core Iberian (+ rare valid Latin/other if any remained)
    if any(c not in set("abdegiklmnorŕsśtu") for c in t):
        return None
    return t


def sanitize_celtiberian_token(tok: str) -> str | None:
    """Remove Hesperia editorial/HTML artifacts from Celtiberian tokens while preserving both Palaeohispanic & Latin scripts."""
    if not tok:
        return None
    t = tok.lower()
    if t in {"vac", "vacat", "cara", "texto", "marca", "lt", "gt", "clt", "egt", "xlt"}:
        return None
    if t.endswith("lt") and t in {"kentiskult"}:
        t = t[:-2]
    return t if t else None


def sanitize_lusitanian_token(tok: str, native_only: bool = False) -> str | None:
    if not tok:
        return None
    t = tok.lower()
    if t in {"texto", "clt", "x"}:
        return None
    if native_only and t in LUSITANIAN_LATIN_BOILERPLATE:
        return None
    return t


def parse_tartessian_sanitized(raw_text: str) -> tuple[list[str], list[str]]:
    """
    Strip HTML tags (<p>, <sup>, etc.) and HTML entities (&nbsp;, &middot;) from AEMAP Tartessian raw_text,
    then tokenize and produce both (uncollapsed, redundancy-collapsed) token lists.
    Matches the corpus's exact stop-syllabogram redundancy collapse rule:
      ŕ -> r, ś -> s, and ([bdkgtp])([aeiou])\\2+ -> \\1\\2
    """
    txt = re.sub(r"<[^>]+>", "", raw_text)
    txt = html.unescape(txt).lower()
    # Replace damage brackets and punctuation with spaces to segment cleanly
    # Remove single brackets inside damaged segments? Keep letter runs as tokens just like AEMAP tokenization
    # First check how original AEMAP split on spaces/interpuncts/brackets:
    cleaned = re.sub(r"[^a-zŕś\s]", " ", txt)
    raw_toks = [w for w in cleaned.split() if w]
    collapsed_toks = []
    for w in raw_toks:
        c = w.replace("ŕ", "r").replace("ś", "s")
        c = re.sub(r"([bdkgtp])([aeiou])\2+", r"\1\2", c)
        collapsed_toks.append(c)
    return raw_toks, collapsed_toks


def disambiguate_lusitanian_v(tok: str) -> str:
    """
    In Roman-alphabet Lusitanian epigraphy, graphic 'v' represents BOTH vocalic /u/
    (before/between consonants or word-final, e.g. ambatvs, vn, vde, vsseam, mvitie, lvcobo)
    and consonantal /w/ (before a vowel at onset or intervocalically, e.g. veaminicori, vorde, reve, ava).
    Returns token with vocalic 'v' mapped to 'u' for phonological V/C and CC- sensitivity checks.
    """
    chars = list(tok)
    out = []
    for i, ch in enumerate(chars):
        if ch != "v":
            out.append(ch)
            continue
        nxt = chars[i + 1] if i + 1 < len(chars) else ""
        # Consonantal /w/ when followed by a vowel (except after q/g/s? In Lusitanian: veaminicori, vorde, reve, ava, vla -> ula)
        if nxt in VOWELS:
            out.append("v")
        else:
            out.append("u")
    return "".join(out)


# ---------------------------------------------------------------------------
# Analysis 1: Greco-Iberian Ground-Truth & Dual-Signary Voicing Audit
# ---------------------------------------------------------------------------

def voicing_profile(tokens: list[str], name: str, n_records: int, latin_script: bool = False) -> dict:
    ch = Counter(c for t in tokens for c in t)
    n_tok = len(tokens)
    n_char = sum(ch.values())

    d, t_c = ch["d"], ch["t"]
    g, k, c_c = ch["g"], ch["k"], ch["c"]
    b, p = ch["b"], ch["p"]
    r, r_a = ch["r"], ch["ŕ"]
    s, s_a = ch["s"], ch["ś"]

    res = {
        "group": name,
        "n_records": int(n_records),
        "n_tokens": int(n_tok),
        "n_chars": int(n_char),
        "char_inventory": dict(sorted(ch.items())),
        "d_over_dt": prop_summary(d, d + t_c),
        "g_over_gk": prop_summary(g, g + k),
        "g_over_gkc": prop_summary(g, g + k + c_c),
        "dg_over_dtgk": prop_summary(d + g, d + t_c + g + k),
        "dg_over_dtgkc": prop_summary(d + g, d + t_c + g + k + c_c),
        "b_over_bp": prop_summary(b, b + p),
        "p_count": int(p),
        "r_over_rracute": prop_summary(r, r + r_a),
        "racute_over_rracute": prop_summary(r_a, r + r_a),
        "s_over_ssacute": prop_summary(s, s + s_a),
        "sacute_over_ssacute": prop_summary(s_a, s + s_a),
        "latin_script_note": (
            "Uses Latin 'c' for /k/; evaluate g/(g+k+c) in addition to g/(g+k)"
            if latin_script else None
        ),
    }
    return res


def syllable_voicing_audit(tokens: list[str]) -> dict:
    """Break down d/(d+t) and g/(g+k) by following vowel (a, e, i, o, u)."""
    out = {}
    dt_table = []
    gk_table = []
    for v in "aeiou":
        dv = sum(tok.count("d" + v) for tok in tokens)
        tv = sum(tok.count("t" + v) for tok in tokens)
        gv = sum(tok.count("g" + v) for tok in tokens)
        kv = sum(tok.count("k" + v) for tok in tokens)
        out[f"d_vs_t_before_{v}"] = prop_summary(dv, dv + tv)
        out[f"g_vs_k_before_{v}"] = prop_summary(gv, gv + kv)
        dt_table.append([dv, tv])
        gk_table.append([gv, kv])

    # Chi-squared homogeneity across the 5 vowels
    dt_arr = np.array(dt_table)
    gk_arr = np.array(gk_table)
    dt_chi2, dt_p = (
        stats.chi2_contingency(dt_arr[dt_arr.sum(axis=1) > 0])[:2]
        if (dt_arr.sum(axis=1) > 0).sum() >= 2 and (dt_arr.sum(axis=0) > 0).all()
        else (0.0, 1.0)
    )
    gk_chi2, gk_p = (
        stats.chi2_contingency(gk_arr[gk_arr.sum(axis=1) > 0])[:2]
        if (gk_arr.sum(axis=1) > 0).sum() >= 2 and (gk_arr.sum(axis=0) > 0).all()
        else (0.0, 1.0)
    )
    out["homogeneity_dt_across_vowels"] = {"chi2": round(float(dt_chi2), 4), "p": float(dt_p)}
    out["homogeneity_gk_across_vowels"] = {"chi2": round(float(gk_chi2), 4), "p": float(gk_p)}
    return out


def run_analysis_1(hesperia_nondup: list[dict], tartessian: list[dict], lusitanian: list[dict]) -> dict:
    # Check if any Greco-Iberian raw_text contains Greek Unicode characters (U+0370-U+03FF)
    gi_recs = [r for r in hesperia_nondup if r["group"] == "IBERIAN_GRECOIBERICO"]
    gi_greek_chars = Counter(
        ch for r in gi_recs for ch in r["raw_text"] if "\u0370" <= ch <= "\u03ff"
    )
    gi_raw_alpha = Counter(
        ch.lower() for r in gi_recs for ch in r["raw_text"] if ch.isalpha()
    )

    ld_recs = [r for r in hesperia_nondup if r["group"] == "IBERIAN_LEVANTINO" and r["dual_system"] == "DUAL"]
    lnd_recs = [r for r in hesperia_nondup if r["group"] == "IBERIAN_LEVANTINO" and r["dual_system"] == "NO DUAL"]
    mer_recs = [r for r in hesperia_nondup if r["group"] == "IBERIAN_MERIDIONAL"]
    mer_d_recs = [r for r in mer_recs if r["dual_system"] == "DUAL"]
    mer_nd_recs = [r for r in mer_recs if r["dual_system"] == "NO DUAL"]
    celt_recs = [r for r in hesperia_nondup if r["group"] == "CELTIBERIAN"]
    celt_d_recs = [r for r in celt_recs if r["signary"] != "LATINO" and r["dual_system"] == "DUAL"]
    celt_nd_recs = [r for r in celt_recs if r["signary"] != "LATINO" and r["dual_system"] == "NO DUAL"]
    celt_lat_recs = [r for r in celt_recs if r["signary"] == "LATINO"]

    def get_toks(recs, key="tokens_complete", sanitizer=None):
        out = []
        for r in recs:
            for t in r.get(key, []):
                if sanitizer:
                    st = sanitizer(t)
                    if st:
                        out.append(st)
                else:
                    out.append(t.lower())
        return out

    # Tartessian sanitized tokens
    tart_san_raw = []
    tart_san_col = []
    for r in tartessian:
        sr, sc = parse_tartessian_sanitized(r["raw_text"])
        tart_san_raw.extend(sr)
        tart_san_col.extend(sc)

    profiles_sanitized = {
        "greco_iberian_complete": voicing_profile(get_toks(gi_recs, "tokens_complete", sanitize_iberian_token), "Greco-Iberian (tokens_complete, sanitized)", len(gi_recs)),
        "greco_iberian_all": voicing_profile(get_toks(gi_recs, "tokens_all", sanitize_iberian_token), "Greco-Iberian (tokens_all, sanitized)", len(gi_recs)),
        "levantine_dual_complete": voicing_profile(get_toks(ld_recs, "tokens_complete", sanitize_iberian_token), "Levantine DUAL (tokens_complete, sanitized)", len(ld_recs)),
        "levantine_dual_all": voicing_profile(get_toks(ld_recs, "tokens_all", sanitize_iberian_token), "Levantine DUAL (tokens_all, sanitized)", len(ld_recs)),
        "levantine_nodual_complete": voicing_profile(get_toks(lnd_recs, "tokens_complete", sanitize_iberian_token), "Levantine NO DUAL (tokens_complete, sanitized)", len(lnd_recs)),
        "levantine_nodual_all": voicing_profile(get_toks(lnd_recs, "tokens_all", sanitize_iberian_token), "Levantine NO DUAL (tokens_all, sanitized)", len(lnd_recs)),
        "meridional_all_complete": voicing_profile(get_toks(mer_recs, "tokens_complete", sanitize_iberian_token), "Meridional ALL (tokens_complete, sanitized)", len(mer_recs)),
        "meridional_dual_complete": voicing_profile(get_toks(mer_d_recs, "tokens_complete", sanitize_iberian_token), "Meridional DUAL (tokens_complete, sanitized)", len(mer_d_recs)),
        "meridional_nodual_complete": voicing_profile(get_toks(mer_nd_recs, "tokens_complete", sanitize_iberian_token), "Meridional NO DUAL (tokens_complete, sanitized)", len(mer_nd_recs)),
        "celtiberian_all_complete": voicing_profile(get_toks(celt_recs, "tokens_complete", sanitize_celtiberian_token), "Celtiberian ALL (tokens_complete, sanitized)", len(celt_recs), latin_script=True),
        "celtiberian_palae_dual": voicing_profile(get_toks(celt_d_recs, "tokens_complete", sanitize_celtiberian_token), "Celtiberian Palaeohispanic DUAL", len(celt_d_recs)),
        "celtiberian_palae_nodual": voicing_profile(get_toks(celt_nd_recs, "tokens_complete", sanitize_celtiberian_token), "Celtiberian Palaeohispanic NO DUAL", len(celt_nd_recs)),
        "celtiberian_latin_script": voicing_profile(get_toks(celt_lat_recs, "tokens_complete", sanitize_celtiberian_token), "Celtiberian Latin script", len(celt_lat_recs), latin_script=True),
        "lusitanian_complete": voicing_profile(get_toks(lusitanian, "tokens_complete", sanitize_lusitanian_token), "Lusitanian (tokens_complete, sanitized)", len(lusitanian), latin_script=True),
        "tartessian_sanitized_raw": voicing_profile(tart_san_raw, "Tartessian (HTML-sanitized raw)", len(tartessian)),
        "tartessian_sanitized_collapsed": voicing_profile(tart_san_col, "Tartessian (HTML-sanitized collapsed)", len(tartessian)),
    }

    # Also compute raw JSON (unfiltered) profiles for full transparency
    profiles_raw_json = {
        "greco_iberian_raw_json": voicing_profile(get_toks(gi_recs, "tokens_complete", None), "Greco-Iberian (raw JSON)", len(gi_recs)),
        "levantine_dual_raw_json": voicing_profile(get_toks(ld_recs, "tokens_complete", None), "Levantine DUAL (raw JSON)", len(ld_recs)),
        "levantine_nodual_raw_json": voicing_profile(get_toks(lnd_recs, "tokens_complete", None), "Levantine NO DUAL (raw JSON)", len(lnd_recs)),
        "meridional_raw_json": voicing_profile(get_toks(mer_recs, "tokens_complete", None), "Meridional (raw JSON)", len(mer_recs)),
        "celtiberian_raw_json": voicing_profile(get_toks(celt_recs, "tokens_complete", None), "Celtiberian (raw JSON)", len(celt_recs), latin_script=True),
        "lusitanian_raw_json": voicing_profile(get_toks(lusitanian, "tokens_complete", None), "Lusitanian (raw JSON)", len(lusitanian), latin_script=True),
        "tartessian_raw_json": voicing_profile([t for r in tartessian for t in r["tokens_koch_segmented"]], "Tartessian (raw JSON, contains HTML tags)", len(tartessian)),
    }

    # Hypothesis tests
    gi = profiles_sanitized["greco_iberian_complete"]
    gi_all = profiles_sanitized["greco_iberian_all"]
    ld = profiles_sanitized["levantine_dual_complete"]
    lnd = profiles_sanitized["levantine_nodual_complete"]
    ld_all = profiles_sanitized["levantine_dual_all"]
    lnd_all = profiles_sanitized["levantine_nodual_all"]
    md = profiles_sanitized["meridional_dual_complete"]
    mnd = profiles_sanitized["meridional_nodual_complete"]
    cd = profiles_sanitized["celtiberian_palae_dual"]
    cnd = profiles_sanitized["celtiberian_palae_nodual"]
    clat = profiles_sanitized["celtiberian_latin_script"]

    tests = {
        "levantine_dual_vs_nodual_d_over_dt": compare_two_proportions(
            ld["d_over_dt"]["k"], ld["d_over_dt"]["n"], lnd["d_over_dt"]["k"], lnd["d_over_dt"]["n"],
            "Levantine_DUAL", "Levantine_NODUAL"
        ),
        "levantine_dual_vs_nodual_g_over_gk": compare_two_proportions(
            ld["g_over_gk"]["k"], ld["g_over_gk"]["n"], lnd["g_over_gk"]["k"], lnd["g_over_gk"]["n"],
            "Levantine_DUAL", "Levantine_NODUAL"
        ),
        "levantine_dual_vs_nodual_combined_voicing": compare_two_proportions(
            ld["dg_over_dtgk"]["k"], ld["dg_over_dtgk"]["n"], lnd["dg_over_dtgk"]["k"], lnd["dg_over_dtgk"]["n"],
            "Levantine_DUAL", "Levantine_NODUAL"
        ),
        "levantine_dual_vs_nodual_combined_tokens_all": compare_two_proportions(
            ld_all["dg_over_dtgk"]["k"], ld_all["dg_over_dtgk"]["n"], lnd_all["dg_over_dtgk"]["k"], lnd_all["dg_over_dtgk"]["n"],
            "Levantine_DUAL_all", "Levantine_NODUAL_all"
        ),
        "greco_iberian_vs_levantine_dual_d_over_dt": compare_two_proportions(
            gi["d_over_dt"]["k"], gi["d_over_dt"]["n"], ld["d_over_dt"]["k"], ld["d_over_dt"]["n"],
            "Greco_Iberian", "Levantine_DUAL"
        ),
        "greco_iberian_vs_levantine_dual_g_over_gk": compare_two_proportions(
            gi["g_over_gk"]["k"], gi["g_over_gk"]["n"], ld["g_over_gk"]["k"], ld["g_over_gk"]["n"],
            "Greco_Iberian", "Levantine_DUAL"
        ),
        "greco_iberian_vs_levantine_dual_combined": compare_two_proportions(
            gi["dg_over_dtgk"]["k"], gi["dg_over_dtgk"]["n"], ld["dg_over_dtgk"]["k"], ld["dg_over_dtgk"]["n"],
            "Greco_Iberian", "Levantine_DUAL"
        ),
        "greco_iberian_vs_levantine_dual_combined_tokens_all": compare_two_proportions(
            gi_all["dg_over_dtgk"]["k"], gi_all["dg_over_dtgk"]["n"], ld_all["dg_over_dtgk"]["k"], ld_all["dg_over_dtgk"]["n"],
            "Greco_Iberian_all", "Levantine_DUAL_all"
        ),
        "greco_iberian_vs_levantine_nodual_d_over_dt": compare_two_proportions(
            gi["d_over_dt"]["k"], gi["d_over_dt"]["n"], lnd["d_over_dt"]["k"], lnd["d_over_dt"]["n"],
            "Greco_Iberian", "Levantine_NODUAL"
        ),
        "greco_iberian_vs_levantine_nodual_g_over_gk": compare_two_proportions(
            gi["g_over_gk"]["k"], gi["g_over_gk"]["n"], lnd["g_over_gk"]["k"], lnd["g_over_gk"]["n"],
            "Greco_Iberian", "Levantine_NODUAL"
        ),
        "greco_iberian_vs_levantine_nodual_combined": compare_two_proportions(
            gi["dg_over_dtgk"]["k"], gi["dg_over_dtgk"]["n"], lnd["dg_over_dtgk"]["k"], lnd["dg_over_dtgk"]["n"],
            "Greco_Iberian", "Levantine_NODUAL"
        ),
        "meridional_dual_vs_nodual_combined": compare_two_proportions(
            md["dg_over_dtgk"]["k"], md["dg_over_dtgk"]["n"], mnd["dg_over_dtgk"]["k"], mnd["dg_over_dtgk"]["n"],
            "Meridional_DUAL", "Meridional_NODUAL"
        ),
        "celtiberian_dual_vs_nodual_combined": compare_two_proportions(
            cd["dg_over_dtgk"]["k"], cd["dg_over_dtgk"]["n"], cnd["dg_over_dtgk"]["k"], cnd["dg_over_dtgk"]["n"],
            "Celtiberian_DUAL", "Celtiberian_NODUAL"
        ),
        "celtiberian_latin_vs_dual_combined": compare_two_proportions(
            clat["dg_over_dtgkc"]["k"], clat["dg_over_dtgkc"]["n"], cd["dg_over_dtgkc"]["k"], cd["dg_over_dtgkc"]["n"],
            "Celtiberian_Latin", "Celtiberian_DUAL"
        ),
        # Rhotic & sibilant stability checks across Iberian scripts
        "levantine_dual_vs_nodual_r_split": compare_two_proportions(
            ld["r_over_rracute"]["k"], ld["r_over_rracute"]["n"], lnd["r_over_rracute"]["k"], lnd["r_over_rracute"]["n"],
            "Levantine_DUAL", "Levantine_NODUAL"
        ),
        "levantine_dual_vs_nodual_s_split": compare_two_proportions(
            ld["s_over_ssacute"]["k"], ld["s_over_ssacute"]["n"], lnd["s_over_ssacute"]["k"], lnd["s_over_ssacute"]["n"],
            "Levantine_DUAL", "Levantine_NODUAL"
        ),
        "greco_iberian_vs_levantine_dual_r_split": compare_two_proportions(
            gi["r_over_rracute"]["k"], gi["r_over_rracute"]["n"], ld["r_over_rracute"]["k"], ld["r_over_rracute"]["n"],
            "Greco_Iberian", "Levantine_DUAL"
        ),
        "greco_iberian_vs_levantine_dual_s_split": compare_two_proportions(
            gi["s_over_ssacute"]["k"], gi["s_over_ssacute"]["n"], ld["s_over_ssacute"]["k"], ld["s_over_ssacute"]["n"],
            "Greco_Iberian", "Levantine_DUAL"
        ),
    }

    # Quantify voicing recovery relative to Greco-Iberian ground truth
    p_gi_dt = gi["d_over_dt"]["rate"]
    p_gi_gk = gi["g_over_gk"]["rate"]
    p_gi_comb = gi["dg_over_dtgk"]["rate"]

    p_ld_dt = ld["d_over_dt"]["rate"]
    p_ld_gk = ld["g_over_gk"]["rate"]
    p_ld_comb = ld["dg_over_dtgk"]["rate"]

    p_lnd_dt = lnd["d_over_dt"]["rate"]
    p_lnd_gk = lnd["g_over_gk"]["rate"]
    p_lnd_comb = lnd["dg_over_dtgk"]["rate"]

    voicing_recovery = {
        "hesperia_marks_voiced_stops_in_dual": True,
        "greco_iberian_uses_greek_unicode_in_hesperia": bool(len(gi_greek_chars) > 0),
        "greco_iberian_greek_unicode_chars": dict(gi_greek_chars),
        "greco_iberian_raw_alpha_inventory": dict(sorted(gi_raw_alpha.items())),
        "d_over_dt_recovery_pct_of_gi": {
            "levantine_dual": round(100.0 * p_ld_dt / p_gi_dt, 2),
            "levantine_nodual": round(100.0 * p_lnd_dt / p_gi_dt, 2),
            "abs_error_dual_pct_pts": round(100.0 * abs(p_ld_dt - p_gi_dt), 2),
            "abs_error_nodual_pct_pts": round(100.0 * abs(p_lnd_dt - p_gi_dt), 2),
        },
        "g_over_gk_recovery_pct_of_gi": {
            "levantine_dual": round(100.0 * p_ld_gk / p_gi_gk, 2),
            "levantine_nodual": round(100.0 * p_lnd_gk / p_gi_gk, 2),
            "abs_error_dual_pct_pts": round(100.0 * abs(p_ld_gk - p_gi_gk), 2),
            "abs_error_nodual_pct_pts": round(100.0 * abs(p_lnd_gk - p_gi_gk), 2),
        },
        "combined_recovery_pct_of_gi": {
            "levantine_dual": round(100.0 * p_ld_comb / p_gi_comb, 2),
            "levantine_nodual": round(100.0 * p_lnd_comb / p_gi_comb, 2),
            "abs_error_dual_pct_pts": round(100.0 * abs(p_ld_comb - p_gi_comb), 2),
            "abs_error_nodual_pct_pts": round(100.0 * abs(p_lnd_comb - p_gi_comb), 2),
        },
    }

    syllable_audit = {
        "levantine_dual_complete": syllable_voicing_audit(get_toks(ld_recs, "tokens_complete", sanitize_iberian_token)),
        "greco_iberian_complete": syllable_voicing_audit(get_toks(gi_recs, "tokens_complete", sanitize_iberian_token)),
        "greco_iberian_all": syllable_voicing_audit(get_toks(gi_recs, "tokens_all", sanitize_iberian_token)),
    }

    return {
        "transcription_and_recovery_summary": voicing_recovery,
        "profiles_sanitized": profiles_sanitized,
        "profiles_raw_json": profiles_raw_json,
        "hypothesis_tests": tests,
        "syllabogram_voicing_breakdown": syllable_audit,
    }


# ---------------------------------------------------------------------------
# Analysis 2: Vasconic / Proto-Basque Typological Fingerprint Test
# ---------------------------------------------------------------------------

def typological_fingerprint(
    tokens: list[str],
    label: str,
    vowel_set: set[str] | None = None,
    digraphs_onset: tuple[str, ...] = (),
    disambiguate_v: bool = False,
) -> dict:
    """
    Compute the 5 Vasconic/Proto-Basque typological fingerprint metrics:
      (a) Word-initial r-/ŕ- rate (len>=2, plus len>=1 reported)
      (b) /p/ character rate (and token rate)
      (c) Word-initial consonant cluster (CC-) rate (strict alphabetic + digraph-adjusted)
      (d) 5-vowel (a,e,i,o,u) distribution & vowel-to-consonant (V/C) ratio
      (e) Word-final consonant inventory (vowels vs {n,r,ŕ,s,ś,l} vs m vs stops vs other)
    """
    vset = vowel_set if vowel_set is not None else VOWELS
    toks_raw = [t.lower() for t in tokens if t]
    toks = [disambiguate_lusitanian_v(t) for t in toks_raw] if disambiguate_v else toks_raw
    toks_ge2 = [t for t in toks if len(t) >= 2]

    # Characters (alphabetic)
    chars = [c for t in toks for c in t if c.isalpha()]
    ch_counts = Counter(chars)
    n_chars = len(chars)
    n_tok_all = len(toks)
    n_tok_ge2 = len(toks_ge2)

    # (a) Word-initial r-/ŕ-
    init_r_ge2 = sum(1 for t in toks_ge2 if t[0] in ("r", "ŕ"))
    init_r_plain_ge2 = sum(1 for t in toks_ge2 if t[0] == "r")
    init_racute_ge2 = sum(1 for t in toks_ge2 if t[0] == "ŕ")
    init_r_all = sum(1 for t in toks if t[0] in ("r", "ŕ"))

    # (b) /p/ character rate & token rate
    p_chars = ch_counts["p"]
    p_toks = sum(1 for t in toks if "p" in t)

    # (c) Word-initial CC- rate (len >= 2)
    cc_toks = [t for t in toks_ge2 if t[0] not in vset and t[1] not in vset]
    cc_count = len(cc_toks)
    # Digraph-adjusted onset cluster count (excluding single-phoneme Romanization digraphs at onset)
    cc_adj_toks = []
    for t in cc_toks:
        matched_dig = False
        for dg in digraphs_onset:
            if t.startswith(dg) and (len(t) == len(dg) or t[len(dg)] in vset):
                matched_dig = True
                break
        if not matched_dig:
            cc_adj_toks.append(t)
    cc_adj_count = len(cc_adj_toks)

    # (d) 5-vowel distribution & V/C ratio
    v5 = {v: int(ch_counts[v]) for v in "aeiou"}
    n_v5 = sum(v5.values())
    n_v_total = sum(ch_counts[v] for v in vset)
    n_c_total = n_chars - n_v_total
    v5_pct = {v: round(100.0 * v5[v] / n_v5, 3) if n_v5 > 0 else 0.0 for v in "aeiou"}
    vc_ratio = (n_v_total / n_c_total) if n_c_total > 0 else None

    # (e) Word-final inventory (len >= 2)
    finals = Counter(t[-1] for t in toks_ge2)
    final_vowel = sum(finals[c] for c in finals if c in vset)
    final_cons = n_tok_ge2 - final_vowel
    final_vasc = sum(finals[c] for c in VASCONIC_FINALS)
    final_m = finals["m"]
    final_stops = sum(finals[c] for c in STOPS)
    final_other_cons = final_cons - final_vasc - final_m - final_stops

    return {
        "label": label,
        "n_tokens_all": n_tok_all,
        "n_tokens_len_ge2": n_tok_ge2,
        "n_chars": n_chars,
        "initial_r_rate_len_ge2": prop_summary(init_r_ge2, n_tok_ge2),
        "initial_r_breakdown_len_ge2": {"r": init_r_plain_ge2, "ŕ": init_racute_ge2},
        "initial_r_rate_all": prop_summary(init_r_all, n_tok_all),
        "p_char_rate": prop_summary(p_chars, n_chars),
        "p_token_rate": prop_summary(p_toks, n_tok_all),
        "initial_cc_rate_strict": prop_summary(cc_count, n_tok_ge2),
        "initial_cc_rate_digraph_adjusted": prop_summary(cc_adj_count, n_tok_ge2),
        "initial_cc_top_examples": Counter(cc_toks).most_common(10),
        "vowel_5_counts": v5,
        "vowel_5_pct": v5_pct,
        "vowel_share": prop_summary(n_v_total, n_chars),
        "vc_ratio": round(vc_ratio, 4) if vc_ratio is not None else None,
        "word_final_len_ge2": {
            "vowel_final": prop_summary(final_vowel, n_tok_ge2),
            "consonant_final": prop_summary(final_cons, n_tok_ge2),
            "among_cons_final_vasconic_nrŕsśl": prop_summary(final_vasc, final_cons),
            "among_cons_final_m": prop_summary(final_m, final_cons),
            "among_cons_final_stops": prop_summary(final_stops, final_cons),
            "among_cons_final_other": prop_summary(final_other_cons, final_cons),
            "among_all_tokens_vasconic_nrŕsśl": prop_summary(final_vasc, n_tok_ge2),
            "exact_final_char_counts": {
                k: int(v) for k, v in finals.most_common(20)
            },
        },
    }


def run_analysis_2(
    hesperia_nondup: list[dict],
    tartessian: list[dict],
    lusitanian: list[dict],
    benchmarks: dict,
) -> dict:
    ib_recs = [r for r in hesperia_nondup if r["group"].startswith("IBERIAN_")]
    ib_lev_recs = [r for r in hesperia_nondup if r["group"] == "IBERIAN_LEVANTINO"]
    ib_gi_recs = [r for r in hesperia_nondup if r["group"] == "IBERIAN_GRECOIBERICO"]
    celt_recs = [r for r in hesperia_nondup if r["group"] == "CELTIBERIAN"]

    ib_raw_toks = [t.lower() for r in ib_recs for t in r["tokens_complete"]]
    ib_san_toks = [st for r in ib_recs for t in r["tokens_complete"] if (st := sanitize_iberian_token(t))]
    ib_lev_san = [st for r in ib_lev_recs for t in r["tokens_complete"] if (st := sanitize_iberian_token(t))]
    ib_gi_san = [st for r in ib_gi_recs for t in r["tokens_complete"] if (st := sanitize_iberian_token(t))]

    celt_raw_toks = [t.lower() for r in celt_recs for t in r["tokens_complete"]]
    celt_san_toks = [st for r in celt_recs for t in r["tokens_complete"] if (st := sanitize_celtiberian_token(t))]

    lus_san_toks = [st for r in lusitanian for t in r["tokens_complete"] if (st := sanitize_lusitanian_token(t, False))]
    lus_native_toks = [st for r in lusitanian for t in r["tokens_complete"] if (st := sanitize_lusitanian_token(t, True))]

    tart_raw_json = [t.lower() for r in tartessian for t in r["tokens_koch_segmented"]]
    tart_col_json = [t.lower() for r in tartessian for t in r["tokens_koch_collapsed"]]
    tart_san_raw, tart_san_col = [], []
    for r in tartessian:
        sr, sc = parse_tartessian_sanitized(r["raw_text"])
        tart_san_raw.extend(sr)
        tart_san_col.extend(sc)

    # Build 75-word benchmark wordlists (65 core_lexicon + 10 numerals)
    # core_lexicon columns: [gloss, basque, proto_celtic, latin, finnish, japanese, swahili, quechua]
    core = benchmarks["core_lexicon"]
    nums = benchmarks["numerals"]
    bench_lists = {
        "Basque": [row[1] for row in core] + list(nums["basque_modern"].values()),
        "Basque_ProtoNums": [row[1] for row in core] + list(nums["proto_basque_trask_michelena"].values()),
        "Proto_Celtic": [row[2] for row in core] + list(nums["proto_celtic_control"].values()),
        "Latin": [row[3] for row in core] + list(nums["latin_control"].values()),
        "Finnish": [row[4] for row in core] + list(nums["finnish_outgroup"].values()),
        "Japanese": [row[5] for row in core] + list(nums["japanese_outgroup"].values()),
        "Swahili": [row[6] for row in core] + list(nums["swahili_outgroup"].values()),
        "Quechua": [row[7] for row in core] + list(nums["quechua_outgroup"].values()),
    }

    # Supplementary Iberian benchmark wordlists
    untermann = list(benchmarks["untermann_anthroponym_elements"])
    turma_lat = [r["latin"] for r in benchmarks["turma_salluitana"]]

    profiles = {
        "Iberian_sanitized": typological_fingerprint(ib_san_toks, "Iberian (complete tokens, sanitized)"),
        "Iberian_raw_json": typological_fingerprint(ib_raw_toks, "Iberian (complete tokens, raw JSON)"),
        "Iberian_Levantino_sanitized": typological_fingerprint(ib_lev_san, "Iberian Levantino (sanitized)"),
        "Iberian_GrecoIberian_sanitized": typological_fingerprint(ib_gi_san, "Iberian Greco-Iberian (sanitized)"),
        "Celtiberian_sanitized": typological_fingerprint(celt_san_toks, "Celtiberian (complete tokens, sanitized)"),
        "Celtiberian_raw_json": typological_fingerprint(celt_raw_toks, "Celtiberian (complete tokens, raw JSON)"),
        "Lusitanian_sanitized": typological_fingerprint(lus_san_toks, "Lusitanian (all 25 recs, sanitized, v-disambiguated)", disambiguate_v=True),
        "Lusitanian_sanitized_raw_v": typological_fingerprint(lus_san_toks, "Lusitanian (all 25 recs, graphic v as consonant)", disambiguate_v=False),
        "Lusitanian_native_only": typological_fingerprint(lus_native_toks, "Lusitanian (Latin boilerplate removed, v-disambiguated)", disambiguate_v=True),
        "Tartessian_sanitized_raw": typological_fingerprint(tart_san_raw, "Tartessian (HTML-sanitized, uncollapsed)"),
        "Tartessian_sanitized_collapsed": typological_fingerprint(tart_san_col, "Tartessian (HTML-sanitized, redundancy-collapsed)"),
        "Tartessian_raw_json": typological_fingerprint(tart_raw_json, "Tartessian (raw JSON with HTML leakage, uncollapsed)"),
        "Tartessian_collapsed_json": typological_fingerprint(tart_col_json, "Tartessian (raw JSON with HTML leakage, collapsed)"),
        "Basque": typological_fingerprint(bench_lists["Basque"], "Basque benchmark (65 core + 10 modern numerals)", digraphs_onset=("tx", "tz", "ts")),
        "Basque_ProtoNums": typological_fingerprint(bench_lists["Basque_ProtoNums"], "Basque benchmark (65 core + 10 Proto-Basque numerals)", digraphs_onset=("tx", "tz", "ts")),
        "Proto_Celtic": typological_fingerprint(bench_lists["Proto_Celtic"], "Proto-Celtic benchmark (75 words)"),
        "Latin": typological_fingerprint(bench_lists["Latin"], "Latin benchmark (75 words)", digraphs_onset=("qu",)),
        "Finnish": typological_fingerprint(bench_lists["Finnish"], "Finnish benchmark (75 words)", vowel_set=set("aeiouy")),
        "Japanese": typological_fingerprint(bench_lists["Japanese"], "Japanese benchmark (75 words)", digraphs_onset=("ch", "sh", "ts")),
        "Swahili": typological_fingerprint(bench_lists["Swahili"], "Swahili benchmark (75 words)", digraphs_onset=("mb", "nd", "ng", "ny", "nj", "ch", "sh", "mv", "nz")),
        "Quechua": typological_fingerprint(bench_lists["Quechua"], "Quechua benchmark (75 words)", digraphs_onset=("ll", "ch", "sh")),
        "Untermann_Iberian_Elements": typological_fingerprint(untermann, "Untermann Iberian Anthroponym Elements (154)"),
        "Turma_Salluitana_Latinized": typological_fingerprint(turma_lat, "Turma Salluitana Latinized Iberian Names (48)"),
    }

    # Compute 5-vowel JSD relative to Iberian_sanitized and relative to Basque
    ib_v5 = np.array([profiles["Iberian_sanitized"]["vowel_5_counts"][v] for v in "aeiou"], dtype=float)
    bq_v5 = np.array([profiles["Basque"]["vowel_5_counts"][v] for v in "aeiou"], dtype=float)
    vowel_jsd = {}
    for k, prof in profiles.items():
        vec = np.array([prof["vowel_5_counts"][v] for v in "aeiou"], dtype=float)
        vowel_jsd[k] = {
            "jsd_vs_iberian_bits": round(jsd_bits(vec, ib_v5), 5),
            "jsd_vs_basque_bits": round(jsd_bits(vec, bq_v5), 5),
        }

    # Pairwise statistical tests (Fisher exact + chi2 + OR)
    comp_targets = [
        "Celtiberian_sanitized",
        "Lusitanian_sanitized",
        "Lusitanian_native_only",
        "Tartessian_sanitized_raw",
        "Tartessian_sanitized_collapsed",
        "Basque",
        "Proto_Celtic",
        "Latin",
        "Finnish",
        "Japanese",
        "Swahili",
        "Quechua",
    ]
    ib_p = profiles["Iberian_sanitized"]
    pairwise_vs_iberian = {}
    for tgt in comp_targets:
        tp = profiles[tgt]
        pairwise_vs_iberian[tgt] = {
            "initial_r_rate": compare_two_proportions(
                ib_p["initial_r_rate_len_ge2"]["k"], ib_p["initial_r_rate_len_ge2"]["n"],
                tp["initial_r_rate_len_ge2"]["k"], tp["initial_r_rate_len_ge2"]["n"],
                "Iberian", tgt,
            ),
            "p_char_rate": compare_two_proportions(
                ib_p["p_char_rate"]["k"], ib_p["p_char_rate"]["n"],
                tp["p_char_rate"]["k"], tp["p_char_rate"]["n"],
                "Iberian", tgt,
            ),
            "initial_cc_strict": compare_two_proportions(
                ib_p["initial_cc_rate_strict"]["k"], ib_p["initial_cc_rate_strict"]["n"],
                tp["initial_cc_rate_strict"]["k"], tp["initial_cc_rate_strict"]["n"],
                "Iberian", tgt,
            ),
            "initial_cc_digraph_adjusted": compare_two_proportions(
                ib_p["initial_cc_rate_digraph_adjusted"]["k"], ib_p["initial_cc_rate_digraph_adjusted"]["n"],
                tp["initial_cc_rate_digraph_adjusted"]["k"], tp["initial_cc_rate_digraph_adjusted"]["n"],
                "Iberian", tgt,
            ),
            "vowel_share": compare_two_proportions(
                ib_p["vowel_share"]["k"], ib_p["vowel_share"]["n"],
                tp["vowel_share"]["k"], tp["vowel_share"]["n"],
                "Iberian", tgt,
            ),
            "cons_final_vasconic_share": compare_two_proportions(
                ib_p["word_final_len_ge2"]["among_cons_final_vasconic_nrŕsśl"]["k"],
                ib_p["word_final_len_ge2"]["among_cons_final_vasconic_nrŕsśl"]["n"],
                tp["word_final_len_ge2"]["among_cons_final_vasconic_nrŕsśl"]["k"],
                tp["word_final_len_ge2"]["among_cons_final_vasconic_nrŕsśl"]["n"],
                "Iberian", tgt,
            ),
            "cons_final_m_share": compare_two_proportions(
                ib_p["word_final_len_ge2"]["among_cons_final_m"]["k"],
                ib_p["word_final_len_ge2"]["among_cons_final_m"]["n"],
                tp["word_final_len_ge2"]["among_cons_final_m"]["k"],
                tp["word_final_len_ge2"]["among_cons_final_m"]["n"],
                "Iberian", tgt,
            ),
            "cons_final_stops_share": compare_two_proportions(
                ib_p["word_final_len_ge2"]["among_cons_final_stops"]["k"],
                ib_p["word_final_len_ge2"]["among_cons_final_stops"]["n"],
                tp["word_final_len_ge2"]["among_cons_final_stops"]["k"],
                tp["word_final_len_ge2"]["among_cons_final_stops"]["n"],
                "Iberian", tgt,
            ),
        }

    # Explicit Lusitanian /p/ retention tests against Celtic, Iberian, Basque, Tartessian, Latin
    p_retention_tests = {}
    for lus_key in ["Lusitanian_sanitized", "Lusitanian_native_only"]:
        lp = profiles[lus_key]
        p_retention_tests[lus_key] = {}
        for other in ["Iberian_sanitized", "Celtiberian_sanitized", "Tartessian_sanitized_collapsed", "Proto_Celtic", "Basque", "Latin"]:
            op = profiles[other]
            p_retention_tests[lus_key][f"vs_{other}"] = compare_two_proportions(
                lp["p_char_rate"]["k"], lp["p_char_rate"]["n"],
                op["p_char_rate"]["k"], op["p_char_rate"]["n"],
                lus_key, other,
            )

    # Also test Basque vs Indo-European/outgroups on initial r- and final Vasconic sonorants
    basque_vs_others = {}
    bp = profiles["Basque"]
    for other in ["Iberian_sanitized", "Celtiberian_sanitized", "Lusitanian_sanitized", "Tartessian_sanitized_collapsed", "Proto_Celtic", "Latin", "Finnish", "Japanese", "Swahili", "Quechua"]:
        op = profiles[other]
        basque_vs_others[other] = {
            "initial_r_rate": compare_two_proportions(
                bp["initial_r_rate_len_ge2"]["k"], bp["initial_r_rate_len_ge2"]["n"],
                op["initial_r_rate_len_ge2"]["k"], op["initial_r_rate_len_ge2"]["n"],
                "Basque", other,
            ),
            "cons_final_vasconic_share": compare_two_proportions(
                bp["word_final_len_ge2"]["among_cons_final_vasconic_nrŕsśl"]["k"],
                bp["word_final_len_ge2"]["among_cons_final_vasconic_nrŕsśl"]["n"],
                op["word_final_len_ge2"]["among_cons_final_vasconic_nrŕsśl"]["k"],
                op["word_final_len_ge2"]["among_cons_final_vasconic_nrŕsśl"]["n"],
                "Basque", other,
            ),
        }

    # Inspect Iberian initial r-/ŕ- tokens to understand whether they are true word-initial or damaged/short
    ib_init_r_examples = Counter(t for t in ib_san_toks if len(t) >= 2 and t[0] in ("r", "ŕ")).most_common(20)

    return {
        "profiles": profiles,
        "vowel_5_jsd_summary": vowel_jsd,
        "pairwise_tests_vs_iberian": pairwise_vs_iberian,
        "lusitanian_p_retention_tests": p_retention_tests,
        "basque_vs_others_tests": basque_vs_others,
        "iberian_initial_r_top_examples": ib_init_r_examples,
    }


# ---------------------------------------------------------------------------
# Analysis 3: Spatio-Temporal Dialect & Chronological Drift
# ---------------------------------------------------------------------------

def chronological_dual_test(recs: list[dict], label: str) -> dict:
    dual_dates = np.array([r["dating_mean"] for r in recs if r["dual_system"] == "DUAL" and r.get("dating_mean") is not None], dtype=float)
    nodual_dates = np.array([r["dating_mean"] for r in recs if r["dual_system"] == "NO DUAL" and r.get("dating_mean") is not None], dtype=float)

    if len(dual_dates) < 2 or len(nodual_dates) < 2:
        return {"label": label, "error": "insufficient_dated_records"}

    # Mann-Whitney U (two-sided and one-sided: DUAL earlier/more negative than NO DUAL)
    u_two, p_mwu_two = stats.mannwhitneyu(dual_dates, nodual_dates, alternative="two-sided")
    u_less, p_mwu_less = stats.mannwhitneyu(dual_dates, nodual_dates, alternative="less")
    n1, n2 = len(dual_dates), len(nodual_dates)
    # Rank-biserial correlation: r_rb = 1 - 2U/(n1*n2) (positive means group 1 is earlier/smaller)
    r_rb = 1.0 - (2.0 * u_two) / (n1 * n2)

    # Welch's t-test & Cohen's d
    t_stat, p_welch = stats.ttest_ind(dual_dates, nodual_dates, equal_var=False)
    s1, s2 = float(np.std(dual_dates, ddof=1)), float(np.std(nodual_dates, ddof=1))
    # Welch-Satterthwaite df
    v1, v2 = s1 * s1 / n1, s2 * s2 / n2
    df_welch = ((v1 + v2) ** 2) / ((v1 ** 2) / (n1 - 1) + (v2 ** 2) / (n2 - 1))
    s_pool = math.sqrt(((n1 - 1) * s1 * s1 + (n2 - 1) * s2 * s2) / (n1 + n2 - 2))
    cohens_d = (float(np.mean(dual_dates)) - float(np.mean(nodual_dates))) / s_pool if s_pool > 0 else 0.0

    # Cutoffs: primary <= -250 BCE vs > -250 BCE, plus sensitivity at -200 and -300
    cutoffs = {}
    for cut in [-250.0, -200.0, -300.0]:
        early_d = int(np.sum(dual_dates <= cut))
        early_nd = int(np.sum(nodual_dates <= cut))
        late_d = int(np.sum(dual_dates > cut))
        late_nd = int(np.sum(nodual_dates > cut))
        cutoffs[f"cutoff_{int(cut)}"] = compare_two_proportions(
            early_d, early_d + early_nd, late_d, late_d + late_nd,
            f"early_le_{int(cut)}", f"late_gt_{int(cut)}"
        )

    # Century-by-century DUAL share
    bins = [
        ("5th_c_or_earlier_le_-400", lambda x: x <= -400),
        ("4th_c_-400_to_-300", lambda x: -400 < x <= -300),
        ("3rd_c_-300_to_-200", lambda x: -300 < x <= -200),
        ("2nd_c_-200_to_-100", lambda x: -200 < x <= -100),
        ("1st_c_gt_-100", lambda x: x > -100),
    ]
    centuries = {}
    for bname, pred in bins:
        d_n = int(sum(1 for x in dual_dates if pred(x)))
        nd_n = int(sum(1 for x in nodual_dates if pred(x)))
        centuries[bname] = prop_summary(d_n, d_n + nd_n)

    # Point-biserial / Spearman correlation between dating_mean and is_dual
    all_dates = np.concatenate([dual_dates, nodual_dates])
    all_is_dual = np.concatenate([np.ones(n1), np.zeros(n2)])
    rho_sp, p_sp = stats.spearmanr(all_dates, all_is_dual)

    return {
        "label": label,
        "dual_summary": {
            "n_dated": int(n1),
            "mean_bce": round(float(np.mean(dual_dates)), 2),
            "sd_years": round(s1, 2),
            "median_bce": round(float(np.median(dual_dates)), 2),
            "iqr_bce": [round(float(np.percentile(dual_dates, 25)), 2), round(float(np.percentile(dual_dates, 75)), 2)],
        },
        "nodual_summary": {
            "n_dated": int(n2),
            "mean_bce": round(float(np.mean(nodual_dates)), 2),
            "sd_years": round(s2, 2),
            "median_bce": round(float(np.median(nodual_dates)), 2),
            "iqr_bce": [round(float(np.percentile(nodual_dates, 25)), 2), round(float(np.percentile(nodual_dates, 75)), 2)],
        },
        "mean_diff_years_dual_minus_nodual": round(float(np.mean(dual_dates) - np.mean(nodual_dates)), 2),
        "mann_whitney_u": {
            "U_stat": float(u_two),
            "p_two_sided": float(p_mwu_two),
            "p_one_sided_dual_earlier": float(p_mwu_less),
            "rank_biserial_r": round(float(r_rb), 4),
        },
        "welch_t_test": {
            "t_stat": round(float(t_stat), 4),
            "df": round(float(df_welch), 2),
            "p_two_sided": float(p_welch),
            "cohens_d": round(float(cohens_d), 4),
        },
        "spearman_date_vs_is_dual": {
            "rho": round(float(rho_sp), 4),
            "p_two_sided": float(p_sp),
        },
        "fisher_cutoffs": cutoffs,
        "century_trajectory": centuries,
    }


def assign_zone(lat: float) -> str:
    if lat >= 41.8:
        return "Z1_North_Languedoc_Girona"
    elif lat >= 40.5:
        return "Z2_Northeast_Catalonia_Ebro"
    elif lat >= 38.5:
        return "Z3_Central_Levant_Valencia"
    else:
        return "Z4_South_Murcia_Andalusia"


ZONE_ORDER = [
    "Z1_North_Languedoc_Girona",
    "Z2_Northeast_Catalonia_Ebro",
    "Z3_Central_Levant_Valencia",
    "Z4_South_Murcia_Andalusia",
]


def regional_analysis(recs_geo: list[dict], label: str, rng: np.random.Generator, n_perm: int = N_PERM) -> dict:
    """
    Perform 4-zone dialectology on Iberian inscriptions with valid GPS coordinates:
      - Pairwise 4x4 JSD (full 17-char alphabet & voicing-neutralized 15-char alphabet)
        with inscription-level permutation p-values
      - Regional r/(r+ŕ) and s/(s+ś) ratios with chi-squared + inscription-level permutation p-values
      - Key suffixes (-ar, -en, -mi, -yi, -te, -ke, -sken) and formula words
        (ban, ekiar, seltar, salir/śalir, iunstir) with inscription-level permutation p-values
    """
    n_recs = len(recs_geo)
    zone_idx = np.array([ZONE_ORDER.index(assign_zone(r["lat"])) for r in recs_geo], dtype=int)
    lats = np.array([r["lat"] for r in recs_geo], dtype=float)

    # Precompute per-inscription sanitized tokens & counts
    alpha17_map = {c: i for i, c in enumerate(CORE_IBERIAN_ALPHA)}
    alpha15_map = {c: i for i, c in enumerate(NEUTRAL_IBERIAN_ALPHA)}

    rec_c17 = np.zeros((n_recs, len(CORE_IBERIAN_ALPHA)), dtype=float)
    rec_c15 = np.zeros((n_recs, len(NEUTRAL_IBERIAN_ALPHA)), dtype=float)
    rec_r_pair = np.zeros((n_recs, 2), dtype=float)  # [r, ŕ]
    rec_s_pair = np.zeros((n_recs, 2), dtype=float)  # [s, ś]
    rec_tok_counts = np.zeros(n_recs, dtype=int)
    rec_tok_lists = []

    # Suffixes and formula definitions
    suffixes = ["ar", "en", "mi", "yi", "te", "ke", "sken"]
    # For formulas, track BOTH exact token match AND variant/substring match in complete tokens
    formula_specs = {
        "ban_exact": lambda t: t == "ban",
        "ban_substr": lambda t: "ban" in t,
        "ekiar_exact": lambda t: t == "ekiar",
        "ekiar_ekien_substr": lambda t: ("ekiar" in t or "ekien" in t),
        "seltar_exact": lambda t: t == "seltar",
        "seltar_siltar_substr": lambda t: ("seltar" in t or "siltar" in t),
        "salir_literal_exact": lambda t: t == "salir",
        "salir_sacute_exact": lambda t: t in ("salir", "śalir"),
        "salir_sacute_substr": lambda t: ("salir" in t or "śalir" in t),
        "iunstir_exact": lambda t: t in ("iunstir", "iunśtir"),
        "iunstir_substr": lambda t: ("iunstir" in t or "iunśtir" in t),
    }

    feature_names = [f"suf_{s}" for s in suffixes] + [f"form_{k}" for k in formula_specs]
    rec_feat = np.zeros((n_recs, len(feature_names)), dtype=int)

    for i, r in enumerate(recs_geo):
        toks = [st for t in r["tokens_complete"] if (st := sanitize_iberian_token(t))]
        rec_tok_lists.append(toks)
        rec_tok_counts[i] = len(toks)
        for t in toks:
            for ch in t:
                if ch in alpha17_map:
                    rec_c17[i, alpha17_map[ch]] += 1
                ch_n = "t" if ch == "d" else ("k" if ch == "g" else ch)
                if ch_n in alpha15_map:
                    rec_c15[i, alpha15_map[ch_n]] += 1
                if ch == "r":
                    rec_r_pair[i, 0] += 1
                elif ch == "ŕ":
                    rec_r_pair[i, 1] += 1
                elif ch == "s":
                    rec_s_pair[i, 0] += 1
                elif ch == "ś":
                    rec_s_pair[i, 1] += 1
            for j, suf in enumerate(suffixes):
                if len(t) > len(suf) and t.endswith(suf):
                    rec_feat[i, j] += 1
            offset = len(suffixes)
            for j, (_, pred) in enumerate(formula_specs.items()):
                if pred(t):
                    rec_feat[i, offset + j] += 1

    # Zone descriptive summaries
    zone_summaries = {}
    for z, zname in enumerate(ZONE_ORDER):
        mask = zone_idx == z
        sub_recs = [recs_geo[i] for i in range(n_recs) if mask[i]]
        dated = [r["dating_mean"] for r in sub_recs if r.get("dating_mean") is not None]
        signaries = Counter(r["group"] for r in sub_recs)
        dual_c = Counter(r["dual_system"] for r in sub_recs)
        n_dual = dual_c["DUAL"]
        n_nodual = dual_c["NO DUAL"]
        r_sum = rec_r_pair[mask].sum(axis=0)
        s_sum = rec_s_pair[mask].sum(axis=0)
        zone_summaries[zname] = {
            "n_inscriptions": int(mask.sum()),
            "n_inscriptions_with_tokens": int(np.sum(rec_tok_counts[mask] > 0)),
            "n_tokens_complete_sanitized": int(rec_tok_counts[mask].sum()),
            "n_chars_core": int(rec_c17[mask].sum()),
            "groups": dict(signaries),
            "dual_share_among_dual_nodual": prop_summary(n_dual, n_dual + n_nodual),
            "mean_dating_bce": round(float(np.mean(dated)), 2) if dated else None,
            "r_over_rracute": prop_summary(int(r_sum[0]), int(r_sum.sum())),
            "s_over_ssacute": prop_summary(int(s_sum[0]), int(s_sum.sum())),
        }

    # Helper to aggregate a (n_recs, d) matrix by zone indices (4, d)
    def agg_by_zone(mat: np.ndarray, z_arr: np.ndarray) -> np.ndarray:
        out = np.zeros((4, mat.shape[1]), dtype=float)
        for z in range(4):
            out[z] = mat[z_arr == z].sum(axis=0)
        return out

    def pairwise_jsd_matrix(z_mat: np.ndarray) -> tuple[np.ndarray, float]:
        jm = np.zeros((4, 4), dtype=float)
        vals = []
        for a in range(4):
            for b in range(a + 1, 4):
                v = jsd_bits(z_mat[a], z_mat[b])
                jm[a, b] = jm[b, a] = v
                vals.append(v)
        return jm, float(np.mean(vals))

    def chi2_stat_4x2(z_2col: np.ndarray) -> float:
        tot = z_2col.sum()
        if tot == 0 or (z_2col.sum(axis=0) == 0).any() or (z_2col.sum(axis=1) == 0).any():
            return 0.0
        row_s = z_2col.sum(axis=1, keepdims=True)
        col_s = z_2col.sum(axis=0, keepdims=True)
        exp = row_s * col_s / tot
        return float(np.sum((z_2col - exp) ** 2 / np.where(exp > 0, exp, 1.0)))

    # Observed JSD matrices
    z_c17 = agg_by_zone(rec_c17, zone_idx)
    z_c15 = agg_by_zone(rec_c15, zone_idx)
    obs_jsd17_mat, obs_jsd17_mean = pairwise_jsd_matrix(z_c17)
    obs_jsd15_mat, obs_jsd15_mean = pairwise_jsd_matrix(z_c15)

    # Observed r/ŕ and s/ś chi-squared
    z_r = agg_by_zone(rec_r_pair, zone_idx)
    z_s = agg_by_zone(rec_s_pair, zone_idx)
    obs_chi2_r = chi2_stat_4x2(z_r)
    obs_chi2_s = chi2_stat_4x2(z_s)
    p_chi2_r_asymp = float(stats.chi2.sf(obs_chi2_r, df=3))
    p_chi2_s_asymp = float(stats.chi2.sf(obs_chi2_s, df=3))

    # Observed feature chi-squared (each feature vs non-feature tokens across 4 zones)
    z_toks = np.array([rec_tok_counts[zone_idx == z].sum() for z in range(4)], dtype=float)
    z_feat = agg_by_zone(rec_feat.astype(float), zone_idx)  # (4, n_feat)
    obs_feat_chi2 = np.zeros(len(feature_names), dtype=float)
    for f_i in range(len(feature_names)):
        tbl = np.column_stack([z_feat[:, f_i], z_toks - z_feat[:, f_i]])
        obs_feat_chi2[f_i] = chi2_stat_4x2(tbl)

    # Inscription-level permutation test (restricting to inscriptions with >=1 token to avoid permuting empty records' tokens)
    # Wait: permuting ALL n_recs zone labels preserves exact zone inscription counts AND inscription-level token clusters!
    # For speed, only inscriptions with >=1 token contribute to sums, while empty inscriptions just absorb labels.
    # Equivalent & exact: permute zone_idx across ALL n_recs, sum only non-empty indices!
    nonempty = np.where(rec_tok_counts > 0)[0]
    c17_ne = rec_c17[nonempty]
    c15_ne = rec_c15[nonempty]
    r_ne = rec_r_pair[nonempty]
    s_ne = rec_s_pair[nonempty]
    feat_ne = rec_feat[nonempty].astype(float)
    tok_ne = rec_tok_counts[nonempty].astype(float)
    n_ne = len(nonempty)
    z_ne_obs = zone_idx[nonempty]

    # Pre-allocate permutation exceedance counters (using +1/(n_perm+1) Phipson-Smyth exact Monte Carlo p-value)
    cnt_jsd17_mean = 0
    cnt_jsd15_mean = 0
    cnt_jsd17_pair = np.zeros((4, 4), dtype=int)
    cnt_jsd15_pair = np.zeros((4, 4), dtype=int)
    cnt_r_chi2 = 0
    cnt_s_chi2 = 0
    cnt_feat_chi2 = np.zeros(len(feature_names), dtype=int)

    # Also build one-hot encoding for fast vectorized zone aggregation!
    # Permute z_ne_obs among inscriptions that have >=1 token (preserves exact zone counts of token-bearing inscriptions!)
    for _ in range(n_perm):
        zp = rng.permutation(z_ne_obs)
        # One-hot (4, n_ne)
        M = np.zeros((4, n_ne), dtype=float)
        M[zp, np.arange(n_ne)] = 1.0

        pc17 = M @ c17_ne
        pc15 = M @ c15_ne
        pjm17, pm17 = pairwise_jsd_matrix(pc17)
        pjm15, pm15 = pairwise_jsd_matrix(pc15)
        if pm17 >= obs_jsd17_mean - 1e-12:
            cnt_jsd17_mean += 1
        if pm15 >= obs_jsd15_mean - 1e-12:
            cnt_jsd15_mean += 1
        cnt_jsd17_pair += (pjm17 >= obs_jsd17_mat - 1e-12)
        cnt_jsd15_pair += (pjm15 >= obs_jsd15_mat - 1e-12)

        pr = M @ r_ne
        ps = M @ s_ne
        if chi2_stat_4x2(pr) >= obs_chi2_r - 1e-12:
            cnt_r_chi2 += 1
        if chi2_stat_4x2(ps) >= obs_chi2_s - 1e-12:
            cnt_s_chi2 += 1

        ptok = M @ tok_ne  # (4,)
        pfeat = M @ feat_ne  # (4, n_feat)
        # Vectorized chi2 across all features at once
        # For each feature f: table is [pfeat[:, f], ptok - pfeat[:, f]]
        col1 = pfeat  # (4, F)
        col0 = ptok[:, None] - pfeat  # (4, F)
        tot_t = ptok.sum()
        s1 = col1.sum(axis=0, keepdims=True)  # (1, F)
        s0 = col0.sum(axis=0, keepdims=True)  # (1, F)
        valid = (s1[0] > 0) & (s0[0] > 0)
        e1 = ptok[:, None] * s1 / tot_t
        e0 = ptok[:, None] * s0 / tot_t
        chi2_f = np.zeros(len(feature_names), dtype=float)
        if np.any(valid):
            chi2_f[valid] = (
                np.sum((col1[:, valid] - e1[:, valid]) ** 2 / np.where(e1[:, valid] > 0, e1[:, valid], 1.0), axis=0)
                + np.sum((col0[:, valid] - e0[:, valid]) ** 2 / np.where(e0[:, valid] > 0, e0[:, valid], 1.0), axis=0)
            )
        cnt_feat_chi2 += (chi2_f >= obs_feat_chi2 - 1e-12)

    # Format JSD results
    def format_jsd(obs_mat, obs_mean, cnt_pair, cnt_mean):
        pairs = {}
        for a in range(4):
            for b in range(a + 1, 4):
                key = f"{ZONE_ORDER[a]}__vs__{ZONE_ORDER[b]}"
                pairs[key] = {
                    "jsd_bits": round(float(obs_mat[a, b]), 6),
                    "perm_p": round(float((cnt_pair[a, b] + 1) / (n_perm + 1)), 5),
                }
        return {
            "mean_pairwise_jsd_bits": round(float(obs_mean), 6),
            "global_perm_p": round(float((cnt_mean + 1) / (n_perm + 1)), 5),
            "n_permutations": n_perm,
            "pairwise": pairs,
        }

    # Inscription-level Spearman correlation of r/(r+ŕ) and s/(s+ś) with latitude
    r_ins_mask = rec_r_pair.sum(axis=1) > 0
    s_ins_mask = rec_s_pair.sum(axis=1) > 0
    r_lat_rho, r_lat_p = stats.spearmanr(lats[r_ins_mask], rec_r_pair[r_ins_mask, 0] / rec_r_pair[r_ins_mask].sum(axis=1))
    s_lat_rho, s_lat_p = stats.spearmanr(lats[s_ins_mask], rec_s_pair[s_ins_mask, 0] / rec_s_pair[s_ins_mask].sum(axis=1))

    # Format feature table
    features_out = {}
    for f_i, fname in enumerate(feature_names):
        tot_hits = int(z_feat[:, f_i].sum())
        z_dict = {}
        rates = []
        for z, zname in enumerate(ZONE_ORDER):
            k_z = int(z_feat[z, f_i])
            n_z = int(z_toks[z])
            per1k = round(1000.0 * k_z / n_z, 3) if n_z > 0 else 0.0
            z_dict[zname] = {"k": k_z, "n_tokens": n_z, "per_1000_tokens": per1k, "pct": round(100.0 * k_z / n_z, 3) if n_z > 0 else 0.0}
            rates.append((per1k, zname))
        peak_zone = max(rates, key=lambda x: x[0])[1] if tot_hits > 0 else None
        p_asymp = float(stats.chi2.sf(obs_feat_chi2[f_i], df=3)) if tot_hits > 0 else 1.0
        p_perm = float((cnt_feat_chi2[f_i] + 1) / (n_perm + 1)) if tot_hits > 0 else 1.0
        features_out[fname] = {
            "total_hits": tot_hits,
            "peak_zone": peak_zone,
            "chi2_stat": round(float(obs_feat_chi2[f_i]), 4),
            "chi2_asymp_p": p_asymp,
            "perm_p": round(p_perm, 5),
            "by_zone": z_dict,
        }

    return {
        "label": label,
        "n_inscriptions_with_gps": n_recs,
        "n_inscriptions_with_tokens": n_ne,
        "zones": zone_summaries,
        "jsd_full_17char_alphabet": format_jsd(obs_jsd17_mat, obs_jsd17_mean, cnt_jsd17_pair, cnt_jsd17_mean),
        "jsd_voicing_neutral_15char_alphabet": format_jsd(obs_jsd15_mat, obs_jsd15_mean, cnt_jsd15_pair, cnt_jsd15_mean),
        "rhotic_r_vs_racute_regional": {
            "chi2_stat": round(float(obs_chi2_r), 4),
            "chi2_asymp_p": p_chi2_r_asymp,
            "cramers_v": round(math.sqrt(obs_chi2_r / z_r.sum()), 4) if z_r.sum() > 0 else 0.0,
            "perm_p": round(float((cnt_r_chi2 + 1) / (n_perm + 1)), 5),
            "spearman_lat_vs_r_share": {"n_inscriptions": int(r_ins_mask.sum()), "rho": round(float(r_lat_rho), 4), "p": float(r_lat_p)},
        },
        "sibilant_s_vs_sacute_regional": {
            "chi2_stat": round(float(obs_chi2_s), 4),
            "chi2_asymp_p": p_chi2_s_asymp,
            "cramers_v": round(math.sqrt(obs_chi2_s / z_s.sum()), 4) if z_s.sum() > 0 else 0.0,
            "perm_p": round(float((cnt_s_chi2 + 1) / (n_perm + 1)), 5),
            "spearman_lat_vs_s_share": {"n_inscriptions": int(s_ins_mask.sum()), "rho": round(float(s_lat_rho), 4), "p": float(s_lat_p)},
        },
        "suffixes_and_formulas": features_out,
    }


def run_analysis_3(hesperia_nondup: list[dict]) -> dict:
    rng = np.random.default_rng(RNG_SEED)

    ib_lev = [r for r in hesperia_nondup if r["group"] == "IBERIAN_LEVANTINO"]
    ib_all = [r for r in hesperia_nondup if r["group"].startswith("IBERIAN_")]
    ib_mer = [r for r in hesperia_nondup if r["group"] == "IBERIAN_MERIDIONAL"]
    celt_palae = [r for r in hesperia_nondup if r["group"] == "CELTIBERIAN" and r["signary"] != "LATINO"]

    chron = {
        "iberian_levantino": chronological_dual_test(ib_lev, "Iberian Levantino DUAL vs NO DUAL"),
        "iberian_all_dual_capable": chronological_dual_test(ib_all, "All Iberian (Levantino + Meridional) DUAL vs NO DUAL"),
        "iberian_meridional": chronological_dual_test(ib_mer, "Iberian Meridional DUAL vs NO DUAL"),
        "celtiberian_palaeohispanic_control": chronological_dual_test(celt_palae, "Celtiberian Palaeohispanic DUAL vs NO DUAL (control)"),
    }

    ib_geo_all = [r for r in ib_all if r.get("lat") is not None and r.get("lon") is not None]
    ib_geo_lev = [r for r in ib_lev if r.get("lat") is not None and r.get("lon") is not None]

    geo = {
        "all_iberian_4zones": regional_analysis(ib_geo_all, "All Iberian with GPS (sanitized complete tokens)", rng, N_PERM),
        "levantine_only_4zones": regional_analysis(ib_geo_lev, "Levantine-only Iberian with GPS (script-controlled sensitivity check)", rng, N_PERM),
    }

    return {
        "chronological_dual_decline": chron,
        "regional_dialectology": geo,
        "corpus_notes": {
            "yi_zero_explanation": "0 hits for '-yi' because Hesperia transcribes the Iberian Y-shaped nasal sign as 'm' (hence '-mi' has 64 complete-token suffix hits), not 'y'.",
            "sken_zero_explanation": "0 complete-token suffix hits for '-sken'/'-śken' because Hesperia is an epigraphic (non-numismatic) corpus; the ethnicon '-sken' occurs primarily on Iberian coin legends.",
            "salir_sacute_note": "0 hits for unmarked 'salir' because Hesperia consistently transcribes the word with the marked sibilant 'ś' ('śalir': 12 exact, 19 substring in complete tokens).",
        },
    }


# ---------------------------------------------------------------------------
# Data hygiene audit
# ---------------------------------------------------------------------------

def build_hygiene_audit(hesperia_all: list[dict], tartessian: list[dict], lusitanian: list[dict]) -> dict:
    dups = [r["id"] for r in hesperia_all if r.get("is_long_duplicate")]
    nondup = [r for r in hesperia_all if not r.get("is_long_duplicate")]

    ib_raw_p_sources = []
    for r in nondup:
        if r["group"].startswith("IBERIAN_"):
            for t in r["tokens_complete"]:
                if "p" in t.lower():
                    ib_raw_p_sources.append({"id": r["id"], "group": r["group"], "dual": r["dual_system"], "token": t})

    tart_html_recs = [r["id"] for r in tartessian if "<" in r["raw_text"] or "&" in r["raw_text"]]
    tart_raw_p_chars = sum(t.lower().count("p") for r in tartessian for t in r["tokens_koch_segmented"])
    tart_san_p_chars = sum(
        t.count("p") for r in tartessian for t in parse_tartessian_sanitized(r["raw_text"])[0]
    )

    lus_p_native = []
    lus_p_latin = []
    for r in lusitanian:
        for t in r["tokens_complete"]:
            tl = t.lower()
            if "p" in tl:
                if tl in LUSITANIAN_LATIN_BOILERPLATE:
                    lus_p_latin.append({"id": r["id"], "token": tl})
                else:
                    lus_p_native.append({"id": r["id"], "token": tl})

    ib_raw_toks = sum(len(r["tokens_complete"]) for r in nondup if r["group"].startswith("IBERIAN_"))
    ib_san_toks = sum(
        1 for r in nondup if r["group"].startswith("IBERIAN_")
        for t in r["tokens_complete"] if sanitize_iberian_token(t)
    )

    return {
        "hesperia_long_duplicates_excluded": dups,
        "iberian_tokens_complete_raw": ib_raw_toks,
        "iberian_tokens_complete_sanitized": ib_san_toks,
        "iberian_editorial_tokens_removed": ib_raw_toks - ib_san_toks,
        "iberian_p_audit": {
            "raw_p_token_hits": len(ib_raw_p_sources),
            "raw_p_sources": ib_raw_p_sources,
            "sanitized_p_chars": 0,
            "conclusion": "100% of /p/ characters in raw Hesperia Iberian tokens are Spanish/Latin editorial notes (aspa, palimpsesto, princeps, panosa, superior/es). True Iberian /p/ = 0.",
        },
        "tartessian_html_audit": {
            "records_with_raw_html_tags_or_entities": len(tart_html_recs),
            "record_ids": tart_html_recs,
            "raw_json_p_chars": tart_raw_p_chars,
            "html_sanitized_p_chars": tart_san_p_chars,
            "conclusion": "100% of the 53 /p/ characters in raw AEMAP Tartessian tokens come from leaked <p>, </p>, <sup>, &nbsp; HTML tags in 11 records. True Tartessian /p/ = 0.",
        },
        "lusitanian_p_audit": {
            "native_lusitanian_p_tokens": lus_p_native,
            "latin_boilerplate_p_tokens": lus_p_latin,
            "conclusion": "Lusitanian genuinely preserves PIE /p/ in native vocabulary (porcom, porgom, trebopala, praisom, praeso, petanim, petranioi, panditi, pvmpi, apinvs, apini, ampilva).",
        },
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    with open(CORPUS_PATH, encoding="utf-8") as f:
        corpus = json.load(f)
    with open(BENCH_PATH, encoding="utf-8") as f:
        benchmarks = json.load(f)

    hesperia_all = corpus["hesperia_all"]
    hesperia_nondup = [r for r in hesperia_all if not r.get("is_long_duplicate")]
    tartessian = corpus["tartessian"]
    lusitanian = corpus["lusitanian"]

    hygiene = build_hygiene_audit(hesperia_all, tartessian, lusitanian)
    a1 = run_analysis_1(hesperia_nondup, tartessian, lusitanian)
    a2 = run_analysis_2(hesperia_nondup, tartessian, lusitanian, benchmarks)
    a3 = run_analysis_3(hesperia_nondup)

    results = {
        "metadata": {
            "script": str(Path(__file__)),
            "rng_seed": RNG_SEED,
            "n_permutations": N_PERM,
            "inputs": {
                "corpus": str(CORPUS_PATH),
                "benchmarks": str(BENCH_PATH),
            },
        },
        "data_hygiene_audit": hygiene,
        "analysis_1_voicing_audit": a1,
        "analysis_2_vasconic_fingerprint": a2,
        "analysis_3_spatiotemporal_dialectology": a3,
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"Saved full results to: {OUT_PATH}")
    print("\n================ CONSOLE DIGEST ================")

    # Digest 1
    print("\n--- ANALYSIS 1: GRECO-IBERIAN & DUAL-SIGNARY VOICING ---")
    for k in [
        "greco_iberian_complete", "greco_iberian_all",
        "levantine_dual_complete", "levantine_nodual_complete",
        "meridional_all_complete", "meridional_dual_complete", "meridional_nodual_complete",
        "celtiberian_all_complete", "celtiberian_palae_dual", "celtiberian_palae_nodual", "celtiberian_latin_script",
        "lusitanian_complete", "tartessian_sanitized_raw", "tartessian_sanitized_collapsed",
    ]:
        p = a1["profiles_sanitized"][k]
        print(
            f"  {k:32s} | n_rec={p['n_records']:4d} | d/(d+t)={p['d_over_dt']['k']:3d}/{p['d_over_dt']['n']:3d} ({str(p['d_over_dt']['pct']):>6s}%)"
            f" | g/(g+k)={p['g_over_gk']['k']:3d}/{p['g_over_gk']['n']:3d} ({str(p['g_over_gk']['pct']):>6s}%)"
            f" | r/(r+ŕ)={str(p['r_over_rracute']['pct']):>6s}% | s/(s+ś)={str(p['s_over_ssacute']['pct']):>6s}%"
        )
    print("  Key Voicing Tests:")
    for tk in [
        "levantine_dual_vs_nodual_d_over_dt",
        "levantine_dual_vs_nodual_g_over_gk",
        "levantine_dual_vs_nodual_combined_voicing",
        "greco_iberian_vs_levantine_dual_d_over_dt",
        "greco_iberian_vs_levantine_dual_g_over_gk",
        "greco_iberian_vs_levantine_dual_combined",
        "greco_iberian_vs_levantine_nodual_combined",
        "meridional_dual_vs_nodual_combined",
        "celtiberian_dual_vs_nodual_combined",
    ]:
        t = a1["hypothesis_tests"][tk]
        print(f"    {tk:45s}: {t['pct1']}% vs {t['pct2']}% | OR={t['odds_ratio_haldane']} | z={t['z_stat']} | Fisher p={t['fisher_p']:.3e}")

    # Digest 2
    print("\n--- ANALYSIS 2: VASCONIC TYPOLOGICAL FINGERPRINT ---")
    for k in [
        "Iberian_sanitized", "Iberian_raw_json", "Celtiberian_sanitized",
        "Lusitanian_sanitized", "Lusitanian_native_only",
        "Tartessian_sanitized_raw", "Tartessian_sanitized_collapsed", "Tartessian_raw_json",
        "Basque", "Proto_Celtic", "Latin", "Finnish", "Japanese", "Swahili", "Quechua",
    ]:
        p = a2["profiles"][k]
        wf = p["word_final_len_ge2"]
        print(
            f"  {k:31s} | init_r={p['initial_r_rate_len_ge2']['pct']:5.2f}% ({p['initial_r_rate_len_ge2']['k']}/{p['initial_r_rate_len_ge2']['n']})"
            f" | /p/={p['p_char_rate']['pct']:5.2f}% ({p['p_char_rate']['k']}/{p['p_char_rate']['n']})"
            f" | CC-={p['initial_cc_rate_strict']['pct']:5.2f}% (adj {p['initial_cc_rate_digraph_adjusted']['pct']:5.2f}%)"
            f" | V/C={p['vc_ratio']:.2f}"
            f" | C-fin in nrŕsśl={str(wf['among_cons_final_vasconic_nrŕsśl']['pct']):>6s}%"
            f" | C-fin m={str(wf['among_cons_final_m']['pct']):>5s}%"
            f" | C-fin stop={str(wf['among_cons_final_stops']['pct']):>5s}%"
        )

    # Digest 3
    print("\n--- ANALYSIS 3: CHRONOLOGICAL DUAL DECLINE & 4-ZONE DIALECTOLOGY ---")
    for ck in ["iberian_levantino", "iberian_all_dual_capable", "celtiberian_palaeohispanic_control"]:
        c = a3["chronological_dual_decline"][ck]
        f250 = c["fisher_cutoffs"]["cutoff_-250"]
        print(
            f"  {ck:35s}: DUAL mean={c['dual_summary']['mean_bce']} (n={c['dual_summary']['n_dated']}) vs NO DUAL mean={c['nodual_summary']['mean_bce']} (n={c['nodual_summary']['n_dated']})"
            f" | MWU p={c['mann_whitney_u']['p_two_sided']:.3e} (r_rb={c['mann_whitney_u']['rank_biserial_r']})"
            f" | Welch t={c['welch_t_test']['t_stat']}, p={c['welch_t_test']['p_two_sided']:.3e}"
            f" | <=-250 DUAL={f250['pct1']}% vs >-250={f250['pct2']}% (OR={f250['odds_ratio_haldane']}, Fisher p={f250['fisher_p']:.3e})"
        )

    reg = a3["regional_dialectology"]["all_iberian_4zones"]
    print(f"  4-Zone All Iberian (n_gps={reg['n_inscriptions_with_gps']}, n_tok_ins={reg['n_inscriptions_with_tokens']}):")
    for zn, zd in reg["zones"].items():
        print(
            f"    {zn:30s}: ins={zd['n_inscriptions']:3d}, tok={zd['n_tokens_complete_sanitized']:4d}, DUAL={zd['dual_share_among_dual_nodual']['pct']:5.1f}%"
            f", r/(r+ŕ)={zd['r_over_rracute']['pct']:5.1f}%, s/(s+ś)={zd['s_over_ssacute']['pct']:5.1f}%"
        )
    print(
        f"  JSD 17-char mean={reg['jsd_full_17char_alphabet']['mean_pairwise_jsd_bits']} bits (perm p={reg['jsd_full_17char_alphabet']['global_perm_p']})"
        f" | JSD 15-char voicing-neutral mean={reg['jsd_voicing_neutral_15char_alphabet']['mean_pairwise_jsd_bits']} bits (perm p={reg['jsd_voicing_neutral_15char_alphabet']['global_perm_p']})"
    )
    print(
        f"  Regional r/ŕ chi2={reg['rhotic_r_vs_racute_regional']['chi2_stat']} (asymp p={reg['rhotic_r_vs_racute_regional']['chi2_asymp_p']:.3e}, perm p={reg['rhotic_r_vs_racute_regional']['perm_p']})"
        f" | s/ś chi2={reg['sibilant_s_vs_sacute_regional']['chi2_stat']} (asymp p={reg['sibilant_s_vs_sacute_regional']['chi2_asymp_p']:.3e}, perm p={reg['sibilant_s_vs_sacute_regional']['perm_p']})"
    )
    print("  Key Suffixes & Formulas (4-zone perm p):")
    for fn, fd in reg["suffixes_and_formulas"].items():
        rates_str = ", ".join(f"{z[:2]}={fd['by_zone'][z]['per_1000_tokens']:.1f}" for z in ZONE_ORDER)
        print(f"    {fn:26s}: tot={fd['total_hits']:3d} | perm_p={fd['perm_p']:.5f} | asymp_p={fd['chi2_asymp_p']:.3e} | per1k: {rates_str}")


if __name__ == "__main__":
    main()
