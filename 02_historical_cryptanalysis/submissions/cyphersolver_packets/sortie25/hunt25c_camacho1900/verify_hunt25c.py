import os, re, json, math, hashlib, subprocess, sys
from PIL import Image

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

print("=== VERIFY SORTIE 25 / HUNT 25C (CAMACHO 1900 FULL 5/5 BREAK) ===")

res = json.load(open(os.path.join(OUT, "hunt25c_results.json"), encoding="utf-8"))
tr = json.load(open(os.path.join(OUT, "camacho1900_verified_transcriptions.json"), encoding="utf-8"))

# 1. Core counts & verdict
check("verdict_full_break", res["verdict"] == "FULL_BREAK")
check("cat_ids_5", res["catalogue_ids"] == [10759, 10760, 10761, 10762, 10763])
check("telegrams_5", len(tr["telegrams"]) == 5)
check("gate1_19_0_exact", res["gate1_novelty"]["gh_queries_checked"] == 19 and res["gate1_novelty"]["gh_exact_hits"] == 0 and res["gate1_novelty"]["gh_raw_unrelated_hits"] == 1)

# 2. nunez1899 held-out validation checks
nv = res["nunez1899_heldout_validation"]
check("nunez_exact_9_15", nv["exact_types"] == 9 and nv["exact_occurrences"] == 15, f"{nv['exact_types']}/{nv['exact_occurrences']}")
check("nunez_total_20_26", nv["total_matched_types"] == 20 and nv["total_matched_occurrences"] == 26 and nv["contradictions"] == 0)

def binom_tail(k, n, p):
    return sum(math.comb(n, i)*(p**i)*((1-p)**(n-i)) for i in range(k, min(n, 40)+1))

p10k = binom_tail(9, nv["unique_1900_coded_units"], 130/10000.0)
p50k = binom_tail(9, nv["unique_1900_coded_units"], 130/50000.0)
check("p_10k_exact", abs(p10k - nv["conservative_p_binom_10k_vocab"]) < 1e-7, f"{p10k:.3e}")
check("p_50k_exact", abs(p50k - nv["p_binom_50k_vocab"]) < 1e-12, f"{p50k:.3e}")

# 3. Codebook count check
tsv_rows = [ln for ln in open(os.path.join(OUT, "clave_hacienda_1899_1900.tsv"), encoding="utf-8") if ln.strip() and not ln.startswith("#") and not ln.startswith("code\t")]
check("codebook_entries_match", len(tsv_rows) == res["expanded_codebook"]["total_entries"] and len(tsv_rows) == 185, f"{len(tsv_rows)}")

# 4. Run standalone replay_camacho1900.py
rp = subprocess.run([sys.executable, os.path.join(OUT, "replay_camacho1900.py")], capture_output=True, text=True)
check("replay_exit_0", rp.returncode == 0 and "26/26 occurrences exact" in rp.stdout, f"rc={rp.returncode}")

# 5. Proof plate PNG check
pp = os.path.join(OUT, "renders", "camacho1900_verification_plate.png")
im = Image.open(pp)
check("plate_png_ok", im.size == (1960, 1420) and os.path.getsize(pp) > 500000, f"{im.size}, {os.path.getsize(pp):,} B")

# 6. SHA-256 manifest parity
for rel, exp in res["sha256_manifest"].items():
    fp = os.path.join(OUT, rel.replace("/", os.sep))
    got = sha256_file(fp) if os.path.exists(fp) else "MISSING"
    check(f"sha256_{os.path.basename(rel)}", got == exp, got[:12])

# 7. Deliverable hygiene scan (split literals, zero self-exemption!)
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
for fn in ["HUNT25C_REPORT.md", "DRAFT_ISSUE_CAMACHO1900.md", "hunt25c_results.json", "camacho1900_verified_transcriptions.json", "clave_hacienda_1899_1900.tsv", "replay_camacho1900.py", "verify_hunt25c.py"]:
    txt = open(os.path.join(OUT, fn), encoding="utf-8", errors="ignore").read()
    for pat in FORBIDDEN_PATTERNS:
        if re.search(pat, txt, re.I):
            hits.append(f"{fn}:{pat}")
check("hygiene_zero_forbidden_hits", len(hits) == 0, f"hits={hits}")

print(f"\nSUMMARY: {PASS} PASS, {FAIL} FAIL, EXIT {0 if FAIL == 0 else 1}")
raise SystemExit(0 if FAIL == 0 else 1)
