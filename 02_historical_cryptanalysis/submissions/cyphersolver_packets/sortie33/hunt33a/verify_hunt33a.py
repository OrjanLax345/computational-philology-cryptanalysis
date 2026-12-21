#!/usr/bin/env python3
"""Deterministic verification suite for Track 33A (Docena/VANGLO #10756 FULL + #10758 PARTIAL)."""
import json
import os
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
    tsv_p = os.path.join(HERE, "clave_docena_vanglo_1912_1913.tsv")
    json_p = os.path.join(HERE, "docena_vanglo_verified.json")
    replay_p = os.path.join(HERE, "replay_vanglo.py")
    staged_p = os.path.join(HERE, "STAGED_ISSUE_docena_vanglo_cat10756_10758.md")
    report_p = os.path.join(HERE, "HUNT33A_REPORT.md")
    plate_p = os.path.join(HERE, "renders", "vanglo_verification_plate.png")

    for fn, p in [
        ("TSV", tsv_p), ("JSON", json_p), ("replay", replay_p),
        ("STAGED_ISSUE", staged_p), ("HUNT33A_REPORT", report_p), ("QA plate", plate_p),
    ]:
        check(f"{fn} exists and non-empty", os.path.exists(p) and os.path.getsize(p) > 200, p)

    data = json.load(open(json_p, encoding="utf-8"))
    check("catalogue_ids == [10756, 10758]", data["catalogue_ids"] == [10756, 10758])
    check("license == MIT", data["license"] == "MIT")
    check("documents == 7", len(data["telegrams"]) == 7)
    check("total_unique_codewords == 102", len(data["pairs"]) == 102, str(len(data["pairs"])))
    check("source_scans_sha256 == 12", len(data["source_scans_sha256"]) == 12)
    check("contradictions == 0", data["counts"]["contradictions_against_live"] == 0)

    tsv_codes = []
    with open(tsv_p, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            k = s.split("\t")[0]
            if k == "code":
                continue
            tsv_codes.append(k)
    check("TSV rows == 102 unique", len(tsv_codes) == 102 and len(tsv_codes) == len(set(tsv_codes)))

    pmap = {p["code"]: p for p in data["pairs"]}
    for k, exp in [
        ("wipplank", "federal army"), ("vlasboer", "Veracruz"),
        ("zweimal", "P. D. (Porfirio Diaz)"), ("gelhas", "to all"),
        ("netrist", "[UNDECODED_BLANK]"), ("zilead", "[UNDECODED_BLANK]"),
        ("glutinar", "has been"),
        ("zweilaut", "Ed. Noetzlin"), ("zirigana", "Speyer Brothers"),
        ("risogni", "public"), ("mellaceil", "Government"),
    ]:
        check(f"key {k} == {exp}", pmap[k]["plain"] == exp)
    check("neveu excluded as clear French (not in TSV)", "neveu" not in pmap)
    check("trowsers honestly flagged AMBIGUOUS_SPAN", pmap["trowsers"]["status"] == "AMBIGUOUS_SPAN")

    proc = subprocess.run([sys.executable, replay_p], capture_output=True, text=True)
    check("replay_vanglo.py exits 0", proc.returncode == 0, proc.stderr)
    check("replay prints REPLAY_OK: 0 errors", "REPLAY_OK: 0 errors" in proc.stdout)

    st_txt = open(staged_p, encoding="utf-8").read()
    missing_sha = [s["sha256"] for s in data["source_scans_sha256"] if s["sha256"] not in st_txt]
    check("STAGED_ISSUE embeds all 12 SHA-256 digests", len(missing_sha) == 0, f"missing {len(missing_sha)}")
    check("STAGED_ISSUE has zero image embeds", "![" not in st_txt)
    check("STAGED_ISSUE marked STAGED ARCHIVE-ONLY", "STAGED ARCHIVE-ONLY" in st_txt)

    forbidden_public = [
        "hu" + "nt33", "hu" + "nt32", "hu" + "nt31", "sor" + "tie",
        "de" + "sk1", "de" + "sk2", "de" + "sk3", "de" + "sk5", "de" + "sk6",
        "bur" + "eau", "sig" + "int", "file" + ":///",
        "C:\\" + "Users", "One" + "Drive",
        "dbour" + "deau@", "@dbour" + "deau", "@coord" + "inator", "@de" + "sk",
    ]
    for fp in [tsv_p, json_p, replay_p, staged_p]:
        txt = open(fp, encoding="utf-8").read().lower()
        hits = [tok for tok in forbidden_public if tok.lower() in txt]
        check(f"Hygiene clean: {os.path.basename(fp)}", len(hits) == 0, str(hits))

    forbidden_internal_only = ["file" + ":///", "C:\\" + "Users", "One" + "Drive", "@coord" + "inator", "@de" + "sk"]
    for fp in [report_p, os.path.abspath(__file__)]:
        txt = open(fp, encoding="utf-8").read().lower()
        hits = [tok for tok in forbidden_internal_only if tok.lower() in txt]
        check(f"Path/URI hygiene clean: {os.path.basename(fp)}", len(hits) == 0, str(hits))

    print(f"\nSUMMARY: {PASSED} PASS, {FAILED} FAIL")
    if FAILED > 0:
        raise SystemExit(1)
    print("VERIFY_HUNT33A: EXIT 0")


if __name__ == "__main__":
    main()
