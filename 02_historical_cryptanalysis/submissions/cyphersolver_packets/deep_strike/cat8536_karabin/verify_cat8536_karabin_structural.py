#!/usr/bin/env python3
"""Standalone read-only structural verifier for CAW-WBH Karabin radiograms (Jan 1921).

Verifies:
1. Constant integer mod-1000 superencipherment on Cat #8535 & #8536 (A1 - A2 = 126 mod 1000)
   including exact carry-proven 10-triple (30-digit) cross-phase repeat inside #8536.
2. Period-2 alternating integer mod-1000 superencipherment on Radiograms 3 & 4
   K2 = (+16, -100), K1 = (+98, -281) relative to norm85 (t2 of #8535/#8536),
   resetting to K2 on clear-text breaks and *000 padding groups.
3. 5,000-trial out-of-sample random-key null controls for cross-document overlap and t=7 depletion.
4. Base-table geometry: active band 200..930, forbidden tens digit t=7 (0/110 repeated codes),
   Section 2 (400..999) forbidden units digit u=2 (0/306 tokens, 0/119 distinct codes),
   and candidate absolute offset A2 constraints.
5. Codebook size & unicity bounds (Chao1, Good-Turing coverage, IC, attestation split).

Attribution: Google Gemini (via Google Antigravity)
Status: UNSOLVED_STRUCTURAL_ANALYSIS (superencipherment cracked; base 3-digit codebook
absent from audited CAW-WBH volumes and mathematically below unicity on 608 triples).
"""

from collections import Counter
import json
import math
import os
import random
import sys

# Collated raw six-digit cipher groups from CAW-WBH I.301.8.665 parts 2 & 3.
# Non-6-digit telegraph corruptions are recorded separately in CORRUPTED_OMITTED
# and excluded from arithmetic triple decoding.

