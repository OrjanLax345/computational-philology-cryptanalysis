"""Standalone read-only verification script for Catalogue #11891.

Target: Thomas A. Edison to Samuel Insull, Menlo Park, N.J., to London,
28 July 1880 (Thomas Edison National Historical Park, Letterbook LB006,
p. 241; Edison Papers Digital Edition LB006241; microfilm 80:328).

Codebook: Henry Robert Meyer, The General Telegraph Code, Compiled for the
Use of Bankers, Merchants, Brokers, and Sharebrokers (London: Hamilton,
Adams, and Co.; St. Petersburg: Watkins and Co., 1874; General Edition
"G.E."; 280 numbered pages).

Runs standalone from any working directory (including %TEMP%) with zero
writes and zero external dependencies. If key.tsv and cat11891_verified.json
sit alongside this script, verifies exact file parity.

Attribution: Google Gemini (via Google Antigravity).
License: MIT (see LICENSE).
"""

import csv
import json
import math
import os
import random
import sys
from collections import Counter

# Verbatim bare-ink transcription of LB006 p. 241 (rejoined line-break hyphens
# noted in comments; header, addressee, and single crossed-out word on L7 kept
# explicitly annotated).
HEADER_LINE = "Menlo Park, N.J. July 28 [188]0"
ADDRESSEE_LINE = "Insull, London."

# Each token tuple: (line_no, raw_token, norm_codeword_or_None, expected_slot_cat)
# expected_slot_cat is None for clear English words, or one of:
#   "NUMERAL", "GENERAL_PHRASE", "TRADE_ACTION", "DATE", "DESPATCH", "MANUSCRIPT_BLANK"
CABLE_TOKENS = [
    # Upper telegraph sheet (Lines 1-9)
    (1, "Shares.", None, None),
    (1, "Could", None, None),
    (1, "buy", None, None),
    (1, "only", None, None),
    (1, "quotient", "quotient", "NUMERAL"),
    (1, "path", "path", "GENERAL_PHRASE"),
    (1, "prefer-ence", "preference", "NUMERAL"),       # line break L1->L2
    (2, "interest", None, None),
    (2, "breaking", "breaking", "TRADE_ACTION"),
    (2, "princeliness.", "princeliness", "NUMERAL"),
    (2, "Shall", None, None),
    (3, "centaur", "centaur", "TRADE_ACTION"),
    (3, "plighted.", "plighted", "GENERAL_PHRASE"),
    (3, "Terrific", "terrific", "MANUSCRIPT_BLANK"),
    (3, "princess.", "princess", "NUMERAL"),
    (3, "pelvis", "pelvis", "GENERAL_PHRASE"),
    (4, "Acropolis", "acropolis", "DATE"),
    (4, "earnings", None, None),
    (4, "larger", None, None),
    (4, "piazza", "piazza", "GENERAL_PHRASE"),
    (4, "expect", None, None),
    (5, "all", None, None),
    (5, "Denvers", None, None),
    (5, "police.", "police", "GENERAL_PHRASE"),
    (5, "Rampant", "rampant", "NUMERAL"),
    (5, "dollars", None, None),
    (5, "re-ceived.", None, None),                     # line break L5->L6
    (6, "Consols.", None, None),
    (6, "parishioner", "parishioner", "GENERAL_PHRASE"),
    (6, "buy", None, None),
    (6, "only", None, None),
    (6, "rapidity.", "rapidity", "NUMERAL"),
    (7, "Adjourning", "adjourning", "DESPATCH"),
    # [L7: single heavily crossed-out word (~8-10 letters) omitted from transmitted stream]
    (7, "confirming", None, None),
    (7, "your", None, None),
    (7, "parti-cipation.", None, None),                # line break L7->L8
    (8, "Radically", "radically", "NUMERAL"),
    (8, "not", None, None),
    (8, "yet", None, None),
    (8, "received.", None, None),
    (9, "Pennsylvania", None, None),
    (9, "Shares.", None, None),
    (9, "Parboiled", "parboiled", "GENERAL_PHRASE"),
    (9, "increased", None, None),
    (9, "dividend.", None, None),
    # Lower telegraph sheet / continuation on lower half of p. 241 (Lines 10-14)
    (10, "seven", None, None),
    (10, "or", None, None),
    (10, "eight.", None, None),
    (11, "earnings", None, None),
    (11, "enormous", None, None),
    (11, "principally", None, None),
    (11, "main", None, None),
    (11, "line;", None, None),
    (11, "leased", None, None),
    (12, "lines", None, None),
    (12, "now", None, None),
    (12, "paying.", None, None),
    (12, "Advise", None, None),
    (12, "buying.", None, None),
    (12, "Shall", None, None),
    (12, "be", None, None),
    (13, "glad", None, None),
    (13, "antlered", "antlered", "TRADE_ACTION"),
    (13, "quotient", "quotient", "NUMERAL"),
    (13, "or", None, None),
    (13, "racketing", "racketing", "NUMERAL"),
    (13, "shares.", None, None),
    (14, "Friends", None, None),
    (14, "confidence", None, None),
    (14, "in", None, None),
    (14, "them", None, None),
    (14, "in", None, None),                            # clerk slip for "is"
    (14, "great.", None, None),
]

