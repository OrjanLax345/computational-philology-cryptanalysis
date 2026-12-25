#!/usr/bin/env python3
"""Reproducible stdlib-only cryptanalysis & elimination suite for Catalogue #12026.

Target: Minensonderkommando Bulgarien, May 1917 (NARA RG 242, T1022, roll 278,
NAID 336084781, frames 272, 279, 286, 299, 304; plus f. 284 No. 569 same system).
Pure Python 3 standard library only. Zero external calls.
"""

from __future__ import annotations

import itertools
import json
import math
import random
from collections import Counter, defaultdict
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent

# HD-verified transcriptions from NARA RG 242 T1022 Roll 278 lossless TIFFs.
# Notes on palaeographic verification vs research/hunt_2026-12-22/nara_242/messages.json:
# - No. 593 (f.272): '?5616' read as '75616' (German horizontal-crossbar '7').
#   Leading '11697.' is underlined & bracketed. Crossed-out duplicate '81458' omitted.
# - No. 515 (f.286): '49922?' favors '79922' (crossbar '7'); '10067' read as '70067'.
#   A right bracket ']' separates the first four groups (79922 38073 72731 36858 ]).
#   Crossed-out '79902' before '73202' omitted.
# - No. 527 (f.304): '35419?' and '57243?' legible on HD crop as '35419', '57243'.
# - No. 569 (f.284): same system, index f.267 row 149 crib: 'Sperrplan ist unterwegs'.
MESSAGES = {
    "515": {
        "msg_id": "nara242-097",
        "frame": 286,
        "date": "1917-05-11",
        "addressee": "M.M.D. u. U. Fl. Pola (Im Anschluss an T. 510 u. 511)",
        "key_group": "79922",
        "key_group_alt": "49922",
        "groups": [
            "38073", "72731", "36858", "99390", "89654", "78853", "67200", "91368", "41700", "82531",
            "28606", "92764", "36949", "20941", "18923", "74906", "07785", "12150", "73202", "99390",
            "13355", "76700", "91368", "79865", "14239", "92764", "36949", "72929", "04077", "74906",
            "11313", "66507", "48186", "36730", "29183", "70067",
        ],
    },
    "527": {
        "msg_id": "nara242-100",
        "frame": 304,
        "date": "1917-05-13",
        "addressee": "U. Flottille Pola und Mittelmeerdivision",
        "key_group": "86384",
        "groups": [
            "25739", "15632", "98185", "03989", "22024", "55830", "59980", "35644", "21039", "46640",
            "06836", "69343", "47826", "21039", "95164", "35419", "93560", "03272", "93005", "19260",
            "55346", "57243", "91109", "35489", "68151", "25388", "21039", "41043", "06836", "09531",
        ],
    },
    "566": {
        "msg_id": "nara242-099",
        "frame": 299,
        "date": "1917-05-16",
        "addressee": "U. Flottille Pola und Mittelmeer-Division",
        "key_group": "62657",
        "groups": [
            "19279", "63676", "15939", "17517", "66162", "13323", "19717", "57822", "64159", "54287",
            "86690", "74010", "74660", "15606", "68302", "48432", "70625", "13325", "42237", "10130",
            "66162", "52622", "66486", "70625", "13320", "55327", "60314",
        ],
    },
    "569": {
        "msg_id": "held-569",
        "frame": 284,
        "date": "1917-05-19",
        "addressee": "Mittelmeer Division (Auf Kabel 2739 vom 18/V. 17)",
        "key_group": "12306",
        "groups": ["03697", "49533", "82903"],
        "index_crib": "Sperrplan ist unterwegs",
    },
    "570a": {
        "msg_id": "nara242-096",
        "frame": 279,
        "date": "1917-05-20",
        "addressee": "Admiralstab, S.K. Tuerkei und V.O. II. bulg. Armee",
        "key_group": "93622",
        "groups": [
            "64955", "08616", "90499", "11742", "47202", "64528", "93807", "81679", "24151", "05691",
            "38792", "27398", "86270", "98523", "75359", "37647", "14885", "57825", "40045", "20753",
            "79041", "79655", "98063", "30713", "42878", "33246", "27643", "20925", "94744", "75674",
            "73279", "14438",
        ],
    },
    "593": {
        "msg_id": "nara242-094",
        "frame": 272,
        "date": "1917-05-25",
        "addressee": "S.K. Tuerkei",
        "key_group": "11697",
        "groups": [
            "17610", "08140", "28351", "91065", "81347", "81458", "59265", "90213", "02872", "59208",
            "90279", "10604", "28351", "01200", "08102", "38343", "19991", "19934", "38320", "09850",
            "01200", "08157", "17610", "90267", "75616", "08176", "21314",
        ],
    },
}

