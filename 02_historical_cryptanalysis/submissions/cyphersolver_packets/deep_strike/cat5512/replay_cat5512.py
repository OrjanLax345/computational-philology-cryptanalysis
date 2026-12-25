#!/usr/bin/env python3
"""Stdlib-only deterministic replay for Catalogue #5512 (1944 French Resistance SOE radio message).

Author: Google Gemini (via Google Antigravity)
License: MIT (see LICENSE)

Reproduces:
  1. Visually verified 93-group (465-letter) transcript and 450-letter payload SHA-256.
  2. French unigram forensics (26-letter chi2 and 24-letter chi2 excluding Y, W), IoC, entropy,
     double-letter counts, and Q/QU statistics.
  3. Exact elimination of OTP, Caesar/Atbash/Affine, periodic polyalphabetic (p=1..30),
     standard 0-aligned Playfair (QTIIO II at indices 2-3, plus offset-aligned Q|TI|IO note),
     and period-3 Caesar/Vigenere (r=0,1,2 all optimal at shift=0).
  4. Deterministic Monte Carlo look-elsewhere p-values for mod-3 stratification in tail-300
     (ct[150:450]) and conditional Monte Carlo p-values for w=15 col 9 (0/20 vowels), w=11,
     and w=33 conditioned on exact (head_150, tail_300) mod-3 letter pools.
  5. Recorded summary of calibrated 24-core Numba transposition sweeps (15+ transposition families,
     single/same-key/distinct-key/crib-guided/split/disrupted/AMSCo/Myszkowski/Nihilist/Cadenus).

Standalone and mirror-safe: checks local source file SHA-256s when present, never mutates
cat5512_verified.json unless --write is passed (or the file does not yet exist).
"""
import collections
import hashlib
import json
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

GROUPS = [
    # Row 1 (1-5)
    "JFGEU", "QTIIO", "QPPCO", "ELKSA", "BNTAA",
    # Row 2 (6-10)
    "EAGXP", "FRNIR", "RXEIS", "MIESC", "INIRQ",
    # Row 3 (11-15)
    "RLYNB", "OIOAE", "VMTRM", "NBOIA", "RBEIA",
    # Row 4 (16-20)
    "IOITN", "AELNS", "IOTEV", "PAVIV", "ENOCE",
    # Row 5 (21-25)
    "RAAHM", "OUAIO", "ELNEE", "RWMSE", "COTTE",
    # Row 6 (26-30)
    "ROOPS", "ERRUU", "FUSRA", "ERUOE", "LDRAE",
    # Row 7 (31-35)
    "PRNCN", "NASNI", "TUTVI", "ECEIQ", "OESSN",
    # Row 8 (36-40)
    "CMENE", "UERMN", "BAANO", "VEDLN", "SAOEL",
    # Row 9 (41-45)
    "EBENT", "TAPCN", "LTEIS", "ENARE", "LMSEA",
    # Row 10 (46-50)
    "ZLLRT", "CIONT", "UAODA", "UDNVV", "EUDOR",
    # Row 11 (51-55)
    "YTSCN", "TMSRN", "XBNEC", "CYUEC", "OITOS",
    # Row 12 (56-60)
    "ZNUDA", "OCPLN", "EOOEN", "UUTJS", "DIEPI",
    # Row 13 (61-65)
    "JDEES", "NORTW", "REROS", "ELFSD", "QJTCE",
    # Row 14 (66-70)
    "OBSMS", "FMUTL", "IILGO", "GUTOO", "EEVNT",
    # Row 15 (71-75)
    "FVSNI", "CIANM", "UTUIR", "RESLL", "NEEGT",
    # Row 16 (76-80)
    "JNAAP", "GDCNM", "BUEUR", "STPEN", "UNREP",
    # Row 17 (81-85)
    "EAEQA", "CIRAV", "IIPNI", "NOEUL", "ATESM",
    # Row 18 (86-90)
    "EANPR", "LECDE", "PTLYR", "NINEA", "DYRAN",
    # Row 19 (91-93)
    "TELUT", "IEUUA", "JFGEU",
]

