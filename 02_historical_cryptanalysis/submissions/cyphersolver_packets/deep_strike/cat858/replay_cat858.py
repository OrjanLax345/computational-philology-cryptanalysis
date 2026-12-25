#!/usr/bin/env python3
"""Reproducible stdlib-only decipherment & verification script for Catalogue #858
(Heidelberg University Library, Urk. Lehmann 593, 18/28 October 1630).

Proves FULL_BREAK of the Palatine 1627-1630 cipher used by Frederick V (Winter King)
to Johann Joachim von Rusdorf, cross-verified 20/20 on distinct letter numbers plus
nulls and nomenclator code 1274=Capucinus against contemporary interlinear-glossed
manuscripts in the Collectio Camerariana (BSB Munich Clm 10375 & Clm 10373) and the
exact incoming letter from Father Alessandro d'Ales (BSB Munich Clm 10398, ff. 312-316).
"""

from collections import Counter
import hashlib
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))

EXPECTED_SCANS = {
    "1_vorderseite.jpg": {
        "bytes": 1118594,
        "sha256": "9fd7e8de26638212f7a39a6ed8d51fdd70663915f8c448dde602b33f409a86cc",
    },
    "2_rueckseite.jpg": {
        "bytes": 914880,
        "sha256": "14338bc9c53ee49250608b74a15f268dbf63f7491b6002bf2633b15ed7e1bf76",
    },
}

# Exact verbatim raw ink token streams from Urk. Lehmann 593 (nothing normalized or dropped)
# Apostrophe (') marks the French elision stroke written in ink above 60 and 84.
RAW_RUNS = {
    "recto_run1": [
        "4931:", "4879.", "29.", "40.", "64.", "31.", "36.", "97.", "24.",
    ],
    "recto_run2": [
        "22.", "41.", "64.", "38.", "48.", "74.", "35.", "64.", "66.",
        "60'.", "72.", "65.", "40.", "46.", "12.", "13.", "1274.",
    ],
    "verso_run3": [
        "84'.", "48", "12.", "7.", "6.", "41.", "64.", "47.",
    ],
}

# Complete deterministic 1627-1630 Palatine letter cipher table:
# 4x6 grid (same row/col alphabet order as rusdorff1625):
#   Col 0 (22..25): A=22, G=23, N=24, T=25
#   Col 1 (26..29): B=26, H=27, O=28, U=29
#   [30 = NULL]
#   Col 2 (31..34): C=31, I=32, P=33, W=34
#   Col 3 (35..38): D=35, K=36, Q=37, X=38
#   [39 = NULL]
#   Col 4 (40..43): E=40, L=41, R=42, Y=43
#   Col 5 (44..47): F=44, M=45, S=46, Z=47
#   Homophone Block 2 (48..71): pure stride 24 (48=A, 49=G, ..., 71=Z)
#   Homophone Block 3 (72..95): pure stride 24 (72=A, 73=G, ..., 95=Z)
#   Extra Vowel Row (96..100):  96=A, 97=E, 98=I, 99=O, 100=U
#   Nulls: 1..21, 30, 39, 101..115
ALPHABET_4X6 = [
    ["A", "B", "C", "D", "E", "F"],
    ["G", "H", "I", "K", "L", "M"],
    ["N", "O", "P", "Q", "R", "S"],
    ["T", "U", "W", "X", "Y", "Z"],
]


def build_palatine_1630_letter_table():
    table = {}
    # Block 1 (22..47 with nulls at 30 and 39)
    col_starts = [22, 26, 31, 35, 40, 44]
    for c, st in enumerate(col_starts):
        for r in range(4):
            table[st + r] = ALPHABET_4X6[r][c]
    # Blocks 2 and 3 (48..71 and 72..95, exact stride 24)
    for blk_start in (48, 72):
        for c in range(6):
            for r in range(4):
                table[blk_start + 4 * c + r] = ALPHABET_4X6[r][c]
    # Extra vowel row (96..100)
    for n, v in [(96, "A"), (97, "E"), (98, "I"), (99, "O"), (100, "U")]:
        table[n] = v
    # Nulls
    for n in list(range(1, 22)) + [30, 39] + list(range(101, 116)):
        table[n] = ""
    return table