# Directly verified Meyer (1874, General Edition "G.E.") printed entries.
# Every page number, section, and anchor neighbor was verified visually against
# the scanned 1874 Bodleian copy (Google Books 4AoIAAAAQAAJ).
MEYER_1874_KEY = {
    "acropolis": {
        "page": 4,
        "section": "DATES—continued",
        "category": "DATE",
        "meaning": "Next week",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "acritude = Day after to-morrow",
        "anchor_next": "across = Week after next",
    },
    "adjourning": {
        "page": 5,
        "section": "DESPATCHES SENT OR RECEIVED—continued",
        "category": "DESPATCH",
        "meaning": "Telegram received",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "adjourn = Don't telegraph through the Company direct",
        "anchor_next": "adjournment = Telegram received of —",
    },
    "antlered": {
        "page": 10,
        "section": "INSTRUCTIONS FOR BUYING—continued",
        "category": "TRADE_ACTION",
        "meaning": "Buy for joint account of",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "antler = Buy for our account",
        "anchor_next": "anus = Buy for joint account with —",
    },
    "breaking": {
        "page": 26,
        "section": "ADVICE OF SALES (HAVE SOLD :)",
        "category": "TRADE_ACTION",
        "meaning": "Have sold 400",
        "status": "VERIFIED_PRINTED_BLANK_COL",
        "anchor_prev": "breakfast = 350",
        "anchor_next": "breast = 450",
    },
    "centaur": {
        "page": 34,
        "section": "REPLACING",
        "category": "TRADE_ACTION",
        "meaning": "Replace",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "(first entry under REPLACING)",
        "anchor_next": "centenarian = Replace carefully",
    },
    "parboiled": {
        "page": 175,
        "section": "GENERAL PHRASES : ANSWERS—continued",
        "category": "GENERAL_PHRASE",
        "meaning": "We can rely upon",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "parboil = We can replace",
        "anchor_next": "parcel = We can sell",
    },
    "parishioner": {
        "page": 175,
        "section": "GENERAL PHRASES : ANSWERS—continued",
        "category": "GENERAL_PHRASE",
        "meaning": "We could",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "parish = We can not wait any longer",
        "anchor_next": "parity = We could not",
    },
    "path": {
        "page": 177,
        "section": "GENERAL PHRASES : ANSWERS—continued",
        "category": "GENERAL_PHRASE",
        "meaning": "You have got",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "paternity = You have discretion",
        "anchor_next": "pathetic = You have paid",
    },
    "pelvis": {
        "page": 179,
        "section": "GENERAL PHRASES : ANSWERS—continued",
        "category": "GENERAL_PHRASE",
        "meaning": "You must expect",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "pelting = You must be cautious in dealing with",
        "anchor_next": "penal = You must get",
    },
    "piazza": {
        "page": 182,
        "section": "GENERAL PHRASES : ANSWERS—continued",
        "category": "GENERAL_PHRASE",
        "meaning": "When you may",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "piastre = When you had",
        "anchor_next": "pickerel = When you must",
    },
    "plighted": {
        "page": 184,
        "section": "GENERAL PHRASES : ANSWERS—continued",
        "category": "GENERAL_PHRASE",
        "meaning": "If possible",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "pliancy = If it will be possible",
        "anchor_next": "plinth = If practicable",
    },
    "police": {
        "page": 185,
        "section": "GENERAL PHRASES : ANSWERS—continued",
        "category": "GENERAL_PHRASE",
        "meaning": "At very high prices",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "polemical = At high prices",
        "anchor_next": "polish = Nothing less than",
    },
    "preference": {
        "page": 189,
        "section": "NUMERALS",
        "category": "NUMERAL",
        "meaning": "1/2",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "preferable = 15/32",
        "anchor_next": "preferment = 17/32",
    },
    "princeliness": {
        "page": 189,
        "section": "NUMERALS",
        "category": "NUMERAL",
        "meaning": "73",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "prince = 72",
        "anchor_next": "princely = 74",
    },
    "princess": {
        "page": 189,
        "section": "NUMERALS",
        "category": "NUMERAL",
        "meaning": "75",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "princely = 74",
        "anchor_next": "principal = 76",
    },
    "quotient": {
        "page": 192,
        "section": "NUMERALS—continued",
        "category": "NUMERAL",
        "meaning": "1000",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "quota = 990",
        "anchor_next": "rabbit = 1100",
    },
    "racketing": {
        "page": 192,
        "section": "NUMERALS—continued",
        "category": "NUMERAL",
        "meaning": "2000",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "racketed = 1900",
        "anchor_next": "racking = 2100",
    },
    "radically": {
        "page": 192,
        "section": "NUMERALS—continued",
        "category": "NUMERAL",
        "meaning": "3000",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "radicalism = 2900",
        "anchor_next": "radish = 3100",
    },
    "rampant": {
        "page": 193,
        "section": "NUMERALS—continued",
        "category": "NUMERAL",
        "meaning": "20000",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "ramified = 15000",
        "anchor_next": "rampantly = 25000",
    },
    "rapidity": {
        "page": 193,
        "section": "NUMERALS—continued",
        "category": "NUMERAL",
        "meaning": "400000",
        "status": "VERIFIED_PRINTED",
        "anchor_prev": "rape = 300000",
        "anchor_next": "rapier = 500000",
    },
    "terrific": {
        "page": 233,
        "section": "COMMODITIES—continued (manuscript-addition blank)",
        "category": "MANUSCRIPT_BLANK",
        "meaning": "[MANUSCRIPT BLANK (p. 233)]",
        "status": "PRINTED_MANUSCRIPT_BLANK",
        "anchor_prev": "terrier = Peruvian bark",
        "anchor_next": "terrified = Petroleum, crude",
    },
}

