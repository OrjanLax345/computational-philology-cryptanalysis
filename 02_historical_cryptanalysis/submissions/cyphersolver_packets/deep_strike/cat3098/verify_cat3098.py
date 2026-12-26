#!/usr/bin/env python3
"""Standalone read-only verifier for SHD 1K686 March 4-6, 1915 HU v HR
messages: Catalogue #3098 (1045), #3097 (1040), and linked sibling #3311 (0940).

Attribution: Google Gemini (via Google Antigravity)
License: MIT (code and analysis only; primary historical transcripts belong to
SHD 1K686 / The WWI Cipher Repository).

Usage:
    python verify_cat3098.py               # Read-only verification (exits 0)
    python verify_cat3098.py --write-json  # Regenerate cat3098_verified.json
"""
import argparse
import base64
import json
import math
import random
import zlib
from collections import Counter
from pathlib import Path

ALPHA25 = "ABCDEFGHIKLMNOPQRSTUVWXYZ"  # 25-letter ABC alphabet (I=J)
IDX25 = {c: i for i, c in enumerate(ALPHA25)}
ALPHA26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
IDX26 = {c: i for i, c in enumerate(ALPHA26)}

# Verbatim transcripts extracted directly from ww1ciphers.com (SHD 1K686)
TARGETS = {
    "cat3098_1045": {
        "catalogue_id": 3098,
        "slug": "shd-1k686-134-19150304-hu-v-hr-1045-abc",
        "date": "1915-03-04",
        "intercept_station": "Verdun",
        "header": '4 MARS ( de VERDUN ) 9 h 45 HU v HR I045 CHI 43:',
        "grouped": 'AXNNB GLOLN XXLNU EGYHN IRKAN VZYZD QENEW OILLR PPU',
        "ciphertext": 'AXNNBGLOLNXXLNUEGYHNIRKANVZYZDQENEWOILLRPPU',
    },
    "cat3097_1040": {
        "catalogue_id": 3097,
        "slug": "shd-1k686-134-19150304-hu-v-hr-1040-abc",
        "date": "1915-03-04",
        "intercept_station": "Toul",
        "header": '4 MARS ( de TOUL ) 9 h 53 HU v HR I040 CHI 38:',
        "grouped": 'RLABX FOELE KZPAU FUAMR LMAFF UMXAZ MWUCE KWN',
        "ciphertext": 'RLABXFOELEKZPAUFUAMRLMAFFUMXAZMWUCEKWN',
    },
    "cat3311_0940": {
        "catalogue_id": 3311,
        "slug": "shd-1k686-134-19150306-hu-v-hr-0940-unidentified",
        "date": "1915-03-06",
        "intercept_station": "Eiffel Tower (FL)",
        "header": 'du 6 MARS , le 6 MARS ( FL ) 9 h IO HU v HR 0940 CHI 39:',
        "grouped": 'ARXMB XXAYM LEQRD MBRFL BAZML FAEEE VOREN ODAR',
        "ciphertext": 'ARXMBXXAYMLEQRDMBRFLBAZMLFAEEEVORENODAR',
    },
}

# Contemporaneous solved SHD 1K686 positive controls using MAR04_18
POSITIVE_CONTROLS = {
    "do_bf_1615": {
        "slug": "shd-1k686-134-19150304-do-v-bf-1615-abc",
        "date": "1915-03-04",
        "mode": "1T ABC (variant V01)",
        "header": '27 GROUPES 15h53 DO V BF 1615 ZIF 134',
        "ciphertext": 'WLMFGKGRCCGDYNCRNNBDEESPBHCEXGRNBELEADBRUUOIBGCOOFIKHBHGSFOKBPFSIMOYCGGFIUTGWPVKUPXCKCPFVXTEUUGCSRTWVPGCZWSFOOGDUASOFRTKSFTFUFBEBOFOCK',
        "expected_prefix": "RAPPORTFEBRUARUNDANGABEUEBEREISENBAHNFAHRTUND",
    },
    "bf_do_1035": {
        "slug": "shd-1k686-134-19150306-bf-v-do-0941-double-transposition",
        "date": "1915-03-06",
        "mode": "2T Ubchi + ABC + 3 nulls XYZ (variant V09)",
        "header": '6 MARS de BESANCON 9 h 41. BF v DO 1035 ZIF 64',
        "ciphertext": 'TCDOIPVNEVUVUGOVFNNLOZBSEXKEIMITTPEPTYAVSBIEKKIVTTIHCFPETFTSKIVU',
        "expected_mid_suffix": "XYZ",
        "expected_prefix": "BITTEMITTEILULGVONERGEBNISDERHEUTIGENORTSBEST",
    },
}

