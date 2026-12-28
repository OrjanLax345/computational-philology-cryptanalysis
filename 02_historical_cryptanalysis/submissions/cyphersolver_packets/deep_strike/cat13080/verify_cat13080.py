"""Standalone read-only verifier for Cat #13080 (Cornelis Moeringh -> Gaspar Fagel, 1680/1681-1684).

Runs cleanly with `python -B` BOTH:
  1. In-place inside the packet directory (validating key.tsv, tokens.tsv, cat13080_verified.json,
     and exact byte-for-byte parity of the inline <details> TSV blocks in ISSUE_DRAFT_cat13080.md), AND
  2. Copied alone into an empty temporary directory (pure stdlib, zero external files, never writes to disk).
"""
import json
import os
import re
import sys
from collections import Counter

ALPHA = list("abcdefghiklmnopqrstuwxyz")
B1 = [9, 10, 11, 12, 13, 14]
B2 = [15, 16, 17, 18, 19, 26]
B3 = [27, 28, 29, 30, 31, 32]
B4 = [33, 34, 35, 36, 37, 38]

ALPHABETS = {
    20: B1 + B2 + B3 + B4,
    21: list(reversed(B1 + B2 + B3 + B4)),
    23: B3 + B4 + B1 + B2,
    24: B2 + B1 + B4 + B3,
    25: B4 + B3 + B2 + B1,
}
DEC_ALPHA = {sw: {num: ALPHA[i] for i, num in enumerate(seq)} for sw, seq in ALPHABETS.items()}

WORDS = {"39": "aen", "59": "connen", "61": "daer", "62": "dat", "63": "de", "64": "den", "67": "die", "74": "Edt", "76": "eenige", "80": "en", "82": "geen", "83": "gene", "85": "gemelte", "91": "heeft", "94": "het", "97": "hoogsten", "103": "in", "113": "met", "114": "min", "123": "niet", "132": "ontrent", "138": "sijn", "141": "selfs", "142": "selven", "145": "te", "149": "tot", "151": "van", "152": "van den", "156": "voor", "157": "voors.", "165": "wel", "205": "Envoye", "207": "Furst", "210": "Graeff", "215": "Heer", "235": "Resident", "244": "Stat", "265": "Keijser", "275": "Brandenburgh", "277": "Lunenburgh", "295": "Weser", "296": "Elve", "299": "Haer Ho: Mo:", "302": "Hollant", "346": "Raden", "350": "Sweden", "372": "Denemarcken", "373": "Coninck", "392": "Vranckrijck"}
WORDS = {int(k): v for k, v in WORDS.items()}

SIBLING_RUNS = [["355_0006L_a", 20, [97, 215, 275]], ["355_0006L_b", 20, [113, 392]], ["355_0006L_c", 20, [64, 215, 235, 20, 10, 31, 9, 27, 33]], ["355_0006R_a", 20, [138, 275]], ["355_0006R_b", 20, [207]], ["355_0006R_c", 20, [152, 215, 235, 157]], ["355_0019L", 20, [85, 210]], ["355_0025L_a", 20, [62, 64, 235, 151, 275]], ["355_0025L_b", 20, [103, 20, 11, 37, 14, 14, 13, 31]], ["355_0026R", 20, [372]], ["355_0028R", 20, [94, 83, 64, 215, 205, 157]], ["355_0034L_a", 20, [20, 34, 28, 13, 15, 13, 27, 12, 21, 34, 138, 74, 61, 37, 10]], ["355_0034L_b", 21, [62, 27, 34, 26, 37, 10, 15, 34, 18, 38, 16, 38, 14, 34, 25, 33, 19, 9, 13, 30, 37, 31, 37, 15, 156, 63, 19, 37, 26, 9, 123, 145, 114, 165, 14, 16, 19, 27, 37, 14, 16, 10, 36, 37, 59, 36, 19, 33, 27, 37, 15]], ["355_0098L", 20, [132, 63, 20, 33, 28, 19, 21, 28, 34, 26, 151, 295, 296]], ["355_0103R", 20, [215, 210, 151, 20, 10, 13, 31, 11, 9]], ["356_0022L", 20, [39, 64, 215, 205, 151, 350]], ["356_0022R_a", 20, [64, 373, 151, 372, 80, 76, 346]], ["356_0022R_b", 20, [265, 80, 138, 205]], ["356_0024R", 20, [39, 64, 157, 215, 205, 151, 277]], ["356_0102L", 20, [25, 35, 33, 19, 37, 31, 26, 30, 24, 37, 34, 25, 16, 15]], ["356_0120L", 20, [63, 244, 151, 25, 37, 32, 36, 24, 19, 33, 141]], ["356_0126L", 20, [299, 350, 25, 26, 33, 30, 37, 15, 151, 25, 28, 16, 31, 24, 38, 27, 19, 31, 33]]]

