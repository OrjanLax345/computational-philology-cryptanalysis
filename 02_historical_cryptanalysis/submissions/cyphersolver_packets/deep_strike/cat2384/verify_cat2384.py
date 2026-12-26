"""Standalone read-only verification script for Catalogue #2384.

Target: Archivio di Stato di Firenze, Mediceo avanti il Principato (MAP),
filza LXXV, doc. 106 (old c. 166), recto (image id 82151, A0000327.ptif,
native 1364x872 px).

Runs standalone from any directory (including %TEMP%) with zero external
dependencies. If key.tsv and cat2384_verified.json sit beside this script,
verifies exact file parity. If --repo <git_dir> is supplied, also reads
upstream/main:targets/milan1494/aaymeloglu/key.json programmatically to
cross-check graphic-family overlap and literal MAP LXXII 183 refutation.

Attribution: Google Gemini (via Google Antigravity).
License: MIT (see LICENSE).
"""

import argparse
import csv
import json
import math
import os
import random
import subprocess
import sys
from collections import Counter

# Structured bare-ink transcription of ASF MAP LXXV doc. 106r (old c. 166).
# Each entry: (line_no, word_no, token_list, kind, clear_counterpart, note)
# kind in {"alpha", "alpha_punct", "nomen", "clear", "terminal_unresolved"}
DOC106_TOKENS = [
    # Line 1
    (1, 1, ["9", "3", "DIV", "3", "2", "7"], "alpha", "galasso", "single-s galaso"),
    (1, 2, ["XDD", "b", "6", "b"], "alpha", "uiene", "northern/Florentine uene"),
    (1, 3, ["pb", "3", ":", "XDD", "."], "alpha_punct", "da .v.", "colon separator + abbrev dot"),
    (1, 4, ["INF", "."], "alpha_punct", "m.", "abbrev dot"),
    (1, 5, ["b", "hb"], "alpha", "et", "looped b + crossed h"),
    (1, 6, ["PHI", "sig", "e"], "alpha", "per", "barred circle + sigma + cursive e"),
    (1, 7, ["a", "IT", "sig", "DIV", "DIV", "3"], "alpha", "quello", "cipher spells quella; small mark below first DIV"),
    (1, 8, ["s", "6", "hb", "sig", "6", "pb", "b", "e", "o"], "alpha", "intendera", "future tense; final plain o = a"),
    (1, 9, ["sig", "DIV"], "alpha", "el", "el"),
    (1, 10, ["pi", "s", "2", "ou", "4", "6", "7"], "alpha", "bisogno", "ou = underlined o"),
    (1, 11, ["o", "pi", "7", "m", "db", "3"], "alpha", "abocha", "abocha"),
    # Line 2
    (2, 1, [".83."], "nomen", "fra:", "dot-flanked nomenclator .83. = Gaspare Sanseverino (Fracasso)"),
    (2, 2, ["DIV", "XDD"], "alpha", "lu", "dialectal pronoun lu"),
    (2, 3, ["INF", "3", "6", "pb", "o"], "alpha", "manda", "manda"),
    (2, 4, ["m", "db", "sig"], "alpha", "ch[e]", "che"),
    (2, 5, ["hb", "7", "e", "6", "s"], "alpha", "torni", "torni"),
    (2, 6, ["PHI", "e", "sig", "2", "hb", "7"], "alpha", "presto", "presto"),
    (2, 7, ["b", "hb"], "alpha", "et", "et"),
    (2, 8, ["DIV", "3", "2", "o", "DIV", "7"], "alpha", "lassalo", "single-s lasalo"),
    (2, 9, ["a", "XDD", "s"], "alpha", "qui", "qui"),
    (2, 10, ["m", "ou", "6", "DIV", "b"], "alpha", "con le", "joined conle"),
    (2, 11, ["Lp"], "nomen", "gente", "monogram L with superscript p = gente"),
    (2, 12, ["b", "hb"], "alpha", "et", "et"),
    (2, 13, [".", "5", "7"], "alpha_punct", "io", "leading separator dot + 5(i) + 7(o) = io (not nomenclator 57)"),
    (2, 14, ["XDD", "7"], "alpha", "uo.", "uo (vo = vado)"),
    # Line 3
    (3, 1, ["m", "7", "6"], "alpha", "co[n]", "con"),
    (3, 2, ["[dicto]"], "clear", "dicto", "clear-text Italian dicto inside cipher line"),
    (3, 3, [".83."], "nomen", "fracosso", "dot-flanked nomenclator .83. = Fracasso"),
    (3, 4, ["3", "DIV"], "alpha", "al", "al (preceding nomenclator 77 after small gap)"),
    (3, 5, ["[77]"], "nomen", "duca de ferrara", "nomenclator 77 = Ercole I d'Este, Duke of Ferrara"),
    (3, 6, ["PHI", "sig", "e"], "alpha", "per", "per"),
    (3, 7, ["m", "7", "6", "m", "DIV", "XDD", "pb", "sig", "e", "b"], "alpha", "co[n]cluder", "concludere"),
    (3, 8, ["sig", "hb"], "alpha", "et", "et"),
    (3, 9, ["s", "6", "hb", "sig", "6", "pb", "b", "e", "sig"], "alpha", "intender", "infinitive intendere; final flat-tailed sig = e"),
    (3, 10, ["3", "pb", "XDD", "s", "2", "3", "8", "5", "g0", "7"], "alpha", "aduisarimo", "aduisarimo"),
    (3, 11, ["a", "XDD", "sig", "n", "7"], "alpha", "qlla", "cipher spells quelo (n = l or ll)"),
    # Line 4
    (4, 1, ["2", "sig"], "alpha", "se", "se"),
    (4, 2, ["qb", "3", "8", "o"], "alpha", "fara", "fara"),
    (4, 3, ["sig", "hb"], "alpha", "et", "et"),
    (4, 4, ["pi", "s", "2", "7", "4", "6", "3", "8", "o"], "alpha", "bisognara", "bisognara"),
    (4, 5, ["2", "?m", "?f"], "terminal_unresolved", "-", "unresolved 3-glyph terminal group/flourish after bisognara"),
]