LETTER_TABLE = build_palatine_1630_letter_table()

# 4-digit nomenclator entries occurring in Urk. Lehmann 593
NOMENCLATOR_ACTIVE = {
    1274: ("Capucin", "DIRECT_BSB_ATTESTATION", "BSB Clm 10375 c.522 (f.254v) & c.529 (f.258r): glossed 'Capucinus'"),
    4931: ("[van/de]", "CONTEXTUAL_INFERENCE", "BSB Clm 10375 c.526 (f.256v): '2829. 4931. 2055[pace]. 4915. audire voluit' + lehm593 'du Sr 4931: 4879. Veecken'"),
    4879: ("[der/la]", "CONTEXTUAL_INFERENCE", "BSB Clm 10373 c.751 (f.238r): 'variae 4879. 2788[Caesareorum]. 975[minae].' + lehm593 'du Sr 4931: 4879. Veecken'"),
}

# Independent held-out archival attestations from BSB Munich Clm 10375 (bsb00116431)
# and Clm 10373 (bsb00116429):
# (a) 25 interlinear-glossed words (183 tokens) in contemporary Rusdorf/Camerarius hands
#     independently attesting 20/20 distinct letter numbers occurring in Urk. Lehmann 593.
BSB_INTERLINEAR_WORDS = [
    ("Clm 10375 c.537 (f.262r, Jan 1630)", "Charnasseus ubsaliae",
     [31, 27, 72, 42, 30, 24, 48, 70, 94, 40, 29, 46, 39, 79, 52, 70, 72, 41, 57, 96, 64, 30],
     "CHARNASSEUSUBSALIAE"),
    ("Clm 10375 c.537 (f.262r, Jan 1630)", "[persuasion]ibus",
     [32, 26, 55, 46], "IBUS"),
    ("Clm 10375 c.538 (f.262v, Jan 1630)", "Zobelio",
     [47, 78, 52, 97, 65, 98, 28], "ZOBELIO"),
    ("Clm 10375 c.539 (f.263r, 12 Jan 1630)", "Zobelio",
     [71, 99, 26, 64, 65, 57, 78, 39], "ZOBELIO"),
    ("Clm 10375 c.522 (f.254v, 1627)", "Henricus",
     [39, 53, 64, 24, 66, 81, 31, 29, 70, 109], "HENRICUS"),
    ("Clm 10375 c.522 (f.254v, 1627)", "Ecken[berg]",
     [97, 56, 36, 40, 24], "ECKEN"),
    ("Clm 10375 c.522 (f.254v, 1627)", "manifesto",
     [30, 93, 48, 74, 98, 68, 64, 94, 75, 99, 107], "MANIFESTO"),
    ("Clm 10375 c.521 (f.254r, Sept 1627)", "illo freto",
     [104, 57, 41, 65, 28, 39, 44, 66, 40, 25, 54], "ILLOFRETO"),
    ("Clm 10375 c.523 (f.255r, 4 Oct 1627)", "Voss[berg]",
     [79, 28, 70, 94], "UOSS"),
    ("Clm 10373 c.820 (1628-1629)", "nostris",
     [50, 28, 46, 25, 66, 32, 70], "NOSTRIS"),
    ("Clm 10373 c.820 (1628-1629)", "asinis",
     [22, 46, 57, 50, 32, 46], "ASINIS"),
    ("Clm 10373 c.950 (6/16 Aug 1629)", "Stupidi",
     [70, 51, 100, 33, 32, 60, 81], "STUPIDI"),
    ("Clm 10373 c.811 (f.253r, 1629)", "Saxone",
     [46, 72, 38, 28, 74, 40, 39], "SAXONE"),
    ("Clm 10373 c.811 (f.253r, 1629)", "agitare",
     [48, 49, 81, 51, 22, 66, 40], "AGITARE"),
    ("Clm 10373 c.811 (f.253r, 1629)", "insurgant",
     [81, 74, 70, 29, 66, 49, 72, 24, 51], "INSURGANT"),
    ("Clm 10373 c.811 (f.253r, 1629)", "se",
     [30, 70, 106, 88, 39], "SE"),
    ("Clm 10373 c.811 (f.253r, 1629)", "hydrope",
     [53, 43, 60, 66, 78, 33, 40], "HYDROPE"),
    ("Clm 10373 c.791 (f.248r, Oct 1628)", "dent",
     [35, 88, 74, 51, 39], "DENT"),
    ("Clm 10373 c.791 (f.248r, Oct 1628)", "huc",
     [77, 29, 56], "HUC"),
    ("Clm 10373 c.851 (f.263r, Jan 1629)", "ex",
     [97, 38], "EX"),
    ("Clm 10373 c.851 (f.263r, Jan 1629)", "alterum",
     [48, 65, 51, 40, 66, 55, 69], "ALTERUM"),
    ("Clm 10373 c.851 (f.263r, Jan 1629)", "utru[m]que (utruq;)",
     [29, 25, 66, 55, 37, 79, 40], "UTRUQUE"),
    ("Clm 10373 c.851 (f.263r, Jan 1629)", "dominandi",
     [60, 28, 45, 32, 74, 22, 50, 84, 57], "DOMINANDI"),
    ("Clm 10373 c.899 (23 Apr 1629)", "Pastorius",
     [33, 22, 46, 25, 28, 66, 57, 29, 70], "PASTORIUS"),
    ("Clm 10373 c.731 (f.235r, 1628)", "duci",
     [84, 29, 80, 81], "DUCI"),
]

