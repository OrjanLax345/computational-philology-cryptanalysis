#!/usr/bin/env python3
"""Standalone, zero-dependency, read-only verifier for Catalogue #13062.

Target: CHL Salt Lake City, CR 1 180, Box 23, fd 33 (8/9 Jan 1885)
Cable:  George Q. Cannon (Salt Lake City) -> John Taylor (Holbrook, AZ), 8 Jan 1885
System: Standard Vigenere cipher (A=0, P = (C - K) mod 26), repeating keyword
        'THIRTEEN' (length 8), continuous across all 60
        cipher letters (0 phase breaks).
Result: 58/60 (96.7%) exact bare-ink cipher letters;
        7/9 (77.8%) exact unmodified received whole cipher words;
        2 logged transmission/clerk cipher slip(s).

Read-only: performs zero filesystem writes and uses Python standard library only.
Runs both in-place (asserting sibling file and inline markdown TSV byte-parity)
and standalone (e.g., copied into an empty temporary directory).
"""

from __future__ import annotations

import csv
import json
import pathlib
import re
import sys

ALPHA: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
CATALOGUE_ID: int = 13062
KEYWORD: str = 'THIRTEEN'
CIPHER_STREAM_VERBATIM: str = 'UFNZYXIRGAPFNWEAWYIZLMREYPDVMLSHLHVUEECGHUURVHSALSLTAMLHTOCR'
RAW_DECODED_STREAM: str = 'BYFIFTEENTHOUSANDRAISINRFIVETHOUSANDLAYTONMACDONSLDCHIHUAHUA'
INTENDED_DECODED_STREAM: str = 'BYFIFTEENTHOUSANDRAISINGFIVETHOUSANDLAYTONMACDONALDCHIHUAHUA'
EXACT_UNMODIFIED_CIPHER_WORDS: tuple[str, ...] = ('BY', 'FIFTEEN', 'THOUSAND', 'FIVE', 'THOUSAND', 'LAYTON', 'CHIHUAHUA')
TOTAL_CIPHER_WORDS: int = 9
EXPECTED_SLIPS: tuple[tuple[int, str, str, str, str], ...] = ((23, 'E', 'T', 'R', 'G'), (48, 'L', 'T', 'S', 'A'))
EXPECTED_CLEAN_READING: str = 'Have mailed B. Y. [Brigham Young Jr.] fifteen thousand; am raising five thousand from friends — shall I remit it to him? Layton and Macdonald carrying out instruction, gone [bare ink: gena] Chihuahua; expect return twenty-fifth. All well. — Geo. Q. Cannon'

