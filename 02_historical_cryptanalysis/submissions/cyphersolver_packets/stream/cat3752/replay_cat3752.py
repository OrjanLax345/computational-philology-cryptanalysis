#!/usr/bin/env python3
"""Reproducible epigraphic, system-validity, and combinatorial analysis for N B556 (Bryggen, BRM 0/79839).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.

Tests ONLY futhark divisions documented in K. Jonas Nordby (2018), Lonnruner
(pp. 50, 166-167, 175-186, 214-216, 260, 262, 344-345):
  - 3-aett 6:5:5 standard: fuþork / hnias / tbmlR (3-2-1, L=aett; plus 1-2-3, R=aett, tblmR)
  - 2-aett halfdeilur 8:8 (Membrana c. 1550)
  - 4-aett fjordeilur 4:4:4:4 (Liljegren 1832 / Icelandic)
  - 4-aett expanded 6:5:5:4 (Liljegren 1832: fuþork / hnias / tbmly / pægd)
  - 5-aett Bodley 572 fol. 41r 3:3:3:3:4 (5=fuþ, 4=ork, 3=hni, 2=ast, 1=bmlR; plus unattested 1-2-3-4-5 control)
  - 8-aett 2:2:2:2:2:2:2:2 (Icelandic manuscript note)
  - Elder Futhark 24-rune 8:8:8

Outputs structured JSON to stdout or --out <path>. Zero external dependencies required.
"""
from __future__ import annotations

import argparse
import itertools
import json
import random
import sys
from pathlib import Path
from typing import Any

# Strictly 16-rune Younger Futhark alphabet (zero dotted runes).
AETT_F = ("f", "u", "þ", "o", "r", "k")
AETT_H = ("h", "n", "i", "a", "s")
AETT_T_STD = ("t", "b", "m", "l", "R")
AETT_T_LM = ("t", "b", "l", "m", "R")
YF_16 = AETT_F + AETT_H + AETT_T_STD

