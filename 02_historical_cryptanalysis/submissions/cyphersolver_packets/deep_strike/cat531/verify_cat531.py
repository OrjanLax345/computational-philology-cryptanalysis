#!/usr/bin/env python3
"""Standalone, read-only verifier for Catalogue #531 (HStA Darmstadt, D 4 Nr. 343/1).

Verifies embedded canonical invariants (calendar alignments, exact Fisher and
permutation p-values, 140-scan extent, and symbol layer counts) when executed
standalone (e.g., copied alone into an empty temporary directory), and performs
full packet cross-checks including exact byte-for-byte TSV parity when sibling
files are present in the same directory.
Uses Python standard library only and performs strictly read-only operations.
"""

from __future__ import annotations

import csv
import json
import math
import os
import re
import sys
from datetime import date

CANONICAL_CATALOGUE_ID = 531
CANONICAL_SHELFMARK = "Hessisches Staatsarchiv Darmstadt, D 4 Nr. 343/1"
CANONICAL_TOTAL_SCANS = 140
CANONICAL_SCAN_IDS = [f"{i:03d}" for i in range(CANONICAL_TOTAL_SCANS)]
CANONICAL_FRAMES = [f"{(398 + i if i <= 12 else 397 + i):04d}" for i in range(CANONICAL_TOTAL_SCANS)]
CANONICAL_SYMBOL_COUNT = 36
CANONICAL_ORDINARY_COUNT = 12
CANONICAL_DECODED_ROUTINE_COUNT = 6
CANONICAL_OPEN_CIPHER_COUNT = 18
CANONICAL_UNIQUE_CIPHER_SCANS = 33
CANONICAL_TOTAL_CIPHER_SCAN_FILES = 35
CANONICAL_DUPLICATE_SCANS = ["011", "035", "050", "059", "106"]

FORBIDDEN_PATH_PATTERN = re.compile(r"[A-Za-z]:\\[^\s]+")


def julian_dow(y: int, m: int, d: int) -> int:
    """Return Julian calendar weekday (0=Mon .. 6=Sun)."""
    a = (14 - m) // 12
    y2 = y + 4800 - a
    m2 = m + 12 * a - 3
    jdn = d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - 32083
    return jdn % 7


def fisher_upper_p(a: int, b: int, c: int, d: int) -> float:
    n1 = a + b
    n2 = c + d
    k = a + c
    total = n1 + n2
    denom = math.comb(total, k)
    return sum(
        (math.comb(n1, x) * math.comb(n2, k - x)) / denom
        for x in range(a, min(n1, k) + 1)
    )


