#!/usr/bin/env python3
"""Reproducible collation and ordering/permutation test suite for Bryggen B660
(N B660, BRM 237/12219, runes 20-29). The clear-text Ásbjǫrg inscription
(runes 1-19: aspiørg:hitpæstaparn:) is kept strictly separate.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import itertools
import json
from collections import Counter

# Nordby (2018: 98, fig. 22) transliteration of runes 20-29 (10 physical positions, 12 values).
# Each tuple: (nordby_pos, rune_val, orientation) where orientation in {"U"=upright, "I"=inverted}.
NORDBY_EXPANDED = [
    ("20", "æ", "I"),
    ("21", "n", "I"),
    ("22", "a", "U"),
    ("23", "r", "I"),
    ("24", "r", "U"),
    ("25a", "a", "U"),
    ("25b", "t", "I"),
    ("26", "a", "I"),
    ("27", "r", "I"),
    ("28", "u", "I"),
    ("29a", "þ", "I"),
    ("29b", "þ", "U"),
]

# Same 10 physical positions as single tokens (bind-runes unsplit, read L->R and R->L).
NORDBY_POSITIONS = ["æ", "n", "a", "r", "r", "at", "a", "r", "u", "þþ"]
NOR6_B_ORDER = ["φ", "u", "r", "a", "tA", "ṛ", "r", "A", "n", "æ"]

# Curated, strictly attested Old West Norse / medieval Norwegian forms (ONP/Fritzner).
# Spellings strictly obey runic orthography: þ = /θ, ð/, t = /t, d/.
OWN_TARGET_FORMULAS = {
    "æinar": "Einarr (m. pers. name, runic spelling æinar)",
    "raþþat": "ráð þat ('interpret/read that!')",
    "raþrunar": "ráð rúnar ('interpret runes!')",
    "raþþuþat": "ráð þú þat ('interpret you that!')",
    "runar": "rúnar (f. pl. 'runes')",
}

# Curated, strictly attested Old West Norse / medieval Norwegian forms (ONP/Fritzner).
# Spellings strictly obey runic orthography: þ = /θ, ð/, t = /t, d/.
OWN_LEX_4_CLEAN = {
    "raþa",  # ráða v. 'advise, interpret, read'
    "runa",  # rúna f. 'confidant'; gen. pl. rúna 'of runes'
    "uara",  # vara f. 'wares' / vera 'be' (var-/vára)
    "arar",  # árar f. pl. 'oars'
    "hann",  # hann m. pron. 'he' (only if P20=h)
    "hata",  # hata v. 'hate' (only if P20=h)
    "hara",  # hára adj. wk./gen. 'grey-haired' (only if P20=h)
    "auþr",  # auðr m. 'wealth' / Auðr pers. name
    "arþr",  # arðr m. 'plough, ard'
    "raþu",  # ráðu (imper. ráð + þú sandhi, cf. Sl 48 raþu)
    "þura",  # Þóra f. pers. name (u for /ó/)
    "þurr",  # Þórr theonym (u for /ó/)
    "þurt",  # þurrt / þurt n. adj. 'dry'
    "þrat",  # þrátt adv. 'constantly'
}
OWN_LEX_3_CLEAN = {
    "raþ",  # ráð n. / imper. 'read, interpret'
    "þat",  # þat dem. pron. 'that'
    "þar",  # þar adv. 'there'
    "run",  # rún f. 'rune'
    "nar",  # nár m. 'corpse' / nár 'near'
    "tar",  # tár n. 'tear'
    "aur",  # aurr m. 'gravel, mud'
    "þur",  # Þórr
    "han",  # hann (single-n runic spelling if P20=h)
    "har",  # hár n. 'hair' / hár adj. 'high' (if P20=h)
}

# Exact 10-rune/12-rune inventory under Nordby reading:
def check_formula_containment(letters: str) -> dict:
    have = Counter(letters)
    results = {}
    for word, gloss in OWN_TARGET_FORMULAS.items():
        need = Counter(word)
        missing = {ch: need[ch] - have.get(ch, 0) for ch in need if need[ch] > have.get(ch, 0)}
        leftover_map = {ch: have[ch] - need.get(ch, 0) for ch in have if have[ch] > need.get(ch, 0)}
        results[word] = {
            "gloss": gloss,
            "contained": not missing,
            "missing": missing,
            "leftover_count": sum(leftover_map.values()),
            "leftover": leftover_map,
        }
    return results


def test_orientation_and_interleaving() -> dict:
    """Test Skalmsta-style orientation partitioning and even/odd interleaving."""
    upright = "".join(ch for _, ch, ori in NORDBY_EXPANDED if ori == "U")
    inverted = "".join(ch for _, ch, ori in NORDBY_EXPANDED if ori == "I")
    even_exp = "".join(ch for i, (_, ch, _) in enumerate(NORDBY_EXPANDED) if i % 2 == 0)
    odd_exp = "".join(ch for i, (_, ch, _) in enumerate(NORDBY_EXPANDED) if i % 2 == 1)
    even_pos = "".join(NORDBY_POSITIONS[i] for i in range(0, len(NORDBY_POSITIONS), 2))
    odd_pos = "".join(NORDBY_POSITIONS[i] for i in range(1, len(NORDBY_POSITIONS), 2))

    # Full linear strings (both directions, plus P20=h alternative and P29=þ single / ey / ø)
    full_lr = "".join(ch for _, ch, _ in NORDBY_EXPANDED)
    seg_a_lr = "".join(ch for p, ch, _ in NORDBY_EXPANDED if int(p[:2]) <= 23)
    seg_b_lr = "".join(ch for p, ch, _ in NORDBY_EXPANDED if int(p[:2]) >= 24)

    candidates = {
        "full_nordby_LR": full_lr,
        "full_nordby_RL": full_lr[::-1],
        "full_P20h_LR": "h" + full_lr[1:],
        "full_P20h_RL": ("h" + full_lr[1:])[::-1],
        "full_P29single_LR": full_lr[:-1],
        "full_P29single_RL": full_lr[:-1][::-1],
        "segA_20_23_LR": seg_a_lr,
        "segA_20_23_RL": seg_a_lr[::-1],
        "segA_20_23_P20h_LR": "h" + seg_a_lr[1:],
        "segA_20_23_P20h_RL": ("h" + seg_a_lr[1:])[::-1],
        "segB_24_29_LR": seg_b_lr,
        "segB_24_29_RL": seg_b_lr[::-1],
        "upright_only_LR": upright,
        "upright_only_RL": upright[::-1],
        "inverted_only_LR": inverted,
        "inverted_only_RL": inverted[::-1],
        "even_expanded_LR": even_exp,
        "even_expanded_RL": even_exp[::-1],
        "odd_expanded_LR": odd_exp,
        "odd_expanded_RL": odd_exp[::-1],
        "even_positions_LR": even_pos,
        "odd_positions_LR": odd_pos,
    }

    hits_4 = {}
    hits_3 = {}
    for label, s in candidates.items():
        h4 = sorted({w for w in OWN_LEX_4_CLEAN if w in s})
        h3 = sorted({w for w in OWN_LEX_3_CLEAN if w in s})
        if h4:
            hits_4[label] = h4
        if h3:
            hits_3[label] = h3

    return {
        "candidate_count": len(candidates),
        "candidates": candidates,
        "lexicon_4_hits": hits_4,
        "lexicon_3_hits": hits_3,
    }


def test_segment_anagrams() -> dict:
    """Exhaustively enumerate distinct permutations of Seg A (r.20-23) and Seg B (r.24-29)."""
    seg_a_æ = sorted(set("".join(p) for p in itertools.permutations("ænar")))
    seg_a_h = sorted(set("".join(p) for p in itertools.permutations("hnar")))
    seg_b_perms = set("".join(p) for p in itertools.permutations("rataruþþ"))
    seg_b_nodu = set("".join(p) for p in itertools.permutations("ratarþþ"))

    # Check exact full-string matches for Seg A (4 chars) and 4-char/formula substrings for Seg B
    seg_a_æ_hits = [w for w in seg_a_æ if w in OWN_LEX_4_CLEAN]
    seg_a_h_hits = [w for w in seg_a_h if w in OWN_LEX_4_CLEAN]

    # Exact random expectation for matching 1 target word in a 4-letter anagram of 4 distinct chars
    # vs our 14-word list over 16^4:
    # For Seg B (8 chars = 5,040 distinct permutations), how many contain raþþat or raþ+þat?
    contains_raþþat = sum(1 for w in seg_b_perms if "raþþat" in w)
    contains_raþ_and_þat = sum(1 for w in seg_b_perms if "raþ" in w and "þat" in w)
    contains_any_4 = sum(1 for w in seg_b_perms if any(x in w for x in OWN_LEX_4_CLEAN))
    contains_any_3 = sum(1 for w in seg_b_perms if any(x in w for x in OWN_LEX_3_CLEAN))

    return {
        "segA_ae_nar_perm_count": len(seg_a_æ),
        "segA_ae_nar_exact_hits": seg_a_æ_hits,
        "segA_h_nar_perm_count": len(seg_a_h),
        "segA_h_nar_exact_hits": seg_a_h_hits,
        "segB_rataruþþ_perm_count": len(seg_b_perms),
        "segB_ratarþþ_perm_count": len(seg_b_nodu),
        "segB_perms_containing_raþþat": contains_raþþat,
        "segB_perms_containing_raþ_and_þat": contains_raþ_and_þat,
        "segB_perms_containing_any_lex4": contains_any_4,
        "segB_perms_containing_any_lex4_pct": round(100.0 * contains_any_4 / len(seg_b_perms), 1),
        "segB_perms_containing_any_lex3": contains_any_3,
        "segB_perms_containing_any_lex3_pct": round(100.0 * contains_any_3 / len(seg_b_perms), 1),
    }


def test_look_elsewhere_uniform_12() -> dict:
    """Analytical expectation of finding 'raþþat' or any OWN_LEX_4_CLEAN word in a random
    12-rune string over B660's 7-rune inventory {æ,n,a,r,t,u,þ} (multiset/order tests)."""
    # Exact probability in a uniform random string of length 12 over alphabet of size 7:
    # For a single 4-letter word in one window: (1/7)^4 = 1/2401; 9 windows x 2 dirs = 18 windows.
    # Upper-bound union expectation across 22 candidate strings (total length sum):
    # Computed directly over the actual Nordby candidate strings' 4-gram window counts.
    orient = test_orientation_and_interleaving()
    n_windows_4 = sum(max(0, len(s) - 3) for s in orient["candidates"].values())
    p_single_4 = len(OWN_LEX_4_CLEAN) / (7 ** 4)
    exp_hits_4_over_7 = n_windows_4 * p_single_4

    # Same over standard 16-rune Younger Futhark:
    p_single_4_yf16 = len(OWN_LEX_4_CLEAN) / (16 ** 4)
    exp_hits_4_over_16 = n_windows_4 * p_single_4_yf16

    return {
        "alphabet_size_b660_subset": 7,
        "lexicon_4_size": len(OWN_LEX_4_CLEAN),
        "lexicon_3_size": len(OWN_LEX_3_CLEAN),
        "total_4gram_windows_across_22_candidates": n_windows_4,
        "expected_4gram_hits_alpha7": round(exp_hits_4_over_7, 4),
        "expected_4gram_hits_yf16": round(exp_hits_4_over_16, 4),
    }


