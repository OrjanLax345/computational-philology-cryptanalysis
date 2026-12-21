import os, re, json, math, hashlib
from collections import Counter

OUT = os.path.dirname(os.path.abspath(__file__))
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

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(65536), b""):
            h.update(ch)
    return h.hexdigest()

def calc_ic(toks):
    n = len(toks); c = Counter(toks)
    return sum(v*(v-1) for v in c.values()) / (n*(n-1)) if n > 1 else 0.0

print("=== VERIFY SORTIE 24 / HUNT 24B (TARGET PACK) ===")

pack = json.load(open(os.path.join(OUT, "hunt24b_targets.json"), encoding="utf-8"))
targets = pack["targets"]
check("primary_target_count_6", len(targets) == 6, f"{len(targets)}")

expected_raw = {
    "mercoeur_1586": "raw_mercoeur1586_cipher.txt",
    "palm_1727": "raw_palm1727_groups.txt",
    "joyeuse_1594": "raw_joyeuse_ct_f539.txt",
    "birago_1571": "raw_birago_ct2.txt",
    "mellon29_1525": "raw_mellon29_ciphertext.txt",
    "r7707_1728": "raw_r7707_ct.txt",
}

seen_ids = set()
for t in targets:
    tid = t["id"]
    seen_ids.add(tid)
    toks = t["tokens"]
    n, s = len(toks), len(set(toks))
    ic_val = calc_ic(toks)
    check(f"{tid}_stats", n == t["N"] and s == t["S"] and abs(ic_val - t["IC"]) < 1e-5, f"N={n}, S={s}, IC={ic_val:.5f}")
    check(f"{tid}_gate1_clean", t["gate1_gh_exact_hits"] == 0 and t["gate1_status"].startswith("CLEAN_UNSOLVED"))
    rf = os.path.join(OUT, expected_raw[tid])
    check(f"{tid}_raw_sha256", os.path.exists(rf) and sha256_file(rf) == t["source_sha256"], t["source_sha256"][:12])
    c = Counter(toks)
    ge3_t = sum(1 for v in c.values() if v >= 3)
    ge3_o = sum(v for v in c.values() if v >= 3)
    le2_t = sum(1 for v in c.values() if v <= 2)
    le2_o = sum(v for v in c.values() if v <= 2)
    check(f"{tid}_freq_split", ge3_t == t["alphabet_tokens_ge3"]["types"] and ge3_o == t["alphabet_tokens_ge3"]["occurrences"] and le2_t == t["rare_tokens_le2"]["types"] and le2_o == t["rare_tokens_le2"]["occurrences"], f"ge3={ge3_t}/{ge3_o}, le2={le2_t}/{le2_o}")

# Bucket diversity check
b1 = sum(1 for t in targets if t["bucket"].startswith("1_"))
b2 = sum(1 for t in targets if t["bucket"].startswith("2_"))
b3 = sum(1 for t in targets if t["bucket"].startswith("3_"))
check("bucket_coverage", b1 >= 2 and b2 >= 1 and b3 >= 1, f"B1={b1}, B2={b2}, B3={b3}")

# Calibration control check (Davison 1584 exact N=370, S=29)
cal = pack["calibration_control"]
check("davison_calib_370_29", cal["id"] == "davison_1584" and len(cal["tokens"]) == 370 and cal["N"] == 370 and cal["S"] == 29 and len(cal["lines"]) == 19, f"N={cal['N']}, S={cal['S']}, lines={len(cal['lines'])}")

# Hygiene scan (split literals, zero self-exemption!)
FORBIDDEN_PATTERNS = [
    "projects" + r"\\" + "test",
    "projects" + "/" + "test",
    "papers_" + "2027",
    "C:" + r"\\" + "Users" + r"\\",
    "C:" + "/" + "Users" + "/",
    "Users" + r"\\" + "kabel",
    "Users" + "/" + "kabel",
    "@" + "dbourdeau",
    "@" + "mmcbratney",
    "github" + r"\." + "com" + "/" + "dbourdeau",
]
hits = []
for fn in ["HUNT24B_REPORT.md", "hunt24b_targets.json", "verify_hunt24b.py"]:
    txt = open(os.path.join(OUT, fn), encoding="utf-8", errors="ignore").read()
    for pat in FORBIDDEN_PATTERNS:
        if re.search(pat, txt, re.I):
            hits.append(f"{fn}:{pat}")
check("hygiene_zero_forbidden_hits", len(hits) == 0, f"hits={hits}")

print(f"\nSUMMARY: {PASS} PASS, {FAIL} FAIL, EXIT {0 if FAIL == 0 else 1}")
raise SystemExit(0 if FAIL == 0 else 1)
