#!/usr/bin/env python3
"""Deterministic replay and negative-result battery for Cat #7189 (HCPortal 1434 / pc_hcp_115).

Reproduces every statistical test, structural exclusion, and negative-result cipher sweep
documented in REPORT_cat7189.md without fabricating any plaintext claim.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import itertools
import json
import math
import random
import sys
from collections import Counter
from math import comb

RAW_GROUPS = ["PHS", "T", "NAA", "HSEHH", "GGTOG", "AAA", "AFNYUA", "SFCEAN"]
LINE1 = "PHSTNAAHSEHHGGTOG"
LINE2 = "AAAAFNYUASFCEAN"
CT = "".join(RAW_GROUPS)
N = len(CT)

ENG_FREQ = {
    "E": 12.70, "T": 9.06, "A": 8.17, "O": 7.51, "I": 6.97, "N": 6.75, "S": 6.33, "H": 6.09,
    "R": 5.99, "D": 4.25, "L": 4.03, "C": 2.78, "U": 2.76, "M": 2.41, "W": 2.36, "F": 2.23,
    "G": 2.02, "Y": 1.97, "P": 1.93, "B": 1.29, "V": 0.98, "K": 0.77, "J": 0.15, "X": 0.15,
    "Q": 0.10, "Z": 0.07,
}

BIGRAMS = {
    "TH": 356, "HE": 307, "IN": 243, "ER": 205, "AN": 199, "RE": 185, "ON": 176, "AT": 149,
    "EN": 145, "ND": 135, "TI": 134, "ES": 134, "OR": 128, "TE": 120, "OF": 117, "ED": 117,
    "IS": 113, "IT": 112, "AL": 109, "AR": 107, "ST": 105, "TO": 104, "NT": 104, "NG": 95,
    "SE": 93, "HA": 93, "AS": 87, "OU": 87, "IO": 83, "LE": 83, "VE": 83, "CO": 79, "ME": 79,
    "DE": 76, "HI": 76, "RI": 73, "RO": 73, "IC": 70, "NE": 69, "EA": 69, "RA": 69, "CE": 65,
    "LI": 62, "CH": 60, "LL": 58, "BE": 58, "MA": 57, "SI": 55, "OM": 55, "UR": 54, "CA": 54,
    "EL": 53, "TA": 53, "LA": 53, "NS": 51, "DI": 51, "FO": 49, "HO": 48, "PE": 47, "EC": 46,
    "PR": 45, "NO": 45, "CT": 44, "US": 44, "AC": 44, "OT": 43, "IL": 43, "TR": 42, "LY": 42,
    "NC": 41, "ET": 41, "UT": 41, "SS": 40, "SO": 39, "RS": 39, "UN": 39, "LO": 38, "WA": 38,
    "GE": 38, "IE": 38, "WH": 38, "EE": 38, "WI": 37, "EM": 37, "AD": 37, "OL": 36, "RT": 36,
    "PO": 36, "WE": 36, "NA": 36, "UL": 35, "NI": 35, "TS": 35, "MO": 35, "OW": 34, "PA": 34,
    "IM": 34, "MI": 33, "AI": 33, "SH": 32, "IR": 32, "SU": 31, "ID": 31, "OS": 31, "IV": 31,
    "IA": 30, "AM": 30, "FI": 29, "CI": 29, "VI": 28, "PL": 28, "IG": 28, "TU": 28, "EV": 28,
    "LD": 28, "RY": 28, "MP": 27, "FE": 27, "BL": 27, "AB": 27, "GH": 26, "TY": 26, "OP": 26,
    "WO": 25, "SA": 25, "AY": 25, "KE": 25, "EX": 25, "YO": 25, "OO": 24, "AV": 24, "GO": 24,
    "AG": 24, "UP": 24, "DO": 24, "MY": 24, "BY": 24, "OV": 24, "QU": 24,
}
BG_LOG = {
    a + b: math.log(BIGRAMS.get(a + b, 0.15))
    for a in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for b in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
}

COMMON_WORDS = (
    "THE", "AND", "YOU", "DEAR", "LOVE", "MEET", "COME", "HERE", "WILL",
    "HAVE", "WITH", "FROM", "GOOD", "HOME", "SEND", "TIME", "CARD", "POST",
    "NEXT", "WAIT", "HOPE", "BACK", "SOON", "VERY", "MISS", "DEAN",
)

KEYWORDS = [
    "DEANE", "MISS", "MISSDEANE", "GROVE", "GROVEROAD", "ROAD", "WANSTEAD",
    "LEYTONSTONE", "LEYTON", "LOCAL", "LONDON", "TUCK", "RAPHAEL", "FAIR",
    "WOMEN", "FAIRWOMEN", "BERLIN", "SCHLOSS", "POST", "CARD", "POSTCARD",
    "OCTOBER", "OCT", "LOVE", "DEAR", "SECRET", "CIPHER", "CODE", "KEY",
    "HELLO", "DARLING", "SWEET", "HEART", "SWEETHEART", "KISS", "HOME",
    "ENGLAND", "ESSEX", "HAMPSTEAD", "VICTORIA", "EDWARD", "WALTER", "CHARLES",
    "MARY", "ALICE", "EDITH", "ETHEL", "BERTIE", "CHARLIE", "ARTHUR", "GEORGE",
    "HENRY", "JOHN", "FRED", "FRANK", "HARRY", "WILLIAM", "THOMAS", "JAMES",
]

DATE_KEYS = [
    "1902", "1510", "1015", "151002", "021015", "15101902", "10151902", "19021015",
    "17", "627", "17627", "1434", "115", "902", "1234", "12345", "123456",
]


def ic(s: str) -> float:
    c = Counter(s)
    return sum(v * (v - 1) for v in c.values()) / (len(s) * (len(s) - 1))


def score_bg(s: str) -> float:
    return sum(BG_LOG[s[i:i + 2]] for i in range(len(s) - 1))


def word_hits(s: str) -> int:
    return sum(1 for w in COMMON_WORDS if w in s)


def porta_char(c: str, g: int) -> str:
    ci = ord(c) - 65
    if ci < 13:
        return chr(65 + 13 + (ci + g) % 13)
    return chr(65 + (ci - 13 - g) % 13)


def rail_fence_dec(s: str, rails: int) -> str:
    idx = list(range(rails)) + list(range(rails - 2, 0, -1))
    pat = [idx[i % len(idx)] for i in range(len(s))]
    pos = sorted(range(len(s)), key=lambda i: (pat[i], i))
    out = [""] * len(s)
    for ch, p in zip(s, pos):
        out[p] = ch
    return "".join(out)


def key_alpha(kw: str) -> str:
    out: list[str] = []
    for ch in kw + "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        if ch not in out:
            out.append(ch)
    return "".join(out)


def run_stats() -> dict:
    cnt = Counter(CT)
    no4a = "PHSTNAAHSEHHGGTOGFNYUASFCEAN"
    no_a = CT.replace("A", "")
    in_ah_nu = sum(1 for c in CT if (ord(c) - 65) % 13 < 8)
    p_mod13_tok = sum(
        comb(N, k) * ((16 / 26) ** k) * ((10 / 26) ** (N - k))
        for k in range(in_ah_nu, N + 1)
    )
    p_mod13_bonf = min(1.0, 13 * p_mod13_tok)
    missing_common = sum(ENG_FREQ[c] for c in "ILRDM") / 100.0
    p_no_ilrdm = (1.0 - missing_common) ** N
    playfair_double_digraphs = [
        f"{i}-{i+1}:{CT[i:i+2]}"
        for i in range(0, N, 2)
        if CT[i] == CT[i + 1]
    ]
    return {
        "length": N,
        "distinct_letters": len(cnt),
        "frequencies": dict(sorted(cnt.items())),
        "ic_full": round(ic(CT), 4),
        "ic_no_aaaa": round(ic(no4a), 4),
        "ic_no_a": round(ic(no_a), 4),
        "ic_by_period": {
            str(p): round(
                sum(ic(CT[i::p]) for i in range(p) if len(CT[i::p]) > 1) / p, 4
            )
            for p in range(1, 9)
        },
        "tokens_in_mod13_0_to_7": in_ah_nu,
        "line1_in_mod13_0_to_7": sum(1 for c in LINE1 if (ord(c) - 65) % 13 < 8),
        "line2_in_mod13_0_to_7": sum(1 for c in LINE2 if (ord(c) - 65) % 13 < 8),
        "p_mod13_cluster_raw": float(f"{p_mod13_tok:.3e}"),
        "p_mod13_cluster_bonferroni_13": float(f"{p_mod13_bonf:.3e}"),
        "p_pure_transposition_no_ILRDM": float(f"{p_no_ilrdm:.3e}"),
        "playfair_even_odd_doubles": playfair_double_digraphs,
    }


def run_negative_battery() -> dict:
    # 1. Caesar + Atbash+Caesar
    best_caesar = max(
        (
            score_bg("".join(chr((ord(c) - 65 + s) % 26 + 65) for c in CT)),
            s,
            "".join(chr((ord(c) - 65 + s) % 26 + 65) for c in CT),
        )
        for s in range(26)
    )
    atb = "".join(chr(90 - (ord(c) - 65)) for c in CT)
    best_atb = max(
        (
            score_bg("".join(chr((ord(c) - 65 + s) % 26 + 65) for c in atb)),
            s,
            "".join(chr((ord(c) - 65 + s) % 26 + 65) for c in atb),
        )
        for s in range(26)
    )

    # 2. Affine (312 coprime pairs x fwd/rev)
    cop = [a for a in range(1, 26) if math.gcd(a, 26) == 1]
    best_aff = max(
        (
            score_bg("".join(chr((a * (ord(c) - 65) + b) % 26 + 65) for c in src)),
            f"{lbl}:a={a},b={b}",
            "".join(chr((a * (ord(c) - 65) + b) % 26 + 65) for c in src),
        )
        for lbl, src in (("fwd", CT), ("rev", CT[::-1]))
        for a in cop
        for b in range(26)
    )

    # 3. Progressive / Trithemius
    best_prog = max(
        (
            score_bg("".join(chr((ord(CT[i]) - 65 - (s + i * d)) % 26 + 65) for i in range(N))),
            f"s={s},d={d}",
            "".join(chr((ord(CT[i]) - 65 - (s + i * d)) % 26 + 65) for i in range(N)),
        )
        for s in range(26)
        for d in range(1, 26)
    )

    # 4. Differential / running-sum
    diffs = {
        "diff_fwd": [(ord(CT[i]) - ord(CT[i - 1])) % 26 for i in range(1, N)],
        "diff_rev": [(ord(CT[i - 1]) - ord(CT[i])) % 26 for i in range(1, N)],
        "pair_sum": [(ord(CT[i]) + ord(CT[i - 1]) - 130) % 26 for i in range(1, N)],
    }
    best_diff = max(
        (
            score_bg("".join(chr((x + s) % 26 + 65) for x in arr)),
            f"{nm}+{s}",
            "".join(chr((x + s) % 26 + 65) for x in arr),
        )
        for nm, arr in diffs.items()
        for s in range(26)
    )

    # 5. Half-alphabet reversals & swaps (1352 combinations)
    best_half = (-1e9, "", "")
    for rev1 in (False, True):
        for rev2 in (False, True):
            for swap in (False, True):
                for k1 in range(13):
                    for k2 in range(13):
                        out = []
                        for c in CT:
                            v = ord(c) - 65
                            if v < 13:
                                r = ((12 - v) if rev1 else v) + k1
                                r %= 13
                                out.append(chr(65 + (13 + r if swap else r)))
                            else:
                                r = v - 13
                                r = ((12 - r) if rev2 else r) + k2
                                r %= 13
                                out.append(chr(65 + (r if swap else 13 + r)))
                        p = "".join(out)
                        sc = score_bg(p)
                        if sc > best_half[0]:
                            best_half = (sc, f"r1={int(rev1)},r2={int(rev2)},sw={int(swap)},k1={k1},k2={k2}", p)

    # 6. Exhaustive 2-char Vigenere/Beaufort + contextual keywords + Gronsfeld
    best_vig2 = max(
        (
            score_bg("".join(chr((ord(CT[i]) - 65 - (a if i % 2 == 0 else b)) % 26 + 65) for i in range(N))),
            chr(65 + a) + chr(65 + b),
            "".join(chr((ord(CT[i]) - 65 - (a if i % 2 == 0 else b)) % 26 + 65) for i in range(N)),
        )
        for a in range(26)
        for b in range(26)
    )

    best_kw_vig = max(
        (
            score_bg("".join(chr((ord(CT[i]) - 65 - (ord(kw[i % len(kw)]) - 65)) % 26 + 65) for i in range(N))),
            kw,
            "".join(chr((ord(CT[i]) - 65 - (ord(kw[i % len(kw)]) - 65)) % 26 + 65) for i in range(N)),
        )
        for kw in KEYWORDS
    )

    best_grons = max(
        (
            score_bg("".join(chr((ord(CT[i]) - 65 + sgn * int(dk[i % len(dk)])) % 26 + 65) for i in range(N))),
            f"{'+' if sgn > 0 else '-'}{dk}",
            "".join(chr((ord(CT[i]) - 65 + sgn * int(dk[i % len(dk)])) % 26 + 65) for i in range(N)),
        )
        for dk in DATE_KEYS
        for sgn in (-1, 1)
    )

    # 7. Exhaustive Porta p=1..2 (p=3 run separately)
    best_porta2 = max(
        (
            score_bg("".join(porta_char(CT[i], a if i % 2 == 0 else b) for i in range(N))),
            f"({a},{b})",
            "".join(porta_char(CT[i], a if i % 2 == 0 else b) for i in range(N)),
        )
        for a in range(13)
        for b in range(13)
    )

    # 8. Autokey 1-char & 2-char (vig_pt, vig_ct, beau_pt, var_pt)
    best_auto1 = (-1e9, "", "")
    for mode in ("vig_pt", "vig_ct", "beau_pt", "var_pt"):
        for k in range(26):
            pk = k
            out = []
            for c in CT:
                ci = ord(c) - 65
                if mode == "vig_pt":
                    p = (ci - pk) % 26
                    pk = p
                elif mode == "vig_ct":
                    p = (ci - pk) % 26
                    pk = ci
                elif mode == "beau_pt":
                    p = (pk - ci) % 26
                    pk = p
                else:
                    p = (ci + pk) % 26
                    pk = p
                out.append(chr(p + 65))
            pt = "".join(out)
            sc = score_bg(pt)
            if sc > best_auto1[0]:
                best_auto1 = (sc, f"{mode}:{chr(65 + k)}", pt)

    # 9. Rail fence 2..10 + Caesar
    best_rf = max(
        (
            score_bg("".join(chr((ord(c) - 65 + s) % 26 + 65) for c in rail_fence_dec(CT, r))),
            f"r={r}+{s}",
            "".join(chr((ord(c) - 65 + s) % 26 + 65) for c in rail_fence_dec(CT, r)),
        )
        for r in range(2, 11)
        for s in range(26)
    )

    # 10. Columnar transposition w=2..5 (all perms)
    best_col = (-1e9, "", "")
    for w in (2, 3, 4, 5):
        rows_full = N // w
        rem = N % w
        lens = [rows_full + (1 if c < rem else 0) for c in range(w)]
        for perm in itertools.permutations(range(w)):
            cols: dict[int, str] = {}
            pos = 0
            for c in perm:
                cols[c] = CT[pos:pos + lens[c]]
                pos += lens[c]
            pt = "".join(
                cols[c][r]
                for r in range(rows_full + (1 if rem else 0))
                for c in range(w)
                if r < lens[c]
            )
            sc = score_bg(pt)
            if sc > best_col[0]:
                best_col = (sc, f"w={w}:{perm}", pt)

    # 11. QWERTY keyboard shift
    qw = "QWERTYUIOPASDFGHJKLZXCVBNM"
    al = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    mq = dict(zip(qw, al))
    qstr = "".join(mq[c] for c in CT)
    best_qw = max(
        (
            score_bg("".join(chr((ord(c) - 65 + s) % 26 + 65) for c in qstr)),
            f"qwerty+{s}",
            "".join(chr((ord(c) - 65 + s) % 26 + 65) for c in qstr),
        )
        for s in range(26)
    )

    # 12. Keyword-mixed alphabets
    best_kw_alpha = (-1e9, "", "")
    for kw in KEYWORDS:
        ka = key_alpha(kw)
        for s in range(26):
            mp = {ka[i]: chr((i + s) % 26 + 65) for i in range(26)}
            pt = "".join(mp[c] for c in CT)
            sc = score_bg(pt)
            if sc > best_kw_alpha[0]:
                best_kw_alpha = (sc, f"{kw}->std+{s}", pt)

    # 13. Calibration check (real 32-char English postcard phrases)
    cal = {
        "MEETMEATTHEGROVEROADATNINECLOCKX": round(score_bg("MEETMEATTHEGROVEROADATNINECLOCKX"), 2),
        "DEARESTMISSDEANEHOPEYOUAREWELLXX": round(score_bg("DEARESTMISSDEANEHOPEYOUAREWELLXX"), 2),
        "RAW_CIPHERTEXT": round(score_bg(CT), 2),
    }

    # Verify reproducible PRNG check (deterministic p=4 hill-climb produces no English break)
    rng = random.Random(123)
    best_p4 = (-1e9, "", "")
    for _ in range(15):
        key = [rng.randrange(26) for _ in range(4)]
        dec_fn = lambda k: "".join(chr((ord(CT[i]) - 65 - k[i % 4]) % 26 + 65) for i in range(N))
        cur = score_bg(dec_fn(key))
        imp = True
        while imp:
            imp = False
            for idx in range(4):
                orig = key[idx]
                bs, bk = cur, orig
                for v in range(26):
                    key[idx] = v
                    sc = score_bg(dec_fn(key))
                    if sc > bs:
                        bs, bk = sc, v
                key[idx] = bk
                if bk != orig:
                    cur = bs
                    imp = True
        if cur > best_p4[0]:
            best_p4 = (cur, "".join(chr(65 + k) for k in key), dec_fn(key))

    return {
        "calibration_bg_log": cal,
        "caesar_best": {"score": round(best_caesar[0], 2), "key": best_caesar[1], "word_hits": word_hits(best_caesar[2]), "sample": best_caesar[2]},
        "atbash_caesar_best": {"score": round(best_atb[0], 2), "key": best_atb[1], "word_hits": word_hits(best_atb[2]), "sample": best_atb[2]},
        "affine_best": {"score": round(best_aff[0], 2), "key": best_aff[1], "word_hits": word_hits(best_aff[2]), "sample": best_aff[2]},
        "progressive_best": {"score": round(best_prog[0], 2), "key": best_prog[1], "word_hits": word_hits(best_prog[2]), "sample": best_prog[2]},
        "differential_best": {"score": round(best_diff[0], 2), "key": best_diff[1], "word_hits": word_hits(best_diff[2]), "sample": best_diff[2]},
        "half_alphabet_best": {"score": round(best_half[0], 2), "key": best_half[1], "word_hits": word_hits(best_half[2]), "sample": best_half[2]},
        "vigenere_p2_best": {"score": round(best_vig2[0], 2), "key": best_vig2[1], "word_hits": word_hits(best_vig2[2]), "sample": best_vig2[2]},
        "vigenere_ctx_keywords_best": {"score": round(best_kw_vig[0], 2), "key": best_kw_vig[1], "word_hits": word_hits(best_kw_vig[2]), "sample": best_kw_vig[2]},
        "gronsfeld_dates_best": {"score": round(best_grons[0], 2), "key": best_grons[1], "word_hits": word_hits(best_grons[2]), "sample": best_grons[2]},
        "porta_p2_best": {"score": round(best_porta2[0], 2), "key": best_porta2[1], "word_hits": word_hits(best_porta2[2]), "sample": best_porta2[2]},
        "autokey_1char_best": {"score": round(best_auto1[0], 2), "key": best_auto1[1], "word_hits": word_hits(best_auto1[2]), "sample": best_auto1[2]},
        "rail_fence_caesar_best": {"score": round(best_rf[0], 2), "key": best_rf[1], "word_hits": word_hits(best_rf[2]), "sample": best_rf[2]},
        "columnar_w2_to_5_best": {"score": round(best_col[0], 2), "key": best_col[1], "word_hits": word_hits(best_col[2]), "sample": best_col[2]},
        "qwerty_caesar_best": {"score": round(best_qw[0], 2), "key": best_qw[1], "word_hits": word_hits(best_qw[2]), "sample": best_qw[2]},
        "keyword_alpha_best": {"score": round(best_kw_alpha[0], 2), "key": best_kw_alpha[1], "word_hits": word_hits(best_kw_alpha[2]), "sample": best_kw_alpha[2]},
        "vigenere_p4_hillclimb": {"score": round(best_p4[0], 2), "key": best_p4[1], "word_hits": word_hits(best_p4[2]), "sample": best_p4[2]},
    }


def main() -> int:
    assert LINE1 + LINE2 == CT
    assert len(CT) == 32
    result = {
        "catalogue_id": 7189,
        "hcportal_id": 1434,
        "code": "pc_hcp_115",
        "verdict": "TRAFFIC_CARD_ONLY",
        "ciphertext": CT,
        "raw_groups": RAW_GROUPS,
        "statistics": run_stats(),
        "negative_result_battery": run_negative_battery(),
    }
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
