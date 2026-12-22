#!/usr/bin/env python3
"""Standalone & local verification harness for catalogue 11566 (WVO nr. 57).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat11566.md",
    "STAGED_ISSUE_cat11566.md",
    "cat11566_verified.json",
    "cat11566_key.tsv",
    "cat11566_lines.tsv",
    "replay_cat11566.py",
    "verify_cat11566.py",
]

FORBIDDEN_TOKENS = (
    "Users" + "\\" + "kabel",
    "Users" + "/" + "kabel",
    "C:" + "\\" + "Users",
    "C:" + "/" + "Users",
    "papers" + "_2027",
    "projects" + "\\" + "test",
    "projects" + "/" + "test",
    "file" + "://",
    "BUREAU" + "-8",
    "@" + "coordinator",
    "@" + "de" + "sk",
    "@" + "dbour" + "deau",
    "@" + "bdu" + "dout",
)

ROLE_RES = (
    re.compile(r"\b" + "De" + r"sk\s*[1-6]\b"),
    re.compile(r"\b" + "de" + r"sk[1-6]-", re.IGNORECASE),
)

JARGON_RES = (
    re.compile(r"\b" + "sor" + r"tie\s*\d+", re.IGNORECASE),
    re.compile(r"\b" + "hu" + r"nt\s*\d+", re.IGNORECASE),
    re.compile(r"\b" + "bur" + r"eau-8\b", re.IGNORECASE),
)

IMG_EMBED_RE = re.compile(r"!\[[^\]]*\]\([^)]+\)|\.(?:png|jpe?g|tiff?|pdf|webp|bmp|gif)\b", re.IGNORECASE)


def main() -> int:
    # Guard packet_manifest.json so verification also passes standalone inside the mirror repo.
    manifest_path = HERE / "packet_manifest.json"
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        whitelist = manifest["mirror_whitelist"]
        assert "packet_manifest.json" not in whitelist, "packet_manifest.json must not be mirrored"
    else:
        whitelist = STATIC_WHITELIST

    # 1. All whitelisted files exist and are non-empty.
    for rel in whitelist:
        p = HERE / rel
        assert p.is_file() and p.stat().st_size > 0, f"Missing or empty deliverable: {rel}"

    # 2. Deterministic replay exits 0.
    proc = subprocess.run([sys.executable, str(HERE / "replay_cat11566.py")], capture_output=True, text=True, check=False)
    assert proc.returncode == 0, f"replay_cat11566.py failed ({proc.returncode}): {proc.stdout}\n{proc.stderr}"

    # 3. Cross-check verified JSON vs TSV tables.
    data = json.loads((HERE / "cat11566_verified.json").read_text(encoding="utf-8"))
    key_lines = [ln for ln in (HERE / "cat11566_key.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    key_rows = list(csv.DictReader(key_lines, delimiter="\t"))
    key_map = {r["glyph"]: r["value"] for r in key_rows}
    for row in data["key_table"]:
        assert key_map.get(row["glyph"]) == row["value"], f"Key TSV drift on {row['glyph']!r}"

    ln_lines = [ln for ln in (HERE / "cat11566_lines.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    ln_rows = list(csv.DictReader(ln_lines, delimiter="\t"))
    assert len(ln_rows) == len(data["lines"])
    for jrow, trow in zip(data["lines"], ln_rows):
        assert jrow["line"] == trow["line"]
        assert jrow["raw_tokens"] == trow["raw_tokens"]
        assert jrow["strict_decode"] == trow["strict_decode"]

    # 4. Hygiene check across all whitelisted files (skip self for split literal defs).
    for rel in whitelist:
        txt = (HERE / rel).read_text(encoding="utf-8")
        if rel != "verify_cat11566.py":
            for tok in FORBIDDEN_TOKENS:
                assert tok not in txt, f"Forbidden token {tok!r} in {rel}"
            for rx in ROLE_RES + JARGON_RES:
                m = rx.search(txt)
                assert m is None, f"Forbidden jargon/role {m.group(0)!r} in {rel}"
        if rel == "STAGED_ISSUE_cat11566.md":
            assert "STAGED ARCHIVE-ONLY" in txt[:250], "Missing STAGED ARCHIVE-ONLY banner"
            assert not re.search(r"!\[[^\]]*\]\(", txt), "Image embed found in staged issue"
            for sha_entry in data["archive_sources"]:
                assert sha_entry["sha256"] in txt, f"Missing SHA-256 for {sha_entry['file']} in staged issue"

    # 5. Report matches key JSON stats.
    report = (HERE / "REPORT_cat11566.md").read_text(encoding="utf-8")
    m = data["metrics"]
    for needle in [
        str(m["cipher_tokens_excl_dots"]),
        str(m["total_tokens_incl_dots"]),
        f"{m['index_of_coincidence_raw']:.4f}",
        f"{m['index_of_coincidence_merged_2z']:.4f}",
        f"{m['clean_deciphered_pct']:.1f}%",
    ]:
        assert needle in report, f"Report missing metric {needle!r}"

    print(f"PASS: verify_cat11566.py ({len(whitelist)} whitelisted files, replay EXIT 0, JSON/TSV/report synced, hygiene clean)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
