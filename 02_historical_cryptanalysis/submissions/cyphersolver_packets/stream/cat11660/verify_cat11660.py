#!/usr/bin/env python3
"""Independent verification suite for catalogue 11660 (Casa Comum 04504.004.030).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import replay_cat11660 as rp


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    failures: list[str] = []

    vj = json.loads((HERE / "verified_cat11660.json").read_text(encoding="utf-8"))
    key = rp.load_key(HERE / "key_cat11660.tsv")
    res = rp.replay()

    # 1. Key determinism & bijectivity (1 symbol -> 1 plaintext letter, no duplicate plaintext except J=I note)
    seen_plain: dict[str, str] = {}
    for sym, meta in key.items():
        pl = meta["plaintext_letter"].strip()
        if pl in seen_plain and seen_plain[pl] != sym:
            failures.append(f"duplicate plaintext {pl}: {seen_plain[pl]} vs {sym}")
        seen_plain[pl] = sym

    # 2. Replay parity & zero-occurrence / attestation hygiene
    if res["forward_mismatches"]:
        failures.append(f"forward_mismatches={res['forward_mismatches']}")
    if res["attestation_mismatches"]:
        failures.append(f"attestation_mismatches={res['attestation_mismatches']}")
    if res["zero_occurrence_entries"]:
        failures.append(f"zero_occurrence_entries={res['zero_occurrence_entries']}")

    # 3. Verify verified_cat11660.json summary matches replay output programmatically
    if vj.get("strict_decoded_lines") != res["strict_decoded_lines"]:
        failures.append("verified JSON strict_decoded_lines != replay output")
    if vj.get("attestation_summary", {}).get("active_entries") != res["key_entries_active"]:
        failures.append("verified JSON active_entries mismatch")
    if vj.get("attestation_summary", {}).get("multi_ge2") != res["attestation_multi_ge2"]:
        failures.append("verified JSON multi_ge2 mismatch")
    if vj.get("attestation_summary", {}).get("singletons_1x") != res["attestation_singletons_1x"]:
        failures.append("verified JSON singletons_1x mismatch")

    # 4. Local scan SHA-256 check when _ia/ is present
    ia_dir = HERE / "_ia"
    checked_scans = 0
    for sc in vj.get("source_scans", []):
        lp = ia_dir / sc["file"]
        if lp.is_file():
            checked_scans += 1
            actual = sha256_file(lp)
            if actual != sc["sha256"]:
                failures.append(f"SHA-256 mismatch for {sc['file']}: {actual} != {sc['sha256']}")

    # 5. Hygiene check on whitelisted packet text files (split forbidden literals)
    forbidden = (
        "Users" + "\\" + "kabel",
        "Users" + "/" + "kabel",
        "papers" + "_2027",
        "projects" + "\\" + "test",
        "file" + "://",
        "BUREAU" + "-8",
    )
    manifest_path = HERE / "packet_manifest.json"
    static_whitelist = (
        "LICENSE",
        "REPORT_cat11660.md",
        "STAGED_ISSUE_cat11660.md",
        "verified_cat11660.json",
        "key_cat11660.tsv",
        "transcription_cat11660.tsv",
        "replay_cat11660.py",
        "verify_cat11660.py",
    )
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        whitelist = manifest.get("mirror_whitelist", list(static_whitelist))
    else:
        whitelist = list(static_whitelist)
    for rel in whitelist:
        p = HERE / rel
        if not p.is_file():
            failures.append(f"missing whitelisted file: {rel}")
            continue
        if rel == "verify_cat11660.py":
            continue
        txt = p.read_text(encoding="utf-8", errors="replace").lower()
        for tok in forbidden:
            if tok.lower() in txt:
                failures.append(f"forbidden token {tok!r} in {rel}")

    if failures:
        print("VERIFY_FAIL:")
        for f in failures:
            print("  -", f)
        return 1

    print(
        f"VERIFY_PASS: cat=11660 active_key={res['key_entries_active']} "
        f"({res['attestation_multi_ge2']} >=2x + {res['attestation_singletons_1x']} 1x) "
        f"tokens={res['total_tokens']} scans_checked={checked_scans}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
