#!/usr/bin/env python3
"""
Standalone deterministic replay for Limantour / Docena 'VANGLO' ('via Anglo')
private cable code (1912-1913): #10756 FULL_BREAK + #10758 PARTIAL_BREAK.

License: MIT
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
JSON_PATH = os.path.join(HERE, "docena_vanglo_verified.json")
TSV_PATH = os.path.join(HERE, "clave_docena_vanglo_1912_1913.tsv")

COMPOUND_SPLITS = {
    "viernesmy": ("viernes", "my"),
    "picazato": ("picaza", "to"),
    "oroduty": ("oro", "duty"),
    "penanzalaw": ("penanza", "law"),
    "zwaardand": ("zwaard", "and"),
    "silabaof": ("silaba", "of"),
    "meetgelnew": ("meetgel", "new"),
    "nadegudoto": ("nadegudo", "to"),
    "buenaand": ("buena", "and"),
    "hechato": ("hecha", "to"),
    "toxemiahis": ("toxemia", "his"),
    "sharesy": ("shares", "y"),
    "galbuisis": ("galbuis", "is"),
    "ceciliafor": ("cecilia", "for"),
    "ulasboer": ("vlasboer",),
    "viasboer": ("vlasboer",),
    "vlasbor": ("vlasboer",),
    "vlasboeris": ("vlasboer", "is"),
    "ziriganas": ("zirigana",),
    "jawortand": ("jawort", "and"),
    "geankertto": ("geankert", "to"),
    "tunagedoguttling": ("tunagedo", "guttling"),
}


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
            assert code not in entries, f"Duplicate code: {code}"
            entries[code] = {"plain": cols[1], "witness": cols[2], "status": cols[3], "note": cols[4] if len(cols) > 4 else ""}
    return entries


def main():
    data = json.load(open(JSON_PATH, encoding="utf-8"))
    tsv = load_tsv(TSV_PATH)
    errors = []

    jmap = {p["code"].lower(): p for p in data["pairs"]}
    if set(jmap) != set(tsv):
        errors.append(f"TSV/JSON key mismatch: {set(jmap) ^ set(tsv)}")
    for c, p in jmap.items():
        if tsv[c]["plain"] != p["plain"] or tsv[c]["status"] != p["status"]:
            errors.append(f"TSV/JSON mismatch on {c}")

    print("=== REPLAY DECODINGS (DOCENA / VANGLO 1912-1913, MIT) ===")
    for tg in data["telegrams"]:
        out = []
        hits = 0
        for tok in tg["cipher_verbatim"].split():
            cl = re.sub(r"[^a-z]", "", tok.lower())
            parts = COMPOUND_SPLITS.get(cl, (cl,))
            for pt in parts:
                if pt in tsv:
                    out.append(f"[{tsv[pt]['plain']}]")
                    hits += 1
                else:
                    out.append(pt if cl in COMPOUND_SPLITS else tok)
        if hits == 0:
            errors.append(f"No hits in {tg['id']}")
        print(f"\n[{tg['id']}] status={tg['status']} declared={tg['words_declared']} code_hits={hits}")
        print("  " + " ".join(out))

    for s in data["source_scans_sha256"]:
        if not re.fullmatch(r"[0-9a-f]{64}", s["sha256"]):
            errors.append(f"Bad SHA-256 on {s['cehm_filename']}")

    for k, exp in [
        ("wipplank", "federal army"),
        ("vlasboer", "Veracruz"),
        ("zweimal", "P. D. (Porfirio Diaz)"),
        ("gelhas", "to all"),
        ("glutinar", "has been"),
        ("zweilaut", "Ed. Noetzlin"),
        ("zirigana", "Speyer Brothers"),
        ("risogni", "public"),
        ("mellaceil", "Government"),
    ]:
        if tsv.get(k, {}).get("plain") != exp:
            errors.append(f"{k}: expected {exp!r}, got {tsv.get(k, {}).get('plain')!r}")

    print(f"\n=== COUNTS ===")
    print(f"  TSV entries: {len(tsv)}")
    print(f"  MULTI_WITNESS_VERIFIED: {sum(1 for v in tsv.values() if v['status'] == 'MULTI_WITNESS_VERIFIED')}")
    print(f"  Source scans hashed: {len(data['source_scans_sha256'])}")

    if errors:
        print(f"\nREPLAY_FAIL: {len(errors)} errors")
        for e in errors:
            print("  ERROR:", e)
        raise SystemExit(1)
    print("\nREPLAY_OK: 0 errors")


if __name__ == "__main__":
    main()
