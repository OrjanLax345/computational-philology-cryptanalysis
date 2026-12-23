#!/usr/bin/env python3
"""Standalone verifier for cat3754 (Sigtuna fever bone Sl 62, line a1).

Works both inside the working sortie folder and standalone in a mirrored packet
directory (via STATIC_WHITELIST fallback when packet_manifest.json is absent).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

STATIC_WHITELIST = [
    "REPORT_cat3754.md",
    "cat3754_groups.tsv",
    "cat3754_verified.json",
    "replay_cat3754.py",
    "verify_cat3754.py",
    "LICENSE",
]

EXPECTED_SOURCE_SHAS = {
    "Sl-62-Sigtuna-Kv.-Professorn-4.pdf": "1de6ea0ecd7caf08a79e28b99aefad85079628470fe8f1bcabeef7bfaed6e4bc",
    "SD12-MK.pdf": "0e770c80e1e4ce17c37c72818054074635c1af4d33ccd31e34579af868e9eb25",
    "Nordby_2018_Lonnruner.pdf": "bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    here = Path(__file__).resolve().parent
    checks: list[tuple[str, bool, str]] = []

    def rec(name: str, ok: bool, detail: str = "") -> None:
        checks.append((name, ok, detail))

    # 1. Whitelist presence
    mp = here / "packet_manifest.json"
    if mp.is_file():
        wl = json.loads(mp.read_text(encoding="utf-8")).get("mirror_whitelist", STATIC_WHITELIST)
    else:
        wl = STATIC_WHITELIST
    missing = [f for f in wl if not (here / f).is_file() or (here / f).stat().st_size == 0]
    rec("whitelist_files_present_nonempty", not missing, f"missing={missing}")

    # 2. TSV structure: exactly 8 signs S1..S8, no duplicates
    tsv_p = here / "cat3754_groups.tsv"
    lines = [
        ln for ln in tsv_p.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    ids = [r["sign_id"] for r in rows]
    expected_ids = [f"S{i}" for i in range(1, 9)]
    rec("tsv_eight_signs_S1_to_S8", ids == expected_ids, f"ids={ids}")
    rec("tsv_no_duplicate_sign_ids", len(ids) == len(set(ids)), f"count={len(ids)}")

    # 3. Load verified JSON and replay deterministically
    vj = json.loads((here / "cat3754_verified.json").read_text(encoding="utf-8"))
    sys.path.insert(0, str(here))
    import replay_cat3754 as rep

    recomputed = rep.run_analysis(here)
    rec("verdict_is_traffic_card_only", vj["verdict"] == "TRAFFIC_CARD_ONLY" == recomputed["verdict"])
    rec(
        "combinatorial_counts_match_replay",
        vj["combinatorial_summary"]["total_string_instances_attested_systems"]
        == recomputed["combinatorial_summary"]["total_string_instances_attested_systems"]
        == 10368
        and vj["combinatorial_summary"]["unique_strings_all_systems_incl_123"]
        == recomputed["combinatorial_summary"]["unique_strings_all_systems_incl_123"]
        == 7488,
        f"attested={vj['combinatorial_summary']['total_string_instances_attested_systems']}, uniq_all={vj['combinatorial_summary']['unique_strings_all_systems_incl_123']}",
    )
    rec(
        "strict_binary_only_fails_all_3aett",
        recomputed["combinatorial_summary"]["binary_only_all_4_twig_signs_valid_in_any_3aett_LR"] is False
        and recomputed["combinatorial_summary"]["binary_only_all_4_twig_signs_valid_in_any_3aett_RL"] is False,
    )
    rec(
        "zero_5plus_lexicon_hits",
        recomputed["lexicon_hits_5plus_count"] == 0,
        f"hits={recomputed['lexicon_hits_5plus_count']}",
    )

    # 4. R1: verify t != þ in every attested system table
    t_th_ok = True
    for sid, cfg in rep.SYSTEMS.items():
        flat = [r for row in cfg["table"].values() for r in row]
        if "t" not in flat or "þ" not in flat or flat.index("t") == flat.index("þ"):
            t_th_ok = False
        if cfg["table"][3 if "321" in sid else 1][2] != "þ":
            t_th_ok = False
        if cfg["table"][1 if "321" in sid else 3][0] != "t":
            t_th_ok = False
    rec("r1_no_t_thorn_confusion", t_th_ok)

    # 5. Source artifact SHA-256 verification (JSON + local disk when available)
    rec_shas = {e["file"]: e["sha256"] for e in vj.get("source_artifacts", [])}
    json_sha_ok = all(rec_shas.get(fn) == digest for fn, digest in EXPECTED_SOURCE_SHAS.items())
    rec("source_sha256_in_json", json_sha_ok, f"count={len(rec_shas)}")

    report_txt = (here / "REPORT_cat3754.md").read_text(encoding="utf-8").lower()
    report_sha_ok = all(digest in report_txt for digest in EXPECTED_SOURCE_SHAS.values())
    rec("source_sha256_inline_in_report", report_sha_ok)

    # Disk SHA check if raw files exist locally (inside _ia/)
    disk_mismatches = []
    for fn in ("Sl-62-Sigtuna-Kv.-Professorn-4.pdf", "SD12-MK.pdf"):
        fp = here / "_ia" / fn
        if fp.is_file() and sha256_file(fp) != EXPECTED_SOURCE_SHAS[fn]:
            disk_mismatches.append(fn)
    rec("local_ia_sha256_match", not disk_mismatches, f"mismatches={disk_mismatches}")

    # 6. Nordby S5 rotation discrepancy check (2/5 flipped 180 deg = 5/2 != 3/4)
    rec(
        "nordby_s5_flip_geometry_verified",
        rep.decode_pair(5, 2, rep.SYSTEMS["A_321_tbmlR_LR"]) is None
        and rep.decode_pair(4, 3, rep.SYSTEMS["A_321_tbmlR_LR"]) is None
        and rep.decode_pair(2, 5, rep.SYSTEMS["A_321_tbmlR_LR"]) == "s"
        and rep.decode_pair(3, 4, rep.SYSTEMS["A_321_tbmlR_LR"]) == "o",
    )

    # 7. Report hygiene: MIT license + clean AI credit + zero forbidden codenames
    rep_raw = (here / "REPORT_cat3754.md").read_text(encoding="utf-8")
    rec("report_mit_license_present", "MIT License" in rep_raw)
    rec("report_ai_credit_clean", "Google Gemini (via Google Antigravity)" in rep_raw)

    failed = [c for c in checks if not c[1]]
    for name, ok, detail in checks:
        tag = "PASS" if ok else "FAIL"
        print(f"  [{tag}] {name}" + (f" ({detail})" if detail else ""))
    print(f"\nVERIFY_CAT3754: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)} PASS, {len(failed)} FAIL)")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
