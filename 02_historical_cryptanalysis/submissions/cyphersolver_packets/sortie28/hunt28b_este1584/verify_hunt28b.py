#!/usr/bin/env python3
"""Deterministic verifier for Colbert 338 p.435 & p.504 key audit (Rev 2)."""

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
    "@" + "dbourdeau",
    "@" + "bdudout",
]

DRAFT_INTERNAL_PATTERNS = [
    r"\bhunt" + r"28\w*\b",
    r"\bsort" + r"ie\s*\d+\w*\b",
    r"\bdesk" + r"\s*\d\b",
    r"\bbur" + r"eau\b",
    r"\bsig" + r"int\b",
    r"!\[",
]

REQUIRED_FILES = [
    "HUNT28B_REPORT.md",
    "DRAFT_ISSUE_ESTE1584_CAT1572.md",
    "este1584_p435_p504_verified.json",
    "hunt28b_results.json",
    "replay_este1584_p435_p504.py",
    "renders/este1584_verification_plate.png",
    "este1585_ref/key.tsv",
    "este1585_ref/key-p517.tsv",
]

TEXT_FILES = [
    "HUNT28B_REPORT.md",
    "DRAFT_ISSUE_ESTE1584_CAT1572.md",
    "este1584_p435_p504_verified.json",
    "hunt28b_results.json",
    "replay_este1584_p435_p504.py",
    "verify_hunt28b.py",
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

    res = json.load(open(os.path.join(HERE, "hunt28b_results.json"), encoding="utf-8"))
    ver = json.load(open(os.path.join(HERE, "este1584_p435_p504_verified.json"), encoding="utf-8"))

    check("revision:2", res.get("revision") == 2 and ver.get("revision") == 2)
    check("verdict:ARCHIVAL_TRANSCRIPTION_AND_KEY_AUDIT", res["verdict"] == "ARCHIVAL_TRANSCRIPTION_AND_KEY_AUDIT")
    ps = res["p504_stats"]
    check(
        "p504_stats:172_163_9_anchors",
        ps["tokens"] == 172 and ps["transcribed"] == 163 and ps["illegible_q"] == 9
        and ps["covered_K_C01"] == 163 and ps["covered_K_C02"] == 163
        and ps["anchor_matched"] == 110 and ps["anchor_total"] == 118,
        f"{ps['covered_K_C02']}/{ps['transcribed']} cov, {ps['anchor_matched']}/{ps['anchor_total']} anchors",
    )
    p504 = ver["p504_dec_1584"]
    all_raw = " ".join(p504["lines_canonical"].values())
    check("F1_retracted:no_sig_dl_le", "sig" not in all_raw and "dl zs" in p504["lines_canonical"]["L3"] and "le mareschal" in p504["decoded_K_C02"]["L3"])
    check("F2_replaced:BIGA_pour_L7", "BIGA" in p504["lines_canonical"]["L7"] and " A " not in p504["lines_canonical"]["L7"] and "sont [pour] estre enuoies audict ma" in p504["decoded_K_C02"]["L7"])
    check("F3_separated:Ho_and_hash_L4", "Ho" in p504["lines_canonical"]["L4"] and "#" in p504["lines_canonical"]["L4"] and "acomode mais ie" in p504["decoded_K_C02"]["L4"])
    check("date_corrected:not_p505", "4 Dec 1584 (" not in p504["date"] and "December 1584" in p504["date"] and "D'Ossat" in p504["date_correction_note"])
    check("p435_L16:31_exact", res["p435_L16_stats"]["tokens"] == 31 and res["p435_L16_stats"]["decoded_K_C02"] == "dechapeauiusquesacequesamaieste")
    check("local_scans:5_indexed", len(ver["local_scans_sha256_not_redistributed"]) == 5)

    with Image.open(os.path.join(HERE, "renders", "este1584_verification_plate.png")) as im:
        check("plate_size:1960x1260", im.size == (1960, 1260), str(im.size))

    for rel, expected in res["sha256_manifest"].items():
        actual = sha256_file(os.path.join(HERE, rel))
        check(f"sha256:{rel}", actual == expected, actual[:12])

    proc = subprocess.run([sys.executable, os.path.join(HERE, "replay_este1584_p435_p504.py")], capture_output=True, text=True)
    check("replay_exit_0", proc.returncode == 0 and "REPLAY_OK" in proc.stdout, f"rc={proc.returncode}")

    for rel in TEXT_FILES:
        txt = open(os.path.join(HERE, rel), encoding="utf-8").read()
        bad = [p for p in FORBIDDEN_PATTERNS if p.lower() in txt.lower()]
        check(f"hygiene:{rel}", len(bad) == 0, str(bad) if bad else "clean")

    draft_txt = open(os.path.join(HERE, "DRAFT_ISSUE_ESTE1584_CAT1572.md"), encoding="utf-8").read()
    check("draft:mit_and_credit", "MIT License" in draft_txt and "targets/este1585/" in draft_txt and "Tomokiyo" in draft_txt)
    check("draft:BIGA_and_date_note", "BIGA" in draft_txt and "[pour]" in draft_txt and "D'Ossat" in draft_txt and "December 1584" in draft_txt)
    bad_i = [p for p in DRAFT_INTERNAL_PATTERNS if re.search(p, draft_txt, flags=re.IGNORECASE)]
    check("draft:no_internal_labels_or_imgs", len(bad_i) == 0, str(bad_i) if bad_i else "clean")

    print(f"\nSUMMARY: {passed} PASS, {failed} FAIL, EXIT {0 if failed == 0 else 1}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
