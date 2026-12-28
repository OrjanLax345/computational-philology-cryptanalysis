#!/usr/bin/env python3
"""Read-only verification script for Catalogue #13088 (Sobieski to Marie-Casimire, 1683-1684).

Pure Python standard library; performs zero disk writes.
Exits 0 both in-place (verifying all sibling packet files and byte-identical inline TSV
blocks in ISSUE_DRAFT_cat13088.md) and standalone when copied to an empty directory.
"""

from collections import Counter
import json
import math
import os
import re
import sys

PASSAGES = {
    "1683-10-15": [134, 138, 139],
    "1683-11-19": [
        134, 139, 50, 39, 85, 30, 60, 32, 16, 38, 14,
        82, 57, 37, 16, 39, 21, 14, 43, 30, 50, 37,
    ],
    "1684-09-04_A": [85, 14, 82, 44, 86, 14, 29, 74, 97, 100, 44, 43],
    "1684-09-04_B": [16, 38, 44, 86, 12, 72, 69, 19, 21, 34],
}

CAT13088_IDS = ("1683-11-19", "1684-09-04_A", "1684-09-04_B")

KEY = {
    12: "o",
    14: "e",
    16: "s",
    19: "i",
    21: "n",
    29: "c",
    34: "e",
    38: "t",
    43: "l",
    44: "a",
    69: "t",
    72: "s",
    74: "h",
    82: "m",
    85: "l",
    86: "r",
    97: "NULL",
    100: "NULL",
}


def decode_tokens(tokens, key):
    out = []
    decoded_or_null = 0
    for code in tokens:
        if code in key:
            decoded_or_null += 1
            if key[code] != "NULL":
                out.append(key[code])
        else:
            out.append(f"[{code}]")
    return "".join(out), decoded_or_null


def hyper_ge(N, K, n, k_min):
    tot = math.comb(N, n)
    return sum(
        math.comb(K, k) * math.comb(N - K, n - k)
        for k in range(k_min, min(K, n) + 1)
    ) / tot