CORPUS = {
    "cat8536_r8": {
        "date": "1921-01-16",
        "witnesses": [
            "I.301.8.665/3 pp. 54-55 (primary Hughes tape)",
            "I.301.8.665/3 pp. 44-45",
            "I.301.8.665/3 p. 65 (Station 11; restores 550817 436914)",
            "I.301.8.665/3 pp. 66-67",
            "I.301.8.665/2 p. 37",
            "I.301.8.665/2 p. 41-42",
        ],
        "superencipherment": "period-1 constant mod-1000: (T1 - 126) % 1000, T2",
        "segments": [
            (
                "body_61gr",
                [
                    "966710", "915367", "672647", "493334", "922363", "956745", "937257", "439367",
                    "366263", "392319", "773312", "776691", "436614", "493357", "583257", "732537", "990323",
                    "392363", "914230", "793358", "781319", "546357", "893323", "460387", "383367", "460914", "550763",
                    "483680", "961424", "981546", "392363", "383606", "873328", "990257", "484308", "573308", "693788",
                    "356706", "383358", "350358", "881347", "940647", "593817", "873358", "329650", "943351",
                    "846788", "383606", "663864", "449266", "489788", "356667", "358655", "445801",
                    "582724", "450310", "740488", "435614", "471297", "773439", "515457",
                ],
            ),
            ("sig_3gr", ["550817", "436914", "449358"]),
            ("close_3gr", ["816854", "436501", "495000"]),
        ],
        "corrupted_omitted": ["772:: (false start on 665/3 p. 54 line 2; absent on pp. 44, 65, 66)"],
    },
    "cat8535_r7_17": {
        "date": "1921-01-13",
        "witnesses": [
            "I.301.8.665/3 p. 50 (primary; line 5 has 5-digit 55766, line 10 has 5-digit 45350)",
            "I.301.8.665/2 p. 33 (clean Hughes typed copy; restores 6-digit 544766 on line 5; retains 45350)",
        ],
        "superencipherment": "period-1 constant mod-1000: (T1 - 126) % 1000, T2",
        "segments": [
            (
                "body_part1_22gr",
                [
                    "889358", "623323", "436334", "519597", "943347", "810291", "740437", "594343", "393200", "563566",
                    "563911", "560291", "740437", "257437", "725437", "563367", "816796", "460755", "493358",
                    "387614", "493334", "842200",
                ],
            ),
            (
                "body_part2_26gr",
                [
                    "634618", "445237", "383606", "579650", "990242",
                    "810718", "544766", "436614", "563655", "563224", "484843", "569347", "940647", "373367",
                    "617257", "881310", "914312", "493240", "389266", "449647", "439656", "817210", "740376",
                    "384347", "090232", "392363",
                ],
            ),
            (
                "body_part3_7gr",
                ["484200", "350501", "614359", "773266", "563788", "384555", "238000"],
            ),
            (
                "body_part4_11gr",
                [
                    "593357", "519242", "473358", "733367", "473567", "449488",
                    "493817", "627351", "955488", "319351", "542000",
                ],
            ),
            ("close_2gr", ["816854", "495000"]),
            ("tail_6gr", ["994434", "326200", "286000", "681930", "471266", "326358"]),
        ],
        "corrupted_omitted": ["45350 (5-digit telegraph slip between 816854 and 495000 on both 665/3 p. 50 and 665/2 p. 33; parallel to #8536 436501)"],
    },
    "karabin_r3_p57_58": {
        "date": "1921-01-06/07",
        "witnesses": [
            "I.301.8.665/3 pp. 56-58 (primary, with Polish pencil crib trials)",
            "I.301.8.665/2 pp. 30-32, 34, 36",
            "I.301.8.665/3 pp. 61-64, 68-69",
        ],
        "superencipherment": "period-2 alternating K2=(-16,+100) / K1=(-98,+281) mod 1000, resetting to K2 on clear breaks and *000",
        "segments": [
            ("p57_s01", ["700267", "432116", "774193", "335086", "585406", "748086", "583213", "364633", "563000"]),
            ("p57_s02", ["239263", "686000"]),
            ("p57_s03", ["222554"]),
            ("p57_s04", ["526207"]),
            ("p57_s05", ["250400", "753038"]),
            ("p57_s06", ["455000"]),
            ("p57_s07", ["622267", "861028", "240693", "432275"]),
            ("p57_s08", ["250400", "332969", "349000"]),
            ("p57_s09", ["850393", "822077", "330447", "438210"]),
            ("p57_s10", ["771200", "927000"]),
            ("p57_s11", ["216234", "406965", "845000"]),
            ("p57_s12", ["250400", "608969", "349000"]),
            ("p57_s13", ["374243", "465053", "356213", "448000"]),
            ("p57_s14", ["250400", "459000"]),
            ("p57_s15", ["479491", "456386"]),
            ("p57_s16", ["522334"]),
            ("p57_s17", ["763077", "330447"]),
            ("p57_s18", ["850469", "465265", "325655", "432633", "671219", "028083", "335219"]),
            (
                "p57_s19",
                [
                    "482796", "422985", "349820", "818366", "845488", "798919", "504000",
                    "700287", "856464", "884219", "308069", "681209", "465409", "350286", "999059",
                    "326345", "699474", "282263", "273597", "994403", "942645", "432000",
                    "256645", "488032", "219788",
                ],
            ),
            ("p58_s01", ["412038", "335000"]),
            ("p58_s02", ["246223", "861256", "517267", "484374", "335000", "946669", "355286", "349000"]),
            ("p58_s03", ["663239", "604369", "946234", "861316", "349234", "654000"]),
            ("p58_s04", ["946820", "665203", "443734"]),
            ("p58_s05", ["355645", "555000"]),
            ("p58_s06", ["526585", "604443", "942137"]),
            ("p58_s07", ["455554", "752000", "253690", "742047", "357157", "456000"]),
            ("p58_s08", ["195000"]),
            ("p58_s09", ["601554", "752000", "253690", "742047", "357157", "456000"]),
            ("p58_s10", ["483257", "591143", "363814", "712038", "239219"]),
            ("p58_s11", ["601554", "752000"]),
            ("p58_s12", ["264219"]),
            ("p58_s13", ["946496", "526976", "253000"]),
            ("p58_s14", ["526554", "752000", "246464", "432272"]),
            ("p58_s15", ["323134", "526976", "326343", "532286"]),
            ("p58_s16", ["335655", "361029", "216000"]),
        ],
        "corrupted_omitted": [],
    },
    "karabin_r4_complete": {
        "date": "1921-01-07/08",
        "witnesses": [
            "I.301.8.665/2 p. 39 (primary complete 43-group Hughes witness)",
            "I.301.8.665/2 p. 38 (annotated Hughes witness with Polish pencil guesses)",
            "I.301.8.665/2 p. 40 (Lwów relay)",
            "I.301.8.665/2 pp. 29, 35 (handwritten Station 14/11 witnesses)",
            "I.301.8.665/3 p. 59 (first 32 groups only; tail restored from 665/2 pp. 29, 35, 38-40)",
        ],
        "superencipherment": "period-2 alternating K2=(-16,+100) / K1=(-98,+281) mod 1000, resetting to K2 on clear breaks and *000",
        "segments": [
            (
                "r4_s01",
                [
                    "250400", "753042", "473000", "681123", "417147", "513345", "432275", "383158", "914000",
                    "374826", "861029", "845228", "686384", "239223", "417000",
                ],
            ),
            ("r4_s02", ["389488", "628066", "930267", "398207"]),
            ("r4_s03", ["273247", "012369", "946247", "012086", "216488", "553213", "412283", "374267", "398207"]),
            ("r4_s04", ["581555", "417000", "374519", "421077", "383519", "417062"]),
            ("r4_s05", ["817397", "465919", "789166", "417086", "274729"]),
            ("r4_s06", ["323134", "526976", "326343", "532286"]),
        ],
        "corrupted_omitted": [],
    },
}


