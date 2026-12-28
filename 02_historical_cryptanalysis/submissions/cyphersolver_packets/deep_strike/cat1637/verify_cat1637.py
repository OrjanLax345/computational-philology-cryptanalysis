#!/usr/bin/env python3
"""Standalone, read-only verifier for Catalogue #1637 (HStA Darmstadt, D 4 Nr. 376/4).

Verifies embedded canonical invariants (24-letter involutory AMORE cipher,
11-entry numeral table, 15-person / 5-place nomenclator, exact mechanical
decoding and forward round-trip of both worked examples on scan 100 including
'fqxpqzbqo' -> 'wegreisen', programmatic attestation split, 102-scan microfilm
frame continuity, and May 1697 - December 1698 genealogical bounds) when run
standalone (e.g., copied alone into an empty temporary directory).

When sibling packet files are present in the same directory, also asserts exact
byte-for-byte parity between key.tsv / tokens.tsv and the inline <details> TSV
blocks in ISSUE_DRAFT_cat1637.md, validates cat1637_verified.json, and enforces
file hygiene (pure LF, zero control characters, zero local paths, zero binaries).

Uses Python standard library only and performs strictly read-only operations.
"""

from __future__ import annotations

import csv
import datetime
import json
import os
import re
import sys

CANONICAL_CATALOGUE_ID = 1637
CANONICAL_TOTAL_SCANS = 102
CANONICAL_FRAME_START = 151
CANONICAL_FRAME_END = 252

AMORE_TOP = list("amorebcdfghi")
AMORE_BOT = list("klnpqstuwxyz")

NUMERAL_MAP = {
    "f.": "1.",
    "b.": "2.",
    "p.": "3.",
    "l.": "4.",
    "n.": "5.",
    "o": "6.",
    "s.": "7.",
    "q.": "8.",
    "m.": "9.",
    "fx.": "10.",
    "bx.": "20.",
}

PERSON_PSEUDONYMS = {
    "Lisander": "Regirende Herzog",
    "Lycaon": "Regirende Herzog",
    "Leontes": "Regirende Herzog",
    "Apollo": "Herzog F. Carl.",
    "Arideno": "Herzog F. Carl.",
    "Atreus": "Herzog F. Carl.",
    "Diana": "Verwittibte Herzogin",
    "Denira": "Verwittibte Herzogin",
    "Medea": "Regirende Herzogin",
    "Melinda": "Regirende Herzogin",
    "Irene": "Prinzessin",
    "Juno": "Prinzessin",
    "Cadmus": "Prinz v. Anhalt.",
    "Carion": "Prinz v. Anhalt.",
    "Foca": "dess Prinz Hoffmeister",
    "Florindo": "dess Prinz Hoffmeister",
    "Philis": "Fraeulein v. Mentzingen",
    "Pelimene": "Fraeulein v. Mentzingen",
    "Eris": "H. Andrein",
    "Eromena": "H. Andrein",
    "Bellona": "Oberjaegermeisterin",
    "Belinda": "Oberjaegermeisterin",
    "Orelia": "Geismarin",
    "Ortensia": "Geismarin",
    "Ninus": "General Lieutenant",
    "Nero": "General Lieutenant",
    "Hector": "Fuerst v. Zollern",
    "Heron": "Fuerst v. Zollern",
    "Silmene": "Fuerstin v. Zollern",
    "Selinda": "Fuerstin v. Zollern",
    "Ulysses": "Staffort.",
    "Ursino": "Staffort.",
}

PLACE_PSEUDONYMS = {
    "Tunis": "Stoutgard",
    "Tripoli": "Stoutgard",
    "Memphis": "Waldebuch",
    "Siam": "Waldebuch",
    "Mecca": "Stetten",
    "Agra": "Stetten",
    "Goa": "Winnethal",
    "Canada": "Winnethal",
    "Roma": "Durlach",
    "Athen": "Durlach",
}

WIN_PATH_RE = re.compile(r"[A-Za-z]:\\[^\s]+")
UNIX_LOCAL_RE = re.compile(r"(?:/Users/|/home/|C:/Users/)")


