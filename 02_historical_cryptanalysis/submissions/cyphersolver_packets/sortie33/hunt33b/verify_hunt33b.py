#!/usr/bin/env python3
"""Deterministic verifier for Sortie 33 / Track 33B (hunt33b_global_queue)."""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
IA = HERE / "_ia"

PASS = 0
FAIL = 0


def check(label: str, cond: bool, detail: str = ""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"  [PASS] {label}" + (f" ({detail})" if detail else ""))
    else:
        FAIL += 1
        print(f"  [FAIL] {label}" + (f" ({detail})" if detail else ""))


def main():
    jpath = HERE / "wbh_11193_11195_verified.json"
    rpath = HERE / "HUNT33B_REPORT.md"
    check("deliverables_exist", jpath.is_file() and rpath.is_file())
    data = json.loads(jpath.read_text(encoding="utf-8"))

    # 1. Verdict & Gate 1
    check("verdict_traffic_card_only", data["verdict"] == "TRAFFIC_CARD_ONLY")
    check("gate1_open_zero_hits", data["gate1"]["status"] == "OPEN_NO_SOLUTIONS" and data["gate1"]["live_gh_api_exact_hits"] == 0)

    # 2. #11193 dual-witness collation & stats
    t93 = data["targets"]["11193"]
    g82 = t93["groups_p028_raw"]
    g81 = t93["groups_collated_81"]
    check("c11193_counts", len(g82) == 82 and len(g81) == 81 and len(t93["witness_collation"]["p026_omitted_11_groups"]) == 11)
    check("c11193_all_5digit", all(len(g) == 5 and g.isdigit() for g in g82))
    check("c11193_pearson_gt_085", t93["stats"]["collated_81"]["pearson_r_vs_swet_key"] > 0.85, str(t93["stats"]["collated_81"]["pearson_r_vs_swet_key"]))
    check("c11193_sa_honest_negative", t93["sa_blind_search"]["status"] == "UNCONVERGED_REQUIRES_HEAVIER_SEARCH")

    # 3. #11195 transcription & recomputed MARS NOWY laws
    t95 = data["targets"]["11195"]
    g95 = t95["groups"]
    body = g95[1:]
    check("c11195_counts", len(g95) == 134 and len(body) == 133)
    check("c11195_all_5digit", all(len(g) == 5 and g.isdigit() for g in g95))
    in5 = sum(1 for g in body if g[2] in "12358")
    in38 = sum(1 for g in body if 1 <= int(g[:2]) <= 38)
    in28 = sum(1 for g in body if 1 <= int(g[3:]) <= 28)
    same_p = [(a, b) for a, b in zip(body, body[1:]) if a[:2] == b[:2]]
    same_p_pm1 = sum(1 for a, b in same_p if abs(int(a[3:]) - int(b[3:])) == 1)
    check("c11195_d2_in_12358", in5 == 130 and t95["stats"]["d2_in_12358"] == 130, f"{in5}/133")
    check("c11195_d01_in_01_38", in38 == 131 and t95["stats"]["d01_in_01_38"] == 131, f"{in38}/133")
    check("c11195_d34_in_01_28", in28 == 132 and t95["stats"]["d34_in_01_28"] == 132, f"{in28}/133")
    check("c11195_same_p_col_pm1", len(same_p) == 16 and same_p_pm1 == 12, f"{same_p_pm1}/{len(same_p)}")
    check("c11195_inline_corr_noted", "23153 = 23101" in t95["inline_correction"] and "23101" in g95)

    # 4. Re-hash local manifest entries on disk
    man = data["local_sha256_manifest"]
    check("manifest_count_8", len(man) == 8, f"len={len(man)}")
    ok_sha = 0
    for e in man:
        p = IA / e["file"]
        if not p.is_file():
            continue
        h = hashlib.sha256()
        with p.open("rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        if h.hexdigest() == e["sha256"] and p.stat().st_size == e["bytes"]:
            ok_sha += 1
    check("manifest_sha256_all_match", ok_sha == len(man), f"{ok_sha}/{len(man)}")

    print(f"\nSUMMARY: {PASS} PASS, {FAIL} FAIL")
    if FAIL:
        sys.exit(1)
    print("VERIFY_HUNT33B: EXIT 0")


if __name__ == "__main__":
    main()