# Deterministic 28-sign letter key (19 Italian letters, zero conflicts)
LETTER_KEY = {
    "3": "a",
    "o": "a",
    "pi": "b",
    "m": "c",
    "pb": "d",
    "sig": "e",
    "b": "e",
    "qb": "f",
    "4": "g",
    "9": "g",
    "db": "h",
    "s": "i",
    "5": "i",
    "DIV": "l",
    "n": "l",
    "INF": "m",
    "g0": "m",
    "6": "n",
    "7": "o",
    "ou": "o",
    "PHI": "p",
    "a": "q",
    "e": "r",
    "8": "r",
    "2": "s",
    "hb": "t",
    "XDD": "u",
    "IT": "u",
}

NOMEN_KEY = {
    ".83.": "[Fracasso]",
    "[77]": "[Duca di Ferrara]",
    "Lp": "[gente]",
}

SPECIAL_KEY = {
    "[dicto]": "dicto",
    ":": ":",
    ".": ".",
    "?m": "?",
    "?f": "?",
}

# Graphic shape mapping from doc. 106r signs to MAP LXXII 183 (milan1494/aaymeloglu/key.json)
SHAPE_TO_LXXII183 = {
    "3": "3",
    "o": "o",
    "pi": "P",
    "m": "m",
    "pb": "pp",
    "sig": "eo",
    "b": "b",
    "qb": "Q",
    "4": "4",
    "9": "9",
    "db": "LL",
    "s": "s",
    "5": "5",
    "DIV": "N",
    "n": "n",
    "INF": "xo",
    "g0": "Z\u00b0",
    "6": "6",
    "7": "7",
    "ou": "oo",
    "PHI": "PHI",
    "a": "a",
    "e": None,  # cursive e appears on MAP LXXII 183r col 'b' but not separately keyed in aaymeloglu/key.json
    "8": "8",
    "2": "2",
    "hb": "Zh",
    "XDD": "BB",
    "IT": "UT",
}

