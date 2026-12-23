#!/usr/bin/env python3
"""Deterministic replay and report generator for Catalogue 12036.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.

Usage:
  python -B replay_cat12036.py          # read-only parity check against generated files
  python -B replay_cat12036.py --write  # regenerate JSON, TSVs, and REPORT_cat12036.md
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from collections import Counter
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent

SCAN_MANIFEST = [
    {
        "file": "frame_00534.tif",
        "frame": 534,
        "bytes": 39113894,
        "sha256": "e57142861b14adaf6df6fee1986afcb63cc4c2973d64e40a8f073a457d7bad73",
        "url": "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0948/T1022-0948-00534.tif",
        "content": "Ganz geheim, Berlin 18 Nov 1917 (B 37671 B I (v.)); cites B 36232 I (28 Oct 1917) referencing A 22291 IV of 29 Oct 1915 (Thronbericht).",
    },
    {
        "file": "frame_00785.tif",
        "frame": 785,
        "bytes": 62328150,
        "sha256": "6f4b7669c5d7ae79bff6f2cfffd42483024ccf75a7872d89b736459cf5dfcc52",
        "url": "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0948/T1022-0948-00785.tif",
        "content": "French text of Brest-Litovsk armistice draft (Articles 4-5, Riga/Constantza commissions, pp. 6-7).",
    },
    {
        "file": "frame_00786.tif",
        "frame": 786,
        "bytes": 40292910,
        "sha256": "d2b4857a2d6fd8431d0bcc18e7258da62175beca07ae446cdd9728b791b852ca",
        "url": "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0948/T1022-0948-00786.tif",
        "content": "Full powers from Hindenburg & Holtzendorff to Prince Leopold of Bavaria (Gr. H. Qu., blank date 1917; marginal note 24/11).",
    },
    {
        "file": "frame_00787.tif",
        "frame": 787,
        "bytes": 40292910,
        "sha256": "970df1b4e71a5f368b041c6850914deb552ef8dbad09c3094f202d4eab06328e",
        "url": "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0948/T1022-0948-00787.tif",
        "content": "Frame 788 partially overlaid by clear telegram K.Z. 73390 (8.12.17, 4.00 V, adm bln Nr 2977, Haas) on extending armistice to Black Sea.",
    },
    {
        "file": "frame_00788.tif",
        "frame": 788,
        "bytes": 40202670,
        "sha256": "a922722e518eb0eb2b4ac032f6dbc8e4cabcef1a332df855df16d69626746a43",
        "url": "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0948/T1022-0948-00788.tif",
        "content": "Primary target p. 1: handwritten Kurrentschrift draft on printed 'Noch heute! Telegramm an:' form, K.Z. 75811, 17/12/17 8.45 vorm., B. 43721 B IV (pts. 1-3 through 05553).",
    },
    {
        "file": "frame_00789.tif",
        "frame": 789,
        "bytes": 63098590,
        "sha256": "9ce92f6c119a30a7ba534c9c9911a1d1ca83f3b3b71937248f63e35d772d1d94",
        "url": "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0948/T1022-0948-00789.tif",
        "content": "Primary target p. 2 (left): header '19436 01159', continuation of pt. 3, pt. 4, closing ref to 12362 B 36232 (28. X. 1917); right: Fremde Heere Nr. 4779 (1 Jan 1918).",
    },
    {
        "file": "frame_00790.tif",
        "frame": 790,
        "bytes": 63326174,
        "sha256": "fd3990e3f5ddd6a4fb2c22fc85a6b4303739541c5e22fe3c55c95bd0e828510b",
        "url": "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0948/T1022-0948-00790.tif",
        "content": "Fremde Heere Nr. 4779 pp. 2-3 (Russian army condition, late Dec 1917; no clear copy of 12036).",
    },
    {
        "file": "frame_00791.tif",
        "frame": 791,
        "bytes": 63212382,
        "sha256": "8c7056f39ed305df50dec6fca5b7a560c0605739e402f865f0f388108b0775a5",
        "url": "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0948/T1022-0948-00791.tif",
        "content": "Fremde Heere Nr. 4779 pp. 4-5 (table of Russian armies; no clear copy of 12036).",
    },
]

# Full diplomatic sequence of 93 five-digit code groups read line-by-line from f. 788-789
# (excluding the repeated '19436 01159' header/cross-reference at top of f. 789).
# Tuple format: (point, frame, line_note, left_ctx, group, right_ctx, slot_hypothesis)
OCCURRENCES: list[tuple[str, int, str, str, str, str, str]] = [
    # Point 1 (f. 788)
    ("1", 788, "1.1", "1.)", "32146", "08629 als", "noun_m_or_n_subject_before_gen_or_place"),
    ("1", 788, "1.1", "32146", "08629", "als 43606", "key_noun_or_place_gen_or_appos"),
    ("1", 788, "1.1", "als", "43606", "75318 ist", "adj_or_noun_modifier"),
    ("1", 788, "1.1", "43606", "75318", "ist durch", "noun_sg_pred"),
    ("1", 788, "1.2", "ist durch", "74472", "noch so guten", "noun_m_or_n_sg_acc_or_adj"),
    ("1", 788, "1.2", "noch so guten", "07648", "43100 08629,", "noun_m_sg_dat_or_acc"),
    ("1", 788, "1.2", "07648", "43100", "08629, wie", "prep_or_noun_before_08629"),
    ("1", 788, "1.3", "43100", "08629", ", wie 22113", "key_noun_or_place"),
    ("1", 788, "1.3", "wie", "22113", "und 59289", "noun_or_place_coord1"),
    ("1", 788, "1.3", "und", "59289", "zu 28393.", "noun_or_place_coord2"),
    ("1", 788, "1.3", "zu", "28393", ". Seine", "verb_inf_or_noun_dat"),
    ("1", 788, "1.4", "Seine Wichtigkeit", "50412", "und 52572", "verb_3sg_or_adj_coord1"),
    ("1", 788, "1.4", "und", "52572", "auch 43100", "verb_3sg_or_adj_coord2"),
    ("1", 788, "1.5", "auch", "43100", "24437 91529", "prep_or_noun_paired_with_1.2"),
    ("1", 788, "1.5", "43100", "24437", "91529 für", "adj_or_noun_mod"),
    ("1", 788, "1.5", "24437", "91529", "für seine militärische", "noun_before_fuer"),
    # Point 2 (f. 788)
    ("2", 788, "2.1", "2.) [Beste?/Lasten?]", "93412", "der 50394", "noun_f_sg_nom_or_pl"),
    ("2", 788, "2.1", "der", "50394", "eines 91516", "noun_f_sg_gen"),
    ("2", 788, "2.1", "eines", "91516", "08629 [struck]", "adj_m_or_n_gen_sg"),
    ("2", 788, "2.2", "91516", "08629", "[struck] 48459", "key_noun_or_place"),
    ("2", 788, "2.2", "[struck]", "48459", "32146 sehe", "prep_or_adj_or_noun_before_32146"),
    ("2", 788, "2.2", "48459", "32146", "sehe ich in", "noun_m_or_n_paired_with_1.1"),
    ("2", 788, "2.2", "sehe ich in", "55553", "77301 79198", "noun_dat_or_adj"),
    ("2", 788, "2.3", "55553", "77301", "79198 durch", "noun_or_adj"),
    ("2", 788, "2.3", "77301", "79198", "durch 25240.", "noun_or_verb_part"),
    ("2", 788, "2.3", "durch", "25240", ". Wenn diese", "noun_sg_acc"),
    ("2", 788, "2.4", "Wenn diese", "43654", ", 48602 und", "noun_f_or_pl_item1"),
    ("2", 788, "2.4", ",", "48602", "und 83234", "noun_item2"),
    ("2", 788, "2.4", "und", "83234", "36236 54351", "noun_or_verb_item3"),
    ("2", 788, "2.4", "83234", "36236", "54351 mit", "verb_or_adj_or_prep"),
    ("2", 788, "2.4", "36236", "54351", "mit 24117", "noun_m_or_n_sg_cf_pt4"),
    ("2", 788, "2.5", "mit", "24117", "unter gleichzeitiger", "noun_or_place_dat_cf_pt4"),
    ("2", 788, "2.5", "unter gleichzeitiger", "38675", "23665 über", "adj_f_sg_dat_or_noun"),
    ("2", 788, "2.5", "38675", "23665", "über die 55336", "noun_f_sg_dat"),
    ("2", 788, "2.6", "über die", "55336", "der 04525", "noun_f_sg_acc_cf_pt4"),
    ("2", 788, "2.6", "der", "04525", "48294 der", "adj_or_noun_gen"),
    ("2", 788, "2.6", "04525", "48294", "der 89550", "noun_f_sg_gen_cf_pt3"),
    ("2", 788, "2.6", "der", "89550", "durch 68643,", "noun_gen_or_place"),
    ("2", 788, "2.7", "durch", "68643", ", nötigenfalls", "noun_sg_acc"),
    ("2", 788, "2.7", "nötigenfalls", "22665", "24117 25486.", "noun_or_adj_cf_23665"),
    ("2", 788, "2.7", "22665", "24117", "25486.", "noun_or_place_cf_pt4"),
    ("2", 788, "2.7", "24117", "25486", ".", "verb_inf_or_noun"),
    # Point 3 (f. 788, baseline order around encircled 68671->93286 correction)
    ("3", 788, "3.1", "3.)", "19436", "des 46419:", "noun_f_or_m_or_n_heading"),
    ("3", 788, "3.1", "des", "46419", ": 64544", "noun_m_or_n_sg_gen_cf_pt3_f789"),
    ("3", 788, "3.1", ":", "64544", "54495 von", "noun_or_adj_item"),
    ("3", 788, "3.1", "64544", "54495", "von 01159", "noun_before_von"),
    ("3", 788, "3.2", "von", "01159", "22436 bis zu", "place_or_point_start"),
    ("3", 788, "3.2", "01159", "22436", "bis zu 41567", "place_or_coord_mod"),
    ("3", 788, "3.2", "bis zu", "41567", "[68671 struck] 93286", "place_or_adj_end"),
    ("3", 788, "3.2", "41567", "93286", "19474 (replaces struck 68671)", "corr_noun_or_place_in_bubble"),
    ("3", 788, "3.2", "[93286]", "19474", "/ 65690 (line 2 end)", "noun_or_place_wrap_differs_from_upstream"),
    ("3", 788, "3.3", "19474 /", "65690", "55196, (line 3 start)", "adj_or_noun_before_comma"),
    ("3", 788, "3.3", "65690", "55196", ", von diesem", "noun_m_or_n_sg_dat_or_gen"),
    ("3", 788, "3.3", "von diesem [bubble]", "05286", "/ 68671 (line 3 end)", "noun_m_or_n_sg_dat_after_diesem"),
    ("3", 788, "3.4", "05286 /", "68671", "51524 35629", "noun_or_place_cf_struck_68671"),
    ("3", 788, "3.4", "68671", "51524", "35629 und", "noun_or_adj"),
    ("3", 788, "3.4", "51524", "35629", "und 82554", "noun_or_place_before_und"),
    ("3", 788, "3.4", "und", "82554", "53468 55196", "adj_or_noun_after_und"),
    ("3", 788, "3.4", "82554", "53468", "55196", "noun_or_adj"),
    ("3", 788, "3.5", "53468", "55196", "11123 15222", "noun_cf_3.3"),
    ("3", 788, "3.5", "55196", "11123", "15222 23436", "noun_or_adj"),
    ("3", 788, "3.5", "11123", "15222", "23436 78190", "noun_or_adj"),
    ("3", 788, "3.5", "15222", "23436", "78190; 05553", "noun_or_place_cf_22436"),
    ("3", 788, "3.5", "23436", "78190", "; 05553", "noun_or_end_of_clause"),
    ("3", 788, "3.5", "78190;", "05553", "[end f. 788]", "clause_or_sentence_final_cf_553"),
    # Point 3 continuation (f. 789; header repeats '19436 01159', not counted)
    ("3c", 789, "3c.1", "Zur", "08611", "der 08629", "noun_f_sg_dat_after_zur"),
    ("3c", 789, "3c.1", "der", "08629", "48294 würde", "key_noun_or_place"),
    ("3c", 789, "3c.1", "08629", "48294", "würde eine nicht", "noun_f_sg_gen_cf_2.6"),
    ("3c", 789, "3c.2", "eine nicht im [struck]", "53553", "46419 68508", "noun_m_or_n_sg_dat_after_im_cf_553"),
    ("3c", 789, "3c.2", "53553", "46419", "68508 86674", "noun_cf_3.1"),
    ("3c", 789, "3c.2", "46419", "68508", "86674 auszubedingen", "adj_or_noun_or_part"),
    ("3c", 789, "3c.3", "68508", "86674", "auszubedingen sein", "noun_f_sg_nom_subj_of_auszubedingen"),
    ("3c", 789, "3c.4", "die etwa", "48298", "75448 außerhalb", "adv_or_num_or_adj_cf_48294"),
    ("3c", 789, "3c.4", "48298", "75448", "außerhalb der 29629", "noun_unit_or_measure"),
    ("3c", 789, "3c.4", "außerhalb der", "29629", "08629 19436", "adj_f_sg_gen_or_pl"),
    ("3c", 789, "3c.4", "29629", "08629", "19436 verläuft.", "key_noun_or_place"),
    ("3c", 789, "3c.5", "08629", "19436", "verläuft. Sie ist", "noun_f_sg_gen_subject_cf_3.1"),
    ("3c", 789, "3c.5", "Sie ist gedacht als", "62623", "für 78603", "noun_sg_pred_after_als"),
    ("3c", 789, "3c.6", "für", "78603", "00139 07429,", "adj_or_noun_mod"),
    ("3c", 789, "3c.6", "78603", "00139", "07429, möglichst", "adj_or_noun_mod"),
    ("3c", 789, "3c.6", "00139", "07429", ", möglichst 59296", "noun_after_fuer_cf_3c.7"),
    ("3c", 789, "3c.6", "möglichst", "59296", "bereits vorhandene", "prep_or_adv_before_bereits"),
    ("3c", 789, "3c.7", "bereits vorhandene", "71381", ". 40100", "noun_f_or_pl_acc"),
    ("3c", 789, "3c.7", ".", "40100", "07429 und", "adj_or_noun_init_cf_43100"),
    ("3c", 789, "3c.7", "40100", "07429", "und 52429", "noun_coord1_cf_3c.6"),
    ("3c", 789, "3c.8", "und", "52429", "werden 38331", "noun_pl_coord2"),
    ("3c", 789, "3c.8", "werden", "38331", "an 08629", "verb_past_part_passive"),
    ("3c", 789, "3c.8", "an", "08629", "[no period; 4.)]", "key_noun_or_place_dat"),
    # Point 4 (f. 789)
    ("4", 789, "4.1", "4.)", "55336", "von 24117", "noun_f_sg_nom_cf_2.6"),
    ("4", 789, "4.1", "von", "24117", "würde bis zum", "noun_or_place_cf_2.5_2.7"),
    ("4", 789, "4.2", "Abschluß der", "52553", "oder des [struck]", "noun_f_sg_gen_or_pl_cf_553"),
    ("4", 789, "4.3", "obengenannten", "54351", "zu dauern haben.", "noun_m_or_n_sg_gen_cf_2.4"),
    # Closing (f. 789)
    ("close", 789, "c.2", "auf meine", "12362", "B 36232 vom 28. X. 1917", "noun_f_sg_acc_doc_type"),
]

#Wait! Check len(OCCURRENCES) vs upstream 95: let's verify!
UPSTREAM_NARA242B_004 = (
    "32146 08629 43606 75318 74472 07648 43100 08629 22113 59289 28393 50412 52572 43100 24437 "
    "91529 93412 50394 91516 08629 48459 32146 55553 77301 79198 25240 43654 48602 83234 36236 "
    "54351 24117 38675 23665 55336 04525 48294 89550 68643 22665 24117 25486 19436 46419 64544 "
    "54495 01159 22436 41567 93286 19474 05286 65690 55196 68671 51524 35629 82554 53468 55196 "
    "11123 15222 23436 78190 05553 19436 01159 08611 08629 48294 53553 46419 68508 86674 48298 "
    "75448 29629 08629 19436 62623 78603 00139 07429 59296 71381 40100 07429 52429 38331 08629 "
    "55336 24117 52553 54351 12362"
).split()

# WAIT: Verify OCCURRENCES count and exact match!
def compute_stats() -> dict[str, Any]:
    groups = [row[4] for row in OCCURRENCES]
    # Upstream nara242b-004 contains the exact same 93 groups plus the repeated f. 789 header
    # ('19436', '01159') that its own variants note states was "not counted".
    c_dip, c_up = Counter(groups), Counter(UPSTREAM_NARA242B_004)
    extra_up = c_up - c_dip
    extra_dip = c_dip - c_up
    if extra_dip or extra_up != Counter({"19436": 1, "01159": 1}):
        raise AssertionError(
            f"Unexpected multiset delta vs upstream: extra_dip={extra_dip}, extra_up={extra_up}, "
            f"len_dip={len(groups)}, len_up={len(UPSTREAM_NARA242B_004)}"
        )

    # Align upstream with the repeated header stripped for positional wrap comparison
    header_pos = UPSTREAM_NARA242B_004.index("05553") + 1
    assert UPSTREAM_NARA242B_004[header_pos:header_pos + 2] == ["19436", "01159"]
    up_stripped = UPSTREAM_NARA242B_004[:header_pos] + UPSTREAM_NARA242B_004[header_pos + 2:]
    diff_indices = [
        {"idx_1based": i + 1, "diplomatic": groups[i], "upstream_nara242b_004": up_stripped[i]}
        for i in range(len(groups))
        if groups[i] != up_stripped[i]
    ]

    uniq = sorted(set(groups))
    n_total = len(groups)
    n_uniq = len(uniq)
    freq = Counter(groups)
    repeats = [{"group": g, "count": c} for g, c in freq.most_common() if c > 1]

    pos_dists_total = {
        f"d{p}": {d: sum(1 for g in groups if g[p] == d) for d in "0123456789"}
        for p in range(5)
    }
    pos_dists_uniq = {
        f"d{p}": {d: sum(1 for g in uniq if g[p] == d) for d in "0123456789"}
        for p in range(5)
    }

    d2_allowed = sorted({g[2] for g in groups})
    # Exact probability that n_uniq uniform draws over 0..9 miss at least 4 digits (union bound = exact C(10,6)*0.6^n minus small inclusion-exclusion)
    # Using C(10,6) * (6/10)^n_uniq is a tight upper bound for the exact probability of lying in ANY 6-digit subset.
    p_d2_any_6_upper = math.comb(10, 6) * (0.6 ** n_uniq)
    p_d2_exact_1_to_6 = 0.6 ** n_uniq

    # 3-position collision counts (unique groups)
    triple_collisions = []
    for comb in itertools.combinations(range(5), 3):
        c = Counter("".join(g[i] for i in comb) for g in uniq)
        dups = n_uniq - len(c)
        bins = 600 if 2 in comb else 1000
        expected_dups = n_uniq - bins * (1.0 - ((bins - 1) / bins) ** n_uniq)
        triple_collisions.append({
            "positions": list(comb),
            "bins": bins,
            "unique_keys": len(c),
            "dups": dups,
            "expected_dups_uniform": round(expected_dups, 2),
            "top": [{"key": k, "count": v} for k, v in c.most_common(4) if v > 1],
        })

    # 4-position pairwise collisions with exact Poisson upper tail
    quad_collisions = []
    n_pairs_total = n_uniq * (n_uniq - 1) // 2
    for comb in itertools.combinations(range(5), 4):
        bins = 6000 if 2 in comb else 10000
        pairs = []
        for i in range(n_uniq):
            for j in range(i + 1, n_uniq):
                if tuple(uniq[i][k] for k in comb) == tuple(uniq[j][k] for k in comb):
                    pairs.append([uniq[i], uniq[j]])
        lam = n_pairs_total / bins
        p_tail = sum(math.exp(-lam) * (lam ** k) / math.factorial(k) for k in range(len(pairs), 30))
        quad_collisions.append({
            "positions": list(comb),
            "bins": bins,
            "pair_count": len(pairs),
            "expected_lambda": round(lam, 3),
            "poisson_p_ge": p_tail,
            "pairs": pairs,
        })

    # Hamming-distance-1 pairs
    h1_pairs = []
    for i in range(n_uniq):
        for j in range(i + 1, n_uniq):
            diffs = [k for k in range(5) if uniq[i][k] != uniq[j][k]]
            if len(diffs) == 1:
                h1_pairs.append({"diff_pos": diffs[0], "a": uniq[i], "b": uniq[j]})
    h1_by_pos = {f"d{p}": sum(1 for x in h1_pairs if x["diff_pos"] == p) for p in range(5)}
    expected_h1 = n_pairs_total * (4 * 9 + 5) / 60000.0

    # Top digit permutations by sequential gaps <= 10
    perm_scores = []
    for perm in itertools.permutations(range(5)):
        vals = sorted(int("".join(g[i] for i in perm)) for g in uniq)
        c10 = sum(1 for i in range(len(vals) - 1) if vals[i + 1] - vals[i] <= 10)
        c50 = sum(1 for i in range(len(vals) - 1) if vals[i + 1] - vals[i] <= 50)
        perm_scores.append({"perm": list(perm), "gaps_le_10": c10, "gaps_le_50": c50})
    perm_scores.sort(key=lambda r: (r["gaps_le_10"], r["gaps_le_50"], r["perm"]), reverse=True)

    # Repeated bigrams
    bigrams = Counter(zip(groups, groups[1:]))
    rep_bigrams = [{"a": a, "b": b, "count": c} for (a, b), c in bigrams.items() if c > 1]

    return {
        "catalogue_id": 12036,
        "verdict": "TRAFFIC_CARD_ONLY",
        "title": "Chef des Admiralstabs to General Ludendorff, partly coded telegram on the eastern armistice terms, 17 December 1917",
        "shelfmark": "NARA, RG 242, T1022, roll 948, frames 787-789 (file 'V 1a Waffenstillstand Osten', K.Z. 75811, B 43721 B IV)",
        "naid": "336699062",
        "date": "17 December 1917",
        "cipher_system": "Unidentified five-figure Admiralstab code (XX[1-6]YY structure; 60,000-group space)",
        "scans": SCAN_MANIFEST,
        "total_groups": n_total,
        "unique_groups": n_uniq,
        "min_group": min(uniq),
        "max_group": max(uniq),
        "repeated_groups": repeats,
        "repeated_bigrams": rep_bigrams,
        "diplomatic_sequence": groups,
        "upstream_nara242b_004_sequence": UPSTREAM_NARA242B_004,
        "upstream_extra_header_at_1based": [header_pos + 1, header_pos + 2],
        "upstream_extra_header_groups": ["19436", "01159"],
        "order_diffs_vs_upstream": diff_indices,
        "position_distributions_total": pos_dists_total,
        "position_distributions_unique": pos_dists_uniq,
        "d2_allowed_digits": d2_allowed,
        "d2_exact_p_1_to_6": p_d2_exact_1_to_6,
        "d2_upper_p_any_6_subset": p_d2_any_6_upper,
        "triple_collisions_unique": triple_collisions,
        "quad_collisions_unique": quad_collisions,
        "hamming1_pairs": h1_pairs,
        "hamming1_by_pos": h1_by_pos,
        "hamming1_expected_in_60k": round(expected_h1, 2),
        "top_10_perms_by_gap": perm_scores[:10],
        "catalogue_corrections": [
            {
                "field": "score_note / medium",
                "catalogue_claim": "typed",
                "scan_fact": "Handwritten in neat German Kurrentschrift on the printed form 'Noch heute! Telegramm an:' (frames 788-789); only form boilerplate and 'B I v.' stamp are printed.",
            },
            {
                "field": "Point 3 wrap order (nara242b-004)",
                "catalogue_claim": "... 41567 93286 19474 05286 65690 55196 ...",
                "scan_fact": "Line-2 baseline ends '41567 [68671 struck / 93286 bubbled] 19474'; line-3 baseline reads '65690 55196, von diesem [bubble] 05286'; line-4 begins '68671 51524'. Diplomatic order is 93286 19474 65690 55196 05286 68671.",
            },
            {
                "field": "f. 789 top-left '19436 01159' & group count",
                "catalogue_claim": "95 groups; variants note says '19436 01159 written again at the head of f. 789 as a catchword, not counted'",
                "scan_fact": "f. 788 ends '78190; 05553', not '19436 01159' (so it is a header/cross-reference echoing Point 3, not a catchword). Moreover, upstream nara242b-004.text still included '19436 01159' at positions 66-67 despite its note; true message count is 93 groups (77 unique).",
            },
            {
                "field": "f. 788 Point 1 clear word after 52572",
                "catalogue_claim": "not printed in excerpt",
                "scan_fact": "Reads 'auch' (distinct u-bogen above u, identical to 'auch' in closing 'Ich halte sie auch'), not 'auf'.",
            },
            {
                "field": "f. 788 header Fernspruch date",
                "catalogue_claim": "17.XII. (confirmed)",
                "scan_fact": "Confirmed 'Auf Fernspruch No 2072 vom 17. XII.' with crossbar on '7', matching stamp 'abgegeben den 17/12/17 8.45 vorm.'",
            },
        ],
        "prior_art_and_key_check": {
            "gate1_cyphersolver_hits": 0,
            "cyphersolver_issue_1446": "Unrelated (Catalogue 656, Ludendorff to Stockholm, 26 July 1918, w791).",
            "adjacent_frames_checked": [534, 785, 786, 787, 788, 789, 790, 791],
            "clear_copy_found": False,
            "codebook_held_online": False,
            "recommended_archives": [
                "TNA Kew, ADM 137/4374 (1908 Verkehrsbuch) and ADM 137/4703 (cryptographic evaluations)",
                "Bundesarchiv-Militaerarchiv (BA-MA) RM 5 (Admiralstab der Marine / Seekriegsleitung)",
                "Politisches Archiv des Auswaertigen Amts (PAAA) for B 36232 (28 Oct 1917) to Reichskanzler",
            ],
        },
    }


def render_groups_tsv(stats: dict[str, Any]) -> str:
    occ_by_group: dict[str, list[int]] = {}
    slot_by_group: dict[str, list[str]] = {}
    for i, row in enumerate(OCCURRENCES, start=1):
        g = row[4]
        occ_by_group.setdefault(g, []).append(i)
        slot_by_group.setdefault(g, []).append(row[6])

    h1_map: dict[str, list[str]] = {}
    for p in stats["hamming1_pairs"]:
        h1_map.setdefault(p["a"], []).append(f"{p['b']}(d{p['diff_pos']})")
        h1_map.setdefault(p["b"], []).append(f"{p['a']}(d{p['diff_pos']})")

    lines = [
        "# Catalogue 12036 unique five-digit code groups (MIT License)",
        "group\tcount\td2\td2d3d4\toccurrence_indices\thamming1_neighbors\tgrammatical_slots",
    ]
    for g in sorted(occ_by_group):
        idxs = ",".join(str(x) for x in occ_by_group[g])
        neigh = ",".join(sorted(h1_map.get(g, []))) or "-"
        slots = " | ".join(dict.fromkeys(slot_by_group[g]))
        lines.append(f"{g}\t{len(occ_by_group[g])}\t{g[2]}\t{g[2:]}\t{idxs}\t{neigh}\t{slots}")
    return "\n".join(lines) + "\n"


def render_slots_tsv() -> str:
    lines = [
        "# Catalogue 12036 diplomatic occurrence sequence, frames 788-789 (MIT License)",
        "occ_id\tpoint\tframe\tline_note\tleft_context\tgroup\tright_context\tslot_hypothesis",
    ]
    for i, (pt, fr, ln, lc, g, rc, hyp) in enumerate(OCCURRENCES, start=1):
        lines.append(f"occ_{i:02d}\t{pt}\t{fr}\t{ln}\t{lc}\t{g}\t{rc}\t{hyp}")
    return "\n".join(lines) + "\n"


def render_report(stats: dict[str, Any]) -> str:
    d2_str = ", ".join(f"`{d}`: {stats['position_distributions_unique']['d2'][d]}" for d in "0123456789")
    d2_tot_str = ", ".join(f"`{d}`: {stats['position_distributions_total']['d2'][d]}" for d in "0123456789")
    rep_rows = "\n".join(f"| `{r['group']}` | {r['count']} |" for r in stats["repeated_groups"])
    trip_rows = "\n".join(
        f"| `({','.join(str(x) for x in t['positions'])})` | {t['bins']} | {t['dups']} | {t['expected_dups_uniform']:.2f} | "
        + (", ".join(f"`{x['key']}`×{x['count']}" for x in t["top"]) or "-")
        + " |"
        for t in stats["triple_collisions_unique"]
    )
    quad_rows = "\n".join(
        f"| `({','.join(str(x) for x in q['positions'])})` | {q['bins']} | {q['pair_count']} | {q['expected_lambda']:.2f} | `{q['poisson_p_ge']:.2e}` | "
        + (", ".join(f"`{a}`/`{b}`" for a, b in q["pairs"]) or "-")
        + " |"
        for q in stats["quad_collisions_unique"]
    )
    h1_rows = "\n".join(f"| `d{p['diff_pos']}` | `{p['a']}` | `{p['b']}` |" for p in stats["hamming1_pairs"])
    perm_rows = "\n".join(
        f"| `({','.join(str(x) for x in r['perm'])})` | {r['gaps_le_10']} | {r['gaps_le_50']} |"
        for r in stats["top_10_perms_by_gap"][:6]
    )
    diff_rows = "\n".join(
        f"| {d['idx_1based']} | `{d['diplomatic']}` | `{d['upstream_nara242b_004']}` |"
        for d in stats["order_diffs_vs_upstream"]
    )
    corr_rows = "\n".join(
        f"| {c['field']} | {c['catalogue_claim']} | {c['scan_fact']} |"
        for c in stats["catalogue_corrections"]
    )
    scan_rows = "\n".join(
        f"| `frame_{s['frame']:05d}.tif` | {s['bytes']:,} | `{s['sha256']}` | {s['content']} |"
        for s in stats["scans"]
    )

    return f"""# Catalogue 12036 — Archival Traffic Card & Structural Cryptanalysis