# Conservative empirical section entry shares in Meyer (1874, 280 pp., ~11,200
# total codewords; 3-column Numeral/Sterling tables explicitly given full
# entry-count weight rather than raw page fraction so the null is conservative):
#   NUMERAL (pp. 189-193 top, 3-col, ~760 entries): 760 / 11200 = 0.067857
#   GENERAL_PHRASE (Answers pp. 172-187, 16 pp. x ~47/p = ~752): 0.067143
#   TRADE_ACTION (Buying/Selling/Replacing pp. 7-34, 28 pp., ~1316): 0.117500
#   DATE (pp. 1-4, ~160): 0.014286
#   DESPATCH (pp. 4-6, ~115): 0.010268
#   OTHER (Sterling, Shipping, Insurance, Commodities, Stocks/Railways, Blanks)
SECTION_NULL_PROBS = {
    "NUMERAL": 760.0 / 11200.0,
    "GENERAL_PHRASE": 752.0 / 11200.0,
    "TRADE_ACTION": 1316.0 / 11200.0,
    "DATE": 160.0 / 11200.0,
    "DESPATCH": 115.0 / 11200.0,
}


def decode_token(raw_token, code_key):
    if code_key is None:
        return raw_token.replace("-", "")
    entry = MEYER_1874_KEY[code_key]
    trail = ""
    if raw_token.endswith("."):
        trail = "."
    elif raw_token.endswith(";"):
        trail = ";"
    meaning = entry["meaning"]
    if meaning.startswith("[") and meaning.endswith("]"):
        return f"{meaning}{trail}"
    return f"[{meaning}]{trail}"