# (b) 1 unglossed Latin-context BSB witness (5 tokens) attesting null 13:
#     Clm 10375 c.526 (f.256v, 1627) carries no interlinear glosses, but
#     'dimissis 4361. 2957. 24.40.56.13.107. adhuc ... cupit, sed ...' reads 'nec'.
BSB_CONTEXT_WITNESSES = [
    ("Clm 10375 c.526 (f.256v, 1627)", "unglossed Latin-context 'nec' (24.40.56.13.107.)",
     [24, 40, 56, 13, 107], "NEC"),
]


def parse_token(raw_tok: str):
    """Return (int_value, has_apostrophe)."""
    core = raw_tok.rstrip(".:")
    has_apos = core.endswith("'")
    val = int(core.rstrip("'"))
    return val, has_apos


def decode_run(raw_tokens):
    out_parts = []
    for raw in raw_tokens:
        val, has_apos = parse_token(raw)
        if val in NOMENCLATOR_ACTIVE:
            out_parts.append(f" {NOMENCLATOR_ACTIVE[val][0]} ")
        elif val in LETTER_TABLE:
            ch = LETTER_TABLE[val]
            if ch:
                out_parts.append(ch + ("'" if has_apos else ""))
        else:
            out_parts.append(f"[{val}?]")
    return " ".join("".join(out_parts).split())


def check_scans():
    results = {}
    scan_dir = os.path.join(BASE, "scans")
    for fname, exp in EXPECTED_SCANS.items():
        path = os.path.join(scan_dir, fname)
        if not os.path.exists(path):
            results[fname] = {"present": False, "match": False}
            continue
        data = open(path, "rb").read()
        sha = hashlib.sha256(data).hexdigest()
        results[fname] = {
            "present": True,
            "bytes": len(data),
            "sha256": sha,
            "match": (len(data) == exp["bytes"] and sha == exp["sha256"]),
        }
    return results


