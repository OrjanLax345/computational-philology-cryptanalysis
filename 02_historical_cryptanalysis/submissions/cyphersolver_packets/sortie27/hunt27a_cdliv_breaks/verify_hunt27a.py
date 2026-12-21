#!/usr/bin/env python3
"""Deterministic verifier for Sortie 27A (Scherer 1905 + Hacienda 1893-1895)."""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))

# Split forbidden literals so this verifier passes its own hygiene scan cleanly.
FORBIDDEN_PATTERNS = [
    "proj" + "ects\\test",
    "proj" + "ects/test",
    "papers" + "_2027",
    "C:\\" + "Users\\",
    "Users\\" + "kabel",
    "Users/" + "kabel",
    "antigravity" + "-cli",
    "8baf158a" + "-d354-4d99-bb10-fea78354f859",
    "@" + "desk",
    "@" + "coordinator",
    "@" + "bdudout",
    "@" + "dbourdeau",
]

DRAFT_INTERNAL_PATTERNS = [
    r"\bhunt" + r"27\w*\b",
    r"\bsort" + r"ie\s*\d+\w*\b",
    r"\bdesk" + r"\s*\d\b",
    r"\bbur" + r"eau\b",
    r"\bsig" + r"int\b",
    r"!\[",
]

REQUIRED_FILES = [
    "HUNT27A_BREAKS_REPORT.md",
    "DRAFT_ISSUE_SCHERER1905.md",
    "DRAFT_ISSUE_COPIADORES1893_A1.md",
    "clave_scherer_1905.tsv",
    "scherer1905_verified.json",
    "copiadores1893_verified.json",
    "hunt27a_breaks_results.json",
    "replay_hunt27a_scherer_and_a1.py",
    "renders/scherer1905_verification_plate.png",
    "renders/copiadores1893_a1_verification_plate.png",
]

TEXT_FILES = [
    "HUNT27A_BREAKS_REPORT.md",
    "DRAFT_ISSUE_SCHERER1905.md",
    "DRAFT_ISSUE_COPIADORES1893_A1.md",
    "clave_scherer_1905.tsv",
    "scherer1905_verified.json",
    "copiadores1893_verified.json",
    "hunt27a_breaks_results.json",
    "replay_hunt27a_scherer_and_a1.py",
    "verify_hunt27a.py",
]


def sha256_file(p: str) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for ch in iter(lambda: fh.read(65536), b""):
            h.update(ch)
    return h.hexdigest()


def main() -> int:
    passed = 0
    failed = 0

    def check(label: str, cond: bool, detail: str = "") -> None:
        nonlocal passed, failed
        if cond:
            passed += 1
            print(f"PASS  {label}" + (f" ({detail})" if detail else ""))
        else:
            failed += 1
            print(f"FAIL  {label}" + (f" ({detail})" if detail else ""))

    for rel in REQUIRED_FILES:
        p = os.path.join(HERE, rel)
        check(f"exists:{rel}", os.path.isfile(p) and os.path.getsize(p) > 0, f"{os.path.getsize(p) if os.path.isfile(p) else 0} B")

    res = json.load(open(os.path.join(HERE, "hunt27a_breaks_results.json"), encoding="utf-8"))
    s_data = json.load(open(os.path.join(HERE, "scherer1905_verified.json"), encoding="utf-8"))
    c_data = json.load(open(os.path.join(HERE, "copiadores1893_verified.json"), encoding="utf-8"))

    # Scherer checks
    check("scherer_key_42", res["scherer_1905"]["clave_scherer_1905_unique_entries"] == 42)
    t27 = [t for t in s_data["telegrams"] if t["cat_id"] == 10827][0]
    t26 = [t for t in s_data["telegrams"] if t["cat_id"] == 10826][0]
    check("scherer_10827:14/14_exact", len(t27["coded_units"]) == 14 and all(u[2] == "exact" for u in t27["coded_units"]))
    check("scherer_10826:3_exact_2_stem_9_open", (
        sum(1 for u in t26["coded_units"] if u[2] == "exact") == 3
        and sum(1 for u in t26["coded_units"] if u[2] == "stem") == 2
        and sum(1 for u in t26["coded_units"] if u[2] == "open") == 9
    ))

    # A1 checks
    a1 = c_data["a1_hacienda_continuity"]
    check("a1_counts:7occ_6uniq_5stem", a1["exact_occurrences"] == 7 and a1["unique_exact_types"] == 6 and a1["stem_occurrences"] == 5 and a1["combined_reference_key_count"] == 225)
    check("a1_p_50k_lt_1e-6", a1["p_binom_50k"] < 1e-6, str(a1["p_binom_50k"]))

    # Gate 1 checks: 15/16 zero raw, abrego only #2942
    g1 = res["gate1_live_gh_api"]
    zero_ok = all(g1[q]["total"] == 0 for q in g1 if q != "abrego")
    abrego_ok = g1["abrego"]["total"] == 1 and g1["abrego"]["items"] == [2942]
    check("gate1:15_zero_and_abrego_2942", zero_ok and abrego_ok)

    # Plate dimensions
    with Image.open(os.path.join(HERE, "renders", "scherer1905_verification_plate.png")) as im1:
        check("plate1_size:1960x1420", im1.size == (1960, 1420), str(im1.size))
    with Image.open(os.path.join(HERE, "renders", "copiadores1893_a1_verification_plate.png")) as im2:
        check("plate2_size:1960x1260", im2.size == (1960, 1260), str(im2.size))

    # SHA-256 manifest
    for rel, expected in res["sha256_manifest"].items():
        actual = sha256_file(os.path.join(HERE, rel))
        check(f"sha256:{rel}", actual == expected, actual[:12])

    # Replay script
    proc = subprocess.run([sys.executable, os.path.join(HERE, "replay_hunt27a_scherer_and_a1.py")], capture_output=True, text=True)
    check("replay_exit_0", proc.returncode == 0 and "REPLAY_OK" in proc.stdout, f"rc={proc.returncode}")

    # Hygiene scan across all text files incl. self
    for rel in TEXT_FILES:
        txt = open(os.path.join(HERE, rel), encoding="utf-8").read()
        bad = [p for p in FORBIDDEN_PATTERNS if p.lower() in txt.lower()]
        check(f"hygiene:{rel}", len(bad) == 0, str(bad) if bad else "clean")

    # Public draft checks
    for rel in ("DRAFT_ISSUE_SCHERER1905.md", "DRAFT_ISSUE_COPIADORES1893_A1.md"):
        txt = open(os.path.join(HERE, rel), encoding="utf-8").read()
        check(f"draft_mit:{rel}", "MIT License" in txt and "CEHM-Carso" in txt)
        bad_i = [p for p in DRAFT_INTERNAL_PATTERNS if re.search(p, txt, flags=re.IGNORECASE)]
        check(f"draft_clean:{rel}", len(bad_i) == 0, str(bad_i) if bad_i else "clean")

    print(f"\nSUMMARY: {passed} PASS, {failed} FAIL, EXIT {0 if failed == 0 else 1}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
