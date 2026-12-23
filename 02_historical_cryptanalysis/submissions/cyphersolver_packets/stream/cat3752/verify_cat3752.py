#!/usr/bin/env python3
"""Standalone verifier for cat3752 (Bryggen runic stick N B556 / BRM 0/79839).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.

Works standalone inside the archive mirror (no packet_manifest.json or raw PDFs required)
via STATIC_WHITELIST fallback. Verifies SHA-256 checksums for any local _ia/ files present.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat3752.md",
    "cat3752_verified.json",
    "cat3752_groups.tsv",
    "replay_cat3752.py",
    "verify_cat3752.py",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""):
            h.update(ch)
    return h.hexdigest()


def main() -> int:
    errors: list[str] = []

    mp = HERE / "packet_manifest.json"
    if mp.is_file():
        wl = json.loads(mp.read_text(encoding="utf-8")).get("mirror_whitelist", STATIC_WHITELIST)
        wl_source = "packet_manifest.json"
    else:
        wl = STATIC_WHITELIST
        wl_source = "STATIC_WHITELIST"

    for rel in wl:
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing or empty whitelisted file: {rel}")

    sys.path.insert(0, str(HERE))
    try:
        import replay_cat3752  # type: ignore
    except Exception as exc:
        print(f"FAIL: could not import replay_cat3752: {exc}")
        return 1

    vj_path = HERE / "cat3752_verified.json"
    saved = json.loads(vj_path.read_text(encoding="utf-8"))
    recomputed = replay_cat3752.run_analysis()
    if saved != recomputed:
        diff_keys = [k for k in set(saved) | set(recomputed) if saved.get(k) != recomputed.get(k)]
        errors.append(f"cat3752_verified.json parity mismatch on keys: {sorted(diff_keys)}")

    if saved.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {saved.get('verdict')}")

    # Verify 16-rune alphabet purity of ON_LEX_3
    alpha_16 = set("fuþorkhniastbmlR")
    bad = [k for k in replay_cat3752.ON_LEX_3 if not set(k) <= alpha_16]
    if bad:
        errors.append(f"ON_LEX_3 contains non-16-rune keys: {bad}")

    # Verify key invariants: 11 divisions tested (9 documented + 2 unattested reversed controls), 0 documented valid for 5/4
    sv = saved["system_validity_5_4"]
    if sv["systems_tested"] != 11:
        errors.append(f"expected 11 divisions tested, got {sv['systems_tested']}")
    if sv["valid_in_documented_systems"] != 0:
        errors.append(f"expected 0 documented systems valid for 5/4, got {sv['valid_in_documented_systems']}")
    epi_valid = [r["system"] for r in sv["details"] if r["attested_epigraphically"] and r["valid_for_5_4"]]
    if epi_valid:
        errors.append(f"epigraphically attested system unexpectedly valid for 5/4: {epi_valid}")

    # Verify b1 strict 2/2 maps universally to 'n'
    if saved["b1_analysis"]["strict_2_2_unique_values"] != ["n"]:
        errors.append(f"unexpected b1 strict 2/2 mapping: {saved['b1_analysis']['strict_2_2_unique_values']}")

    # Verify TSV structure
    tsv_path = HERE / "cat3752_groups.tsv"
    with tsv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    if len(rows) != 9:
        errors.append(f"cat3752_groups.tsv expected 9 rows, got {len(rows)}")
    ids = [r["group_id"] for r in rows]
    if len(ids) != len(set(ids)):
        errors.append("cat3752_groups.tsv has duplicate group_id values")

    # Verify local _ia/ SHA-256 digests when present
    checked_disk = 0
    for src in saved.get("sources", []):
        lp = HERE / "_ia" / src["file"]
        if lp.is_file():
            checked_disk += 1
            actual = sha256_file(lp)
            if actual != src["sha256"]:
                errors.append(f"SHA-256 mismatch for {src['file']}: {actual} != {src['sha256']}")

    # Verify report carries all source SHA-256 digests and zero image embeds
    rpt = (HERE / "REPORT_cat3752.md").read_text(encoding="utf-8")
    low_rpt = rpt.lower()
    for src in saved.get("sources", []):
        if src["sha256"] not in low_rpt:
            errors.append(f"REPORT_cat3752.md missing sha256 for {src['file']}")
    if "![" in rpt:
        errors.append("REPORT_cat3752.md contains disallowed markdown image embed")

    if errors:
        print("VERIFY_CAT3752: FAIL")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(
        f"VERIFY_CAT3752: PASS (whitelist={wl_source}, files={len(wl)}, tsv_rows={len(rows)}, "
        f"systems={sv['systems_tested']}, local_sources={checked_disk}/{len(saved['sources'])})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
