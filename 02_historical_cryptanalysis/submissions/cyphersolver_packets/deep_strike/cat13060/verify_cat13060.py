#!/usr/bin/env python3
"""Standalone, zero-dependency, read-only verifier for Catalogue #13060.

Target: CHL Salt Lake City, CR 1 180, Box 23, fd 11 (22 Feb 1882)
Cable:  W. H. Hooper (Washington, D.C.) -> William Jennings c/o L. John Nuttall, 22 Feb 1882
System: Standard Vigenere cipher (A=0, P = (C - K) mod 26), repeating keyword
        'SEVENTEEN' (length 9), continuous across all 82
        cipher letters (0 phase breaks).
Result: 82/82 (100.0%) exact bare-ink cipher letters;
        16/16 (100.0%) exact unmodified received whole cipher words;
        0 logged transmission/clerk cipher slip(s).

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
CATALOGUE_ID: int = 13060
KEYWORD: str = 'SEVENTEEN'
CIPHER_STREAM_VERBATIM: str = 'ZEMWUEIKVKPVXVHRJBJIBSAXGSAUPPWVHRMSHSNWVUPIUSZZESXAQRFPDORVSQRVSRRFXIQHLYVPSKMIAV'
RAW_DECODED_STREAM: str = 'HARSHLEGISLATIONFOREGONECONCLUSIONIFPOSSIBLEHAVEAFEWMENLIKECOMEDOWNSEEMUTUALFRIEND'
INTENDED_DECODED_STREAM: str = 'HARSHLEGISLATIONFOREGONECONCLUSIONIFPOSSIBLEHAVEAFEWMENLIKECOMEDOWNSEEMUTUALFRIEND'
EXACT_UNMODIFIED_CIPHER_WORDS: tuple[str, ...] = ('HARSH', 'LEGISLATION', 'FOREGONE', 'CONCLUSION', 'IF', 'POSSIBLE', 'HAVE', 'A', 'FEW', 'MEN', 'LIKE', 'COME', 'DOWN', 'SEE', 'MUTUAL', 'FRIEND')
TOTAL_CIPHER_WORDS: int = 16
EXPECTED_SLIPS: tuple[tuple[int, str, str, str, str], ...] = ()
EXPECTED_CLEAN_READING: str = 'Harsh legislation foregone conclusion. If possible have a few men like Rawlins, Jim Sharp, Groo, Grande Young, Riter, James Little, [Dusenberry (crossed out)], Crismon, Shearman come down see mutual friend. Answer. — W. H. Hooper'

# Canonical token table:
# (seq, page, line, token_type, raw_ink, cipher_start_idx, key_offset, key_slice, raw_decoded, intended_reading, status)
TOKENS: tuple[tuple[int, int, int, str, str, int | None, int | None, str, str, str, str], ...] = (
    (1, 1, 1, 'cipher', 'ZemwuEiKvKpvxvhrjbjiBsaxg', 0, 0, 'SEVENTEENSEVENTEENSEVENTE', 'HARSHLEGISLATIONFOREGONEC', 'HARSHLEGISLATIONFOREGONEC', 'cipher_exact'),
    (2, 1, 2, 'cipher', 'sauppwvhrmshsnwvupiu', 25, 7, 'ENSEVENTEENSEVENTEEN', 'ONCLUSIONIFPOSSIBLEH', 'ONCLUSIONIFPOSSIBLEH', 'cipher_exact'),
    (3, 1, 3, 'cipher', 'szzEsxaqrfpdor', 45, 0, 'SEVENTEENSEVEN', 'AVEAFEWMENLIKE', 'AVEAFEWMENLIKE', 'cipher_exact'),
    (4, 1, 3, 'clear', 'Rawlins', None, None, '', 'Rawlins', 'Rawlins', 'clear'),
    (5, 1, 4, 'clear', 'Jim', None, None, '', 'Jim', 'Jim', 'clear'),
    (6, 1, 4, 'clear', 'Sharp', None, None, '', 'Sharp', 'Sharp', 'clear'),
    (7, 1, 4, 'clear', 'Groo', None, None, '', 'Groo', 'Groo', 'clear'),
    (8, 1, 4, 'clear', 'Grande', None, None, '', 'Grande', 'Grande', 'clear'),
    (9, 1, 4, 'clear', 'Young', None, None, '', 'Young', 'Young', 'clear'),
    (10, 1, 4, 'clear', 'Riter', None, None, '', 'Riter', 'Riter', 'clear'),
    (11, 1, 5, 'clear', 'James', None, None, '', 'James', 'James', 'clear'),
    (12, 1, 5, 'clear', 'Little', None, None, '', 'Little', 'Little', 'clear'),
    (13, 1, 5, 'clear_deleted', 'Dusenberry', None, None, '', 'Dusenberry', '[deleted: Dusenberry]', 'clear_deleted'),
    (14, 1, 5, 'clear', 'Crismon', None, None, '', 'Crismon', 'Crismon', 'clear'),
    (15, 1, 6, 'clear', 'Shearman', None, None, '', 'Shearman', 'Shearman', 'clear'),
    (16, 1, 6, 'cipher', 'vs', 59, 5, 'TE', 'CO', 'CO', 'cipher_exact'),
    (17, 1, 6, 'cipher', 'QrvsrrFxIq', 61, 7, 'ENSEVENTEE', 'MEDOWNSEEM', 'MEDOWNSEEM', 'cipher_exact'),
    (18, 1, 7, 'cipher', 'HLYvpsKmIaV', 71, 8, 'NSEVENTEENS', 'UTUALFRIEND', 'UTUALFRIEND', 'cipher_exact'),
    (19, 1, 7, 'clear', 'answer', None, None, '', 'answer', 'answer', 'clear'),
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

    # 4. Optional sibling parity checks (in-place mode)
    sibling_notes = check_sibling_files(pathlib.Path(__file__).resolve().parent)

    exact_n = len(CIPHER_STREAM_VERBATIM) - len(EXPECTED_SLIPS)
    exact_pct = 100.0 * exact_n / len(CIPHER_STREAM_VERBATIM)
    word_pct = 100.0 * len(EXACT_UNMODIFIED_CIPHER_WORDS) / TOTAL_CIPHER_WORDS

    print(f"=== CATALOGUE #{CATALOGUE_ID} STANDALONE VERIFICATION: PASS ===")
    print("Source:   CHL Salt Lake City, CR 1 180, Box 23, fd 11 (22 Feb 1882)")
    print("Cable:    W. H. Hooper (Washington, D.C.) -> William Jennings c/o L. John Nuttall, 22 Feb 1882")
    print(f"Key:      {KEYWORD} (len={len(KEYWORD)}, continuous across {len(CIPHER_STREAM_VERBATIM)} cipher letters, 0 phase breaks)")
    print(f"Raw dec:  {RAW_DECODED_STREAM}")
    print(f"Reading:  {EXPECTED_CLEAN_READING}")
    print(f"Letters:  {exact_n}/{len(CIPHER_STREAM_VERBATIM)} ({exact_pct:.1f}%) exact bare-ink cipher letters; {len(EXPECTED_SLIPS)} logged slip(s)")
    print(f"Words:    {len(EXACT_UNMODIFIED_CIPHER_WORDS)}/{TOTAL_CIPHER_WORDS} ({word_pct:.1f}%) exact unmodified received whole cipher words")
    for note in sibling_notes:
        print(f"Parity:   {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
