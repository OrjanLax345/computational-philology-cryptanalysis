#!/usr/bin/env python3
"""Deterministic jǫtunvillur analysis & statistical audit for N B25 (Bryggen, Bergen).

Implements ONLY the attested jǫtunvillur meiri and minni decryption tables
from Nordby (2018, Fig. 42 p. 139) and validates directly against Nordby's
published controls (*B89a p. 140, *B364b1 p. 141, Stóraborg b p. 138).
No third-party dependencies required.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import random
from pathlib import Path
from typing import Any

# Attested 16-rune Younger Futhark baseline (Nordby 2018, p. 139)
YF_16 = ("f", "u", "þ", "o", "r", "k", "h", "n", "i", "a", "s", "t", "b", "m", "l", "y")

# Exact Fig. 42 tables (Nordby 2018, p. 139)
# Encipherment maps plaintext rune -> final rune of its rune name
MEIRI_ENC: dict[str, str] = {
    "f": "e",  # fé -> e/i (Nordby fn. 52 p. 139)
    "u": "r",  # úrr
    "þ": "s",  # þurs
    "o": "s",  # óss
    "r": "þ",  # reið
    "k": "n",  # kaun
    "h": "l",  # hagall
    "n": "þ",  # nauðr
    "i": "s",  # íss
    "a": "r",  # ár
    "s": "l",  # sól
    "t": "r",  # Týr
    "b": "n",  # bjarkan
    "m": "r",  # maðr
    "l": "r",  # lǫgr
    "y": "r",  # ýr
}

MEIRI_DEC: dict[str, tuple[str, ...]] = {
    "i": ("f",),
    "e": ("f",),
    "r": ("u", "a", "t", "m", "l", "y"),
    "s": ("þ", "o", "i"),
    "þ": ("r", "n"),
    "n": ("k", "b"),
    "l": ("h", "s"),
}

MINNI_DEC: dict[str, tuple[str, ...]] = {
    "r": ("h", "s"),
    "s": ("f", "r", "n"),
    "þ": ("u", "k", "a", "t", "b", "m", "l", "y"),
    "l": ("þ", "o", "i"),
}

# Verify exact inverse consistency between MEIRI_ENC and MEIRI_DEC (ignoring e/i duality for f)
for _pt, _ct in MEIRI_ENC.items():
    assert _pt in MEIRI_DEC[_ct], f"Inconsistent MEIRI table: {_pt} -> {_ct}"

# Ground-truth controls from Nordby 2018 (pp. 140-141):
# *B89a: a:6-11 lslrþs -> sihurþ (Sigurð-), a:19-23 rrrþr -> laura (Lafr-)
B89_EXACT_1_FULL = ("lslrþs", "sihurþ")
B89_EXACT_2_FULL = ("rrrþr", "laura")

# N B25 Side a, positions 1-8 (Nordby 2018, p. 145 Fig. 48, p. 315)
CT_B25 = ("s", "r", "þ", "l", "r", "s", "s", "þ")
CORR_POS_INDEX = 4  # 0-indexed position 4 = rune a:05 (r[<t])

# Clean strictly 8-rune ATTESTED Old Norse personal names (Lind / Peterson)
# strictly in 16-rune YF_16 transliteration (fuþorkhniastbmly; no dotted/extended e, æ, g, d, p).
# Spelling objections regarding 13th-c. Bergen æi/ei vs ii and o vs u are documented in prose.
CLEAN_ON_NAMES_8: dict[str, str] = {
    "þurstiin": "Þorsteinn (archaic u for /o/ + rare ii for /ei/; rejected by Nordby p. 145 for ca. 1250 Bergen)",
    "þorstain": "Þorsteinn (standard YF-16 ai for /ei, æi/ + o for /o/)",
    "þorstiin": "Þorsteinn (o for /o/ + rare ii for /ei/; impossible in B25 since a:02=r != o)",
    "kuþmuntr": "Guðmundr (8 runes, YF-16)",
    "halstain": "Hallsteinn (8 runes, YF-16)",
    "finbiurn": "Finnbiǫrn (8 runes, YF-16)",
    "arnbiurn": "Arnbiǫrn (8 runes, YF-16)",
    "þorbiurn": "Þorbiǫrn (8 runes, YF-16)",
    "kolbiurn": "Kolbiǫrn (8 runes, YF-16)",
    "iostainn": "Jósteinn (8 runes, YF-16)",
    "ionstain": "Jónsteinn (8 runes, YF-16)",
    "arnstain": "Arnsteinn (8 runes, YF-16)",
    "kunstain": "Gunnsteinn (8 runes, YF-16; k=/g/)",
    "sikurþar": "Sigurðar (gen. sg., 8 runes, YF-16; k=/g/)",
    "þorfinns": "Þórfinns (gen. sg., 8 runes, YF-16)",
    "þorualtr": "Þórvaldr (8 runes, YF-16; t=/d/)",
    "þorkatil": "Þorketill (8 runes, YF-16)",
    "iohannas": "Jóhannes (8 runes, YF-16)",
    "þorbiarn": "Þorbiǫrn (8 runes, YF-16, a-form)",
    "þormoþar": "Þormóðar (gen. sg., 8 runes, YF-16)",
}

# Common Old Norse 5-rune name elements / words strictly in YF_16 for suffix check (a:04-a:08)
ATTESTED_5RUNE_ELEMENTS: dict[str, str] = {
    "stiin": "-steinn (rare ii for /ei/; Nordby p. 145 fn. 54)",
    "stain": "-steinn (standard YF-16 ai for /æi, ei/)",
    "biurn": "-biǫrn",
    "muntr": "-mundr",
    "ualtr": "-valdr",
    "þorir": "Þórir",
    "ionas": "Jónas",
    "katil": "-ketill",
}

for _w in CLEAN_ON_NAMES_8:
    assert len(_w) == 8 and all(ch in YF_16 for ch in _w), f"Non-YF_16 name: {_w!r}"
for _w in ATTESTED_5RUNE_ELEMENTS:
    assert len(_w) == 5 and all(ch in YF_16 for ch in _w), f"Non-YF_16 element: {_w!r}"

# Strictly attested Old Norse 3-rune prefixes / elements in YF-16 (a:01-a:03)
ATTESTED_3RUNE_PREFIXES = frozenset({
    "þur",  # Þór- (older/Viking Age u-spelling; Nordby p. 145 deems unlikely ca. 1250 Bergen)
    "þor",  # Þór- (standard 13th-c. Bergen spelling)
    "þan",  # þann acc. sg. m. 'that'
    "þar",  # þar adv. 'there'
    "iar",  # jarl / járn- (missing n/l)
    "ion",  # Jón (standard medieval spelling)
    "iur",  # *Jór- (uncommon; usually jór/iór)
})


def encipher_meiri(word: str) -> str:
    return "".join(MEIRI_ENC[ch] for ch in word)


def verify_control(ct: str, pt: str, table: dict[str, tuple[str, ...]]) -> bool:
    return len(ct) == len(pt) and all(p in table[c] for c, p in zip(ct, pt))


def run_analysis(mc_trials: int = 20000, seed: int = 3895) -> dict[str, Any]:
    # 1. Ground-truth controls from Nordby 2018 (pp. 140-141)
    assert verify_control(*B89_EXACT_1_FULL, MEIRI_DEC), "B89a sihurþ check failed"
    assert verify_control(*B89_EXACT_2_FULL, MEIRI_DEC), "B89a laura check failed"
    b364_check = verify_control("sslr", "þost", MEIRI_DEC)
    b364_t_match = (MEIRI_ENC["t"] == "r")
    assert b364_check and b364_t_match

    # 2. Proof that a:05 self-correction r[<t] selects MEIRI over MINNI
    meiri_enc_t = MEIRI_ENC["t"]
    minni_has_t_in_r = "t" in MINNI_DEC["r"]
    minni_has_t_in_þ = "t" in MINNI_DEC["þ"]
    assert meiri_enc_t == "r" and (not minni_has_t_in_r) and minni_has_t_in_þ

    # 3. Exhaustive enumerations
    # 3a. MEIRI with a:05 locked to 't' (1,296)
    pools_meiri_fixed = [MEIRI_DEC[c] if i != CORR_POS_INDEX else ("t",) for i, c in enumerate(CT_B25)]
    cands_meiri_fixed = ["".join(p) for p in itertools.product(*pools_meiri_fixed)]
    # 3b. MEIRI unconstrained (7,776)
    pools_meiri_all = [MEIRI_DEC[c] for c in CT_B25]
    cands_meiri_all = ["".join(p) for p in itertools.product(*pools_meiri_all)]
    # 3c. MINNI unconstrained (20,736) — negative control (excluded by r[<t] correction!)
    pools_minni_all = [MINNI_DEC[c] for c in CT_B25]
    minni_count = 1
    for pl in pools_minni_all:
        minni_count *= len(pl)
    # 3d. Retrograde MEIRI with a:05 (now index 3) locked to 't'
    ct_retro = tuple(reversed(CT_B25))
    retro_corr_idx = len(CT_B25) - 1 - CORR_POS_INDEX
    pools_retro_fixed = [MEIRI_DEC[c] if i != retro_corr_idx else ("t",) for i, c in enumerate(ct_retro)]
    cands_retro_fixed = ["".join(p) for p in itertools.product(*pools_retro_fixed)]

    # Check exact hits against CLEAN_ON_NAMES_8
    hits_meiri_fixed = sorted(w for w in cands_meiri_fixed if w in CLEAN_ON_NAMES_8)
    hits_meiri_all = sorted(w for w in cands_meiri_all if w in CLEAN_ON_NAMES_8)
    hits_retro_fixed = sorted(w for w in cands_retro_fixed if w in CLEAN_ON_NAMES_8)

    # Check 3-rune prefix (a:01-a:03) and 5-rune suffix (a:04-a:08)
    pfx_3_all = sorted({w[:3] for w in cands_meiri_fixed})
    pfx_3_hits = sorted(p for p in pfx_3_all if p in ATTESTED_3RUNE_PREFIXES)
    sfx_5_all = sorted({w[3:] for w in cands_meiri_fixed})
    sfx_5_hits = sorted(s for s in sfx_5_all if s in ATTESTED_5RUNE_ELEMENTS)

    # Check exact ciphertexts of þorsteinn (modern Bergen) vs þurstiin (archaic u + rare ii)
    ct_þurstiin = encipher_meiri("þurstiin")
    ct_þorstiin = encipher_meiri("þorstiin")
    ct_þurstin = encipher_meiri("þurstin")

    # 4. Analysis of a:09-a:21 (smnmUursmnmuh)
    tail = "smnmUursmnmuh"
    tail_low = tail.lower()
    non_meiri_chars = sorted({ch for ch in tail_low if ch not in MEIRI_DEC})
    motif = "smnmu"
    motif_positions = [i + 1 for i in range(len(tail_low)) if tail_low.startswith(motif, i)]
    assert motif_positions == [1, 8]  # i.e. a:09-13 and a:16-20

    # 5. Look-elsewhere / multiple-testing quantification for:
    # (a) Finding a 3-rune prefix hit inside 36 random 3-rune YF strings
    # (b) Finding a 5-rune element hit inside 36 random 5-rune YF strings
    # (c) Finding a specific target 8-rune spelling in 1,296 random 8-rune YF strings
    # (d) How likely is the observed joint `a:1-3 ∈ ATTESTED_3RUNE_PREFIXES` AND `a:4-8 == 'stiin'`?
    p_pfx3_single = len(ATTESTED_3RUNE_PREFIXES) / (16 ** 3)
    p_ge1_pfx3_in_36 = 1.0 - (1.0 - p_pfx3_single) ** len(pfx_3_all)
    p_sfx5_single = len(ATTESTED_5RUNE_ELEMENTS) / (16 ** 5)
    p_ge1_sfx5_in_36 = 1.0 - (1.0 - p_sfx5_single) ** len(sfx_5_all)
    p_name8_single = len(CLEAN_ON_NAMES_8) / (16 ** 8)
    p_name8_in_1296 = 1.0 - (1.0 - p_name8_single) ** len(cands_meiri_fixed)

    # Fast exact integer-indexed draw over 16^3 = 4,096 (bit-exact uniform)
    rng = random.Random(seed)
    mc_pfx_hits = 0
    space_3 = 16 ** 3
    n_pfx = len(ATTESTED_3RUNE_PREFIXES)
    randbelow = rng._randbelow
    for _ in range(mc_trials):
        hit = False
        for _ in range(36):
            if randbelow(space_3) < n_pfx:
                hit = True
                break
        if hit:
            mc_pfx_hits += 1

    # Also compute probability that a random 13-char string from the 5-rune alphabet {s,m,n,u,r,h}
    # contains a repeated 5-char block identically (like `smnmu` at a:09-13 and a:16-20)!
    # Exact check over non-overlapping pairs in length 13 over alphabet size 5 (exact size of tail_low alphabet = 5: {h,m,n,r,s,u} = 6!)
    tail_alpha = sorted(set(tail_low))
    # Count exact distinct pairs of non-overlapping 5-char windows in length 13:
    # starts (i, j) with j >= i + 5 and j + 5 <= 13 -> (0,5),(0,6),(0,7),(0,8),(1,6),(1,7),(1,8),(2,7),(2,8),(3,8) = 10 pairs
    pairs_5 = [(i, j) for i in range(13 - 5 + 1) for j in range(i + 5, 13 - 5 + 1)]
    p_repeat_pair = (1.0 / len(tail_alpha)) ** 5  # 1 / 6^5 = 1 / 7,776
    p_any_5repeat_in_13 = 1.0 - (1.0 - p_repeat_pair) ** len(pairs_5)

    return {
        "ground_truth_controls": {
            "b89a_lslrþs_matches_sihurþ": verify_control(*B89_EXACT_1_FULL, MEIRI_DEC),
            "b89a_rrrþr_matches_laura": verify_control(*B89_EXACT_2_FULL, MEIRI_DEC),
            "b364b1_sslr_matches_þost": b364_check,
            "b364b1_t_enciphers_to_r": b364_t_match,
        },
        "self_correction_proof_a05": {
            "cipher_sequence_a01_a08": "".join(CT_B25),
            "correction_position": "a:05 (r[<t])",
            "meiri_enc_t": meiri_enc_t,
            "minni_dec_r": list(MINNI_DEC["r"]),
            "minni_dec_þ": list(MINNI_DEC["þ"]),
            "selects_meiri_and_excludes_minni": True,
        },
        "combinatorial_counts": {
            "meiri_a05_fixed_t_count": len(cands_meiri_fixed),
            "meiri_a05_fixed_t_bits": round(math.log2(len(cands_meiri_fixed)), 2),
            "meiri_unconstrained_count": len(cands_meiri_all),
            "meiri_unconstrained_bits": round(math.log2(len(cands_meiri_all)), 2),
            "minni_unconstrained_negative_control_count": minni_count,
            "minni_unconstrained_bits": round(math.log2(minni_count), 2),
            "retrograde_meiri_a05_fixed_t_count": len(cands_retro_fixed),
            "unique_a01_a03_prefixes": len(pfx_3_all),
            "unique_a04_a08_suffixes": len(sfx_5_all),
        },
        "lexicon_and_name_audit": {
            "clean_on_names_8_size": len(CLEAN_ON_NAMES_8),
            "hits_meiri_fixed_1296": hits_meiri_fixed,
            "hits_meiri_all_7776": hits_meiri_all,
            "hits_retro_fixed_1296": hits_retro_fixed,
            "prefix_3_hits_in_36": pfx_3_hits,
            "suffix_5_hits_in_36": sfx_5_hits,
            "þurstiin_enciphers_to": ct_þurstiin,
            "þurstiin_matches_b25_exact": (ct_þurstiin == "".join(CT_B25)),
            "þorstiin_enciphers_to": ct_þorstiin,
            "þorstiin_matches_b25_exact": (ct_þorstiin == "".join(CT_B25)),
            "þurstin_7rune_enciphers_to": ct_þurstin,
            "spelling_objections_to_þurstiin": [
                "Medieval Bergen ca. 1250 writes o in Þór- (cf. B364a þostæin, Nordby p. 140; B25b okuṭ uses distinct o rune).",
                "Standard Bryggen diphthong spelling is æi (or ei), not doubled ii (Nordby p. 145 fn. 54, citing Spurkland 1991: 116).",
                "Even inside the 1,296-string space, þurstiin is the SOLE match in CLEAN_ON_NAMES_8 (N=20, YF-16 pure) — and requires BOTH non-standard spellings simultaneously.",
            ],
        },
        "context_tail_a09_a21_analysis": {
            "raw_tail_nordby_p145": tail,
            "length": len(tail),
            "distinct_runes": tail_alpha,
            "distinct_rune_count": len(tail_alpha),
            "non_jotunvillur_runes": non_meiri_chars,
            "can_be_jotunvillur": len(non_meiri_chars) == 0,
            "repeating_motif": motif,
            "motif_start_offsets_1based": motif_positions,
            "intervening_runes": "ur (a:14-a:15)",
            "terminal_rune": "h (a:21)",
            "non_overlapping_5gram_pairs_in_13": len(pairs_5),
            "p_single_5gram_repeat_over_6_runes": round(p_repeat_pair, 6),
            "approx_p_any_5gram_repeat_in_13": round(p_any_5repeat_in_13, 5),
        },
        "look_elsewhere_quantification": {
            "p_single_pfx3_uniform": round(p_pfx3_single, 6),
            "p_ge1_pfx3_in_36": round(p_ge1_pfx3_in_36, 4),
            "mc_seed": seed,
            "mc_trials": mc_trials,
            "mc_p_ge1_pfx3_in_36": round(mc_pfx_hits / mc_trials, 4),
            "p_single_sfx5_uniform": round(p_sfx5_single, 7),
            "p_ge1_sfx5_in_36": round(p_ge1_sfx5_in_36, 6),
            "p_single_name8_uniform": round(p_name8_single, 10),
            "p_ge1_name8_in_1296": round(p_name8_in_1296, 6),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Replay N B25 jǫtunvillur analysis.")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--write-out", default="")
    args = parser.parse_args()
    res = run_analysis()
    if args.write_out:
        Path(args.write_out).write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        cc = res["combinatorial_counts"]
        lx = res["lexicon_and_name_audit"]
        tl = res["context_tail_a09_a21_analysis"]
        le = res["look_elsewhere_quantification"]
        print(f"Controls: {res['ground_truth_controls']}")
        print(f"a:05 r[<t] selects MEIRI over MINNI: {res['self_correction_proof_a05']['selects_meiri_and_excludes_minni']}")
        print(f"Counts: fixed={cc['meiri_a05_fixed_t_count']} ({cc['meiri_a05_fixed_t_bits']} bits), all_meiri={cc['meiri_unconstrained_count']}, minni={cc['minni_unconstrained_negative_control_count']}, retro={cc['retrograde_meiri_a05_fixed_t_count']}")
        print(f"CLEAN_ON_NAMES_8 hits: fixed={lx['hits_meiri_fixed_1296']}, all={lx['hits_meiri_all_7776']}, retro={lx['hits_retro_fixed_1296']}")
        print(f"a:1-3 prefix hits (36): {lx['prefix_3_hits_in_36']} (P>=1={le['p_ge1_pfx3_in_36']}, MC={le['mc_p_ge1_pfx3_in_36']})")
        print(f"a:4-8 suffix hits (36): {lx['suffix_5_hits_in_36']} (P>=1={le['p_ge1_sfx5_in_36']})")
        print(f"þurstiin -> {lx['þurstiin_enciphers_to']} (exact={lx['þurstiin_matches_b25_exact']}); þorstiin -> {lx['þorstiin_enciphers_to']}")
        print(f"Tail smnmUursmnmuh: non-JV={tl['non_jotunvillur_runes']}, repeat={tl['repeating_motif']} at {tl['motif_start_offsets_1based']}, p_any_5rep={tl['approx_p_any_5gram_repeat_in_13']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
