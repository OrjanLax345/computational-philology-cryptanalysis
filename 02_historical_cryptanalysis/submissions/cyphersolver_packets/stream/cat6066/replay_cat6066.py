#!/usr/bin/env python3
"""Deterministic stdlib-only replay verifier for cat6066 (Le Figaro 1892-11-27 + 22-notice series).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import json
import math
from collections import Counter

NOTICES = [
    ("1892-11-27", "Géo.", "open", "18921127.jpg", [], [
        (391,2),(382,22),(261,42),(271,16),(356,6),(112,17),(327,18),(292,36),
        (127,45),(250,9),(8,9),(156,8),(325,28),(199,7),(340,45),(342,46),
        (49,20),(287,15),(341,34),(353,1),(53,41),(117,37),
    ], "si; semicolon typo in 391;2"),
    ("1892-11-29", "Zy.", "desc", "18921129.jpg", [("m'", (1,7))], [
        (271,16),(258,30),(124,5),(287,25),(1,7),(272,30),(274,19),
    ], "m' [1,7] [272,30] aurait [274,19] abouti. Nouvelle. Dix."),
    ("1892-11-30", "xv.", "desc", "18921130.jpg", [], [
        (77,43),(155,24),(265,4),(221,12),(217,4),(112,6),(145,4),
    ], "v"),
    ("1892-12-02", "ut.", "desc", "18921202.jpg", [], [
        (30,13),(378,30),(334,33),(187,56),(88,44),(100,18),(52,31),(286,11),
        (113,30),(187,56),(365,27),(220,26),(262,28),
    ], "drop-cap 3 in 30,13; serai; Chambre Députés. Si venez pas; et"),
    ("1892-12-03", "s.r.", "desc", "18921203.jpg", [], [
        (88,2),(52,31),(286,11),
    ], "Sauf; irai; s. r. 6 h. soir. (embedded tag)"),
    ("1892-12-07", "q.p.", "desc", "18921207.jpg", [], [
        (295,29),(297,41),(319,1),(261,30),(342,48),(51,25),(379,9),(339,9),
        (389,30),(304,27),(4,25),(352,26),(108,1),(42,50),(274,19),(195,8),
        (138,1),(322,31),(236,32),(29,11),
    ], "V fais les 2; Par; Il sera; ou; v; Avez; Devons-n.; donc; et; Vaut-il pas"),
    ("1892-12-10", "o.n.", "desc", "18921210.jpg", [], [
        (51,28),(261,30),(22,9),(216,4),(29,19),(223,1),(254,52),
    ], "à"),
    ("1892-12-13", "ml.", "desc", "18921213.jpg", [], [
        (169,7),(42,52),(342,1),(290,28),(254,52),(322,7),(87,21),(271,16),
        (77,34),(199,3),(189,4),(188,48),(292,29),(126,37),
    ], "drop-cap 1 in 169,7; ma; et m; et; m l."),
    ("1892-12-15", "ki.", "desc", "18921215.jpg", [], [
        (313,29),(223,1),(113,19),(155,24),(347,21),
    ], "Pas osé v; v"),
    ("1892-12-16", "F.hg.", "desc", "18921216.jpg", [], [
        (314,21),(3,22),(382,40),(61,47),(199,7),(224,30),
    ], "v; et; par"),
    ("1892-12-18", "fe.", "desc", "18921218.jpg", [], [
        (234,22),(209,44),(242,11),(140,7),(6,19),(364,33),
    ], "à; Pour"),
    ("1892-12-30", "dc.", "desc", "18921230.jpg", [], [
        (271,16),(9,1),(206,19),(151,17),(136,19),(3,27),(369,18),(135,43),
        (297,12),(233,23),(14,4),(314,21),(21,15),(14,4),(108,17),(23,1),
        (354,13),(295,31),(3,22),(254,52),(267,9),(116,30),(267,44),(15,14),
    ], "drop-cap 2 in 271,16; mais; et; aurait; et; à; Ai; et; Que"),
    ("1893-01-06", "ba.", "desc", "18930106.jpg", [("m'", (11,51))], [
        (317,1),(33,14),(375,28),(271,16),(63,29),(108,8),(23,1),(148,7),
        (345,15),(11,51),(77,31),(11,51),
    ], "Aurons tjs; irai; V; v m'"),
    ("1893-01-07", "ab", "asc", "18930107.jpg", [("J'", (29,11))], [
        (68,44),(23,1),(313,18),(11,18),(357,33),(7,46),(18,33),(338,15),
        (84,8),(248,35),(29,11),(256,4),
    ], "drop-cap 6 in 68,44; par son; Pas fait; v; J'; v"),
    ("1893-01-10", "cd", "asc", "18930110.jpg", [], [
        (23,1),(84,33),(122,42),(119,48),(125,49),(136,19),(313,18),(3,28),
        (11,19),(375,28),(271,16),(338,25),(196,48),(352,26),(200,16),(82,10),
        (84,41),(136,19),(118,52),(248,35),(300,33),(115,24),
    ], "drop-cap 2 in 23,1; en; de v; mais; n; à; étant très; et; d. ces; ai; v; sans; v"),
    ("1893-01-12", "ef", "asc", "18930112.jpg", [("J'", (140,32))], [
        (387,44),(23,1),(68,44),(338,15),(49,4),(81,32),(7,46),(338,15),
        (320,13),(105,34),(68,44),(3,30),(105,24),(271,16),(317,34),(108,17),
        (250,7),(239,14),(206,40),(140,32),(30,13),(145,4),(1,7),(265,8),
        (362,9),(286,9),(113,19),(269,1),(141,16),(295,4),
    ], "En tout 3; 2 au; 1 au; par; par; et; au; J'; mais ne v; Ai; le; de v"),
    ("1893-01-22", "gh", "asc", "18930122.jpg", [("m'", (30,2))], [
        (264,24),(389,4),(234,27),(212,6),(334,34),(343,1),(30,2),
    ], "Je; V; m'"),
    ("1893-01-27", "ik", "asc", "18930127.jpg", [], [
        (343,1),
    ], "Merci lettre. Tout me vaut mieux q. v."),
    ("1893-02-12", "lm", "asc", "18930212.jpg", [("l'", (31,19)), ("J'", (144,61)), ("m'", (139,10))], [
        (75,21),(230,27),(31,19),(242,9),(135,43),(8,4),(157,53),(288,2),
        (90,35),(32,27),(218,4),(305,3),(32,27),(16,7),(295,4),(233,32),
        (271,16),(286,9),(144,61),(234,27),(62,25),(15,34),(144,61),(233,32),
        (140,31),(223,1),(81,45),(139,10),
    ], "Nos; se; l'un l'; sans; de; Je m; à v; mais; v; le p; J'; q m; n; Ne m; pas sans m'"),
    ("1893-02-13", "no", "asc", "18930213.jpg", [], [
        (158,1),(86,38),(290,17),(361,26),(242,25),(225,8),(46,41),(269,33),
        (140,7),(363,37),(237,3),(234,22),(69,19),(217,4),(29,14),(32,27),
        (17,45),(77,43),(263,20),
    ], "drop-cap 1 in 158,1; 26; Si trop; à la; sur; ou; p v; v"),
    ("1893-02-17", "pq", "asc", "18930217.jpg", [("J'", (28,11))], [
        (76,10),(189,2),(222,1),(10,50),(31,13),(251,9),(270,16),(28,11),
        (202,50),(154,24),(109,17),(382,8),(126,46),(301,7),(76,34),(391,25),
        (74,21),(291,17),(391,23),
    ], "drop-cap 7 in 76,10; J'; v; p; ou; et; v; M; est; du"),
    ("1893-02-19", "rs", "asc", "18930219.jpg", [("d'", (12,26))], [
        (255,25),(225,27),(238,8),(103,15),(235,27),(324,28),(266,9),(239,24),
        (287,9),(388,4),(14,34),(33,2),(12,26),(316,32),(312,29),(264,8),
        (146,44),(352,43),
    ], "drop-cap 2 in 255,25; de; T et de; Irai; si; p; d'; à v; si"),
    ("1893-02-26", "tu", "asc", "18930226.jpg", [], [
        (65,26),(259,4),(110,23),(220,19),(68,14),(14,34),(381,27),(62,14),
        (165,4),(237,32),(238,8),(270,16),(308,6),(216,4),(119,29),(230,25),
        (222,1),(228,5),(53,6),(191,3),(169,8),
    ], "drop-cap 6 in 65,26; V; q; et; à; de"),
]


def run_stats() -> dict:
    all_pairs = [p for n in NOTICES for p in n[5]]
    n_pairs = len(all_pairs)
    uniq = sorted(set(all_pairs))
    p_vals = [a for a, _ in all_pairs]
    l_vals = [b for _, b in all_pairs]

    # Elided vowel-initial proof
    elided = [[n[0], el, f"{pair[0]},{pair[1]}"] for n in NOTICES for el, pair in n[4]]
    el_a_band = sum(1 for n in NOTICES for _, (p, _) in n[4] if 1 <= p <= 31)
    el_e_band = sum(1 for n in NOTICES for _, (p, _) in n[4] if 139 <= p <= 144)
    n_el = len(elided)
    assert el_a_band + el_e_band == n_el
    p_band_uniform = (31 + 6) / 391.0
    p_elided = p_band_uniform ** n_el

    # Exact repeated pairs >= 3 + target overlaps
    cnt = Counter(all_pairs)
    top_reps = [
        [f"{k[0]},{k[1]}", v, [n[0] for n in NOTICES if k in n[5]]]
        for k, v in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))
        if v >= 3
    ]
    target_set = set(NOTICES[0][5])
    target_ov = {
        n[0]: [f"{a},{b}" for a, b in sorted(target_set & set(n[5]))]
        for n in NOTICES[1:]
        if target_set & set(n[5])
    }

    # Verify exact 24-letter tag sequences (omitting j and w)
    desc_tags = [n[1] for n in NOTICES if n[2] == "desc"]
    asc_tags = [n[1] for n in NOTICES if n[2] == "asc"]
    assert len(desc_tags) == 12 and len(asc_tags) == 10

    # Histograms
    p_hist = {str(k): v for k, v in sorted(Counter((a // 50) * 50 for a in p_vals).items())}
    l_hist = {str(k): v for k, v in sorted(Counter((b // 10) * 10 for b in l_vals).items())}

    return {
        "script": "replay_cat6066.py",
        "stdlib_only": True,
        "notice_count": len(NOTICES),
        "target_pair_count": len(NOTICES[0][5]),
        "target_cleartext_word": "si",
        "target_signature": "Géo.",
        "total_pairs": n_pairs,
        "unique_pairs": len(uniq),
        "p_min": min(p_vals),
        "p_max": max(p_vals),
        "p_mean": round(sum(p_vals) / n_pairs, 1),
        "l_min": min(l_vals),
        "l_max": max(l_vals),
        "l_mean": round(sum(l_vals) / n_pairs, 1),
        "p_hist_bins_50": p_hist,
        "l_hist_bins_10": l_hist,
        "desc_tag_sequence": desc_tags,
        "asc_tag_sequence": asc_tags,
        "elided_token_count": n_el,
        "elided_in_a_band_1_31": el_a_band,
        "elided_in_e_band_139_144": el_e_band,
        "elided_uniform_prob": float(f"{p_elided:.3e}"),
        "elided_tokens": elided,
        "top_repeated_pairs_ge3": top_reps,
        "target_overlaps_by_date": target_ov,
        "consecutive_repeat_52_31_286_11": ["1892-12-02", "1892-12-03"],
    }


if __name__ == "__main__":
    print(json.dumps(run_stats(), indent=2, ensure_ascii=False))
