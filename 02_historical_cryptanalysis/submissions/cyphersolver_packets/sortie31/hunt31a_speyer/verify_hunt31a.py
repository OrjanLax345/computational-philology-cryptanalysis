#!/usr/bin/env python3
"""Deterministic verification suite for Track 31A (5 Official Supplements + 5 Nov-Dec 1906 Telegrams)."""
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
    tsv_p = os.path.join(HERE, "clave_speyer_supplements_novdec1906.tsv")
    json_p = os.path.join(HERE, "speyer_supplements_novdec1906_verified.json")
    replay_p = os.path.join(HERE, "replay_speyer31a.py")
    draft_p = os.path.join(HERE, "DRAFT_ISSUE_limantour1905_supplements_novdec1906.md")
    report_p = os.path.join(HERE, "HUNT31A_REPORT.md")
    plate_p = os.path.join(HERE, "renders", "speyer31a_verification_plate.png")

    for fn, p in [
        ("TSV", tsv_p), ("JSON", json_p), ("replay", replay_p),
        ("DRAFT_ISSUE", draft_p), ("HUNT31A_REPORT", report_p), ("QA plate", plate_p),
    ]:
        check(f"{fn} exists and non-empty", os.path.exists(p) and os.path.getsize(p) > 200, p)

    data = json.load(open(json_p, encoding="utf-8"))
    c = data["counts"]
    check("catalogue_id == 1461", data["catalogue_id"] == 1461)
    check("license == MIT", data["license"] == "MIT")
    check("telegrams == 5", len(data["telegrams"]) == 5)
    check("declared_words == 320", c["declared_words_total"] == 320)
    check("official_supplement_sheets == 5", c["official_supplement_sheets"] == 5)
    check("official entries == 147", c["official_supplement_entries_total"] == 147)
    check("total unique TSV codes == 259", len(data["pairs"]) == 259)
    check("strict NEW == 79", c["strict_new_from_telegrams"] == 79)
    check("net_additions == 227", c["net_additions_to_union"] == 227)
    check("projected_union == 662", c["projected_union_total"] == 662)
    check("contradictions == 0", c["contradictions_against_live"] == 0)
    check("source_scans_sha256 == 24", len(data["source_scans_sha256"]) == 24)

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
    check("TSV rows == 259 unique", len(tsv_codes) == 259 and len(tsv_codes) == len(set(tsv_codes)))

    pmap = {p["code"]: p for p in data["pairs"]}
    check("rogueship == meeting (PROVES_12_31)", pmap["rogueship"]["plain"] == "meeting" and pmap["rogueship"]["status"] == "PROVES_12_31")
    check("highland == 1904 (RESOLVES_2985_AMBIGUOUS)", pmap["highland"]["plain"] == "1904" and pmap["highland"]["status"] == "RESOLVES_2985_AMBIGUOUS")
    check("pifferava == cash & saporoger == payment", pmap["pifferava"]["plain"] == "cash" and pmap["saporoger"]["plain"] == "payment")
    check("scornful == receive & siromusin == share", pmap["scornful"]["plain"] == "receive" and pmap["siromusin"]["plain"] == "share")
    check("outdazzled in List No. 11 p.135", pmap["outdazzled"]["codebook_page"] == "135" and "Scherer, Hugo Jr." in pmap["outdazzled"]["plain"])
    check("reputant in List No. 12 p.349", pmap["reputant"]["codebook_page"] == "349" and "New York" in pmap["reputant"]["plain"])

    hd = [x["code"] for x in data["h_date_and_year_monotonicity"]["dates"]]
    hy = [x["code"] for x in data["h_date_and_year_monotonicity"]["years"]]
    check("h* monotonicity 8 dates < 3 years", len(hd) == 8 and len(hy) == 3 and hd == sorted(hd) and hy == sorted(hy) and hd[-1] < hy[0])

    proc = subprocess.run([sys.executable, replay_p], capture_output=True, text=True)
    check("replay_speyer31a.py exits 0", proc.returncode == 0, proc.stderr)
    check("replay prints REPLAY_OK: 0 errors", "REPLAY_OK: 0 errors" in proc.stdout)

    draft_txt = open(draft_p, encoding="utf-8").read()
    missing_sha = [s["sha256"] for s in data["source_scans_sha256"] if s["sha256"] not in draft_txt]
    check("DRAFT_ISSUE embeds all 24 SHA-256 digests", len(missing_sha) == 0, f"missing {len(missing_sha)}")
    check("DRAFT_ISSUE has zero image embeds", "![" not in draft_txt)
    check("DRAFT_ISSUE credits Brice Dudout, #2459, #2985, #2998", all(k in draft_txt for k in ("Brice Dudout", "#2459", "#2985", "#2998")))
    check("DRAFT_ISSUE notes List No. 8 absent & melodizing erratum", "List No. 8" in draft_txt and "George W. Wickersham" in draft_txt)

    forbidden_public = [
        "hu" + "nt31", "hu" + "nt30", "hu" + "nt29", "sor" + "tie",
        "de" + "sk1", "de" + "sk2", "de" + "sk3", "de" + "sk5", "de" + "sk6",
        "bur" + "eau", "sig" + "int", "file" + ":///",
        "C:\\" + "Users", "One" + "Drive",
        "dbour" + "deau@", "@dbour" + "deau", "@coord" + "inator", "@de" + "sk",
    ]
    for fp in [tsv_p, json_p, replay_p, draft_p]:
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
    print("VERIFY_HUNT31A: EXIT 0")


if __name__ == "__main__":
    main()