SOURCE_FILES_RECORDED = {
    "blog.html": {
        "bytes": 72172,
        "sha256": "659ccfe2650741588cf3bf0a750eb39772d72c7fe7aef66fb548648d51f0a336",
    },
    "Resistance-700.png": {
        "bytes": 1478598,
        "sha256": "f86bd6ff4dbadbd708b6cb97f4126f52abe0e2fa1086567b876d4eb408808304",
    },
    "Resistance-Frequency.png": {
        "bytes": 48108,
        "sha256": "81e7f3744a06232e4f39a1083b228b3cab989a81f5e8294d2bd32535fc4866ee",
    },
    "Visual-Resistance.png": {
        "bytes": 331739,
        "sha256": "9ec84beb959691f8786fa75928bdb9cfc458c348b307cbe00cb68a8d7c892399",
    },
}

LANG_FREQS = {
    "FR": {"E":14.7,"S":7.95,"A":7.64,"I":7.53,"T":7.24,"N":7.10,"R":6.69,"U":6.31,"O":5.80,"L":5.46,"D":3.67,"C":3.26,"M":2.97,"P":2.52,"V":1.84,"Q":1.36,"F":1.07,"B":0.90,"G":0.87,"H":0.74,"J":0.61,"X":0.43,"Z":0.33,"Y":0.13,"K":0.05,"W":0.05},
    "EN": {"E":12.7,"T":9.06,"A":8.17,"O":7.51,"I":6.97,"N":6.75,"S":6.33,"H":6.09,"R":5.99,"D":4.25,"L":4.03,"C":2.78,"U":2.76,"M":2.41,"W":2.36,"F":2.23,"G":2.02,"Y":1.97,"P":1.93,"B":1.49,"V":0.98,"K":0.77,"J":0.15,"X":0.15,"Q":0.10,"Z":0.07},
    "DE": {"E":16.4,"N":9.78,"S":7.27,"R":7.00,"I":6.55,"A":6.51,"T":6.15,"D":5.08,"H":4.58,"U":4.16,"L":3.44,"C":2.73,"G":3.01,"M":2.53,"O":2.59,"W":1.92,"B":1.89,"F":1.66,"K":1.42,"Z":1.13,"P":0.67,"V":0.85,"J":0.27,"Y":0.04,"X":0.03,"Q":0.02},
    "IT": {"E":11.79,"A":11.74,"I":11.28,"O":9.83,"N":6.88,"L":6.51,"R":6.37,"T":5.62,"S":4.98,"C":4.50,"D":3.73,"P":3.05,"U":3.01,"M":2.51,"V":2.10,"G":1.64,"H":1.54,"F":0.95,"B":0.92,"Q":0.51,"Z":0.49,"J":0.01,"K":0.01,"W":0.01,"X":0.01,"Y":0.01},
    "UNIF": {ch: 1.0 for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"},
}

V5 = set("AEIOU")
V6 = set("AEIOUY")


def ioc(s):
    n = len(s)
    if n < 2:
        return 0.0
    c = collections.Counter(s)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def entropy(s):
    n = len(s)
    c = collections.Counter(s)
    return -sum((v / n) * math.log2(v / n) for v in c.values())


def chi2_lang(s, freq_dict, exclude=()):
    keys = [k for k in freq_dict if k not in exclude]
    tot = sum(freq_dict[k] for k in keys)
    filtered = [ch for ch in s if ch not in exclude]
    n = len(filtered)
    c = collections.Counter(filtered)
    return sum((c.get(k, 0) - n * freq_dict[k] / tot) ** 2 / (n * freq_dict[k] / tot) for k in keys)


def vowel_chi2_z(s, w, vset=V6):
    pv = sum(ch in vset for ch in s) / len(s)
    stat = 0.0
    for col in range(w):
        sub = s[col::w]
        vc = sum(ch in vset for ch in sub)
        exp = len(sub) * pv
        stat += (vc - exp) ** 2 / (exp * (1.0 - pv))
    return (stat - (w - 1)) / math.sqrt(2.0 * (w - 1))


def mod3_chi2(s, vset=V5):
    n = len(s)
    m = [sum(ch in vset for ch in s[r::3]) for r in range(3)]
    pv = sum(m) / n
    k = n / 3.0
    return m, sum((v - k * pv) ** 2 / (k * pv * (1.0 - pv)) for v in m)


def pearson(a, b):
    ma = sum(a) / len(a)
    mb = sum(b) / len(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    da = math.sqrt(sum((x - ma) ** 2 for x in a))
    db = math.sqrt(sum((y - mb) ** 2 for y in b))
    return num / (da * db) if da and db else 0.0


def reprod_thirds(s, w, vset=V6):
    def vec(sub, off):
        v = [0] * w
        n = [0] * w
        for i, ch in enumerate(sub):
            k = (off + i) % w
            n[k] += 1
            if ch in vset:
                v[k] += 1
        return [v[k] / n[k] if n[k] else 0.0 for k in range(w)]
    v1 = vec(s[:150], 0)
    v2 = vec(s[150:300], 150)
    v3 = vec(s[300:450], 300)
    return (pearson(v1, v2) + pearson(v1, v3) + pearson(v2, v3)) / 3.0


def reprod_halves(s, w, vset=V6):
    def vec(sub, off):
        v = [0] * w
        n = [0] * w
        for i, ch in enumerate(sub):
            k = (off + i) % w
            n[k] += 1
            if ch in vset:
                v[k] += 1
        return [v[k] / n[k] if n[k] else 0.0 for k in range(w)]
    return pearson(vec(s[:225], 0), vec(s[225:450], 225))


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_local_sources_if_present():
    checked = 0
    for fname, meta in SOURCE_FILES_RECORDED.items():
        fp = os.path.join(HERE, fname)
        if os.path.exists(fp):
            assert os.path.getsize(fp) == meta["bytes"], f"Size mismatch for {fname}"
            assert sha256_file(fp) == meta["sha256"], f"SHA-256 mismatch for {fname}"
            checked += 1
    return checked


def build_verified_record():
    assert len(GROUPS) == 93
    assert all(len(g) == 5 and g.isalpha() and g.isupper() for g in GROUPS)
    assert GROUPS[0] == "JFGEU" and GROUPS[-1] == "JFGEU"
    assert GROUPS[1] == "QTIIO"
    assert GROUPS[28] == "ERUOE"
    assert GROUPS[35] == "CMENE"
    assert GROUPS[41] == "TAPCN" and GROUPS[42] == "LTEIS"
    assert GROUPS[75] == "JNAAP"

    full_465 = "".join(GROUPS)
    ct_455 = "".join(GROUPS[1:-1])
    ct_450 = "".join(GROUPS[2:-1])
    head_150 = ct_450[:150]
    tail_300 = ct_450[150:]

    counts = collections.Counter(ct_450)
    chi2_scores = {lang: round(chi2_lang(ct_450, d), 2) for lang, d in LANG_FREQS.items()}
    chi2_fr_excl_yw = round(chi2_lang(ct_450, LANG_FREQS["FR"], exclude=("Y", "W")), 2)

    best_caesar_nonid = min(
        ((chi2_lang("".join(chr((ord(c) - 65 - sh) % 26 + 65) for c in ct_450), LANG_FREQS["FR"]), sh)
         for sh in range(1, 26)),
        key=lambda x: x[0],
    )
    best_affine_nonid = min(
        ((chi2_lang("".join(chr((a * (ord(c) - 65) + b) % 26 + 65) for c in ct_450), LANG_FREQS["FR"]), a, b)
         for a in [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]
         for b in range(26)
         if not (a == 1 and b == 0)),
        key=lambda x: x[0],
    )

    periodic_ioc = {
        str(p): round(sum(ioc(ct_450[i::p]) for i in range(p)) / p, 5)
        for p in range(1, 31)
    }

    # Period-3 substreams Caesar check on tail_300 (r=0, 1, 2)
    tail300_mod3_caesar = {}
    for r in range(3):
        sub = tail_300[r::3]
        sh0 = round(chi2_lang(sub, LANG_FREQS["FR"]), 2)
        best_nonid = min(
            ((chi2_lang("".join(chr((ord(c) - 65 - sh) % 26 + 65) for c in sub), LANG_FREQS["FR"]), sh)
             for sh in range(1, 26)),
            key=lambda x: x[0],
        )
        tail300_mod3_caesar[f"r{r}"] = {
            "vowels_aeiou": sum(ch in V5 for ch in sub),
            "ioc": round(ioc(sub), 5),
            "chi2_fr_shift0": sh0,
            "best_nonid_shift": best_nonid[1],
            "best_nonid_chi2_fr": round(best_nonid[0], 2),
        }

    # Head-150 vs Tail-300 homogeneity chi2 (df=25)
    c_h = collections.Counter(head_150)
    c_t = collections.Counter(tail_300)
    homog_chi2 = 0.0
    for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        tot = c_h[ch] + c_t[ch]
        if tot > 0:
            homog_chi2 += (c_h[ch] - tot / 3.0) ** 2 / (tot / 3.0) + (c_t[ch] - 2.0 * tot / 3.0) ** 2 / (2.0 * tot / 3.0)

    # Lag d=180 letter-equality (kappa) autocorrelation
    lag180_matches = sum(1 for i in range(450 - 180) if ct_450[i] == ct_450[i + 180])
    lag180_rate = lag180_matches / 270.0
    exp_k = ioc(ct_450)
    lag180_z = (lag180_rate - exp_k) / math.sqrt(exp_k * (1.0 - exp_k) / 270.0)

    # Double letters (Playfair check)
    even_doubles = [ct_450[i:i + 2] for i in range(0, len(ct_450) - 1, 2) if ct_450[i] == ct_450[i + 1]]
    odd_doubles = [ct_450[i:i + 2] for i in range(1, len(ct_450) - 1, 2) if ct_450[i] == ct_450[i + 1]]

    # Structural anomaly stats (exact reproducible seeds)
    obs_z3 = vowel_chi2_z(ct_450, 3, V6)
    obs_z11 = vowel_chi2_z(ct_450, 11, V6)
    obs_z33 = vowel_chi2_z(ct_450, 33, V6)
    tail_m3_v6, tail_m3_v6_chi2 = mod3_chi2(tail_300, V6)
    tail_m3_v5, tail_m3_v5_chi2 = mod3_chi2(tail_300, V5)
    full_m3_v5, full_m3_v5_chi2 = mod3_chi2(ct_450, V5)
    col9_w15 = tail_300[9::15]
    assert len(col9_w15) == 20 and sum(ch in V6 for ch in col9_w15) == 0

    # Unconditional Monte Carlo (2000 shuffles, seed 2026)
    rng = random.Random(2026)
    arr = list(ct_450)
    n_sim = 2000
    h_z3 = h_z11 = h_z33 = h_c0 = h_tail_m3_v5 = h_any30_m3_v5 = 0
    for _ in range(n_sim):
        rng.shuffle(arr)
        s = "".join(arr)
        if vowel_chi2_z(s, 3, V6) >= obs_z3:
            h_z3 += 1
        if vowel_chi2_z(s, 11, V6) >= obs_z11:
            h_z11 += 1
        if vowel_chi2_z(s, 33, V6) >= obs_z33:
            h_z33 += 1
        if min(sum(ch in V6 for ch in s[150 + k:450:15]) for k in range(15)) == 0:
            h_c0 += 1
        _, c_tail = mod3_chi2(s[150:], V5)
        if c_tail >= tail_m3_v5_chi2:
            h_tail_m3_v5 += 1
        mx_seg = 0.0
        for st in range(0, 301, 30):
            for en in range(st + 150, 451, 30):
                _, val = mod3_chi2(s[st:en], V5)
                if val > mx_seg:
                    mx_seg = val
        if mx_seg >= tail_m3_v5_chi2:
            h_any30_m3_v5 += 1

    # Conditional Monte Carlo (2000 shuffles, seed 202612) shuffling ONLY within each
    # (head_150, tail_300) mod-3 residue class to test whether w=15 col 9, w=11, and w=33
    # are independent of the mod-3 vowel stratification.
    rng_cond = random.Random(202612)
    h_parts = [list(head_150[r::3]) for r in range(3)]
    t_parts = [list(tail_300[r::3]) for r in range(3)]
    c_cond_col0 = c_cond_z33 = c_cond_z11 = 0
    n_cond = 2000
    for _ in range(n_cond):
        for r in range(3):
            rng_cond.shuffle(h_parts[r])
            rng_cond.shuffle(t_parts[r])
        out = [""] * 450
        for r in range(3):
            for i, ch in enumerate(h_parts[r]):
                out[3 * i + r] = ch
            for i, ch in enumerate(t_parts[r]):
                out[150 + 3 * i + r] = ch
        s = "".join(out)
        if min(sum(ch in V6 for ch in s[150 + k:450:15]) for k in range(15)) == 0:
            c_cond_col0 += 1
        if vowel_chi2_z(s, 33, V6) >= obs_z33:
            c_cond_z33 += 1
        if vowel_chi2_z(s, 11, V6) >= obs_z11:
            c_cond_z11 += 1

    # Reproducibility across thirds/halves (1000 shuffles, seed 77)
    rng2 = random.Random(77)
    reprod = {}
    for w in (11, 22, 33):
        o3 = reprod_thirds(ct_450, w, V6)
        oh = reprod_halves(ct_450, w, V6)
        c3 = ch = 0
        for _ in range(1000):
            rng2.shuffle(arr)
            s = "".join(arr)
            if reprod_thirds(s, w, V6) >= o3:
                c3 += 1
            if reprod_halves(s, w, V6) >= oh:
                ch += 1
        reprod[str(w)] = {
            "thirds_mean_r": round(o3, 3),
            "thirds_mc_p": round(c3 / 1000.0, 4),
            "halves_r": round(oh, 3),
            "halves_mc_p": round(ch / 1000.0, 4),
        }

    return {
        "catalogue_id": 5512,
        "title": "French Resistance SOE radio message JFGEU QTIIO",
        "date": "1944-11-05 (referenced on sheet as 5-11-44)",
        "shelfmark": "Didier Clarencon collection, SOE radio-suitcase sheet exhibited at HistoCrypt 2026",
        "author": "Google Gemini (via Google Antigravity)",
        "license": "MIT (scoped; see LICENSE)",
        "classification": "PROMISING_DEEP_STRIKE",
        "groups_total": len(GROUPS),
        "indicators": {
            "opening": GROUPS[0],
            "second_group": GROUPS[1],
            "closing": GROUPS[-1],
            "length_mark": 455,
            "length_mark_explanation": "455 = 91 * 5 = second group QTIIO (5) + payload (450), excluding repeated indicator JFGEU.",
            "footer_reading": "mon 20 du 5-11-44 col. NR-53 - GR-94 (cursive abbreviation after date may read col., cod., ed., or e.l.)",
            "row19_extra_notation": "QSL 48 (underlined; alternative reading GSL 48) followed by group count 94",
            "qtiio_playfair_note": "QTIIO contains double-letter II at indices 2-3 (QT|II|O), impossible as standard 0-aligned Playfair ciphertext; offset-aligned Q|TI|IO (1-letter prefix + 2 Playfair digraphs) or UQ|TI|IO (bridging final U of JFGEU) has zero doubled pairs.",
        },
        "transcript_corrections": [
            {"group": 36, "blog_ai": "CMEME", "verified_image": "CMENE"},
            {"group": "42-43", "blog_ai": "TAPCN'LTEIS", "verified_image": "TAPCN LTEIS"},
            {"group": 29, "blog_ai": "ERUOE", "verified_image": "ERUOE (confirmed unbarred O vs barred D in adjacent LDRAE)"},
            {"group": 76, "blog_ai": "JNAAP", "verified_image": "JNAAP (original first letter overwritten/struck through, clear J written above)"},
        ],
        "groups": GROUPS,
        "payload_450": ct_450,
        "payload_450_sha256": hashlib.sha256(ct_450.encode("ascii")).hexdigest(),
        "statistics": {
            "full_465_ioc": round(ioc(full_465), 5),
            "ct_455_ioc": round(ioc(ct_455), 5),
            "ct_450_ioc": round(ioc(ct_450), 5),
            "ct_450_entropy_bits": round(entropy(ct_450), 4),
            "language_chi2": chi2_scores,
            "fr_chi2_excluding_yw_df23": chi2_fr_excl_yw,
            "head150_vs_tail300_homogeneity_chi2_df25": round(homog_chi2, 2),
            "lag180_kappa_matches": lag180_matches,
            "lag180_kappa_total": 270,
            "lag180_kappa_z": round(lag180_z, 2),
            "letter_counts": dict(sorted(counts.items())),
            "q_count": counts["Q"],
            "u_count": counts["U"],
            "qu_count": ct_450.count("QU"),
            "uq_count": ct_450.count("UQ"),
            "even_doubles_count": len(even_doubles),
            "odd_doubles_count": len(odd_doubles),
            "even_doubles": even_doubles,
        },
        "ruled_out": {
            "one_time_pad": f"Ruled out (IoC=0.06637, chi2_UNIF=350.80; 24-letter French fit excluding Y,W has chi2={chi2_fr_excl_yw} on df=23).",
            "caesar_nonid_best": {"shift": best_caesar_nonid[1], "chi2_FR": round(best_caesar_nonid[0], 2)},
            "affine_nonid_best": {"a": best_affine_nonid[1], "b": best_affine_nonid[2], "chi2_FR": round(best_affine_nonid[0], 2)},
            "periodic_polyalphabetic_ioc_1_to_30": periodic_ioc,
            "tail300_mod3_caesar_check": tail300_mod3_caesar,
            "standard_playfair": "Ruled out for payload (15 even-position doubles in ct_450; raw French unigrams).",
            "single_and_variant_transpositions": (
                "Calibrated 24-core Numba French quadgram (1.34M-char corpus) SA ruled out: "
                "standard single columnar (w=4..36 on ct_450, ct_450_rev, ct_455, inverse col-write/row-read, "
                "snake-row, alt-col-dir, null-trimmed N=446..449 start/end, and split 150+300 / 225+225), "
                "row-read periodic (w=3..40 LAP), disrupted/diagonal (w=5..30 modes 0 & 1, plus same-key double disrupted w=6..25), "
                "AMSCo (w=4..28 start 1 & 2), Myszkowski (w=6..24), Nihilist row+col (15x30, 30x15, 18x25, 25x18, 10x45, 9x50, and split 15x15/10x15/15x20/20x15), "
                "Cadenus / cyclic-column-shift (all divisors w=6,9,10,15,18,25,30 row/col), "
                "and 12 classic French/SOE poems keyed by JFGEU (1-idx & 0-idx)."
            ),
            "double_columnar_transposition_tested_zone": (
                "Calibrated 24-core Lasry divide-and-conquer DCT (French BI_PMI Stage-A affinity + quadgram Stage-B) "
                "verified 100% synthetic recovery on regular/divisor pairs up to (15,25), (18,25), (25,18), "
                "incomplete coprime pairs (11,15), (12,14), same-key DCT up to w=15, and crib-row-aligned DCT up to (18,20). "
                "All tested sweeps on ct_450/ct_455/ct_450_rev/inv-step2/disrupted-step2/split(150+300,225+225)/crib-aligned "
                "across [6..25]x[6..25] and exact divisors up to 30x30 yielded noise (quad <= -12.67 vs French plaintext -8.98 to -9.72). "
                "Empirical blind solvability wall for a single 450-letter ciphertext without key reuse or keyword dictionary "
                "is reached at incomplete distinct-key DCT with both w1>=17 and w2>=19, or regular (25,25)."
            ),
        },
        "structural_anomalies": {
            "w3_full_vowel_z": round(obs_z3, 3),
            "w3_full_mc_p": round(h_z3 / n_sim, 4),
            "w11_full_vowel_z": round(obs_z11, 3),
            "w11_full_mc_p": round(h_z11 / n_sim, 4),
            "w33_full_vowel_z": round(obs_z33, 3),
            "w33_full_mc_p": round(h_z33 / n_sim, 4),
            "full450_mod3_vowels_aeiou": full_m3_v5,
            "full450_mod3_chi2_aeiou": round(full_m3_v5_chi2, 2),
            "tail300_mod3_vowels_aeiouy": tail_m3_v6,
            "tail300_mod3_chi2_aeiouy": round(tail_m3_v6_chi2, 2),
            "tail300_mod3_vowels_aeiou": tail_m3_v5,
            "tail300_mod3_chi2_aeiou": round(tail_m3_v5_chi2, 2),
            "tail300_mod3_fixed_mc_p": round(h_tail_m3_v5 / n_sim, 4),
            "tail300_mod3_look_elsewhere_30aligned_mc_p": round(h_any30_m3_v5 / n_sim, 4),
            "tail300_w15_col9": col9_w15,
            "tail300_w15_col9_vowels": 0,
            "tail300_w15_any_zero_uncond_mc_p": round(h_c0 / n_sim, 4),
            "conditional_given_mod3_pools_mc_2000": {
                "tail300_w15_any_zero_cond_p": round(c_cond_col0 / n_cond, 4),
                "w33_vowel_z_cond_p": round(c_cond_z33 / n_cond, 4),
                "w11_vowel_z_cond_p": round(c_cond_z11 / n_cond, 4),
            },
            "reproducibility": reprod,
            "date_crib_available": "MONVINGTDUCINQONZEQUARANTEQUATRE (all letters present in ct_450)",
        },
        "source_files": SOURCE_FILES_RECORDED,
        "notes": "No plaintext claimed. Honest negative on all single-key, variant, and solvable-regime DCT families; remaining hypothesis is high-width incomplete DCT (17..35) requiring companion traffic (key reuse), archival poem/WOK recovery, or keyword-dictionary DCT search.",
    }


def main():
    write_mode = "--write" in sys.argv[1:]
    checked_sources = verify_local_sources_if_present()
    res = build_verified_record()
    out_path = os.path.join(HERE, "cat5512_verified.json")
    serialized = json.dumps(res, indent=2, ensure_ascii=True) + "\n"

    if write_mode or not os.path.exists(out_path):
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(serialized)
        action = "Wrote"
    else:
        with open(out_path, "r", encoding="utf-8") as f:
            existing = f.read()
        assert existing == serialized, "Parity mismatch vs existing cat5512_verified.json (re-run with --write to update)"
        action = "Verified byte-for-byte parity with"

    print(f"{action} cat5512_verified.json | classification={res['classification']} | local_sources_checked={checked_sources}")
    print(f"payload_450 SHA-256={res['payload_450_sha256']}")
    st = res["statistics"]
    an = res["structural_anomalies"]
    cond = an["conditional_given_mod3_pools_mc_2000"]
    print(f"IoC={st['ct_450_ioc']} chi2_FR={st['language_chi2']['FR']} chi2_FR_excl_YW={st['fr_chi2_excluding_yw_df23']} lag180={st['lag180_kappa_matches']}/270 (z={st['lag180_kappa_z']})")
    print(f"Anomalies: z3={an['w3_full_vowel_z']} (p={an['w3_full_mc_p']}), z11={an['w11_full_vowel_z']} (p={an['w11_full_mc_p']}, cond_p={cond['w11_vowel_z_cond_p']}), z33={an['w33_full_vowel_z']} (p={an['w33_full_mc_p']}, cond_p={cond['w33_vowel_z_cond_p']})")
    print(f"tail300 mod3 AEIOU={an['tail300_mod3_vowels_aeiou']} chi2={an['tail300_mod3_chi2_aeiou']} (fixed_p={an['tail300_mod3_fixed_mc_p']}, lookelsewhere_p={an['tail300_mod3_look_elsewhere_30aligned_mc_p']}), w15 col9 cond_p={cond['tail300_w15_any_zero_cond_p']}")


if __name__ == "__main__":
    main()
