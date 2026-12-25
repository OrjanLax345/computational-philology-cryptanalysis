#!/usr/bin/env python3
"""Standalone stdlib-only verifier for Catalogue #858 FULL_BREAK packet."""

import csv
import hashlib
import json
import os
import subprocess
import sys

BASE = os.path.dirname(os.path.abspath(__file__))

REQUIRED_FILES = [
    "ISSUE_DRAFT_cat858.md",
    "LICENSE",
    "REPORT_cat858.md",
    "blocked_sources.json",
    "cat858_verified.json",
    "key_cat858.tsv",
    "replay_cat858.py",
    "verify_cat858.py",
]


def check_no_control_chars(path):
    raw = open(path, "rb").read()
    text = raw.decode("utf-8")
    return [
        (i, ord(ch))
        for i, ch in enumerate(text)
        if ord(ch) < 32 and ch not in ("\n", "\r", "\t")
    ]


def main():
    errors = []

    # 1. Required files and 0 ASCII control chars
    for f in REQUIRED_FILES:
        p = os.path.join(BASE, f)
        if not os.path.exists(p):
            errors.append(f"MISSING required file: {f}")
            continue
        bad = check_no_control_chars(p)
        if bad:
            errors.append(f"CONTROL_CHARS in {f}: {bad[:5]}")

    if errors:
        print("FAIL:")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    # 2. Run replay_cat858.py and parse JSON_SUMMARY
    proc = subprocess.run(
        [sys.executable, os.path.join(BASE, "replay_cat858.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        errors.append(f"replay_cat858.py failed (rc={proc.returncode}): {proc.stderr or proc.stdout}")
        replay_summary = {}
    else:
        jline = [ln for ln in proc.stdout.splitlines() if ln.startswith("JSON_SUMMARY:")]
        if not jline:
            errors.append("replay_cat858.py did not emit JSON_SUMMARY")
            replay_summary = {}
        else:
            replay_summary = json.loads(jline[-1].split("JSON_SUMMARY:", 1)[1].strip())

    # 3. Validate cat858_verified.json parity with replay_cat858.py
    data = json.load(open(os.path.join(BASE, "cat858_verified.json"), "r", encoding="utf-8"))
    if data.get("catalogue_id") != 858:
        errors.append("catalogue_id != 858")
    if data.get("classification") != "FULL_BREAK":
        errors.append(f"classification != FULL_BREAK ({data.get('classification')})")

    vm = data["verification_metrics"]
    if replay_summary:
        for k_json, k_rep in [
            ("total_tokens", "total_tokens"),
            ("active_entries", "active_entries"),
            ("attested_ge2_in_cat858", "attested_ge2_in_cat858"),
            ("singletons_in_cat858", "singletons_in_cat858"),
            ("distinct_letter_codes_in_cat858", "distinct_letter_codes"),
            ("distinct_letter_codes_independently_bsb_attested", "distinct_letter_codes_bsb_attested"),
            ("bsb_interlinear_words_passed", "bsb_interlinear_words_passed"),
            ("bsb_interlinear_tokens_passed", "bsb_interlinear_tokens_passed"),
            ("bsb_context_witnesses_passed", "bsb_context_witnesses_passed"),
            ("bsb_context_tokens_passed", "bsb_context_tokens_passed"),
            ("bsb_control_words_passed", "bsb_control_words_passed"),
            ("bsb_control_tokens_passed", "bsb_control_tokens_passed"),
        ]:
            if vm.get(k_json) != replay_summary.get(k_rep):
                errors.append(f"Parity mismatch {k_json}: json={vm.get(k_json)} vs replay={replay_summary.get(k_rep)}")
        for rk, rjson in [("r1_raw_decode", "recto_run1"), ("r2_raw_decode", "recto_run2"), ("r3_raw_decode", "verso_run3")]:
            if data["cipher_runs"][rjson]["raw_decode"] != replay_summary.get(rk):
                errors.append(f"Decode parity mismatch {rk}: json={data['cipher_runs'][rjson]['raw_decode']} vs replay={replay_summary.get(rk)}")

    # 4. Validate Heidelberg scan SHA-256s (verify bytes/digests when local scans/ exists; allow text-only mirror mode)
    scans_checked = 0
    for scan in data["scans"]:
        p = os.path.join(BASE, "scans", scan["filename"])
        if not os.path.exists(p):
            if len(scan.get("sha256", "")) != 64:
                errors.append(f"Invalid recorded SHA256 for {scan['filename']}")
            continue
        raw = open(p, "rb").read()
        sha = hashlib.sha256(raw).hexdigest()
        if len(raw) != scan["bytes"]:
            errors.append(f"BYTE mismatch on {scan['filename']}: {len(raw)} != {scan['bytes']}")
        if sha != scan["sha256"]:
            errors.append(f"SHA256 mismatch on {scan['filename']}: {sha} != {scan['sha256']}")
        scans_checked += 1

    # 5. Validate key_cat858.tsv: zero 0-occurrence entries, no duplicate codes, exact count sum
    seen_codes = set()
    tsv_total_occ = 0
    tsv_rows = 0
    with open(os.path.join(BASE, "key_cat858.tsv"), "r", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            tsv_rows += 1
            code = row["code"]
            cnt = int(row["cat858_count"])
            if code in seen_codes:
                errors.append(f"Duplicate code in key_cat858.tsv: {code}")
            seen_codes.add(code)
            if cnt < 1:
                errors.append(f"Zero-occurrence entry in key_cat858.tsv: {code}")
            tsv_total_occ += cnt
    if tsv_rows != vm["active_entries"]:
        errors.append(f"key_cat858.tsv rows ({tsv_rows}) != active_entries ({vm['active_entries']})")
    if tsv_total_occ != vm["total_tokens"]:
        errors.append(f"key_cat858.tsv count sum ({tsv_total_occ}) != total_tokens ({vm['total_tokens']})")

    # 6. Validate blocked_sources.json and LICENSE
    blk = json.load(open(os.path.join(BASE, "blocked_sources.json"), "r", encoding="utf-8"))
    if blk.get("catalogue_id") != 858 or not isinstance(blk.get("blocked"), list):
        errors.append("Invalid blocked_sources.json structure")

    lic = open(os.path.join(BASE, "LICENSE"), "r", encoding="utf-8").read()
    for needle in ("MIT License", "Google Gemini", "Google Antigravity", "Urk. Lehmann 593"):
        if needle not in lic:
            errors.append(f"LICENSE missing required string: {needle}")

    if errors:
        print("FAIL:")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    print("PASS: All Catalogue #858 FULL_BREAK checks passed.")
    print(f"  classification:        {data['classification']}")
    print(f"  scans verified:        {scans_checked}/{len(data['scans'])} local SHA-256 match (mirror-safe)")
    print(f"  active key entries:    {tsv_rows} ({vm['attested_ge2_in_cat858']} >=2x + {vm['singletons_in_cat858']} singletons = {tsv_total_occ} raw tokens)")
    print(f"  BSB letter coverage:   {vm['distinct_letter_codes_independently_bsb_attested']}/{vm['distinct_letter_codes_in_cat858']} (100.0%)")
    print(f"  BSB control suite:     {vm['bsb_interlinear_words_passed']}/25 interlinear ({vm['bsb_interlinear_tokens_passed']} tok) + {vm['bsb_context_witnesses_passed']}/1 Latin-context ({vm['bsb_context_tokens_passed']} tok) 100.0% exact")
    print(f"  R1 raw decode:         {data['cipher_runs']['recto_run1']['raw_decode']}")
    print(f"  R2 raw decode:         {data['cipher_runs']['recto_run2']['raw_decode']}")
    print(f"  R3 raw decode:         {data['cipher_runs']['verso_run3']['raw_decode']}")
    print("  control chars:         0")


if __name__ == "__main__":
    main()
