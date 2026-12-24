#!/usr/bin/env python3
"""Standalone verification suite for the 1920 "Fortuna" key and reading packet.

Verifies:
  1. STATIC_WHITELIST presence and non-empty file sizes.
  2. Zero disallowed ASCII control characters (< 0x20 other than \\n, \\r, \\t)
     across all whitelisted text files.
  3. Structural integrity and zero duplicate keys in fortuna1920_messages.tsv
     and fortuna1920_key.tsv.
  4. Exact programmatic per-code counts in fortuna1920_key.tsv matching live
     replay of fortuna1920_messages.tsv.
  5. Exact deterministic decode parity between replay_fortuna1920.py and
     fortuna1920_verified.json.
  6. Inline 64-hex SHA-256 digests for both archival PDFs in every markdown
     document (REPORT_fortuna1920.md, PR_fortuna1920_NOTES.md,
     PR_fortuna1920_reading.md).
  7. Conditional local _ia/ disk SHA-256 and byte-size verification on both
     archival PDFs when _ia/ is present (cleanly skipped in isolated temp dir).

Attribution: Analysis and transcription assisted by Google Gemini (via Google Antigravity).
License: MIT
"""

import csv
import hashlib
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_fortuna1920.md",
    "PR_fortuna1920_NOTES.md",
    "PR_fortuna1920_reading.md",
    "fortuna1920_messages.tsv",
    "fortuna1920_key.tsv",
    "fortuna1920_verified.json",
    "replay_fortuna1920.py",
    "verify_fortuna1920.py",
]

MARKDOWN_DOCS = [
    "REPORT_fortuna1920.md",
    "PR_fortuna1920_NOTES.md",
    "PR_fortuna1920_reading.md",
]


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for ch in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(ch)
    return h.hexdigest()


