#!/usr/bin/env python3
"""Deterministic verifier for Sortie 31 / Track 31B (hunt31b_nara_vb)."""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECON_IA = HERE.parent / "hunt31b_global_recon" / "_ia"
LOCAL_DIR = HERE / "_local_t1022"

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
    json_path = HERE / "nara_vb_verified.json"
    report_path = HERE / "HUNT31B_REPORT.md"
    analyze_path = HERE / "analyze_nara_vb.py"
    build_path = HERE / "build_hunt31b_deliverables.py"
    self_path = Path(__file__).resolve()

    check("deliverables_exist", all(p.is_file() for p in [json_path, report_path, analyze_path, build_path]))
    data = json.loads(json_path.read_text(encoding="utf-8"))

    # 1. Verdict & Gate 1
    check("verdict_traffic_card_only", data["verdict"] == "TRAFFIC_CARD_ONLY", data["verdict"])
    check("gate1_open", data["gate1"]["status"] == "OPEN_NO_SOLUTIONS")
    g1_hits = sum(
        len(v["live_targets_dirs_hits"]) + v["solved_catalogue_hits"]
        for v in data["gate1"]["checked_patterns"].values()
    )
    check("gate1_zero_target_hits", g1_hits == 0, f"hits={g1_hits}")

    # 2. Recompute counts & transcription invariants
    g3149 = data["targets"]["3149"]["active_groups"]
    g3152 = data["targets"]["3152"]["active_groups"]
    g3153 = data["targets"]["3153"]["active_groups"]

    check("c3149_active_count", len(g3149) == 27, f"len={len(g3149)}")
    check("c3149_unique_count", len(set(g3149)) == 25, f"uniq={len(set(g3149))}")
    check("c3149_struck_09541", data["targets"]["3149"]["struck_groups"] == ["09541"])
    check("c3149_01332_01336_flat3", "01332" in g3149 and "01336" in g3149 and "01552" not in g3149 and "01556" not in g3149)
    check("c3149_all_5digit", all(len(g) == 5 and g.isdigit() for g in g3149))

    check("c3152_active_count", len(g3152) == 6 and len(set(g3152)) == 4, f"len={len(g3152)}, uniq={len(set(g3152))}")
    check("c3152_wex_noted", "Wex" in data["targets"]["3152"]["indicator"])

    check("c3153_active_count", len(g3153) == 32 and len(set(g3153)) == 32, f"len={len(g3153)}")
    check("c3153_all_5digit", all(len(g) == 5 and g.isdigit() for g in g3153))

    # 3. Recompute #3149 proximity & out-of-range metrics directly
    uniq3149 = sorted(int(g) for g in set(g3149))
    g10 = sum(1 for a, b in zip(uniq3149, uniq3149[1:]) if b - a <= 10)
    g100 = sum(1 for a, b in zip(uniq3149, uniq3149[1:]) if b - a <= 100)
    g1000 = sum(1 for a, b in zip(uniq3149, uniq3149[1:]) if b - a <= 1000)
    p2_col = sum(v - 1 for v in Counter(x // 1000 for x in uniq3149).values() if v > 1)
    p4_col = sum(v - 1 for v in Counter(x // 10 for x in uniq3149).values() if v > 1)
    below10k = sum(1 for g in g3149 if int(g) < 10000)
    above72k = sum(1 for g in g3149 if int(g) > 72000)

    pmc = data["proximity_mc"]["c3149"]
    check("c3149_gap_le_10", g10 == 3 and pmc["gap_le_10"]["obs"] == 3, f"obs={g10}")
    check("c3149_gap_le_100", g100 == 7 and pmc["gap_le_100"]["obs"] == 7, f"obs={g100}")
    check("c3149_gap_le_1000", g1000 == 12 and pmc["gap_le_1000"]["obs"] == 12, f"obs={g1000}")
    check("c3149_p2_col", p2_col == 10 and pmc["p2_col"]["obs"] == 10, f"obs={p2_col}")
    check("c3149_p4_col", p4_col == 3 and pmc["p4_col"]["obs"] == 3, f"obs={p4_col}")
    check("c3149_below_10000", below10k == 13 and data["superencipherment_proof"]["c3149_below_10000_active"] == 13, f"below10k={below10k}")
    check("c3149_above_72000", above72k == 4 and data["superencipherment_proof"]["c3149_above_72000_active"] == 4, f"above72k={above72k}")
    check("c3149_d3_perm_obs4", data["d3_permutation_test_c3149"]["non_same_p4_le_50"]["obs"] == 4 and data["d3_permutation_test_c3149"]["n_mc"] == 100000)

    # 3b. Cross-check report markdown key metrics against JSON
    report_txt = report_path.read_text(encoding="utf-8")
    expected_report_tokens = [
        f"{data['digit_chi2']['c3149_unique']['d0']['chi2_df9']:.2f}",
        f"{data['digit_chi2']['c3149_unique']['d1']['chi2_df9']:.2f}",
        f"{data['digit_chi2']['c3149_unique']['d2']['chi2_df9']:.2f}",
        f"{data['digit_chi2']['c3149_unique']['d3']['chi2_df9']:.2f}",
        f"{data['digit_chi2']['c3149_unique']['d4']['chi2_df9']:.2f}",
        f"{data['digit_chi2']['c3153_unique']['d0']['chi2_df9']:.2f}",
        f"{data['digit_chi2']['c3153_unique']['d1']['chi2_df9']:.2f}",
        f"{data['digit_chi2']['c3153_unique']['d2']['chi2_df9']:.2f}",
        f"{data['digit_chi2']['c3153_unique']['d3']['chi2_df9']:.2f}",
        f"{data['digit_chi2']['c3153_unique']['d4']['chi2_df9']:.2f}",
        f"{data['d3_permutation_test_c3149']['non_same_p4_le_50']['p_mc']:.5f}",
        f"{data['d3_permutation_test_c3149']['non_same_p4_le_100']['p_mc']:.5f}",
    ]
    missing_tokens = [t for t in expected_report_tokens if t not in report_txt]
    check("report_matches_json_chi2_and_perm", len(missing_tokens) == 0, f"missing={missing_tokens}")

    # 4. Adjacent-frame audit & bleed-through guard
    adj = data["adjacent_frame_audit"]
    check("adj_00442_wex", "Wex" in adj["T1022-1109-00442"]["finding"] and "C 3668/15" in adj["T1022-1109-00442"]["ref"])
    check("adj_00443_not_decrypt", "NOT the decrypt" in adj["T1022-1109-00443"]["finding"] and "bleed-through" in adj["T1022-1109-00443"]["finding"])

    # 5. Re-verify SHA-256 of ALL manifest entries on disk
    manifest = data["local_sha256_manifest"]
    check("manifest_count_24", len(manifest) == 24, f"len={len(manifest)}")
    sha_ok = 0
    for entry in manifest:
        base = RECON_IA if entry["local_group"] == "hunt31b_global_recon/_ia" else LOCAL_DIR
        p = base / entry["file"]
        if not p.is_file():
            continue
        h = hashlib.sha256()
        with p.open("rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        if h.hexdigest() == entry["sha256"] and p.stat().st_size == entry["bytes"]:
            sha_ok += 1
    check("manifest_sha256_all_match", sha_ok == len(manifest), f"{sha_ok}/{len(manifest)}")

    # 6. Mirror whitelist contains ZERO binary images/TIFFs/PDFs
    inc = data["mirror_policy"]["include"]
    bad_ext = (".tif", ".tiff", ".png", ".jpg", ".jpeg", ".pdf")
    check("mirror_no_binaries", all(not f.lower().endswith(bad_ext) for f in inc), str(inc))
    check("mirror_files_exist", all((HERE / f).is_file() for f in inc))

    # 7. Hygiene check across all deliverables + self (split forbidden literals!)
    forbidden = [
        "Users" + "\\" + "kabel",
        "Users" + "/" + "kabel",
        "papers" + "_2027",
        "projects" + "\\" + "test",
        "projects" + "/" + "test",
        "file" + "://",
        "desk" + "2-crypt",
        "desk" + "5-redteam",
        "BUREAU" + "-8",
        "Desk" + " 1",
        "Desk" + " 2",
        "Desk" + " 3",
        "Desk" + " 5",
        "Desk" + " 6",
        "desk" + "1-",
        "desk" + "3-",
        "desk" + "6-",
    ]
    hits = []
    for p in [json_path, report_path, analyze_path, build_path, self_path]:
        txt = p.read_text(encoding="utf-8", errors="replace")
        for tok in forbidden:
            if tok in txt:
                hits.append(f"{p.name}:{tok}")
    check("hygiene_zero_forbidden_tokens", len(hits) == 0, f"hits={hits}")

    print(f"\nSUMMARY: {PASS} PASS, {FAIL} FAIL")
    if FAIL:
        sys.exit(1)
    print("VERIFY_HUNT31B: EXIT 0")


if __name__ == "__main__":
    main()
