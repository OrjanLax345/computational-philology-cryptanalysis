#!/usr/bin/env python3
"""Deterministic verification suite for Track 32A (1904-1908 Single-Book Proof + 1 Jun 1907 Letter)."""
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
    tsv_p = os.path.join(HERE, "clave_speyer_1904_1907_1908.tsv")
    json_p = os.path.join(HERE, "speyer_1904_1907_1908_verified.json")
    replay_p = os.path.join(HERE, "replay_speyer32a.py")
    staged_p = os.path.join(HERE, "STAGED_FOLLOWUP_limantour1905_supplements2.md")
    report_p = os.path.join(HERE, "HUNT32A_REPORT.md")
    plate_p = os.path.join(HERE, "renders", "speyer32a_verification_plate.png")

    for fn, p in [
        ("TSV", tsv_p), ("JSON", json_p), ("replay", replay_p),
        ("STAGED_FOLLOWUP", staged_p), ("HUNT32A_REPORT", report_p), ("QA plate", plate_p),
    ]:
        check(f"{fn} exists and non-empty", os.path.exists(p) and os.path.getsize(p) > 200, p)

    data = json.load(open(json_p, encoding="utf-8"))
    c = data["counts"]
    check("catalogue_id == 1461", data["catalogue_id"] == 1461)
    check("license == MIT", data["license"] == "MIT")
    check("telegrams == 7", len(data["telegrams"]) == 7)
    check("declared_words == 91", c["declared_words_total"] == 91)
    check("official p42 entries == 5", c["official_supplement_letter_entries"] == 5)
    check("total unique TSV codes == 62", len(data["pairs"]) == 62)
    check("strict NEW == 36", c["strict_new_from_telegrams"] == 36)
    check("net_additions == 41", c["net_additions_to_union"] == 41)
    check("projected_union == 714", c["projected_union_total"] == 714)
    check("contradictions == 0", c["contradictions_against_live"] == 0)
    check("source_scans_sha256 == 18", len(data["source_scans_sha256"]) == 18)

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
    check("TSV rows == 62 unique", len(tsv_codes) == 62 and len(tsv_codes) == len(set(tsv_codes)))

    pmap = {p["code"]: p for p in data["pairs"]}
    check("alpentrift == 50,000 (RESOLVES_2998_AMBIGUOUS)", pmap["alpentrift"]["plain"] == "50,000" and pmap["alpentrift"]["status"] == "RESOLVES_2998_AMBIGUOUS")
    check("highroad == 1906", pmap["highroad"]["plain"] == "1906")
    check("herilite == June 3rd", pmap["herilite"]["plain"] == "June 3rd")
    check("mahljahr CONFIRMS_3001", pmap["mahljahr"]["status"] == "CONFIRMS_3001")
    check("lionly in p42 p.70 & live in 1908.9.37", pmap["lionly"]["codebook_page"] == "70" and "1908.9.37p1" in pmap["lionly"]["witness"])
    check("oberbolken marked UNTRANSLATED", pmap["oberbolken"]["status"] == "UNTRANSLATED")

    hd = [x["code"] for x in data["h_date_and_year_monotonicity"]["dates"]]
    hy = [x["code"] for x in data["h_date_and_year_monotonicity"]["years"]]
    check("h* monotonicity 9 dates < 4 years", len(hd) == 9 and len(hy) == 4 and hd == sorted(hd) and hy == sorted(hy) and hd[-1] < hy[0])

    proc = subprocess.run([sys.executable, replay_p], capture_output=True, text=True)
    check("replay_speyer32a.py exits 0", proc.returncode == 0, proc.stderr)
    check("replay prints REPLAY_OK: 0 errors", "REPLAY_OK: 0 errors" in proc.stdout)

    st_txt = open(staged_p, encoding="utf-8").read()
    missing_sha = [s["sha256"] for s in data["source_scans_sha256"] if s["sha256"] not in st_txt]
    check("STAGED_FOLLOWUP embeds all 18 SHA-256 digests", len(missing_sha) == 0, f"missing {len(missing_sha)}")
    check("STAGED_FOLLOWUP has zero image embeds", "![" not in st_txt)
    check("STAGED_FOLLOWUP marked STAGED ARCHIVE-ONLY", "STAGED ARCHIVE-ONLY" in st_txt)
    check("STAGED_FOLLOWUP credits #2459, #2985, #2998, #3001", all(k in st_txt for k in ("#2459", "#2985", "#2998", "#3001")))

    forbidden_public = [
        "hu" + "nt32", "hu" + "nt31", "hu" + "nt30", "hu" + "nt29", "sor" + "tie",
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
    print("VERIFY_HUNT32A: EXIT 0")


if __name__ == "__main__":
    main()
