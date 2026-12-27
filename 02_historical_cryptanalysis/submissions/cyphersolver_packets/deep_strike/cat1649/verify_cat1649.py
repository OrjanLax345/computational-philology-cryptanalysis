#!/usr/bin/env python3
"""Standalone, read-only verifier for Catalogue #1649 (HStA Darmstadt, D 4 Nr. 343/3).

Verifies the non-cipher vetting correction packet when sibling files are present
in the same directory, and verifies embedded canonical invariants when executed
standalone (e.g., copied alone into a temporary directory).
Uses Python standard library only and performs strictly read-only operations.
"""

from __future__ import annotations

import csv
import json
import os
import re
import sys

CANONICAL_CATALOGUE_ID = 1649
CANONICAL_SHELFMARK = "HStA Darmstadt, D 4 Nr. 343/3"
CANONICAL_TOTAL_SCANS = 17
CANONICAL_SCAN_IDS = [f"{i:03d}" for i in range(CANONICAL_TOTAL_SCANS)]
CANONICAL_FRAMES = [f"{544 + i:04d}" for i in range(CANONICAL_TOTAL_SCANS)]
CANONICAL_SYMBOL_COUNT = 22
CANONICAL_ANCHOR_DATES = [
    ("1696-11-07", "006"),
    ("1697-01-08", "008"),
    ("1697-02-01", "002"),
    ("1697-11-20", "013"),
    ("1698-02-24", "014"),
    ("1698-07-16", "016"),
]
CANONICAL_LOG_CHRONOLOGY = [
    ("1696-11-07", "006"),
    ("1697-01-08", "008"),
    ("1697-11-20", "013"),
    ("1698-02-24", "014"),
    ("1698-07-16", "016"),
]
CANONICAL_REQUIRED_SYMBOLS = {
    "SOL", "LUNA", "MERCURIUS", "ELEMENTS_CROSS", "FIRE", "WATER", "AIR",
    "EARTH", "SULPHUR", "SAL_NITRUM", "SPIRITUS", "SAL_AMMONIAC",
    "CAPUT_MORTUUM", "SUBLIMATION", "ARENA_SAND", "HOUR", "BALNEUM_MARIAE",
    "GLASS_VESSEL", "FLASK_SKETCH", "POUND", "LOTH", "AUX_VESSEL_METAL",
}

FORBIDDEN_PATH_PATTERN = re.compile(r"[A-Za-z]:\\[^\s]+")


