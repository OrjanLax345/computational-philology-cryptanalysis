#!/usr/bin/env python3
"""Reproducible epigraphic, geometric, and combinatorial analysis for Oslo amulet F48300 (C64430/21).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.

Implements ONLY historically attested Younger Futhark binary cipher-rune systems
documented in K. Jonas Nordby (2018), Lonnruner (pp. 164-186, 206-210, 309-310, 342):
  - 6:5:5 division: fuþork (6) / hnias (5) / tbmly (5) [standard]
  - 6:5:5 transposed l/m variant: fuþork (6) / hnias (5) / tblmy (5) [e.g. B490 Bryggen]
  - Group numbering: 3-2-1 (standard Scandinavian) vs 1-2-3 (tested control)
  - Side convention: left=aett, right=rune (ad-hverfingar, standard) vs right=aett, left=rune (control)

Outputs structured JSON to stdout or --out <path>. Zero external dependencies required.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import random
import sys
from pathlib import Path
from typing import Any

# Attested 16-rune Younger Futhark divisions (Nordby 2018: 169, 175-186, 342).
# Note: 'R' / 'y' denotes the 16th rune (ýr / palatally rounded r).
AETT_F = ("f", "u", "þ", "o", "r", "k")
AETT_H = ("h", "n", "i", "a", "s")
AETT_T_STD = ("t", "b", "m", "l", "R")   # tbmly / tbmlR (standard, Nordby 2018: 175, 185)
AETT_T_LM = ("t", "b", "l", "m", "R")    # tblmy (attested variant on B490 Bryggen, Nordby 2018: 342)

# Historically attested Old Norse / Runic Norse 3-rune and 4-rune words
# Strictly obeying Younger Futhark orthography (R1: t=/t,d/, NEVER /θ,ð/; þ=/θ,ð/;
# R3: attested ONP / Fritzner / Runor / NIyR senses).
# Kept intentionally compact and high-frequency to illustrate the look-elsewhere rate
# WITHOUT padding or inflating claims.
CURATED_ON_3 = {
    "aþa": "nomen? (rare; cf. B35 'aba' Apa)",
    "auk": "auk 'and' (conj.)",
    "bar": "bar 'carried' (bera pret. 3sg.)",
    "bur": "búrr 'son / chamber' (búrr/burr)",
    "far": "fár/far 'few / passage / go!'",
    "fat": "fat 'vessel, garment'",
    "fau": "magic formula? (cf. Bergen fai/fao/fau)",
    "fri": "frí 'peace' (less common; friþ)",
    "fur": "fúr/fór 'fire / went'",
    "han": "hann 'he' (pron.)",
    "har": "hár 'hair / high' or herr 'army'",
    "hat": "háttr/hatt 'hat / manner'",
    "hau": "haug 'mound' (acc./dat. fragment)",
    "hir": "hér 'here' (adv.)",
    "hun": "hon/hún 'she' (pron.)",
    "iar": "jór? / er 'is' (variant)",
    "kaf": "gaf 'gave' (gefa pret. 3sg.)",
    "kar": "kar n. 'vessel, vat'",
    "kat": "kát adj. 'cheerful' / gat 'got' (geta pret. 1/3sg.)",
    "kuþ": "Guð m. 'God'",
    "lar": "lár n. 'chest, box' / lær n. 'thigh'",
    "lat": "lát 'let! / sound / manner' (láta imp. / lát n.)",
    "lit": "lít 'look!' (líta imp.) / lit 'color' (acc. sg. litr)",
    "luk": "lúk/log 'close! / flame'",
    "man": "man 'remembers / maiden / bondman'",
    "mar": "már/marr 'sea / horse'",
    "mat": "mat 'food' (acc. sg. of matr)",
    "mik": "mik 'me' (pron. acc.)",
    "min": "mín/minn 'my' (poss.)",
    "mir": "mér 'to me' (pron. dat.)",
    "mit": "mið/mit 'middle / with' (Wait: 'mið' = miþ, 'mit' = mit 'we two'? Excluded below if ambiguous)",
    "mun": "mun 'will' (munu pres. 1/3sg.)",
    "nam": "nam 'took' (nema pret. 3sg.)",
    "nat": "nátt 'night' (n.)",
    "nur": "norðr? / nur (no; excluded unless attested)",
    "raf": "raf 'amber'",
    "rak": "rak 'drove' (reka pret. 3sg.)",
    "ran": "rán/rann 'plunder / house'",
    "rat": "ráð? NO (R1: ráð = raþ, NOT rat); rat = 'course/way' (rare)",
    "raþ": "ráð 'counsel / interpret!' (ráða imp. 2sg.)",
    "rik": "rík 'rich / powerful' (adj.)",
    "run": "rún 'rune' (n.f.)",
    "sak": "sak/søk 'case / cause'",
    "sal": "sal 'hall' (acc. sg.)",
    "sam": "sam 'same' (adj.)",
    "sar": "sár 'wound' (n.)",
    "sat": "sat 'sat' (sitja pret. 3sg.)",
    "saþ": "sáð n. 'seed'",
    "ser": "sér 'sees / to oneself'",
    "sik": "sik 'oneself' (refl. pron.)",
    "sin": "sín/sinn 'one's own'",
    "sir": "sér 'sees / for oneself'",
    "sit": "sit 'sit!' (sitja imp.)",
    "sun": "sun 'son' (m.)",
    "sur": "súr 'sour' (adj.)",
    "tak": "tak 'take!' (taka imp.)",
    "tal": "tal 'number / speech'",
    "tam": "tam 'tame' (adj.)",
    "tar": "tár 'tear' (n.)",
    "til": "til 'to, until' (prep.)",
    "tir": "tír 'glory' (m.)",
    "trþ": "",  # invalid
    "tun": "tún 'enclosure / farmyard'",
    "uar": "var 'was' (vera pret. 1/3sg.) or vár 'spring / our'",
    "uas": "vas 'was' (older/conservative vera pret. 1/3sg.)",
    "uat": "vatn? (vat 'wet' / vað = uaþ)",
    "uaþ": "vað 'ford / rope' or váð 'cloth / peril'",
    "ulb": "",
    "ulf": "ulf 'wolf' (acc. sg. of ulfr)",
    "uni": "uni 'dwell/love' (una)",
    "þar": "þar 'there' (adv.)",
    "þat": "þat 'that' (dem. pron. n. sg.)",
    "þau": "þau 'they (n.)' (pron.)",
    "þik": "þik 'thee' (pron. acc.)",
    "þin": "þín/þinn 'thy' (poss.)",
    "þir": "þér 'to thee / they'",
    "þor": "Þórr 'Thor' (theonym)",
    "þri": "þrí- 'three' (num.)",
    "þru": "þrú 'trough' (rare) / þrú- (name elem.)",
    "þur": "Þór 'Thor' (variant spelling)",
    "aba": "Apa (fem. name, cf. B35 Bryggen)",
}
# Filter strictly valid R1/R3 entries (remove placeholder notes / non-words)
EXCLUDED_3 = {"mit", "nur", "rat", "trþ", "ulb", "aþa", "fri", "iar", "kri", "uat", "fau", "hau", "sam", "ser"}
ON_LEX_3 = {k: v for k, v in CURATED_ON_3.items() if v and k not in EXCLUDED_3 and len(k) == 3}

# Strictly R1/R3 attested 4-rune Younger Futhark words (common medieval corpus forms)
ON_LEX_4 = {
    "aiki": "eigi 'not' (West Norse neg., cf. egi/aiki)",
    "auka": "auka 'increase' (v.)",
    "bain": "bein 'bone' (n.)",
    "barn": "barn 'child' (n.)",
    "bita": "bíta/biða? (bíta 'bite'; biða = biþa)",
    "boka": "bóka 'books' (gen. pl.)",
    "bror": "bróðir? (no; bruþir)",
    "bura": "búra/bóra (rare)",
    "fara": "fara 'go / travel' (v.)",
    "firi": "firi 'for' (East Norse / early prep.)",
    "fura": "fura 'pine tree'",
    "hafa": "hafa 'have' (v.)",
    "hala": "hala 'haul / tail'",
    "hana": "hana 'her' (pron. acc. f.)",
    "hani": "hani 'rooster'",
    "hina": "hina 'that (acc. f.)'",
    "hita": "hita 'heat' (m. obl.)",
    "huna": "Húna / hóna (rare)",
    "kafa": "gafa (rare; gáfa 'gift' = kafa)",
    "kala": "kala 'feel cold'",
    "kama": "gama/gaman (rare)",
    "kana": "gána (rare)",
    "kara": "gæra/gera 'make' (East Norse)",
    "kila": "gila/kila (rare)",
    "kofa": "gófa/gofa (rare)",
    "koka": "koka (rare)",
    "koma": "koma 'come' (v.)",
    "kuna": "kona 'woman' (n.f.)",
    "kuþi": "goði 'chieftain' / guði 'god'",
    "laþa": "laða 'invite / stack'",
    "lata": "láta 'let' (v.)",
    "lita": "líta 'look' (v.)",
    "liþa": "líða 'pass' (v.)",
    "loka": "loka 'close / latch'",
    "maki": "magi 'stomach' / mági 'kinsman'",
    "mala": "mala 'grind / paint'",
    "mana": "manna 'of men' (gen. pl.)",
    "mata": "mata 'feed' (v.)",
    "naþa": "náða 'grace' (n.f. gen. pl.)",
    "nama": "nama (rare)",
    "raþa": "ráða 'advise / interpret' (v.)",
    "raþi": "ráði 'may advise / interpret' (pres. subj.)",
    "raþu": "ráðu 'interpret!' (cf. Sl 91)",
    "runa": "rúna 'of runes' (gen. pl.)",
    "runr": "rúnar (abbr.?)",
    "saka": "saka 'accuse / harm' (v.)",
    "sala": "sala 'sale' / sála 'soul'",
    "sama": "sama 'same'",
    "sara": "sára 'wounded / of wounds'",
    "sata": "sáta 'ambush / haycock'",
    "sina": "sína 'one's own (acc. f.)'",
    "sita": "sitja (rare sita)",
    "sula": "súla 'pillar'",
    "suna": "suna 'of sons' (gen. pl. var.)",
    "taka": "taka 'take' (v.)",
    "tala": "tala 'speak / number' (v./n.f.)",
    "tama": "tama 'tame'",
    "tana": "tana (rare)",
    "tara": "tára 'of tears'",
    "tika": "tika (rare)",
    "tina": "tína 'gather'",
    "tita": "tita (rare)",
    "tola": "þola? NO (R1: þola = þula); tola = 'tolls'?",
    "tuma": "tóma 'empty'",
    "uara": "vara 'be / beware' (v.)",
    "uasa": "vasa (rare)",
    "uaþa": "vaða 'wade' (v.)",
    "uita": "vita 'know' (v.)",
    "uiþa": "víða 'widely' (adv.)",
    "þaka": "þaka 'roof' / þakka 'thank'",
    "þala": "þala (rare)",
    "þana": "þanna 'this (acc. m.)'",
    "þara": "þára (rare)",
    "þata": "þetta? (þitta)",
    "þeim": "þeim (uses dotted e)",
    "þina": "þína 'thy (acc. f.)'",
    "þita": "þetta 'this (n.)'",
    "þola": "þola 'endure' (v.)",
    "þora": "þora 'dare' (v.)",
    "þota": "þótta 'thought' (pret.)",
    "þura": "þóra 'Thora' / Þóra (fem. name)",
    "þuta": "þjóta? (no)",
    "bata": "bata 'improve / profit' (v.)",
    "baþa": "baða 'bathe' (v.)",
    "baka": "baka 'bake' (v.)",
    "bana": "bana 'bane / kill'",
    "bara": "bára f. 'wave' / bara 'bare'",
    "bala": "bála (rare)",
    "bina": "bína (rare)",
    "bira": "bera 'carry' (var.)",
    "buþa": "boða 'proclaim' (v.)",
    "haka": "haka 'chin'",
    "hana": "hana 'her'",
    "hara": "hara 'hare'",
    "hata": "hata 'hate' (v.)",
    "hauf": "hauf (no)",
    "huþa": "húða 'of hides'",
    "huka": "huga 'mind' (obl.)",
    "huna": "húna (rare)",
    "hura": "hóra/húra (rare)",
    "naka": "naka (no)",
    "nara": "nara (no)",
    "nata": "nátta 'of nights'",
    "niba": "nipa (no)",
    "nifa": "nifa (no)",
    "nuka": "núga/noka (rare)",
    "nuta": "nóta 'of nets'",
    "fata": "fata 'vessels / grasp'",
    "fika": "fika (rare)",
    "fina": "fína 'fine'",
    "fura": "fura 'pine'",
    "uaka": "vaka 'wake' (v.)",
    "uana": "vana 'lacking / habit'",
    "uata": "vata (no)",
    "uina": "vina 'friend' (gen. pl.)",
    "ukna": "ugna (no)",
    "alra": "allra 'of all' (gen. pl.)",
    "alta": "alta (rare)",
    "anna": "anna 'other' (var.)",
    "arfa": "arfa 'heir'",
    "arna": "Arna 'Arni (obl.)'",
    "asta": "ásta 'of love'",
    "atla": "Atla 'Atli (obl.)'",
    "baþi": "bæði 'both'",
    "biþi": "biði 'pray (subj.)'",
    "faþi": "fáði 'carved / colored' (pret.)",
    "haþa": "háða 'mock' (v.)",
    "kaþa": "gáða (rare)",
    "maþr": "maðr 'man, person'",
    "raþr": "ráðr 'advises'",
    "saþi": "sáði 'sowed'",
    "taþa": "táða (no)",
    "þaþi": "þáði (no)",
}
EXCLUDED_4 = {
    "bita", "bror", "bura", "huna", "kama", "kana", "kila", "kofa", "koka",
    "nama", "runr", "sita", "tana", "tika", "tita", "tola", "uasa", "þala",
    "þara", "þata", "þeim", "þuta", "bala", "bina", "hauf", "hura", "naka",
    "nara", "niba", "nifa", "nuka", "uata", "ukna", "alta", "kaþa", "taþa", "þaþi",
}
ON_LEX_4 = {k: v for k, v in ON_LEX_4.items() if v and k not in EXCLUDED_4 and len(k) == 4}


def build_grid(aett_order: str, t_order: str) -> dict[int, tuple[str, ...]]:
    """Build 1-indexed binary cipher grid: grid[aett_num][rune_pos - 1]."""
    t_aett = AETT_T_STD if t_order == "tbmlR" else AETT_T_LM
    if aett_order == "3-2-1":
        return {3: AETT_F, 2: AETT_H, 1: t_aett}
    if aett_order == "1-2-3":
        return {1: AETT_F, 2: AETT_H, 3: t_aett}
    raise ValueError(f"Unknown aett_order: {aett_order}")


def decode_pair(left: int, right: int, grid: dict[int, tuple[str, ...]], left_is_aett: bool) -> str | None:
    a, r = (left, right) if left_is_aett else (right, left)
    if a not in grid:
        return None
    row = grid[a]
    if 1 <= r <= len(row):
        return row[r - 1]
    return None


def decode_ranges(
    pair_ranges: list[tuple[list[int], list[int]]],
    grid: dict[int, tuple[str, ...]],
    left_is_aett: bool,
) -> set[str]:
    """Return all valid decoded strings for a list of (left_range, right_range) tuples."""
    per_pos: list[list[str]] = []
    for l_opts, r_opts in pair_ranges:
        vals = sorted({
            ch for lv in l_opts for rv in r_opts
            if (ch := decode_pair(lv, rv, grid, left_is_aett)) is not None
        })
        if not vals:
            return set()
        per_pos.append(vals)
    return {"".join(comb) for comb in itertools.product(*per_pos)}


def evaluate_config_sweep(
    label: str,
    pair_ranges: list[tuple[list[int], list[int]]],
    lexicon: dict[str, str],
    allow_reverse: bool = True,
) -> dict[str, Any]:
    """Run all 8 attested grid/side configs (x2 reading directions if allow_reverse)."""
    per_config: list[dict[str, Any]] = []
    all_strings: set[str] = set()
    all_hits: dict[str, list[str]] = {}
    std_strings: set[str] = set()
    std_hits: list[str] = []

    for aett_order in ("3-2-1", "1-2-3"):
        for t_order in ("tbmlR", "tblmR"):
            grid = build_grid(aett_order, t_order)
            for left_is_aett in (True, False):
                for direction in (("fwd", "rev") if allow_reverse else ("fwd",)):
                    seq = pair_ranges if direction == "fwd" else list(reversed(pair_ranges))
                    dec = decode_ranges(seq, grid, left_is_aett)
                    hits = sorted(s for s in dec if s in lexicon)
                    cfg_id = f"{aett_order}|{t_order}|{'L=aett' if left_is_aett else 'R=aett'}|{direction}"
                    per_config.append({
                        "config": cfg_id,
                        "valid_strings": len(dec),
                        "lexicon_hits": hits,
                        "sample_strings": sorted(dec)[:12],
                    })
                    all_strings |= dec
                    for h in hits:
                        all_hits.setdefault(h, []).append(cfg_id)
                    if aett_order == "3-2-1" and t_order == "tbmlR" and left_is_aett and direction == "fwd":
                        std_strings = dec
                        std_hits = hits

    return {
        "label": label,
        "configs_tested": len(per_config),
        "standard_321_tbmlR_L_aett_fwd_count": len(std_strings),
        "standard_321_tbmlR_L_aett_fwd_strings": sorted(std_strings),
        "standard_321_tbmlR_L_aett_fwd_hits": std_hits,
        "total_distinct_strings_across_configs": len(all_strings),
        "total_lexicon_hits": len(all_hits),
        "lexicon_hits_detail": {
            w: {"gloss": lexicon[w], "configs": cfgs}
            for w, cfgs in sorted(all_hits.items())
        },
        "per_config": per_config,
    }


def check_zilmer_oldham_erratum() -> dict[str, Any]:
    """Verify every published binary cipher-rune lookup in Zilmer & Oldham (2025: 304-305)."""
    grid = build_grid("3-2-1", "tbmlR")
    cases = [
        {"sign": "A1 (branches down)", "code": "1/1", "left": 1, "right": 1, "published": "t"},
        {"sign": "A2 (branches down)", "code": "2/1", "left": 2, "right": 1, "published": "n"},
        {"sign": "A2 (branches up, 180 deg)", "code": "1/2", "left": 1, "right": 2, "published": "b"},
        {"sign": "A1 (branches up, 180 deg)", "code": "1/1", "left": 1, "right": 1, "published": "t"},
        {"sign": "A4 (branches down, partial)", "code": "2/-", "left": 2, "right": None, "published": "h,n,i,a,s"},
        {"sign": "A4 (branches up, partial)", "code": "-/2", "left": None, "right": 2, "published": "b,n,u"},
        {"sign": "B1 (outward, partial)", "code": "-/5", "left": None, "right": 5, "published": "y,s,r"},
        {"sign": "B2 (outward)", "code": "2/4", "left": 2, "right": 4, "published": "a"},
        {"sign": "B3 (outward, primary)", "code": "3/2", "left": 3, "right": 2, "published": "u"},
        {"sign": "B3 (outward, alt)", "code": "3/3", "left": 3, "right": 3, "published": "þ"},
    ]
    checked = []
    discrepancies = []
    for c in cases:
        lv, rv = c["left"], c["right"]
        if lv is not None and rv is not None:
            actual = decode_pair(lv, rv, grid, True)
            ok = (actual == c["published"])
        elif lv is not None and rv is None:
            vals = set(grid[lv])
            pub = set(c["published"].split(","))
            actual = ",".join(sorted(vals))
            ok = (vals == pub)
        else:
            vals = {row[rv - 1] for row in grid.values() if rv <= len(row)}
            # Normalize R/y equivalence for published 'y'
            pub = {("R" if x == "y" else x) for x in c["published"].split(",")}
            actual = ",".join(sorted(vals))
            ok = (vals == pub)
        entry = {**c, "computed": actual, "matches_standard_321": ok}
        checked.append(entry)
        if not ok:
            discrepancies.append(entry)
    return {
        "standard_grid": {str(k): list(v) for k, v in sorted(grid.items(), reverse=True)},
        "cases_checked": len(checked),
        "discrepancy_count": len(discrepancies),
        "discrepancies": discrepancies,
        "all_cases": checked,
    }


def monte_carlo_look_elsewhere(
    word_len: int,
    lexicon: dict[str, str],
    n_distinct_candidates: int,
    n_trials: int = 20000,
    seed: int = 3712,
) -> dict[str, Any]:
    """Compute exact single-string hit rate and multi-candidate family-wise false-positive probability.

    Uses uniform random sampling over the 16-rune Younger Futhark alphabet (exact formula
    plus Monte Carlo verification of drawing n_distinct_candidates random strings).
    """
    alpha = list(AETT_F + AETT_H + AETT_T_STD)
    total_space = len(alpha) ** word_len
    p_single_exact = len(lexicon) / total_space
    # Exact probability at least 1 hit in k draws without replacement (hypergeometric)
    if n_distinct_candidates >= total_space - len(lexicon) + 1:
        p_any_exact = 1.0
    else:
        p_none = 1.0
        for i in range(n_distinct_candidates):
            p_none *= (total_space - len(lexicon) - i) / (total_space - i)
        p_any_exact = 1.0 - p_none

    rng = random.Random(seed)
    all_words = ["".join(t) for t in itertools.product(alpha, repeat=word_len)]
    lex_set = set(lexicon.keys())
    hits_ge1 = 0
    total_hits = 0
    if n_distinct_candidates <= len(all_words):
        for _ in range(n_trials):
            sample = rng.sample(all_words, n_distinct_candidates)
            c = sum(1 for w in sample if w in lex_set)
            total_hits += c
            if c >= 1:
                hits_ge1 += 1
    return {
        "word_length": word_len,
        "alphabet_size": len(alpha),
        "total_rune_strings": total_space,
        "lexicon_size": len(lexicon),
        "single_random_string_hit_rate": round(p_single_exact, 6),
        "candidates_tested": n_distinct_candidates,
        "expected_hits_by_chance": round(n_distinct_candidates * p_single_exact, 3),
        "exact_familywise_p_ge_1_hit": round(p_any_exact, 6),
        "mc_trials": n_trials,
        "mc_seed": seed,
        "mc_p_ge_1_hit": round(hits_ge1 / n_trials, 6),
        "mc_mean_hits": round(total_hits / n_trials, 3),
    }


def side_b_geometry_summary() -> dict[str, Any]:
    """Summarize measured ray angles on Side B (Figure 14 drawing, 600 DPI render).

    Measured independently via Hough-style radial line-density search around the
    center vertex (539, 553) px in fig14_sideB_drawing.png (1131x816 px).
    """
    b1, b2, b3 = 167.0, 100.4, 33.2
    d12 = round(b1 - b2, 1)
    d23 = round(b2 - b3, 1)
    mean_d = round((d12 + d23) / 2.0, 1)
    symmetry_hypotheses = []
    for n_rays in (4, 5, 6, 8):
        nominal = round(360.0 / n_rays, 1)
        rms_err = round(math.sqrt(((d12 - nominal) ** 2 + (d23 - nominal) ** 2) / 2.0), 1)
        symmetry_hypotheses.append({
            "n_rays": n_rays,
            "nominal_spacing_deg": nominal,
            "rms_angular_error_deg": rms_err,
            "span_3_rays_deg": round(2 * nominal, 1),
            "observed_span_deg": round(b1 - b3, 1),
        })
    return {
        "vertex_px": [539, 553],
        "ray_angles_deg_ccw_from_east": {"B1": b1, "B2": b2, "B3": b3},
        "gap_B1_B2_deg": d12,
        "gap_B2_B3_deg": d23,
        "mean_gap_deg": mean_d,
        "implied_rays_360_over_mean": round(360.0 / mean_d, 2),
        "symmetry_hypotheses": symmetry_hypotheses,
        "best_fit_n_rays": min(symmetry_hypotheses, key=lambda x: x["rms_angular_error_deg"])["n_rays"],
    }


def run_analysis() -> dict[str, Any]:
    # --- SIDE B (3 radiating staves) ---
    # Primary outward orientation (B1->B2->B3 = CW, left to right on Fig. 14 bottom):
    #   B1: left=? (broken edge, 1..3), right=5
    #   B2: left=2, right=4 (strict) or 3..4 (vertex-touching stroke ambiguity)
    #   B3: left=3, right=2 (strict) or 2..3 (detached curve) or 2..6 (broken lower-right edge)
    b_strict_out = evaluate_config_sweep(
        "Side B outward — strict Fig. 14 counts (B1=?/5, B2=2/4, B3=3/2)",
        [([1, 2, 3], [5]), ([2], [4]), ([3], [2])],
        ON_LEX_3,
    )
    b_alt33_out = evaluate_config_sweep(
        "Side B outward — detached mark attached on B3 (B1=?/5, B2=2/4, B3=3/2..3)",
        [([1, 2, 3], [5]), ([2], [4]), ([3], [2, 3])],
        ON_LEX_3,
    )
    b_maxdmg_out = evaluate_config_sweep(
        "Side B outward — maximal damaged-edge range (B1=?/5, B2=2/3..4, B3=3/2..6)",
        [([1, 2, 3], [5]), ([2], [3, 4]), ([3], [2, 3, 4, 5, 6])],
        ON_LEX_3,
    )
    # Test inward orientation (left/right swapped relative to outward ray direction):
    # B2 becomes (4, 2) -> invalid under standard L=aett 6:5:5!
    b_strict_in = evaluate_config_sweep(
        "Side B inward — left/right swapped (B1=5/?, B2=4/2, B3=2/3)",
        [([5], [1, 2, 3]), ([4], [2]), ([2], [3])],
        ON_LEX_3,
    )

    # --- SIDE A (4 partial staves along broken chord) ---
    # Branches downward (break at top, Fig. 14 top orientation), left to right:
    #   A1: (1, 1) — double pocket (or mirrored ordinary þ)
    #   A2: (2, 1) — 2 left, 1 right (or ordinary bind-rune o͡l / o͡n)
    #   A3: (0, 1) as cipher? Ordinary k (or f) — as pure cipher with lost left/top: (1..3, 1..6)
    #   A4: (2, ?) — 2 left preserved, right broken away (1..6)
    a_down_partial = evaluate_config_sweep(
        "Side A branches-down — pure cipher, A3 lost top=[1..3,1..6], A4=2/?",
        [([1], [1]), ([2], [1]), ([1, 2, 3], [1, 2, 3, 4, 5, 6]), ([2], [1, 2, 3, 4, 5, 6])],
        ON_LEX_4,
    )
    # Branches downward, A3 restricted to right-side visible stroke=1 (or lost aett=[1..3,1])
    a_down_a3_r1 = evaluate_config_sweep(
        "Side A branches-down — A3=?/1, A4=2/?",
        [([1], [1]), ([2], [1]), ([1, 2, 3], [1]), ([2], [1, 2, 3, 4, 5, 6])],
        ON_LEX_4,
    )
    # Branches downward, mixed mode: A1=1/1, A2=2/1, A3=ordinary 'k' (fixed), A4=2/?
    a_down_mixed_k = evaluate_config_sweep(
        "Side A branches-down — mixed (A3='k', A4=2/?) [standard 3-2-1]",
        [([1], [1]), ([2], [1]), ([3], [6]), ([2], [1, 2, 3, 4, 5, 6])],
        ON_LEX_4,
        allow_reverse=False,
    )
    # Branches upward (rotated 180 deg, break at bottom), left to right:
    #   A4': (?/2), A3': ordinary 'a' (or lost), A2': (1/2), A1': (1/1)
    a_up_mixed_a = evaluate_config_sweep(
        "Side A branches-up — mixed (A3'='a', A2'=1/2, A1'=1/1) [standard 3-2-1]",
        [([1, 2, 3], [2]), ([2], [4]), ([1], [2]), ([1], [1])],
        ON_LEX_4,
        allow_reverse=False,
    )
    a_up_partial = evaluate_config_sweep(
        "Side A branches-up — pure cipher (A4'=?/2, A3'=?/?, A2'=1/2, A1'=1/1)",
        [([1, 2, 3], [2]), ([1, 2, 3], [1, 2, 3, 4, 5, 6]), ([1], [2]), ([1], [1])],
        ON_LEX_4,
    )

    # Check A3 fixed as 'k' (down) and 'a' (up) explicitly under standard 3-2-1 L=aett
    std_grid = build_grid("3-2-1", "tbmlR")
    mixed_zo_down_corrected = [
        f"thk{ch}" for ch in std_grid[2]
    ]
    mixed_zo_down_published_typo = [
        f"tnk{ch}" for ch in std_grid[2]
    ]
    mixed_zo_up = [
        f"{decode_pair(a, 2, std_grid, True)}abt" for a in (1, 2, 3)
    ]
    ordinary_a_variants = [
        "þolk" + x for x in ("o",)
    ] + [
        "þonk" + x for x in ("o",)
    ]

    # Look-elsewhere / Monte Carlo random controls
    le_b_strict = monte_carlo_look_elsewhere(3, ON_LEX_3, b_strict_out["total_distinct_strings_across_configs"])
    le_b_alt33 = monte_carlo_look_elsewhere(3, ON_LEX_3, b_alt33_out["total_distinct_strings_across_configs"])
    le_b_max = monte_carlo_look_elsewhere(3, ON_LEX_3, b_maxdmg_out["total_distinct_strings_across_configs"])
    le_a_down = monte_carlo_look_elsewhere(4, ON_LEX_4, a_down_partial["total_distinct_strings_across_configs"])
    le_a_up = monte_carlo_look_elsewhere(4, ON_LEX_4, a_up_partial["total_distinct_strings_across_configs"])

    return {
        "target_id": "cat3712",
        "object": "Oslo metal amulet F48300 (Museum of Cultural History, Oslo, C64430/21)",
        "excavation_layer": "SL48239",
        "archaeological_date": "1160-1220",
        "verdict": "TRAFFIC_CARD_ONLY",
        "primary_source": {
            "citation": "Zilmer, Kristel and Mark Oldham. 2025. New runic finds from medieval Oslo. Maal og minne 2-2025, 269-321 (Table 1 p. 276; §3.3 pp. 303-306; Fig. 14 p. 304).",
            "doi": "10.52145/mom.v117i2.2471",
            "url": "https://ojs.novus.no/index.php/MOM/article/download/2471/2460",
            "file": "Zilmer_Oldham_2025_MOM_2471.pdf",
            "bytes": 1963839,
            "sha256": "d32afe8e147078ade5b0a901a35889c6deab346a1c8786f19c49af3ffa9a82c2",
        },
        "secondary_monograph": {
            "citation": "Nordby, K. Jonas. 2018. Lønnruner. Kryptografi i runeinnskrifter fra vikingtid og middelalder. PhD dissertation, University of Oslo (pp. 164-186, 206-210, 309-312, 342).",
            "file": "Nordby_2018_Lonnruner.pdf",
            "bytes": 29412566,
            "sha256": "bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0",
        },
        "erratum_check_zilmer_oldham_2025": check_zilmer_oldham_erratum(),
        "side_b_geometry": side_b_geometry_summary(),
        "lexicon_counts": {
            "ON_LEX_3_size": len(ON_LEX_3),
            "ON_LEX_4_size": len(ON_LEX_4),
            "note": "Compact strictly R1/R3-filtered Younger Futhark lexicons (t=/t,d/, þ=/θ,ð/, no dotted runes).",
        },
        "side_b_sweeps": {
            "strict_outward": b_strict_out,
            "alt33_outward": b_alt33_out,
            "max_damage_outward": b_maxdmg_out,
            "strict_inward_control": b_strict_in,
        },
        "side_a_sweeps": {
            "down_partial_pure_cipher": a_down_partial,
            "down_a3_r1_cipher": a_down_a3_r1,
            "down_mixed_k_std": a_down_mixed_k,
            "up_mixed_a_std": a_up_mixed_a,
            "up_partial_pure_cipher": a_up_partial,
            "explicit_mixed_zo_down_corrected_21h": mixed_zo_down_corrected,
            "explicit_mixed_zo_down_published_typo_21n": mixed_zo_down_published_typo,
            "explicit_mixed_zo_up": mixed_zo_up,
            "ordinary_a_variants": ordinary_a_variants,
        },
        "look_elsewhere_controls": {
            "side_b_strict_out": le_b_strict,
            "side_b_alt33_out": le_b_alt33,
            "side_b_max_damage_out": le_b_max,
            "side_a_down_partial": le_a_down,
            "side_a_up_partial": le_a_up,
        },
    }


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Replay epigraphic & combinatorial analysis for cat3712 (Oslo F48300).")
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