# Sofia #12024 reference (No. 595, counterpart of No. 593, and No. 560, counterpart of No. 569)
SOFIA_595 = [
    "54908", "56671", "59810", "55281", "56189", "59263", "55281", "59944", "55670", "59802",
    "55281", "59945", "59801", "58149", "55281", "54880", "59810", "55818", "56456", "55560",
    "55818", "55560", "54880", "59820", "54908", "56671", "59808", "58343", "59809",
]
SOFIA_560_CRIB = ["57622", "56542", "54983", "58442"]  # Sperr / Plan / ist / unterwegs


def apply_key_op(group: str, key: str, op: str) -> str:
    if op == "sub100k":
        return f"{(int(group) - int(key)) % 100000:05d}"
    if op == "add100k":
        return f"{(int(group) + int(key)) % 100000:05d}"
    if op == "ksub100k":
        return f"{(int(key) - int(group)) % 100000:05d}"
    if op == "sub10":
        return "".join(str((int(a) - int(b)) % 10) for a, b in zip(group, key))
    if op == "add10":
        return "".join(str((int(a) + int(b)) % 10) for a, b in zip(group, key))
    if op == "ksub10":
        return "".join(str((int(b) - int(a)) % 10) for a, b in zip(group, key))
    raise ValueError(f"Unknown op: {op}")


