#!/usr/bin/env python3
"""MIT License.

Packet integrity verifier for the 1921 Odesa-Vaslui "Engineer Zaharia" cluster.
Checks JSON/TSV parity, MIT license, codebook elimination table integrity,
and executes replay_zaharia1921.py.
"""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent


def main() -> int:
    errors: list[str] = []

    req_files = [
        "LICENSE",
        "HUNT34B_REPORT.md",
        "zaharia1921_verified.json",
        "zaharia1921_messages.tsv",
        "codebook_elimination.tsv",
        "replay_zaharia1921.py",
        "verify_hunt34b.py",
    ]
    for fn in req_files:
        p = HERE / fn
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {fn}")

    lic = (HERE / "LICENSE").read_text(encoding="utf-8") if (HERE / "LICENSE").exists() else ""
    if "MIT License" not in lic:
        errors.append("LICENSE missing MIT License header")

    data = json.loads((HERE / "zaharia1921_verified.json").read_text(encoding="utf-8"))
    if data.get("plaintext_break_claimed") is not False:
        errors.append("honest negative verdict must have plaintext_break_claimed == false")
    if data.get("verdict") != "UNSOLVED_NEGATIVE_RESULT_WITH_STRUCTURAL_PROOF":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    # Check codebook TSV row count matches JSON
    cb_lines = (HERE / "codebook_elimination.tsv").read_text(encoding="utf-8").splitlines()
    if len(cb_lines) - 1 != len(data["codebooks_tested"]):
        errors.append(f"codebook TSV rows {len(cb_lines)-1} != JSON {len(data['codebooks_tested'])}")

    # Check report embeds PDF SHA-256
    report = (HERE / "HUNT34B_REPORT.md").read_text(encoding="utf-8")
    pdf_sha = data["archive_source"]["pdf_sha256"]
    if pdf_sha not in report:
        errors.append("HUNT34B_REPORT.md missing primary PDF SHA-256")
    for rel, meta in data["primary_file_hashes"].items():
        if meta["sha256"] not in report:
            errors.append(f"HUNT34B_REPORT.md missing SHA-256 for {rel}")

    # Run replay script
    res = subprocess.run([sys.executable, str(HERE / "replay_zaharia1921.py")], capture_output=True, text=True)
    if res.returncode != 0 or "REPLAY_OK: 0 errors" not in res.stdout:
        errors.append(f"replay failed: rc={res.returncode} out={res.stdout!r} err={res.stderr!r}")
    else:
        print(res.stdout.strip())

    if errors:
        print(f"VERIFY_FAIL: {len(errors)} errors")
        for e in errors:
            print("  -", e)
        return 1

    print(f"VERIFY_OK: 0 errors | {len(data['messages'])} messages | {len(data['codebooks_tested'])} codebooks eliminated | verdict={data['verdict']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