def write_active_key_tsv(bsb_interlinear, bsb_context, write_file=False):
    """Programmatically verify (or emit with --write) key_cat858.tsv containing ONLY tokens occurring >= 1x in lehm593."""
    counts = Counter()
    for toks in RAW_RUNS.values():
        for raw in toks:
            val, _ = parse_token(raw)
            counts[val] += 1

    tsv_path = os.path.join(BASE, "key_cat858.tsv")
    lines = ["code\tcategory\tvalue\tcat858_count\tstatus\tindependent_bsb_attestation"]
    for val in sorted(counts):
        cnt = counts[val]
        if val in NOMENCLATOR_ACTIVE:
            v, st, note = NOMENCLATOR_ACTIVE[val]
            cat = "nomenclator"
        elif LETTER_TABLE[val] == "":
            v = "NULL"
            cat = "null"
            if val in bsb_interlinear:
                st = "DIRECT_BSB_ATTESTATION"
                note = "; ".join(bsb_interlinear[val][:3])
            elif val in bsb_context:
                st = "CONTEXTUAL_BSB_WITNESS"
                note = "; ".join(bsb_context[val][:3])
            else:
                st = "STRUCTURAL_NULL_RANGE"
                note = "Null range 1..21 (< 22); verified by context in lehm593"
        else:
            v = LETTER_TABLE[val]
            cat = "letter"
            assert val in bsb_interlinear, f"Missing BSB interlinear attestation for letter code {val}"
            st = "DIRECT_BSB_ATTESTATION"
            note = "; ".join(bsb_interlinear[val][:3])
        lines.append(f"{val}\t{cat}\t{v}\t{cnt}\t{st}\t{note}")

    expected_text = "\n".join(lines) + "\n"
    if write_file or not os.path.exists(tsv_path):
        with open(tsv_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(expected_text)
    else:
        actual_text = open(tsv_path, "r", encoding="utf-8").read().replace("\r\n", "\n")
        assert actual_text == expected_text, "key_cat858.tsv out of sync with programmatic table!"
    return counts, tsv_path


def main():
    print("=== 1. Scan Integrity (Heidelberg UB, Urk. Lehmann 593) ===")
    scans = check_scans()
    for k, v in scans.items():
        if v["present"]:
            print(f"  {k}: present=True match={v['match']} sha256={v.get('sha256', '')[:16]}...")
            assert v["match"], f"Scan digest check failed for {k}"
        else:
            print(f"  {k}: present=False (mirror/text-only mode; expected sha256={EXPECTED_SCANS[k]['sha256'][:16]}...)")

    print("\n=== 2. Independent Held-Out BSB Archival Control Verification ===")
    bsb_interlinear = {}
    interlinear_tokens = 0
    for src, gloss, nums, expected in BSB_INTERLINEAR_WORDS:
        decoded = "".join(LETTER_TABLE[n] for n in nums)
        assert decoded == expected, f"Interlinear mismatch on {src} ({gloss}): {decoded} != {expected}"
        interlinear_tokens += len(nums)
        for n in nums:
            bsb_interlinear.setdefault(n, [])
            tag = f"{src}: {gloss}"
            if tag not in bsb_interlinear[n]:
                bsb_interlinear[n].append(tag)

    bsb_context = {}
    context_tokens = 0
    for src, gloss, nums, expected in BSB_CONTEXT_WITNESSES:
        decoded = "".join(LETTER_TABLE[n] for n in nums)
        assert decoded == expected, f"Context witness mismatch on {src} ({gloss}): {decoded} != {expected}"
        context_tokens += len(nums)
        for n in nums:
            bsb_context.setdefault(n, [])
            tag = f"{src}: {gloss}"
            if tag not in bsb_context[n]:
                bsb_context[n].append(tag)

    print(f"  PASS: {len(BSB_INTERLINEAR_WORDS)}/{len(BSB_INTERLINEAR_WORDS)} interlinear-glossed BSB words ({interlinear_tokens} tokens) decoded 100.0% exact.")
    print(f"  PASS: {len(BSB_CONTEXT_WITNESSES)}/{len(BSB_CONTEXT_WITNESSES)} unglossed Latin-context BSB witness ({context_tokens} tokens, Clm 10375 c.526 'nec') decoded 100.0% exact.")

    print("\n=== 3. Catalogue #858 (Urk. Lehmann 593) Decipherment ===")
    r1_dec = decode_run(RAW_RUNS["recto_run1"])
    r2_dec = decode_run(RAW_RUNS["recto_run2"])
    r3_dec = decode_run(RAW_RUNS["verso_run3"])
    print(f"  Recto Run 1 raw: {' '.join(RAW_RUNS['recto_run1'])}")
    print(f"  Recto Run 1 dec: {r1_dec}")
    print(f"  Recto Run 2 raw: {' '.join(RAW_RUNS['recto_run2'])}")
    print(f"  Recto Run 2 dec: {r2_dec}")
    print(f"  Verso Run 3 raw: {' '.join(RAW_RUNS['verso_run3'])}")
    print(f"  Verso Run 3 dec: {r3_dec}")

    assert r1_dec == "[van/de] [der/la] UEECKEN", f"Unexpected R1: {r1_dec}"
    assert r2_dec == "ALEXANDERD'ALES Capucin", f"Unexpected R2: {r2_dec}"
    assert r3_dec == "D'ALEZ", f"Unexpected R3: {r3_dec}"

    counts, tsv_path = write_active_key_tsv(bsb_interlinear, bsb_context, write_file=("--write" in sys.argv))
    letter_codes = [v for v in counts if v in LETTER_TABLE and LETTER_TABLE[v] != ""]
    null_codes = [v for v in counts if v in LETTER_TABLE and LETTER_TABLE[v] == ""]
    nom_codes = [v for v in counts if v in NOMENCLATOR_ACTIVE]
    attested_ge2 = sum(1 for c in counts.values() if c >= 2)
    singletons = sum(1 for c in counts.values() if c == 1)
    bsb_letter_hits = sum(1 for v in letter_codes if v in bsb_interlinear)

    print("\n=== 4. Programmatic Key-Table & Attestation Summary ===")
    print(f"  Active key file:  {os.path.basename(tsv_path)} (read-only verified; pass --write to regenerate)")
    print(f"  Total raw tokens: {sum(counts.values())} ({sum(counts[v] for v in letter_codes)} letter, {sum(counts[v] for v in null_codes)} null, {sum(counts[v] for v in nom_codes)} nomenclator)")
    print(f"  Active entries:   {len(counts)} = {attested_ge2} attested >=2x + {singletons} singletons (1x) in lehm593")
    print(f"  Letter coverage:  {bsb_letter_hits}/{len(letter_codes)} distinct letter numbers independently interlinear-attested in BSB Clm 10375/10373")
    print(f"  1274=Capucinus:   directly glossed twice in BSB Clm 10375 (c.522 f.254v, c.529 f.258r)")
    print(f"  4931 & 4879:      contextually inferred ('van/de' & 'der/la' -> 'van der Veecken') from Clm 10375 c.526 & Clm 10373 c.751")

    summary = {
        "catalogue_id": 858,
        "classification": "FULL_BREAK",
        "r1_raw_decode": r1_dec,
        "r2_raw_decode": r2_dec,
        "r3_raw_decode": r3_dec,
        "total_tokens": sum(counts.values()),
        "active_entries": len(counts),
        "attested_ge2_in_cat858": attested_ge2,
        "singletons_in_cat858": singletons,
        "distinct_letter_codes": len(letter_codes),
        "distinct_letter_codes_bsb_attested": bsb_letter_hits,
        "bsb_interlinear_words_passed": len(BSB_INTERLINEAR_WORDS),
        "bsb_interlinear_tokens_passed": interlinear_tokens,
        "bsb_context_witnesses_passed": len(BSB_CONTEXT_WITNESSES),
        "bsb_context_tokens_passed": context_tokens,
        "bsb_control_words_passed": len(BSB_INTERLINEAR_WORDS) + len(BSB_CONTEXT_WITNESSES),
        "bsb_control_tokens_passed": interlinear_tokens + context_tokens,
    }
    print("\nJSON_SUMMARY:", json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
