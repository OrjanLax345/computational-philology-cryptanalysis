import json, math, os, re
from collections import Counter, defaultdict

WORK = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\lingua_ignota_work"
entries = json.load(open(os.path.join(WORK, "lingua_ignota_1011.json"), encoding="utf8"))

# 1. Inspect the exact thematic hierarchy (Scala Naturae) by sampling every ~25 entries
print("=== SCALA NATURAE MAP (EVERY 20TH ENTRY #0001..#1011) ===")
for i in range(0, len(entries), 20):
    e = entries[i]
    print(f"  #{e['num']:04d}: {e['li']:18s} = {e['eng'][:38]:38s} | lat={e['lat'][:20]} | ger={e['ger'][:20]}")

# 2. Extract SPECIAL HIGH-SIGNAL SUBSETS: Days of Week, Months, Kinship, Trees vs Fruits, Books, Crafts!
print("\n=== SPECIAL SEMANTIC SETS ===")
# Days & Months (usually around #440-#500)
print("\n--- TIME / DAYS / MONTHS ---")
for e in entries:
    low = (e["eng"] + " " + e["lat"] + " " + e["ger"]).lower()
    if any(k in low for k in ["monday","tuesday","wednesday","thursday","friday","saturday","sunday",
                               "january","february","march","april","may","june","july","august","september","october","november","december",
                               "feria","mensis","dies","annus","septimana","hora"]):
        if e["num"] < 650:
            print(f"  #{e['num']:04d}: {e['li']:18s} = {e['eng']:28s} | lat={e['lat']} | ger={e['ger']}")

# 3. AUTOMATIC COMPOUND / SHARED-STEM FAMILY FINDER
# Find shared prefixes (len >= 4) and shared suffixes (len >= 4) across ALL entries!
print("\n=== TOP PRODUCTIVE PREFIXES (len >= 4, count >= 4) ===")
pref = defaultdict(list)
suff = defaultdict(list)
for e in entries:
    w = e["li_clean"]
    for L in (4, 5):
        if len(w) >= L + 2:
            pref[w[:L]].append(e)
            suff[w[-L:]].append(e)

for p, es in sorted(pref.items(), key=lambda x: (-len(x[1]), x[0]))[:25]:
    if len(es) < 4: break
    samp = ", ".join(f"{e['li']}({e['eng'][:16]})" for e in es[:6])
    print(f"  {p:6s}- [{len(es):2d}x]: {samp}")

print("\n=== TOP PRODUCTIVE SUFFIXES (len >= 4, count >= 4) ===")
for s, es in sorted(suff.items(), key=lambda x: (-len(x[1]), x[0]))[:30]:
    if len(es) < 4: break
    samp = ", ".join(f"{e['li']}({e['eng'][:16]})" for e in es[:6])
    print(f"  -{s:6s} [{len(es):2d}x]: {samp}")

# 4. SEMANTIC DOMAIN ENRICHMENT ACROSS THE 10 MANUSCRIPT BANDS (#1-#1011)
# Check exact boundaries of major blocks (God/Kinship, Anatomy, Church, Crafts/Time, Household, Trees, Herbs, Birds/Insects)
print("\n=== SUFFIX & PHONOLOGY SHIFTS ACROSS THE 10 BANDS OF THE GLOSSARY ===")
for start in range(1, 1001, 100):
    band = [e for e in entries if start <= e["num"] < start + 100]
    if not band: continue
    ws = [e["li_clean"] for e in band]
    z_end = sum(1 for w in ws if w.endswith("z")) / len(ws)
    ia_end = sum(1 for w in ws if w.endswith("ia")) / len(ws)
    iz_end = sum(1 for w in ws if w.endswith("iz")) / len(ws)
    ol_end = sum(1 for w in ws if w.endswith("ol")) / len(ws)
    in_end = sum(1 for w in ws if w.endswith("in")) / len(ws)
    er_end = sum(1 for w in ws if w.endswith(("er","ur","or"))) / len(ws)
    bus_end = sum(1 for w in ws if w.endswith(("buz","bus","bua","bu","boz","bol"))) / len(ws)
    mean_len = sum(len(w) for w in ws) / len(ws)
    top3 = Counter(w[-2:] for w in ws if len(w)>=2).most_common(4)
    sample_eng = f"{band[0]['eng'][:15]} .. {band[-1]['eng'][:15]}"
    print(f"  #{start:04d}-{start+99:04d} (n={len(band):2d}, len={mean_len:.1f}) | -z:{100*z_end:4.1f}% -iz:{100*iz_end:4.1f}% -ia:{100*ia_end:4.1f}% -ol:{100*ol_end:4.1f}% -in:{100*in_end:4.1f}% -V r:{100*er_end:4.1f}% | top2={top3} | {sample_eng}")

# 5. FIND EXACT SUBSTRING CONTAINMENT COMPOUNDS (Word A fully contained inside Word B, len(A) >= 4!)
print("\n=== EXACT WORD-INSIDE-WORD COMPOUNDS (A contained in B, len(A)>=4) ===")
by_len = sorted(entries, key=lambda e: len(e["li_clean"]))
comps = []
for a in by_len:
    wa = a["li_clean"]
    if len(wa) < 4: continue
    for b in entries:
        if a["num"] == b["num"]: continue
        wb = b["li_clean"]
        if len(wb) > len(wa) and wa in wb:
            dist = abs(a["num"] - b["num"])
            comps.append((dist, a["num"], a["li"], a["eng"], b["num"], b["li"], b["eng"]))
comps.sort()
print(f"Found {len(comps)} exact word-in-word compounds (showing closest 45 by manuscript proximity):")
for dist, n1, l1, e1, n2, l2, e2 in comps[:45]:
    print(f"  d={dist:3d} | #{n1:04d} {l1:14s} ({e1[:22]:22s})  ==>  #{n2:04d} {l2:18s} ({e2[:28]})")

# 6. CHECK THE 5 MYSTERY WORDS FROM 'O ORZCHIS ECCLESIA' ANTIPHON!
print("\n=== MATCHING THE 5 ANTIPHON WORDS ('orzchis', 'caldemia', 'loifolum', 'crizanta', 'chorzta') ===")
def lev(a, b):
    if len(a) < len(b): a, b = b, a
    prev = list(range(len(b)+1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j]+1, cur[j-1]+1, prev[j-1]+(0 if ca==cb else 1)))
        prev = cur
    return prev[-1]

for ant in ["orzchis", "caldemia", "loifol", "crizanta", "chorzta"]:
    scored = sorted([(1 - lev(ant, e["li_clean"])/max(len(ant), len(e["li_clean"])), e) for e in entries], key=lambda x: -x[0])
    print(f"  '{ant}': " + " | ".join(f"#{e['num']:04d} {e['li']} ({e['eng'][:22]}, {sc:.2f})" for sc, e in scored[:5]))
