#!/usr/bin/env python3
"""MIT License.

Packet integrity verifier for Sortie 35B (1864 Mrozowicki Danubian copybook).
"""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent


def main() -> int:
    errors: list[str] = []
    req = [
        "LICENSE",
        "HUNT35B_REPORT.md",
        "mrozowicki1864_verified.json",
        "mrozowicki1864_tokens.tsv",
        "replay_mrozowicki1864.py",
        "verify_hunt35b.py",
    ]
    for fn in req:
        p = HERE / fn
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {fn}")

    lic = (HERE / "LICENSE").read_text(encoding="utf-8") if (HERE / "LICENSE").exists() else ""
    if "MIT License" not in lic:
        errors.append("LICENSE missing MIT License header")

    data = json.loads((HERE / "mrozowicki1864_verified.json").read_text(encoding="utf-8"))
    if data.get("plaintext_break_claimed") is not False:
        errors.append("honest negative verdict must have plaintext_break_claimed == false")
    if data.get("verdict") != "UNSOLVED_NEGATIVE_RESULT_WITH_CORPUS_EXPANSION":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    report = (HERE / "HUNT35B_REPORT.md").read_text(encoding="utf-8")
    for rel, meta in data["primary_file_hashes"].items():
        if meta["sha256"] not in report:
            errors.append(f"HUNT35B_REPORT.md missing SHA-256 for {rel}")

    res = subprocess.run([sys.executable, str(HERE / "replay_mrozowicki1864.py")], capture_output=True, text=True)
    if res.returncode != 0 or "REPLAY_OK: 0 errors" not in res.stdout:
        errors.append(f"replay failed: rc={res.returncode} out={res.stdout!r} err={res.stderr!r}")
    else:
        print(res.stdout.strip())

    if errors:
        print(f"VERIFY_FAIL: {len(errors)} errors")
        for e in errors:
            print("  -", e)
        return 1

    print(
        f"VERIFY_OK: 0 errors | sysA={len(data['system_a_strings'])} strings | "
        f"sysB={len(data['system_b_strings'])} strings | verdict={data['verdict']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