def run_all() -> dict:
    full_nordby = "".join(ch for _, ch, _ in NORDBY_EXPANDED)
    seg_a = "".join(ch for p, ch, _ in NORDBY_EXPANDED if int(p[:2]) <= 23)
    seg_b = "".join(ch for p, ch, _ in NORDBY_EXPANDED if int(p[:2]) >= 24)

    cont_full = check_formula_containment(full_nordby)
    cont_a = check_formula_containment(seg_a)
    cont_b = check_formula_containment(seg_b)
    orient = test_orientation_and_interleaving()
    anag = test_segment_anagrams()
    le = test_look_elsewhere_uniform_12()

    return {
        "target_id": 3698,
        "inscription": "N B660 (BRM 237/12219, runes 20-29), Bryggen, Bergen",
        "excluded_opening": "r.01-19: aspiørg:hitpæstaparn: (Ásbjǫrg, hit bezta barn)",
        "verdict": "TRAFFIC_CARD_ONLY",
        "counts": {
            "physical_positions_r20_r29": 10,
            "transliterated_values_nordby": 12,
            "bind_runes": ["P25 (a͡t / t͡A)", "P29 (þ͡þ / φ)"],
            "lacuna_between": "P23-P24 (with photo-verified dot before P24 per Nordby 2018: 98)",
        },
        "formula_containment_full_12": cont_full,
        "formula_containment_segA_20_23": cont_a,
        "formula_containment_segB_24_29": cont_b,
        "orientation_and_interleaving": orient,
        "segment_anagrams": anag,
        "look_elsewhere": le,
        "summary_conclusion": (
            "No unique, complete ordering rule (upright/inverted split, even/odd interleaving, "
            "L->R or R->L reading) accounts for all 10 positions / 12 rune-values of B660 r.20-29. "
            "Einarr (æinar) lacks i and leaves 8 of 12 values unused; ráð þú þat lacks a third þ; ráð rúnar leaves "
            "æ, t, r, þ unused; ráð þat consumes only 6 of the 8 values in r.24-29 (leaving r, ụ unused) "
            "and is severely underdetermined across permutations."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run_all(), indent=2, ensure_ascii=False))