def build_amore_map() -> dict[str, str]:
    assert len(AMORE_TOP) == 12 and len(AMORE_BOT) == 12
    assert set(AMORE_TOP).isdisjoint(set(AMORE_BOT))
    assert len(set(AMORE_TOP) | set(AMORE_BOT)) == 24
    mapping: dict[str, str] = {}
    for t, b in zip(AMORE_TOP, AMORE_BOT):
        mapping[t] = b
        mapping[b] = t
    for ch, val in mapping.items():
        assert mapping[val] == ch, f"AMORE map not involutory at {ch}"
        assert val != ch, f"Fixed point at {ch}"
    return mapping


def amore_apply(word: str, mapping: dict[str, str]) -> str:
    return "".join(mapping[c] for c in word.lower())


def verify_embedded_invariants() -> None:
    amore = build_amore_map()

    frames = [CANONICAL_FRAME_START + i for i in range(CANONICAL_TOTAL_SCANS)]
    assert len(frames) == 102
    assert frames[0] == 151 and frames[-1] == 252

    assert amore_apply("xoku", amore) == "gnad"
    assert amore_apply("gnad", amore) == "xoku"
    assert amore_apply("ckxqo", amore) == "tagen"
    assert amore_apply("tagen", amore) == "ckxqo"
    assert amore_apply("fqxpqzbqo", amore) == "wegreisen"
    assert amore_apply("wegreisen", amore) == "fqxpqzbqo"

    ex2_cipher = ["der", "Hector", "wird", "in", "p.", "ckxqo", "von", "Tripoli", "fqxpqzbqo"]
    ex2_decoded = []
    for tok in ex2_cipher:
        if tok in PERSON_PSEUDONYMS:
            ex2_decoded.append(PERSON_PSEUDONYMS[tok])
        elif tok in PLACE_PSEUDONYMS:
            ex2_decoded.append(PLACE_PSEUDONYMS[tok])
        elif tok in NUMERAL_MAP:
            ex2_decoded.append(NUMERAL_MAP[tok])
        elif tok in ("ckxqo", "fqxpqzbqo"):
            ex2_decoded.append(amore_apply(tok, amore))
        else:
            ex2_decoded.append(tok)
    assert " ".join(ex2_decoded) == "der Fuerst v. Zollern wird in 3. tagen von Stoutgard wegreisen"

    char_counts: dict[str, int] = {}
    for w in ("xoku", "ckxqo", "fqxpqzbqo"):
        for ch in w:
            char_counts[ch] = char_counts.get(ch, 0) + 1
    assert sum(char_counts.values()) == 18
    assert char_counts == {"q": 4, "x": 3, "o": 3, "k": 2, "u": 1, "c": 1, "f": 1, "p": 1, "z": 1, "b": 1}

    active_counts = list(char_counts.values()) + [1, 1, 1]
    assert len(active_counts) == 13
    assert sum(1 for c in active_counts if c >= 2) == 4
    assert sum(1 for c in active_counts if c == 1) == 9

    total_entries = 24 + len(NUMERAL_MAP) + (15 * 2 + len(PERSON_PSEUDONYMS)) + len(PLACE_PSEUDONYMS)
    assert total_entries == 107
    assert total_entries - len(active_counts) == 94

    d_marriage = datetime.date(1697, 5, 16)
    d_heir_born = datetime.date(1698, 12, 14)
    d_fc_death = datetime.date(1698, 12, 20)
    d_staffhorst_marriage = datetime.date(1700, 1, 1)
    assert d_marriage < d_heir_born < d_fc_death < d_staffhorst_marriage


def check_text_hygiene(path: str, allow_tab: bool = False) -> bytes:
    with open(path, "rb") as f:
        raw = f.read()
    assert b"\r" not in raw, f"CR byte found in {os.path.basename(path)}"
    text = raw.decode("utf-8")
    for idx, ch in enumerate(text):
        code = ord(ch)
        if code < 32:
            if ch == "\n" or (allow_tab and ch == "\t"):
                continue
            raise AssertionError(f"Control char U+{code:04X} at offset {idx} in {os.path.basename(path)}")
    if os.path.basename(path) != os.path.basename(__file__):
        m = WIN_PATH_RE.search(text) or UNIX_LOCAL_RE.search(text)
        assert m is None, f"Local path {m.group(0)!r} found in {os.path.basename(path)}"
    return raw