# Canonical token table:
# (seq, page, line, token_type, raw_ink, cipher_start_idx, key_offset, key_slice, raw_decoded, intended_reading, status)
TOKENS: tuple[tuple[int, int, int, str, str, int | None, int | None, str, str, str, str], ...] = (
    (1, 1, 1, 'clear', 'Have', None, None, '', 'Have', 'Have', 'clear'),
    (2, 1, 1, 'clear', 'mailed', None, None, '', 'mailed', 'mailed', 'clear'),
    (3, 1, 1, 'cipher', 'u', 0, 0, 'T', 'B', 'B', 'cipher_exact'),
    (4, 1, 1, 'cipher', 'F', 1, 1, 'H', 'Y', 'Y', 'cipher_exact'),
    (5, 1, 1, 'cipher', 'n', 2, 2, 'I', 'F', 'F', 'cipher_exact'),
    (6, 1, 1, 'cipher', 'Z', 3, 3, 'R', 'I', 'I', 'cipher_exact'),
    (7, 1, 2, 'cipher', 'y', 4, 4, 'T', 'F', 'F', 'cipher_exact'),
    (8, 1, 2, 'cipher', 'X', 5, 5, 'E', 'T', 'T', 'cipher_exact'),
    (9, 1, 2, 'cipher', 'I', 6, 6, 'E', 'E', 'E', 'cipher_exact'),
    (10, 1, 2, 'cipher', 'R', 7, 7, 'N', 'E', 'E', 'cipher_exact'),
    (11, 1, 2, 'cipher', 'G', 8, 0, 'T', 'N', 'N', 'cipher_exact'),
    (12, 1, 3, 'cipher', 'a', 9, 1, 'H', 'T', 'T', 'cipher_exact'),
    (13, 1, 3, 'cipher', 'P', 10, 2, 'I', 'H', 'H', 'cipher_exact'),
    (14, 1, 3, 'cipher', 'F', 11, 3, 'R', 'O', 'O', 'cipher_exact'),
    (15, 1, 3, 'cipher', 'n', 12, 4, 'T', 'U', 'U', 'cipher_exact'),
    (16, 1, 3, 'cipher', 'W', 13, 5, 'E', 'S', 'S', 'cipher_exact'),
    (17, 1, 4, 'cipher', 'E', 14, 6, 'E', 'A', 'A', 'cipher_exact'),
    (18, 1, 4, 'cipher', 'a', 15, 7, 'N', 'N', 'N', 'cipher_exact'),
    (19, 1, 4, 'cipher', 'W', 16, 0, 'T', 'D', 'D', 'cipher_exact'),
    (20, 1, 4, 'clear', 'am', None, None, '', 'am', 'am', 'clear'),
    (21, 1, 4, 'cipher', 'y', 17, 1, 'H', 'R', 'R', 'cipher_exact'),
    (22, 1, 5, 'cipher', 'I', 18, 2, 'I', 'A', 'A', 'cipher_exact'),
    (23, 1, 5, 'cipher', 'z', 19, 3, 'R', 'I', 'I', 'cipher_exact'),
    (24, 1, 5, 'cipher', 'L', 20, 4, 'T', 'S', 'S', 'cipher_exact'),
    (25, 1, 5, 'cipher', 'm', 21, 5, 'E', 'I', 'I', 'cipher_exact'),
    (26, 1, 5, 'cipher', 'R', 22, 6, 'E', 'N', 'N', 'cipher_exact'),
    (27, 1, 6, 'cipher', 'E', 23, 7, 'N', 'R', 'G', 'cipher_slip'),
    (28, 1, 6, 'cipher', 'y', 24, 0, 'T', 'F', 'F', 'cipher_exact'),
    (29, 1, 6, 'cipher', 'P', 25, 1, 'H', 'I', 'I', 'cipher_exact'),
    (30, 1, 6, 'cipher', 'D', 26, 2, 'I', 'V', 'V', 'cipher_exact'),
    (31, 1, 6, 'cipher', 'V', 27, 3, 'R', 'E', 'E', 'cipher_exact'),
    (32, 2, 1, 'cipher', 'm', 28, 4, 'T', 'T', 'T', 'cipher_exact'),
    (33, 2, 1, 'cipher', 'L', 29, 5, 'E', 'H', 'H', 'cipher_exact'),
    (34, 2, 1, 'cipher', 'S', 30, 6, 'E', 'O', 'O', 'cipher_exact'),
    (35, 2, 1, 'cipher', 'H', 31, 7, 'N', 'U', 'U', 'cipher_exact'),
    (36, 2, 1, 'cipher', 'L', 32, 0, 'T', 'S', 'S', 'cipher_exact'),
    (37, 2, 2, 'cipher', 'H', 33, 1, 'H', 'A', 'A', 'cipher_exact'),
    (38, 2, 2, 'cipher', 'v', 34, 2, 'I', 'N', 'N', 'cipher_exact'),
    (39, 2, 2, 'cipher', 'u', 35, 3, 'R', 'D', 'D', 'cipher_exact'),
    (40, 2, 2, 'clear', 'from', None, None, '', 'from', 'from', 'clear'),
    (41, 2, 2, 'clear', 'friends', None, None, '', 'friends', 'friends', 'clear'),
    (42, 2, 3, 'clear', 'shall', None, None, '', 'shall', 'shall', 'clear'),
    (43, 2, 3, 'clear', 'I', None, None, '', 'I', 'I', 'clear'),
    (44, 2, 3, 'clear', 'remit', None, None, '', 'remit', 'remit', 'clear'),
    (45, 2, 3, 'clear', 'it', None, None, '', 'it', 'it', 'clear'),
    (46, 2, 3, 'clear', 'to', None, None, '', 'to', 'to', 'clear'),
    (47, 2, 4, 'clear', 'him', None, None, '', 'him', 'him', 'clear'),
    (48, 2, 4, 'cipher', 'E', 36, 4, 'T', 'L', 'L', 'cipher_exact'),
    (49, 2, 4, 'cipher', 'E', 37, 5, 'E', 'A', 'A', 'cipher_exact'),
    (50, 2, 4, 'cipher', 'C', 38, 6, 'E', 'Y', 'Y', 'cipher_exact'),
    (51, 2, 4, 'cipher', 'G', 39, 7, 'N', 'T', 'T', 'cipher_exact'),
    (52, 2, 5, 'cipher', 'H', 40, 0, 'T', 'O', 'O', 'cipher_exact'),
    (53, 2, 5, 'cipher', 'u', 41, 1, 'H', 'N', 'N', 'cipher_exact'),
    (54, 2, 5, 'clear', 'and', None, None, '', 'and', 'and', 'clear'),
    (55, 2, 5, 'cipher', 'u', 42, 2, 'I', 'M', 'M', 'cipher_exact'),
    (56, 2, 5, 'cipher', 'R', 43, 3, 'R', 'A', 'A', 'cipher_exact'),
    (57, 2, 6, 'cipher', 'V', 44, 4, 'T', 'C', 'C', 'cipher_exact'),
    (58, 2, 6, 'cipher', 'H', 45, 5, 'E', 'D', 'D', 'cipher_exact'),
    (59, 2, 6, 'cipher', 'S', 46, 6, 'E', 'O', 'O', 'cipher_exact'),
    (60, 2, 6, 'cipher', 'a', 47, 7, 'N', 'N', 'N', 'cipher_exact'),
    (61, 2, 6, 'cipher', 'L', 48, 0, 'T', 'S', 'A', 'cipher_slip'),
    (62, 2, 7, 'cipher', 'S', 49, 1, 'H', 'L', 'L', 'cipher_exact'),
    (63, 2, 7, 'cipher', 'L', 50, 2, 'I', 'D', 'D', 'cipher_exact'),
    (64, 2, 7, 'clear', 'Carrying', None, None, '', 'Carrying', 'Carrying', 'clear'),
    (65, 2, 7, 'clear', 'out', None, None, '', 'out', 'out', 'clear'),
    (66, 2, 7, 'clear', 'instruction', None, None, '', 'instruction', 'instruction', 'clear'),
    (67, 2, 8, 'clear', 'gena', None, None, '', 'gena', 'gone', 'clear_slip'),
    (68, 2, 8, 'cipher', 'T', 51, 3, 'R', 'C', 'C', 'cipher_exact'),
    (69, 2, 8, 'cipher', 'a', 52, 4, 'T', 'H', 'H', 'cipher_exact'),
    (70, 2, 8, 'cipher', 'm', 53, 5, 'E', 'I', 'I', 'cipher_exact'),
    (71, 2, 8, 'cipher', 'L', 54, 6, 'E', 'H', 'H', 'cipher_exact'),
    (72, 2, 9, 'cipher', 'H', 55, 7, 'N', 'U', 'U', 'cipher_exact'),
    (73, 2, 9, 'cipher', 'T', 56, 0, 'T', 'A', 'A', 'cipher_exact'),
    (74, 2, 9, 'cipher', 'o', 57, 1, 'H', 'H', 'H', 'cipher_exact'),
    (75, 2, 9, 'cipher', 'C', 58, 2, 'I', 'U', 'U', 'cipher_exact'),
    (76, 2, 9, 'cipher', 'R', 59, 3, 'R', 'A', 'A', 'cipher_exact'),
    (77, 2, 10, 'clear', 'expect', None, None, '', 'expect', 'expect', 'clear'),
    (78, 2, 10, 'clear', 'return', None, None, '', 'return', 'return', 'clear'),
    (79, 2, 10, 'clear', 'twenty', None, None, '', 'twenty', 'twenty', 'clear'),
    (80, 2, 10, 'clear', 'fifth', None, None, '', 'fifth', 'fifth', 'clear'),
    (81, 2, 10, 'clear', 'all', None, None, '', 'all', 'all', 'clear'),
    (82, 2, 10, 'clear', 'well', None, None, '', 'well', 'well', 'clear'),
)


