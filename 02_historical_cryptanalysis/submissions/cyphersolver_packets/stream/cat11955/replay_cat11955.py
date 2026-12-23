#!/usr/bin/env python3
"""Deterministic stdlib-only statistical & classical-sweep replay for cat11955.

CEHM-Carso, Fondo CDLIV (Coleccion Jose Y. Limantour),
CDLIV.Copiadores.Ministro-I.2.Libro6.166 (Ficha No. 252,050),
18 January 1894, Limantour -> Ventura Barrera, Chihuahua.

Verdict: TRAFFIC_CARD_ONLY (no plaintext recovered).
"""
from __future__ import annotations

import json
import math
import random
from collections import Counter

A26 = "abcdefghijklmnopqrstuvwxyz"
A27 = "abcdefghijklmnñopqrstuvwxyz"

RAW_TOKENS = [
    "oñqsboeten",
    "eqme",
    "bjtbntp",
    "vpqtejed",
    "qbfpáejp",
    "rueoev",
    "bopgq",
    "ejpogbu",
    "ápjeqpo",
]

# Standard modern Spanish relative letter frequencies (a-z).
ES_FREQ_RAW = {
    "a": 0.1253, "b": 0.0142, "c": 0.0468, "d": 0.0586, "e": 0.1368,
    "f": 0.0069, "g": 0.0101, "h": 0.0070, "i": 0.0625, "j": 0.0044,
    "k": 0.0002, "l": 0.0497, "m": 0.0315, "n": 0.0671, "o": 0.0868,
    "p": 0.0251, "q": 0.0088, "r": 0.0687, "s": 0.0798, "t": 0.0463,
    "u": 0.0393, "v": 0.0090, "w": 0.0001, "x": 0.0022, "y": 0.0090,
    "z": 0.0052,
}
_ES_SUM = sum(ES_FREQ_RAW.values())
ES_P = [ES_FREQ_RAW[c] / _ES_SUM for c in A26]

# Approximate Spanish word-final letter distribution.
ES_END = {
    "a": 0.17, "e": 0.16, "o": 0.12, "s": 0.18, "n": 0.10, "r": 0.08,
    "l": 0.06, "d": 0.05, "z": 0.02, "i": 0.01, "y": 0.03, "u": 0.005,
    "t": 0.002, "c": 0.002, "m": 0.002, "p": 0.001, "v": 0.001,
    "b": 0.001, "f": 0.001, "g": 0.001, "h": 0.001, "j": 0.001,
    "k": 0.0005, "q": 0.0005, "w": 0.0005, "x": 0.0005,
}
_END_KEYS = list(ES_END.keys())
_END_WEIGHTS = list(ES_END.values())


def norm26_token(tok: str) -> str:
    return tok.replace("á", "a").replace("ñ", "n")


def calc_ic(counts: Counter[str] | Counter[int]) -> float:
    n = sum(counts.values())
    if n < 2:
        return 0.0
    return sum(v * (v - 1) for v in counts.values()) / (n * (n - 1))


def chi2_vs_es(seq: list[int]) -> float:
    c = Counter(seq)
    n = len(seq)
    return sum(((c[i] - n * ES_P[i]) ** 2) / (n * ES_P[i]) for i in range(26))


def max_missing_gap(present: set[int]) -> int:
    flags = [i not in present for i in range(26)] * 2
    best = cur = 0
    for f in flags:
        if f:
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 0
    return min(26, best)