def verify_embedded():
    # 1. Token counts and active-key hygiene
    all_counts = Counter()
    cat_counts = Counter()
    for pid, toks in PASSAGES.items():
        for t in toks:
            all_counts[t] += 1
            if pid in CAT13088_IDS:
                cat_counts[t] += 1

    assert len(PASSAGES["1683-10-15"]) == 3
    assert len(PASSAGES["1683-11-19"]) == 22
    assert len(PASSAGES["1684-09-04_A"]) == 12
    assert len(PASSAGES["1684-09-04_B"]) == 10
    assert sum(cat_counts.values()) == 44
    assert sum(all_counts.values()) == 47

    # Zero 0-occurrence entries in KEY
    zero_occ = [c for c in KEY if cat_counts[c] == 0]
    assert not zero_occ, f"Zero-occurrence key entries: {zero_occ}"

    ge2 = sorted(c for c in KEY if cat_counts[c] >= 2)
    singletons = sorted(c for c in KEY if cat_counts[c] == 1)
    assert len(KEY) == 18
    assert len(ge2) == 9 and len(singletons) == 9

    # 2. Exact decode checks
    dec_a, cnt_a = decode_tokens(PASSAGES["1684-09-04_A"], KEY)
    dec_b, cnt_b = decode_tokens(PASSAGES["1684-09-04_B"], KEY)
    dec_1683, cnt_1683 = decode_tokens(PASSAGES["1683-11-19"], KEY)
    dec_sib, cnt_sib = decode_tokens(PASSAGES["1683-10-15"], KEY)

    assert dec_a == "lemarechal" and cnt_a == 12
    assert dec_b == "starostine" and cnt_b == 10
    assert dec_1683 == "[134][139][50][39]l[30][60][32]stem[57][37]s[39]nel[30][50][37]"
    assert cnt_1683 == 9
    assert dec_sib == "[134][138][139]" and cnt_sib == 0

    # Also check 1-null alternative for 1684-09-04_A ("le mareschal")
    alt_key = dict(KEY)
    alt_key.update({29: "s", 74: "c", 97: "h", 100: "NULL"})
    dec_a_alt, cnt_a_alt = decode_tokens(PASSAGES["1684-09-04_A"], alt_key)
    assert dec_a_alt == "lemareschal" and cnt_a_alt == 12

    # 3. Statistical checks (overlap & null-band separation)
    alpha_1684 = {t for t in PASSAGES["1684-09-04_A"] + PASSAGES["1684-09-04_B"] if t <= 90}
    alpha_1683 = {t for t in PASSAGES["1683-11-19"] if t <= 90}
    overlap = sorted(alpha_1684 & alpha_1683)
    assert overlap == [14, 16, 21, 38, 43, 82, 85]
    p_ov = hyper_ge(80, len(alpha_1684), len(alpha_1683), len(overlap))
    assert abs(p_ov - 0.005413) < 1e-5
    p_ov_100 = hyper_ge(100, len(alpha_1684), len(alpha_1683), len(overlap))
    assert abs(p_ov_100 - 0.001299) < 1e-5

    all_alpha = sorted(alpha_1684 | alpha_1683)
    assert len(all_alpha) == 23 and min(all_alpha) == 12 and max(all_alpha) == 86
    p_band = math.comb(80, 23) / math.comb(100, 23)
    assert abs(p_band - 0.002747) < 1e-5

    # 4. Deterministic refutation of the 23 Dec 2026 tentative 1683 guess
    b20 = PASSAGES["1683-11-19"][2:]
    # Alignment 1: "honnestementseneloin" (20 chars)
    guess1 = "honnestementseneloin"
    assert len(guess1) == len(b20)
    internal_conflicts_1 = 0
    seen = {}
    for tok, ch in zip(b20, guess1):
        if tok in seen and seen[tok] != ch:
            internal_conflicts_1 += 1
        seen[tok] = ch
    assert internal_conflicts_1 == 6

    # Alignment 2 (shifted by 1 to match stem): "?honnestemen" + "seneloin"
    guess2 = "ihonnestemenseneloin"
    seen2 = {}
    internal_conflicts_2 = 0
    for tok, ch in zip(b20, guess2):
        if tok in seen2 and seen2[tok] != ch:
            internal_conflicts_2 += 1
        seen2[tok] = ch
    assert internal_conflicts_2 >= 2  # violates 39 (h vs e) and 30 (n vs o)

    return all_counts, cat_counts


def check_text_hygiene(raw_bytes, filename):
    assert b"\r" not in raw_bytes, f"CR found in {filename}"
    text = raw_bytes.decode("utf-8")
    for ch in text:
        code = ord(ch)
        if code < 32 and ch not in ("\n", "\t"):
            raise AssertionError(f"ASCII control char {code} in {filename}")
    if filename.endswith((".md", ".json")):
        assert not re.search(r"\bproof\b", text, re.I), f"Disallowed word 'proof' in {filename}"
        assert "C:\\Users" not in text and "C:/Users" not in text, f"Local path leaked in {filename}"