# Strictly R1/R3-filtered 68-word Younger Futhark 3-rune lexicon (reused from cat3712 audit;
# verified: zero dotted runes, t=/t,d/ never /θ,ð/, þ=/θ,ð/, attested ONP/Fritzner senses).
ON_LEX_3 = {
    "aba": "Apa f. (fem. name, cf. B35 Bryggen)",
    "auk": "auk 'and' (conj.)",
    "bar": "bar 'carried' (bera pret. 3sg.)",
    "bur": "burr m. 'son' / búr n. 'chamber'",
    "far": "fár 'few' / far 'go!' (fara imp.)",
    "fat": "fat n. 'vessel, garment'",
    "fur": "fúr n. 'fire' / fór 'went' (fara pret.)",
    "han": "hann 'he' (pron.)",
    "har": "hár n. 'hair' / hár 'high' / herr m. 'army'",
    "hat": "háttr m. 'manner' / hatt 'hat' (acc.)",
    "hir": "hér 'here' (adv.)",
    "hun": "hon/hún 'she' (pron.)",
    "kaf": "gaf 'gave' (gefa pret. 1/3sg.)",
    "kar": "kar n. 'vessel, vat'",
    "kat": "kát adj. 'cheerful' / gat 'got' (geta pret. 1/3sg.)",
    "kuþ": "Guð m. 'God'",
    "lar": "lár n. 'chest, box' / lær n. 'thigh'",
    "lat": "lát 'let! / sound' (láta imp. / lát n.)",
    "lit": "lít 'look!' (líta imp.) / lit 'color' (acc.)",
    "luk": "lúk 'close!' (lúka imp.) / log n. 'flame'",
    "man": "man 'remembers' (muna pres. 1/3sg.)",
    "mar": "már m. 'seagull' / marr m. 'sea, horse'",
    "mat": "mat 'food' (acc. sg. matr)",
    "mik": "mik 'me' (pron. acc.)",
    "min": "mín/minn 'my' (poss.)",
    "mir": "mér 'to me' (pron. dat.)",
    "mun": "mun 'will' (munu) / 'remember!' (muna imp.)",
    "nam": "nam 'took' (nema pret. 1/3sg.)",
    "nat": "nátt f. 'night'",
    "raf": "raf n. 'amber'",
    "rak": "rak 'drove' (reka pret. 1/3sg.)",
    "ran": "rán n. 'plunder' / rann n. 'house'",
    "raþ": "ráð n. 'counsel' / 'interpret!' (ráða imp.)",
    "rik": "rík adj. 'powerful' (f. nom. / n. pl.)",
    "run": "rún f. 'rune'",
    "sak": "sak/søk f. 'case, cause'",
    "sal": "sal 'hall' (acc./dat. sg. salr)",
    "sar": "sár n. 'wound'",
    "sat": "sat 'sat' (sitja pret. 1/3sg.)",
    "saþ": "sáð n. 'seed'",
    "sik": "sik 'oneself' (refl. pron.)",
    "sin": "sín/sinn 'one's own' (poss.)",
    "sir": "sér 'sees / for oneself'",
    "sit": "sit 'sit!' (sitja imp.)",
    "sun": "sun 'son' (acc. sg. sunr)",
    "sur": "súr adj. 'sour' (f. nom. / n. pl.)",
    "tak": "tak 'take!' (taka imp.)",
    "tal": "tal n. 'number, speech'",
    "tam": "tam adj. 'tame' (f. nom. / n. pl.)",
    "tar": "tár n. 'tear'",
    "til": "til 'to, until' (prep.)",
    "tir": "tír 'glory' (acc./dat. sg. tírr)",
    "tun": "tún n. 'enclosure, farmyard'",
    "uar": "var 'was' (vera pret. 1/3sg.) / vár 'our / spring'",
    "uas": "vas 'was' (conservative vera pret.)",
    "uaþ": "vað n. 'ford, rope' / váð f. 'cloth, peril'",
    "ulf": "ulf 'wolf' (acc. sg. ulfr)",
    "uni": "uni 'dwell/be content' (una pres. subj.)",
    "þar": "þar 'there' (adv.)",
    "þat": "þat 'that' (dem. pron. n. sg.)",
    "þau": "þau 'they' (pron. n. pl.)",
    "þik": "þik 'thee' (pron. acc.)",
    "þin": "þín/þinn 'thy' (poss.)",
    "þir": "þér 'to thee / you pl.'",
    "þor": "Þórr (theonym)",
    "þri": "þrí- 'three' (combining form)",
    "þru": "þrú f. 'trough' (rare)",
    "þur": "Þór (theonym variant)",
}