# Seven contemporaneous Feb-Mar 1915 SHD 1K686 solved ABC siblings (558 letters total)
# used as the empirical unigram control alongside textbook German ABC(0,1,2).
SHD_ABC_SIBLINGS_7 = [
    ('shd-1k686-134-19150221-tl-v-bf-1100-abc', 'GKUTVKIMNOHSRGVHUHRIYXIKFBUUGZGTZWPTZTTXHOZUTKMUTPYIFFV'),
    ('shd-1k686-134-19150228-zn-v-pm-1645-abc', 'GUZGYVGZTFWIDYIOLDUVHETBYLRHSOPTIKHSSFEFTOFFSBPOPVOIGVZTOTCVNGEPLXYTTHPDNATWPPWVUGSHUFRTWHEOBFPWFFFUF'),
    ('shd-1k686-134-19150306-bf-v-do-1050-abc', 'NKOVITKRENCTETAVIBEEIUTTKSPLFCTSVFVIVIPGTIIETOPDFKSNUEUMVOPHV'),
    ('shd-1k686-134-19150307-do-v-bf-1715-abc', 'UICGIKEZGLWTCRNFXTBEHDNTCSNGERHNZMEGEXGHYIOGOOKYVCBFIUPGUIUEUZPIBIPYQPGOQVZLGDNSEAFELWFBGQTGFSSMYFSADGEEVCOFHKWTEFVV'),
    ('shd-1k686-134-19150315-do-v-bf-1645-abc', 'NKUVIPBEGTENPVEEEEFOIKOFFSBHGLOGFCGBNHPLEIDSSSEFUOGUO'),
    ('shd-1k686-134-19150316-bf-v-do-1136-abc', 'WZUOQGOKHESMNKTLAEUAUSTOPEHUFOBKOVGVYYEVGORENXGFQTHFOEOISIKSS'),
    ('shd-1k686-134-19150320-hr-v-cu-1030-abc', 'RUFGGVCHUPEOGLOKLFPEUYTOMFLEBRPNEINPYINDASFLUKKUNLPERTWOFUZOGUBFETEDTOVMVMUPXERFIEBOGTWPOGIVLZTITWBFLBOSFMPEOGI'),
]

# Known SHD 1K686 keys active in early-to-late March 1915
MAR04_18 = [3, 8, 2, 4, 9, 14, 13, 7, 10, 6, 15, 1, 16, 17, 11, 5, 18, 12]
MAR04_10_ZB = [10, 1, 7, 4, 6, 5, 2, 9, 3, 8]
MAR20_19 = [8, 16, 1, 10, 9, 4, 11, 14, 2, 18, 12, 3, 5, 15, 17, 13, 6, 19, 7]

# Textbook German 25-letter unigram distribution (I=J)
GER_UNI = {
    "E": 0.174, "N": 0.098, "I": 0.079, "S": 0.073, "R": 0.070, "A": 0.065,
    "T": 0.061, "D": 0.051, "H": 0.048, "U": 0.044, "L": 0.034, "C": 0.031,
    "G": 0.030, "M": 0.025, "O": 0.025, "B": 0.019, "W": 0.019, "F": 0.017,
    "K": 0.012, "Z": 0.011, "P": 0.008, "V": 0.007, "X": 0.001, "Y": 0.001, "Q": 0.001,
}
ABC_PROB = [
    (GER_UNI[ALPHA25[i]] + GER_UNI[ALPHA25[(i - 1) % 25]] + GER_UNI[ALPHA25[(i - 2) % 25]]) / 3.0
    for i in range(25)
]