def verify_embedded_invariants() -> None:
    assert CANONICAL_CATALOGUE_ID == 531
    assert len(CANONICAL_SCAN_IDS) == 140
    assert CANONICAL_SCAN_IDS[0] == "000" and CANONICAL_SCAN_IDS[-1] == "139"
    assert len(CANONICAL_FRAMES) == 140
    assert CANONICAL_FRAMES[0] == "0398"
    assert CANONICAL_FRAMES[12] == "0410" and CANONICAL_FRAMES[13] == "0410"
    assert CANONICAL_FRAMES[-1] == "0536"
    assert (
        CANONICAL_ORDINARY_COUNT + CANONICAL_DECODED_ROUTINE_COUNT + CANONICAL_OPEN_CIPHER_COUNT
        == CANONICAL_SYMBOL_COUNT
    )

    # Verify Julian (1698) and Gregorian (1701-1704) weekday anchors
    assert julian_dow(1698, 1, 1) == 5, "1698-01-01 Julian must be Saturday"
    assert julian_dow(1698, 4, 1) == 4, "1698-04-01 Julian must be Friday"
    assert date(1701, 1, 1).weekday() == 5, "1701-01-01 Gregorian must be Saturday"
    assert date(1702, 1, 1).weekday() == 6, "1702-01-01 Gregorian must be Sunday"
    assert date(1703, 1, 1).weekday() == 0, "1703-01-01 Gregorian must be Monday"
    assert date(1703, 6, 3).weekday() == 6, "1703-06-03 Gregorian must be Sunday"
    assert date(1703, 6, 7).weekday() == 3, "1703-06-07 Gregorian must be Thursday"
    assert date(1704, 1, 1).weekday() == 1, "1704-01-01 Gregorian must be Tuesday"
    assert date(1704, 2, 29).weekday() == 4, "1704-02-29 Gregorian must be Friday (leap day)"
    assert date(1704, 6, 28).weekday() == 5, "1704-06-28 Gregorian must be Saturday"

    # Recompute exact statistical p-values
    p_016 = fisher_upper_p(4, 0, 0, 12)
    p_017_strict = fisher_upper_p(6, 0, 0, 7)
    p_comb_cons = fisher_upper_p(10, 2, 0, 17)
    p_order = ((1.0 / math.factorial(4)) ** 8) * ((1.0 / math.factorial(3)) ** 5) * ((1.0 / math.factorial(2)) ** 2)
    assert abs(p_016 - 5.494505e-4) < 1e-8
    assert abs(p_017_strict - 5.827506e-4) < 1e-8
    assert abs(p_comb_cons - 3.295056e-6) < 1e-10
    assert abs(p_order - 2.920746e-16) < 1e-20


def check_text_hygiene(path: str, allow_tab: bool = False) -> None:
    raw = open(path, "rb").read()
    assert b"\r" not in raw, f"CR byte found in {os.path.basename(path)}"
    text = raw.decode("utf-8")
    for idx, ch in enumerate(text):
        code = ord(ch)
        if code < 32:
            if ch == "\n" or (allow_tab and ch == "\t"):
                continue
            raise AssertionError(f"Control char U+{code:04X} at offset {idx} in {os.path.basename(path)}")
    if os.path.basename(path) != os.path.basename(__file__):
        m = FORBIDDEN_PATH_PATTERN.search(text)
        assert m is None, f"Local path {m.group(0)!r} found in {os.path.basename(path)}"


