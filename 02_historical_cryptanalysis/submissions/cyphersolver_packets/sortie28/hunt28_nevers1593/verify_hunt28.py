#!/usr/bin/env python3
"""Deterministic verifier for Hunt 28A (Cat #3995, BnF fr. 4687, fol. 89r)."""
import hashlib
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PASS = 0
FAIL = 0

def check(name, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"  [PASS] {name}" + (f" ({detail})" if detail else ""))
    else:
        FAIL += 1
        print(f"  [FAIL] {name}" + (f" ({detail})" if detail else ""))

# 1. Required files present
req = [
    "bozio_nevers_1593_f89r_4k_verified.json",
    "nevers1593_4k_analysis.json",
    "HUNT28A_ATTACK_REPORT.md",
    "DRAFT_ISSUE_NEVERS1593_CAT3995.md",
    "build_hunt28a_deliverables.py",
    "deep_structure_4k.py",
    "stage_shootout_4k.py",
    "shootout_4k_raw.json",
    "_null_cal_raw.json",
    "_cp_null_raw.json",
    "_cons10_raw.json",
]
for fn in req:
    check(f"file_exists:{fn}", (HERE / fn).exists())

data = json.loads((HERE / "bozio_nevers_1593_f89r_4k_verified.json").read_text(encoding="utf-8"))
ana = json.loads((HERE / "nevers1593_4k_analysis.json").read_text(encoding="utf-8"))

# 2. Local scan SHA-256 verification
for fn, exp in ana["scan_hashes_local_only"].items():
    p = HERE / "_local_scans" / fn
    got = hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else "MISSING"
    check(f"sha256:{fn}", got == exp, got[:12])

# 3. Recompute transcription counts & Law 2 even-parity law independently
seg = data["segments_4k"]
toks = [t.replace("?", "") for v in seg.values() for t in v.split()]
check("token_count_N", len(toks) == 300, f"N={len(toks)}")
check("uncertain_count", data["stats"]["uncertain_marked_q"] == 2, f"q={data['stats']['uncertain_marked_q']}")

def split_bd(t):
    m = re.match(r"^([A-Za-z0-9▽□≠ξρ]+)(.*)$", t)
    return (m.group(1), m.group(2)) if m else (t, "")

car_ev = car_od = dd_ev = dd_od = 0
for t in toks:
    b, d = split_bd(t)
    if b.isdigit():
        if d == "^":
            if int(b[-1]) % 2 == 0: car_ev += 1
            else: car_od += 1
        if len(b) == 2 and b[0] == b[1]:
            if int(b[-1]) % 2 == 0: dd_ev += 1
            else: dd_od += 1

check("law2_caret_31_0_even", car_ev == 31 and car_od == 0, f"{car_ev}E/{car_od}O")
check("law2_double_digits_11_0_even", dd_ev == 11 and dd_od == 0, f"{dd_ev}E/{dd_od}O")
check("law1_g_stat_gt_80", ana["law1_cap_prefix_register"]["g_stat"] > 80.0 and ana["law1_cap_prefix_register"]["mc_p_5000"] == 0.0, f"G={ana['law1_cap_prefix_register']['g_stat']}")
check("law3_c1_overlap_60_62", ana["law3_single_key_and_motifs"]["c1_overlap_total"] == "60/62")
check("law3_tg_z_gt_5", ana["law3_single_key_and_motifs"]["class_pres_tg_z"] > 5.0, f"z={ana['law3_single_key_and_motifs']['class_pres_tg_z']}")

# 4. GPU integrity checks
gpu = ana["gpu_summary"]
check("gpu_evals_gt_10B", gpu["total_gpu_evals"] > 10_000_000_000, f"{gpu['total_gpu_evals']:,}")
check("gpu_chunk_cap_le_500ms", gpu["max_single_dispatch_chunk_ms"] <= 500.0, f"{gpu['max_single_dispatch_chunk_ms']}ms")
check("gpu_parity_lt_1e4", gpu["max_parity_abs_diff"] < 1e-4, f"{gpu['max_parity_abs_diff']:.2e}")
check("verdict_honest_no_break", ana["verdict"] == "TRAFFIC_CARD_ONLY")
check("class_pres_welch_t_reported", abs(gpu["class_preserving_control"]["welch_t_n11_vs_n5"] - 2.00) < 0.05, f"t={gpu['class_preserving_control']['welch_t_n11_vs_n5']}")

# 5. Forbidden-pattern hygiene (split literals!)
bad_all = [
    "Users" + "\\" + "kabel",
    "projects" + "\\" + "test",
    "papers_" + "2027",
    "C:" + "\\" + "Users",
]
bad_public = bad_all + ["sor" + "tie", "hu" + "nt", "de" + "sk", "bur" + "eau", ".jpg", ".png"]
# Check report & analysis for bad_all
for fn in ["HUNT28A_ATTACK_REPORT.md", "nevers1593_4k_analysis.json"]:
    txt = (HERE / fn).read_text(encoding="utf-8")
    hits = [p for p in bad_all if p.lower() in txt.lower()]
    check(f"hygiene_report:{fn}", not hits, f"hits={hits}")

# Check public draft for bad_public (note: no image embeds or internal labels!)
draft = (HERE / "DRAFT_ISSUE_NEVERS1593_CAT3995.md").read_text(encoding="utf-8")
dhits = [p for p in bad_public if p.lower() in draft.lower()]
check("hygiene_public_draft", not dhits, f"hits={dhits}")
check("draft_has_mit_license", "MIT License" in draft)
check("draft_no_false_solve_claim", "NOT a decipherment claim" in draft)

print(f"\nSUMMARY: {PASS} PASS, {FAIL} FAIL")
sys.exit(0 if FAIL == 0 else 1)
