#!/usr/bin/env python3
"""Deterministic verification suite for Track 30B (CDLIV.2a.1906.9 + 1905.12.74/76p5)."""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

PASSED = 0
FAILED = 0


def check(label, cond, detail=""):
    global PASSED, FAILED
    if cond:
        PASSED += 1
        print(f"  PASS: {label}")
    else:
        FAILED += 1
        print(f"  FAIL: {label} -- {detail}")


def main():
    tsv_p = os.path.join(HERE, "clave_speyer_1906_extension.tsv")
    json_p = os.path.join(HERE, "speyer1906_verified.json")
    replay_p = os.path.join(HERE, "replay_speyer1906.py")
    draft_p = os.path.join(HERE, "DRAFT_ISSUE_limantour1905_1906_9.md")
    report_p = os.path.join(HERE, "HUNT30B_REPORT.md")
    plate_p = os.path.join(HERE, "renders", "speyer1906_verification_plate.png")

    # 1. Presence checks
    for fn, p in [
        ("TSV", tsv_p),
        ("JSON", json_p),
        ("replay script", replay_p),
        ("DRAFT_ISSUE", draft_p),
        ("HUNT30B_REPORT", report_p),
        ("QA plate PNG", plate_p),
    ]:
        check(f"{fn} exists and non-empty", os.path.exists(p) and os.path.getsize(p) > 200, p)

    # 2. Load JSON + TSV parity
    data = json.load(open(json_p, encoding="utf-8"))
    check("catalogue_id == 1461", data["catalogue_id"] == 1461)
    check("license == MIT", data["license"] == "MIT")
    check("telegrams_broken == 10", len(data["telegrams"]) == 10, str(len(data["telegrams"])))
    check("declared_words_total == 283", data["counts"]["declared_words_total"] == 283)
    check("total unique codes == 208", len(data["pairs"]) == 208, str(len(data["pairs"])))
    check("strict NEW == 100", data["counts"]["strict_new_from_telegrams"] == 100)
    check("SUPPLEMENT_OFFICIAL == 75", data["counts"]["official_supplement_entries_total"] == 75)
    check("contradictions == 0", data["counts"]["contradictions_against_live"] == 0)
    check("source_scans_sha256 == 35", len(data["source_scans_sha256"]) == 35)
    check("projected_union_total == 424", data["counts"]["projected_union_total"] == 424)

    # 3. Verify TSV has 208 unique data rows
    tsv_codes = []
    with open(tsv_p, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            c0 = s.split("\t")[0]
            if c0 == "code":
                continue
            tsv_codes.append(c0)
    check("TSV row count == 208", len(tsv_codes) == 208, str(len(tsv_codes)))
    check("TSV all unique", len(tsv_codes) == len(set(tsv_codes)))

    # 4. Verify h* calendar-date alphabetical monotonicity (8/8)
    h_seq = [x["code"] for x in data["h_date_monotonicity_check"]["sequence"]]
    check("h* monotonicity 8/8 sorted", len(h_seq) == 8 and h_seq == sorted(h_seq), str(h_seq))

    # 5. Verify key boundary codes & salzhecht cross-witness
    pmap = {p["code"]: p for p in data["pairs"]}
    check("subtenses refines boundary to 'we have written'", pmap["subtenses"]["plain"] == "we have written" and pmap["subtenses"]["status"] == "REFINES_FROZEN_BOUNDARY")
    check("suedpoles refines boundary to 'you'", pmap["suedpoles"]["plain"] == "you" and pmap["suedpoles"]["status"] == "REFINES_FROZEN_BOUNDARY")
    check("suedsonne refines boundary to 'to you'", pmap["suedsonne"]["plain"] == "to you" and pmap["suedsonne"]["status"] == "REFINES_2985_BOUNDARY")
    check("revincing == 'letter'", pmap["revincing"]["plain"] == "letter")
    check("subtrifid in Supp No. 9 p.555", pmap["subtrifid"]["codebook_page"] == "555" and pmap["subtrifid"]["status"] == "SUPPLEMENT_OFFICIAL")
    check("satepoza in Supp No. 10 p.422", pmap["satepoza"]["codebook_page"] == "422" and pmap["satepoza"]["status"] == "SUPPLEMENT_OFFICIAL")

    # 6. Run replay_speyer1906.py
    proc = subprocess.run([sys.executable, replay_p], capture_output=True, text=True)
    check("replay_speyer1906.py exits 0", proc.returncode == 0, proc.stderr)
    check("replay prints REPLAY_OK: 0 errors", "REPLAY_OK: 0 errors" in proc.stdout)

    # 7. DRAFT_ISSUE structural & SHA-256 completeness checks
    draft_txt = open(draft_p, encoding="utf-8").read()
    missing_sha = [s["sha256"] for s in data["source_scans_sha256"] if s["sha256"] not in draft_txt]
    check("DRAFT_ISSUE embeds all 35 SHA-256 digests", len(missing_sha) == 0, f"missing {len(missing_sha)}")
    check("DRAFT_ISSUE has zero markdown image embeds", "![" not in draft_txt)
    check("DRAFT_ISSUE credits Brice Dudout & #2459 & #2985", all(k in draft_txt for k in ("Brice Dudout", "#2459", "#2985")))
    check("DRAFT_ISSUE discloses salzhecht is PR #2762 S1", "#2762" in draft_txt and "salzhecht" in draft_txt)

    # 8. Hygiene scan across ALL public/mirrorable files + this verifier (SPLIT literals, NO self-exemption!)
    forbidden_public = [
        "hu" + "nt30",
        "hu" + "nt29",
        "sor" + "tie",
        "de" + "sk1",
        "de" + "sk2",
        "de" + "sk3",
        "de" + "sk5",
        "de" + "sk6",
        "bur" + "eau",
        "sig" + "int",
        "file" + ":///",
        "C:\\" + "Users",
        "One" + "Drive",
        "dbour" + "deau@",
        "@dbour" + "deau",
        "@coord" + "inator",
        "@de" + "sk",
    ]
    strict_public_files = [tsv_p, json_p, replay_p, draft_p]
    for fp in strict_public_files:
        txt = open(fp, encoding="utf-8").read().lower()
        hits = [tok for tok in forbidden_public if tok.lower() in txt]
        check(f"Hygiene clean: {os.path.basename(fp)}", len(hits) == 0, str(hits))

    # Also scan report & verifier for local paths / file-URIs / @handles
    forbidden_internal_only = [
        "file" + ":///",
        "C:\\" + "Users",
        "One" + "Drive",
        "@coord" + "inator",
        "@de" + "sk",
    ]
    for fp in [report_p, os.path.abspath(__file__)]:
        txt = open(fp, encoding="utf-8").read().lower()
        hits = [tok for tok in forbidden_internal_only if tok.lower() in txt]
        check(f"Path/URI hygiene clean: {os.path.basename(fp)}", len(hits) == 0, str(hits))

    print(f"\nSUMMARY: {PASSED} PASS, {FAILED} FAIL")
    if FAILED > 0:
        raise SystemExit(1)
    print("VERIFY_HUNT30B: EXIT 0")


if __name__ == "__main__":
    main()