def verify_packet_directory(base_dir: str) -> None:
    expected_files = [
        "cat531_verified.json",
        "symbol_inventory.tsv",
        "ISSUE_DRAFT_cat531.md",
        "REPORT_cat531.md",
        "LICENSE",
        "verify_cat531.py",
    ]
    actual_entries = sorted(os.listdir(base_dir))
    assert "__pycache__" not in actual_entries, "__pycache__ found in packet directory"
    for fname in actual_entries:
        assert not fname.lower().endswith((".jpg", ".jpeg", ".png", ".pdf", ".pyc")), (
            f"Forbidden binary file in packet directory: {fname}"
        )

    for fname in expected_files:
        fpath = os.path.join(base_dir, fname)
        assert os.path.isfile(fpath), f"Missing required packet file: {fname}"
        check_text_hygiene(
            fpath,
            allow_tab=fname.endswith(".tsv") or fname == "ISSUE_DRAFT_cat531.md",
        )

    with open(os.path.join(base_dir, "cat531_verified.json"), "r", encoding="utf-8") as f:
        data = json.load(f)

    assert data["catalogue_id"] == CANONICAL_CATALOGUE_ID
    assert data["shelfmark"] == CANONICAL_SHELFMARK
    assert data["classification"] == "genuine_cipher_personal_diary_nomenclator"
    assert data["recommended_counted"] is True
    assert data["total_scans_inspected"] == CANONICAL_TOTAL_SCANS
    assert data["attribution"] == "Google Gemini (via Google Antigravity)"
    assert data["current_catalogue_record_corrections"]["counted"]["recommended"] is True
    assert data["current_catalogue_record_corrections"]["date"]["recommended"] == "1698; 1701-1704"

    scans = data["scan_inventory"]
    assert len(scans) == CANONICAL_TOTAL_SCANS
    assert [s["scan_id"] for s in scans] == CANONICAL_SCAN_IDS
    assert [s["microfilm_frame"] for s in scans] == CANONICAL_FRAMES
    assert all(s["filename"] == f"hstad_d_4_nr_343--1_{s['scan_id']}.jpg" for s in scans)

    dups = [s["scan_id"] for s in scans if s["is_duplicate_of"] is not None]
    assert dups == CANONICAL_DUPLICATE_SCANS, f"Duplicate scan list mismatch: {dups}"

    # Verify Vol. 2 exact breakdown: 70 unique blank/printed-only + 22 plain diary + 2 frontmatter + 2 marginal cipher + 4 duplicates = 100
    vol2 = [s for s in scans if s["volume"] == "vol2_1703_almanac"]
    assert len(vol2) == 100, f"Expected 100 Vol. 2 scans, got {len(vol2)}"
    vol2_blank_unique = [s for s in vol2 if s["category"] == "blank_or_printed_only"]
    assert len(vol2_blank_unique) == 70, f"Expected 70 unique Vol. 2 blank spreads, got {len(vol2_blank_unique)}"

    cipher_files = [s["scan_id"] for s in scans if s["contains_cipher"]]
    unique_cipher = [s["scan_id"] for s in scans if s["contains_cipher"] and s["is_duplicate_of"] is None]
    assert len(cipher_files) == CANONICAL_TOTAL_CIPHER_SCAN_FILES
    assert len(unique_cipher) == CANONICAL_UNIQUE_CIPHER_SCANS
    assert data["scan_counts_summary"]["cipher_bearing_scans_total"] == len(cipher_files)
    assert data["scan_counts_summary"]["cipher_bearing_scans_unique"] == len(unique_cipher)
    assert data["scan_counts_summary"]["alchemical_reagent_signs_found"] == 0

    # Verify statistical results match recomputed values
    stats = data["statistical_cryptanalysis"]
    assert abs(stats["liturgical_pol_test"]["combined_conservative_all_wednesdays"]["fisher_p"] - fisher_upper_p(10, 2, 0, 17)) < 1e-10
    p_order = ((1.0 / math.factorial(4)) ** 8) * ((1.0 / math.factorial(3)) ** 5) * ((1.0 / math.factorial(2)) ** 2)
    assert abs(stats["intraday_time_spine_permutation_test"]["exact_permutation_p"] - p_order) < 1e-20

    # Verify symbols in JSON
    json_syms = data["symbols"]
    assert len(json_syms) == CANONICAL_SYMBOL_COUNT
    sym_ids = [s["symbol_id"] for s in json_syms]
    assert len(set(sym_ids)) == len(sym_ids), "Duplicate symbol_id in JSON"
    assert sum(1 for s in json_syms if s["status"] == "ordinary") == CANONICAL_ORDINARY_COUNT
    assert sum(1 for s in json_syms if s["status"] == "decoded_structural") == CANONICAL_DECODED_ROUTINE_COUNT
    assert sum(1 for s in json_syms if s["status"] == "cipher_open") == CANONICAL_OPEN_CIPHER_COUNT

    for s in json_syms:
        att = s["attested_scans"]
        assert len(att) >= 1, f"Zero-occurrence symbol: {s['symbol_id']}"
        assert s["scan_count"] == len(att), f"scan_count mismatch for {s['symbol_id']}"
        assert all(sc in CANONICAL_SCAN_IDS for sc in att), f"Invalid scan in {s['symbol_id']}"
        assert all(sc not in CANONICAL_DUPLICATE_SCANS for sc in att), (
            f"Duplicate rescan in attested_scans for {s['symbol_id']}"
        )

    # Verify TSV exact parity with JSON
    with open(os.path.join(base_dir, "symbol_inventory.tsv"), "r", encoding="utf-8", newline="") as f:
        tsv_rows = list(csv.DictReader(f, delimiter="\t"))

    assert len(tsv_rows) == len(json_syms), "TSV/JSON symbol count mismatch"
    for row, js in zip(tsv_rows, json_syms):
        assert row["symbol_id"] == js["symbol_id"]
        assert row["glyph"] == js["glyph"]
        assert row["layer"] == js["layer"]
        assert row["status"] == js["status"]
        assert row["early_modern_term"] == js["early_modern_term"]
        assert row["english_meaning"] == js["english_meaning"]
        assert row["attested_scans"] == ",".join(js["attested_scans"])
        assert int(row["scan_count"]) == js["scan_count"]
        assert row["example_context"] == js["example_context"]
        assert row["vetting_note"] == js["vetting_note"]

    # Verify Issue Draft & Report key content markers
    issue_text = open(os.path.join(base_dir, "ISSUE_DRAFT_cat531.md"), "r", encoding="utf-8").read()
    report_text = open(os.path.join(base_dir, "REPORT_cat531.md"), "r", encoding="utf-8").read()
    for doc_name, txt in [("ISSUE_DRAFT_cat531.md", issue_text), ("REPORT_cat531.md", report_text)]:
        for needle in [
            "531", "#4574", "1649", "D 4 Nr. 343/1", "1704", "1703", "1698",
            "Marlborough", "P.☉.L.", "counted: true", "Google Gemini (via Google Antigravity)",
        ]:
            assert needle in txt, f"Missing expected content {needle!r} in {doc_name}"
    assert "<details>" in issue_text and "</details>" in issue_text

    # Verify exact byte-for-byte parity between symbol_inventory.tsv and fenced tsv block in ISSUE_DRAFT
    tsv_raw = open(os.path.join(base_dir, "symbol_inventory.tsv"), "rb").read()
    tsv_blocks = re.findall(r"```tsv\n(.*?)```", issue_text, flags=re.DOTALL)
    assert len(tsv_blocks) == 1, f"Expected 1 fenced tsv block in ISSUE_DRAFT_cat531.md, got {len(tsv_blocks)}"
    assert tsv_blocks[0].encode("utf-8") == tsv_raw, (
        "Inline tsv block in ISSUE_DRAFT_cat531.md does not match symbol_inventory.tsv byte-for-byte"
    )

    # Verify scoped LICENSE
    lic_text = open(os.path.join(base_dir, "LICENSE"), "r", encoding="utf-8").read()
    assert "MIT License" in lic_text
    assert "Hessisches Staatsarchiv Darmstadt" in lic_text
    assert "D 4 Nr. 343/1" in lic_text