def attested_divisions() -> list[dict[str, Any]]:
    """Every binary-rune futhark division documented in Nordby (2018: 50, 166-167, 175-186, 342)."""
    return [
        {
            "name": "YF 3-aett 6:5:5 standard (tbmlR), 3-2-1",
            "source": "Nordby 2018: 175, 185-186 (DR Schl12)",
            "attested_epigraphically": True,
            "groups": {"3": list(AETT_F), "2": list(AETT_H), "1": list(AETT_T_STD)},
        },
        {
            "name": "YF 3-aett 6:5:5 l/m-transposed (tblmR), 3-2-1",
            "source": "Nordby 2018: 342 (B490 Bryggen)",
            "attested_epigraphically": True,
            "groups": {"3": list(AETT_F), "2": list(AETT_H), "1": list(AETT_T_LM)},
        },
        {
            "name": "YF 3-aett 6:5:5 reversed (tbmlR), 1-2-3",
            "source": "Nordby 2018: 167, 176-177 (isruna / Icelandic mss.)",
            "attested_epigraphically": False,
            "groups": {"1": list(AETT_F), "2": list(AETT_H), "3": list(AETT_T_STD)},
        },
        {
            "name": "YF 2-aett halfdeilur 8:8",
            "source": "Nordby 2018: 166-167 (Membrana c. 1550)",
            "attested_epigraphically": False,
            "groups": {"2": list(YF_16[:8]), "1": list(YF_16[8:])},
        },
        {
            "name": "YF 4-aett fjordeilur 4:4:4:4 (4-3-2-1)",
            "source": "Nordby 2018: 167 (Liljegren 1832: 52)",
            "attested_epigraphically": False,
            "groups": {
                "4": list(YF_16[0:4]),
                "3": list(YF_16[4:8]),
                "2": list(YF_16[8:12]),
                "1": list(YF_16[12:16]),
            },
        },
        {
            "name": "YF 4-aett expanded 6:5:5:4 (1-2-3-4, incl. p,æ,g,d)",
            "source": "Nordby 2018: 167 (Liljegren 1832: 52, literal ascending order)",
            "attested_epigraphically": False,
            "groups": {
                "1": list(AETT_F),
                "2": list(AETT_H),
                "3": list(AETT_T_STD),
                "4": ["p", "æ", "g", "d"],
            },
        },
        {
            "name": "YF 4-aett expanded 6:5:5:4 UNATTESTED reversed (4-3-2-1)",
            "source": "Control permutation only (opposite of Liljegren 1832: 52 ascending order)",
            "attested_epigraphically": False,
            "groups": {
                "4": list(AETT_F),
                "3": list(AETT_H),
                "2": list(AETT_T_STD),
                "1": ["p", "æ", "g", "d"],
            },
        },
        {
            "name": "YF 5-aett Bodley 572 fol. 41r (5-4-3-2-1)",
            "source": "Nordby 2018: 50, Fig. 5 (Oxford ms., 10th/11th c.)",
            "attested_epigraphically": False,
            "groups": {
                "5": ["f", "u", "þ"],
                "4": ["o", "r", "k"],
                "3": ["h", "n", "i"],
                "2": ["a", "s", "t"],
                "1": ["b", "m", "l", "R"],
            },
        },
        {
            "name": "YF 5-aett Bodley 572 UNATTESTED reversed (1-2-3-4-5)",
            "source": "Control permutation only (NOT in Bodley 572 ms.)",
            "attested_epigraphically": False,
            "groups": {
                "1": ["f", "u", "þ"],
                "2": ["o", "r", "k"],
                "3": ["h", "n", "i"],
                "4": ["a", "s", "t"],
                "5": ["b", "m", "l", "R"],
            },
        },
        {
            "name": "YF 8-aett 2:2:2:2:2:2:2:2",
            "source": "Nordby 2018: 167 (later Icelandic mss.)",
            "attested_epigraphically": False,
            "groups": {str(8 - i): list(YF_16[2 * i : 2 * i + 2]) for i in range(8)},
        },
        {
            "name": "Elder Futhark 24-rune 3-aett 8:8:8",
            "source": "Nordby 2018: 165-166 (3x8 division)",
            "attested_epigraphically": False,
            "groups": {
                "3": ["f", "u", "þ", "a", "r", "k", "g", "w"],
                "2": ["h", "n", "i", "j", "ï", "p", "z", "s"],
                "1": ["t", "b", "e", "m", "l", "ŋ", "d", "o"],
            },
        },
    ]


def test_5_4_across_divisions() -> dict[str, Any]:
    """Check whether b2:2 = (5, 4) [L=aett] or (4, 5) [R=aett] is valid in each system."""
    results = []
    valid_count_attested = 0
    valid_count_all = 0
    for div in attested_divisions():
        g = div["groups"]
        val_la = g["5"][3] if ("5" in g and len(g["5"]) >= 4) else None
        val_ra = g["4"][4] if ("4" in g and len(g["4"]) >= 5) else None
        b21_la = sorted({row[2] for row in g.values() if len(row) >= 3})
        is_valid = (val_la is not None) or (val_ra is not None)
        if is_valid:
            valid_count_all += 1
            if "UNATTESTED" not in div["name"]:
                valid_count_attested += 1
        results.append({
            "system": div["name"],
            "source": div["source"],
            "attested_epigraphically": div["attested_epigraphically"],
            "L_aett_5_4": val_la,
            "R_aett_4_5": val_ra,
            "b2_1_minus_3_candidates_L_aett": b21_la,
            "valid_for_5_4": is_valid,
        })
    return {
        "systems_tested": len(results),
        "valid_in_documented_systems": valid_count_attested,
        "valid_including_unattested_control": valid_count_all,
        "details": results,
    }