# Reference European S+T plaintext frequencies (for language-swap exclusion)
EUROPEAN_ST_RATES = {
    "German": 0.134,
    "French": 0.152,
    "English": 0.154,
    "Italian": 0.112,
    "Latin": 0.154,
    "Polish": 0.083,
    "Russian_translit": 0.118,
}

# Top 2,500 German trigrams (98.3% probability mass, derived from
# dbourdeau/cyphersolver lang/lexicons/de.json.gz on 25-letter alphabet I=J)
TRIGRAM_FLOOR = -22.027151
TRIGRAM_B64 = (
    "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"
)


def load_trigram_scorer():
    raw = zlib.decompress(base64.b64decode(TRIGRAM_B64)).decode("ascii")
    lt = {}
    for item in raw.split(","):
        k, v = item.split(":")
        lt[k] = -int(v) / 100.0
    assert len(lt) == 2500

    def score(s):
        s25 = s.replace("J", "I")
        n = len(s25) - 2
        if n <= 0:
            return TRIGRAM_FLOOR
        return sum(lt.get(s25[i:i + 3], TRIGRAM_FLOOR) for i in range(n)) / n

    return score


def unshift_abc(s, shifts=(0, 1, 2), offset=0):
    m = len(shifts)
    return "".join(
        ALPHA25[(IDX25[c] - shifts[(i + offset) % m]) % 25]
        for i, c in enumerate(s)
    )


def col_dec(ct, key, col_dir="down", read_mode="row", inv_perm=False):
    n, w = len(ct), len(key)
    rows, rem = divmod(n, w)
    col_len = [rows + (1 if c < rem else 0) for c in range(w)]
    order = [k - 1 for k in key] if inv_perm else sorted(range(w), key=lambda c: key[c])
    cols = [""] * w
    pos = 0
    for c in order:
        length = col_len[c]
        chunk = ct[pos:pos + length]
        pos += length
        if col_dir == "up":
            chunk = chunk[::-1]
        cols[c] = chunk
    max_r = rows + (1 if rem else 0)
    rng = range(w) if read_mode == "row" else range(w - 1, -1, -1)
    return "".join(cols[c][r] for r in range(max_r) for c in rng if r < len(cols[c]))


def build_16_variants():
    """Explicit pre-registered 16-variant transposition grid (V01..V16):
    2 pass modes (1T with 0 nulls, 2T with 3 end-nulls)
    x 2 key interpretations (std column ranks, inv_perm column indices)
    x 2 column fill directions (down, up)
    x 2 row read directions (row_lr, row_rl),
    each followed by standard -ABC(0,1,2) unshifting.
    """
    variants = []
    idx = 1
    for mode, nulls in (("1T", 0), ("2T", 3)):
        for inv_perm in (False, True):
            for col_dir in ("down", "up"):
                for read_mode in ("row", "row_rl"):
                    variants.append({
                        "id": f"V{idx:02d}",
                        "mode": mode,
                        "nulls_between_passes": nulls,
                        "key_order": "inv_perm" if inv_perm else "std",
                        "inv_perm": inv_perm,
                        "col_dir": col_dir,
                        "read_mode": read_mode,
                    })
                    idx += 1
    assert len(variants) == 16
    return variants


def apply_variant(ct, key, v):
    p = col_dec(ct, key, v["col_dir"], v["read_mode"], v["inv_perm"])
    if v["mode"] == "2T":
        ne = v["nulls_between_passes"]
        p = col_dec(p[:-ne] if ne else p, key, v["col_dir"], v["read_mode"], v["inv_perm"])
    return unshift_abc(p, (0, 1, 2), 0)


def ic(s):
    n = len(s)
    c = Counter(s)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1)) if n > 1 else 0.0


def chi2_probs(s, probs):
    n = len(s)
    c = Counter(s)
    return sum((c[ALPHA25[i]] - n * probs[i]) ** 2 / (n * probs[i]) for i in range(25))


def cos_probs(s, probs):
    c = Counter(s)
    v = [c[ch] for ch in ALPHA25]
    n1 = sum(x * x for x in v) ** 0.5
    n2 = sum(x * x for x in probs) ** 0.5
    return sum(v[i] * probs[i] for i in range(25)) / (n1 * n2)