def verify_packet_files(base_dir, all_counts, cat_counts):
    req = [
        "key.tsv",
        "tokens.tsv",
        "cat13088_verified.json",
        "ISSUE_DRAFT_cat13088.md",
        "REPORT_cat13088.md",
        "LICENSE",
    ]
    present = [f for f in req if os.path.isfile(os.path.join(base_dir, f))]
    if not present:
        print("Standalone mode (no sibling packet files): all embedded checks passed.")
        return

    missing = [f for f in req if f not in present]
    assert not missing, f"Incomplete packet directory, missing: {missing}"

    raw = {}
    for fname in req:
        with open(os.path.join(base_dir, fname), "rb") as fh:
            raw[fname] = fh.read()
        check_text_hygiene(raw[fname], fname)

    # Parse key.tsv and check bijectivity / zero conflicts / exact counts
    key_lines = raw["key.tsv"].decode("utf-8").splitlines()
    assert key_lines[0].startswith("code\tvalue\tkind\t")
    parsed_key = {}
    for line in key_lines[1:]:
        parts = line.split("\t")
        code = int(parts[0])
        val = parts[1]
        c_all = int(parts[3])
        c_cat = int(parts[4])
        assert code not in parsed_key, f"Duplicate code in key.tsv: {code}"
        parsed_key[code] = val
        assert c_all == all_counts[code] and c_cat == cat_counts[code]
        assert c_cat >= 1
    assert parsed_key == KEY

    # Parse tokens.tsv and verify exact token stream and decodes
    tok_lines = raw["tokens.tsv"].decode("utf-8").splitlines()
    assert tok_lines[0] == "passage_id\tpos\tcode\tdecoded\tkind\tstatus"
    reconstructed = {}
    for line in tok_lines[1:]:
        pid, pos, code_s, dec_disp, kind, status = line.split("\t")
        code = int(code_s)
        reconstructed.setdefault(pid, []).append(code)
        if code in KEY:
            expected_disp = "[NULL]" if KEY[code] == "NULL" else KEY[code]
            assert dec_disp == expected_disp
        else:
            assert dec_disp == f"[{code}]" and status == "unread"
    assert reconstructed == PASSAGES

    # Assert exact byte-identical parity of inline <details> TSV blocks in ISSUE_DRAFT_cat13088.md
    issue_text = raw["ISSUE_DRAFT_cat13088.md"].decode("utf-8")
    tsv_blocks = re.findall(r"```tsv\n(.*?)\n```", issue_text, flags=re.S)
    assert len(tsv_blocks) == 2, f"Expected 2 inline TSV blocks, found {len(tsv_blocks)}"
    assert (tsv_blocks[0] + "\n").encode("utf-8") == raw["key.tsv"], "key.tsv inline parity mismatch"
    assert (tsv_blocks[1] + "\n").encode("utf-8") == raw["tokens.tsv"], "tokens.tsv inline parity mismatch"

    # Verify cat13088_verified.json parity
    vjson = json.loads(raw["cat13088_verified.json"].decode("utf-8"))
    assert vjson["catalogue_id"] == 13088
    assert vjson["key_hygiene"]["active_entries"] == 18
    assert vjson["key_hygiene"]["zero_occurrence_entries"] == 0
    assert vjson["key_hygiene"]["attested_ge_2x"] == 9
    assert vjson["key_hygiene"]["singletons_1x"] == 9
    assert vjson["key_hygiene"]["conflicting_assignments"] == 0
    assert vjson["token_totals"]["cat13088_total_tokens"] == 44
    assert vjson["token_totals"]["cat13088_decoded_or_null_tokens"] == 31
    assert vjson["token_totals"]["cat13088_unread_tokens"] == 13
    assert vjson["token_totals"]["all_three_letters_decoded_or_null_tokens"] == 31
    assert vjson["token_totals"]["all_three_letters_unread_tokens"] == 16
    assert vjson["token_totals"]["all_three_letters_total_tokens"] == 47
    assert abs(vjson["statistics"]["hypergeometric_p_on_1_to_100"] - 0.001299) < 1e-5
    assert abs(vjson["statistics"]["hypergeometric_p_on_11_to_90"] - 0.005413) < 1e-5

    # Verify LICENSE attribution and archival scan exclusion
    lic = raw["LICENSE"].decode("utf-8")
    assert "Vincent Johansson, assisted by Google Gemini (via Google Antigravity)" in lic
    assert "EXPRESSLY EXCLUDES" in lic

    print("In-place mode: all packet files, counts, hygiene, and inline TSV byte-parity checks passed.")


def main():
    all_counts, cat_counts = verify_embedded()
    base_dir = os.path.dirname(os.path.abspath(__file__))
    verify_packet_files(base_dir, all_counts, cat_counts)


if __name__ == "__main__":
    main()