def evaluate_b1() -> dict[str, Any]:
    """Evaluate b1:1 (belgrune 2/2, slight left-edge damage -> 2..3/2) across all 8 6:5:5 configs."""
    std_configs = []
    all_vals_strict: set[str] = set()
    all_vals_dmg_left: set[str] = set()
    for aett_order in ("3-2-1", "1-2-3"):
        for t_order in ("tbmlR", "tblmR"):
            t = AETT_T_STD if t_order == "tbmlR" else AETT_T_LM
            grid = {3: AETT_F, 2: AETT_H, 1: t} if aett_order == "3-2-1" else {1: AETT_F, 2: AETT_H, 3: t}
            for left_is_aett in (True, False):
                l_strict, r_strict = (2, 2)
                a, r = (l_strict, r_strict) if left_is_aett else (r_strict, l_strict)
                vs = grid[a][r - 1]
                all_vals_strict.add(vs)
                dmg = []
                for lv in (2, 3):
                    a2, r2 = (lv, 2) if left_is_aett else (2, lv)
                    if a2 in grid and r2 <= len(grid[a2]):
                        dmg.append(grid[a2][r2 - 1])
                all_vals_dmg_left.update(dmg)
                std_configs.append({
                    "config": f"{aett_order}|{t_order}|{'L=aett' if left_is_aett else 'R=aett'}",
                    "strict_2_2": vs,
                    "damaged_left_2to3_2": sorted(set(dmg)),
                })
    return {
        "strict_2_2_unique_values": sorted(all_vals_strict),
        "damaged_left_2to3_2_unique_values": sorted(all_vals_dmg_left),
        "note": "Under strict 2/2, all 8 attested 6:5:5 configs map identically to 'n' (nauðr). Allowing a lost 3rd left pocket (2..3/2) yields {n, u} (3-2-1 L=aett), {n, b} (1-2-3 L=aett), or {n, i} (R=aett).",
        "per_config": std_configs,
    }