def cos_strings(s1, s2):
    c1, c2 = Counter(s1), Counter(s2)
    dot = sum(c1[ch] * c2[ch] for ch in ALPHA26)
    n1 = sum(c1[ch] ** 2 for ch in ALPHA26) ** 0.5
    n2 = sum(c2[ch] ** 2 for ch in ALPHA26) ** 0.5
    return dot / (n1 * n2)


def run_verification():
    score_t = load_trigram_scorer()
    variants = build_16_variants()

    ct_1045 = TARGETS["cat3098_1045"]["ciphertext"]
    ct_1040 = TARGETS["cat3097_1040"]["ciphertext"]
    ct_0940 = TARGETS["cat3311_0940"]["ciphertext"]
    both_mar4 = ct_1040 + ct_1045
    all3_hu_hr = ct_1040 + ct_1045 + ct_0940

    assert len(ct_1045) == 43 and "J" not in ct_1045
    assert len(ct_1040) == 38 and "J" not in ct_1040
    assert len(ct_0940) == 39 and "J" not in ct_0940
    assert len(both_mar4) == 81 and len(all3_hu_hr) == 120

    # Verify empirical sibling corpora
    pool_558 = "".join(ct for _, ct in SHD_ABC_SIBLINGS_7)
    assert len(pool_558) == 558 and "J" not in pool_558
    pool_756 = (
        pool_558
        + POSITIVE_CONTROLS["do_bf_1615"]["ciphertext"]
        + POSITIVE_CONTROLS["bf_do_1035"]["ciphertext"]
    )
    assert len(pool_756) == 756 and "J" not in pool_756

    c558 = Counter(pool_558)
    c756 = Counter(pool_756)
    assert min(c558[ch] for ch in ALPHA25) >= 5
    emp_558_prob = [c558[ch] / len(pool_558) for ch in ALPHA25]
    emp_756_prob = [c756[ch] / len(pool_756) for ch in ALPHA25]
    unif_25_prob = [1.0 / 25.0] * 25

    # 1. Positive controls
    pc1 = POSITIVE_CONTROLS["do_bf_1615"]
    pt_pc1 = apply_variant(pc1["ciphertext"], MAR04_18, variants[0])  # V01
    assert pt_pc1.startswith(pc1["expected_prefix"])
    sc_pc1 = score_t(pt_pc1)

    pc2 = POSITIVE_CONTROLS["bf_do_1035"]
    mid_pc2 = col_dec(pc2["ciphertext"], MAR04_18, "down", "row", False)
    assert mid_pc2.endswith(pc2["expected_mid_suffix"])
    pt_pc2 = apply_variant(pc2["ciphertext"], MAR04_18, variants[8])  # V09
    assert pt_pc2.startswith(pc2["expected_prefix"])
    sc_pc2 = score_t(pt_pc2)

    pos_results = {
        "do_bf_1615": {
            "length": len(pc1["ciphertext"]),
            "variant": "V01",
            "trigram_score": round(sc_pc1, 3),
            "chi2_ger_abc": round(chi2_probs(pc1["ciphertext"], ABC_PROB), 1),
            "cos_ger_abc": round(cos_probs(pc1["ciphertext"], ABC_PROB), 3),
            "chi2_emp_558": round(chi2_probs(pc1["ciphertext"], emp_558_prob), 1),
            "cos_emp_558": round(cos_probs(pc1["ciphertext"], emp_558_prob), 3),
            "plaintext_prefix": pt_pc1[:45],
            "passed": True,
        },
        "bf_do_1035": {
            "length": len(pc2["ciphertext"]),
            "variant": "V09",
            "intermediate_suffix": mid_pc2[-3:],
            "trigram_score": round(sc_pc2, 3),
            "chi2_ger_abc": round(chi2_probs(pc2["ciphertext"], ABC_PROB), 1),
            "cos_ger_abc": round(cos_probs(pc2["ciphertext"], ABC_PROB), 3),
            "chi2_emp_558": round(chi2_probs(pc2["ciphertext"], emp_558_prob), 1),
            "cos_emp_558": round(cos_probs(pc2["ciphertext"], emp_558_prob), 3),
            "plaintext_prefix": pt_pc2[:45],
            "passed": True,
        },
    }

    # 2. Pre-registered 16-variant MAR04_18 sweep vs 200 random 18-column keys
    rng_keys = random.Random(20261226)
    random_keys = []
    for _ in range(200):
        rk = list(range(1, 19))
        rng_keys.shuffle(rk)
        random_keys.append(rk)

    sweep_16 = {}
    for key_name, meta in TARGETS.items():
        ct = meta["ciphertext"]
        v_rows = []
        for v in variants:
            pt = apply_variant(ct, MAR04_18, v)
            sc = score_t(pt)
            v_rows.append({
                "id": v["id"],
                "mode": v["mode"],
                "key_order": v["key_order"],
                "col_dir": v["col_dir"],
                "read_mode": v["read_mode"],
                "nulls": v["nulls_between_passes"],
                "trigram_score": round(sc, 3),
                "output": pt,
            })
        best_real = max(v_rows, key=lambda r: r["trigram_score"])
        rand_bests = []
        for rk in random_keys:
            rb = max(score_t(apply_variant(ct, rk, v)) for v in variants)
            rand_bests.append(rb)
        rand_bests.sort(reverse=True)
        rank_p = sum(1 for x in rand_bests if x >= best_real["trigram_score"]) / len(rand_bests)
        assert best_real["trigram_score"] < rand_bests[0]
        assert best_real["trigram_score"] < sc_pc2 - 5.0
        sweep_16[key_name] = {
            "catalogue_id": meta["catalogue_id"],
            "length": len(ct),
            "mar04_18_best_variant": best_real["id"],
            "mar04_18_best_score": best_real["trigram_score"],
            "mar04_18_best_output": best_real["output"],
            "random_200_best_score": round(rand_bests[0], 3),
            "random_200_median_score": round(rand_bests[len(rand_bests) // 2], 3),
            "random_200_rank_p": round(rank_p, 3),
            "all_16_variants": v_rows,
        }

    # 3. Extended deterministic negative sweeps (offsets, shifted ABC, alternate keys, Caesar/Affine, Autokey)
    extended_neg = {}
    for key_name, meta in TARGETS.items():
        ct = meta["ciphertext"]
        best_rot = (-999.0, "")
        for rot in range(18):
            rk = MAR04_18[rot:] + MAR04_18[:rot]
            p1 = col_dec(ct, rk)
            p2 = col_dec(p1[:-3], rk)
            for tag, p in (("1T", p1), ("2T_ne3", p2)):
                for off in range(3):
                    sc = score_t(unshift_abc(p, (0, 1, 2), off))
                    if sc > best_rot[0]:
                        best_rot = (sc, f"rot={rot}|{tag}|off={off}")
        p1 = col_dec(ct, MAR04_18)
        p2 = col_dec(p1[:-3], MAR04_18)
        best_shabc = (-999.0, "")
        for tag, p in (("raw", ct), ("1T", p1), ("2T_ne3", p2)):
            for k in range(25):
                for d in (1, -1):
                    for off in range(3):
                        u = unshift_abc(p, (k, (k + d) % 25, (k + 2 * d) % 25), off)
                        sc = score_t(u)
                        if sc > best_shabc[0]:
                            best_shabc = (sc, f"{tag}|k={k}|d={d}|off={off}")
        best_alt = (-999.0, "")
        for kname, key in (("MAR04_10_ZB", MAR04_10_ZB), ("MAR20_19", MAR20_19)):
            q1 = col_dec(ct, key)
            q2 = col_dec(q1[:-3], key)
            for tag, p in (("1T", q1), ("2T_ne3", q2)):
                for sub_tag, u in (("ABC", unshift_abc(p)), ("PLAIN", p)):
                    sc = score_t(u)
                    if sc > best_alt[0]:
                        best_alt = (sc, f"{kname}|{tag}|{sub_tag}")
        best_aff = (-999.0, "")
        for tag, p in (("raw", ct), ("rev", ct[::-1]), ("1T", p1), ("2T_ne3", p2)):
            for a in range(1, 25):
                if math.gcd(a, 25) != 1:
                    continue
                for b in range(25):
                    u = "".join(ALPHA25[(a * IDX25[c] + b) % 25] for c in p)
                    sc = score_t(u)
                    if sc > best_aff[0]:
                        best_aff = (sc, f"{tag}|aff25({a},{b})")
            for a in range(1, 26):
                if math.gcd(a, 26) != 1:
                    continue
                for b in range(26):
                    u = "".join(ALPHA26[(a * IDX26[c] + b) % 26] for c in p)
                    sc = score_t(u)
                    if sc > best_aff[0]:
                        best_aff = (sc, f"{tag}|aff26({a},{b})")
        best_ak = (-999.0, "")
        for mode in ("pt_ak", "ct_ak"):
            for k0 in range(25):
                pt_chars = []
                kv = k0
                for ch in ct:
                    ci = IDX25[ch]
                    pi = (ci - kv) % 25
                    pt_chars.append(ALPHA25[pi])
                    kv = pi if mode == "pt_ak" else ci
                sc = score_t("".join(pt_chars))
                if sc > best_ak[0]:
                    best_ak = (sc, f"{mode}:{ALPHA25[k0]}")
        extended_neg[key_name] = {
            "cyclic_rotations_best": {"score": round(best_rot[0], 3), "tag": best_rot[1]},
            "shifted_abc_best": {"score": round(best_shabc[0], 3), "tag": best_shabc[1]},
            "alt_march_keys_best": {"score": round(best_alt[0], 3), "tag": best_alt[1]},
            "caesar_affine_best": {"score": round(best_aff[0], 3), "tag": best_aff[1]},
            "autokey_1char_best": {"score": round(best_ak[0], 3), "tag": best_ak[1]},
        }
        for vdict in extended_neg[key_name].values():
            assert vdict["score"] < sc_pc2 - 2.5

    # 4. Transposition-independent Monte Carlo unigram rejection (10,000 trials, seed 42)
    models = {
        "GER_ABC": {
            "label": "Textbook German ABC(0,1,2) (25-letter I=J)",
            "probs": ABC_PROB,
        },
        "EMP_558": {
            "label": "Empirical 7-sibling SHD 1K686 Feb-Mar 1915 ABC corpus (558 letters)",
            "probs": emp_558_prob,
        },
        "EMP_756": {
            "label": "Empirical 9-sibling SHD 1K686 ABC corpus incl. Mar 4/6 controls (756 letters)",
            "probs": emp_756_prob,
        },
        "UNIF_25": {
            "label": "Uniform 25-letter alphabet (I=J)",
            "probs": unif_25_prob,
        },
    }
    slices = [
        ("cat3098_1045", ct_1045),
        ("cat3097_1040", ct_1040),
        ("pooled_mar4_81L", both_mar4),
        ("cat3311_0940", ct_0940),
        ("pooled_all3_120L", all3_hu_hr),
    ]

    mc_trials = 10000
    mc_results = {}
    for mkey, mdata in models.items():
        probs = mdata["probs"]
        rng_mc = random.Random(42)
        exp_st = probs[IDX25["S"]] + probs[IDX25["T"]]
        exp_xyz = probs[IDX25["X"]] + probs[IDX25["Y"]] + probs[IDX25["Z"]]
        slice_out = {}
        for sname, text in slices:
            n = len(text)
            oc2 = chi2_probs(text, probs)
            ocos = cos_probs(text, probs)
            oxyz = sum(text.count(ch) for ch in "XYZ")
            ost = text.count("S") + text.count("T")
            sims = [rng_mc.choices(ALPHA25, weights=probs, k=n) for _ in range(mc_trials)]
            p_c2 = sum(1 for sim in sims if chi2_probs(sim, probs) >= oc2) / mc_trials
            p_cos = sum(1 for sim in sims if cos_probs(sim, probs) <= ocos) / mc_trials
            p_xyz = sum(1 for sim in sims if sum(sim.count(ch) for ch in "XYZ") >= oxyz) / mc_trials
            p_st_mc = sum(1 for sim in sims if (sim.count("S") + sim.count("T")) <= ost) / mc_trials
            p_st_exact = (1.0 - exp_st) ** n
            slice_out[sname] = {
                "length": n,
                "ic": round(ic(text), 4),
                "chi2": round(oc2, 1),
                "p_chi2": round(p_c2, 4),
                "cos": round(ocos, 3),
                "p_cos": round(p_cos, 4),
                "xyz_count": oxyz,
                "xyz_pct": round(100.0 * oxyz / n, 1),
                "p_xyz": round(p_xyz, 4),
                "st_count": ost,
                "p_st_exact": float(f"{p_st_exact:.3e}"),
                "p_st_mc": round(p_st_mc, 4),
            }
        mc_results[mkey] = {
            "label": mdata["label"],
            "expected_st_pct": round(100.0 * exp_st, 2),
            "expected_xyz_pct": round(100.0 * exp_xyz, 2),
            "slices": slice_out,
        }

    for mkey in ("GER_ABC", "EMP_558", "EMP_756"):
        assert mc_results[mkey]["slices"]["pooled_mar4_81L"]["p_chi2"] <= 0.0005
        assert mc_results[mkey]["slices"]["pooled_mar4_81L"]["p_st_exact"] < 1e-4
        assert mc_results[mkey]["slices"]["pooled_all3_120L"]["p_chi2"] == 0.0
        assert mc_results[mkey]["slices"]["pooled_all3_120L"]["p_st_exact"] < 1e-6

    # 5. Cross-message diagnostics & cipher-class exclusions
    def shared_ngrams(a, b, k):
        return sorted(set(a[i:i + k] for i in range(len(a) - k + 1)) & set(b[i:i + k] for i in range(len(b) - k + 1)))

    even_doubles_1045 = [
        [i, ct_1045[i:i + 2]]
        for i in range(0, len(ct_1045) - 1, 2)
        if ct_1045[i] == ct_1045[i + 1]
    ]
    assert even_doubles_1045 == [[2, "NN"], [10, "XX"], [40, "PP"]]

    euro_st_p = {
        lang: {
            "p_st_zero_81L": float(f"{(1.0 - rate) ** 81:.3e}"),
            "p_st_zero_120L": float(f"{(1.0 - rate) ** 120:.3e}"),
        }
        for lang, rate in EUROPEAN_ST_RATES.items()
    }

    structural = {
        "missing_letters_26": {
            "cat3098_1045": "".join(ch for ch in ALPHA26 if ch not in ct_1045),
            "cat3097_1040": "".join(ch for ch in ALPHA26 if ch not in ct_1040),
            "cat3311_0940": "".join(ch for ch in ALPHA26 if ch not in ct_0940),
            "pooled_mar4_81L": "".join(ch for ch in ALPHA26 if ch not in both_mar4),
            "pooled_all3_120L": "".join(ch for ch in ALPHA26 if ch not in all3_hu_hr),
        },
        "distinct_letters_pooled_120L": len(set(all3_hu_hr)),
        "pairwise_cosines": {
            "1040_vs_1045": round(cos_strings(ct_1040, ct_1045), 3),
            "1040_vs_0940": round(cos_strings(ct_1040, ct_0940), 3),
            "1045_vs_0940": round(cos_strings(ct_1045, ct_0940), 3),
        },
        "shared_ngrams": {
            "1040_vs_1045_bigrams": shared_ngrams(ct_1040, ct_1045, 2),
            "1040_vs_0940_bigrams": shared_ngrams(ct_1040, ct_0940, 2),
            "1045_vs_0940_bigrams": shared_ngrams(ct_1045, ct_0940, 2),
            "1040_vs_0940_trigrams": shared_ngrams(ct_1040, ct_0940, 3),
        },
        "playfair_exclusions": {
            "cat3098_length_odd": len(ct_1045) % 2 == 1,
            "cat3311_length_odd": len(ct_0940) % 2 == 1,
            "cat3098_even_index_doubled_digrams": even_doubles_1045,
        },
        "european_plaintext_st_zero_p": euro_st_p,
        "empirical_558_sibling_slugs": [slug for slug, _ in SHD_ABC_SIBLINGS_7],
        "empirical_558_letter_counts": {ch: c558[ch] for ch in ALPHA25},
        "pooled_120L_letter_counts": {ch: all3_hu_hr.count(ch) for ch in ALPHA26},
    }

    return {
        "attribution": "Google Gemini (via Google Antigravity)",
        "targets": TARGETS,
        "key_tested": {"name": "MAR04_18", "columns": 18, "ranks": MAR04_18},
        "scorer": {
            "type": "German 25-letter trigram log-probability (top 2,500 trigrams, 98.3% mass)",
            "source": "dbourdeau/cyphersolver lang/lexicons/de.json.gz",
            "floor": TRIGRAM_FLOOR,
        },
        "positive_controls": pos_results,
        "preregistered_16_variants": sweep_16,
        "extended_negative_sweeps": extended_neg,
        "monte_carlo_unigram_rejection": mc_results,
        "structural_and_cipher_class": structural,
    }


def main():
    parser = argparse.ArgumentParser(description="Verify Cat #3098/#3097/#3311 negative & structural results.")
    parser.add_argument("--write-json", action="store_true", help="Write cat3098_verified.json beside this script.")
    args = parser.parse_args()

    result = run_verification()
    json_path = Path(__file__).with_name("cat3098_verified.json")

    if args.write_json:
        json_path.write_text(json.dumps(result, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
        print(f"[WRITE] Wrote {json_path.name}")
    elif json_path.exists():
        existing = json.loads(json_path.read_text(encoding="utf-8"))
        assert existing == result, "Parity mismatch between verify_cat3098.py output and cat3098_verified.json!"
        print(f"[PARITY] Exact match with {json_path.name}")

    pc = result["positive_controls"]
    print(f"[PASS] POS1 DO v BF 1615 (1T ABC, V01):      tri={pc['do_bf_1615']['trigram_score']:.3f}, chi2_GER={pc['do_bf_1615']['chi2_ger_abc']:.1f}, chi2_EMP558={pc['do_bf_1615']['chi2_emp_558']:.1f}")
    print(f"[PASS] POS2 BF v DO 1035 (2T+XYZ ABC, V09):  tri={pc['bf_do_1035']['trigram_score']:.3f}, chi2_GER={pc['bf_do_1035']['chi2_ger_abc']:.1f}, chi2_EMP558={pc['bf_do_1035']['chi2_emp_558']:.1f}")

    for k, s in result["preregistered_16_variants"].items():
        print(
            f"[NEG]  {k:13s} (#{s['catalogue_id']}, n={s['length']}): "
            f"MAR04_18={s['mar04_18_best_score']:.3f} ({s['mar04_18_best_variant']}) "
            f"vs rand200 best={s['random_200_best_score']:.3f}, med={s['random_200_median_score']:.3f} "
            f"(rank_p={s['random_200_rank_p']:.3f})"
        )

    for mkey in ("GER_ABC", "EMP_558", "EMP_756", "UNIF_25"):
        m = result["monte_carlo_unigram_rejection"][mkey]
        print(f"[MC]   Model={mkey} (exp S+T={m['expected_st_pct']:.2f}%, exp XYZ={m['expected_xyz_pct']:.2f}%)")
        for sname, row in m["slices"].items():
            print(
                f"       {sname:17s} (n={row['length']:3d}): IC={row['ic']:.4f} "
                f"chi2={row['chi2']:5.1f} (p={row['p_chi2']:.4f}) "
                f"cos={row['cos']:.3f} (p={row['p_cos']:.4f}) "
                f"XYZ={row['xyz_count']:2d}/{row['length']} ({row['xyz_pct']:4.1f}%, p={row['p_xyz']:.4f}) "
                f"S+T={row['st_count']} (p_exact={row['p_st_exact']:.2e})"
            )

    st = result["structural_and_cipher_class"]
    print(f"[LINK] Pairwise cosines: {st['pairwise_cosines']} | Shared 1040/0940 trigrams: {st['shared_ngrams']['1040_vs_0940_trigrams']}")
    print(f"[INFO] Missing letters (pooled 81L / 120L): {st['missing_letters_26']['pooled_mar4_81L']} / {st['missing_letters_26']['pooled_all3_120L']}")
    print("[OK]   All assertions passed.")


if __name__ == "__main__":
    main()
