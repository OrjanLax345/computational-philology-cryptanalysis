#!/usr/bin/env python3
"""Standalone, read-only verifier for the Catalogue #531 follow-up packet
(HStA Darmstadt, D 4 Nr. 343/1 — CC BY 4.0 licence & full bare-ink corpus for
♁/♁̈, Q, X, and 122 across all 33 unique cipher scans).

Runs with Python standard library only, exits 0 with 0 stderr bytes under
`python -W error -B`, both standalone (copied alone into an empty temp dir)
and in-place inside the packet directory.
"""

from __future__ import annotations

import csv
import hashlib
import json
import os
import re
import sys
from datetime import date

CANONICAL_CATALOGUE_ID = 531
CANONICAL_RELATED_ISSUE = 4606
CANONICAL_SHELFMARK = "Hessisches Staatsarchiv Darmstadt, D 4 Nr. 343/1"
CANONICAL_ATTRIBUTION = "Vincent Johansson, assisted by Google Gemini (via Google Antigravity)"
CANONICAL_PACKET_URL = "https://github.com/OrjanLax345/computational-philology-cryptanalysis/tree/main/02_historical_cryptanalysis/submissions/cyphersolver_packets/deep_strike/cat531_person_sentences"
CANONICAL_33_SCANS = ['002', '003', '004', '005', '006', '007', '008', '009', '010', '012', '013', '014', '015', '016', '017', '018', '019', '020', '021', '022', '023', '024', '049', '051', '131', '132', '133', '134', '135', '136', '137', '138', '139']
CANONICAL_TOTAL_ENTRIES = 287
CANONICAL_TOTAL_TOKENS = 964
CANONICAL_YEAR_COUNTS = {
    "1698": 71,
    "1701": 50,
    "1702": 5,
    "1704": 161,
}
CANONICAL_SCAN_023_Q_DATES = ["1704-06-14", "1704-06-20", "1704-06-23"]
CANONICAL_122_ROW_IDS = ["P015", "P017", "P018", "P019", "P020", "P021", "P031", "P050"]
CANONICAL_DARMSTADT_ORB_DATES = ["1698-02-18", "1698-02-22", "1698-02-26"]
GITHUB_COMMENT_HARD_LIMIT = 65536
GITHUB_COMMENT_TARGET_LIMIT = 25000
CANONICAL_COUNTS = {
    "♁": 477,
    "♁̈": 250,
    "Q": 170,
    "X": 58,
    "122": 9,
}
CANONICAL_ENTRY_COUNTS = {
    "♁": 205,
    "♁̈": 151,
    "♁_combined": 269,
    "Q": 118,
    "X": 49,
    "122": 8,
}
CANONICAL_SCAN_COUNTS = {
    "♁_combined": 28,
    "Q": 26,
    "X": 22,
    "122": 3,
}

DOW_NAME = {0: "Mon", 1: "Tue", 2: "Wed", 3: "Thu", 4: "Fri", 5: "Sat", 6: "Sun"}
DOW_SIGN = {0: "☽", 1: "♂", 2: "☿", 3: "♃", 4: "♀", 5: "♄", 6: "☉"}
FORBIDDEN_PATH_RE = re.compile(r"[A-Za-z]:\\[^\s]+")


def julian_dow(y: int, m: int, d: int) -> int:
    """Return Julian calendar weekday (0=Mon .. 6=Sun)."""
    a = (14 - m) // 12
    y2 = y + 4800 - a
    m2 = m + 12 * a - 3
    jdn = d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - 32083
    return jdn % 7


