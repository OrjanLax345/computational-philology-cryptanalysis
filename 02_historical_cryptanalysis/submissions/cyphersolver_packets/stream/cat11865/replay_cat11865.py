#!/usr/bin/env python3
"""Deterministic replay and negative-result battery for Cat #11865
(Mainz, Wissenschaftliche Stadtbibliothek, Hs I 229, f. 75v).

Reproduces character frequencies, per-line and overall IC, repeating stems,
structural checks, and deterministic negative-result sweeps across Caesar, Atbash,
Affine, medieval vowel-to-consonant (b/f/k/p/x), Trithemius, p=2 Vigenere,
1-char autokey (vig_pt, vig_ct, beau_pt, var_pt), and 20-restart German SA.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import json
import math
import random
import sys
from collections import Counter

WORDS = [
    # L1
    "megb", "meffb", "hy", "b", "eqor", "t", "ah", "hohna",
    # L2
    "an", "fqopm", "byaqk", "hfab", "fdozn", "meqp", "bkecgfeq",
    # L3
    "finebt", "bbid", "kk", "wzo", "gdsa",
    # L4
    "cmeff", "kbamb", "gozfl", "doczy", "hmcny", "kafm", "da",
    # L5
    "oxyb", "mefi", "da", "bmefb", "dbago",
]
LINES = {
    "L1": WORDS[0:8],
    "L2": WORDS[8:15],
    "L3": WORDS[15:20],
    "L4": WORDS[20:27],
    "L5": WORDS[27:32],
}
CT = "".join(WORDS)
N = len(CT)

DE_BIG = {
    "EN": 120, "ER": 110, "CH": 95, "DE": 75, "EI": 70, "TE": 65, "IN": 65, "ND": 60,
    "IE": 60, "GE": 55, "ST": 55, "NE": 50, "BE": 50, "ES": 50, "UN": 50, "RE": 45,
    "AN": 45, "HE": 42, "RI": 38, "NG": 38, "SC": 38, "SE": 35, "HA": 32, "DA": 32,
    "IS": 32, "SI": 30, "VE": 30, "EL": 30, "AU": 30, "IT": 28, "LI": 28, "LE": 28,
    "AR": 28, "AL": 28, "AT": 26, "OR": 26, "ME": 26, "MA": 26, "NI": 26, "IC": 26,
    "DI": 26, "MI": 26, "SO": 24, "EU": 24, "SS": 24, "LL": 24, "NN": 22, "TT": 22,
    "GR": 22, "US": 22, "UE": 22, "WI": 22, "IR": 22, "RO": 20, "DO": 20, "NO": 20,
    "VO": 20, "ZU": 20, "KE": 20, "WA": 20, "NA": 20, "AS": 20, "RT": 20, "HT": 20,
    "TZ": 18, "NT": 18, "UT": 18, "CK": 18, "UM": 20, "IM": 20, "EM": 24, "AM": 20,
    "EH": 22, "ET": 24, "TS": 16, "NS": 16, "RS": 16, "RN": 16, "RL": 16, "RM": 14,
}
LA_BIG = {
    "UM": 120, "US": 110, "IS": 100, "IN": 100, "NT": 95, "ER": 95, "ET": 90, "RE": 85,
    "AT": 80, "OR": 80, "IT": 80, "AM": 75, "EN": 75, "UR": 75, "ES": 70, "AE": 65,
    "AR": 65, "TI": 65, "AN": 62, "SE": 60, "TE": 60, "EM": 60, "AL": 58, "RI": 58,
    "AD": 55, "NE": 55, "NI": 55, "OS": 55, "TA": 55, "QU": 100, "CU": 50, "DE": 52,
    "DI": 50, "EC": 42, "EI": 42, "EL": 42, "EX": 38, "IA": 50, "IB": 38, "IC": 48,
    "IL": 45, "IM": 45, "IO": 50, "IR": 40, "IU": 45, "LI": 48, "MA": 45, "ME": 45,
    "MI": 45, "NO": 50, "NS": 45, "OM": 45, "ON": 50, "OP": 35, "PE": 48, "PR": 50,
    "RA": 52, "RO": 48, "RU": 45, "SA": 42, "SI": 50, "ST": 55, "SU": 48, "TR": 45,
    "TU": 48, "UA": 45, "UE": 50, "UI": 50, "UL": 42, "UN": 48, "UT": 50, "VE": 42,
    "VI": 45, "LL": 28, "SS": 28, "TT": 24, "NN": 20,
}
BG_DE = {
    a + b: math.log(DE_BIG.get(a + b, 0.12))
    for a in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for b in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
}
BG_LA = {
    a + b: math.log(LA_BIG.get(a + b, 0.12))
    for a in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for b in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
}


def calc_ic(s: str) -> float:
    c = Counter(s)
    return sum(v * (v - 1) for v in c.values()) / (len(s) * (len(s) - 1))


def score_words(wlist: list[str], bg: dict[str, float]) -> float:
    return sum(bg[w[i] + w[i + 1]] for w in wlist for i in range(len(w) - 1))


def run_stats() -> dict:
    cnt = Counter(CT)
    missing = sorted(set("abcdefghijklmnopqrstuvwxyz") - set(cnt.keys()))
    line_stats = {}
    for ln, lw in LINES.items():
        s = "".join(lw)
        line_stats[ln] = {
            "words": len(lw),
            "letters": len(s),
            "distinct": len(set(s)),
            "ic": round(calc_ic(s), 4),
        }

    mef_words = [w for w in WORDS if "mef" in w]
    meff_words = [w for w in WORDS if "meff" in w]
    exact_repeats = {w: c for w, c in sorted(Counter(WORDS).items()) if c > 1}
    doubles = [
        f"{w}:{w[i:i+2]}"
        for w in WORDS
        for i in range(len(w) - 1)
        if w[i] == w[i + 1]
    ]
    top5 = sum(v for _, v in cnt.most_common(5)) / N
    top6 = sum(v for _, v in cnt.most_common(6)) / N

    return {
        "word_count": len(WORDS),
        "transcribed_letters": N,
        "distinct_letters": len(cnt),
        "missing_letters": missing,
        "index_of_coincidence": round(calc_ic(CT), 4),
        "top5_share": round(top5, 4),
        "top6_share": round(top6, 4),
        "mef_stem_count": len(mef_words),
        "meff_stem_count": len(meff_words),
        "mef_words": mef_words,
        "meff_words": meff_words,
        "exact_word_repeats": exact_repeats,
        "in_word_doubles": doubles,
        "letter_counts": dict(sorted(cnt.items())),
        "line_stats": line_stats,
    }


def run_negative_battery() -> dict:
    # Calibration on 127-char German and Latin passages
    de_cal = "DIESERBRIEFISTINGEHEIMERSCHRIFTGESCHRIEBENVONLINKEZURECHTENHANDSOLLTMANLESENALLEWORTEUNDDIEBUCHSTABENVERSTEHENSOWOHLALSICHESAUCH"[:N]
    la_cal = "TERTIOANNOIMPENSARUMSENTENTIONESAFFICENSQUODQUOMODOCURTITPRICIPINISESTIMUSSOLUNGEREMPORIBUSQUODNONLONGEPOTESTVITAMQUAMQUODEXEMPLUM"[:N]
    cal = {
        "de_127_stream": round(sum(BG_DE[de_cal[i:i + 2]] for i in range(N - 1)), 2),
        "la_127_stream": round(sum(BG_LA[la_cal[i:i + 2]] for i in range(N - 1)), 2),
    }

    # Caesar + Atbash
    best_caesar_de = max(
        (
            score_words(["".join(chr((ord(c) - 97 + k) % 26 + 65) for c in w) for w in WORDS], BG_DE),
            k,
            " ".join("".join(chr((ord(c) - 97 + k) % 26 + 65) for c in w) for w in WORDS[:8]),
        )
        for k in range(26)
    )
    best_caesar_la = max(
        (
            score_words(["".join(chr((ord(c) - 97 + k) % 26 + 65) for c in w) for w in WORDS], BG_LA),
            k,
            " ".join("".join(chr((ord(c) - 97 + k) % 26 + 65) for c in w) for w in WORDS[:8]),
        )
        for k in range(26)
    )
    atb_words = ["".join(chr(25 - (ord(c) - 97) + 97) for c in w) for w in WORDS]
    best_atb_de = max(
        (
            score_words(["".join(chr((ord(c) - 97 + k) % 26 + 65) for c in w) for w in atb_words], BG_DE),
            k,
            " ".join("".join(chr((ord(c) - 97 + k) % 26 + 65) for c in w) for w in atb_words[:8]),
        )
        for k in range(26)
    )

    # Affine mod 26 (fwd + rev words)
    cop = [a for a in range(1, 26) if math.gcd(a, 26) == 1]
    best_aff_de = max(
        (
            score_words(["".join(chr((a * (ord(c) - 97) + b) % 26 + 65) for c in w) for w in wl], BG_DE),
            f"{lbl}:a={a},b={b}",
            " ".join("".join(chr((a * (ord(c) - 97) + b) % 26 + 65) for c in w) for w in wl[:8]),
        )
        for lbl, wl in (("fwd", WORDS), ("rev", [w[::-1] for w in WORDS]))
        for a in cop
        for b in range(26)
    )
    best_aff_la = max(
        (
            score_words(["".join(chr((a * (ord(c) - 97) + b) % 26 + 65) for c in w) for w in wl], BG_LA),
            f"{lbl}:a={a},b={b}",
            " ".join("".join(chr((a * (ord(c) - 97) + b) % 26 + 65) for c in w) for w in wl[:8]),
        )
        for lbl, wl in (("fwd", WORDS), ("rev", [w[::-1] for w in WORDS]))
        for a in cop
        for b in range(26)
    )

    # Classic medieval vowel-to-following-consonant (b=a, f=e, k=i, p=o, x=u)
    vmap = {"b": "a", "f": "e", "k": "i", "p": "o", "x": "u"}
    vdec = " ".join("".join(vmap.get(c, c) for c in w) for w in WORDS[:8])

    # Trithemius (step +/-1)
    best_trit_de = max(
        (
            sum(
                BG_DE[
                    "".join(chr((ord(CT[i]) - 97 - (s + i * d)) % 26 + 65) for i in range(N))[j:j + 2]
                ]
                for j in range(N - 1)
            ),
            f"s={s},d={d}",
        )
        for s in range(26)
        for d in (1, -1)
    )

    # Deterministic p=2 Vigenere best (DE)
    best_v2_de = max(
        (
            sum(
                BG_DE[
                    chr((ord(CT[i]) - 97 - (k1 if i % 2 == 0 else k2)) % 26 + 65)
                    + chr((ord(CT[i + 1]) - 97 - (k2 if i % 2 == 0 else k1)) % 26 + 65)
                ]
                for i in range(N - 1)
            ),
            chr(65 + k1) + chr(65 + k2),
        )
        for k1 in range(26)
        for k2 in range(26)
    )

    # Deterministic autokey 1-char primer (DE)
    best_auto_de = (-1e9, "")
    for mode in ("vig_pt", "vig_ct", "beau_pt", "var_pt"):
        for k0 in range(26):
            pk = k0
            out = []
            for c in CT:
                ci = ord(c) - 97
                if mode == "vig_pt":
                    pv = (ci - pk) % 26
                    pk = pv
                elif mode == "vig_ct":
                    pv = (ci - pk) % 26
                    pk = ci
                elif mode == "beau_pt":
                    pv = (pk - ci) % 26
                    pk = pv
                else:
                    pv = (ci + pk) % 26
                    pk = pv
                out.append(chr(pv + 65))
            pt = "".join(out)
            sc = sum(BG_DE[pt[i:i + 2]] for i in range(N - 1))
            if sc > best_auto_de[0]:
                best_auto_de = (sc, f"{mode}:{chr(65 + k0)}")

    # Deterministic 20-restart German SA check (no coherent break)
    uniq = sorted(set(CT))
    rng = random.Random(42)
    best_sa = (-1e9, "")
    for _ in range(20):
        av = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        rng.shuffle(av)
        mp = {u: av[i] for i, u in enumerate(uniq)}
        unused = av[len(uniq):]
        cur = sum(BG_DE[mp[w[i]] + mp[w[i + 1]]] for w in WORDS for i in range(len(w) - 1))
        T = 4.0
        for _ in range(2500):
            u = rng.choice(uniq)
            if rng.random() < 0.5 and unused:
                v = rng.choice(unused)
                old = mp[u]
                mp[u] = v
                ns = sum(BG_DE[mp[w[i]] + mp[w[i + 1]]] for w in WORDS for i in range(len(w) - 1))
                if ns > cur or rng.random() < math.exp((ns - cur) / max(T, 0.01)):
                    unused.remove(v)
                    unused.append(old)
                    cur = ns
                else:
                    mp[u] = old
            else:
                u2 = rng.choice(uniq)
                if u2 == u:
                    continue
                mp[u], mp[u2] = mp[u2], mp[u]
                ns = sum(BG_DE[mp[w[i]] + mp[w[i + 1]]] for w in WORDS for i in range(len(w) - 1))
                if ns > cur or rng.random() < math.exp((ns - cur) / max(T, 0.01)):
                    cur = ns
                else:
                    mp[u], mp[u2] = mp[u2], mp[u]
            T *= 0.999
        if cur > best_sa[0]:
            best_sa = (cur, " ".join("".join(mp[c] for c in w) for w in WORDS[:8]))

    return {
        "calibration_bg_log": cal,
        "caesar_de_best": {"score": round(best_caesar_de[0], 2), "key": best_caesar_de[1], "sample_L1": best_caesar_de[2]},
        "caesar_la_best": {"score": round(best_caesar_la[0], 2), "key": best_caesar_la[1], "sample_L1": best_caesar_la[2]},
        "atbash_caesar_de_best": {"score": round(best_atb_de[0], 2), "key": best_atb_de[1], "sample_L1": best_atb_de[2]},
        "affine_de_best": {"score": round(best_aff_de[0], 2), "key": best_aff_de[1], "sample_L1": best_aff_de[2]},
        "affine_la_best": {"score": round(best_aff_la[0], 2), "key": best_aff_la[1], "sample_L1": best_aff_la[2]},
        "medieval_bfkpx_sample_L1": vdec,
        "trithemius_de_best": {"score": round(best_trit_de[0], 2), "key": best_trit_de[1]},
        "vigenere_p2_de_best": {"score": round(best_v2_de[0], 2), "key": best_v2_de[1]},
        "autokey_1char_de_best": {"score": round(best_auto_de[0], 2), "key": best_auto_de[1]},
        "german_sa_20restarts_best": {"score": round(best_sa[0], 2), "sample_L1": best_sa[1]},
    }


def main() -> int:
    result = {
        "catalogue_id": 11865,
        "shelfmark": "Mainz, Wissenschaftliche Stadtbibliothek, Hs I 229, f. 75v",
        "verdict": "TRAFFIC_CARD_ONLY",
        "words": WORDS,
        "statistics": run_stats(),
        "negative_result_battery": run_negative_battery(),
    }
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
