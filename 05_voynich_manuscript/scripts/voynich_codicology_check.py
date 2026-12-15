import json, math, os, re
from collections import Counter, defaultdict
import numpy as np

VDIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
v = json.load(open(os.path.join(VDIR, "voynich_parsed.json"), encoding="utf-8"))
toks = v["tokens"]

f_wc = defaultdict(Counter)
f_meta = {}
for t in toks:
    f = t["folio"]
    f_wc[f][t["w"]] += 1
    if f not in f_meta:
        f_meta[f] = {k: t[k] for k in ("section", "scribe", "lang", "quire", "bifolium")}

out = {"stratum_quire_tests": {}, "scribe3_breakdown": {}, "section_quire_map": {}}

for sec in sorted(set(m["section"] for m in f_meta.values())):
    qs = sorted(set(m["quire"] for m in f_meta.values() if m["section"] == sec))
    out["section_quire_map"][sec] = qs

for label, sec, scr in [("Herbal_Scribe1", "H", "1"), ("Herbal_Scribe2", "H", "2"), ("Pharma_Scribe1", "P", "1")]:
    fs = [f for f in sorted(f_wc) if f_meta[f]["section"] == sec and f_meta[f]["scribe"] == scr and sum(f_wc[f].values()) >= 30]
    df = Counter(w for f in fs for w in f_wc[f])
    idf = {w: math.log((len(fs) + 1) / (c + 1)) + 1.0 for w, c in df.items()}
    vecs = {f: {w: c * idf[w] for w, c in f_wc[f].items()} for f in fs}
    norms = {f: math.sqrt(sum(x * x for x in vecs[f].values())) for f in fs}

    def cos(a, b):
        return sum(vecs[a][w] * vecs[b][w] for w in vecs[a] if w in vecs[b]) / (norms[a] * norms[b])

    def lnum(f):
        m = re.match(r"f(\d+)", f)
        return int(m.group(1)) if m else -1

    b = defaultdict(list)
    for i in range(len(fs)):
        for j in range(i + 1, len(fs)):
            f1, f2 = fs[i], fs[j]
            m1, m2 = f_meta[f1], f_meta[f2]
            if lnum(f1) == lnum(f2):
                cat = "1_same_leaf"
            elif m1["bifolium"] and m1["bifolium"] == m2["bifolium"]:
                cat = "2_conj_bifolio"
            elif m1["quire"] and m1["quire"] == m2["quire"]:
                cat = "3_same_quire"
            else:
                cat = "4_cross_quire"
            b[cat].append(cos(f1, f2))

    qs = sorted(set(f_meta[f]["quire"] for f in fs))
    print(f"=== {label} (n_folios={len(fs)}, quires={qs}) ===")
    sres = {"n_folios": len(fs), "quires": qs, "cats": {}, "welch_z": {}}
    for k in sorted(b):
        arr = np.array(b[k])
        se = float(arr.std(ddof=1) / math.sqrt(len(arr))) if len(arr) > 1 else 0.0
        sres["cats"][k] = {"n": len(arr), "mean": round(float(arr.mean()), 4), "se": round(se, 4)}
        print(f"  {k:<16}: n={len(arr):>4}, mean={arr.mean():.4f} +/- {se:.4f}")

    def wz(x, y):
        if len(x) < 5 or len(y) < 5:
            return None
        ax, ay = np.array(x), np.array(y)
        se = math.sqrt(ax.var(ddof=1) / len(ax) + ay.var(ddof=1) / len(ay))
        return round(float((ax.mean() - ay.mean()) / se), 2) if se > 0 else 0.0

    for name_z, c1, c2 in [
        ("same_leaf_vs_cross_quire", "1_same_leaf", "4_cross_quire"),
        ("conj_bifolio_vs_same_quire", "2_conj_bifolio", "3_same_quire"),
        ("same_quire_vs_cross_quire", "3_same_quire", "4_cross_quire"),
    ]:
        zv = wz(b[c1], b[c2])
        sres["welch_z"][name_z] = zv
        if zv is not None:
            print(f"  {name_z:<28} Welch z = {zv:+.2f}")
    out["stratum_quire_tests"][label] = sres

# Scribe 3 breakdown
s3 = defaultdict(list)
for f, m in f_meta.items():
    if m["scribe"] == "3":
        s3[f"{m['section']}_{m['lang']}"].append(f)
out["scribe3_breakdown"] = {k: sorted(val) for k, val in sorted(s3.items())}
print("\n=== Scribe 3 breakdown ===")
for k, val in out["scribe3_breakdown"].items():
    print(f"  {k}: {len(val)} folios -> {val[:10]}")

print("\n=== Section -> Quires ===")
for k, val in out["section_quire_map"].items():
    print(f"  {k}: {val}")

json.dump(out, open(os.path.join(VDIR, "voynich_codicology_check.json"), "w", encoding="utf-8"), indent=2)
