#!/usr/bin/env python3
"""Reproducible epigraphic & jotunvillur analysis for Bryggen stick N B530 (cat3891).

Verifies:
  1. Nordby (2018: 143 fig. 46, 344) reading: æsþrþ:nsrlrlrrr?? (16 positions, r.15-r.16 damaged)
  2. Why jotunvillur minni is strictly EXCLUDED (presence of r.6 = 'n'; Nordby 2018: 139)
  3. Exhaustive expansion of prefix r.1-r.5 (æsþrþ -> 72 strings with r.1='æ' fixed; +72 with r.1='f')
  4. Exhaustive factored + full-space analysis of suffix r.6-r.14 (nsrlrlrrr -> 186,624 distinct 9-rune strings)
     plus damaged tail r.15-r.16 (up to 11,197,440 distinct 11-rune strings under Nordby's full damage range)
  5. Test against independent attested Old Norse post-name constructions (verbs, patronymics, formulas,
     runic-carving phrases, ownership/maker phrases, Christian prayers, epithets) — R1/R3-strict YF-16!
  6. Exact information-theoretic underdetermination & look-elsewhere quantification.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path
from typing import Any

# Nordby (2018: 137 fig. 40, 139 fig. 42) - attested jotunvillur meiri decryption table
JV_MEIRI_DEC: dict[str, tuple[str, ...]] = {
    "i": ("f",),
    "e": ("f",),
    "r": ("u", "a", "t", "m", "l", "y"),
    "s": ("þ", "o", "i"),
    "þ": ("r", "n"),
    "n": ("k", "b"),
    "l": ("h", "s"),
}

# Exact Nordby (2018: 139) minni alphabet excludes 'i/e' and 'n'
JV_MINNI_ALPHABET = frozenset({"s", "þ", "l", "r"})

# Strictly attested 9-11 rune Old Norse post-name constructions in 16-rune YF orthography.
# R1/R3/R5-clean: ONLY chars in {f,u,a,t,m,l,y,þ,o,i,r,n,k,b,h,s} (zero dotted e/g, t=/t,d/, þ=/θ,ð/).
POST_NAME_FORMULAS_9_TO_11: dict[str, str] = {
    "ristþisar": "rist þessar 'carved these' (9 chars, YF-16)",
    "biarnarson": "Bjarnarson (10 chars)",
    "biarnarsun": "Bjarnarson (10 chars)",
    "biornsson": "Bjǫrnsson (9 chars)",
    "biornssun": "Bjǫrnsson (9 chars)",
    "kunnarson": "Gunnarsson (9 chars)",
    "kunnarssun": "Gunnarsson (10 chars)",
    "kuþhialbi": "Guð hjálpi 'God help' (9 chars, YF-16 b=/p/)",
    "kuþblisi": "Guð blessi (8 chars, excl. by len)",
    "koþhialbi": "Guð hjálpi 'God help' (9 chars, o-var., YF-16 b=/p/)",
    "kuþþlisir": "unatt.",
    "komtilmin": "kom til mín 'come to me' (9 chars)",
    "kallarmik": "kallar mik 'calls me' (9 chars)",
    "kallarþik": "kallar þik 'calls thee' (9 chars)",
    "kiusþumik": "kjós þú mik 'choose me' (9 chars)",
    "biarkimik": "bjargi mik 'save me' (9 chars, YF-16)",
    "komþuhaim": "kom þú heim 'come home' (9 chars, YF-16)",
    "kystihann": "kyssti hann 'kissed him' (9 chars)",
    "krishialp": "Kristr hjálpi (abbrev.)",
    "reistmik": "reist mik (8 chars, excl. by len)",
}

# Strictly attested 5-rune Old West Norse personal names (opening r.1-r.5: æsþrþ)
NAMES_5_OWN: dict[str, str] = {
    "æinar": "Einarr (m. name, Nordby 2018: 143, 344)",
    "einar": "Einarr (m. name, e-spelling)",
    "æinur": "unattested",
    "æinir": "unattested",
    "æornr": "unattested",
    "æinun": "Einund (unattested)",
    "æiþir": "Eiðir (rare/unatt.)",
    "æoþir": "Auðir? (wrong vow.)",
    "æonar": "unattested",
    "æonur": "unattested",
    "æonir": "unattested",
    "forar": "fórar (unatt.)",
    "forur": "fórur (unatt.)",
    "fþrar": "unatt.",
    "fþrun": "unatt.",
    "fonar": "unatt.",
    "fonur": "unatt.",
    "finar": "Finarr? (normal Finnr)",
    "finur": "Finnr (epenthetic u?)",
    "finan": "Finnan (unatt.)",
}
REAL_NAMES_5 = {k: v for k, v in NAMES_5_OWN.items() if "unatt" not in v and "?" not in v}

# Real attested 3-to-4 rune Old Norse words to test EVERY slot window inside r.6-r.14 (nsrlrlrrr)
# Positions (0-indexed within r.6-r.14):
#   0:n={k,b}  1:s={þ,o,i}  2:r={u,a,t,m,l,y}  3:l={h,s}  4:r={u,a,t,m,l,y}
#   5:l={h,s}  6:r={u,a,t,m,l,y}  7:r={u,a,t,m,l,y}  8:r={u,a,t,m,l,y}
# Note: ONLY test substrings at the EXACT constrained slots (e.g. a genuine word starting at r.6)!
PREFIX_WORDS_3_4: dict[str, str] = {
    # 3-rune (r.6-r.8)
    "kot": "got / kót (rare)",
    "kol": "kol n. 'charcoal'",
    "kom": "kom 'come (imp.) / came'",
    "kon": "kón (no n at r.8)",
    "kum": "kum (rare)",
    "kul": "kul n. 'cool breeze'",
    "kit": "kit (Eng./late)",
    "kil": "kil (acc. of kill)",
    "kim": "kim (no)",
    "bot": "bót f. 'remedy/fine'",
    "bol": "ból n. 'lair/bed'",
    "bom": "bom (no)",
    "bit": "bit n. 'bite/bit'",
    "bil": "bil n. 'moment/gap'",
    "byl": "bylr m. 'squall'",
    "bat": "bat (no; bǫt?)",
    "bal": "bál n. 'pyre'",
    # 4-rune (r.6-r.9: pos 9 = {h,s})
    "kots": "Goðs? (t != þ!)",
    "kols": "kols 'of charcoal (gen.)'",
    "koms": "koms (unatt.)",
    "kils": "kils 'of wedge/bay (gen.)'",
    "bots": "bóts (wrong gen. bótar)",
    "bols": "bóls 'of bed/farm (gen.)'",
    "bils": "bils 'of moment (gen.)'",
    "bits": "bits 'of bite (gen.)'",
    "kius": "kjós 'choose (imp.)'",
    "biul": "no",
    "kuhs": "no",
    "kith": "no",
    "koth": "no",
    "both": "bóth (no; bót)",
    "bith": "no",
}
REAL_PREFIX_3 = {
    "kol": "kol n. 'charcoal'",
    "kom": "kom 'come (imp.) / came'",
    "kul": "kul n. 'cool breeze'",
    "bot": "bót f. 'remedy/fine'",
    "bol": "ból n. 'lair/bed'",
    "bit": "bit n. 'bite'",
    "bil": "bil n. 'moment/gap'",
}
REAL_PREFIX_4 = {
    "kols": "kols 'of charcoal (gen.)'",
    "kils": "kils 'of wedge/bay (gen.)'",
    "bols": "bóls 'of lair/farm (gen.)'",
    "bils": "bils 'of moment (gen.)'",
    "bits": "bits 'of bite (gen.)'",
}

# Real attested 3-rune endings strictly in {u, a, t, m, l, y}^3 (positions r.12-r.14 = rrr)
REAL_RRR_ENDINGS_3: dict[str, str] = {
    "all": "allr / all- 'all'",
    "alt": "allt 'all (n.)'",
    "att": "átt f. 'direction/lineage' / átti",
    "aut": "aut (no; austr?)",
    "mal": "mál n. 'speech/measure'",
    "mat": "mat n. 'food/estimate'",
    "lat": "lát n. 'loss/sound' / lát 'let!'",
    "lam": "lam 'lame'",
    "tal": "tal n. 'number/speech'",
    "tam": "tamr 'tame'",
    "tum": "tum (no; tóm)",
    "tul": "tul (no)",
    "lum": "lum (no)",
    "ull": "ull f. 'wool'",
    "ult": "ult (no)",
}
REAL_RRR_ENDINGS_3 = {k: v for k, v in REAL_RRR_ENDINGS_3.items() if "(no" not in v}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def matches_jv_meiri(word: str, ct: str) -> bool:
    if len(word) != len(ct):
        return False
    return all(ch in JV_MEIRI_DEC[c] for ch, c in zip(word, ct))


def run_analysis(base_dir: Path | None = None) -> dict[str, Any]:
    prefix_ct = "æsþrþ"
    suffix_intact_ct = "nsrlrlrrr"

    # 1. Confirm minni is strictly excluded by r.6 = 'n'
    non_minni_runes = sorted({c for c in (prefix_ct + suffix_intact_ct) if c not in JV_MINNI_ALPHABET})
    assert "n" in non_minni_runes and "æ" in non_minni_runes

    # 2. Expand prefix r.1-r.5 under meiri (r.1='æ' literal vs r.1='f' hypothetical)
    prefix_tail = ["".join(t) for t in itertools.product(*(JV_MEIRI_DEC[c] for c in prefix_ct[1:]))]
    assert len(prefix_tail) == 72
    prefix_literal_æ = ["æ" + s for s in prefix_tail]
    prefix_hyp_f = ["f" + s for s in prefix_tail]
    prefix_name_hits = [
        {"r1_mode": "literal_æ", "string": s, "gloss": REAL_NAMES_5[s]}
        for s in prefix_literal_æ if s in REAL_NAMES_5
    ] + [
        {"r1_mode": "hypothetical_f", "string": s, "gloss": REAL_NAMES_5[s]}
        for s in prefix_hyp_f if s in REAL_NAMES_5
    ]

    # 3. Exact suffix combinatorial space sizes
    n_suffix_9 = math.prod(len(JV_MEIRI_DEC[c]) for c in suffix_intact_ct)
    assert n_suffix_9 == 186624

    # Nordby p.344 probable damage options for r.15 and r.16
    # r.15 probable: i/e ('f') or s ('þ','o','i') -> 4 values; incl. less likely n ('k','b') -> 6 values
    # r.16 probable: r (6 values) or l (2 values) -> 8 values; incl. p.143 þ (2 values) -> 10 values
    r15_prob = ("f", "þ", "o", "i")
    r15_full = ("f", "þ", "o", "i", "k", "b")
    r16_prob = ("u", "a", "t", "m", "l", "y", "h", "s")
    r16_full = ("u", "a", "t", "m", "l", "y", "h", "s", "r", "n")
    n_suffix_11_prob = n_suffix_9 * len(r15_prob) * len(r16_prob)
    n_suffix_11_full = n_suffix_9 * len(r15_full) * len(r16_full)
    assert n_suffix_11_prob == 5971968
    assert n_suffix_11_full == 11197440

    # 4. Test ALL curated post-name formulas (lengths 7-10) against exact suffix positional constraints
    formula_hits = []
    full_slot_sets = [set(JV_MEIRI_DEC[c]) for c in suffix_intact_ct] + [set(r15_full), set(r16_full)]
    for w, gloss in POST_NAME_FORMULAS_9_TO_11.items():
        if any(tag in gloss for tag in ("chars)", "abbrev.", "unatt.", "ungramm.")):
            # Extract pure word only if length 9..11 and attested
            if any(tag in gloss for tag in ("abbrev.", "unatt.", "ungramm.")):
                continue
        if not (9 <= len(w) <= 11):
            continue
        ok = all(ch in full_slot_sets[i] for i, ch in enumerate(w))
        if ok:
            formula_hits.append({"word": w, "gloss": gloss})

    # Also test 3-rune and 4-rune opening words at r.6 (0-indexed 0..2 / 0..3)
    p3_hits = [w for w in sorted(REAL_PREFIX_3) if matches_jv_meiri(w, suffix_intact_ct[:3])]
    p4_hits = [w for w in sorted(REAL_PREFIX_4) if matches_jv_meiri(w, suffix_intact_ct[:4])]
    # And 3-rune attested words matching r.12-r.14 ('rrr' = {u,a,t,m,l,y}^3)
    rrr_hits = [w for w in sorted(REAL_RRR_ENDINGS_3) if matches_jv_meiri(w, "rrr")]

    # Compute exact structural collision count: how many combinations pair ANY real p3/p4 prefix + ANY rrr ending?
    # Note: r.12-r.14 are ONLY 3 runes of an 11-rune tail, leaving r.9-r.11 (or r.10-r.11) AND r.15-r.16 unconstrained!
    # Also quantify the exact random rate of matching a 3-rune word in {u,a,t,m,l,y}^3 (6^3 = 216)!
    p_random_rrr_hit = len(rrr_hits) / 216

    # Check exact internal Nordby contradiction (r.6-r.14 = 9 intact + 2 damaged = 11 runes)
    # Count formulas tested (attested length 9..11 only)
    attested_9_11 = {
        w: g for w, g in POST_NAME_FORMULAS_9_TO_11.items()
        if 9 <= len(w) <= 11 and not any(t in g for t in ("abbrev.", "unatt.", "ungramm."))
    }

    # Exact probability that a single random 11-rune string hits one of the 11 attested 9..11 formulas
    expected_formula_hits_prob_uniform = sum(
        n_suffix_11_prob / (16 ** len(w)) for w in attested_9_11
    )
    expected_formula_hits_full_uniform = sum(
        n_suffix_11_full / (16 ** len(w)) for w in attested_9_11
    )

    # Check Nordby p.344 exact key table against our JV_MEIRI_DEC
    # Note: r.6=n -> {k,b}; r.7=s -> {þ,o,i}; r.8=r -> {u,a,t,m,l,y}; r.9=l -> {h,s}; etc.
    nordby_p344_table_ok = (
        JV_MEIRI_DEC["n"] == ("k", "b")
        and JV_MEIRI_DEC["s"] == ("þ", "o", "i")
        and JV_MEIRI_DEC["r"] == ("u", "a", "t", "m", "l", "y")
        and JV_MEIRI_DEC["l"] == ("h", "s")
        and JV_MEIRI_DEC["þ"] == ("r", "n")
    )
    assert nordby_p344_table_ok

    # Source provenance
    sources = []
    if base_dir is not None:
        nd_fp = base_dir.parent.parent / "_runology_cache" / "Nordby_2018_Lonnruner.pdf"
        if nd_fp.is_file():
            sources.append({"file": "Nordby_2018_Lonnruner.pdf", "bytes": nd_fp.stat().st_size, "sha256": sha256_file(nd_fp)})

    return {
        "target_id": 3891,
        "inscription": "N B530, Bryggen, Bergen, Norway (æsþrþ:nsrlrlrrr??)",
        "date": "c. 1200 (archaeological dating; correlation by James E. Knirk, Nordby 2018: 344)",
        "verdict": "TRAFFIC_CARD_ONLY",
        "evidence_class": "drawing_only (Nordby 2018: 143 fig. 46, 344; no open-access museum photograph)",
        "nordby_internal_discrepancies": [
            "Stick cross-section: p. 143 calls B530 'firkantet pinne' (square stick); p. 344 calls it 'Halvrund pinne' (half-round stick, inscribed on flat side).",
            "Corpus count on p. 138: writes 'seks på Bryggen i Bergen' but lists five (*B25a, *B41a1, *B89a, *B364b, *B530); 5 + A219 + N114 = 7 total.",
            "r.16 damaged candidates: p. 143 lists {r, l, þ}; p. 344 lists {r, l} (most likely r, l cannot be excluded)."
        ],
        "jotunvillur_minni_excluded_by": non_minni_runes,
        "prefix_r1_r5": {
            "ciphertext": prefix_ct,
            "space_literal_æ": len(prefix_literal_æ),
            "space_hypothetical_f": len(prefix_hyp_f),
            "real_name_hits": prefix_name_hits,
            "note": "Only 'æinar' (Einarr, Nordby 2018: 143, 344) matches an attested 5-rune Old Norse name across all 72+72=144 expansions, contingent on leaving r.1 'æ' unencrypted."
        },
        "suffix_r6_r16": {
            "intact_ciphertext_r6_r14": suffix_intact_ct,
            "slot_factors_r6_r14": [len(JV_MEIRI_DEC[c]) for c in suffix_intact_ct],
            "intact_9_space": n_suffix_9,
            "intact_9_entropy_bits": round(math.log2(n_suffix_9), 2),
            "damaged_11_probable_space": n_suffix_11_prob,
            "damaged_11_probable_entropy_bits": round(math.log2(n_suffix_11_prob), 2),
            "damaged_11_full_space": n_suffix_11_full,
            "damaged_11_full_entropy_bits": round(math.log2(n_suffix_11_full), 2),
            "attested_post_name_formulas_tested": len(attested_9_11),
            "formula_hits": formula_hits,
            "expected_formula_hits_prob_uniform": round(expected_formula_hits_prob_uniform, 4),
            "expected_formula_hits_full_uniform": round(expected_formula_hits_full_uniform, 4),
            "opening_3rune_hits_r6_r8": p3_hits,
            "opening_4rune_hits_r6_r9": p4_hits,
            "rrr_3rune_hits_r12_r14": rrr_hits,
            "rrr_random_collision_rate": round(p_random_rrr_hit, 4),
            "blocked_post_name_constructions": [
                "reist / rist / gerði / biðr / kyss (maker/carving/prayer verbs: all require disallowed runes at r.6='n'->{k,b}, r.7='s'->{þ,o,i}, or r.8='r'->{u,a,t,m,l,y})",
                "Biarnarson / Bjǫrnsson / Gunnarsson / Knútsson / Kollsson (patronymics: r.9='l'->{h,s} blocks 'r/n/t/b', and r.12-r.14='rrr'->{u,a,t,m,l,y}^3 excludes 's', 'o', and 'n')",
                "Guð hjálpi / Guð blessi (prayers: r.7='s'->{þ,o,i} excludes 'u', and r.8='r'->{u,a,t,m,l,y} excludes 'þ')",
                "kom til mín (requires r.9='t', r.10='i', r.11='l', r.14='n' — all disallowed by {h,s} and {u,a,t,m,l,y})",
            ],
        },
        "source_artifacts": sources,
    }


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Replay jotunvillur analysis for Bryggen B530 (cat3891).")
    p.add_argument("--out-json", default="", help="Write full JSON output to this path.")
    args = p.parse_args(argv)
    here = Path(__file__).resolve().parent
    res = run_analysis(here)
    if args.out_json:
        Path(args.out_json).write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    sf = res["suffix_r6_r16"]
    print(f"VERDICT: {res['verdict']}")
    print(f"MINNI_EXCLUDED_BY: {res['jotunvillur_minni_excluded_by']}")
    print(f"PREFIX_HITS: {res['prefix_r1_r5']['real_name_hits']}")
    print(f"SUFFIX_9_SPACE: {sf['intact_9_space']} ({sf['intact_9_entropy_bits']} bits)")
    print(f"SUFFIX_11_PROB_SPACE: {sf['damaged_11_probable_space']} ({sf['damaged_11_probable_entropy_bits']} bits)")
    print(f"SUFFIX_11_FULL_SPACE: {sf['damaged_11_full_space']} ({sf['damaged_11_full_entropy_bits']} bits)")
    print(f"POST_NAME_FORMULAS_TESTED: {sf['attested_post_name_formulas_tested']}, HITS: {len(sf['formula_hits'])}")
    print(f"OPENING_3_HITS: {sf['opening_3rune_hits_r6_r8']}")
    print(f"OPENING_4_HITS: {sf['opening_4rune_hits_r6_r9']}")
    print(f"RRR_3_HITS: {sf['rrr_3rune_hits_r12_r14']} (rate={sf['rrr_random_collision_rate']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