def evaluate_b2_controls() -> dict[str, Any]:
    """Evaluate b2 = (-/3, 5/4, i) under (a) unattested reversed Bodley 572, and (b) counterfactual damaged b2:2 = (?/4)."""
    # (a) Unattested reversed Bodley 572 (1-2-3-4-5, L=aett): 5/4 = 'R', -/3 = {þ, k, i, t, l}, b2:3 = 'i'
    rev_bod_fwd = [f"{c}Ri" for c in ("þ", "k", "i", "t", "l")]
    rev_bod_rev = [s[::-1] for s in rev_bod_fwd]
    rev_bod_hits = sorted(s for s in rev_bod_fwd + rev_bod_rev if s in ON_LEX_3)

    # (a2) UNATTESTED reversed 4-aett expanded 6:5:5:4 (4-3-2-1, opposite of Liljegren 1832: 52 ascending 1-2-3-4),
    #      ONLY valid with swapped R=aett (b2:2 = 4/5 -> 'r', b2:1 = 3/? -> {h,n,i,a,s}, b2:3 = 'i').
    exp4_fwd = [f"{c}ri" for c in ("h", "n", "i", "a", "s")]
    exp4_rev = [s[::-1] for s in exp4_fwd]
    exp4_hits = sorted(s for s in exp4_fwd + exp4_rev if s in ON_LEX_3)

    # (b) Counterfactual: IF 5/4 were treated as a miscounted/invalid left twig count (keeping only right=4 -> ?/4)
    cf_strings: set[str] = set()
    cf_std_strings: set[str] = set()
    cf_per_cfg = []
    for aett_order in ("3-2-1", "1-2-3"):
        for t_order in ("tbmlR", "tblmR"):
            t = AETT_T_STD if t_order == "tbmlR" else AETT_T_LM
            grid = {3: AETT_F, 2: AETT_H, 1: t} if aett_order == "3-2-1" else {1: AETT_F, 2: AETT_H, 3: t}
            for left_is_aett in (True, False):
                if left_is_aett:
                    b1_opts = sorted({row[2] for row in grid.values() if len(row) >= 3})
                    b2_opts = sorted({row[3] for row in grid.values() if len(row) >= 4})
                else:
                    b1_opts = sorted(grid[3])
                    b2_opts = sorted({row[3] for row in grid.values() if len(row) >= 4}) if False else sorted(
                        {grid[r][3] for r in grid if len(grid[r]) >= 4}
                    )
                # Right=4 with R=aett means aett=4, INVALID in 6:5:5!
                if not left_is_aett:
                    cf_per_cfg.append({
                        "config": f"{aett_order}|{t_order}|R=aett",
                        "valid_strings": 0,
                        "hits": [],
                    })
                    continue
                fwd = [f"{a}{b}i" for a, b in itertools.product(b1_opts, b2_opts)]
                rev = [s[::-1] for s in fwd]
                all_c = sorted(set(fwd + rev))
                hits = sorted(s for s in all_c if s in ON_LEX_3)
                cf_strings.update(all_c)
                if aett_order == "3-2-1" and t_order == "tbmlR":
                    cf_std_strings.update(all_c)
                cf_per_cfg.append({
                    "config": f"{aett_order}|{t_order}|L=aett",
                    "valid_strings": len(all_c),
                    "strings": all_c,
                    "hits": hits,
                })

    cf_hits = sorted(s for s in cf_strings if s in ON_LEX_3)
    return {
        "reversed_bodley_572_control": {
            "forward": rev_bod_fwd,
            "retrograde": rev_bod_rev,
            "lexicon_hits": rev_bod_hits,
            "note": "Unattested control order (1-2-3-4-5, opposite of Bodley 572 ms. 5-4-3-2-1); yields 0 Old Norse words.",
        },
        "liljegren_4aett_expanded_R_aett_control": {
            "forward": exp4_fwd,
            "retrograde": exp4_rev,
            "lexicon_hits": exp4_hits,
            "note": "UNATTESTED reversed control (4-3-2-1, opposite of Liljegren 1832: 52 ascending 1-2-3-4 printed in Nordby 2018: 167) with swapped R=aett (4/5='r', 3/?={h,n,i,a,s}); yields 0 Old Norse words.",
        },
        "counterfactual_drop_b22_left_keep_right4": {
            "std_321_tbmlR_L_aett_strings": sorted(cf_std_strings),
            "std_hits": sorted(s for s in cf_std_strings if s in ON_LEX_3),
            "total_distinct_strings": len(cf_strings),
            "total_lexicon_hits": cf_hits,
            "hit_glosses": {h: ON_LEX_3[h] for h in cf_hits},
            "per_config": cf_per_cfg,
        },
    }


def look_elsewhere(n_candidates: int, n_trials: int = 20000, seed: int = 3752) -> dict[str, Any]:
    total_space = len(YF_16) ** 3
    k_lex = len(ON_LEX_3)
    p_single = k_lex / total_space
    p_none = 1.0
    for i in range(n_candidates):
        p_none *= (total_space - k_lex - i) / (total_space - i)
    p_any_exact = 1.0 - p_none

    rng = random.Random(seed)
    all_words = ["".join(t) for t in itertools.product(YF_16, repeat=3)]
    lex_set = set(ON_LEX_3.keys())
    hits_ge1 = 0
    total_hits = 0
    for _ in range(n_trials):
        s = rng.sample(all_words, n_candidates)
        c = sum(1 for w in s if w in lex_set)
        total_hits += c
        if c >= 1:
            hits_ge1 += 1
    return {
        "word_length": 3,
        "alphabet_size": len(YF_16),
        "total_rune_strings": total_space,
        "lexicon_size": k_lex,
        "single_random_string_hit_rate": round(p_single, 6),
        "candidates_tested": n_candidates,
        "expected_hits_by_chance": round(n_candidates * p_single, 3),
        "exact_familywise_p_ge_1_hit": round(p_any_exact, 6),
        "mc_trials": n_trials,
        "mc_seed": seed,
        "mc_p_ge_1_hit": round(hits_ge1 / n_trials, 6),
        "mc_mean_hits": round(total_hits / n_trials, 3),
    }


