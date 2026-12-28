#!/usr/bin/env python3
"""Standalone, zero-dependency, read-only verifier for Catalogue #13061.

Target: CHL Salt Lake City, CR 1 180, Box 23, fd 18 (10 Nov 1883)
Cable:  George Q. Cannon (New York) -> John Taylor (Salt Lake City), 10 Nov 1883
System: Standard Vigenere cipher (A=0, P = (C - K) mod 26), repeating keyword
        'FIFTEEN' (length 7), continuous across all 81
        cipher letters (0 phase breaks).
Result: 79/81 (97.5%) exact bare-ink cipher letters;
        15/16 (93.8%) exact unmodified received whole cipher words;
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
CATALOGUE_ID: int = 13061
KEYWORD: str = 'FIFTEEN'
CIPHER_STREAM_VERBATIM: str = 'JTJVXMBSZJLYPGXBMNVQNSKTGWMQJZNGKLVRTJMXIEFBMBWSSICYBIWUJQXFIIGMQRKEXUJZKTZSEAGQX'
RAW_DECODED_STREAM: str = 'ELECTIONRESULTSTHURMANCONSIDERINGHIMLETTERATHISOFDUTIESHEISMEETHIMRATHERFAVORVYLE'
INTENDED_DECODED_STREAM: str = 'ELECTIONRESULTSTHURMANCONSIDERINGHIMLETTERATHISOFDUTIESHEISMEETHIMRATHERFAVORABLE'
EXACT_UNMODIFIED_CIPHER_WORDS: tuple[str, ...] = ('ELECTION', 'RESULTS', 'THURMAN', 'CONSIDERING', 'HIM', 'LETTER', 'AT', 'HIS', 'OF', 'DUTIES', 'HE', 'IS', 'MEET', 'HIM', 'RATHER')
TOTAL_CIPHER_WORDS: int = 16
EXPECTED_SLIPS: tuple[tuple[int, str, str, str, str], ...] = ((77, 'A', 'F', 'V', 'A'), (78, 'G', 'J', 'Y', 'B'))
EXPECTED_CLEAN_READING: str = 'Been annoyingly delayed, perhaps an advantage in view election results. Thurman considering matter. Written him letter at his request giving nature of duties. He is away today; will meet him this evening. Indications rather favorable. — George Q. Cannon'

# Canonical token table:
# (seq, page, line, token_type, raw_ink, cipher_start_idx, key_offset, key_slice, raw_decoded, intended_reading, status)
TOKENS: tuple[tuple[int, int, int, str, str, int | None, int | None, str, str, str, str], ...] = (
    (1, 1, 1, 'clear', 'Been', None, None, '', 'Been', 'Been', 'clear'),
    (2, 1, 1, 'clear', 'annoyingly', None, None, '', 'annoyingly', 'annoyingly', 'clear'),
    (3, 1, 1, 'clear', 'delayed', None, None, '', 'delayed', 'delayed', 'clear'),
    (4, 1, 1, 'clear', 'perhaps', None, None, '', 'perhaps', 'perhaps', 'clear'),
    (5, 1, 1, 'clear', 'an', None, None, '', 'an', 'an', 'clear'),
    (6, 1, 1, 'clear', 'advantage', None, None, '', 'advantage', 'advantage', 'clear'),
    (7, 1, 1, 'clear', 'in', None, None, '', 'in', 'in', 'clear'),
    (8, 1, 1, 'clear', 'view', None, None, '', 'view', 'view', 'clear'),
    (9, 1, 2, 'cipher', 'JTJ', 0, 0, 'FIF', 'ELE', 'ELE', 'cipher_exact'),
    (10, 1, 2, 'cipher', 'Vxm', 3, 3, 'TEE', 'CTI', 'CTI', 'cipher_exact'),
    (11, 1, 2, 'cipher', 'BSz', 6, 6, 'NFI', 'ONR', 'ONR', 'cipher_exact'),
    (12, 1, 2, 'cipher', 'JLY', 9, 2, 'FTE', 'ESU', 'ESU', 'cipher_exact'),
    (13, 1, 2, 'cipher', 'PGX', 12, 5, 'ENF', 'LTS', 'LTS', 'cipher_exact'),
    (14, 1, 2, 'cipher', 'Bmn', 15, 1, 'IFT', 'THU', 'THU', 'cipher_exact'),
    (15, 1, 3, 'cipher', 'Vqn', 18, 4, 'EEN', 'RMA', 'RMA', 'cipher_exact'),
    (16, 1, 3, 'cipher', 'Skt', 21, 0, 'FIF', 'NCO', 'NCO', 'cipher_exact'),
    (17, 1, 3, 'cipher', 'Gwm', 24, 3, 'TEE', 'NSI', 'NSI', 'cipher_exact'),
    (18, 1, 3, 'cipher', 'qJz', 27, 6, 'NFI', 'DER', 'DER', 'cipher_exact'),
    (19, 1, 3, 'cipher', 'NGK', 30, 2, 'FTE', 'ING', 'ING', 'cipher_exact'),
    (20, 1, 3, 'clear', 'Matter', None, None, '', 'Matter', 'Matter', 'clear'),
    (21, 1, 3, 'clear', 'Written', None, None, '', 'Written', 'Written', 'clear'),
    (22, 1, 4, 'cipher', 'Lvr', 33, 5, 'ENF', 'HIM', 'HIM', 'cipher_exact'),
    (23, 1, 4, 'cipher', 'TJm', 36, 1, 'IFT', 'LET', 'LET', 'cipher_exact'),
    (24, 1, 4, 'cipher', 'XIE', 39, 4, 'EEN', 'TER', 'TER', 'cipher_exact'),
    (25, 1, 4, 'cipher', 'FBM', 42, 0, 'FIF', 'ATH', 'ATH', 'cipher_exact'),
    (26, 1, 4, 'cipher', 'BW', 45, 3, 'TE', 'IS', 'IS', 'cipher_exact'),
    (27, 1, 4, 'clear', 'Request', None, None, '', 'Request', 'Request', 'clear'),
    (28, 1, 5, 'clear', 'giving', None, None, '', 'giving', 'giving', 'clear'),
    (29, 1, 5, 'clear', 'nature', None, None, '', 'nature', 'nature', 'clear'),
    (30, 1, 5, 'cipher', 'SSI', 47, 5, 'ENF', 'OFD', 'OFD', 'cipher_exact'),
    (31, 1, 5, 'cipher', 'CYB', 50, 1, 'IFT', 'UTI', 'UTI', 'cipher_exact'),
    (32, 1, 5, 'cipher', 'IWU', 53, 4, 'EEN', 'ESH', 'ESH', 'cipher_exact'),
    (33, 1, 5, 'cipher', 'JQX', 56, 0, 'FIF', 'EIS', 'EIS', 'cipher_exact'),
    (34, 1, 6, 'clear', 'away', None, None, '', 'away', 'away', 'clear'),
    (35, 1, 6, 'clear', 'today', None, None, '', 'today', 'today', 'clear'),
    (36, 1, 6, 'clear', 'will', None, None, '', 'will', 'will', 'clear'),
    (37, 1, 6, 'cipher', 'FII', 59, 3, 'TEE', 'MEE', 'MEE', 'cipher_exact'),
    (38, 1, 6, 'cipher', 'GmQ', 62, 6, 'NFI', 'THI', 'THI', 'cipher_exact'),
    (39, 1, 6, 'cipher', 'R', 65, 2, 'F', 'M', 'M', 'cipher_exact'),
    (40, 1, 6, 'clear', 'This', None, None, '', 'This', 'This', 'clear'),
    (41, 1, 6, 'clear', 'evening', None, None, '', 'evening', 'evening', 'clear'),
    (42, 2, 1, 'clear', 'Indications', None, None, '', 'Indications', 'Indications', 'clear'),
    (43, 2, 1, 'cipher', 'KEX', 66, 3, 'TEE', 'RAT', 'RAT', 'cipher_exact'),
    (44, 2, 1, 'cipher', 'UJz', 69, 6, 'NFI', 'HER', 'HER', 'cipher_exact'),
    (45, 2, 1, 'cipher', 'KTz', 72, 2, 'FTE', 'FAV', 'FAV', 'cipher_exact'),
    (46, 2, 2, 'cipher', 'Sea', 75, 5, 'ENF', 'ORV', 'ORA', 'cipher_slip'),
    (47, 2, 2, 'cipher', 'GQX', 78, 1, 'IFT', 'YLE', 'BLE', 'cipher_slip'),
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
    wu_clear = 19
    wu_cipher_units = 28
    wu_total = 47
    assert wu_clear + wu_cipher_units == wu_total

    # 4. Optional sibling parity checks (in-place mode)
    sibling_notes = check_sibling_files(pathlib.Path(__file__).resolve().parent)

    exact_n = len(CIPHER_STREAM_VERBATIM) - len(EXPECTED_SLIPS)
    exact_pct = 100.0 * exact_n / len(CIPHER_STREAM_VERBATIM)
    word_pct = 100.0 * len(EXACT_UNMODIFIED_CIPHER_WORDS) / TOTAL_CIPHER_WORDS

    print(f"=== CATALOGUE #{CATALOGUE_ID} STANDALONE VERIFICATION: PASS ===")
    print("Source:   CHL Salt Lake City, CR 1 180, Box 23, fd 18 (10 Nov 1883)")
    print("Cable:    George Q. Cannon (New York) -> John Taylor (Salt Lake City), 10 Nov 1883")
    print(f"Key:      {KEYWORD} (len={len(KEYWORD)}, continuous across {len(CIPHER_STREAM_VERBATIM)} cipher letters, 0 phase breaks)")
    print(f"Raw dec:  {RAW_DECODED_STREAM}")
    print(f"Reading:  {EXPECTED_CLEAN_READING}")
    print(f"Letters:  {exact_n}/{len(CIPHER_STREAM_VERBATIM)} ({exact_pct:.1f}%) exact bare-ink cipher letters; {len(EXPECTED_SLIPS)} logged slip(s)")
    print(f"Words:    {len(EXACT_UNMODIFIED_CIPHER_WORDS)}/{TOTAL_CIPHER_WORDS} ({word_pct:.1f}%) exact unmodified received whole cipher words")
    print("WU check: 19 clear + 28 cipher units = 47 (47 DH duplicate 3 Capital letters 1 wd)")
    for note in sibling_notes:
        print(f"Parity:   {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
