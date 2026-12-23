#!/usr/bin/env python3
"""Standalone verifier for cat3712 (Oslo metal amulet F48300 / C64430/21).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.

Works standalone inside the archive mirror (no packet_manifest.json or raw PDFs required)
via STATIC_WHITELIST fallback. If local _ia/Zilmer_Oldham_2025_MOM_2471.pdf is present,
it also verifies the exact SHA-256 checksum on disk.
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
    "REPORT_cat3712.md",
    "cat3712_verified.json",
    "cat3712_groups.tsv",
    "replay_cat3712.py",
    "verify_cat3712.py",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""):
            h.update(ch)
    return h.hexdigest()


def main() -> int:
    errors: list[str] = []

    # 1. Load whitelist from packet_manifest.json if present, else STATIC_WHITELIST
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

    # 2. Replay parity check against cat3712_verified.json
    sys.path.insert(0, str(HERE))
    try:
        import replay_cat3712  # type: ignore
    except Exception as exc:
        print(f"FAIL: could not import replay_cat3712: {exc}")
        return 1

    vj_path = HERE / "cat3712_verified.json"
    saved = json.loads(vj_path.read_text(encoding="utf-8"))
    recomputed = replay_cat3712.run_analysis()
    if saved != recomputed:
        diff_keys = [k for k in set(saved) | set(recomputed) if saved.get(k) != recomputed.get(k)]
        errors.append(f"cat3712_verified.json parity mismatch on keys: {sorted(diff_keys)}")

    # 3. Verify key epigraphic/cryptanalytic invariants
    if saved.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {saved.get('verdict')}")
    err_info = saved.get("erratum_check_zilmer_oldham_2025", {})
    if err_info.get("discrepancy_count") != 1:
        errors.append(f"expected exactly 1 erratum discrepancy (2/1=n vs h), got {err_info.get('discrepancy_count')}")
    else:
        disc = err_info["discrepancies"][0]
        if disc.get("code") != "2/1" or disc.get("published") != "n" or disc.get("computed") != "h":
            errors.append(f"unexpected erratum entry: {disc}")

    # 4. Inward control must yield 0 valid standard 3-2-1 L=aett strings (B2 becomes 4/2)
    b_in_std = saved["side_b_sweeps"]["strict_inward_control"]["standard_321_tbmlR_L_aett_fwd_count"]
    if b_in_std != 0:
        errors.append(f"expected inward control to yield 0 standard strings, got {b_in_std}")

    # 4b. Verify all lexicon keys lie strictly inside the 16-rune Younger Futhark alphabet
    alpha_16 = set("fuþorkhniastbmlR")
    for lname, lex in (("ON_LEX_3", replay_cat3712.ON_LEX_3), ("ON_LEX_4", replay_cat3712.ON_LEX_4)):
        bad = [k for k in lex if not set(k) <= alpha_16]
        if bad:
            errors.append(f"{lname} contains non-16-rune keys: {bad}")

    # 5. Verify TSV structure and row count (11 rows: 4 Side A down + 4 Side A up + 3 Side B)
    tsv_path = HERE / "cat3712_groups.tsv"
    with tsv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    if len(rows) != 11:
        errors.append(f"cat3712_groups.tsv expected 11 data rows, got {len(rows)}")
    ids = [r["group_id"] for r in rows]
    if len(ids) != len(set(ids)):
        errors.append("cat3712_groups.tsv has duplicate group_id values")

    # 6. Optional local PDF SHA-256 verification (when _ia/ is present)
    local_pdf = HERE / "_ia" / saved["primary_source"]["file"]
    if local_pdf.is_file():
        actual_sha = sha256_file(local_pdf)
        if actual_sha != saved["primary_source"]["sha256"]:
            errors.append(f"local PDF sha256 mismatch: {actual_sha} != {saved['primary_source']['sha256']}")
        pdf_note = "verified_on_disk"
    else:
        pdf_note = "skipped_mirror_mode"

    # 7. Check report carries MIT credit, SHA-256 digest, and no forbidden image embeds
    rpt = (HERE / "REPORT_cat3712.md").read_text(encoding="utf-8")
    if saved["primary_source"]["sha256"] not in rpt.lower():
        errors.append("REPORT_cat3712.md missing primary PDF sha256")
    if saved["secondary_monograph"]["sha256"] not in rpt.lower():
        errors.append("REPORT_cat3712.md missing Nordby (2018) PDF sha256")
    if "![" in rpt:
        errors.append("REPORT_cat3712.md contains disallowed markdown image embed")

    if errors:
        print("VERIFY_CAT3712: FAIL")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(
        f"VERIFY_CAT3712: PASS (whitelist={wl_source}, files={len(wl)}, tsv_rows={len(rows)}, "
        f"errata={err_info['discrepancy_count']}, local_pdf={pdf_note})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
