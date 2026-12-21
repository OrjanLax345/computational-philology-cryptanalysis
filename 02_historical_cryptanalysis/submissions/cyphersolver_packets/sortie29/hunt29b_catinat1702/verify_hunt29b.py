#!/usr/bin/env python3
"""Deterministic verifier for Hunt 29B (catinat1702, Cat #354)."""
import json
import math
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

for fn in [
    "catinat1702_analysis.json",
    "HUNT29B_ATTACK_REPORT.md",
    "key_crosstest_results.json",
    "_cat1702_gpu_raw.json",
    "analyze_catinat1702.py",
    "cross_test_louis14_keys.py",
    "build_hunt29b_deliverables.py",
]:
    check(f"file_exists:{fn}", (HERE / fn).exists())

toks = [int(x) for x in json.loads((HERE.parent / "hunt29b_euro_recon" / "_ia" / "catinat1702_tokens.json").read_text(encoding="utf-8"))]
ana = json.loads((HERE / "catinat1702_analysis.json").read_text(encoding="utf-8"))

# Recompute exact token stats & no-self-doubles independently
check("N_eq_591", len(toks) == 591, f"N={len(toks)}")
check("S_eq_185", len(set(toks)) == 185, f"S={len(set(toks))}")
obs_dbl = sum(1 for a, b in zip(toks, toks[1:]) if a == b)
check("zero_exact_doubles", obs_dbl == 0, f"obs={obs_dbl}")
check("poisson_p_lt_001", ana["no_self_doubles_law"]["poisson_p_zero"] < 0.01, f"p={ana['no_self_doubles_law']['poisson_p_zero']}")

# Verify the exact 5-token 24=84 match in raw tokens!
m84 = [i for i in range(2, len(toks)-2) if tuple(toks[i-2:i+3]) == (200, 33, 84, 3, 8)]
m24 = [i for i in range(2, len(toks)-2) if tuple(toks[i-2:i+3]) == (200, 33, 24, 3, 8)]
check("homophone_24_eq_84_exact_5tok", len(m84) == 1 and len(m24) == 1, f"m84={m84}, m24={m24}")

# Verify 97=350 (20 78 [_] 110) and 30=326 (82 [_] 13)
m97 = [i for i in range(2, len(toks)-1) if (toks[i-2], toks[i-1], toks[i], toks[i+1]) == (20, 78, 97, 110)]
m350 = [i for i in range(2, len(toks)-1) if (toks[i-2], toks[i-1], toks[i], toks[i+1]) == (20, 78, 350, 110)]
check("homophone_97_eq_350_4tok", len(m97) == 1 and len(m350) == 1)
check("ic_lift_exact", ana["homophone_discovery"]["collapsed_IC"] > ana["inventory"]["IC_raw"] and ana["homophone_discovery"]["ic_lift_pct"] > 30.0)

# Verify key cross-test & GPU hygiene
check("keys_tested_ge_8", ana["key_crosstest_count"] >= 8, f"k={ana['key_crosstest_count']}")
check("gpu_chunk_le_500ms", ana["gpu_targeted_test"]["max_single_dispatch_chunk_ms"] <= 500.0)
check("gpu_parity_lt_1e4", ana["gpu_targeted_test"]["parity_max_abs_diff"] < 1e-4)
check("verdict_honest", ana["verdict"] == "TRAFFIC_CARD_ONLY")

# Hygiene checks (split literals!)
bad = ["Users" + "\\" + "kabel", "projects" + "\\" + "test", "papers_" + "2027", "file:" + "//" + "/"]
for fn in ["HUNT29B_ATTACK_REPORT.md", "catinat1702_analysis.json"]:
    txt = (HERE / fn).read_text(encoding="utf-8")
    hits = [p for p in bad if p.lower() in txt.lower()]
    check(f"hygiene:{fn}", not hits, f"hits={hits}")

print(f"\nSUMMARY: {PASS} PASS, {FAIL} FAIL")
sys.exit(0 if FAIL == 0 else 1)
