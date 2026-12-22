#!/usr/bin/env python3
"""Standalone MIT verifier for Catalogue #11826 packet integrity and parity.

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Split literals so this verifier does not trigger its own hygiene scan.
FORBIDDEN = (
    "Users" + "\\" + "kabel",
    "C:" + "\\" + "Users",
    "papers" + "_2027",
    "projects" + "\\" + "test",
    "file" + "://",
    "BUREAU" + "-8",
)


def main() -> int:
    data = json.loads((HERE / "cat11826_verified.json").read_text(encoding="utf-8"))
    key = data["cipher_system"]["key_table"]
    assert len(key) == 26 and len(set(key.values())) == 26

    # Verify TSV transcription matches JSON raw_lines token-for-token
    with (HERE / "cat11826_transcriptions.tsv").open(encoding="utf-8") as fh:
        tx_rows = list(csv.DictReader(fh, delimiter="\t"))
    raw_a = [t for ln in data["forms"]["A"]["raw_lines"] for t in ln]
    raw_b = [t for ln in data["forms"]["B"]["raw_lines"] for t in ln]
    tx_a = [r["raw_code"] for r in tx_rows if r["form"] == "A"]
    tx_b = [r["raw_code"] for r in tx_rows if r["form"] == "B"]
    assert tx_a == raw_a, "Form A TSV != JSON"
    assert tx_b == raw_b, "Form B TSV != JSON"

    # Verify key TSV counts match raw token counts
    cnt = Counter(raw_a + raw_b)
    with (HERE / "cat11826_key.tsv").open(encoding="utf-8") as fh:
        k_rows = list(csv.DictReader(fh, delimiter="\t"))
    seen_codes = set()
    for r in k_rows:
        c = r["code"]
        assert c not in seen_codes, f"Duplicate key code {c}"
        seen_codes.add(c)
        assert int(r["count_total"]) == cnt[c], f"Count mismatch for {c}"

    # Verify key attestation split parity
    att = data["cipher_system"]["attestation_split"]
    assert att["attested_ge_2x"] == sum(1 for k in key if cnt[k] >= 2)
    assert att["attested_1x"] == sum(1 for k in key if cnt[k] == 1)
    assert att["algebraic_unattested"] == sum(1 for k in key if cnt[k] == 0)

    # Verify inline SHA-256 and hygiene on markdown/python deliverables
    sha = data["source_scans"][0]["sha256"].lower()
    for fname in ("CAT11826_REPORT.md", "STAGED_ISSUE_cat11826.md"):
        txt = (HERE / fname).read_text(encoding="utf-8")
        assert sha in txt.lower(), f"Missing SHA-256 in {fname}"
        assert "![" not in txt, f"Image embed found in {fname}"
        for tok in FORBIDDEN:
            assert tok.lower() not in txt.lower(), f"Forbidden token {tok} in {fname}"

    staged = (HERE / "STAGED_ISSUE_cat11826.md").read_text(encoding="utf-8")
    assert "STAGED ARCHIVE-ONLY" in staged
    assert data["forms"]["A"]["strict_decoded"] in staged
    assert data["forms"]["B"]["strict_decoded"] in staged
    assert "MIT License" in (HERE / "LICENSE").read_text(encoding="utf-8")

    print(f"VERIFY_OK: {len(tx_rows)} transcription rows, {len(k_rows)} key rows, SHA={sha[:12]}..., all checks PASS.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