**Verdict:** `{stats['verdict']}` (no online codebook held; zero plaintext guesses fabricated)  
**Title:** {stats['title']}  
**Shelfmark:** {stats['shelfmark']} (NAID `{stats['naid']}`)  
**Date:** {stats['date']}  
**License:** MIT License (Copyright (c) 2026; free to use, modify, and distribute with attribution)

---

## 1. Summary

High-resolution inspection of 8 NARA T1022 roll 948 TIFF frames (`534`, `785`–`791`) confirms that no clear copy or contemporary decrypt survives among the inspected leaves. All **{stats['total_groups']} five-digit code groups ({stats['unique_groups']} unique, range `{stats['min_group']}`–`{stats['max_group']}`)** were audited directly against `frame_00788.tif` and `frame_00789.tif`.

Programmatic analysis reveals two decisive structural signatures that rule out uniform random running-key superencipherment:

1. **Middle digit (`d2`, 3rd digit) strictly confined to `{{1, 2, 3, 4, 5, 6}}`** across all **{stats['total_groups']}/{stats['total_groups']}** occurrences (`0`, `7`, `8`, `9` never occur; upper-bound probability for any 6-digit subset on {stats['unique_groups']} unique draws: **`{stats['d2_upper_p_any_6_subset']:.2e}`**, exact probability for `{{1..6}}`: **`{stats['d2_exact_p_1_to_6']:.2e}`**).
2. **Strong `(d0, d2, d3, d4)` and `(d2, d3, d4)` clustering**: {stats['quad_collisions_unique'][3]['pair_count']} unique pairs agree on `(d0, d2, d3, d4)` (`λ = {stats['quad_collisions_unique'][3]['expected_lambda']:.2f}`, Poisson **`p = {stats['quad_collisions_unique'][3]['poisson_p_ge']:.2e}`**), and {len(stats['hamming1_pairs'])} unique pairs lie at Hamming distance 1 (expected `{stats['hamming1_expected_in_60k']:.2f}` in a 60,000-group space), with **{stats['hamming1_by_pos']['d1']}/{len(stats['hamming1_pairs'])} differing solely in `d1`**.