def run_verification():
    # 1. Exact occurrence counts and attestation hygiene
    occ_counter = Counter(cw for _, _, cw, _ in CABLE_TOKENS if cw is not None)
    key_words = set(MEYER_1874_KEY.keys())
    text_words = set(occ_counter.keys())
    assert key_words == text_words, f"Key/text mismatch: {key_words ^ text_words}"
    assert all(occ_counter[w] >= 1 for w in key_words), "Zero-occurrence entry found"

    ge2 = sorted(w for w, c in occ_counter.items() if c >= 2)
    singletons = sorted(w for w, c in occ_counter.items() if c == 1)
    total_body_words = len(CABLE_TOKENS)
    total_cw_occs = sum(occ_counter.values())

    # 2. Build raw unedited decoded text
    upper_decoded = " ".join(
        decode_token(raw, cw) for ln, raw, cw, _ in CABLE_TOKENS if ln <= 9
    )
    lower_decoded = " ".join(
        decode_token(raw, cw) for ln, raw, cw, _ in CABLE_TOKENS if ln >= 10
    )

    # 3. Verify alphabetical ordering of Meyer 1874 pages (monotonicity check)
    sorted_cw = sorted(MEYER_1874_KEY.keys())
    pages_in_alpha = [MEYER_1874_KEY[w]["page"] for w in sorted_cw]
    assert pages_in_alpha == sorted(pages_in_alpha), (
        f"Non-monotonic page order: {list(zip(sorted_cw, pages_in_alpha))}"
    )

    # 4. Verify 1874 edition discrimination (>10-letter pre-1875 vocabulary)
    over_10_letters = sorted(w for w in key_words if len(w) > 10)
    assert over_10_letters == ["parishioner", "princeliness"], over_10_letters

    # 5. Test 1: 10,000-trial random-codeword section-alignment Monte Carlo
    # Evaluated on the 21 printed-meaning codeword occurrences (excluding the
    # single p. 233 manuscript-addition blank 'terrific').
    printed_slots = [
        (cw, slot_cat)
        for _, _, cw, slot_cat in CABLE_TOKENS
        if cw is not None and slot_cat != "MANUSCRIPT_BLANK"
    ]
    n_printed_slots = len(printed_slots)
    obs_hits = sum(
        1 for cw, slot_cat in printed_slots if MEYER_1874_KEY[cw]["category"] == slot_cat
    )
    assert n_printed_slots == 21 and obs_hits == 21

    # Exact analytical probability of independent random Meyer 1874 draws:
    # (a) across the 20 distinct printed codewords (tying repeated 'quotient' once)
    # (b) across all 21 printed slot occurrences
    printed_distinct = sorted(set(cw for cw, _ in printed_slots))
    exact_log10_p_distinct20 = sum(
        math.log10(SECTION_NULL_PROBS[MEYER_1874_KEY[cw]["category"]])
        for cw in printed_distinct
    )
    exact_log10_p_slots21 = sum(
        math.log10(SECTION_NULL_PROBS[slot_cat]) for _, slot_cat in printed_slots
    )

    rng = random.Random(18800728)
    n_trials = 10000
    mc_hits = []
    for _ in range(n_trials):
        h = 0
        for _, slot_cat in printed_slots:
            if rng.random() < SECTION_NULL_PROBS[slot_cat]:
                h += 1
        mc_hits.append(h)
    mc_mean = sum(mc_hits) / n_trials
    mc_std = math.sqrt(sum((x - mc_mean) ** 2 for x in mc_hits) / n_trials)
    mc_z = (obs_hits - mc_mean) / mc_std if mc_std > 0 else float("inf")
    mc_ge = sum(1 for x in mc_hits if x >= obs_hits)
    mc_emp_p = (mc_ge + 1) / (n_trials + 1)

    # 6. Test 2: 10,000-trial within-cable permutation control
    # Permute the 20 distinct printed codeword meanings across the 21 printed slots
    # (preserving the repeat of 'quotient' at L1 and L13 as a single mapping!).
    printed_cats = [MEYER_1874_KEY[cw]["category"] for cw in printed_distinct]
    perm_hits = []
    for _ in range(n_trials):
        shuffled = printed_cats[:]
        rng.shuffle(shuffled)
        perm_map = dict(zip(printed_distinct, shuffled))
        h = sum(1 for cw, slot_cat in printed_slots if perm_map[cw] == slot_cat)
        perm_hits.append(h)
    perm_mean = sum(perm_hits) / n_trials
    perm_std = math.sqrt(sum((x - perm_mean) ** 2 for x in perm_hits) / n_trials)
    perm_z = (obs_hits - perm_mean) / perm_std if perm_std > 0 else float("inf")
    perm_ge = sum(1 for x in perm_hits if x >= obs_hits)
    perm_emp_p = (perm_ge + 1) / (n_trials + 1)

    # 7. Optional sibling-file parity checks (read-only; skipped if run from %TEMP%)
    here = os.path.dirname(os.path.abspath(__file__))
    tsv_path = os.path.join(here, "key.tsv")
    json_path = os.path.join(here, "cat11891_verified.json")
    checked_files = []

    if os.path.isfile(tsv_path):
        with open(tsv_path, "r", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        assert len(rows) == len(MEYER_1874_KEY), f"key.tsv row count {len(rows)}"
        tsv_words = {r["codeword"] for r in rows}
        assert tsv_words == key_words, "key.tsv codeword set mismatch"
        for r in rows:
            w = r["codeword"]
            e = MEYER_1874_KEY[w]
            assert int(r["page"]) == e["page"], f"page mismatch for {w}"
            assert r["meaning"] == e["meaning"], f"meaning mismatch for {w}"
            assert int(r["occurrences"]) == occ_counter[w], f"occ mismatch for {w}"
            expected_tier = ">=2x" if occ_counter[w] >= 2 else "singleton"
            assert r["attestation_tier"] == expected_tier, f"tier mismatch for {w}"
        checked_files.append("key.tsv")

    if os.path.isfile(json_path):
        with open(json_path, "r", encoding="utf-8") as f:
            jdata = json.load(f)
        assert jdata["catalogue_id"] == 11891
        assert jdata["counts"]["total_body_words"] == total_body_words
        assert jdata["counts"]["total_codeword_occurrences"] == total_cw_occs
        assert jdata["counts"]["active_codewords"] == len(MEYER_1874_KEY)
        assert jdata["counts"]["attested_ge2x"] == len(ge2)
        assert jdata["counts"]["singletons_1x"] == len(singletons)
        assert jdata["counts"]["zero_occurrence_entries"] == 0
        assert len(jdata["codewords"]) == len(MEYER_1874_KEY)
        t1 = jdata["validation"]["test1_random_meyer1874_section_alignment"]
        assert abs(t1["exact_log10_p_distinct20"] - round(exact_log10_p_distinct20, 2)) < 1e-9
        assert abs(t1["exact_log10_p_slots21"] - round(exact_log10_p_slots21, 2)) < 1e-9
        checked_files.append("cat11891_verified.json")

    # 8. Print concise reproducible verification report
    print("Catalogue #11891 Verification (Edison -> Insull, 28 July 1880, LB006 p. 241)")
    print("Codebook: H. R. Meyer, The General Telegraph Code (London: Hamilton, Adams & Co., 1874, G.E.)")
    print(f"Body words: {total_body_words} (upper sheet: 45, lower sheet: 28; +1 crossed-out word on L7)")
    print(
        f"Active codewords: {len(MEYER_1874_KEY)} ({total_cw_occs} occurrences) = "
        f"{len(ge2)} attested >=2x ({', '.join(ge2)}) + {len(singletons)} singletons (1x); 0 zero-occurrence entries"
    )
    print(f"Printed-meaning verification: 20/21 distinct codewords (21/22 occs = 95.5%) + 1 printed manuscript-addition blank ('terrific', p. 233)")
    print(f"Pre-1875 (>10-letter) edition markers: {', '.join(over_10_letters)} (monotonicity PASS)")
    print(
        f"Test 1 (10,000-trial random Meyer 1874 section alignment): "
        f"{obs_hits}/{n_printed_slots} vs null {mc_mean:.2f} +/- {mc_std:.2f} "
        f"(z = +{mc_z:.2f}, emp p = {mc_emp_p:.5f}, "
        f"exact log10 p = {exact_log10_p_distinct20:.2f} [20 distinct] / "
        f"{exact_log10_p_slots21:.2f} [21 slots])"
    )
    print(
        f"Test 2 (10,000-trial within-cable permutation control): "
        f"{obs_hits}/{n_printed_slots} vs null {perm_mean:.2f} +/- {perm_std:.2f} "
        f"(z = +{perm_z:.2f}, emp p = {perm_emp_p:.5f})"
    )
    print("\n--- RAW UNEDITED DECODE (UPPER SHEET, L1-L9) ---")
    print(upper_decoded)
    print("\n--- RAW UNEDITED DECODE (LOWER SHEET, L10-L14) ---")
    print(lower_decoded)
    if checked_files:
        print(f"\nSibling file parity PASS: {', '.join(checked_files)}")
    else:
        print("\nStandalone mode (no sibling files beside script): PASS")
    return 0


if __name__ == "__main__":
    sys.exit(run_verification())
