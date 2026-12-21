#!/usr/bin/env python3
"""Stage 4K-verified Cat #3995 shootout (ALL views + ALL languages + 3x shuffled controls)."""
import json
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "bozio_nevers_1593_f89r_4k_verified.json").read_text(encoding="utf-8"))
SEG = DATA["segments_4k"]

def clean(t):
    return t.replace("?", "")

def split_bd(t):
    t = clean(t)
    m = re.match(r"^([A-Za-z0-9▽□≠ξρ]+)(.*)$", t)
    return (m.group(1), m.group(2)) if m else (t, "")

def encode_safe(toks):
    uniq = sorted(set(toks), key=lambda s: (0 if s.isdigit() else 1, int(s) if s.isdigit() else s))
    mp = {s: str(i) for i, s in enumerate(uniq)}
    inv = {str(i): s for i, s in enumerate(uniq)}
    return [mp[t] for t in toks], inv

toks = [clean(t) for v in SEG.values() for t in v.split()]

def merge_prefix(b_is_ss=False):
    out = []
    for v in SEG.values():
        st = [clean(x) for x in v.split()]
        i = 0
        while i < len(st):
            b, _ = split_bd(st[i])
            if b_is_ss and b == "B":
                b = "ss"
            if b in ("s", "ss", "B", "G", "R", "D", "A", "L", "M") and i + 1 < len(st) and split_bd(st[i+1])[0].isdigit():
                out.append(b + "_" + split_bd(st[i+1])[0])
                i += 2
            else:
                out.append(b)
                i += 1
    return out

def cap_reset_pairs():
    out = []
    for v in SEG.values():
        cur = []
        for t in v.split():
            b, _ = split_bd(t)
            if b.isdigit():
                cur.append(b)
            else:
                if cur:
                    s = "".join(cur)
                    for i in range(0, len(s) - 1, 2):
                        out.append(s[i:i+2])
                    if len(s) % 2 == 1:
                        out.append(s[-1] + "_")
                    cur = []
        if cur:
            s = "".join(cur)
            for i in range(0, len(s) - 1, 2):
                out.append(s[i:i+2])
            if len(s) % 2 == 1:
                out.append(s[-1] + "_")
    return out

def drop_caret_split_num():
    out = []
    for t in toks:
        b, d = split_bd(t)
        if d == "^":
            continue
        out.append(b)
    return out

# Test even/odd view where 0^,2^,4^,6^ map to 'C0','C2','C4','C6' AND base_nd_drop_caret
views = {
    "base_no_diac": [split_bd(t)[0] for t in toks],
    "base_nd_Bss": ["ss" if split_bd(t)[0] == "B" else split_bd(t)[0] for t in toks],
    "caret_distinct": [split_bd(t)[0] + ("^" if split_bd(t)[1] == "^" else "") for t in toks],
    "base_nd_drop_caret": drop_caret_split_num(),
    "merged_prefix_nd": merge_prefix(False),
    "merged_prefix_nd_Bss": merge_prefix(True),
    "pairs_cap_reset": cap_reset_pairs(),
    "atomic_raw": toks,
}

# Remove literal "NULL" placeholder from caret_null_in_all -> same as drop_caret; instead also test rare-collapsed
# And test 'g' kept distinct vs merged as '9' (already identical in base_no_diac since no bare '9' exists)
# Test C2..C4 masked vs C1 only
c1_toks = [clean(t) for k, v in SEG.items() if k.startswith("C1_") for t in v.split()]
views["C1_base_no_diac"] = [split_bd(t)[0] for t in c1_toks]
views["C1_caret_distinct"] = [split_bd(t)[0] + ("^" if split_bd(t)[1] == "^" else "") for t in c1_toks]

rng = random.Random(3995)
targets = []
vocabs = {}

# 1. All views on emi_24 (REAL + 3x SHUF on HOM_STRICT + HOM_AUTONULL)
for vname, raw_seq in views.items():
    safe_seq, inv = encode_safe(raw_seq)
    vocabs[vname] = inv
    targets.append({
        "id": f"V_{vname}_emi24_REAL",
        "language": "emi_24",
        "cipher_hypothesis": "homophonic",
        "is_24": True,
        "rare_codeword_threshold": 2,
        "tokens": safe_seq,
        "variants": ["HOM_STRICT", "HOM_AUTONULL"],
    })
    for k in range(3):
        sh = list(safe_seq)
        rng.shuffle(sh)
        targets.append({
            "id": f"V_{vname}_emi24_SHUF{k}",
            "language": "emi_24",
            "cipher_hypothesis": "homophonic",
            "is_24": True,
            "rare_codeword_threshold": 2,
            "tokens": sh,
            "variants": ["HOM_STRICT"],
        })

# 2. Language test on base_no_diac (REAL + 2x SHUF on HOM_STRICT)
base_safe, _ = encode_safe(views["base_no_diac"])
for lm, is24 in [("it_26", False), ("la_24", True), ("emf_24", True), ("ems_26", False), ("eme_24", True)]:
    targets.append({
        "id": f"LANG_{lm}_REAL",
        "language": lm,
        "cipher_hypothesis": "homophonic",
        "is_24": is24,
        "tokens": base_safe,
        "variants": ["HOM_STRICT"],
    })
    for k in range(2):
        sh = list(base_safe)
        rng.shuffle(sh)
        targets.append({
            "id": f"LANG_{lm}_SHUF{k}",
            "language": lm,
            "cipher_hypothesis": "homophonic",
            "is_24": is24,
            "tokens": sh,
            "variants": ["HOM_STRICT"],
        })

(HERE / "shootout_4k_targets.json").write_text(json.dumps({"davison1584_control": None, "targets": targets}), encoding="utf-8")
(HERE / "shootout_4k_vocabs.json").write_text(json.dumps(vocabs, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Staged {len(targets)} shootout targets (safe int-encoded, zero NaN/cycle risk)")
