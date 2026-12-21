#!/usr/bin/env python3
"""Cross-test ALL Louis XIV / War of the Spanish Succession French keys on catinat1702."""
import json
import math
import random
import re
import struct
import subprocess
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "hunt29b_euro_recon" / "_ia" / "catinat1702_tokens.json"
TOKS = [int(x) for x in json.loads(SRC.read_text(encoding="utf-8"))]
S_TOKS = [str(x) for x in TOKS]

# Load Hunt 24A emf_24 quadgram table (24-letter French, 26^4 float32)
LM_DIR = HERE.parents[1] / "sortie24" / "hunt24a_historical_lms"
qg_raw = (LM_DIR / "emf_24_qg_f32.bin").read_bytes()
QG = struct.unpack(f"<{len(qg_raw)//4}f", qg_raw)

def qg_score(text):
    t = text.upper().replace("J", "I").replace("W", "U")
    idx = [ord(c) - 65 for c in t if "A" <= c <= "Z"]
    if len(idx) < 4:
        return -9.0
    s = 0.0
    for i in range(len(idx) - 3):
        s += QG[((idx[i] * 26 + idx[i+1]) * 26 + idx[i+2]) * 26 + idx[i+3]]
    return s / (len(idx) - 3)

def gh_raw(path):
    r = subprocess.run(
        ["gh", "api", f"repos/dbourdeau/cyphersolver/contents/{path}", "-H", "Accept: application/vnd.github.raw"],
        capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    return r.stdout if r.returncode == 0 else None

def gh_ls(path):
    r = subprocess.run(
        ["gh", "api", f"repos/dbourdeau/cyphersolver/contents/{path}", "--jq", ".[].name"],
        capture_output=True, text=True
    )
    return r.stdout.splitlines() if r.returncode == 0 else []

def parse_key_tsv(txt):
    mp = {}
    for line in txt.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = re.split(r"\t+", line)
        if len(parts) < 2:
            continue
        k, v = parts[0].strip(), parts[1].strip()
        # Extract leading integer code
        m = re.match(r"^(\d+)$", k)
        if not m:
            continue
        # Clean value: skip nulls/placeholders
        vl = v.lower()
        if vl in ("null", "nul", "?", "-", "", "val", "value", "meaning", "plain"):
            continue
        # Keep short clean alphabetic strings for QG; keep full string for display
        alpha = re.sub(r"[^a-zA-Z]", "", v.split("/")[0].split("(")[0]).upper()
        if alpha:
            mp[int(m.group(1))] = (alpha, v.split("/")[0].strip())
    return mp

# Discover all key files
key_paths = [
    "targets/luxembourg1710/key.tsv",
    "targets/chateauneuf1691/key.tsv",
    "targets/baluze1709/key.tsv",
    "targets/fossey1710/key.tsv",
    "targets/fossey1710/g9.tsv",
    "targets/guastalla1717/key.tsv",
    "targets/geertruidenberg/key_torcy.tsv",
    "targets/feuquieres/key_petit_chiffre_1690.tsv",
    "targets/feuquieres/grand_chiffre_1691.tsv",
    "targets/feuquieres/herleville_key.txt",
]
# Add anything inside geertruidenberg/keys, villars1710/decode, botti1710/key-and-read, catinat1691
for sub in ["targets/geertruidenberg/keys", "targets/villars1710/decode", "targets/botti1710/key-and-read", "targets/rakoczi"]:
    for nm in gh_ls(sub):
        if nm.endswith((".tsv", ".txt", ".csv")) and ("key" in nm.lower() or "chiff" in nm.lower() or "tab" in nm.lower() or nm.endswith(".tsv")):
            key_paths.append(f"{sub}/{nm}")

# Also search targets/ for any 'rakoczi', 'toulouse', 'louis', 'torcy', 'villars', 'tallard', 'french'
r_t = subprocess.run(["gh", "api", "repos/dbourdeau/cyphersolver/contents/targets", "--jq", ".[].name"], capture_output=True, text=True)
extra_names = [n for n in r_t.stdout.splitlines() if any(k in n.lower() for k in ["rakoczi", "toulouse", "louis", "torcy", "villars", "tallard", "chamill", "rossign"])]
print("Extra target dirs from targets/:", extra_names)
for nm in extra_names:
    for fn in gh_ls(f"targets/{nm}"):
        if "key" in fn.lower() and fn.endswith((".tsv", ".txt")):
            p = f"targets/{nm}/{fn}"
            if p not in key_paths:
                key_paths.append(p)

# Test every key!
results = []
rng = random.Random(1702)
uniq_ct = sorted(set(TOKS))
print(f"\n=== TESTING {len(key_paths)} LOUIS XIV / 1690-1717 KEYS ON catinat1702 (N={len(TOKS)}, S={len(uniq_ct)}) ===")
for p in key_paths:
    txt = gh_raw(p)
    if not txt:
        continue
    mp = parse_key_tsv(txt)
    if len(mp) < 15:
        print(f"  [SKIP] {p} (parsed {len(mp)} numeric entries)")
        continue
    cov = sum(1 for x in TOKS if x in mp)
    cov_u = sum(1 for x in uniq_ct if x in mp)
    dec_alpha = "".join(mp[x][0] for x in TOKS if x in mp)
    real_qg = qg_score(dec_alpha)
    # Also test coverage & QG under 100 random relabelings of TOKS -> key domain!
    keys_dom = sorted(mp.keys())
    null_qgs = []
    for _ in range(80):
        # Random permutation of assigned meanings over the matched tokens
        sh_vals = list(mp.values())
        rng.shuffle(sh_vals)
        sh_mp = dict(zip(keys_dom, sh_vals))
        null_qgs.append(qg_score("".join(sh_mp[x][0] for x in TOKS if x in sh_mp)))
    mu = sum(null_qgs) / len(null_qgs)
    sd = math.sqrt(sum((v - mu) ** 2 for v in null_qgs) / len(null_qgs)) or 1e-6
    z = (real_qg - mu) / sd
    sample = " ".join(mp[x][1] if x in mp else f"[{x}]" for x in TOKS[:24])
    row = {
        "key_path": p, "key_entries": len(mp),
        "key_range": f"{min(mp)}..{max(mp)}",
        "tok_coverage": f"{cov}/{len(TOKS)}", "tok_cov_pct": round(100 * cov / len(TOKS), 1),
        "uniq_coverage": f"{cov_u}/{len(uniq_ct)}",
        "real_emf24_qg": round(real_qg, 4), "null_mean": round(mu, 4), "null_sd": round(sd, 4),
        "z_vs_relabel": round(z, 2), "sample_first24": sample,
    }
    results.append(row)
    print(f"  {p:46s} K={len(mp):4d} ({row['key_range']:9s}) cov={cov:3d}/591 ({row['tok_cov_pct']:4.1f}%) QG={real_qg:.3f} (null={mu:.3f}, z={z:+.2f})")
    if z > 2.5:
        print(f"    *** HIT! sample: {sample}")

# Check catinat1691/NOTES.md and issue #2665 briefly!
print("\n=== CHECKING catinat1691/NOTES.md (head) ===")
c91 = gh_raw("targets/catinat1691/NOTES.md")
if c91:
    print(c91[:1200])

print("\n=== CHECKING ISSUE #2665 ===")
r_i = subprocess.run(["gh", "api", "repos/dbourdeau/cyphersolver/issues/2665", "--jq", "{title:.title,state:.state,body:.body}"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace")
print(r_i.stdout[:1200])

(HERE / "key_crosstest_results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"\nSaved key_crosstest_results.json ({len(results)} keys tested)")
