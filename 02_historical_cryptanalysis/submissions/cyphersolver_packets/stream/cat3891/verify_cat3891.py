#!/usr/bin/env python3
"""Standalone verifier for cat3891 (Bryggen stick N B530: æsþrþ:nsrlrlrrr??).

Works both inside the working sortie folder and standalone in a mirrored packet
directory (via STATIC_WHITELIST fallback when packet_manifest.json is absent).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

STATIC_WHITELIST = [
    "REPORT_cat3891.md",
    "cat3891_groups.tsv",
    "cat3891_verified.json",
    "replay_cat3891.py",
    "verify_cat3891.py",
    "LICENSE",
]

EXPECTED_NORDBY_SHA = "bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0"


def main() -> int:
    here = Path(__file__).resolve().parent
    checks: list[tuple[str, bool, str]] = []

    def rec(name: str, ok: bool, detail: str = "") -> None:
        checks.append((name, ok, detail))

    mp = here / "packet_manifest.json"
    if mp.is_file():
        wl = json.loads(mp.read_text(encoding="utf-8")).get("mirror_whitelist", STATIC_WHITELIST)
    else:
        wl = STATIC_WHITELIST
    missing = [f for f in wl if not (here / f).is_file() or (here / f).stat().st_size == 0]
    rec("whitelist_files_present_nonempty", not missing, f"missing={missing}")

    tsv_p = here / "cat3891_groups.tsv"
    lines = [
        ln for ln in tsv_p.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    ids = [r["rune_id"] for r in rows]
    expected_ids = ["r.1", "r.2", "r.3", "r.4", "r.5", "div"] + [f"r.{i}" for i in range(6, 17)]
    rec("tsv_17_rows_r1_to_r16_plus_div", ids == expected_ids, f"count={len(ids)}")
    rec("tsv_no_duplicate_ids", len(ids) == len(set(ids)))

    vj = json.loads((here / "cat3891_verified.json").read_text(encoding="utf-8"))
    sys.path.insert(0, str(here))
    import replay_cat3891 as rep

    recomputed = rep.run_analysis(here)
    rec("verdict_is_traffic_card_only", vj["verdict"] == "TRAFFIC_CARD_ONLY" == recomputed["verdict"])
    rec("minni_excluded_by_n", "n" in recomputed["jotunvillur_minni_excluded_by"])
    rec(
        "prefix_einarr_sole_hit",
        len(recomputed["prefix_r1_r5"]["real_name_hits"]) == 1
        and recomputed["prefix_r1_r5"]["real_name_hits"][0]["string"] == "æinar",
    )
    rec(
        "suffix_spaces_match_replay",
        vj["suffix_r6_r16"]["intact_9_space"] == recomputed["suffix_r6_r16"]["intact_9_space"] == 186624
        and vj["suffix_r6_r16"]["damaged_11_probable_space"] == recomputed["suffix_r6_r16"]["damaged_11_probable_space"] == 5971968
        and vj["suffix_r6_r16"]["damaged_11_full_space"] == recomputed["suffix_r6_r16"]["damaged_11_full_space"] == 11197440,
    )
    rec("zero_post_name_formula_hits", len(recomputed["suffix_r6_r16"]["formula_hits"]) == 0)

    # R1/R3/R5: verify EVERY tested 9-11 rune formula uses only the 16-rune JV_MEIRI_DEC output union
    jv_out_alpha = {ch for vals in rep.JV_MEIRI_DEC.values() for ch in vals}
    tested_formulas = [
        w for w, g in rep.POST_NAME_FORMULAS_9_TO_11.items()
        if 9 <= len(w) <= 11 and not any(t in g for t in ("abbrev.", "unatt.", "ungramm."))
    ]
    bad_chars = [(w, sorted(set(w) - jv_out_alpha)) for w in tested_formulas if set(w) - jv_out_alpha]
    rec("formulas_strictly_yf16_reachable", not bad_chars and len(tested_formulas) == 16, f"n={len(tested_formulas)}, bad={bad_chars}")

    # R1: verify t != þ in meiri decryption table
    rec(
        "r1_no_t_thorn_confusion",
        "t" in rep.JV_MEIRI_DEC["r"] and "þ" in rep.JV_MEIRI_DEC["s"]
        and "þ" not in rep.JV_MEIRI_DEC["r"] and "t" not in rep.JV_MEIRI_DEC["s"],
    )

    rec_shas = {e["file"]: e["sha256"] for e in vj.get("source_artifacts", [])}
    rec("nordby_sha256_in_json", rec_shas.get("Nordby_2018_Lonnruner.pdf") == EXPECTED_NORDBY_SHA)
    rep_low = (here / "REPORT_cat3891.md").read_text(encoding="utf-8").lower()
    rec("nordby_sha256_inline_in_report", EXPECTED_NORDBY_SHA in rep_low)

    rep_raw = (here / "REPORT_cat3891.md").read_text(encoding="utf-8")
    rec("report_mit_license_present", "MIT License" in rep_raw)
    rec("report_ai_credit_clean", "Google Gemini (via Google Antigravity)" in rep_raw)

    failed = [c for c in checks if not c[1]]
    for name, ok, detail in checks:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f" ({detail})" if detail else ""))
    print(f"\nVERIFY_CAT3891: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)} PASS, {len(failed)} FAIL)")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