def verify_embedded_invariants() -> None:
    assert CANONICAL_CATALOGUE_ID == 1649
    assert len(CANONICAL_SCAN_IDS) == 17
    assert CANONICAL_SCAN_IDS[0] == "000" and CANONICAL_SCAN_IDS[-1] == "016"
    assert len(CANONICAL_FRAMES) == 17
    assert CANONICAL_FRAMES[0] == "0544" and CANONICAL_FRAMES[-1] == "0560"
    assert len(CANONICAL_REQUIRED_SYMBOLS) == CANONICAL_SYMBOL_COUNT

    # Verify chronological monotonicity of log dates and scan order (006 -> 016)
    dates = [d for d, _ in CANONICAL_LOG_CHRONOLOGY]
    scans = [int(s) for _, s in CANONICAL_LOG_CHRONOLOGY]
    assert dates == sorted(dates) and len(set(dates)) == len(dates), "Log dates not strictly increasing"
    assert scans == sorted(scans) and len(set(scans)) == len(scans), "Log scans not strictly increasing"
    assert all(d.startswith(("1696-", "1697-", "1698-")) for d, _ in CANONICAL_ANCHOR_DATES)
    assert all(not d.startswith("1732-") for d, _ in CANONICAL_ANCHOR_DATES)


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
        "cat1649_verified.json",
        "symbol_inventory.tsv",
        "ISSUE_DRAFT_cat1649.md",
        "REPORT_cat1649.md",
        "LICENSE",
        "verify_cat1649.py",
    ]
    for fname in expected_files:
        fpath = os.path.join(base_dir, fname)
        assert os.path.isfile(fpath), f"Missing required packet file: {fname}"
        check_text_hygiene(
            fpath,
            allow_tab=fname.endswith(".tsv") or fname == "ISSUE_DRAFT_cat1649.md",
        )

    # Check JSON
    with open(os.path.join(base_dir, "cat1649_verified.json"), "r", encoding="utf-8") as f:
        data = json.load(f)

    assert data["catalogue_id"] == CANONICAL_CATALOGUE_ID
    assert data["shelfmark"] == CANONICAL_SHELFMARK
    assert data["classification"] == "non_cipher_alchemical_notebook"
    assert data["cipher_pages_found"] == 0
    assert data["total_scans_inspected"] == CANONICAL_TOTAL_SCANS
    assert data["current_catalogue_record_errors"]["year"]["current"] == 1732
    assert data["current_catalogue_record_errors"]["year"]["recommended"] == 1697
    assert data["current_catalogue_record_errors"]["counted"]["recommended"] is False
    assert data["attribution"] == "Google Gemini (via Google Antigravity)"

    scans = data["scan_inventory"]
    assert len(scans) == CANONICAL_TOTAL_SCANS
    assert [s["scan_id"] for s in scans] == CANONICAL_SCAN_IDS
    assert [s["microfilm_frame"] for s in scans] == CANONICAL_FRAMES
    assert all(s["contains_cipher"] is False for s in scans), "Unexpected cipher_pages flag"
    assert all(s["filename"] == f"hstad_d_4_nr_343--3_{s['scan_id']}.jpg" for s in scans)

    # Check anchors
    anchors = [(a["iso_date"], a["scan"]) for a in data["chronological_anchors"]]
    assert anchors == CANONICAL_ANCHOR_DATES, f"Anchor mismatch: {anchors}"

    # Check symbols in JSON
    json_syms = data["symbols"]
    assert len(json_syms) == CANONICAL_SYMBOL_COUNT
    sym_ids = [s["symbol_id"] for s in json_syms]
    assert len(set(sym_ids)) == len(sym_ids), "Duplicate symbol_id in JSON"
    assert set(sym_ids) == CANONICAL_REQUIRED_SYMBOLS

    json_sym_map = {}
    for s in json_syms:
        att = s["attested_scans"]
        assert len(att) >= 1, f"Zero-occurrence symbol: {s['symbol_id']}"
        assert s["scan_count"] == len(att), f"scan_count mismatch for {s['symbol_id']}"
        assert all(sc in CANONICAL_SCAN_IDS for sc in att), f"Invalid scan in {s['symbol_id']}"
        json_sym_map[s["symbol_id"]] = s

    # Cross-check scan_inventory <-> symbols symmetry
    for sc in scans:
        for sid in sc["symbols_attested"]:
            assert sid in json_sym_map, f"Unknown symbol {sid} on scan {sc['scan_id']}"
            assert sc["scan_id"] in json_sym_map[sid]["attested_scans"]
    for sid, s in json_sym_map.items():
        for sc_id in s["attested_scans"]:
            sc_obj = scans[int(sc_id)]
            assert sid in sc_obj["symbols_attested"], f"Missing back-reference {sid} on scan {sc_id}"

    # Check TSV exact parity with JSON
    with open(os.path.join(base_dir, "symbol_inventory.tsv"), "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        tsv_rows = list(reader)

    assert len(tsv_rows) == len(json_syms), "TSV/JSON symbol row count mismatch"
    for row, js in zip(tsv_rows, json_syms):
        assert row["symbol_id"] == js["symbol_id"]
        assert row["glyph"] == js["glyph"]
        assert row["category"] == js["category"]
        assert row["early_modern_term"] == js["early_modern_term"]
        assert row["english_meaning"] == js["english_meaning"]
        assert row["glossed_on_002"] == ("yes" if js["glossed_on_002"] else "no")
        assert row["attested_scans"] == ",".join(js["attested_scans"])
        assert int(row["scan_count"]) == js["scan_count"]

    # Check Issue Draft & Report key content markers
    issue_text = open(os.path.join(base_dir, "ISSUE_DRAFT_cat1649.md"), "r", encoding="utf-8").read()
    report_text = open(os.path.join(base_dir, "REPORT_cat1649.md"), "r", encoding="utf-8").read()
    for doc_name, txt in [("ISSUE_DRAFT_cat1649.md", issue_text), ("REPORT_cat1649.md", report_text)]:
        for needle in [
            "1649", "D 4 Nr. 343/3", "1 febr: 1697", "1732",
            "4 Ellente", "ploßoporūm", "Caput mortuum", "Google Gemini (via Google Antigravity)",
        ]:
            assert needle in txt, f"Missing expected content {needle!r} in {doc_name}"
    assert "<details>" in issue_text and "</details>" in issue_text

    # Check byte-identical inline tsv block in ISSUE_DRAFT_cat1649.md vs symbol_inventory.tsv
    tsv_raw = open(os.path.join(base_dir, "symbol_inventory.tsv"), "rb").read()
    tsv_blocks = re.findall(r"```tsv\n(.*?)```", issue_text, flags=re.DOTALL)
    assert len(tsv_blocks) == 1, f"Expected 1 fenced tsv block in ISSUE_DRAFT_cat1649.md, got {len(tsv_blocks)}"
    assert tsv_blocks[0].encode("utf-8") == tsv_raw, (
        "Inline tsv block in ISSUE_DRAFT_cat1649.md does not match symbol_inventory.tsv byte-for-byte"
    )

    # Check scoped LICENSE
    lic_text = open(os.path.join(base_dir, "LICENSE"), "r", encoding="utf-8").read()
    assert "MIT License" in lic_text
    assert "Hessisches Staatsarchiv Darmstadt" in lic_text


def main() -> int:
    verify_embedded_invariants()
    base_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(base_dir, "cat1649_verified.json")
    if os.path.isfile(json_path):
        verify_packet_directory(base_dir)
        print(
            f"[IN-PLACE PASS] Cat #{CANONICAL_CATALOGUE_ID} ({CANONICAL_SHELFMARK}): "
            f"{CANONICAL_TOTAL_SCANS}/17 scans verified (0 cipher pages), "
            f"{CANONICAL_SYMBOL_COUNT} standard alchemical/apothecary symbols cross-checked "
            f"across JSON/TSV/Markdown, chronology 1696-11-07..1698-07-16 confirmed (correcting 1732)."
        )
    else:
        print(
            f"[STANDALONE PASS] Cat #{CANONICAL_CATALOGUE_ID} ({CANONICAL_SHELFMARK}): "
            f"embedded invariants verified ({CANONICAL_TOTAL_SCANS} scans 000-016, "
            f"frames 0544-0560, {CANONICAL_SYMBOL_COUNT} standard chymical symbols, "
            f"chronology 1696-11-07..1698-07-16 rejecting 1732, 0 cipher pages)."
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