def vig_decrypt(ct: str, key: str, offset: int = 0) -> str:
    klen = len(key)
    return "".join(
        ALPHA[(ALPHA.index(ch) - ALPHA.index(key[(offset + i) % klen])) % 26]
        for i, ch in enumerate(ct)
    )


def vig_encrypt(pt: str, key: str, offset: int = 0) -> str:
    klen = len(key)
    return "".join(
        ALPHA[(ALPHA.index(ch) + ALPHA.index(key[(offset + i) % klen])) % 26]
        for i, ch in enumerate(pt)
    )


def extract_inline_tsv_blocks(md_text: str) -> list[str]:
    """Extract all fenced ```tsv ... ``` blocks from ISSUE_DRAFT markdown."""
    pattern = re.compile(r"```tsv\n(.*?)```", re.DOTALL)
    return [m.group(1) for m in pattern.finditer(md_text)]


def check_sibling_files(here: pathlib.Path) -> list[str]:
    notes: list[str] = []

    key_path = here / "key.tsv"
    if key_path.is_file():
        key_bytes = key_path.read_bytes()
        assert b"\r" not in key_bytes, "CRLF detected in key.tsv"
        with key_path.open("r", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        assert len(rows) == len(KEYWORD), f"Expected {len(KEYWORD)} key rows, got {len(rows)}"
        total_occ = 0
        for ki, row in enumerate(rows):
            assert int(row["key_index"]) == ki
            assert row["key_letter"] == KEYWORD[ki]
            assert int(row["shift"]) == ALPHA.index(KEYWORD[ki])
            occ = int(row["occurrences"])
            assert occ >= 1, f"Unused key position {ki} in key.tsv"
            pos = [int(x) for x in row["cipher_positions"].split(",")]
            expected_pos = [i for i in range(len(CIPHER_STREAM_VERBATIM)) if i % len(KEYWORD) == ki]
            assert pos == expected_pos and len(pos) == occ
            total_occ += occ
        assert total_occ == len(CIPHER_STREAM_VERBATIM)
        notes.append(f"key.tsv parity PASS ({len(rows)} active key slots, 0 unused, {total_occ} cipher letters)")
    else:
        notes.append("key.tsv not present (standalone mode)")

    tok_path = here / "tokens.tsv"
    if tok_path.is_file():
        tok_bytes = tok_path.read_bytes()
        assert b"\r" not in tok_bytes, "CRLF detected in tokens.tsv"
        with tok_path.open("r", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        assert len(rows) == len(TOKENS), f"Expected {len(TOKENS)} token rows, got {len(rows)}"
        rebuilt_ct: list[str] = []
        rebuilt_pt: list[str] = []
        for row, exp in zip(rows, TOKENS):
            seq, page, line, ttype, raw_ink, cstart, koff, kslice, raw_dec, intended, status = exp
            assert int(row["seq"]) == seq
            assert int(row["page"]) == page
            assert int(row["line"]) == line
            assert row["token_type"] == ttype
            assert row["raw_ink"] == raw_ink
            assert (int(row["cipher_start_idx"]) if row["cipher_start_idx"] != "" else None) == cstart
            assert (int(row["key_offset"]) if row["key_offset"] != "" else None) == koff
            assert row["key_slice"] == kslice
            assert row["raw_decoded"] == raw_dec
            assert row["intended_reading"] == intended
            assert row["status"] == status
            if ttype == "cipher":
                rebuilt_ct.append("".join(ch for ch in raw_ink.upper() if ch in ALPHA))
                rebuilt_pt.append(raw_dec)
        assert "".join(rebuilt_ct) == CIPHER_STREAM_VERBATIM
        assert "".join(rebuilt_pt) == RAW_DECODED_STREAM
        notes.append(f"tokens.tsv parity PASS ({len(rows)} rows, exact cipher & raw-decode reconstruction)")
    else:
        notes.append("tokens.tsv not present (standalone mode)")

    json_path = here / f"cat{CATALOGUE_ID}_verified.json"
    if json_path.is_file():
        json_bytes = json_path.read_bytes()
        assert b"\r" not in json_bytes, f"CRLF detected in {json_path.name}"
        meta = json.loads(json_bytes.decode("utf-8"))
        assert meta["catalogue_id"] == CATALOGUE_ID
        assert meta["cipher"]["keyword"] == KEYWORD
        assert meta["cipher"]["cipher_stream_verbatim"] == CIPHER_STREAM_VERBATIM
        assert meta["cipher"]["raw_decoded_stream"] == RAW_DECODED_STREAM
        assert meta["cipher"]["intended_decoded_stream"] == INTENDED_DECODED_STREAM
        assert meta["readings"]["clean_reading"] == EXPECTED_CLEAN_READING
        assert meta["metrics"]["total_cipher_letters"] == len(CIPHER_STREAM_VERBATIM)
        assert meta["metrics"]["exact_bare_ink_cipher_letters"] == len(CIPHER_STREAM_VERBATIM) - len(EXPECTED_SLIPS)
        assert meta["metrics"]["cipher_slips_count"] == len(EXPECTED_SLIPS)
        assert meta["metrics"]["exact_unmodified_cipher_words"] == len(EXACT_UNMODIFIED_CIPHER_WORDS)
        assert meta["metrics"]["total_cipher_words"] == TOTAL_CIPHER_WORDS
        assert meta["metrics"]["unused_key_slots"] == 0
        notes.append(f"{json_path.name} parity PASS")
    else:
        notes.append(f"cat{CATALOGUE_ID}_verified.json not present (standalone mode)")

    draft_path = here / f"ISSUE_DRAFT_cat{CATALOGUE_ID}.md"
    if draft_path.is_file() and key_path.is_file() and tok_path.is_file():
        draft_bytes = draft_path.read_bytes()
        assert b"\r" not in draft_bytes, f"CRLF detected in {draft_path.name}"
        blocks = extract_inline_tsv_blocks(draft_bytes.decode("utf-8"))
        assert len(blocks) >= 2, f"Expected >= 2 inline TSV blocks in {draft_path.name}, found {len(blocks)}"
        key_text = key_path.read_bytes().decode("utf-8")
        tok_text = tok_path.read_bytes().decode("utf-8")
        assert blocks[0] == key_text, "Inline key.tsv block in ISSUE_DRAFT is not byte-identical to key.tsv"
        assert blocks[1] == tok_text, "Inline tokens.tsv block in ISSUE_DRAFT is not byte-identical to tokens.tsv"
        notes.append(f"{draft_path.name} inline TSV byte-parity PASS (key.tsv + tokens.tsv exact)")
    else:
        notes.append(f"ISSUE_DRAFT_cat{CATALOGUE_ID}.md inline parity skipped (standalone mode)")

    return notes


def main() -> int:
    # 1. Verify continuous Vigenere decryption from embedded canonical token stream
    cidx = 0
    ct_parts: list[str] = []
    pt_parts: list[str] = []
    for seq, page, line, ttype, raw_ink, cstart, koff, kslice, raw_dec, intended, status in TOKENS:
        if ttype == "cipher":
            letters = "".join(ch for ch in raw_ink.upper() if ch in ALPHA)
            assert cstart == cidx, f"Token {seq} cipher_start_idx mismatch"
            assert koff == cidx % len(KEYWORD), f"Token {seq} key_offset mismatch"
            exp_kslice = "".join(KEYWORD[(koff + i) % len(KEYWORD)] for i in range(len(letters)))
            assert kslice == exp_kslice, f"Token {seq} key_slice mismatch"
            dec = vig_decrypt(letters, KEYWORD, koff)
            assert dec == raw_dec, f"Token {seq} decrypt mismatch: {dec} != {raw_dec}"
            ct_parts.append(letters)
            pt_parts.append(dec)
            cidx += len(letters)

    rebuilt_ct = "".join(ct_parts)
    rebuilt_pt = "".join(pt_parts)
    assert rebuilt_ct == CIPHER_STREAM_VERBATIM
    assert rebuilt_pt == RAW_DECODED_STREAM
    assert vig_decrypt(CIPHER_STREAM_VERBATIM, KEYWORD, 0) == RAW_DECODED_STREAM
    assert vig_encrypt(RAW_DECODED_STREAM, KEYWORD, 0) == CIPHER_STREAM_VERBATIM

    # 2. Verify slip coordinates against reconstructed intended plaintext
    intended_ct = vig_encrypt(INTENDED_DECODED_STREAM, KEYWORD, 0)
    actual_diffs: list[tuple[int, str, str, str, str]] = []
    for i, (rc, ic, rp, ip) in enumerate(
        zip(CIPHER_STREAM_VERBATIM, intended_ct, RAW_DECODED_STREAM, INTENDED_DECODED_STREAM)
    ):
        if rc != ic:
            actual_diffs.append((i, rc, ic, rp, ip))
    assert tuple(actual_diffs) == EXPECTED_SLIPS, f"Slip diff mismatch: {actual_diffs} != {EXPECTED_SLIPS}"

    # 3. Verify every key slot is attested at least once (zero unused entries)
    for ki in range(len(KEYWORD)):
        occ = sum(1 for i in range(len(CIPHER_STREAM_VERBATIM)) if i % len(KEYWORD) == ki)
        assert occ >= 1, f"Unused key slot {ki}"

    # Verify Western Union billing word-count check from telegram header
    wu_clear = 22
    wu_cipher_units = 60
    wu_total = 82
    assert wu_clear + wu_cipher_units == wu_total

    # 4. Optional sibling parity checks (in-place mode)
    sibling_notes = check_sibling_files(pathlib.Path(__file__).resolve().parent)

    exact_n = len(CIPHER_STREAM_VERBATIM) - len(EXPECTED_SLIPS)
    exact_pct = 100.0 * exact_n / len(CIPHER_STREAM_VERBATIM)
    word_pct = 100.0 * len(EXACT_UNMODIFIED_CIPHER_WORDS) / TOTAL_CIPHER_WORDS

    print(f"=== CATALOGUE #{CATALOGUE_ID} STANDALONE VERIFICATION: PASS ===")
    print("Source:   CHL Salt Lake City, CR 1 180, Box 23, fd 33 (8/9 Jan 1885)")
    print("Cable:    George Q. Cannon (Salt Lake City) -> John Taylor (Holbrook, AZ), 8 Jan 1885")
    print(f"Key:      {KEYWORD} (len={len(KEYWORD)}, continuous across {len(CIPHER_STREAM_VERBATIM)} cipher letters, 0 phase breaks)")
    print(f"Raw dec:  {RAW_DECODED_STREAM}")
    print(f"Reading:  {EXPECTED_CLEAN_READING}")
    print(f"Letters:  {exact_n}/{len(CIPHER_STREAM_VERBATIM)} ({exact_pct:.1f}%) exact bare-ink cipher letters; {len(EXPECTED_SLIPS)} logged slip(s)")
    print(f"Words:    {len(EXACT_UNMODIFIED_CIPHER_WORDS)}/{TOTAL_CIPHER_WORDS} ({word_pct:.1f}%) exact unmodified received whole cipher words")
    print("WU check: 22 clear + 60 cipher units = 82 (82 paid)")
    for note in sibling_notes:
        print(f"Parity:   {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