TARGET_RUNS = [["L1_355_0002L", [215, 210, 20, 9, 19, 13, 14, 21, 34, 28, 14], "Heer Graeff alefelt", "unglossed", 3, 3, 3], ["L2a_355_0101R", [39, 165, 85, 215], "aen wel gemelte Heer", "glossed_margin", 4, 4, 4], ["L2b_355_0101R", [64, 142], "den selven", "glossed_interlinear", 2, 2, 2], ["L2c_355_0101R", [149, 20, 35, 13, 27, 21, 34, 26], "tot wenen", "glossed_margin", 2, 2, 2], ["L2d_355_0101R", [103, 302], "in Hollant", "glossed_inline", 2, 2, 2], ["L2e_355_0102L", [139, 108], "[139] [108]", "unglossed", 2, 0, 0], ["L3_358_0064L", [62, 64, 373, 82, 25, 27, 37, 11, 20, 13, 33, 23, 31, 9, 91], "dat den Coninck geen geweten heeft", "unglossed", 6, 3, 6]]

EXPECTED_SIBLING_DECODES = {
    "355_0006L_a": "hoogsten Heer Brandenburgh",
    "355_0006L_b": "met Vranckrijck",
    "355_0006L_c": "den Heer Resident brant",
    "355_0006R_a": "sijn Brandenburgh",
    "355_0006R_b": "Furst",
    "355_0006R_c": "van den Heer Resident voors.",
    "355_0019L":   "gemelte Graeff",
    "355_0025L_a": "dat den Resident van Brandenburgh",
    "355_0025L_b": "in cyffer",
    "355_0026R":   "Denemarcken",
    "355_0028R":   "het gene den Heer Envoye voors.",
    "355_0034L_a": "uoegende sijn Edt daer by",
    "355_0034L_b": "dat menbyseparateartykelen voor de rest niet te min wel zorgezoude connen dragen",
    "355_0098L":   "ontrent de tollen van Weser Elve",
    "355_0103R":   "Heer Graeff van berca",
    "356_0022L":   "aen den Heer Envoye van Sweden",
    "356_0022R_a": "den Coninck van Denemarcken en eenige Raden",
    "356_0022R_b": "Keijser en sijn Envoye",
    "356_0024R":   "aen den voors. Heer Envoye van Lunenburgh",
    "356_0102L":   "carelskroon",
    "356_0120L":   "de Stat van emden selfs",
    "356_0126L":   "Haer Ho: Mo: Sweden saken van holsteyn",
}


def decode_tokens(tokens, init_sw=20):
    sw = init_sw
    out = []
    buf = []
    used = []
    for t in tokens:
        if t in (20, 21, 22, 23, 24, 25):
            sw = t
            used.append(f"SW:{t}")
        elif 9 <= t <= 38:
            buf.append(DEC_ALPHA[sw][t])
            used.append(f"A{sw}:{t}")
        else:
            if buf:
                out.append("".join(buf))
                buf = []
            if t in WORDS:
                out.append(WORDS[t])
                used.append(f"W:{t}")
            else:
                out.append(f"[{t}]")
    if buf:
        out.append("".join(buf))
    return " ".join(out), used


def verify_core():
    # 1. Verify bijectivity of all 5 alphabets
    for sw, seq in ALPHABETS.items():
        assert len(seq) == 24 and len(set(seq)) == 24, f"Alphabet {sw} not bijective"
        assert set(seq) == set(B1 + B2 + B3 + B4), f"Alphabet {sw} invalid number set"

    # 2. Verify all 22 clerk-glossed sibling runs (0 conflicts) and 43+3+3=49 word-table split
    sib_word_codes = set()
    for rid, init_sw, toks in SIBLING_RUNS:
        dec, _ = decode_tokens(toks, init_sw=init_sw)
        exp = EXPECTED_SIBLING_DECODES[rid]
        assert dec == exp, f"Sibling mismatch {rid}: {dec!r} != {exp!r}"
        sib_word_codes.update(t for t in toks if t >= 39)
    assert len(sib_word_codes) == 43, f"Expected 43 clerk-glossed sibling word codes, got {len(sib_word_codes)}"
    assert set(WORDS) - sib_word_codes == {67, 82, 91, 142, 149, 302}
    assert len(WORDS) == 49

    # 3. Verify all 7 target runs across the 3 target letters
    active_counts = Counter()
    total_toks = 0
    for rid, toks, exp, status, wc, ex_glossed, ex_full in TARGET_RUNS:
        dec, used = decode_tokens(toks, init_sw=20)
        assert dec == exp, f"Target mismatch {rid}: {dec!r} != {exp!r}"
        active_counts.update(used)
        total_toks += len(toks)

    assert total_toks == 44, f"Expected 44 target tokens, got {total_toks}"
    assert len(active_counts) == 34, f"Expected 34 active entries, got {len(active_counts)}"
    ge2 = sum(1 for c in active_counts.values() if c >= 2)
    s1 = sum(1 for c in active_counts.values() if c == 1)
    assert ge2 == 6 and s1 == 28, f"Unexpected attestation split: {ge2} >=2x + {s1} 1x"
    return active_counts


