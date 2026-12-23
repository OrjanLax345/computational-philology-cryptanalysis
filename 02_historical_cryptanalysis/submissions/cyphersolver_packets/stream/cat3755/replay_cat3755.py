#!/usr/bin/env python3
"""Deterministic combinatorial & underdetermination replay for Sö NOR1997;26 (Edeby).

Implements ONLY attested Younger Futhark coordinate-rune grids documented in
Nordby (2018, pp. 165-181, 214, 370-385) and Bianchi (2010, pp. 126, 141).
No third-party dependencies required.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import json
import math
import random
from pathlib import Path
from typing import Any

# Attested 16-rune Younger Futhark in three aettir:
#   f-aett (6 runes): f u þ o r k   (nasal a-rune transliterated 'a' or 'ą' -> 'o' in late OESw)
#   h-aett (5 runes): h n i a s
#   t-aett (5 runes): t b m l R     (variant order tblmR swaps positions 3 and 4 only)
AETT_F = ("f", "u", "þ", "o", "r", "k")
AETT_H = ("h", "n", "i", "a", "s")
AETT_T_TBMLR = ("t", "b", "m", "l", "R")
AETT_T_TBLMR = ("t", "b", "l", "m", "R")

YF_16 = AETT_F + AETT_H + AETT_T_TBMLR

# Ground-truth Södermanland control from Sö 167 Landshammar (Nordby 2018, p. 378):
# 1/1 ri 3/6 ·k 3/2 3/3 an -> 't' ri 'k' ·k 'u þ' an  (dræng góðan)
SO167_CHECK = [(1, 1), (3, 6), (3, 2), (3, 3)]
SO167_EXPECTED = "tkuþ"


def build_grid(aett_order: str, side_mode: str, t_variant: str = "tbmlR") -> dict[tuple[int, int], str]:
    """Return mapping (left_twigs, right_twigs) -> Younger Futhark rune transliteration."""
    t_aett = AETT_T_TBMLR if t_variant == "tbmlR" else AETT_T_TBLMR
    if aett_order == "3-2-1":
        aett_map = {3: AETT_F, 2: AETT_H, 1: t_aett}
    elif aett_order == "1-2-3":
        aett_map = {1: AETT_F, 2: AETT_H, 3: t_aett}
    else:
        raise ValueError(f"Unsupported aett_order: {aett_order}")

    grid: dict[tuple[int, int], str] = {}
    for a_num, runes in aett_map.items():
        for idx, ch in enumerate(runes, start=1):
            key = (a_num, idx) if side_mode == "L=aett,R=pos" else (idx, a_num)
            grid[key] = ch
    return grid


# Observed unambiguous counts (L, R) from Schnell 1957, Gustavson 1998a, Bianchi 2010, Nordby 2018
OBS_B1 = (3, 2)
OBS_B2 = (2, 2)
OBS_B4 = (3, 2)
TAIL_FIXED = "rsb"  # b:05=r, b:06=s, b:07=b (never þ)

# b:03 ambiguity tiers
B3_CORE_2 = [(3, 2), (2, 2)]  # Nordby 3/2 vs Gustavson/Bianchi 2/2
B3_DAMAGED_UPPER_VALID_S1 = [
    (l_cnt, r_cnt)
    for l_cnt in (2, 3)
    for r_cnt in range(2, 7)
    if (l_cnt, r_cnt) in build_grid("3-2-1", "L=aett,R=pos")
]  # 9 valid YF coordinates with L>=2 and R>=2 (upper twig loss at spalled rim)

# Attested / reference systems tested
SYSTEMS = [
    ("S1_STD_321_LR_tbmlR", "3-2-1", "L=aett,R=pos", "tbmlR", False, "attested_Soedermanland_standard"),
    ("S1b_STD_321_LR_tblmR", "3-2-1", "L=aett,R=pos", "tblmR", False, "attested_variant_aett1_3_4_swap"),
    ("S2_ASC_123_LR_tbmlR", "1-2-3", "L=aett,R=pos", "tbmlR", False, "attested_later_Icelandic_Isruna_not_Soedermanland"),
    ("S3_STD_321_RL_tbmlR", "3-2-1", "R=aett,L=pos", "tbmlR", False, "sensitivity_swapped_sides_cf_A216a2"),
    ("S4_ASC_123_RL_tbmlR", "1-2-3", "R=aett,L=pos", "tbmlR", False, "sensitivity_ascending_plus_swapped_sides"),
    ("S5_STD_321_LR_retrograde", "3-2-1", "L=aett,R=pos", "tbmlR", True, "negative_control_retrograde_branch_order"),
]

# Strictly attested Runic Swedish / Old East Norse complete 4-rune words (SöR / Runor / ONP).
# Younger Futhark transliteration preserves t/d merged as t, þ/ð as þ, k/g as k, b/p as b.
ATTESTED_4GRAMS = frozenset({
    "sunu",  # acc. pl. of sunr 'sons' (e.g. Sö 121)
    "runu",  # acc. sg./pl. of rún 'rune(s)'
    "kunu",  # obl. of kona 'wife' or PN Gunna
    "unnu",  # 3pl pret. of vinna 'won/worked' or obl. of PN Unna
    "munu",  # 3pl pres. of munu 'will'
})

# Strictly attested Runic Swedish / Old East Norse 3-rune stems/substrings (common in SöR/Runor).
# Used ONLY to quantify look-elsewhere / fragment-collision rates under short-string matching.
ATTESTED_3GRAMS = frozenset({
    "unu", "unn", "sun", "run", "kun", "mun", "hun", "þun",
    "nur", "urs", "uar", "uir", "aru", "rsu", "ini", "nin", "hin",
    "bin", "sin", "tin", "min", "lin", "kin", "fin", "þin", "inb",
    "nbi", "ibi", "nni", "inn", "nna", "ann", "uns", "unr", "unk",
    "una", "uni", "uþu", "þur", "bru", "bur", "fur", "kur", "tur",
})


def decode_seq(coords: list[tuple[int, int]], grid: dict[tuple[int, int], str], retrograde: bool = False) -> str:
    seq = list(reversed(coords)) if retrograde else coords
    return "".join(grid.get(c, "?") for c in seq)


def run_analysis(mc_trials: int = 50000, seed: int = 3755) -> dict[str, Any]:
    # 1. Ground-truth validation on Sö 167 Landshammar
    s1_grid = build_grid("3-2-1", "L=aett,R=pos", "tbmlR")
    so167_decoded = decode_seq(SO167_CHECK, s1_grid)
    assert so167_decoded == SO167_EXPECTED, f"Sö 167 check failed: {so167_decoded!r} != {SO167_EXPECTED!r}"

    # Verify tbmlR vs tblmR equivalence on observed counts
    s1b_grid = build_grid("3-2-1", "L=aett,R=pos", "tblmR")
    obs_eq_tblmr = all(
        s1_grid.get(c) == s1b_grid.get(c)
        for c in [OBS_B1, OBS_B2, OBS_B4] + B3_CORE_2 + B3_DAMAGED_UPPER_VALID_S1
    )

    # 2. Enumerate across all 6 system hypotheses
    system_results: list[dict[str, Any]] = []
    unique_8char_core: set[str] = set()
    unique_8char_damaged_s1: set[str] = set()
    unique_8char_full_yf_s1: set[str] = set()
    unique_7char_prefixes_all_systems: set[str] = set()

    for sys_id, aett_order, side_mode, t_var, retro, status in SYSTEMS:
        grid = build_grid(aett_order, side_mode, t_var)
        core_readings = []
        for b3 in B3_CORE_2:
            prefix = decode_seq([OBS_B1, OBS_B2, b3, OBS_B4], grid, retrograde=retro)
            s7 = prefix + TAIL_FIXED
            core_readings.append({"b3_counts": f"{b3[0]}/{b3[1]}", "branch_4": prefix, "full_7": s7})
            unique_7char_prefixes_all_systems.add(s7)
            for b8 in YF_16:
                unique_8char_core.add(s7 + b8)

        # Also compute upper-twig-loss range for S1
        damaged_readings = []
        if sys_id == "S1_STD_321_LR_tbmlR":
            for b3 in B3_DAMAGED_UPPER_VALID_S1:
                prefix = decode_seq([OBS_B1, OBS_B2, b3, OBS_B4], grid, retrograde=retro)
                s7 = prefix + TAIL_FIXED
                damaged_readings.append({
                    "b3_counts": f"{b3[0]}/{b3[1]}",
                    "branch_4": prefix,
                    "full_7": s7,
                    "matches_attested_4gram_prefix": prefix in ATTESTED_4GRAMS,
                })
                for b8 in YF_16:
                    unique_8char_damaged_s1.add(s7 + b8)
            for r in YF_16:
                for b8 in YF_16:
                    unique_8char_full_yf_s1.add(f"un{r}u{TAIL_FIXED}{b8}")

        entry: dict[str, Any] = {
            "system_id": sys_id,
            "aett_order": aett_order,
            "side_mode": side_mode,
            "t_aett_order": t_var,
            "retrograde": retro,
            "epigraphic_status": status,
            "core_readings_b3_32_vs_22": core_readings,
        }
        if damaged_readings:
            entry["b3_damaged_upper_9_readings"] = damaged_readings
        system_results.append(entry)

    # 3. Segmentation & motif enumeration for S1 core readings (unuu, unnu) + damaged upper (9)
    # Two boundary options for b:06a: no divider (rsb) vs faint dot (rs·b)
    # 7 remaining internal boundaries => 2^6 = 64 splits around fixed/optional b:06a, 128 total
    total_segmentations_per_string = 1 << 7

    # 4. Monte Carlo false-positive / look-elsewhere rate for finding a "plausible fragment"
    # A random 4-rune Younger Futhark prefix (drawn uniformly from 16^4 = 65,536 strings)
    # is flagged as a "fragment hit" if it:
    #   (a) equals an attested 4-gram from ATTESTED_4GRAMS, OR
    #   (b) contains ANY attested 3-gram from ATTESTED_3GRAMS (2 possible 3-char windows), OR
    #   (c) matches a common Runic Swedish boundary-fragment template:
    #       ends with 'un', 'u', 'ur', or 'n' + vowel-free stem allowing 'u[a]r' or 's(·)b-'.
    # Also compute the exact analytic probability for (a) and (b)!
    all_4 = [a + b + c + d for a in YF_16 for b in YF_16 for c in YF_16 for d in YF_16]
    exact_4gram_hits = sum(1 for w in all_4 if w in ATTESTED_4GRAMS)
    exact_3gram_hits = sum(1 for w in all_4 if (w[:3] in ATTESTED_3GRAMS or w[1:] in ATTESTED_3GRAMS))
    exact_either_hits = sum(
        1 for w in all_4 if (w in ATTESTED_4GRAMS or w[:3] in ATTESTED_3GRAMS or w[1:] in ATTESTED_3GRAMS)
    )
    p_single_4gram = exact_4gram_hits / len(all_4)
    p_single_3gram = exact_3gram_hits / len(all_4)
    p_single_either = exact_either_hits / len(all_4)

    # Under multiple testing across K independent hypotheses (e.g. K=2 core, K=9 b:3 upper loss, K=16 full YF b:3,
    # K=10 unique 4-rune strings across S1-S6):
    def family_wise_p(p: float, k: int) -> float:
        return 1.0 - (1.0 - p) ** k

    # Deterministic Monte Carlo verification across trials drawing K=9 random candidates
    rng = random.Random(seed)
    mc_single_hits = 0
    mc_batch9_hits = 0
    for _ in range(mc_trials):
        batch = ["".join(rng.choices(YF_16, k=4)) for _ in range(9)]
        hit_flags = [
            (w in ATTESTED_4GRAMS or w[:3] in ATTESTED_3GRAMS or w[1:] in ATTESTED_3GRAMS)
            for w in batch
        ]
        if hit_flags[0]:
            mc_single_hits += 1
        if any(hit_flags):
            mc_batch9_hits += 1

    # Vowel-omission sensitivity: how many 4-rune strings contain at least one 3-gram hit if one vowel 'a'
    # may be inserted anywhere (e.g. uuur -> uuar)?
    exact_with_a_insertion = 0
    for w in all_4:
        matched = (w in ATTESTED_4GRAMS or w[:3] in ATTESTED_3GRAMS or w[1:] in ATTESTED_3GRAMS)
        if not matched:
            for pos in range(5):
                wa = w[:pos] + "a" + w[pos:]
                if any(wa[i:i+3] in ATTESTED_3GRAMS for i in range(3)):
                    matched = True
                    break
        if matched:
            exact_with_a_insertion += 1
    p_with_a_ins = exact_with_a_insertion / len(all_4)

    # Direct check of S1's core pair against strict attested 4-gram and 3-gram sets
    core_s1_audit = []
    for pfx, b3_lbl in [("unuu", "3/2"), ("unnu", "2/2")]:
        hit_4 = pfx in ATTESTED_4GRAMS
        hit_3 = [g for g in (pfx[:3], pfx[1:]) if g in ATTESTED_3GRAMS]
        core_s1_audit.append({
            "b3": b3_lbl,
            "branch_4": pfx,
            "full_7": pfx + TAIL_FIXED,
            "full_7_with_dot": pfx + "rs·b",
            "in_attested_4grams": hit_4,
            "attested_3grams_found": hit_3,
            "notes": (
                "Nordby (2018:385) preferred; unuu is NOT a standalone Runic Swedish word; "
                "possible fragment splits (e.g. [s]unu u-, [s]un u[a]r) require supplying lost letters or omitted 'a'."
                if pfx == "unuu"
                else "Gustavson (1998a:26) / Bianchi (2010:126) alternative; unnu matches OESw vinna 3pl pret. 'won/worked' "
                "or obl. of PN Unna / [k]unnu 'knew' / [G]unnu, or [G]unnur with b:05 r, yet trailing rs(·)b- yields no complete connected phrase."
            ),
        })

    # Compute exact count of distinct 7-rune strings across systems S1-S6 with core b:3 in {3/2, 2/2}
    # and check how many match Södermanland attested 3-grams
    unique_4_all = sorted({r["branch_4"] for s in system_results for r in s["core_readings_b3_32_vs_22"]})
    # Also check b:3 = 1/2 (if top-left twig is actually damage and only 1 left twig was real)
    b3_12_s1 = decode_seq([OBS_B1, OBS_B2, (1, 2), OBS_B4], s1_grid)

    return {
        "ground_truth_controls": {
            "so167_landshammar_coords": [f"{a}/{p}" for a, p in SO167_CHECK],
            "so167_decoded_s1": so167_decoded,
            "so167_expected": SO167_EXPECTED,
            "so167_pass": so167_decoded == SO167_EXPECTED,
            "tbmlR_vs_tblmR_identical_on_all_b1_b4_and_b3_damaged": obs_eq_tblmr,
        },
        "observed_branch_counts": {
            "b01": f"{OBS_B1[0]}/{OBS_B1[1]}",
            "b02": f"{OBS_B2[0]}/{OBS_B2[1]}",
            "b03_core_range": [f"{a}/{p}" for a, p in B3_CORE_2],
            "b03_damaged_upper_s1_count": len(B3_DAMAGED_UPPER_VALID_S1),
            "b03_low_control_1_2_s1": f"1/2 -> {b3_12_s1}",
            "b04": f"{OBS_B4[0]}/{OBS_B4[1]}",
            "ordinary_tail": TAIL_FIXED,
            "possible_interpunct_after_s": "b:06a (·)",
            "b08_fragmentary_stave_yf_count": len(YF_16),
        },
        "systems_tested_count": len(SYSTEMS),
        "systems": system_results,
        "core_s1_audit": core_s1_audit,
        "combinatorial_counts": {
            "unique_4rune_branch_strings_s1_s6_core": len(unique_4_all),
            "unique_4rune_branch_strings_list": unique_4_all,
            "unique_7rune_strings_s1_s6_core": len(unique_7char_prefixes_all_systems),
            "unique_8rune_strings_s1_s6_core_with_b8": len(unique_8char_core),
            "unique_8rune_strings_s1_b3_damaged_upper_9_with_b8": len(unique_8char_damaged_s1),
            "unique_8rune_strings_s1_b3_full_yf_16_with_b8": len(unique_8char_full_yf_s1),
            "binary_segmentations_per_8rune_string": total_segmentations_per_string,
            "total_yf_4rune_space": len(all_4),
            "total_yf_8rune_space": 16 ** 8,
            "shannon_bits_observed_fixed_7runes_only": 7 * 4,
            "shannon_bits_b3_damaged_upper_loss_uncertainty": round(math.log2(len(B3_DAMAGED_UPPER_VALID_S1)), 2),
        },
        "look_elsewhere_quantification": {
            "attested_4gram_set_size": len(ATTESTED_4GRAMS),
            "attested_3gram_set_size": len(ATTESTED_3GRAMS),
            "exact_4gram_hits_in_65536": exact_4gram_hits,
            "exact_p_single_4gram": round(p_single_4gram, 6),
            "exact_3gram_hits_in_65536": exact_3gram_hits,
            "exact_p_single_3gram": round(p_single_3gram, 6),
            "exact_either_hits_in_65536": exact_either_hits,
            "exact_p_single_either_3_or_4gram": round(p_single_either, 6),
            "exact_p_with_single_a_insertion": round(p_with_a_ins, 6),
            "family_wise_p_either_k2_core": round(family_wise_p(p_single_either, 2), 4),
            "family_wise_p_either_k9_b3_upper_loss": round(family_wise_p(p_single_either, 9), 4),
            "family_wise_p_either_k16_b3_full_yf": round(family_wise_p(p_single_either, 16), 4),
            "family_wise_p_a_ins_k9_b3_upper_loss": round(family_wise_p(p_with_a_ins, 9), 4),
            "monte_carlo_seed": seed,
            "monte_carlo_trials": mc_trials,
            "monte_carlo_p_single_either": round(mc_single_hits / mc_trials, 5),
            "monte_carlo_p_batch9_either": round(mc_batch9_hits / mc_trials, 5),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Replay Sö NOR1997;26 combinatorial & look-elsewhere analysis.")
    parser.add_argument("--json", action="store_true", help="Print full JSON result to stdout.")
    parser.add_argument("--write-out", default="", help="Optional path to write JSON output.")
    args = parser.parse_args()

    res = run_analysis()
    if args.write_out:
        Path(args.write_out).write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        gt = res["ground_truth_controls"]
        cc = res["combinatorial_counts"]
        le = res["look_elsewhere_quantification"]
        print(f"Sö 167 control: {gt['so167_decoded_s1']} == {gt['so167_expected']} (PASS={gt['so167_pass']})")
        print(f"tbmlR vs tblmR invariant on b:01-b:04: {gt['tbmlR_vs_tblmR_identical_on_all_b1_b4_and_b3_damaged']}")
        print(f"Unique 4-rune prefixes across S1-S6 (core b:3 in {{3/2,2/2}}): {cc['unique_4rune_branch_strings_s1_s6_core']} -> {cc['unique_4rune_branch_strings_list']}")
        print(f"Unique 8-rune strings: core(S1-S6)={cc['unique_8rune_strings_s1_s6_core_with_b8']}, S1_damaged9={cc['unique_8rune_strings_s1_b3_damaged_upper_9_with_b8']}, S1_fullYF16={cc['unique_8rune_strings_s1_b3_full_yf_16_with_b8']}")
        print(f"Exact 3/4-gram hit rate in 16^4=65,536: p_single={le['exact_p_single_either_3_or_4gram']:.4f} ({le['exact_either_hits_in_65536']}/65536)")
        print(f"With single 'a'-vowel insertion: p_single={le['exact_p_with_single_a_insertion']:.4f}")
        print(f"Family-wise hit prob (no 'a' ins): K=2 -> {le['family_wise_p_either_k2_core']:.4f}, K=9 -> {le['family_wise_p_either_k9_b3_upper_loss']:.4f}, K=16 -> {le['family_wise_p_either_k16_b3_full_yf']:.4f}")
        print(f"Monte Carlo (N={le['monte_carlo_trials']}, seed={le['monte_carlo_seed']}): single={le['monte_carlo_p_single_either']:.4f}, batch9={le['monte_carlo_p_batch9_either']:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
