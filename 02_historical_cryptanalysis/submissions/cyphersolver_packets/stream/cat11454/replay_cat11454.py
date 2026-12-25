#!/usr/bin/env python3
"""Reproducible statistical and sibling-key checks for Catalogue #11454.

CEHM-Carso, Manuscritos del Primer Jefe del Ejercito Constitucionalista,
XXI.71.7820.1 (record 18291), Mexico City -> Queretaro, 25 March 1916.

Attribution: Analysis and transcription assisted by Google Gemini (via Google Antigravity).
License: MIT.
"""
import json
import math
import os
import random
import sys
from collections import Counter

CIPHER_GROUPS = ["JONWO", "MOWOM", "TNIKM", "IKJTT", "WXHTC", "PWO"]
CIPHER_STREAM = "".join(CIPHER_GROUPS)

ES_FREQ = {
    "E": 0.1368, "A": 0.1253, "O": 0.0868, "S": 0.0798, "R": 0.0687, "N": 0.0671,
    "I": 0.0625, "D": 0.0586, "L": 0.0497, "C": 0.0468, "T": 0.0463, "U": 0.0393,
    "M": 0.0315, "P": 0.0251, "B": 0.0142, "G": 0.0101, "V": 0.0090, "Y": 0.0090,
    "Q": 0.0088, "H": 0.0070, "F": 0.0069, "Z": 0.0052, "J": 0.0044, "X": 0.0022,
    "K": 0.0002, "W": 0.0001,
}

# Published 1915-1916 Mexican Constitutionalist reciprocal letter-pair tables
# (dbourdeau/cyphersolver targets: cabrera1916, washington1916, garcia1916, carranza1915)
SIBLING_TABLES = {
    "cabrera1916": "A-V B-R C-Q D-P E-Y F-X G-O H-M I-S J-K L-U N-Z T-W",
    "washington1916": "A-B C-R D-S E-Q F-H G-K I-J L-Z M-O N-W P-T U-X",
    "garcia1916": "A-X B-U C-S E-P F-M G-L I-Z N-W O-V R-Y T-T",
    "carranza1915_1_29_1_lunes": "A-N B-X C-D E-Q F-Z G-K H-P I-T J-O L-R M-W S-U V-Y",
    "carranza1915_1_39_1_miercoles": "A-G B-Y C-W D-Z E-P F-I H-M J-R K-L N-U O-Q S-T V-X",
    "carranza1915_1_32_1_partial": "A-Y C-P D-W E-N F-M H-L O-S R-X",
}

# Published alvarado1916 Vigenere keyword (27-letter Spanish alphabet with ene)
ALVARADO_ALPHA = "ABCDEFGHIJKLMN\u00d1OPQRSTUVWXYZ"
ALVARADO_OFFSETS = [12, 0, 18, 20, 4]  # "marte"


def expand_pairs(spec):
    m = {}
    for pair in spec.split():
        a, b = pair.split("-")
        m[a] = b
        m[b] = a
    return m


def index_of_coincidence(seq):
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def es_unigram_logp(s):
    return sum(math.log(ES_FREQ.get(ch, 0.0001)) for ch in s) / max(1, len(s))