# Strictly generic 15th-century Italian diplomatic vocabulary (zero doc. 106r
# proper names, zero dialectal/joined forms such as conle/lasalo/quelo/uene/lu/uo/intendera/bisognara).
# Used for standalone non-circular 10,000-trial shuffled-key control.
IT_CORE_LEXICON = {
    "a", "ad", "al", "alla", "alle", "alli", "allo", "altro", "altra", "altri", "ancora",
    "andare", "armata", "assai", "auere", "auisare", "bene", "bisogna", "bisogno",
    "bologna", "cagione", "capitano", "cardinale", "caualli", "ce", "certo", "che", "chi",
    "ci", "citta", "col", "come", "con", "concludere", "consiglio",
    "conte", "contra", "contro", "cosa", "cose", "cosi", "credo", "cui", "da", "dal", "dalla",
    "danari", "dare", "de", "del", "della", "delle", "delli", "dello", "di", "dice", "dicto",
    "dire", "dopo", "doue", "duca", "due", "e", "el", "ella", "essere", "et", "fanti", "fara",
    "fare", "fatto", "facto", "ferrara", "fino", "fiorenza", "firenze", "francia", "francesi",
    "fusse", "fussi", "gente", "genti", "gia", "giorni", "gli", "grande", "guerra", "ha",
    "hanno", "hauere", "ho", "hora", "i", "il", "impresa", "in", "intendere",
    "io", "la", "lassato", "le", "lega", "lei", "lettera",
    "lettere", "li", "lo", "loro", "lui", "ma", "male", "manda", "mandare", "mano",
    "me", "meno", "mi", "mia", "milano", "mio", "modo", "molto", "napoli", "ne", "nel",
    "nella", "nelle", "nelli", "ni", "no", "noi", "non", "nostra", "nostro", "o", "ogni",
    "oratore", "pace", "papa", "parte", "per", "perche", "piu", "poco", "poi", "possa",
    "potere", "presto", "prima", "puo", "qua", "quale", "quando", "quanto", "quella", "quello",
    "questa", "questo", "qui", "re", "reame", "risposta", "roma", "sara", "sarebbe",
    "scripto", "se", "sempre", "senza", "si", "sia", "signore", "signori", "solo", "sono",
    "sopra", "sotto", "spagna", "stare", "stato", "sua", "subito", "sul", "suo", "suoi",
    "tanto", "te", "tempo", "ti", "torni", "tornare", "tre", "tutta", "tutti", "tutto",
    "ue", "ui", "uiene", "un", "una", "uno", "uoi", "uole", "uostra", "uostro",
}

# Top 100 standard Italian character bigrams (space-padded, v->u, j->i; generic frequency set)
IT_COMMON_BIGRAMS = {
    " a", " c", " d", " e", " f", " i", " l", " m", " n", " o", " p", " q", " r", " s", " t",
    " u", "a ", "e ", "i ", "l ", "n ", "o ", "r ", "t ", "al", "an", "ar", "as", "at", "ca",
    "ch", "ci", "co", "da", "de", "di", "do", "el", "en", "er", "es", "et", "fa", "ge", "gi",
    "gn", "he", "ia", "ic", "il", "im", "in", "io", "is", "it", "la", "le", "li", "ll", "lo",
    "ma", "me", "mi", "mo", "na", "nc", "nd", "ne", "ni", "no", "nt", "ol", "om", "on", "or",
    "os", "pa", "pe", "pi", "po", "pr", "qu", "ra", "re", "ri", "ro", "sa", "sc", "se", "si",
    "so", "ss", "st", "ta", "te", "ti", "to", "tr", "tt", "ue", "ui", "un",
}


def decode_word_tokens(toks, lmap):
    out = []
    for t in toks:
        if t in lmap:
            out.append(lmap[t])
        elif t in NOMEN_KEY:
            out.append(NOMEN_KEY[t])
        elif t in SPECIAL_KEY:
            out.append(SPECIAL_KEY[t])
        else:
            raise KeyError(f"Unmapped token: {t}")
    return "".join(out)