This strongly indicates an un-superenciphered or statically transformed **60,000-group `XX[1-6]YY` codebook** (plausibly a digit-permuted `Verkehrsbuch`-class layout with `d2 d3 d4` = `100`–`699`, or an Admiralstab codebook encoding sub-entry/inflection variants in `d1`). Without the physical codebook, exact German word meanings cannot be recovered uniquely.

---

## 2. Diplomatic Transcription (Clear Context + Code Groups)

- **Header (`f. 788`):** `Berlin, den 17/12. 1917` | `v. A. w. B. 43721 B IV` (diagonal filing slash) | stamp `K. Z. 75811 / abgegeben den 17/12/17 / 8.45 vorm.` | printed `Noch heute! Telegramm an:` | `Vertreter im Gr. H. Qu.` | `Auf Fernspruch No 2072 vom 17. XII.` | `Bitte teilen Sie General Ludendorff als meine Stellungnahme zu seinen Fragen folgende Punkte mit:`
- **Point 1 (`f. 788`):** `1.) 32146 08629 als 43606 75318 ist durch 74472 noch so guten 07648 43100 08629, wie 22113 und 59289 zu 28393. Seine Wichtigkeit 50412 und 52572 auch 43100 24437 91529 für seine militärische Sicherung.`
- **Point 2 (`f. 788`):** `2.) [Beste?/Lasten?] 93412 der 50394 eines 91516 08629 [struck short word] 48459 32146 sehe ich in 55553 77301 79198 durch 25240. Wenn diese 43654, 48602 und 83234 36236 54351 mit 24117 unter gleichzeitiger 38675 23665 über die 55336 der 04525 48294 der 89550 durch 68643, nötigenfalls 22665 24117 25486.`
- **Point 3 (`f. 788`):** `3.) 19436 des 46419: 64544 54495 von 01159 22436 bis zu 41567 [struck 68671; bubbled 93286] 19474 / 65690 55196, von diesem [bubble] 05286 / 68671 51524 35629 und 82554 53468 / 55196 11123 15222 23436 78190; 05553`
- **Point 3 cont. (`f. 789`):** `[header: 19436 01159 — not counted]` `Zur 08611 der 08629 48294 würde eine nicht im [struck 2-char token] 53553 46419 68508 86674 auszubedingen sein, die etwa 48298 75448 außerhalb der 29629 08629 19436 verläuft. Sie ist gedacht als 62623 für 78603 00139 07429, möglichst 59296 bereits vorhandene 71381. 40100 07429 und 52429 werden 38331 an 08629`
- **Point 4 (`f. 789`):** `4.) 55336 von 24117 würde bis zum Abschluß der 52553 oder des [struck 3-digit fragment] obengenannten 54351 zu dauern haben.`
- **Closing (`f. 789`):** `Im übrigen verweise ich auf meine 12362 B 36232 vom 28. X. 1917 an den Reichskanzler, die dem Generalstab in Abschrift zugegangen ist. Ich halte sie auch jetzt noch in allen Punkten aufrecht. Der Chef des Admiralstabs. [stamp:] B I v.`