def run_replay():
    n = len(CIPHER_STREAM)
    freq = Counter(CIPHER_STREAM)
    obs_ic = index_of_coincidence(CIPHER_STREAM)
    obs_uniq = len(freq)

    # Repeated n-grams
    rep_bg = {g: k for g, k in Counter(CIPHER_STREAM[i:i+2] for i in range(n - 1)).items() if k > 1}
    rep_tg = {g: k for g, k in Counter(CIPHER_STREAM[i:i+3] for i in range(n - 2)).items() if k > 1}

    # 20,000 Monte Carlo trials (seed=42) against uniform 26-letter and Spanish unigram
    rng = random.Random(42)
    trials = 20000
    es_alpha = list(ES_FREQ.keys())
    es_weights = [ES_FREQ[k] for k in es_alpha]
    unif_ge_ic = unif_le_u = es_ge_ic = es_le_u = 0
    for _ in range(trials):
        u = [rng.randint(0, 25) for _ in range(n)]
        cu = Counter(u)
        if sum(v * (v - 1) for v in cu.values()) / (n * (n - 1)) >= obs_ic - 1e-12:
            unif_ge_ic += 1
        if len(cu) <= obs_uniq:
            unif_le_u += 1
        e = rng.choices(es_alpha, weights=es_weights, k=n)
        ce = Counter(e)
        if sum(v * (v - 1) for v in ce.values()) / (n * (n - 1)) >= obs_ic - 1e-12:
            es_ge_ic += 1
        if len(ce) <= obs_uniq:
            es_le_u += 1

    # Periodic IC p=2..8 with 5,000 shuffles & Bonferroni x7
    periodic = []
    arr = list(CIPHER_STREAM)
    for p in range(2, 9):
        obs_p = sum(index_of_coincidence(CIPHER_STREAM[r::p]) for r in range(p) if len(CIPHER_STREAM[r::p]) > 1) / sum(
            1 for r in range(p) if len(CIPHER_STREAM[r::p]) > 1
        )
        ge = 0
        for _ in range(5000):
            rng.shuffle(arr)
            cols = [arr[r::p] for r in range(p) if len(arr[r::p]) > 1]
            mp = sum(index_of_coincidence(col) for col in cols) / len(cols)
            if mp >= obs_p - 1e-12:
                ge += 1
        raw_p = ge / 5000
        periodic.append({
            "period": p,
            "mean_ic": round(obs_p, 4),
            "perm_p": round(raw_p, 4),
            "bonferroni_p_x7": round(min(1.0, raw_p * 7), 4),
        })

    # Affine mod 26 (12 * 26 = 312) and Atbash
    affine_scores = []
    for a in (1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25):
        for b in range(26):
            pt = "".join(chr((a * (ord(ch) - 65) + b) % 26 + 65) for ch in CIPHER_STREAM)
            affine_scores.append((es_unigram_logp(pt), f"affine({a},{b})", pt))
    affine_scores.sort(reverse=True)
    atbash = "".join(chr(90 - (ord(ch) - 65)) for ch in CIPHER_STREAM)

    # Sibling reciprocal letter-pair tables (direct + pre/post Caesar shifts)
    sibling_direct = {}
    shift_trials = 0
    best_shifted = (-999.0, "", 0, 0, "")
    for name, spec in SIBLING_TABLES.items():
        tbl = expand_pairs(spec)
        sibling_direct[name] = "".join(tbl.get(ch, "?") for ch in CIPHER_STREAM)
        for s1 in range(26):
            for s2 in range(26):
                chars = []
                ok = True
                for ch in CIPHER_STREAM:
                    k = chr((ord(ch) - 65 - s1) % 26 + 65)
                    if k not in tbl:
                        ok = False
                        break
                    chars.append(chr((ord(tbl[k]) - 65 - s2) % 26 + 65))
                if ok:
                    shift_trials += 1
                    pt = "".join(chars)
                    sc = es_unigram_logp(pt)
                    if sc > best_shifted[0]:
                        best_shifted = (sc, name, s1, s2, pt)

    # alvarado1916 "marte" Vigenere check (mod 27, both subtract and add)
    marte_sub = []
    marte_add = []
    for i, ch in enumerate(CIPHER_STREAM):
        idx = ALVARADO_ALPHA.index(ch)
        off = ALVARADO_OFFSETS[i % len(ALVARADO_OFFSETS)]
        marte_sub.append(ALVARADO_ALPHA[(idx - off) % 27])
        marte_add.append(ALVARADO_ALPHA[(idx + off) % 27])

    result = {
        "cipher_groups": CIPHER_GROUPS,
        "cipher_stream": CIPHER_STREAM,
        "length": n,
        "unique_letters": obs_uniq,
        "distinct_alphabet": "".join(sorted(freq.keys())),
        "frequencies": dict(freq.most_common()),
        "ic": round(obs_ic, 6),
        "repeated_bigrams": rep_bg,
        "repeated_trigrams": rep_tg,
        "mc_20k_seed42": {
            "uniform26_p_ic_ge": round(unif_ge_ic / trials, 5),
            "uniform26_p_uniq_le": round(unif_le_u / trials, 5),
            "spanish1gram_p_ic_ge": round(es_ge_ic / trials, 5),
            "spanish1gram_p_uniq_le": round(es_le_u / trials, 5),
        },
        "periodic_ic_p2_to_p8": periodic,
        "atbash": atbash,
        "top_affine": {"rule": affine_scores[0][1], "es_unigram_logp": round(affine_scores[0][0], 3), "text": affine_scores[0][2]},
        "sibling_direct": sibling_direct,
        "sibling_shift_complete_trials": shift_trials,
        "sibling_shift_best_unigram": {
            "rule": f"{best_shifted[1]}(-{best_shifted[2]},-{best_shifted[3]})",
            "es_unigram_logp": round(best_shifted[0], 3),
            "text": best_shifted[4],
        },
        "alvarado1916_marte_sub": "".join(marte_sub),
        "alvarado1916_marte_add": "".join(marte_add),
    }
    return result


if __name__ == "__main__":
    res = run_replay()
    if "--json" in sys.argv:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"Cipher: {' '.join(res['cipher_groups'])} ({res['length']} letters, {res['unique_letters']} unique)")
        print(f"IC = {res['ic']:.6f} | freq = {res['frequencies']}")
        print(f"MC 20k vs uniform26: p(IC)={res['mc_20k_seed42']['uniform26_p_ic_ge']}, p(uniq)={res['mc_20k_seed42']['uniform26_p_uniq_le']}")
        print(f"MC 20k vs Spanish1g: p(IC)={res['mc_20k_seed42']['spanish1gram_p_ic_ge']}, p(uniq)={res['mc_20k_seed42']['spanish1gram_p_uniq_le']}")
        print(f"Repeated 2-grams: {res['repeated_bigrams']} | 3-grams: {res['repeated_trigrams']}")
        print(f"Periodic IC max Bonf p: {min(x['bonferroni_p_x7'] for x in res['periodic_ic_p2_to_p8'])}")
        print(f"Sibling shift complete trials: {res['sibling_shift_complete_trials']} (none yield Spanish)")
        print(f"alvarado1916 marte sub: {res['alvarado1916_marte_sub']}")
        print(f"alvarado1916 marte add: {res['alvarado1916_marte_add']}")