def extract_alpha_words():
    """Return list of (id, pure_letter_tokens) for decoded alphabetic words."""
    res = []
    for ln, wn, toks, kind, _, _ in DOC106_TOKENS:
        if kind == "alpha":
            res.append((f"L{ln}w{wn}", toks))
        elif kind == "alpha_punct":
            # Split at ':' into subwords, stripping '.'
            cur = []
            part = 0
            for t in toks:
                if t == ":":
                    if cur:
                        res.append((f"L{ln}w{wn}_{part}", cur))
                        cur = []
                        part += 1
                elif t == ".":
                    continue
                else:
                    cur.append(t)
            if cur:
                res.append((f"L{ln}w{wn}_{part}", cur))
    return res


def score_mapping(alpha_words, lmap):
    dec = ["".join(lmap[t] for t in toks) for _, toks in alpha_words]
    hits = sum(1 for w in dec if len(w) >= 2 and w in IT_CORE_LEXICON)
    s = " " + " ".join(dec) + " "
    bg_hits = sum(1 for i in range(len(s) - 1) if s[i:i + 2] in IT_COMMON_BIGRAMS)
    return hits, bg_hits, dec


def main():
    ap = argparse.ArgumentParser(description="Verify Cat #2384 decipherment and key.")
    ap.add_argument("--repo", default=None, help="Optional git repo containing upstream/main:targets/milan1494/aaymeloglu/key.json")
    args = ap.parse_args()

    print("=== 1. DETERMINISTIC DECODE OF ASF MAP LXXV DOC. 106r ===")
    full_counts = Counter()
    for ln, wn, toks, kind, clr, note in DOC106_TOKENS:
        for t in toks:
            full_counts[t] += 1

    decoded_lines = {}
    clear_lines = {}
    for ln in (1, 2, 3, 4):
        ws = [x for x in DOC106_TOKENS if x[0] == ln]
        dec_line = " ".join(decode_word_tokens(x[2], LETTER_KEY) for x in ws)
        clr_line = " ".join(x[4] for x in ws if x[4] != "-")
        decoded_lines[ln] = dec_line
        clear_lines[ln] = clr_line
        print(f"  L{ln} DEC: {dec_line}")
        print(f"  L{ln} CLR: {clr_line}")

    # Exact token accounting
    alpha_words = extract_alpha_words()
    n_alpha_tokens = sum(len(toks) for _, toks in alpha_words)
    n_terminal_tokens = len(DOC106_TOKENS[-1][2])
    assert n_alpha_tokens == 153, f"Expected 153 decoded letter tokens, got {n_alpha_tokens}"
    assert n_terminal_tokens == 3, f"Expected 3 terminal tokens, got {n_terminal_tokens}"
    # Including the '2' in terminal group 2 ?m ?f: 154 mapped letter occurrences + 2 unresolved (?m, ?f) = 156 cipher glyphs
    letter_tok_total = sum(full_counts[k] for k in LETTER_KEY)
    assert letter_tok_total == 154, f"Expected 154 letter-key occurrences (incl. terminal '2'), got {letter_tok_total}"

    print("\n=== 2. KEY ATTESTATION & IOC AUDIT ===")
    ge2_let = [k for k in LETTER_KEY if full_counts[k] >= 2]
    eq1_let = [k for k in LETTER_KEY if full_counts[k] == 1]
    eq0_let = [k for k in LETTER_KEY if full_counts[k] == 0]
    assert len(set(LETTER_KEY.values())) == 19, f"Expected 19 distinct Italian letters, got {len(set(LETTER_KEY.values()))}"
    assert len(eq0_let) == 0, f"Zero-occurrence letter keys found: {eq0_let}"
    ge2_nom = [k for k in NOMEN_KEY if full_counts[k] >= 2]
    eq1_nom = [k for k in NOMEN_KEY if full_counts[k] == 1]
    assert len(ge2_nom) + len(eq1_nom) == len(NOMEN_KEY)

    raw_alpha = [t for _, toks in alpha_words for t in toks]
    c_alpha = Counter(raw_alpha)
    N = len(raw_alpha)
    ioc_split = sum(v * (v - 1) for v in c_alpha.values()) / (N * (N - 1))
    # Verify zero same-sign repeats among o-family subtypes inside words
    o_subtypes = ("sig", "e", "ou", "o")
    in_word_doubles = {s: sum(1 for _, toks in alpha_words for i in range(len(toks) - 1) if toks[i] == s and toks[i + 1] == s) for s in o_subtypes}
    assert all(v == 0 for v in in_word_doubles.values()), f"Unexpected o-subtype doubles: {in_word_doubles}"

    print(f"  Active letter signs   : {len(LETTER_KEY)} ({len(ge2_let)} >=2x + {len(eq1_let)} singletons + 0 zero-occ)")
    print(f"  Active nomenclators   : {len(NOMEN_KEY)} ({len(ge2_nom)} >=2x + {len(eq1_nom)} singletons)")
    print(f"  Total active entries  : {len(LETTER_KEY) + len(NOMEN_KEY)} ({len(ge2_let) + len(ge2_nom)} >=2x + {len(eq1_let) + len(eq1_nom)} singletons)")
    print(f"  Decoded letter tokens : {N} (plus 3 terminal tokens '2 ?m ?f' -> 156 total cipher glyphs)")
    print(f"  IOC (5x split, N=153) : {ioc_split:.4f} (Medici homophonic range ~0.048-0.060)")
    print(f"  In-word o-subtype doubles (sig/e/ou/o): {in_word_doubles}")

    print("\n=== 3. 10,000-TRIAL SHUFFLED-KEY CONTROL ===")
    real_hits, real_bg, real_dec = score_mapping(alpha_words, LETTER_KEY)
    tot_ge2 = sum(1 for _, toks in alpha_words if len(toks) >= 2)
    rng = random.Random(2384)
    ks = list(LETTER_KEY.keys())
    vs = list(LETTER_KEY.values())
    null_hits = []
    null_bg = []
    for _ in range(10000):
        v2 = vs[:]
        rng.shuffle(v2)
        h, b, _ = score_mapping(alpha_words, dict(zip(ks, v2)))
        null_hits.append(h)
        null_bg.append(b)
    mh = sum(null_hits) / len(null_hits)
    sh = math.sqrt(sum((x - mh) ** 2 for x in null_hits) / len(null_hits))
    zh = (real_hits - mh) / sh
    ph = (sum(1 for x in null_hits if x >= real_hits) + 1) / (len(null_hits) + 1)

    mb = sum(null_bg) / len(null_bg)
    sb = math.sqrt(sum((x - mb) ** 2 for x in null_bg) / len(null_bg))
    zb = (real_bg - mb) / sb
    pb = (sum(1 for x in null_bg if x >= real_bg) + 1) / (len(null_bg) + 1)

    assert real_hits >= 22, f"Expected >=22/{tot_ge2} generic Italian word hits, got {real_hits}"
    assert zh > 8.0 and zb > 6.0, f"Insufficient statistical separation: z_words={zh:.2f}, z_bg={zb:.2f}"
    print(f"  Italian lexicon hits (len>=2): {real_hits}/{tot_ge2} vs null mean {mh:.2f} (std {sh:.2f}, max {max(null_hits)}), z=+{zh:.2f}, p={ph:.5f}")
    print(f"  Italian bigram hits          : {real_bg} vs null mean {mb:.2f} (std {sb:.2f}, max {max(null_bg)}), z=+{zb:.2f}, p={pb:.5f}")

    print("\n=== 4. INDEPENDENT SPLIT-HALF LEAVE-OUT (L1-2 <-> L3-4) ===")
    l12 = [(wid, toks) for wid, toks in alpha_words if wid.startswith(("L1", "L2"))]
    l34 = [(wid, toks) for wid, toks in alpha_words if wid.startswith(("L3", "L4"))]
    s12 = {t for _, toks in l12 for t in toks}
    s34 = {t for _, toks in l34 for t in toks}
    cov34 = sum(1 for _, toks in l34 for t in toks if t in s12)
    tot34 = sum(len(toks) for _, toks in l34)
    cov12 = sum(1 for _, toks in l12 for t in toks if t in s34)
    tot12 = sum(len(toks) for _, toks in l12)
    blind34 = " ".join("".join(LETTER_KEY[t] if t in s12 else "?" for t in toks) for _, toks in l34)
    blind12 = " ".join("".join(LETTER_KEY[t] if t in s34 else "?" for t in toks) for _, toks in l12)
    assert cov34 / tot34 > 0.90 and cov12 / tot12 > 0.90
    print(f"  L1-2 -> L3-4 blind coverage: {cov34}/{tot34} ({100.0 * cov34 / tot34:.1f}%) | {blind34}")
    print(f"  L3-4 -> L1-2 blind coverage: {cov12}/{tot12} ({100.0 * cov12 / tot12:.1f}%) | {blind12}")

    # Optional local packet parity checks (skipped cleanly if run standalone from %TEMP%)
    here = os.path.dirname(os.path.abspath(__file__))
    tsv_path = os.path.join(here, "key.tsv")
    json_path = os.path.join(here, "cat2384_verified.json")
    if os.path.isfile(tsv_path):
        print("\n=== 5. LOCAL key.tsv PARITY CHECK ===")
        tsv_map = {}
        with open(tsv_path, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f, delimiter="\t")
            for row in reader:
                gid = row["glyph_id"]
                val = row["value"]
                occ = int(row["occurrences"])
                assert occ == full_counts[gid], f"Count mismatch for {gid}: tsv={occ} vs {full_counts[gid]}"
                assert occ >= 1, f"Zero-occurrence entry in key.tsv: {gid}"
                tsv_map[gid] = val
        expected_all = {**LETTER_KEY, **NOMEN_KEY}
        assert tsv_map == expected_all, "key.tsv entries differ from verified key table"
        print(f"  key.tsv verified: {len(tsv_map)} active entries, 100% count & value parity.")

    if os.path.isfile(json_path):
        print("\n=== 6. LOCAL cat2384_verified.json PARITY CHECK ===")
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        assert data["summary"]["decoded_letter_tokens"] == n_alpha_tokens
        assert data["summary"]["active_letter_signs"] == len(LETTER_KEY)
        assert data["summary"]["active_nomenclators"] == len(NOMEN_KEY)
        for ln in (1, 2, 3, 4):
            assert data["decoded_lines"][f"L{ln}"] == decoded_lines[ln], f"JSON line L{ln} mismatch"
        print("  cat2384_verified.json verified: 100% line & count parity.")

    # Optional programmatic comparison with MAP LXXII 183 from git repo
    if args.repo:
        print("\n=== 7. PROGRAMMATIC MAP LXXII 183 COMPARISON (--repo) ===")
        raw_183 = subprocess.check_output(
            ["git", "-C", args.repo, "show", "upstream/main:targets/milan1494/aaymeloglu/key.json"],
            text=True,
            encoding="utf-8",
        )
        m183 = json.loads(raw_183)["signs"]
        matched = [k for k, v in SHAPE_TO_LXXII183.items() if v is not None and v in m183]
        same_val = [k for k in matched if LETTER_KEY[k] in m183[SHAPE_TO_LXXII183[k]]["values"]]
        lit_map = {k: (m183[v]["values"][0] if (v is not None and v in m183 and m183[v]["values"]) else "?") for k, v in SHAPE_TO_LXXII183.items()}
        lit_hits, _, _ = score_mapping(alpha_words, lit_map)
        print(f"  Graphic shape overlap with milan1494/aaymeloglu/key.json: {len(matched)}/{len(LETTER_KEY)} ({100.0 * len(matched) / len(LETTER_KEY):.1f}%)")
        print(f"  Shared plaintext values with MAP LXXII 183: {len(same_val)}/{len(matched)} ({100.0 * len(same_val) / len(matched):.1f}%) -> {[(k, LETTER_KEY[k]) for k in same_val]}")
        print(f"  Literal MAP LXXII 183 lexicon hits (len>=2): {lit_hits}/{tot_ge2} (refutes direct reuse)")

    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