def run_stats() -> dict:
    raw_stream = "".join(RAW_TOKENS)
    norm_tokens = [norm26_token(t) for t in RAW_TOKENS]
    norm_stream = "".join(norm_tokens)
    ct_idx = [ord(c) - 97 for c in norm_stream]
    n = len(ct_idx)

    cnt_raw = Counter(raw_stream)
    cnt_norm = Counter(norm_stream)
    ic_raw = calc_ic(cnt_raw)
    ic_norm = calc_ic(cnt_norm)

    missing_raw_az = "".join(c for c in A26 if c not in cnt_raw)
    missing_norm26 = "".join(c for c in A26 if c not in cnt_norm)
    gap = max_missing_gap(set(ct_idx))

    # All 26 Caesar shifts chi2 vs Spanish
    caesar_chi2 = []
    for s in range(26):
        dec = [(c - s) % 26 for c in ct_idx]
        caesar_chi2.append((chi2_vs_es(dec), s, "".join(A26[x] for x in dec)))
    caesar_chi2.sort(key=lambda x: x[0])

    # Shift -1 detailed residuals
    s1 = [(c - 1) % 26 for c in ct_idx]
    cs1 = Counter(s1)
    residuals = {}
    for i, ch in enumerate(A26):
        obs = cs1[i]
        exp = n * ES_P[i]
        contrib = ((obs - exp) ** 2) / exp
        if obs > 0 or exp >= 2.0:
            residuals[ch] = {
                "ct_char": A26[(i + 1) % 26],
                "obs": obs,
                "exp": round(exp, 2),
                "diff": round(obs - exp, 2),
                "chi2": round(contrib, 2),
            }

    # Sum conservation around anomalous bins (d,e,f) and (p,q,r)
    sum_def_obs = cs1[3] + cs1[4] + cs1[5]
    sum_def_exp = round(n * (ES_P[3] + ES_P[4] + ES_P[5]), 2)
    sum_pqr_obs = cs1[15] + cs1[16] + cs1[17]
    sum_pqr_exp = round(n * (ES_P[15] + ES_P[16] + ES_P[17]), 2)
    excluded_bins = (3, 4, 5, 15, 16, 17, 25)  # {d,e,f} U {p,q,r} U {z}
    other_present = [i for i in range(26) if i not in excluded_bins and cs1[i] > 0]
    other_chi2 = sum(
        ((cs1[i] - n * ES_P[i]) ** 2) / (n * ES_P[i])
        for i in other_present
    )

    # Slice Caesar consistency (chi2 vs ES)
    slices = {
        "even": ct_idx[0::2],
        "odd": ct_idx[1::2],
        "line1": [ord(c) - 97 for t in norm_tokens[:4] for c in t],
        "line2": [ord(c) - 97 for t in norm_tokens[4:] for c in t],
    }
    slice_best_shift = {}
    for name, seq in slices.items():
        best_chi, best_s = min((chi2_vs_es([(c - s) % 26 for c in seq]), s) for s in range(26))
        slice_best_shift[name] = {"best_shift_minus": best_s, "chi2": round(best_chi, 2)}

    # Word-final distribution test under shift -1 vs 0 vs -2
    s1_words = ["".join(A26[(ord(c) - 97 - 1) % 26] for c in t) for t in norm_tokens]
    s1_ends = [w[-1] for w in s1_words]
    s0_ends = [t[-1] for t in norm_tokens]
    s2_ends = [A26[(ord(t[-1]) - 97 - 2) % 26] for t in norm_tokens]
    s1_end_avg_logp = sum(math.log(ES_END[c]) for c in s1_ends) / len(s1_ends)
    s0_end_avg_logp = sum(math.log(ES_END[c]) for c in s0_ends) / len(s0_ends)
    s2_end_avg_logp = sum(math.log(ES_END[c]) for c in s2_ends) / len(s2_ends)
    es_end_expected_logp = sum(p * math.log(p) for p in ES_END.values())

    # Vowel runs under shift -1: track BOTH literal (á->z as C) and preserved-accent (á as V)
    vowels = set("aeiou")
    vowel_profiles = {}
    max_vrun_s1_literal = 0
    max_vrun_s1_preserve_aacute = 0
    zero_vowel_words_s1 = []
    for raw_t, s1_w in zip(RAW_TOKENS, s1_words):
        mask_lit = "".join("V" if sc in vowels else "C" for sc in s1_w)
        mask_pres = "".join("V" if (sc in vowels or rc == "á") else "C" for rc, sc in zip(raw_t, s1_w))
        vowel_profiles[raw_t] = {"s1": s1_w, "mask_literal": mask_lit, "mask_preserve_aacute": mask_pres}
        if "V" not in mask_lit:
            zero_vowel_words_s1.append(raw_t)
        for mask, is_lit in ((mask_lit, True), (mask_pres, False)):
            cur = 0
            for m in mask:
                if m == "V":
                    cur += 1
                    if is_lit:
                        max_vrun_s1_literal = max(max_vrun_s1_literal, cur)
                    else:
                        max_vrun_s1_preserve_aacute = max(max_vrun_s1_preserve_aacute, cur)
                else:
                    cur = 0

    # Kasiski repeated n-grams (norm26)
    kasiski = {}
    for k in (4, 3, 2):
        pos: dict[str, list[int]] = {}
        for i in range(n - k + 1):
            g = norm_stream[i : i + k]
            pos.setdefault(g, []).append(i)
        kasiski[f"{k}gram"] = {
            g: {"positions": ps, "diffs": [ps[j + 1] - ps[j] for j in range(len(ps) - 1)]}
            for g, ps in sorted(pos.items())
            if len(ps) > 1
        }

    # Affine best chi2 check (all 312 valid pairs)
    affine_best = (1e9, 1, 0, "")
    for a in range(1, 26):
        if math.gcd(a, 26) != 1:
            continue
        ainv = pow(a, -1, 26)
        for b in range(26):
            dec = [(ainv * (c - b)) % 26 for c in ct_idx]
            ch = chi2_vs_es(dec)
            if ch < affine_best[0]:
                affine_best = (ch, a, b, "".join(A26[x] for x in dec))

    # Deterministic Monte Carlo calibration (seed=1984, 20k IC/gap, 5k chi2, 20k word-finals)
    rng = random.Random(1984)
    n_mc = 20000
    n_chi = 5000
    obs_chi_s1 = round(caesar_chi2[0][0], 1)
    es_ic_le = 0
    es_ic_sum = 0.0
    es_uniq_sum = 0
    es_uniq_eq18 = 0
    unif_ic_ge = 0
    unif_ic_sum = 0.0
    gap_ge4_mono = 0
    gap_ge4_es_s1 = 0
    mono_min_chi_le = 0
    es_true_chi_le = 0
    unif_chi_le = 0
    es_def_weird = 0

    for i in range(n_mc):
        samp = rng.choices(range(26), weights=ES_P, k=n)
        cs = Counter(samp)
        ic_s = calc_ic(cs)
        es_ic_sum += ic_s
        if ic_s <= ic_norm:
            es_ic_le += 1
        es_uniq_sum += len(cs)
        if len(cs) == len(cnt_norm):
            es_uniq_eq18 += 1
        if cs[3] >= 9 and cs[4] <= 1 and cs[15] >= 6:
            es_def_weird += 1

        perm = list(range(26))
        rng.shuffle(perm)
        msamp = [perm[c] for c in samp]
        if max_missing_gap(set(msamp)) >= gap:
            gap_ge4_mono += 1
        if max_missing_gap({(c + 1) % 26 for c in samp}) >= gap:
            gap_ge4_es_s1 += 1

        usamp = rng.choices(range(26), k=n)
        cu = Counter(usamp)
        ic_u = calc_ic(cu)
        unif_ic_sum += ic_u
        if ic_u >= ic_norm:
            unif_ic_ge += 1

        if i < n_chi:
            cms = Counter(msamp)
            mchi = min(
                sum(((cms[(j + sh) % 26] - n * ES_P[j]) ** 2) / (n * ES_P[j]) for j in range(26))
                for sh in range(26)
            )
            if mchi <= obs_chi_s1:
                mono_min_chi_le += 1
            if chi2_vs_es(samp) <= obs_chi_s1:
                es_true_chi_le += 1
            if chi2_vs_es(usamp) <= obs_chi_s1:
                unif_chi_le += 1

    # Word-final Monte Carlo (seed=99, 20k)
    rng_end = random.Random(99)
    end_le = 0
    for _ in range(20000):
        esamp = rng_end.choices(_END_KEYS, weights=_END_WEIGHTS, k=len(s1_ends))
        lp = sum(math.log(ES_END[c]) for c in esamp) / len(s1_ends)
        if lp <= s1_end_avg_logp:
            end_le += 1

    return {
        "n_tokens": len(RAW_TOKENS),
        "n_chars": n,
        "unique_raw": len(cnt_raw),
        "unique_norm26": len(cnt_norm),
        "ic_raw": round(ic_raw, 6),
        "ic_norm26": round(ic_norm, 6),
        "missing_raw_az": missing_raw_az,
        "missing_norm26": missing_norm26,
        "max_missing_gap_norm26": gap,
        "raw_counts": dict(cnt_raw.most_common()),
        "caesar_top3_chi2": [
            {"shift_minus": s, "chi2": round(ch, 2), "preview": txt[:30]}
            for ch, s, txt in caesar_chi2[:3]
        ],
        "affine_best_chi2": {
            "a": affine_best[1],
            "b": affine_best[2],
            "chi2": round(affine_best[0], 2),
        },
        "shift_m1_tokens": s1_words,
        "shift_m1_residuals": residuals,
        "sum_conservation": {
            "def_obs": sum_def_obs,
            "def_exp": sum_def_exp,
            "pqr_obs": sum_pqr_obs,
            "pqr_exp": sum_pqr_exp,
            "excluded_bins": ["d", "e", "f", "p", "q", "r", "z"],
            "other_present_count": len(other_present),
            "other_present_chi2_sum": round(other_chi2, 2),
        },
        "slice_caesar_peaks": slice_best_shift,
        "word_final_test": {
            "s1_ends": s1_ends,
            "s0_ends": s0_ends,
            "s2_ends": s2_ends,
            "s1_avg_logp": round(s1_end_avg_logp, 3),
            "s0_avg_logp": round(s0_end_avg_logp, 3),
            "s2_avg_logp": round(s2_end_avg_logp, 3),
            "es_expected_avg_logp": round(es_end_expected_logp, 3),
            "mc_es_end_le_s1": end_le,
            "mc_es_end_trials": 20000,
        },
        "vowel_check_s1": {
            "max_vowel_run_s1_literal": max_vrun_s1_literal,
            "max_vowel_run_s1_preserve_aacute": max_vrun_s1_preserve_aacute,
            "zero_vowel_words_s1": zero_vowel_words_s1,
            "profiles": vowel_profiles,
        },
        "kasiski_norm26": kasiski,
        "monte_carlo_seed1984": {
            "trials_ic_gap": n_mc,
            "trials_chi2": n_chi,
            "obs_chi_s1": obs_chi_s1,
            "es_ic_mean": round(es_ic_sum / n_mc, 5),
            "es_p_ic_le_obs": round(es_ic_le / n_mc, 4),
            "es_unique_mean": round(es_uniq_sum / n_mc, 2),
            "es_p_unique_eq_obs": round(es_uniq_eq18 / n_mc, 4),
            "unif_ic_mean": round(unif_ic_sum / n_mc, 5),
            "unif_p_ic_ge_obs": round(unif_ic_ge / n_mc, 4),
            "random_mono_p_gap_ge4": round(gap_ge4_mono / n_mc, 4),
            "es_s1_p_gap_ge4": round(gap_ge4_es_s1 / n_mc, 4),
            "random_mono_min_chi_le_obs": f"{mono_min_chi_le}/{n_chi}",
            "random_mono_p_min_chi_le_obs": round(mono_min_chi_le / n_chi, 5),
            "es_true_chi_le_obs": f"{es_true_chi_le}/{n_chi}",
            "es_true_p_chi_le_obs": round(es_true_chi_le / n_chi, 5),
            "unif_chi_le_obs": f"{unif_chi_le}/{n_chi}",
            "es_def_weird_count": f"{es_def_weird}/{n_mc}",
        },
    }


def main() -> None:
    print(json.dumps(run_stats(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