def load_tsv(path):
    with open(path, encoding="utf-8", newline="") as fh:
        lines = [ln for ln in fh if ln.strip() and not ln.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def check_no_control_chars(path):
    raw = open(path, "rb").read()
    text = raw.decode("utf-8")
    bad = [
        (idx, ord(ch))
        for idx, ch in enumerate(text)
        if ord(ch) < 0x20 and ch not in ("\n", "\r", "\t")
    ]
    assert not bad, f"Disallowed ASCII control characters in {os.path.basename(path)}: {bad[:5]}"


def main():
    manifest_path = os.path.join(HERE, "packet_manifest.json")
    if os.path.exists(manifest_path):
        manifest = json.load(open(manifest_path, encoding="utf-8"))
        whitelist = manifest["mirror_whitelist"]
        assert set(whitelist) == set(STATIC_WHITELIST), "Manifest whitelist differs from STATIC_WHITELIST"
    else:
        whitelist = STATIC_WHITELIST

    # 1. Verify all whitelisted files exist, are non-empty, and contain 0 disallowed control chars
    for rel in whitelist:
        p = os.path.join(HERE, rel)
        assert os.path.isfile(p) and os.path.getsize(p) > 0, f"Missing/empty file: {rel}"
        check_no_control_chars(p)

    # 2. Verify fortuna1920_messages.tsv integrity and zero duplicate token_ids
    msg_rows = load_tsv(os.path.join(HERE, "fortuna1920_messages.tsv"))
    seen_tids = set()
    for r in msg_rows:
        tid = r["token_id"]
        assert tid and tid not in seen_tids, f"Duplicate/empty token_id: {tid}"
        seen_tids.add(tid)
    cipher_rows = [r for r in msg_rows if r["token_type"] in ("cipher_5d", "cipher_4d")]
    assert len(cipher_rows) == 186, f"Expected 186 cipher groups, got {len(cipher_rows)}"

    # 3. Verify fortuna1920_key.tsv integrity and zero duplicate codes
    key_rows = load_tsv(os.path.join(HERE, "fortuna1920_key.tsv"))
    assert len(key_rows) == 31, f"Expected 31 rows (30 archival cells + 00 pad), got {len(key_rows)}"
    seen_codes = set()
    for r in key_rows:
        code = r["code"]
        assert code and code not in seen_codes, f"Duplicate/empty key code: {code}"
        seen_codes.add(code)

    # 4. Run replay_fortuna1920.py and verify exact parity with fortuna1920_verified.json
    proc = subprocess.run(
        [sys.executable, "-B", os.path.join(HERE, "replay_fortuna1920.py")],
        capture_output=True, text=True, check=True,
    )
    live = json.loads(proc.stdout)
    saved = json.load(open(os.path.join(HERE, "fortuna1920_verified.json"), encoding="utf-8"))
    assert live == saved, "Live replay output differs from fortuna1920_verified.json"

    # 5. Verify exact programmatic per-code counts in fortuna1920_key.tsv against live replay
    pcc = live["per_code_counts"]
    for r in key_rows:
        code = r["code"]
        assert code in pcc, f"Code {code} missing from replay per_code_counts"
        exp = pcc[code]
        assert int(r["count_in_corpus"]) == exp["total"], f"Count mismatch for {code}"
        assert int(r["count_m1_p83_p84"]) == exp["M1_p83_p84"], f"M1 count mismatch for {code}"
        assert int(r["count_m2_p82"]) == exp["M2_p82"], f"M2 count mismatch for {code}"
        assert int(r["count_m3_p86_p87"]) == exp["M3_p86_p87"], f"M3 count mismatch for {code}"
        expected_att = "yes" if exp["total"] >= 1 else "no"
        assert r["attested"] == expected_att, f"Attested flag mismatch for {code}"

    # Verify key-sheet attestation totals
    ks = live["key_sheet_summary"]
    assert ks["archival_cells_total"] == 30
    assert ks["attested_ge_2x_count"] == 24
    assert ks["attested_1x_count"] == 3
    assert ks["unattested_0x_count"] == 3
    assert ks["pad_00_count"] == 14

    # Verify core corpus totals & deterministic decode anchors
    ct = live["corpus_totals"]
    assert ct["cipher_groups"] == 186
    assert ct["cipher_digits"] == 923
    assert ct["decoded_pairs"] == 447
    assert ct["mapped_archival_pairs"] == 417
    assert ct["pad_00_pairs"] == 14
    assert ct["unmapped_slip_pairs"] == 16
    assert "оперсводкаштабасемнадцатои" in live["messages"]["M1_p83_p84"]["joined_raw_decode"]
    assert "основноиштабригдвакавалериискои" in live["messages"]["M2_p82"]["joined_raw_decode"]
    assert "положениебезпе[22?]емен" in live["messages"]["M3_p86_p87"]["joined_raw_decode"]
    assert "идетдох" in live["messages"]["M3_p86_p87"]["joined_raw_decode"]

    # 6. Verify inline SHA-256 presence for BOTH PDFs in all markdown documents
    artifacts = saved["source_artifacts"]
    assert len(artifacts) == 2, f"Expected 2 source PDF artifacts, got {len(artifacts)}"
    for md in MARKDOWN_DOCS:
        txt = open(os.path.join(HERE, md), encoding="utf-8").read().lower()
        for art in artifacts:
            assert art["sha256"].lower() in txt, f"Missing SHA-256 for {art['file']} in {md}"

    # 7. Conditional local _ia/ disk SHA-256 verification (cleanly skipped in isolated temp dir)
    ia_dir = os.path.join(HERE, "_ia")
    checked_ia = 0
    if os.path.isdir(ia_dir):
        for art in artifacts:
            ap = os.path.join(ia_dir, art["file"])
            if os.path.isfile(ap):
                assert os.path.getsize(ap) == art["bytes"], f"Size mismatch: {art['file']}"
                assert sha256_file(ap) == art["sha256"], f"SHA-256 mismatch: {art['file']}"
                checked_ia += 1

    print(
        f"PASS verify_fortuna1920.py | files={len(whitelist)} | ctrl_chars=0 | "
        f"key_cells=30 (24>=2x, 3x1x, 3x0x) + 00_pad(14x) | "
        f"corpus=186gr/923d/447pairs ({ct['mapped_archival_pairs']+ct['pad_00_pairs']}/{ct['decoded_pairs']}={ct['archival_hit_rate']:.4f}) | "
        f"md_sha256=3x2 | _ia_sha256={checked_ia}/{len(artifacts)}"
    )


if __name__ == "__main__":
    main()