def verify_embedded_invariants() -> None:
    assert CANONICAL_CATALOGUE_ID == 531
    assert CANONICAL_RELATED_ISSUE == 4606
    assert len(CANONICAL_33_SCANS) == 33
    assert "011" not in CANONICAL_33_SCANS and "050" not in CANONICAL_33_SCANS
    assert sum(CANONICAL_COUNTS.values()) == CANONICAL_TOTAL_TOKENS
    assert sum(CANONICAL_YEAR_COUNTS.values()) == CANONICAL_TOTAL_ENTRIES
    assert CANONICAL_COUNTS["122"] == 9 and CANONICAL_ENTRY_COUNTS["122"] == 8
    assert len(CANONICAL_122_ROW_IDS) == 8
    assert CANONICAL_SCAN_COUNTS["122"] == 3

    # Verify core Julian (1698) and Gregorian (1701-1704) calendar anchors
    assert julian_dow(1698, 1, 1) == 5   # Sat
    assert julian_dow(1698, 1, 21) == 4  # Fri (122 abschiedt)
    assert julian_dow(1698, 2, 18) == 4  # Fri (Darmstadt ♁̈ mention 1/3)
    assert julian_dow(1698, 2, 26) == 5  # Sat (122 + zweij frantzosen)
    assert julian_dow(1698, 4, 1) == 4   # Fri
    assert date(1701, 1, 1).weekday() == 5   # Sat
    assert date(1701, 1, 13).weekday() == 3  # Thu (X unwell)
    assert date(1701, 1, 30).weekday() == 6  # Sun (X back at table)
    assert date(1701, 2, 18).weekday() == 4  # Fri (Vorstellungs schreiben)
    assert date(1702, 1, 1).weekday() == 6   # Sun
    assert date(1704, 1, 1).weekday() == 1   # Tue
    assert date(1704, 2, 6).weekday() == 2   # Wed (brasselet)
    assert date(1704, 2, 29).weekday() == 4  # Fri (leap day)
    assert date(1704, 5, 13).weekday() == 1  # Tue (schöne perle)
    assert date(1704, 6, 14).weekday() == 5  # Sat (scan 023 Q)
    assert date(1704, 6, 20).weekday() == 4  # Fri (scan 023 Q)
    assert date(1704, 6, 23).weekday() == 0  # Mon (scan 023 Q)
    assert date(1704, 6, 27).weekday() == 4  # Fri


def check_text_hygiene(path: str, allow_tab: bool = False) -> None:
    with open(path, "rb") as f:
        raw = f.read()
    assert not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM found in {os.path.basename(path)}"
    assert b"\r" not in raw, f"CR byte found in {os.path.basename(path)}"
    text = raw.decode("utf-8")
    for idx, ch in enumerate(text):
        code = ord(ch)
        if code < 32 or (0x7F <= code <= 0x9F):
            if ch == "\n" or (allow_tab and ch == "\t"):
                continue
            raise AssertionError(
                f"Illegal control char U+{code:04X} at offset {idx} in {os.path.basename(path)}"
            )
    if os.path.basename(path) != os.path.basename(__file__):
        m_path = FORBIDDEN_PATH_RE.search(text)
        assert m_path is None, f"Local path {m_path.group(0)!r} in {os.path.basename(path)}"