---

## 3. Catalogue Corrections & Order Comparison

| Field | Earlier Catalogue / Transcript | Verified Scan Fact |
|---|---|---|
{corr_rows}

### Differences vs. Upstream `nara242b-004` (95 Listed vs. 93 Diplomatic)

First, upstream `nara242b-004` inserts the repeated `f. 789` header **`19436 01159`** at 1-based positions {stats['upstream_extra_header_at_1based'][0]}–{stats['upstream_extra_header_at_1based'][1]} (contradicting its own `variants` note that it was "not counted"). After stripping those 2 repeated header tokens, both sequences share the **exact same multiset** of {stats['total_groups']} groups and differ solely at positions 51–54 around the encircled `68671 -> 93286` correction on `f. 788`:

| 1-based Pos | Diplomatic Baseline Order | Upstream `nara242b-004` |
|---:|---|---|
{diff_rows}

---

## 4. Statistical & Structural Findings (Programmatic)

- **Total / unique groups:** {stats['total_groups']} / {stats['unique_groups']} (`{stats['min_group']}`–`{stats['max_group']}`)
- **Repeated bigrams:** {len(stats['repeated_bigrams'])}
- **`d2` distribution (unique, n={stats['unique_groups']}):** {d2_str}
- **`d2` distribution (total, n={stats['total_groups']}):** {d2_tot_str}

