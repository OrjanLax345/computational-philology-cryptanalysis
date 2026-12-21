#!/usr/bin/env python3
"""
Standalone deterministic replay for Speyer & Co. private cable code (1905-1906)
expansion: 5 Official Supplement Lists + 5 Nov-Dec 1906 telegrams (Cat #1461).

License: MIT
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
JSON_PATH = os.path.join(HERE, "speyer_supplements_novdec1906_verified.json")
TSV_PATH = os.path.join(HERE, "clave_speyer_supplements_novdec1906.tsv")


def load_tsv(path):
    entries = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            cols = s.split("\t")
            if cols[0] == "code":
                continue
            code = cols[0].strip().lower()
            assert code not in entries, f"Duplicate code in TSV: {code}"
            entries[code] = {
                "plain": cols[1],
                "witness": cols[2],
                "page": cols[3],
                "status": cols[4],
                "note": cols[5] if len(cols) > 5 else "",
            }
    return entries


def main():
    data = json.load(open(JSON_PATH, encoding="utf-8"))
    tsv = load_tsv(TSV_PATH)
    errors = []

    json_codes = {p["code"].lower(): p for p in data["pairs"]}
    if set(json_codes) != set(tsv):
        errors.append(f"TSV/JSON key mismatch: {set(json_codes) ^ set(tsv)}")
    for c, p in json_codes.items():
        if tsv[c]["plain"] != p["plain"] or tsv[c]["status"] != p["status"]:
            errors.append(f"TSV/JSON mismatch on {c}")

    # Replay all 5 telegrams
    aliases = {"medicastop": ("medica", "stop"), "areto": ("are", "to"), "andsay": ("and", "say"), "asall": ("as", "all"), "setaside": ("set", "aside"), "agilement": ("agilemente",)}
    print("=== REPLAY DECODINGS (5 NOV-DEC 1906 TELEGRAMS, MIT) ===")
    for tg in data["telegrams"]:
        mapped = []
        hits = 0
        for tok in tg["cipher_verbatim"].split():
            cl = re.sub(r"[^a-z0-9]", "", tok.lower())
            parts = aliases.get(cl, (cl,))
            for pt in parts:
                if pt in tsv:
                    mapped.append(f"[{tsv[pt]['plain']}]")
                    hits += 1
                else:
                    mapped.append(pt if cl in aliases else tok)
        if hits == 0:
            errors.append(f"No hits in {tg['id']}")
        print(f"\n[{tg['id']}] declared={tg['words_declared']} hits={hits}")
        print("  " + " ".join(mapped))

    # Check 11/11 h* date + year monotonicity
    hd = [x["code"] for x in data["h_date_and_year_monotonicity"]["dates"]]
    hy = [x["code"] for x in data["h_date_and_year_monotonicity"]["years"]]
    if hd != sorted(hd) or hy != sorted(hy) or not (hd[-1] < hy[0]):
        errors.append(f"h* monotonicity broken: {hd} | {hy}")

    # Check SHA-256 format
    for s in data["source_scans_sha256"]:
        if not re.fullmatch(r"[0-9a-f]{64}", s["sha256"]):
            errors.append(f"Bad SHA-256: {s['cehm_filename']}")

    # Check key milestones
    if tsv.get("rogueship", {}).get("plain") != "meeting":
        errors.append("rogueship != meeting")
    if tsv.get("highland", {}).get("plain") != "1904":
        errors.append("highland != 1904")

    print(f"\n=== COUNTS ===")
    print(f"  TSV entries: {len(tsv)}")
    print(f"  NEW (telegrams): {sum(1 for v in tsv.values() if v['status'] == 'NEW')}")
    print(f"  SUPPLEMENT_OFFICIAL: {sum(1 for v in tsv.values() if v['status'] == 'SUPPLEMENT_OFFICIAL')}")
    print(f"  PROVES_12_31: {sum(1 for v in tsv.values() if v['status'] == 'PROVES_12_31')}")
    print(f"  RESOLVES_2985_AMBIGUOUS: {sum(1 for v in tsv.values() if v['status'] == 'RESOLVES_2985_AMBIGUOUS')}")
    print(f"  h* dates (8) < years (3): {' < '.join(hd + hy)}")
    print(f"  Source scans hashed: {len(data['source_scans_sha256'])}")

    if errors:
        print(f"\nREPLAY_FAIL: {len(errors)} errors")
        for e in errors:
            print("  ERROR:", e)
        raise SystemExit(1)
    print("\nREPLAY_OK: 0 errors")


if __name__ == "__main__":
    main()