def verify_packet_directory(base_dir: str) -> None:
    expected_files = [
        "FOLLOWUP_4606_cat531.md",
        "GITHUB_COMMENT_4606.md",
        "LICENSE",
        "REPORT_cat531_followup.md",
        "cat531_followup_verified.json",
        "person_sign_sentences.tsv",
        "verify_cat531_followup.py",
    ]
    actual_entries = sorted(os.listdir(base_dir))
    assert "__pycache__" not in actual_entries, "__pycache__ found in packet directory"
    assert actual_entries == expected_files, f"Unexpected packet entries: {actual_entries}"
    for fname in expected_files:
        fpath = os.path.join(base_dir, fname)
        assert os.path.isfile(fpath), f"Missing file: {fname}"
        check_text_hygiene(
            fpath,
            allow_tab=fname.endswith(".tsv") or fname == "FOLLOWUP_4606_cat531.md",
        )

    with open(os.path.join(base_dir, "cat531_followup_verified.json"), "r", encoding="utf-8") as f:
        data = json.load(f)

    assert data["catalogue_id"] == CANONICAL_CATALOGUE_ID
    assert data["related_issue"] == CANONICAL_RELATED_ISSUE
    assert data["shelfmark"] == CANONICAL_SHELFMARK
    assert data["attribution"] == CANONICAL_ATTRIBUTION
    assert "CC BY 4.0" in data["licensing"]["data_and_tables_license"]
    assert "MIT" in data["licensing"]["code_license"]
    assert "Hessisches Staatsarchiv Darmstadt" in data["licensing"]["archival_exclusion"]

    assert [s["scan"] for s in data["scan_coverage_33"]] == CANONICAL_33_SCANS
    json_entries = data["entries"]
    assert len(json_entries) == CANONICAL_TOTAL_ENTRIES

    with open(os.path.join(base_dir, "person_sign_sentences.tsv"), "r", encoding="utf-8", newline="") as f:
        tsv_rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(tsv_rows) == CANONICAL_TOTAL_ENTRIES

    seen_ids = set()
    seen_dates = set()
    totals = {"♁": 0, "♁̈": 0, "Q": 0, "X": 0, "122": 0}
    entry_counts = {"♁": 0, "♁̈": 0, "♁_combined": 0, "Q": 0, "X": 0, "122": 0}
    scan_sets = {"♁_combined": set(), "Q": set(), "X": set(), "122": set()}
    year_counts = {"1698": 0, "1701": 0, "1702": 0, "1704": 0}
    scan_023_q_dates = []
    darmstadt_orb_dates = []
    entries_by_id = {}

    for idx, (row, js) in enumerate(zip(tsv_rows, json_entries), start=1):
        exp_id = f"P{idx:03d}"
        assert row["row_id"] == exp_id == js["row_id"]
        assert row["row_id"] not in seen_ids
        seen_ids.add(row["row_id"])
        entries_by_id[exp_id] = row

        for col in [
            "sign", "scan", "volume_year", "ms_date_raw", "iso_date",
            "weekday_verified", "full_sentence_bare_ink", "english_gloss",
            "co_occurring_signs", "court_record_clues",
        ]:
            assert row[col] == js[col], f"TSV/JSON mismatch on {exp_id}.{col}"

        assert row["scan"] in CANONICAL_33_SCANS
        assert row["iso_date"] not in seen_dates
        seen_dates.add(row["iso_date"])
        yr = row["iso_date"][:4]
        assert yr in year_counts, f"Unexpected year {yr!r} on {exp_id}"
        year_counts[yr] += 1

        # Calendar weekday check
        y, m, d = map(int, row["iso_date"].split("-"))
        cal = js["calendar"]
        wd = julian_dow(y, m, d) if cal == "Julian" else date(y, m, d).weekday()
        exp_wd_str = f"{DOW_NAME[wd]} ({DOW_SIGN[wd]}, {cal} OK)"
        assert row["weekday_verified"] == exp_wd_str, f"Weekday check failed on {exp_id}"
        assert DOW_SIGN[wd] in row["ms_date_raw"], f"MS weekday sign missing on {exp_id}"

        # Bare-ink token count parity
        txt = row["full_sentence_bare_ink"]
        c_orb_dot = txt.count("♁\u0308")
        c_orb = len(re.findall(r"♁(?!\u0308)", txt))
        c_q = len(re.findall(r"(?<![A-Za-zÄÖÜäöüß])Q(?![A-Za-zÄÖÜäöüß])", txt))
        c_x = len(re.findall(r"(?<![A-Za-zÄÖÜäöüß])X(?![A-Za-zÄÖÜäöüß])", txt))
        c_122 = len(re.findall(r"(?<!\d)122(?!\d)", txt))
        computed = {"♁": c_orb, "♁̈": c_orb_dot, "Q": c_q, "X": c_x, "122": c_122}
        assert computed == js["sign_counts"], f"Token count mismatch on {exp_id}: {computed} vs {js['sign_counts']}"

        exp_sign_str = ";".join(k for k in ["♁", "♁̈", "Q", "X", "122"] if computed[k] > 0)
        assert row["sign"] == exp_sign_str and exp_sign_str != ""

        if row["scan"] == "023" and c_q > 0:
            scan_023_q_dates.append(row["iso_date"])
        if "1698-02-17" <= row["iso_date"] <= "1698-03-06" and (c_orb + c_orb_dot) > 0:
            darmstadt_orb_dates.append(row["iso_date"])

        for k in totals:
            totals[k] += computed[k]
            if computed[k] > 0:
                entry_counts[k] += 1
        if c_orb + c_orb_dot > 0:
            entry_counts["♁_combined"] += 1
            scan_sets["♁_combined"].add(row["scan"])
        for k in ["Q", "X", "122"]:
            if computed[k] > 0:
                scan_sets[k].add(row["scan"])

    assert totals == CANONICAL_COUNTS, f"Totals mismatch: {totals}"
    assert entry_counts == CANONICAL_ENTRY_COUNTS, f"Entry counts mismatch: {entry_counts}"
    assert {k: len(v) for k, v in scan_sets.items()} == CANONICAL_SCAN_COUNTS
    assert year_counts == CANONICAL_YEAR_COUNTS, f"Year counts mismatch: {year_counts}"
    assert data["corpus_summary"]["year_entry_breakdown"] == {
        "1698_Julian": 71,
        "1701_Gregorian": 50,
        "1702_Gregorian": 5,
        "1704_Gregorian": 161,
    }, "JSON year_entry_breakdown mismatch"
    assert scan_023_q_dates == CANONICAL_SCAN_023_Q_DATES, f"Scan 023 Q dates mismatch: {scan_023_q_dates}"
    assert darmstadt_orb_dates == CANONICAL_DARMSTADT_ORB_DATES, f"Darmstadt orb dates mismatch: {darmstadt_orb_dates}"
    assert "[sign]. ♁. lang △. wartensleben" in entries_by_id["P199"]["full_sentence_bare_ink"]

    # Byte-identical inline TSV parity in FOLLOWUP_4606_cat531.md
    with open(os.path.join(base_dir, "FOLLOWUP_4606_cat531.md"), "r", encoding="utf-8") as f:
        followup_text = f.read()
    with open(os.path.join(base_dir, "person_sign_sentences.tsv"), "rb") as f:
        tsv_raw = f.read()
    tsv_sha256 = hashlib.sha256(tsv_raw).hexdigest()
    blocks = re.findall(r"```tsv\n(.*?)```", followup_text, flags=re.DOTALL)
    assert len(blocks) == 1, f"Expected 1 fenced tsv block, got {len(blocks)}"
    assert blocks[0].encode("utf-8") == tsv_raw, "Inline TSV block is not byte-identical to person_sign_sentences.tsv"

    # Load remaining docs
    with open(os.path.join(base_dir, "REPORT_cat531_followup.md"), "r", encoding="utf-8") as f:
        report_text = f.read()
    with open(os.path.join(base_dir, "GITHUB_COMMENT_4606.md"), "r", encoding="utf-8") as f:
        gh_text = f.read()
    with open(os.path.join(base_dir, "LICENSE"), "r", encoding="utf-8") as f:
        lic_text = f.read()

    # Cross-document parity assertions (scan 023 Q dates, year counts, Darmstadt 3 mentions, P199 snippet, all 8 '122' entries)
    q_expl = data["reconciliation_vs_4606_symbol_inventory"]["CIPHER_CODE_Q"]["explanation"]
    assert "14, 20, 23 Jun 1704" in q_expl and "13, 18, 23 Jun 1704" not in q_expl
    for name, txt in [
        ("FOLLOWUP_4606_cat531.md", followup_text),
        ("REPORT_cat531_followup.md", report_text),
        ("GITHUB_COMMENT_4606.md", gh_text),
    ]:
        assert "14, 20, 23 Jun 1704" in txt, f"Missing exact scan 023 Q dates in {name}"
        assert "13, 18, 23 Jun 1704" not in txt, f"Stale scan 023 Q dates found in {name}"

    assert "`1698` (`71` entries" in report_text
    assert "`1701` (`50` entries)" in report_text and "`1701` (`49` entries)" not in report_text
    assert "`1702` (`5` entries)" in report_text
    assert "`1704` (`161` entries)" in report_text and "`1704` (`162` entries)" not in report_text
    assert "only 3 brief mentions on `18`, `22` & `26 Feb`" in report_text
    assert "only 2 brief mentions" not in report_text
    assert "`[sign]. ♁. lang △. wartensleben`" in report_text
    assert "`hat ♁ lang △ wartensleben`" not in report_text

    # All 8 dated 122 entries verbatim in FOLLOWUP header, REPORT, and GITHUB_COMMENT
    followup_header = followup_text.split("<details>", 1)[0]
    for rid in CANONICAL_122_ROW_IDS:
        sentence = entries_by_id[rid]["full_sentence_bare_ink"]
        for name, txt in [
            ("FOLLOWUP_4606_cat531.md (header)", followup_header),
            ("REPORT_cat531_followup.md", report_text),
            ("GITHUB_COMMENT_4606.md", gh_text),
        ]:
            assert f"**{rid} (" in txt, f"Missing {rid} entry in {name}"
            assert sentence in txt, f"Non-verbatim {rid} sentence in {name}"

    # GitHub comment bounds, SHA-256, packet URL, year counts, and Darmstadt count
    assert len(gh_text) <= GITHUB_COMMENT_HARD_LIMIT, f"GITHUB_COMMENT_4606.md exceeds GitHub 65,536-char limit ({len(gh_text)})"
    assert len(gh_text) <= GITHUB_COMMENT_TARGET_LIMIT, f"GITHUB_COMMENT_4606.md exceeds 25,000-char target ({len(gh_text)})"
    assert tsv_sha256 in gh_text, f"Missing person_sign_sentences.tsv SHA-256 ({tsv_sha256}) in GITHUB_COMMENT_4606.md"
    assert CANONICAL_PACKET_URL in gh_text, "Missing packet repository URL in GITHUB_COMMENT_4606.md"
    for needle in ["`1698` Julian (`71` entries", "`1701` Gregorian (`50` entries)", "`1702` Gregorian (`5` entries)", "`1704` Gregorian (`161` entries", "only 3 brief `♁̈` mentions on `18`, `22` & `26 Feb`"]:
        assert needle in gh_text, f"Missing {needle!r} in GITHUB_COMMENT_4606.md"

    # License & attribution checks across all docs
    for name, txt in [
        ("FOLLOWUP_4606_cat531.md", followup_text),
        ("GITHUB_COMMENT_4606.md", gh_text),
        ("REPORT_cat531_followup.md", report_text),
        ("LICENSE", lic_text),
    ]:
        for needle in ["CC BY 4.0", "MIT", "symbol_inventory.tsv", "person_sign_sentences.tsv", "Hessisches Staatsarchiv Darmstadt", CANONICAL_ATTRIBUTION]:
            assert needle in txt, f"Missing {needle!r} in {name}"


