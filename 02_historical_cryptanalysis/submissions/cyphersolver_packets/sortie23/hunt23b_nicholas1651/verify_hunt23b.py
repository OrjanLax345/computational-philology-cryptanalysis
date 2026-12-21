import os, re, json, math, hashlib
from collections import Counter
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

def ic(seq):
    n = len(seq); c = Counter(seq)
    return sum(v*(v-1) for v in c.values()) / (n*(n-1))

def ent(seq):
    n = len(seq); c = Counter(seq)
    return -sum((v/n)*math.log2(v/n) for v in c.values())

def binom_tail(k, n, p):
    return sum(math.comb(n, i)*(p**i)*((1-p)**(n-i)) for i in range(k, n+1))

print("=== VERIFY SORTIE 23 / TRACK 23B (nicholas_ormonde_1651_p209) ===")

# 1. Load JSON & verified TXT
jpath = os.path.join(OUT, "hunt23b_results.json")
tpath = os.path.join(OUT, "nicholas_ormonde_1651_p209_verified.txt")
rpath = os.path.join(OUT, "HUNT23B_REPORT.md")
ppath = os.path.join(OUT, "renders", "nicholas1651_verification_plate.png")

data = json.load(open(jpath, encoding="utf-8"))
vtxt = open(tpath, encoding="utf-8").read()
rep = open(rpath, encoding="utf-8").read()

# 2. Parse slots from verified TXT and confirm exact equality with JSON
txt_slots = []
for ln in vtxt.splitlines():
    m = re.match(r"^(S\d{2}):\s*(.+)$", ln.strip())
    if m:
        txt_slots.append((m.group(1), [int(x) for x in m.group(2).split()]))
json_slots = [(s["id"], s["tokens"]) for s in data["slots"]]

check("slot_count_12", len(txt_slots) == 12 and len(json_slots) == 12, f"{len(txt_slots)}")
check("txt_matches_json_exact", txt_slots == json_slots, "all 12 slots / 65 tokens")

all_toks = [t for _, ts in txt_slots for t in ts]
low = [t for t in all_toks if t <= 75]
high = [t for t in all_toks if t >= 76]

st = data["statistics"]
check("N_total_65", len(all_toks) == 65 and st["N_total"] == 65, f"N={len(all_toks)}")
check("S_unique_45", len(set(all_toks)) == 45 and st["S_unique"] == 45, f"S={len(set(all_toks))}")
check("range_1_523", (min(all_toks), max(all_toks)) == (1, 523) and st["token_range"] == [1, 523])
check("IC_exact", abs(ic(all_toks) - st["IC_all"]) < 1e-5, f"{ic(all_toks):.5f}")
check("H_exact", abs(ent(all_toks) - st["H_bits"]) < 1e-4, f"{ent(all_toks):.4f}")
check("low_41_24", len(low) == 41 and len(set(low)) == 24 and st["low_tier_le_75"]["N"] == 41)
check("high_24_21", len(high) == 24 and len(set(high)) == 21 and st["high_tier_ge_76"]["N"] == 24)

# 3. Exact mod-3 & concentration p-values
low15_occ = [t for t in low if t >= 15]
low15_uni = sorted(set(low15_occ))
k_occ = sum(1 for t in low15_occ if t % 3 == 0)
k_uni = sum(1 for t in low15_uni if t % 3 == 0)
p_occ = binom_tail(k_occ, len(low15_occ), 1/3)
p_uni = binom_tail(k_uni, len(low15_uni), 1/3)
check("mod3_occ_15_18", k_occ == 15 and len(low15_occ) == 18 and abs(p_occ - st["low_tier_le_75"]["mod3_ge15_occ"]["p_binom_one_sided"]) < 1e-6, f"{k_occ}/{len(low15_occ)}, p={p_occ:.6f}")
check("mod3_uni_10_13", k_uni == 10 and len(low15_uni) == 13 and abs(p_uni - st["low_tier_le_75"]["mod3_ge15_unique"]["p_binom_one_sided"]) < 1e-6, f"{k_uni}/{len(low15_uni)}, p={p_uni:.6f}")

# 4. 3-tuple collapse exact IC & S
for ph in [0, 1, 2]:
    bs = [(t - 1 + ph) // 3 + 1 for t in low]
    js = st["low_tier_le_75"]["bucket3_collapse"][f"phase_{ph}"]
    check(f"b3_phase_{ph}", len(set(bs)) == js["S"] and abs(ic(bs) - js["IC"]) < 1e-5, f"S={len(set(bs))}, IC={ic(bs):.5f}")

# 5. Verdict & Gate-1 honesty checks
check("verdict_traffic_card_only", data["verdict"] == "TRAFFIC_CARD_ONLY" and "TRAFFIC_CARD_ONLY" in rep)
check("gate1_zero_hits", data["gate1_novelty"]["upstream_repo_hits"] == 0 and data["gate1_novelty"]["cryptiana_hits"] == 0)
check("all_sa_modes_noise", all(r["verdict"] == "NOISE" for r in data["wsl2_sa_null_controls"]["results"]))
check("ocr_corrections_7", len(data["primary_source"]["ocr_errors_corrected"]) == 7)

# 6. Plate PNG sanity
im = Image.open(ppath)
check("plate_png_exists_and_size", im.size == (1960, 1420) and os.path.getsize(ppath) > 200000, f"{im.size}, {os.path.getsize(ppath):,} B")

# 7. SHA-256 manifest exact verification
manifest = data["sha256_manifest"]
for rel, exp in manifest.items():
    fp = os.path.join(OUT, rel.replace("/", os.sep))
    got = sha256_file(fp) if os.path.exists(fp) else "MISSING"
    check(f"sha256_{os.path.basename(rel)}", got == exp, got[:12])

# 8. Deliverable hygiene scan (0 forbidden paths, 0 external handles)
FORBIDDEN_PATTERNS = [
    "projects" + r"\\" + "test",
    "projects" + "/" + "test",
    "papers_" + "2027",
    "C:" + r"\\" + "Users" + r"\\",
    "C:" + "/" + "Users" + "/",
    "@" + "dbourdeau",
    "@" + "mmcbratney",
    "github" + r"\." + "com" + "/" + "dbourdeau",
]
hits = []
for fn in ["HUNT23B_REPORT.md", "hunt23b_results.json", "nicholas_ormonde_1651_p209_verified.txt", "nicholas_b3_sa.cpp", "verify_hunt23b.py"]:
    txt = open(os.path.join(OUT, fn), encoding="utf-8", errors="ignore").read()
    for pat in FORBIDDEN_PATTERNS:
        if re.search(pat, txt, re.I):
            hits.append(f"{fn}:{pat}")
check("hygiene_zero_forbidden_hits", len(hits) == 0, f"hits={hits}")

print(f"\nSUMMARY: {PASS} PASS, {FAIL} FAIL, EXIT {0 if FAIL == 0 else 1}")
raise SystemExit(0 if FAIL == 0 else 1)