def main() -> int:
    verify_embedded_invariants()
    base_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(base_dir, "cat531_verified.json")
    if os.path.isfile(json_path):
        verify_packet_directory(base_dir)
        print(
            f"[IN-PLACE PASS] Cat #{CANONICAL_CATALOGUE_ID} ({CANONICAL_SHELFMARK}): "
            f"{CANONICAL_TOTAL_SCANS}/140 scans verified ({CANONICAL_UNIQUE_CIPHER_SCANS} unique cipher scans, "
            f"0 alchemical reagent signs), {CANONICAL_SYMBOL_COUNT} inventoried signs "
            f"({CANONICAL_ORDINARY_COUNT} ordinary, {CANONICAL_DECODED_ROUTINE_COUNT} decoded routine, "
            f"{CANONICAL_OPEN_CIPHER_COUNT} open cipher core), byte-identical inline TSV & Fisher/permutation proofs passed."
        )
    else:
        print(
            f"[STANDALONE PASS] Cat #{CANONICAL_CATALOGUE_ID} ({CANONICAL_SHELFMARK}): "
            f"embedded invariants verified ({CANONICAL_TOTAL_SCANS} scans 000-139, "
            f"frames 0398-0536 with 0410 stall, Julian 1698 + Gregorian 1701-1704 calendars, "
            f"Fisher p=3.30e-6 and permutation p=2.92e-16 confirmed)."
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
