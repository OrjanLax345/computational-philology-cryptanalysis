import json, math, os, random, re
from collections import Counter

WORK = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\lingua_ignota_work"
entries = json.load(open(os.path.join(WORK, "lingua_ignota_1011.json"), encoding="utf8"))

# 1. Inspect ALL Trees (#740-#800) and check -buz / -biz / -boz rate vs rest of glossary!
trees = [e for e in entries if 740 <= e["num"] <= 800]
non_trees = [e for e in entries if not (740 <= e["num"] <= 800)]
tree_buz = [e for e in trees if re.search(r"b[ui]z$", e["li_clean"])]
nontree_buz = [e for e in non_trees if re.search(r"b[ui]z$", e["li_clean"])]
print(f"=== TREE SUFFIX '-buz / -biz' ENRICHMENT (#740-#800) ===")
print(f"  In Trees (#740-#800)    : {len(tree_buz)}/{len(trees)} ({100*len(tree_buz)/len(trees):.1f}%)")
print(f"  Outside Trees (all else): {len(nontree_buz)}/{len(non_trees)} ({100*len(nontree_buz)/len(non_trees):.2f}%)")
print("  Tree '-buz/-biz' examples:")
for e in tree_buz[:25]:
    print(f"    #{e['num']:04d} {e['li']:18s} = {e['eng']} | lat={e['lat']} | ger={e['ger']}")
print("  Non-tree '-buz/-biz' (if any):")
for e in nontree_buz:
    print(f"    #{e['num']:04d} {e['li']:18s} = {e['eng']} | lat={e['lat']}")

# 2. Check ALL Herbs (#801-#930) & Birds/Insects (#931-#1005) for '-ia' enrichment!
herbs = [e for e in entries if 801 <= e["num"] <= 925]
birds = [e for e in entries if 926 <= e["num"] <= 1005]
rest_hb = [e for e in entries if e["num"] <= 800]
print(f"\n=== HERB & BIRD SUFFIX '-ia' ENRICHMENT ===")
print(f"  Herbs (#801-#925) : {sum(1 for e in herbs if e['li_clean'].endswith('ia'))}/{len(herbs)} ({100*sum(1 for e in herbs if e['li_clean'].endswith('ia'))/len(herbs):.1f}%)")
print(f"  Birds (#926-#1005): {sum(1 for e in birds if e['li_clean'].endswith('ia'))}/{len(birds)} ({100*sum(1 for e in birds if e['li_clean'].endswith('ia'))/len(birds):.1f}%)")
print(f"  Rest  (#001-#800) : {sum(1 for e in rest_hb if e['li_clean'].endswith('ia'))}/{len(rest_hb)} ({100*sum(1 for e in rest_hb if e['li_clean'].endswith('ia'))/len(rest_hb):.1f}%)")

# 3. Check ALL Church/Book/Liturgical words (#295-#330) for '-libiz' or other stems!
print("\n=== BOOKS & LITURGICAL OBJECTS (#295-#330) ===")
for e in entries:
    if 295 <= e["num"] <= 330:
        print(f"  #{e['num']:04d} {e['li']:18s} = {e['eng']:28s} | lat={e['lat']}")

# 4. Check ALL Tree-vs-Fruit or Plant-vs-Part pairs (e.g., searching #680-#800 for matching roots!)
print("\n=== FRUITS & CROPS (#680-#745) vs TREES (#740-#800) ===")
fruits = [e for e in entries if 680 <= e["num"] <= 745]
for f in fruits:
    print(f"  #{f['num']:04d} {f['li']:18s} = {f['eng']:32s} | lat={f['lat']} | ger={f['ger']}")

# 5. PURE NON-COMPOUND SEQUENTIAL PRIMING TEST!
# Keep ONLY consecutive manuscript pairs (num[i+1] == num[i] + 1) that do NOT share any 4-char substring (i.e. NOT deliberate compounds!)
def lev(a, b):
    if len(a) < len(b): a, b = b, a
    prev = list(range(len(b)+1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j]+1, cur[j-1]+1, prev[j-1]+(0 if ca==cb else 1)))
        prev = cur
    return prev[-1]

def sim(a, b): return 1.0 - lev(a, b)/max(len(a), len(b))
def share4(a, b):
    return any(a[i:i+4] in b for i in range(len(a)-3))

adj_all = [(entries[i], entries[i+1]) for i in range(len(entries)-1) if entries[i+1]["num"] == entries[i]["num"] + 1]
adj_noncomp = [(a, b) for a, b in adj_all if not share4(a["li_clean"], b["li_clean"])]
print(f"\n=== TRUE ADJACENT (#k, #k+1) PRIMING: ALL ({len(adj_all)}) vs NON-COMPOUNDS ({len(adj_noncomp)}) ===")
rng = random.Random(77)
words = [e["li_clean"] for e in entries]

for label, pairs in [("ALL adjacent (#k,#k+1)", adj_all), ("NON-COMPOUND adjacent (no shared 4-gram!)", adj_noncomp)]:
    r_init = sum(1 for a, b in pairs if a["li_clean"][0] == b["li_clean"][0]) / len(pairs)
    r_end2 = sum(1 for a, b in pairs if a["li_clean"][-2:] == b["li_clean"][-2:]) / len(pairs)
    r_sim  = sum(sim(a["li_clean"], b["li_clean"]) for a, b in pairs) / len(pairs)
    # Control: sample same number of non-compound random pairs from same entries
    ci = []; ce = []; cs = []
    for _ in range(300):
        sh = words[:]; rng.shuffle(sh)
        rp = [(sh[i], sh[i+1]) for i in range(len(sh)-1)]
        if "NON-COMPOUND" in label:
            rp = [(x, y) for x, y in rp if not share4(x, y)]
        rp = rp[:len(pairs)]
        ci.append(sum(1 for x, y in rp if x[0] == y[0]) / len(rp))
        ce.append(sum(1 for x, y in rp if x[-2:] == y[-2:]) / len(rp))
        cs.append(sum(sim(x, y) for x, y in rp) / len(rp))
    def z(v, arr):
        mu = sum(arr)/len(arr); sd = (sum((x-mu)**2 for x in arr)/len(arr))**0.5 or 1e-9
        return mu, (v-mu)/sd
    mi, zi = z(r_init, ci); me, ze = z(r_end2, ce); ms, zs = z(r_sim, cs)
    print(f"  {label}:")
    print(f"    InitMatch = {100*r_init:5.2f}% (ctrl {100*mi:4.2f}%, z={zi:+6.2f}s)")
    print(f"    End2Match = {100*r_end2:5.2f}% (ctrl {100*me:4.2f}%, z={ze:+6.2f}s)")
    print(f"    EditSim   = {r_sim:.4f} (ctrl {ms:.4f}, z={zs:+6.2f}s)")

# 6. Check Steinmeyer & Sievers (1895) Vol 3 text around Aigonz to confirm total manuscript entries!
st = open(os.path.join(WORK, "steinmeyer3.txt"), encoding="utf8", errors="ignore").read()
idx = st.find("Aigonz")
print("\n=== STEINMEYER & SIEVERS (1895) VOL 3 VERIFICATION ===")
print("Aigonz found at byte:", idx)
if idx != -1:
    print(st[max(0, idx-200):idx+600])