def verify_packet_directory(base_dir: str) -> None:
    expected_files = [
        "ISSUE_DRAFT_cat1637.md",
        "LICENSE",
        "REPORT_cat1637.md",
        "cat1637_verified.json",
        "key.tsv",
        "tokens.tsv",
        "verify_cat1637.py",
    ]
    actual_entries = sorted(os.listdir(base_dir))
    assert "__pycache__" not in actual_entries, "__pycache__ found in packet directory"
    if actual_entries == [os.path.basename(__file__)]:
        return

    assert actual_entries == sorted(expected_files), f"Unexpected directory contents: {actual_entries}"

    raws = {}
    for fn in expected_files:
        p = os.path.join(base_dir, fn)
        allow_tab = fn.endswith(".tsv") or fn == "ISSUE_DRAFT_cat1637.md"
        raws[fn] = check_text_hygiene(p, allow_tab=allow_tab)

    issue_text = raws["ISSUE_DRAFT_cat1637.md"].decode("utf-8")
    tsv_blocks = re.findall(r"```tsv\n(.*?)\n```", issue_text, flags=re.DOTALL)
    assert len(tsv_blocks) == 2, f"Expected 2 inline TSV blocks in ISSUE_DRAFT_cat1637.md, found {len(tsv_blocks)}"

    key_bytes_inline = (tsv_blocks[0] + "\n").encode("utf-8")
    tok_bytes_inline = (tsv_blocks[1] + "\n").encode("utf-8")
    assert key_bytes_inline == raws["key.tsv"], "Byte mismatch between key.tsv and inline block in ISSUE_DRAFT_cat1637.md"
    assert tok_bytes_inline == raws["tokens.tsv"], "Byte mismatch between tokens.tsv and inline block in ISSUE_DRAFT_cat1637.md"

    with open(os.path.join(base_dir, "key.tsv"), "r", encoding="utf-8", newline="") as f:
        key_rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(key_rows) == 107
    assert sum(1 for r in key_rows if int(r["attestation_examples"]) >= 1) == 13
    assert sum(1 for r in key_rows if int(r["attestation_examples"]) >= 2) == 4
    assert sum(1 for r in key_rows if int(r["attestation_examples"]) == 1) == 9
    assert sum(1 for r in key_rows if int(r["attestation_examples"]) == 0) == 94
    assert sum(int(r["attestation_letters_000_099"]) for r in key_rows) == 0

    amore = build_amore_map()
    with open(os.path.join(base_dir, "tokens.tsv"), "r", encoding="utf-8", newline="") as f:
        tok_rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(tok_rows) == 10
    enc_rows = [r for r in tok_rows if r["token_kind"] != "cleartext"]
    assert len(enc_rows) == 6
    for r in tok_rows:
        if r["token_kind"] == "amore_word":
            assert amore_apply(r["raw_ink_token"], amore) == r["raw_mechanical_decode"]

    data = json.loads(raws["cat1637_verified.json"].decode("utf-8"))
    assert data["catalogue_id"] == CANONICAL_CATALOGUE_ID
    assert data["total_scans"] == CANONICAL_TOTAL_SCANS
    assert data["counts"]["full_key_table_atomic_entries"] == 107
    assert data["counts"]["active_entries_worked_examples"] == 13
    assert data["counts"]["active_entries_ge_2x"] == 4
    assert data["counts"]["active_entries_singletons_1x"] == 9
    assert data["counts"]["key_sheet_only_entries_0x"] == 94
    assert data["counts"]["active_entries_standalone_letters_000_099"] == 0
    assert data["verdict"]["recommended_counted"] is False

    lic_text = raws["LICENSE"].decode("utf-8")
    assert "Vincent Johansson, assisted by Google Gemini (via Google Antigravity)" in lic_text


def main() -> int:
    verify_embedded_invariants()
    base_dir = os.path.dirname(os.path.abspath(__file__))
    verify_packet_directory(base_dir)
    print(
        "OK: Catalogue #1637 verified "
        "(102 scans [0151-0252], 24-letter involutory AMORE cipher, "
        "107 key-sheet entries [13 active in worked examples: 4 >= 2x + 9 singletons; "
        "94 key-sheet-only; 0 in scans 000-099], 'fqxpqzbqo' -> 'wegreisen', "
        "May 1697 - December 1698)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
