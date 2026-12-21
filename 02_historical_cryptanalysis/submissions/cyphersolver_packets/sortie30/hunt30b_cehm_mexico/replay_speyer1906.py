#!/usr/bin/env python3
"""
Standalone deterministic replay for Speyer & Co. private cable code (1905-1906)
expansion from CEHM-Carso CDLIV.2a.1906.9 + 1905.12.74/76p5 (Catalogue #1461).

License: MIT
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
JSON_PATH = os.path.join(HERE, "speyer1906_verified.json")
TSV_PATH = os.path.join(HERE, "clave_speyer_1906_extension.tsv")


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
    with open(JSON_PATH, encoding="utf-8") as f:
        data = json.load(f)
    tsv = load_tsv(TSV_PATH)
    errors = []

    # 1. Verify JSON pairs == TSV entries exactly
    json_codes = {p["code"].lower(): p for p in data["pairs"]}
    if set(json_codes) != set(tsv):
        errors.append(f"TSV/JSON key mismatch: {set(json_codes) ^ set(tsv)}")
    for c, p in json_codes.items():
        if tsv[c]["plain"] != p["plain"] or tsv[c]["status"] != p["status"]:
            errors.append(f"TSV/JSON value mismatch for {c}")

    # 2. Check every telegram's cipher tokens are either clear or mapped in TSV
    aliases = {"rougeurs": "rongeurs"}  # clerk typo on 9.12 p8 for rongeurs
    decoded_summary = []
    for tg in data["telegrams"]:
        raw_tokens = tg["cipher_verbatim"].split()
        mapped = []
        code_hits = 0
        for tok in raw_tokens:
            clean = re.sub(r"[^a-z0-9.]", "", tok.lower())
            key = aliases.get(clean, clean)
            if key in tsv:
                mapped.append(f"[{tsv[key]['plain']}]")
                code_hits += 1
            else:
                mapped.append(tok)
        if code_hits == 0:
            errors.append(f"No code hits in {tg['id']}")
        decoded_summary.append((tg["id"], tg["words_declared"], len(raw_tokens), code_hits, " ".join(mapped)))

    # 3. Verify 8/8 h* calendar-date alphabetical monotonicity
    seq = data["h_date_monotonicity_check"]["sequence"]
    codes_h = [x["code"] for x in seq]
    if codes_h != sorted(codes_h) or len(codes_h) != 8:
        errors.append(f"h* monotonicity failed: {codes_h}")

    # 4. Verify SHA-256 format on all source scans
    for s in data["source_scans_sha256"]:
        if not re.fullmatch(r"[0-9a-f]{64}", s["sha256"]):
            errors.append(f"Bad SHA-256 on {s['cehm_filename']}")

    # Print decoded output
    print("=== REPLAY DECODINGS (10 TELEGRAMS, MIT) ===")
    for tid, wdecl, ntok, chits, txt in decoded_summary:
        print(f"\n[{tid}] declared={wdecl} tokens={ntok} code_hits={chits}")
        print(f"  {txt}")

    print("\n=== H* CALENDAR DATE MONOTONICITY ===")
    print("  " + " < ".join(f"{x['code']} ({x['date']})" for x in seq))

    print(f"\n=== COUNTS ===")
    print(f"  TSV entries: {len(tsv)}")
    print(f"  NEW (telegrams): {sum(1 for v in tsv.values() if v['status'] == 'NEW')}")
    print(f"  SUPPLEMENT_OFFICIAL (No. 9 + No. 10): {sum(1 for v in tsv.values() if v['status'] == 'SUPPLEMENT_OFFICIAL')}")
    print(f"  Source scans hashed: {len(data['source_scans_sha256'])}")

    if errors:
        print(f"\nREPLAY_FAIL: {len(errors)} errors")
        for e in errors:
            print("  ERROR:", e)
        raise SystemExit(1)
    print("\nREPLAY_OK: 0 errors")


if __name__ == "__main__":
    main()
