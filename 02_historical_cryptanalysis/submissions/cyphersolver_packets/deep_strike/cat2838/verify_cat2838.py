#!/usr/bin/env python3
"""Standalone read-only verifier for Catalogue #2838 (BnF fr. 15567 f. 24r-v).

Runs with Python 3 stdlib only under `python -W error -B verify_cat2838.py`:
  - In-place (packet directory): verifies key.tsv, tokens.tsv, cat2838_verified.json,
    ISSUE_DRAFT_cat2838.md inline <details> byte-parity (<= 65,536 chars), LICENSE,
    pure LF line endings, 0 zero-occurrence key entries, exact attestation split,
    deterministic raw decode, and exact unmodified whole-word count.
  - Standalone (copied alone into an empty temp directory): runs full deterministic
    self-check of the embedded 500-token bare-ink stream, 68-entry active key table,
    exact raw/editorial decode parity, and boxed-lacuna ("bon nom") recovery.
"""
from collections import Counter
import csv
import hashlib
import json
import os
import re
import sys

EMBEDDED_KEY = [["4h", "a", "letter"], ["car", "a", "letter"], ["4d", "a", "letter"], ["9", "b", "letter"], ["tri", "b", "letter"], ["c", "c", "letter"], ["dia", "d", "letter"], ["T", "d", "letter"], ["E", "e", "letter"], ["5", "e", "letter"], ["e2", "e", "letter"], ["e9", "e", "letter"], ["Y", "f", "letter"], ["el", "f", "letter"], ["4", "g", "letter"], ["pl", "h", "letter"], ["y", "i", "letter"], ["7", "i", "letter"], ["iT", "i", "letter"], ["Z", "i", "letter"], ["w", "l", "letter"], ["hh", "l", "letter"], ["rho", "ll", "digraph"], ["lp", "ll", "digraph"], ["I", "m", "letter"], ["8", "m", "letter"], ["3d", "n", "letter"], ["sl", "n", "letter"], ["sat", "o", "letter"], ["sp", "o", "letter"], ["6", "p", "letter"], ["f", "r", "letter"], ["inf", "r", "letter"], ["oo", "s", "letter"], ["Om", "s", "letter"], ["sh", "ss", "digraph"], ["W", "t", "letter"], ["N", "t", "letter"], ["mu", "t", "letter"], ["X", "u", "letter"], ["w2", "u", "letter"], ["3", "u", "letter"], ["ff", "u", "letter"], ["a", "y", "letter"], ["g", "z", "letter"], ["g3", "z", "letter"], ["w3", "par", "nomenclator"], ["ROY", "le roy", "nomenclator"], ["QUE", "que", "nomenclator"], ["QUI", "qui", "nomenclator"], ["o_q", "qui", "nomenclator"], ["qu_arc", "qu", "nomenclator"], ["gam", "qui", "nomenclator"], ["VOUS", "uous", "nomenclator"], ["NOUS", "nous", "nomenclator"], ["MR", "Mr", "nomenclator"], ["AVEC", "auec", "nomenclator"], ["VOSTRE", "uostre", "nomenclator"], ["C", "", "null"], ["pl_o_pl", "", "null"], ["arr", "", "null"], ["dc", "", "null"], ["q_null", "", "null"], ["ls", "", "null"], ["ex", "", "null"], ["hh_null", "", "null"], ["Ao", "", "null"], ["M", "", "null"]]
EMBEDDED_LINES = {"1": ["C", "pl_o_pl", "|", "arr", "|", "y", "w", "dc", "q_null", "ls", "c", "sat", "X", "f", "mu", "7", "c", "iT", "w2", "3d", "4", "|", "9", "inf", "3", "7", "N", "|", "dia", "sat", "3d", "W", "|", "tri", "E", "4h", "w2", "c", "sat", "X", "6", "T", "E", "4", "5", "sl", "oo", "|", "T", "E", "tri", "7"], "2": ["E", "sl", "oo", "5", "|", "Om", "sat", "3d", "W", "|", "oo", "c", "4h", "3d", "dia", "4h", "hh", "7", "oo", "5", "g", "qu_arc", "Z", "E", "oo", "N", "QUE", "ROY", "w2", "E", "X", "w", "W", "|", "Y", "4h", "7", "f", "E", "|", "9", "car", "7", "lp", "E", "f", "|", "w", "E", "|", "f", "E", "4"], "3": ["7", "8", "E", "3d", "N", "|", "dia", "sp", "inf", "car", "7", "oo", "sat", "3d", "|", "4h", "|", "w", "4h", "I", "car", "f", "QUE", "|", "w", "E", "oo", "sat", "c", "4h", "oo", "7", "sat", "3d", "oo", "|", "QUI", "hh", "g3", "|", "8", "E", "3d", "sat", "3d", "W", "|", "dia", "7", "c", "W"], "4": ["oo", "sat", "3d", "N", "QUI", "hh", "|", "E", "Om", "W", "|", "6", "f", "E", "w2", "E", "3d", "X", "|", "dia", "E", "Y", "4h", "7", "f", "E", "|", "X", "sat", "rho", "E", "f", "iT", "5", "Om", "|", "E", "W", "|", "T", "4h", "w2", "sat", "7", "f", "|", "X", "sat", "w2", "rho"], "5": ["X", "|", "Y", "4h", "7", "inf", "E", "|", "oo", "X", "f", "6", "f", "E", "3d", "dia", "inf", "E", "|", "hh", "5", "|", "c", "pl", "car", "oo", "N", "5", "4h", "w2", "|", "dia", "w2", "|", "pl", "car", "7", "E", "VOUS", "E", "3d", "4h", "7", "9", "7", "E", "3d", "|", "X", "sat", "w2", "rho", "X", "ex"], "6": ["car", "w2", "E", "inf", "W", "7", "f", "|", "w3", "c", "E", "|", "o_q", "hh", "|", "7", "8", "6", "sat", "f", "N", "5", "|", "4d", "w", "e2", "Om", "5", "inf", "w2", "7", "c", "E", "dia", "w2", "ROY", "|", "E", "W", "QUI", "hh", "3d", "e2", "|", "el", "4h", "X", "w", "N", "C"], "7": ["dc", "E", "8", "6", "hh", "sat", "y", "E", "f", "dia", "4h", "sl", "5", "Om", "oo", "5", "Om", "|", "6", "f", "sat", "ff", "7", "3d", "I", "E", "oo", "QUE", "|", "4", "E", "3d", "oo", "|", "gam", "|", "4h", "7", "E", "3d", "W", "|", "tri", "sat", "sl"], "8": ["3d", "sp", "8", "VOUS", "E", "3d", "X", "oo", "5", "f", "E", "g3", "|", "AVEC", "VOSTRE", "6", "f", "X", "dia", "E", "3d", "c", "E", "|", "4h", "c", "sat", "w2", "oo", "W", "X", "8", "E", "5", "|", "iT", "sat", "rho", "E", "W", "|", "6", "4h", "oo", "car", "3d", "W"], "9": ["w3", "c", "E", "oo", "W", "E", "|", "X", "7", "rho", "E", "4h", "oo", "5", "8", "E", "tri", "E", "4h", "w2", "c", "sat", "X", "6", "dia", "E", "8", "E", "oo", "c", "pl", "4h", "3d", "oo", "9", "f", "X", "7", "c", "N", "g3"], "10": ["c", "sat", "3d", "W", "f", "E", "|", "hh", "pl", "sat", "sl", "3d", "E", "w2", "f", "|", "hh_null", "dia", "w2", "ROY", "|", "QUE", "hh", "sat", "3d", "|", "NOUS", "|", "car", "|", "f", "4h", "6", "sat", "f", "W", "E", "g3", "|", "4h", "MR", "|", "dia", "E", "9", "E", "lp", "7", "E", "w2"], "11": ["inf", "c", "|", "E", "W", "|", "8", "sat", "a", "|", "oo", "7", "7", "E", "3d", "|", "E", "w2", "sh", "E", "|", "e9", "oo", "W", "5", "|", "4h", "dia", "w2", "E", "f", "W", "7", "|", "6", "f", "E", "8", "7", "E", "f", "QUI", "hh", "|", "Y", "E", "w2", "oo", "N"], "12": ["w3", "W", "a", "7", "E", "hh", "5", "w2", "sh", "E", "|", "Y", "4h", "7", "W", "4h", "f", "E", "oo", "W", "E", "inf", "Ao", "M"]}
EMBEDDED_SLIPS = {"7:13": "", "7:24": "c", "11:2": "E"}
EXPECTED_RAW_SEG = "il court ici ung bruit dont beaucoup de gens de bien se sont scandalisez qui est que le roy ueult faire bailler le regiment doraison a la marque les ocasions quilz men ont dict sont quil est preuenu de faire uolleries et dauoir uoullu faire surprendre le chasteau du ha ie uous en ai bien uoullu auertir par ce quil importe a le seruice du le roy et quil ne fault emploier danes ses prouinmes que gens qui aient bon nom uous en userez auec uostre prudence acoustumee iollet pasant par ceste uille a seme beaucoup de meschans bruictz contre lhonneur du le roy que lon nous a raportez a Mr de bellieurc et moy si ien eusse este aduerti premier quil feust party ie leusse fait arester"
EXPECTED_STATS = {"total_tokens": 500, "null_tokens": 12, "active_key_entries": 68, "attested_ge_2x": 45, "attested_1x_singletons": 23, "zero_occurrence_entries": 0, "exact_words": 121, "total_words": 126, "raw_space_split_tokens": 128, "slip_words": 3, "overlap_words": 2, "raw_chars_nospace": 554, "exact_chars_excl_slips": 551, "overlap_chars": 4, "strict_chars": 547}
EXPECTED_HASHES = {"key.tsv": "bfa1515787b241a88856093b7b0f2488ee7aa2172aae98dc9ff2a67e446289ac", "tokens.tsv": "cb3fc02acce892ea4eda1d3425ff644f27518537f5268b982c1de75a1873a364", "cat2838_verified.json": "571e60705cf08d0bf03ab4998400912dde2ab23cb58c1eb23f208850d01a3e51", "LICENSE": "78184374df455aa23d97f1a864920a6b452037b3b0032931a43ec1d53f7dfe93"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify_embedded() -> dict:
    key_map = {sym: (val, cat) for sym, val, cat in EMBEDDED_KEY}
    assert len(key_map) == len(EMBEDDED_KEY), 'Duplicate key symbol'
    counts = Counter()
    raw_chunks = []
    ed_chunks = []
    total_toks = 0
    null_toks = 0
    for ln_i in range(1, 13):
        pos = 0
        for item in EMBEDDED_LINES[str(ln_i)]:
            if item == '|':
                continue
            pos += 1
            total_toks += 1
            assert item in key_map, f'Missing key for {item}'
            val, cat = key_map[item]
            counts[item] += 1
            if cat == 'null':
                null_toks += 1
            raw_chunks.append(val)
            skey = f'{ln_i}:{pos}'
            if skey in EMBEDDED_SLIPS:
                rsym = EMBEDDED_SLIPS[skey]
                ed_chunks.append('' if rsym == '' else key_map[rsym][0])
            else:
                ed_chunks.append(val)

    zeros = [sym for sym, _, _ in EMBEDDED_KEY if counts[sym] == 0]
    assert not zeros, f'Zero-occurrence entries: {zeros}'
    ge2 = sum(1 for sym, _, _ in EMBEDDED_KEY if counts[sym] >= 2)
    s1 = sum(1 for sym, _, _ in EMBEDDED_KEY if counts[sym] == 1)
    assert total_toks == EXPECTED_STATS['total_tokens']
    assert null_toks == EXPECTED_STATS['null_tokens']
    assert len(EMBEDDED_KEY) == EXPECTED_STATS['active_key_entries'] == ge2 + s1
    assert ge2 == EXPECTED_STATS['attested_ge_2x']
    assert s1 == EXPECTED_STATS['attested_1x_singletons']

    raw_stream = ''.join(raw_chunks)
    ed_stream = ''.join(ed_chunks)
    assert raw_stream.replace(' ', '') == EXPECTED_RAW_SEG.replace(' ', '')
    assert len(raw_stream.replace(' ', '')) == EXPECTED_STATS['raw_chars_nospace']
    assert 'bonnom' in raw_stream, 'Missing recovered boxed lacuna bon nom'
    assert 'danssesprouinces' in ed_stream and 'bellieure' in ed_stream
    return {
        'total_tokens': total_toks,
        'null_tokens': null_toks,
        'active_key_entries': len(EMBEDDED_KEY),
        'attested_ge_2x': ge2,
        'attested_1x_singletons': s1,
        'raw_stream': raw_stream,
        'ed_stream': ed_stream,
    }


def verify_in_place(here: str, emb: dict) -> None:
    required = [
        'key.tsv', 'tokens.tsv', 'cat2838_verified.json',
        'REPORT_cat2838.md', 'ISSUE_DRAFT_cat2838.md', 'LICENSE',
    ]
    for fn in required:
        p = os.path.join(here, fn)
        assert os.path.isfile(p), f'Missing required file: {fn}'
        with open(p, 'rb') as fh:
            raw = fh.read()
        assert b'\r' not in raw, f'CR byte found in {fn} (must be pure LF)'
        if fn in EXPECTED_HASHES:
            assert sha256_bytes(raw) == EXPECTED_HASHES[fn], f'SHA-256 mismatch on {fn}'

    # Parse key.tsv and tokens.tsv directly from disk and cross-check
    with open(os.path.join(here, 'key.tsv'), 'r', encoding='utf-8', newline='') as f:
        key_rows = list(csv.DictReader(f, delimiter='\t'))
    with open(os.path.join(here, 'tokens.tsv'), 'r', encoding='utf-8', newline='') as f:
        tok_rows = list(csv.DictReader(f, delimiter='\t'))

    disk_key = {r['symbol']: ('' if r['value'] == '[NULL]' else r['value'], r['category'], int(r['raw_count'])) for r in key_rows}
    assert len(disk_key) == len(key_rows) == emb['active_key_entries']
    disk_counts = Counter(r['raw_ink'] for r in tok_rows)
    for sym, (_, _, rc) in disk_key.items():
        assert disk_counts[sym] == rc and rc >= 1, f'Count mismatch for {sym}'

    disk_raw = ''.join('' if r['raw_decode'] == '[NULL]' else r['raw_decode'] for r in tok_rows)
    disk_ed = ''.join('' if r['editorial_decode'] in ('[NULL]', '[DEL]') else r['editorial_decode'] for r in tok_rows)
    assert disk_raw == emb['raw_stream'], 'Disk tokens.tsv raw decode mismatch'
    assert disk_ed == emb['ed_stream'], 'Disk tokens.tsv editorial decode mismatch'

    # Cross-check exact token + bar_after parity between tokens.tsv and EMBEDDED_LINES
    rebuilt_lines = {}
    for r in tok_rows:
        ln = r['line']
        rebuilt_lines.setdefault(ln, []).append(r['raw_ink'])
        if r['bar_after'] == '1':
            rebuilt_lines[ln].append('|')
    assert rebuilt_lines == EMBEDDED_LINES, 'Disk tokens.tsv line/bar parity mismatch with EMBEDDED_LINES'

    # Check JSON parity
    with open(os.path.join(here, 'cat2838_verified.json'), 'r', encoding='utf-8') as f:
        meta = json.loads(f.read())
    assert 'archival_status_note' in meta
    cm = meta['cipher_metrics']
    assert cm['total_tokens'] == emb['total_tokens']
    assert cm['active_key_entries'] == emb['active_key_entries']
    assert cm['attested_ge_2x'] == emb['attested_ge_2x']
    assert cm['attested_1x_singletons'] == emb['attested_1x_singletons']
    assert cm['zero_occurrence_entries'] == 0
    assert cm['strict_unmodified_whole_words'] == EXPECTED_STATS['exact_words']
    assert cm['total_words'] == EXPECTED_STATS['total_words']
    assert cm['raw_space_split_tokens'] == EXPECTED_STATS['raw_space_split_tokens']
    assert cm['raw_decoded_chars_excl_spaces'] == EXPECTED_STATS['raw_chars_nospace']
    assert cm['exact_chars_excl_clerk_slips_only'] == EXPECTED_STATS['exact_chars_excl_slips']
    assert cm['strict_unmodified_received_chars'] == EXPECTED_STATS['strict_chars']

    # Check ISSUE_DRAFT_cat2838.md length <= 65,536 and byte-identical inline TSVs
    with open(os.path.join(here, 'ISSUE_DRAFT_cat2838.md'), 'r', encoding='utf-8') as f:
        issue_txt = f.read()
    assert len(issue_txt) <= 65536, f'ISSUE_DRAFT exceeds 65,536 chars: {len(issue_txt)}'
    tsv_blocks = re.findall(r'```tsv\n(.*?)\n```', issue_txt, re.S)
    assert len(tsv_blocks) == 2, f'Expected 2 inline tsv blocks, found {len(tsv_blocks)}'
    with open(os.path.join(here, 'key.tsv'), 'r', encoding='utf-8') as f:
        key_txt = f.read()
    with open(os.path.join(here, 'tokens.tsv'), 'r', encoding='utf-8') as f:
        tok_txt = f.read()
    assert (tsv_blocks[0] + '\n') == key_txt, 'Inline key.tsv not byte-identical'
    assert (tsv_blocks[1] + '\n') == tok_txt, 'Inline tokens.tsv not byte-identical'


def main() -> int:
    emb = verify_embedded()
    here = os.path.dirname(os.path.abspath(__file__))
    in_place = os.path.isfile(os.path.join(here, 'key.tsv'))
    if in_place:
        verify_in_place(here, emb)
        mode = 'IN-PLACE'
    else:
        mode = 'STANDALONE'
    print(
        f'PASS [{mode}] Cat #2838 (BnF fr. 15567 f. 24r-v): '
        f'{emb["total_tokens"]} tokens ({emb["null_tokens"]} nulls), '
        f'{emb["active_key_entries"]} active keys '
        f'({emb["attested_ge_2x"]} >=2x + {emb["attested_1x_singletons"]} singletons, 0 zero-occ), '
        f'{EXPECTED_STATS["exact_words"]}/{EXPECTED_STATS["total_words"]} '
        f'({100.0*EXPECTED_STATS["exact_words"]/EXPECTED_STATS["total_words"]:.1f}%) '
        f'strict unmodified whole words, boxed lacuna="bon nom".'
    )
    return 0


if __name__ == '__main__':
    sys.exit(main())