def run_analysis() -> dict:
    rng = random.Random(12026)

    # 1. Exact repeats & position-diff GCD (static per-message map test)
    repeat_stats = {}
    for mid, md in MESSAGES.items():
        pos = defaultdict(list)
        for idx, g in enumerate(md["groups"], 1):
            pos[g].append(idx)
        reps = {g: ps for g, ps in pos.items() if len(ps) > 1}
        diffs = [ps[b] - ps[a] for ps in reps.values() for a in range(len(ps)) for b in range(a + 1, len(ps))]
        repeat_stats[mid] = {
            "n_body": len(md["groups"]),
            "n_unique": len(pos),
            "exact_repeats": reps,
            "position_diffs": diffs,
            "gcd": math.gcd(*diffs) if diffs else 0,
        }

    # 2. Prefix-3 clustering on DISTINCT groups (10,000 Monte Carlo trials)
    prefix3_stats = {}
    for mid, md in MESSAGES.items():
        if len(md["groups"]) < 10:
            continue
        uniq = sorted(set(md["groups"]))
        n = len(uniq)
        p3c = Counter(g[:3] for g in uniq)
        obs = sum(v * (v - 1) // 2 for v in p3c.values())
        exp = n * (n - 1) / 2.0 / 1000.0
        ge = 0
        for _ in range(10000):
            sc = Counter(rng.randrange(1000) for _ in range(n))
            if sum(v * (v - 1) // 2 for v in sc.values()) >= obs:
                ge += 1
        clusters = {k: [g for g in uniq if g[:3] == k] for k, v in sorted(p3c.items()) if v > 1}
        mask_pairs = {}
        for mask in itertools.combinations(range(5), 3):
            mc = Counter("".join(g[i] for i in mask) for g in uniq)
            mask_pairs["".join(str(i) for i in mask)] = sum(v * (v - 1) // 2 for v in mc.values())
        prefix3_stats[mid] = {
            "n_unique": n,
            "distinct_p3_pairs": obs,
            "expected_p3_pairs": round(exp, 3),
            "mc_p_value_10k": ge / 10000.0,
            "clusters": clusters,
            "max_other_mask_pairs": max(v for k, v in mask_pairs.items() if k != "012"),
        }

    # 3. Marginal digit chi-square per message (distinct groups, 5,000 MC trials)
    digit_skew = {}
    for mid, md in MESSAGES.items():
        if len(md["groups"]) < 10:
            continue
        uniq = sorted(set(md["groups"]))
        n = len(uniq)
        per_pos = {}
        for p in range(5):
            c = Counter(g[p] for g in uniq)
            exp = n / 10.0
            chi2 = sum((c.get(d, 0) - exp) ** 2 / exp for d in "0123456789")
            missing = [d for d in "0123456789" if c.get(d, 0) == 0]
            ge = 0
            for _ in range(5000):
                sc = Counter(rng.randrange(10) for _ in range(n))
                ch = sum((sc.get(d, 0) - exp) ** 2 / exp for d in range(10))
                if ch >= chi2:
                    ge += 1
            per_pos[f"d{p}"] = {
                "counts": {d: c.get(d, 0) for d in "0123456789"},
                "missing": missing,
                "chi2": round(chi2, 2),
                "mc_p_value_5k": round(ge / 5000.0, 4),
            }
        digit_skew[mid] = per_pos

    # 4. Elimination: direct key-group arithmetic (raw & reversed, 120 key-digit perms)
    best_key_arith = {"max_cross_msg_shared": 0, "best_configs": []}
    for perm in itertools.permutations(range(5)):
        for op in ("sub100k", "add100k", "ksub100k", "sub10", "add10", "ksub10"):
            seen = defaultdict(set)
            for mid, md in MESSAGES.items():
                k = "".join(md["key_group"][i] for i in perm)
                for g in md["groups"]:
                    seen[apply_key_op(g, k, op)].add(mid)
            sc = sum(1 for s in seen.values() if len(s) > 1)
            if sc > best_key_arith["max_cross_msg_shared"]:
                best_key_arith["max_cross_msg_shared"] = sc
                best_key_arith["best_configs"] = [{"perm": list(perm), "op": op, "shared": sc}]
            elif sc == best_key_arith["max_cross_msg_shared"] and len(best_key_arith["best_configs"]) < 5:
                best_key_arith["best_configs"].append({"perm": list(perm), "op": op, "shared": sc})

    # 5. Elimination: 120 digit-order permutations + pairwise constant additive mod 100000
    rep_ids = ["515", "527", "566", "593"]
    max_perm_add = 0
    for perm in itertools.permutations(range(5)):
        pm = {m: set(int("".join(g[i] for i in perm)) for g in MESSAGES[m]["groups"]) for m in rep_ids}
        for i in range(len(rep_ids)):
            for j in range(i + 1, len(rep_ids)):
                dc = Counter((b - a) % 100000 for a in pm[rep_ids[i]] for b in pm[rep_ids[j]])
                top = dc.most_common(1)[0][1]
                if top > max_perm_add:
                    max_perm_add = top

    # 6. Elimination: affine mod 1000 on (d0, d1, d2)
    coprime_1000 = [a for a in range(1, 1000) if math.gcd(a, 1000) == 1]
    affine_p3_max = {}
    for i in range(len(rep_ids)):
        for j in range(i + 1, len(rep_ids)):
            m1, m2 = rep_ids[i], rep_ids[j]
            u1 = sorted({int(g[:3]) for g in MESSAGES[m1]["groups"]})
            u2 = sorted({int(g[:3]) for g in MESSAGES[m2]["groups"]})
            best = (0, 0, 0)
            for a in coprime_1000:
                dc = Counter((y - a * x) % 1000 for x in u1 for y in u2)
                b, cnt = dc.most_common(1)[0]
                if cnt > best[0]:
                    best = (cnt, a, b)
            affine_p3_max[f"{m1}_vs_{m2}"] = {"max_overlap": best[0], "a": best[1], "b": best[2]}

    # 7. Digit-equality exploratory check across all 142 unique body groups
    all_uniq = sorted({g for md in MESSAGES.values() for g in md["groups"]})
    n_u = len(all_uniq)
    dig_eq = {}
    for a, b in itertools.combinations(range(5), 2):
        k = sum(1 for g in all_uniq if g[a] == g[b])
        # Exact binomial two-sided tail proxy: P(X <= k) for p=0.1
        cdf_le = sum(math.comb(n_u, x) * (0.1 ** x) * (0.9 ** (n_u - x)) for x in range(k + 1))
        dig_eq[f"d{a}==d{b}"] = {"count": k, "total": n_u, "expected": round(n_u * 0.1, 1), "p_le": round(cdf_le, 5)}

    # 8. No. 569 crib vs Sofia No. 560
    crib_569 = {
        "msg_569_key": MESSAGES["569"]["key_group"],
        "msg_569_body": MESSAGES["569"]["groups"],
        "sofia_560_body": SOFIA_560_CRIB,
        "msg_569_unt_minus_ist_mod100k": f"{(82903 - 49533) % 100000:05d}",
        "sofia_560_unt_minus_ist_mod100k": f"{(58442 - 54983) % 100000:05d}",
        "msg_569_unt_minus_ist_dig10": "".join(str((int(a) - int(b)) % 10) for a, b in zip("82903", "49533")),
        "sofia_560_unt_minus_ist_dig10": "".join(str((int(a) - int(b)) % 10) for a, b in zip("58442", "54983")),
    }

    # 9. Cross-message exact overlap check
    seen_raw = defaultdict(set)
    for mid, md in MESSAGES.items():
        for g in md["groups"]:
            seen_raw[g].add(mid)
    cross_exact = {g: sorted(s) for g, s in seen_raw.items() if len(s) > 1}

    return {
        "catalogue_id": 12026,
        "total_body_groups_incl_569": sum(len(md["groups"]) for md in MESSAGES.values()),
        "total_body_groups_cat12026_5msgs": sum(len(md["groups"]) for mid, md in MESSAGES.items() if mid != "569"),
        "unique_body_groups_incl_569": n_u,
        "cross_message_exact_matches": cross_exact,
        "repeat_stats_and_gcd": repeat_stats,
        "prefix3_clustering_mc10k": prefix3_stats,
        "digit_skew_per_message": digit_skew,
        "key_group_arithmetic_elimination": best_key_arith,
        "perm_plus_additive_100k_max_distinct_overlap": max_perm_add,
        "affine_mod1000_p3_max": affine_p3_max,
        "digit_equality_exploratory": dig_eq,
        "no569_crib_vs_sofia560": crib_569,
        "sofia_595_len": len(SOFIA_595),
        "no593_vs_sofia595_alignment_note": (
            "No. 593 contains 4 groups in 081xx (08140, 08102, 08157, 08176) and 3 in 902xx "
            "(90213, 90279, 90267), totaling 7 groups matching Sofia No. 595's 7 number groups "
            "(598xx). Under phrase alignment, both '10' occurrences (08140, 08102) and both 'Minen' "
            "occurrences (38343, 38320) share (d0,d1,d2) yet differ in (d3,d4), whereas 17610, 28351, "
            "and 01200 repeat identically."
        ),
    }


def main() -> None:
    res = run_analysis()
    out_path = OUT_DIR / "replay_output_cat12026.json"
    out_path.write_text(json.dumps(res, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    print(f"Wrote {out_path.name}")
    print(f"  Cat #12026 5-msg body groups: {res['total_body_groups_cat12026_5msgs']} (+3 in No.569 = {res['total_body_groups_incl_569']})")
    print(f"  Unique body groups: {res['unique_body_groups_incl_569']} | Cross-msg exact matches: {len(res['cross_message_exact_matches'])}")
    print(f"  Repeat GCDs: " + ", ".join(f"{m}:{v['gcd']}" for m, v in res["repeat_stats_and_gcd"].items()))
    print(f"  No.593 distinct p3 pairs: {res['prefix3_clustering_mc10k']['593']['distinct_p3_pairs']} "
          f"(exp={res['prefix3_clustering_mc10k']['593']['expected_p3_pairs']}, p={res['prefix3_clustering_mc10k']['593']['mc_p_value_10k']})")
    print(f"  No.566 distinct p3 pairs: {res['prefix3_clustering_mc10k']['566']['distinct_p3_pairs']} "
          f"(exp={res['prefix3_clustering_mc10k']['566']['expected_p3_pairs']}, p={res['prefix3_clustering_mc10k']['566']['mc_p_value_10k']})")
    print(f"  Key-arith max cross-msg shared (720 configs): {res['key_group_arithmetic_elimination']['max_cross_msg_shared']}")
    print(f"  Perm+add100k max distinct overlap: {res['perm_plus_additive_100k_max_distinct_overlap']}")
    print(f"  Exploratory d2==d3: {res['digit_equality_exploratory']['d2==d3']}")


if __name__ == "__main__":
    main()
