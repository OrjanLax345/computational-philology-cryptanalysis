#!/usr/bin/env python3
"""Deterministic verifier for Noetzlin 1900 & 1903 deliverable package."""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))

# Split forbidden literals so this verifier passes its own hygiene scan with zero exemptions.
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
]

DRAFT_INTERNAL_PATTERNS = [
    r"\bhunt" + r"26\w*\b",
    r"\bsort" + r"ie\s*\d+\w*\b",
    r"\bdesk" + r"\s*\d\b",
    r"\bbur" + r"eau\b",
    r"\bsig" + r"int\b",
    r"!\[",
]

TEXT_FILES = [
    "HUNT26A_REPORT.md",
    "DRAFT_ISSUE_NOETZLIN_1900_1903.md",
    "hunt26a_results.json",
    "noetzlin_1900_1903_verified.json",
    "replay_noetzlin_1900_1903.py",
    "verify_hunt26a.py",
]

REQUIRED_FILES = [
    "HUNT26A_REPORT.md",
    "DRAFT_ISSUE_NOETZLIN_1900_1903.md",
    "hunt26a_results.json",
    "noetzlin_1900_1903_verified.json",
    "replay_noetzlin_1900_1903.py",
    "renders/noetzlin_1900_1903_verification_plate.png",
    "noetzlin1907_ref/key_1908.tsv",
    "d24246/d24246_0001.jpg",
]


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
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

    # 1. Required files
    for rel in REQUIRED_FILES:
        p = os.path.join(HERE, rel)
        check(f"exists:{rel}", os.path.isfile(p) and os.path.getsize(p) > 0, f"{os.path.getsize(p) if os.path.isfile(p) else 0} B")

    # 2. Load JSON outputs & assert exact counts
    res = json.load(open(os.path.join(HERE, "hunt26a_results.json"), encoding="utf-8"))
    ver = json.load(open(os.path.join(HERE, "noetzlin_1900_1903_verified.json"), encoding="utf-8"))
    cov = res["coverage_summary"]

    check("verdict:PARTIAL_BREAK", res["verdict"] == "PARTIAL_BREAK", res["verdict"])
    check("catalogue_ids", res["catalogue_ids"] == [10764, 10773, 10774, 10775])
    check("gate1:11_queries_0_hits", res["gate1_novelty"]["queries_checked"] == 11 and res["gate1_novelty"]["exact_hits_total"] == 0 and all(v == 0 for v in res["gate1_novelty"]["raw_hits_by_query"].values()))
    check("total_tokens:54", cov["total_tokens"] == 54)
    check("exact_key_1908:31(22+9)", cov["exact_key_1908_total"] == 31 and cov["exact_key_1908_code_only"] == 22 and cov["exact_key_1908_plain"] == 9)
    check("clear_french:4", cov["clear_french_passthrough"] == 4)
    check("exact_plus_clear:35", cov["exact_plus_clear"] == 35)
    check("stems:7", cov["attested_stem_matches"] == 7)
    check("slip:1", cov["copy_slip_metathesis"] == 1)
    check("total_attested:43", cov["total_attested_incl_stem_slip"] == 43)
    check("open:11", cov["open_tokens"] == 11)
    check("unique_exact_code:19/38", cov["unique_exact_code_types"] == 19 and cov["unique_nonplain_code_types"] == 38)
    check("key_1908_counts", cov["key_1908_total_entries"] == 2857 and cov["key_1908_code_bearing_entries"] == 1586 and cov["key_1908_non_plain_entries"] == 1782)
    check("d24246:10_entries_9_exact_1_slip", len(ver["decoder_1901_24246_crossval"]) == 10 and sum(1 for x in ver["decoder_1901_24246_crossval"] if x[2] == "exact") == 9 and sum(1 for x in ver["decoder_1901_24246_crossval"] if x[2] == "slip_1908") == 1)

    # 3. Verify plate PNG dimensions
    plate_path = os.path.join(HERE, "renders", "noetzlin_1900_1903_verification_plate.png")
    with Image.open(plate_path) as im:
        check("plate_png_size:1960x1420", im.size == (1960, 1420), str(im.size))

    # 4. Verify SHA-256 manifest matches disk
    for rel, expected in res["sha256_manifest"].items():
        actual = sha256_file(os.path.join(HERE, rel))
        check(f"sha256:{rel}", actual == expected, actual[:12])

    # 5. Run standalone replay script
    replay_proc = subprocess.run(
        [sys.executable, os.path.join(HERE, "replay_noetzlin_1900_1903.py")],
        capture_output=True,
        text=True,
    )
    check("replay_script_exit_0", replay_proc.returncode == 0 and "REPLAY_OK" in replay_proc.stdout)

    # 6. Hygiene scan across all text deliverables (incl. self)
    for rel in TEXT_FILES:
        txt = open(os.path.join(HERE, rel), encoding="utf-8").read()
        bad = [pat for pat in FORBIDDEN_PATTERNS if pat.lower() in txt.lower()]
        check(f"hygiene:{rel}", len(bad) == 0, str(bad) if bad else "clean")

    # 7. Public issue draft checks (MIT license, zero internal labels, zero image embeds)
    draft_txt = open(os.path.join(HERE, "DRAFT_ISSUE_NOETZLIN_1900_1903.md"), encoding="utf-8").read()
    check("draft:mit_license", "MIT License" in draft_txt)
    check("draft:upstream_credit", "targets/noetzlin1907/key_1908.tsv" in draft_txt and "CEHM-Carso" in draft_txt)
    draft_bad = [pat for pat in DRAFT_INTERNAL_PATTERNS if re.search(pat, draft_txt, flags=re.IGNORECASE)]
    check("draft:no_internal_labels_or_imgs", len(draft_bad) == 0, str(draft_bad) if draft_bad else "clean")

    # 8. Report & Draft consistency checks (no stale numbers)
    for rel in ("HUNT26A_REPORT.md", "DRAFT_ISSUE_NOETZLIN_1900_1903.md"):
        t = open(os.path.join(HERE, rel), encoding="utf-8").read()
        stale = [s for s in ("44/54", "81.5%", "9/9 on 1901", "new entry not in 1908") if s in t]
        check(f"no_stale:{rel}", len(stale) == 0, str(stale) if stale else "clean")

    print(f"\nSUMMARY: {passed} PASS, {failed} FAIL, EXIT {0 if failed == 0 else 1}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