def main() -> int:
    verify_embedded_invariants()
    base_dir = os.path.dirname(os.path.abspath(__file__))
    if os.path.isfile(os.path.join(base_dir, "cat531_followup_verified.json")):
        verify_packet_directory(base_dir)
        print(
            f"[IN-PLACE PASS] Cat #{CANONICAL_CATALOGUE_ID} (#{CANONICAL_RELATED_ISSUE} follow-up): "
            f"33/33 unique cipher scans audited, {CANONICAL_TOTAL_ENTRIES} dated bare-ink entries "
            f"({CANONICAL_TOTAL_TOKENS} tokens: ♁={CANONICAL_COUNTS['♁']}, ♁̈={CANONICAL_COUNTS['♁̈']}, "
            f"Q={CANONICAL_COUNTS['Q']}, X={CANONICAL_COUNTS['X']}, 122={CANONICAL_COUNTS['122']}), "
            f"287/287 weekdays verified, byte-identical inline TSV & CC BY 4.0/MIT scopes passed."
        )
    else:
        print(
            f"[STANDALONE PASS] Cat #{CANONICAL_CATALOGUE_ID} (#{CANONICAL_RELATED_ISSUE} follow-up): "
            f"embedded invariants verified (33 unique cipher scans, {CANONICAL_TOTAL_ENTRIES} dated entries, "
            f"{CANONICAL_TOTAL_TOKENS} tokens, Julian 1698 + Gregorian 1701-1704 calendar anchors)."
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