### Repeated Code Groups

| Group | Count |
|---|---:|
{rep_rows}

### 3-Digit Subset Collisions (Unique Groups)

| Positions | Bins | Observed Dups | Expected (Uniform) | Top Repeated Keys |
|---|---:|---:|---:|---|
{trip_rows}

### 4-Digit Subset Pairwise Collisions (Unique Groups)

| Positions | Bins | Pairs | Poisson `λ` | `P(X ≥ obs)` | Pairs |
|---|---:|---:|---:|---:|---|
{quad_rows}

### Hamming-Distance-1 Pairs (`{len(stats['hamming1_pairs'])}` observed vs. `{stats['hamming1_expected_in_60k']:.2f}` expected)

| Diff Position | Group A | Group B |
|---|---|---|
{h1_rows}

### Top 6 Digit Permutations by Sequential Gap Density (`|diff| ≤ 10`)

| Permutation `(p0,p1,p2,p3,p4)` | Gaps `≤ 10` | Gaps `≤ 50` |
|---|---:|---:|
{perm_rows}

---

## 5. Archival Scans Verified (SHA-256)

Raw TIFF scans are archived locally and excluded from this repository mirror.

| Local File | Bytes | SHA-256 | Frame Content |
|---|---:|---|---|
{scan_rows}