def run_analysis() -> dict[str, Any]:
    b2_ctrl = evaluate_b2_controls()
    n_cf = b2_ctrl["counterfactual_drop_b22_left_keep_right4"]["total_distinct_strings"]
    return {
        "target_id": "cat3752",
        "object": "Bryggen runic stick N B556 (Bergen University Museum, BRM 0/79839)",
        "archaeological_date": "ca. 1185 (Knirk correlation, Nordby 2018: 344)",
        "side_label_mapping": "Nordby a = RuneS/Runor §B (-u mik man ek þik); Nordby b (b1, b2) = RuneS/Runor §A (-<b> þþþ · --)",
        "verdict": "TRAFFIC_CARD_ONLY",
        "sources": [
            {
                "label": "Nordby 2018 monograph (primary object catalogue)",
                "citation": "Nordby, K. Jonas. 2018. Lønnruner. Kryptografi i runeinnskrifter fra vikingtid og middelalder. PhD diss., University of Oslo (pp. 50, 166-167, 175-186, 214-216, 260, 262, 344-345).",
                "file": "Nordby_2018_Lonnruner.pdf",
                "bytes": 29412566,
                "sha256": "bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0",
            },
            {
                "label": "Kallstrom Humlegarden comparison report",
                "citation": "Källström, Magnus. Ett runben från kvarteret Humlegården 12, Sigtuna, Uppland. Runrapport från Riksantikvarieämbetet (pp. 4-6).",
                "url": "https://raa.diva-portal.org/smash/get/diva2%3A1234581/FULLTEXT01.pdf",
                "file": "Kallstrom_Humlegarden_1234581.pdf",
                "bytes": 444548,
                "sha256": "8b8307831173e1017828058bdd98bb9e35a821846b27f018c88a364f96efe273",
            },
            {
                "label": "RuneS database entry 3484",
                "citation": "RuneS-Database (Göttingen Academy), Find 3484 = N B556.",
                "url": "https://www.runesdb.de/en/find/3484",
                "file": "runes_3484_B556.html",
                "bytes": 62671,
                "sha256": "1118b5fc1355668fcc2d61f12fcf82ede272cb88dd75cfe4b19ee3c0f9ba15fb",
            },
            {
                "label": "Runor (Riksantikvarieämbetet) record",
                "citation": "Runor database, N B556 (BRM 0/79839).",
                "url": "https://app.raa.se/open/runor/inscription?id=a5cc1ad2-1c66-4318-a780-a02968ae2241",
                "file": "linked_0.html",
                "bytes": 125598,
                "sha256": "d7c3fa8aa653a3c5ae68a3a4edd2c6780784f2dd02350fdf145eebb025d39231",
            },
        ],
        "system_validity_5_4": test_5_4_across_divisions(),
        "b1_analysis": evaluate_b1(),
        "b2_controls": b2_ctrl,
        "look_elsewhere_controls": {
            "reversed_bodley_10_candidates": look_elsewhere(10),
            "liljegren_4aett_10_candidates": look_elsewhere(10, seed=3753),
            "counterfactual_drop_b22_left": look_elsewhere(n_cf),
        },
        "lexicon_counts": {"ON_LEX_3_size": len(ON_LEX_3)},
    }


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Replay analysis for cat3752 (N B556 Bryggen).")
    p.add_argument("--out", default="", help="Optional path to write JSON output.")
    args = p.parse_args(argv)
    res = run_analysis()
    payload = json.dumps(res, indent=2, ensure_ascii=False) + "\n"
    if args.out:
        Path(args.out).write_text(payload, encoding="utf-8")
        print(f"Wrote {args.out}")
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