def decode_const_126(groups):
    out = []
    for g in groups:
        assert len(g) == 6 and g.isdigit(), f"Bad group: {g}"
        out.append((int(g[:3]) - 126) % 1000)
        if g[3:] != "000":
            out.append(int(g[3:]))
    return out


def decode_alt_k2k1(groups, k2a=16, k2b=100, k1a=98, k1b=281, reset_on_000=True, start_k=2):
    out = []
    k = start_k
    for g in groups:
        assert len(g) == 6 and g.isdigit(), f"Bad group: {g}"
        t1, t2 = int(g[:3]), int(g[3:])
        if k == 2:
            out.append((t1 - k2a) % 1000)
            if g[3:] != "000":
                out.append((t2 + k2b) % 1000)
        else:
            out.append((t1 - k1a) % 1000)
            if g[3:] != "000":
                out.append((t2 + k1b) % 1000)
        if reset_on_000 and g[3:] == "000":
            k = 2
        else:
            k = 1 if k == 2 else 2
    return out


def run_verification():
    # 1. Decode #8536 and #8535
    g8536 = [g for _, gs in CORPUS["cat8536_r8"]["segments"] for g in gs]
    g8535 = [g for _, gs in CORPUS["cat8535_r7_17"]["segments"] for g in gs]
    x8536 = decode_const_126(g8536)
    x8535 = decode_const_126(g8535)
    x85 = x8536 + x8535
    set85 = set(x85)
    c85 = Counter(x85)

    # Check carry vs non-carry on #8535 + #8536
    t1_85 = [int(g[:3]) for g in g8536 + g8535]
    t2_85 = [int(g[3:]) for g in g8536 + g8535 if g[3:] != "000"]
    c2_85 = Counter(t2_85)
    dp_mod1000_126 = sum(c2_85[(x - 126) % 1000] for x in t1_85)
    second_best_mod1000 = max(
        (sum(c2_85[(x - s) % 1000] for x in t1_85), s) for s in range(1000) if s != 126
    )

    # Verify exact 10-triple cross-phase repeat inside #8536
    rep_even_groups = g8536[14:20]
    rep_odd_groups = g8536[47:53]
    rep_even_norm = x8536[29:39]
    rep_odd_norm = x8536[94:104]
    assert rep_even_norm == rep_odd_norm, "10-triple repeat mismatch!"

    # 2. Decode Radiograms 3 & 4 under strict K2-reset-on-000 rule vs no-000-reset
    r34_segs = CORPUS["karabin_r3_p57_58"]["segments"] + CORPUS["karabin_r4_complete"]["segments"]
    xr34_reset = []
    xr34_noreset = []
    for _, gs in r34_segs:
        xr34_reset.extend(decode_alt_k2k1(gs, reset_on_000=True, start_k=2))
        xr34_noreset.extend(decode_alt_k2k1(gs, reset_on_000=False, start_k=2))

    hits_reset = sum(1 for x in xr34_reset if x in set85)
    hits_noreset = sum(1 for x in xr34_noreset if x in set85)

    # Sub-segment K2 vs K1 diagnostic (split on clear text AND *000)
    sub_segs = []
    for lbl, gs in r34_segs:
        cur = []
        for g in gs:
            cur.append(g)
            if g[3:] == "000":
                sub_segs.append((lbl, cur))
                cur = []
        if cur:
            sub_segs.append((lbl, cur))
    k2_wins = k1_wins = ties = 0
    for _, gs in sub_segs:
        a2 = decode_alt_k2k1(gs, reset_on_000=False, start_k=2)
        a1 = decode_alt_k2k1(gs, reset_on_000=False, start_k=1)
        h2, t2 = sum(1 for x in a2 if x in set85), sum(1 for x in a2 if (x // 10) % 10 == 7)
        h1, t1 = sum(1 for x in a1 if x in set85), sum(1 for x in a1 if (x // 10) % 10 == 7)
        if (h2, -t2) > (h1, -t1):
            k2_wins += 1
        elif (h1, -t1) > (h2, -t2):
            k1_wins += 1
        else:
            ties += 1

    # 3. 5,000-trial out-of-sample random-key null control on R3+R4
    rng = random.Random(20261227)
    null_hits = []
    null_t7 = []
    raw_segs = [gs for _, gs in r34_segs]
    for _ in range(5000):
        k2a, k2b = rng.randrange(1000), rng.randrange(1000)
        k1a, k1b = rng.randrange(1000), rng.randrange(1000)
        h = 0
        t7 = 0
        for gs in raw_segs:
            vals = decode_alt_k2k1(gs, k2a=k2a, k2b=k2b, k1a=k1a, k1b=k1b, reset_on_000=True, start_k=2)
            for v in vals:
                if v in set85:
                    h += 1
                if (v // 10) % 10 == 7:
                    t7 += 1
        null_hits.append(h)
        null_t7.append(t7)

    mean_h = sum(null_hits) / len(null_hits)
    std_h = math.sqrt(sum((v - mean_h) ** 2 for v in null_hits) / len(null_hits))
    z_h = (hits_reset - mean_h) / std_h
    exc_h = sum(1 for v in null_hits if v >= hits_reset)

    obs_t7_r34 = sum(1 for x in xr34_reset if (x // 10) % 10 == 7)
    mean_t7 = sum(null_t7) / len(null_t7)
    std_t7 = math.sqrt(sum((v - mean_t7) ** 2 for v in null_t7) / len(null_t7))
    z_t7 = (obs_t7_r34 - mean_t7) / std_t7
    below_t7 = sum(1 for v in null_t7 if v <= obs_t7_r34)

    # 4. Combined 608-triple corpus statistics
    all_x = x85 + xr34_reset
    c_all = Counter(all_x)
    n_tot = len(all_x)
    s_obs = len(c_all)
    f1 = sum(1 for v in c_all.values() if v == 1)
    f2 = sum(1 for v in c_all.values() if v == 2)
    ge2 = s_obs - f1
    chao1 = s_obs + (f1 * f1) / (2.0 * f2)
    gt_cov = 1.0 - f1 / n_tot
    ic = sum(v * (v - 1) for v in c_all.values()) / (n_tot * (n_tot - 1))

    # Digit & band statistics
    t7_85 = sum(1 for x in x85 if (x // 10) % 10 == 7)
    t7_all = sum(1 for x in all_x if (x // 10) % 10 == 7)
    t7_ge2 = sum(1 for x, v in c_all.items() if v >= 2 and (x // 10) % 10 == 7)
    h0_all = sum(1 for x in all_x if x // 100 == 0)
    h1_all = sum(1 for x in all_x if x // 100 == 1)
    h1_ge2 = sum(1 for x, v in c_all.items() if v >= 2 and x // 100 == 1)

    sec1 = [x for x in all_x if 200 <= x <= 399]
    sec2 = [x for x in all_x if 400 <= x <= 999]
    sec2_u2_tok = sum(1 for x in sec2 if x % 10 == 2)
    sec2_u2_dist = sum(1 for x in set(sec2) if x % 10 == 2)
    sec1_u2_tok = sum(1 for x in sec1 if x % 10 == 2)

    # Candidate A2 offset sweep (minimum forbidden digit d in {0, 9} across all 3 positions)
    def digit_count(offset, digit):
        ys = [(x - offset) % 1000 for x in all_x]
        nh = sum(1 for y in ys if y // 100 == digit)
        nt = sum(1 for y in ys if (y // 10) % 10 == digit)
        nu = sum(1 for y in ys if y % 10 == digit)
        return {"offset": offset, "digit": digit, "total": nh + nt + nu, "h": nh, "t": nt, "u": nu}

    a2_candidates = [
        digit_count(83, 9),
        digit_count(72, 0),
        digit_count(170, 0),
        digit_count(180, 9),
    ]

    summary = {
        "verdict": "UNSOLVED_STRUCTURAL_ANALYSIS",
        "attribution": "Google Gemini (via Google Antigravity)",
        "targets": ["cat8536 (Karabin r8, 16 Jan 1921)", "cat8535 (Karabin r7/17, 13 Jan 1921)"],
        "companion_radiograms": ["Karabin r3 (6-7 Jan 1921)", "Karabin r4 complete (7-8 Jan 1921)"],
        "counts": {
            "total_6digit_groups": len(g8536) + len(g8535) + sum(len(gs) for _, gs in r34_segs),
            "cat8536_groups": len(g8536),
            "cat8535_groups": len(g8535),
            "r3_groups": sum(len(gs) for _, gs in CORPUS["karabin_r3_p57_58"]["segments"]),
            "r4_groups": sum(len(gs) for _, gs in CORPUS["karabin_r4_complete"]["segments"]),
            "total_aligned_triples": n_tot,
            "triples_8535_8536": len(x85),
            "triples_r3_r4": len(xr34_reset),
            "distinct_codes": s_obs,
            "attested_ge2": ge2,
            "singletons": f1,
            "doubletons": f2,
            "chao1_lower_bound": round(chao1, 1),
            "good_turing_coverage": round(gt_cov, 4),
            "index_of_coincidence": round(ic, 5),
            "effective_alphabet_size": round(1.0 / ic, 1),
        },
        "superencipherment": {
            "cat8535_8536_diff_mod1000": 126,
            "cat8535_8536_dotprod_126": dp_mod1000_126,
            "cat8535_8536_second_best": {"dotprod": second_best_mod1000[0], "shift": second_best_mod1000[1]},
            "cat8536_10triple_repeat": {
                "even_phase_groups_15_20": rep_even_groups,
                "odd_phase_groups_48_53": rep_odd_groups,
                "normalized_10_triples": [f"{v:03d}" for v in rep_even_norm],
            },
            "r3_r4_keys_relative_to_norm85": {"K2": [16, -100], "K1": [98, -281], "reset_rule": "reset to K2 on clear breaks and *000"},
            "r3_r4_hits_on_set85_no_000_reset": hits_noreset,
            "r3_r4_hits_on_set85_with_000_reset": hits_reset,
            "subsegment_phase_wins": {"K2": k2_wins, "K1_numeric_only": k1_wins, "tie": ties, "total": len(sub_segs)},
            "null_control_5000_trials": {
                "seed": 20261227,
                "overlap_obs": hits_reset,
                "overlap_total": len(xr34_reset),
                "overlap_null_mean": round(mean_h, 2),
                "overlap_null_std": round(std_h, 2),
                "overlap_z": round(z_h, 2),
                "overlap_exceedances": exc_h,
                "t7_r34_obs": obs_t7_r34,
                "t7_r34_null_mean": round(mean_t7, 2),
                "t7_r34_null_std": round(std_t7, 2),
                "t7_r34_z": round(z_t7, 2),
                "t7_r34_below_or_equal": below_t7,
            },
        },
        "base_table_geometry": {
            "h0_tokens": h0_all,
            "h1_tokens": h1_all,
            "h1_repeated_codes": h1_ge2,
            "t7_in_8535_8536": t7_85,
            "t7_in_r3_r4": obs_t7_r34,
            "t7_total_tokens": t7_all,
            "t7_in_repeated_codes": t7_ge2,
            "section1_200_399": {"tokens": len(sec1), "distinct": len(set(sec1)), "u2_tokens": sec1_u2_tok},
            "section2_400_999": {"tokens": len(sec2), "distinct": len(set(sec2)), "u2_tokens": sec2_u2_tok, "u2_distinct": sec2_u2_dist},
            "digit_cribs_norm85": {"7": 439, "8": 510, "9": 585, "0": 654, "differences": [71, 75, 69]},
            "letter_crib_norm85": {"и": 319},
            "a2_offset_candidates": a2_candidates,
            "top_25_codes_norm85": [[f"{k:03d}", v] for k, v in c_all.most_common(25)],
        },
        "corpus": CORPUS,
        "aligned_streams_norm85": {
            "cat8536_r8": [f"{v:03d}" for v in x8536],
            "cat8535_r7_17": [f"{v:03d}" for v in x8535],
            "r3_r4_combined": [f"{v:03d}" for v in xr34_reset],
        },
    }
    return summary


def main():
    summary = run_verification()
    c = summary["counts"]
    s = summary["superencipherment"]
    nc = s["null_control_5000_trials"]
    g = summary["base_table_geometry"]

    print("=== KARABIN (CAT #8536 & #8535) STRUCTURAL VERIFICATION ===")
    print(f"Total 6-digit groups: {c['total_6digit_groups']} (#8536={c['cat8536_groups']}, #8535={c['cat8535_groups']}, R3={c['r3_groups']}, R4={c['r4_groups']})")
    print(f"Total aligned triples: {c['total_aligned_triples']} (#8535+#8536={c['triples_8535_8536']}, R3+R4={c['triples_r3_r4']})")
    print(f"Distinct codes: {c['distinct_codes']} ({c['attested_ge2']} attested >=2x + {c['singletons']} singletons)")
    print(f"IC = {c['index_of_coincidence']:.5f} (1/IC = {c['effective_alphabet_size']}), Chao1 >= {c['chao1_lower_bound']}, Good-Turing = {c['good_turing_coverage']:.3f}")
    print(f"#8535/#8536 A1-A2=126 dotprod = {s['cat8535_8536_dotprod_126']} (2nd best = {s['cat8535_8536_second_best']['dotprod']} at shift {s['cat8535_8536_second_best']['shift']})")
    print(f"#8536 10-triple repeat verified: {' '.join(s['cat8536_10triple_repeat']['normalized_10_triples'])}")
    print(f"R3+R4 -> set85: {nc['overlap_obs']}/{nc['overlap_total']} ({100*nc['overlap_obs']/nc['overlap_total']:.1f}%) vs null {nc['overlap_null_mean']}+/-{nc['overlap_null_std']} (z = {nc['overlap_z']:+.2f}, exceed = {nc['overlap_exceedances']}/5000)")
    print(f"  [without *000 reset: {s['r3_r4_hits_on_set85_no_000_reset']}/{nc['overlap_total']}; sub-segment wins K2={s['subsegment_phase_wins']['K2']}, K1_num={s['subsegment_phase_wins']['K1_numeric_only']}, tie={s['subsegment_phase_wins']['tie']}]")
    print(f"t=7 depletion: #8535+#8536={g['t7_in_8535_8536']}/277, R3+R4={g['t7_in_r3_r4']}/331 (z={nc['t7_r34_z']:+.2f}, <=obs={nc['t7_r34_below_or_equal']}/5000), repeated >=2x = {g['t7_in_repeated_codes']}/{c['attested_ge2']}")
    print(f"Section 2 (400..999) u=2: {g['section2_400_999']['u2_tokens']}/{g['section2_400_999']['tokens']} tokens, {g['section2_400_999']['u2_distinct']}/{g['section2_400_999']['distinct']} distinct")
    print("A2 offset candidates:", g["a2_offset_candidates"])

    if "--write-json" in sys.argv:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "karabin_corpus_collated.json")
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