---

## 6. Recommended Follow-Up (Physical Archives)

1. **TNA Kew `ADM 137/4374` & `ADM 137/4703`:** Check whether the 1908 *Verkehrsbuch* or a 1917 Admiralstab revision maps directly to `XX[1-6]YY` (or `d2 d3 d4` = `100`–`699`).
2. **BA-MA `RM 5` (Admiralstab / Seekriegsleitung):** Locate any clean draft or cipher copy of `K.Z. 75811` / `B 43721 B IV` (17 Dec 1917) or `Fernspruch 2072`.
3. **PAAA / BA-MA `RM 5`:** Retrieve `B 36232` (28 Oct 1917, to the Reichskanzler), whose noun slot is `12362` (and which `f. 534` shows cites `A 22291 IV` of 29 Oct 1915).
"""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Replay/generate Catalogue 12036 packet outputs.")
    parser.add_argument("--write", action="store_true", help="Regenerate JSON, TSVs, and REPORT_cat12036.md.")
    args = parser.parse_args(argv)

    stats = compute_stats()
    outputs = {
        "verified_cat12036.json": json.dumps(stats, indent=2, ensure_ascii=False) + "\n",
        "cat12036_groups.tsv": render_groups_tsv(stats),
        "cat12036_slots.tsv": render_slots_tsv(),
        "REPORT_cat12036.md": render_report(stats),
    }

    if args.write:
        for name, content in outputs.items():
            (HERE / name).write_text(content, encoding="utf-8", newline="\n")
        print(f"WROTE {len(outputs)} files ({stats['total_groups']} groups, {stats['unique_groups']} unique)")
        return 0

    # Read-only parity check
    mismatches = []
    for name, expected in outputs.items():
        p = HERE / name
        if not p.is_file():
            mismatches.append(f"{name}: missing")
        elif p.read_text(encoding="utf-8") != expected:
            mismatches.append(f"{name}: content drift")
    if mismatches:
        print("REPLAY FAIL:", "; ".join(mismatches))
        return 1
    print(
        f"REPLAY OK: {len(outputs)}/{len(outputs)} exact match "
        f"({stats['total_groups']} groups, {stats['unique_groups']} unique, "
        f"d2={''.join(stats['d2_allowed_digits'])}, "
        f"quad_0234_pairs={stats['quad_collisions_unique'][3]['pair_count']}, "
        f"h1={len(stats['hamming1_pairs'])})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