def verify_inplace(here, active_counts):
    key_path = os.path.join(here, "key.tsv")
    tok_path = os.path.join(here, "tokens.tsv")
    issue_path = os.path.join(here, "ISSUE_DRAFT_cat13080.md")
    json_path = os.path.join(here, "cat13080_verified.json")
    if not all(os.path.exists(p) for p in (key_path, tok_path, issue_path, json_path)):
        print("[standalone] Packet companion files absent; core verification passed.")
        return

    with open(key_path, "rb") as f:
        key_bytes = f.read()
    with open(tok_path, "rb") as f:
        tok_bytes = f.read()
    with open(issue_path, "rb") as f:
        issue_bytes = f.read()
    with open(json_path, "r", encoding="utf-8") as f:
        vjson = json.load(f)

    # Pure LF check
    for name, b in [("key.tsv", key_bytes), ("tokens.tsv", tok_bytes), ("ISSUE_DRAFT_cat13080.md", issue_bytes)]:
        assert b"\r" not in b, f"CR found in {name}"

    # Verify key.tsv has 0 zero-occurrence entries and matches active_counts exactly
    key_lines = key_bytes.decode("utf-8").splitlines()
    tsv_counts = {}
    for line in key_lines[1:]:
        cols = line.split("\t")
        kid, tcnt = cols[0], int(cols[4])
        assert tcnt >= 1, f"Zero-occurrence entry in key.tsv: {kid}"
        tsv_counts[kid] = tcnt
    assert tsv_counts == dict(active_counts), "key.tsv active counts mismatch"

    # Verify tokens.tsv row count
    tok_lines = tok_bytes.decode("utf-8").splitlines()
    assert len(tok_lines) - 1 == 44, f"Expected 44 token rows, got {len(tok_lines) - 1}"

    # Verify exact byte-parity of inline <details> TSV blocks in ISSUE_DRAFT_cat13080.md
    issue_text = issue_bytes.decode("utf-8")
    blocks = re.findall(r"```tsv\n(.*?)\n```", issue_text, re.S)
    assert len(blocks) == 2, f"Expected 2 inline TSV blocks in ISSUE_DRAFT_cat13080.md, got {len(blocks)}"
    assert (blocks[0] + "\n").encode("utf-8") == key_bytes, "key.tsv inline byte-parity FAILED"
    assert (blocks[1] + "\n").encode("utf-8") == tok_bytes, "tokens.tsv inline byte-parity FAILED"

    # Verify JSON summary parity
    assert vjson["counts"]["active_key_entries"] == 34
    assert vjson["counts"]["active_key_zero_occurrence"] == 0
    assert vjson["counts"]["sibling_conflicts"] == 0
    assert vjson["counts"]["full_word_table_entries"] == 49
    wt_split = vjson["counts"]["word_table_provenance_split"]
    assert wt_split["clerk_glossed_in_22_sibling_runs"] == 43
    assert wt_split["clerk_glossed_on_target_355_0101R_only"] == 3
    assert wt_split["deduced_from_unglossed_letters"] == 3
    for tr, jtr in zip(TARGET_RUNS, vjson["target_runs"]):
        assert jtr["run_id"] == tr[0]
        assert "exact_strict_sibling" not in jtr
        assert jtr["exact_strict_glossed"] == tr[5]
        assert jtr["exact_full_key"] == tr[6]
    assert "dbourdeau" in vjson["prior_work_credit"]["screening_draft"]
    print("[in-place] All packet files, zero-occurrence check, and exact inline TSV byte-parity PASSED.")


def main():
    active_counts = verify_core()
    here = os.path.dirname(os.path.abspath(__file__))
    verify_inplace(here, active_counts)
    print(f"OK: Cat #13080 verified (22/22 sibling runs 0 conflicts; 44 target tokens; 34 active entries = 6 >=2x + 28 singletons; 0 zero-occurrence).")


if __name__ == "__main__":
    main()
