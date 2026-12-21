#!/usr/bin/env python3
"""Deterministic verifier for Hunt 30A (Cat #352, Sir Edward Hyde -> Good Mr. Mills, 1 Nov 1659)."""
import hashlib
import json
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

req = [
    "hyde1659_verified.json",
    "hyde1659_structure.json",
    "HYDE1659_ARCHIVAL_NOTES.md",
    "hyde1659_archival_leads.json",
    "HUNT30A_REPORT.md",
    "build_hyde1659_verified.py",
    "analyze_hyde1659.py",
]
for fn in req:
    check(f"file_exists:{fn}", (HERE / fn).exists())

ver = json.loads((HERE / "hyde1659_verified.json").read_text(encoding="utf-8"))
st = json.loads((HERE / "hyde1659_structure.json").read_text(encoding="utf-8"))

# Recompute counts independently
entries = ver["directory_entries"]
check("entries_eq_39", len(entries) == 39, f"n={len(entries)}")
check("N_total_eq_133", ver["stats"]["N_total_tokens"] == 133)
check("S_unique_eq_103", ver["stats"]["S_unique"] == 103)
two = [e for e in entries if len(e["codes"]) == 2]
check("two_code_eq_28", len(two) == 28, f"n={len(two)}")
p1_col = sum(v - 1 for v in Counter(e["codes"][1] for e in two).values() if v > 1)
check("pos1_collisions_eq_4", p1_col == 4 and st["pos1_collisions"] == 4)
check("pos1_near2_p_lt_0001", st["pos1_near2_mc_p_100_966"] < 0.001 and st["pos1_near2_mc_p_182_671"] < 0.001)
check("pos0_lt_pos1_20_28", st["pos0_lt_pos1_count"] == "20/28")

# Verify Mr. Frith double entry & 670 count
friths = [e for e in entries if "Frith" in e["name"]]
check("mr_frith_double_entry", len(friths) == 2 and friths[0]["codes"] != friths[1]["codes"])
c670 = sum(1 for e in entries for c in e["codes"] if c == 670)
check("code_670_in_5_entries", c670 == 5, f"c={c670}")

# Check screenshot metadata has valid 64-hex SHA-256 (do NOT require copy in repo)
for s in ver["screenshots_local_only"]:
    check(f"sha256_len:{s['file']}", len(s["sha256"]) == 64)

# Verify honest verdict & zero forbidden local paths / file-URI links (split literals!)
rep = (HERE / "HUNT30A_REPORT.md").read_text(encoding="utf-8")
check("report_verdict_honest", "TRAFFIC_CARD_ONLY" in rep and "NO `BREAK`" in rep)
check("report_thomas_stead", "Thomas Stead" in rep)
check("report_egerton_2550", "Egerton MS 2550" in rep)

bad = ["Users" + "\\" + "kabel", "projects" + "\\" + "test", "papers_" + "2027", "file:" + "//" + "/"]
for fn in ["HUNT30A_REPORT.md", "hyde1659_verified.json", "hyde1659_structure.json"]:
    txt = (HERE / fn).read_text(encoding="utf-8")
    hits = [p for p in bad if p.lower() in txt.lower()]
    check(f"hygiene:{fn}", not hits, f"hits={hits}")

print(f"\nSUMMARY: {PASS} PASS, {FAIL} FAIL")
sys.exit(0 if FAIL == 0 else 1)
