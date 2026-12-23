#!/usr/bin/env python3
"""Standalone verifier for Cat 12029 packet (passes inside mirror repo without packet_manifest.json).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat12029.md",
    "STAGED_ISSUE_CAT12029.md",
    "cat12029_errata.tsv",
    "cat12029_key.tsv",
    "cat12029_tokens.tsv",
    "cat12029_verified.json",
    "replay_cat12029.py",
    "verify_cat12029.py",
]


def load_whitelist() -> list[str]:
    mp = HERE / "packet_manifest.json"
    if mp.is_file():
        data = json.loads(mp.read_text(encoding="utf-8"))
        return list(data.get("mirror_whitelist", STATIC_WHITELIST))
    return STATIC_WHITELIST


def read_tsv(name: str) -> list[dict[str, str]]:
    lines = [
        ln for ln in (HERE / name).read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    return list(csv.DictReader(lines, delimiter="\t"))


def main() -> int:
    wl = load_whitelist()
    for rel in wl:
        p = HERE / rel
        assert p.is_file(), f"Missing whitelisted file: {rel}"

    # 1. Verify replay_cat12029.py read-only parity
    rc = subprocess.run([sys.executable, "-B", str(HERE / "replay_cat12029.py")], check=False).returncode
    assert rc == 0, f"replay_cat12029.py failed with rc={rc}"

    # 2. Cross-check JSON vs TSV counts
    v = json.loads((HERE / "cat12029_verified.json").read_text(encoding="utf-8"))
    toks = read_tsv("cat12029_tokens.tsv")
    keys = read_tsv("cat12029_key.tsv")
    errs = read_tsv("cat12029_errata.tsv")

    assert v["catalogue_id"] == 12029
    assert v["verdict"] == "PARTIAL_BREAK"
    assert len(toks) == v["counts"]["total_groups"] == 436, f"toks={len(toks)}"
    assert len(keys) == v["counts"]["verified_key_tsv_rows"], f"keys={len(keys)}"
    assert len(errs) == v["counts"]["errata_total_rows"], f"errs={len(errs)}"
    assert len(v["nara_scans"]) == 14

    # 3. Verify key uniqueness
    codes = [r["codegroup"] for r in keys]
    assert len(codes) == len(set(codes)), "Duplicate codegroup in cat12029_key.tsv"

    # 4. Verify digit-'8' zero anomaly in baseline ww1ciphers transcript
    d = v["digit_8_forensics"]
    assert d["f0691_ww1ciphers_ferndruck"]["count_8_all"] == 0
    assert d["f0616_typewriter"]["count_8_all"] >= 20
    assert d["f0618_typewriter"]["count_8_all"] >= 40
    assert float(d["exact_binomial_p_zero_8s_all"]) < 1e-30

    # 5. Verify archive-only banner on staged issue
    staged = (HERE / "STAGED_ISSUE_CAT12029.md").read_text(encoding="utf-8")
    assert staged.startswith("> **STAGED ARCHIVE-ONLY**"), "Missing STAGED ARCHIVE-ONLY banner"

    # 6. Verify no raw binary image embeds in markdown
    for md_name in ("REPORT_cat12029.md", "STAGED_ISSUE_CAT12029.md"):
        txt = (HERE / md_name).read_text(encoding="utf-8")
        assert "![" not in txt, f"Unexpected image embed in {md_name}"

    print(
        f"VERIFY PASS: Cat 12029 | tokens={len(toks)} | keys={len(keys)} | errata={len(errs)} "
        f"| scans={len(v['nara_scans'])} | P_zero_8s={d['exact_binomial_p_zero_8s_all']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
