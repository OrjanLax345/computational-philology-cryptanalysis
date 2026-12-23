#!/usr/bin/env python3
"""Deterministic replay and negative-result battery for Cat #11656 (HCPortal 1493 / pc_hcp_174).

Reproduces glyph frequencies, IC, repeated n-gram catalog, and deterministic
simulated-annealing negative-result sweeps (German and Croatian/Serbian) on the
78-token watermark-free core transcription.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import json
import math
import random
import sys
from collections import Counter

SEGMENTS = [
    ("S1", "L1", "BPDCOKO"),
    ("S2", "L2", "VP3O1"),
    ("S3", "L2", "BC2SUK"),
    ("S4", "L3", "3P3SKD"),
    ("S5", "L3", "1ICSHAI2"),
    ("S6", "L4", "1A1ICAHAPDCOKO"),
    ("S7", "L5", "O2BA2SR1AC1DCB3I"),
    ("S8", "L6", "BPBVOA"),
    ("S9", "L7", "DCR"),
    ("S10", "L8", "SO1ORA1"),
]

DE_BIG = {
    "EN": 100, "ER": 95, "CH": 80, "DE": 65, "EI": 60, "TE": 55, "IN": 55, "ND": 50,
    "IE": 50, "GE": 45, "ST": 45, "NE": 40, "BE": 40, "ES": 40, "UN": 40, "RE": 38,
    "AN": 38, "HE": 35, "RI": 32, "NG": 32, "SC": 30, "SE": 30, "HA": 28, "DA": 28,
    "IS": 28, "SI": 26, "VE": 26, "EL": 26, "AU": 26, "IT": 25, "LI": 24, "LE": 24,
    "AR": 24, "AL": 24, "AT": 22, "OR": 22, "ME": 22, "MA": 22, "NI": 22, "IC": 22,
    "DI": 22, "MI": 22, "SO": 20, "EU": 20, "SS": 20, "LL": 20, "NN": 18, "TT": 18,
    "GR": 18, "US": 18, "UE": 18, "WI": 18, "IR": 18, "RO": 16, "DO": 16, "NO": 16,
    "VO": 16, "ZU": 16, "KE": 16, "WA": 16, "NA": 16, "AS": 16, "RT": 16, "HT": 16,
    "TZ": 15, "NT": 15, "UT": 15, "EA": 14, "KO": 14, "CK": 12, "UR": 18, "RU": 14,
    "FR": 16, "BR": 12, "TR": 16, "PR": 12, "DR": 12, "FU": 14,
}

HR_BIG = {
    "JE": 90, "ST": 75, "NA": 70, "NI": 65, "RA": 65, "KO": 60, "PO": 55, "TI": 55,
    "PR": 55, "RI": 55, "TA": 52, "NO": 52, "NE": 50, "TO": 50, "LI": 48, "RE": 48,
    "OS": 46, "VA": 46, "SA": 45, "IN": 45, "LA": 44, "OV": 42, "MA": 42, "EN": 40,
    "AL": 40, "KA": 40, "MI": 38, "OD": 38, "SE": 38, "ON": 38, "BI": 36, "DI": 36,
    "DO": 36, "JA": 36, "AR": 35, "TE": 35, "VO": 35, "ZA": 35, "IS": 34, "MO": 34,
    "OR": 34, "AN": 32, "AS": 32, "AT": 32, "CI": 30, "DA": 30, "ED": 30, "EM": 30,
    "ET": 30, "GA": 30, "IC": 30, "IL": 30, "IO": 30, "IT": 30, "KE": 30, "LO": 30,
    "ME": 30, "OM": 30, "OT": 30, "RO": 30, "SI": 30, "SL": 30, "SO": 30, "SU": 30,
    "TR": 30, "UN": 30, "UR": 30, "VE": 30, "VI": 30, "ZI": 30,
}


def run_stats() -> dict:
    all_tok = "".join(s for _, _, s in SEGMENTS)
    cnt = Counter(all_tok)
    n = len(all_tok)
    ic = round(sum(v * (v - 1) for v in cnt.values()) / (n * (n - 1)), 4)

    repeats: dict[str, dict[str, list[str]]] = {}
    for k in (2, 3, 4, 5, 6):
        seen: dict[str, list[str]] = {}
        for sid, ln, s in SEGMENTS:
            for i in range(len(s) - k + 1):
                sub = s[i:i + k]
                seen.setdefault(sub, []).append(f"{sid}:{i}")
        reps = {sub: pos for sub, pos in sorted(seen.items()) if len(pos) > 1}
        if reps:
            repeats[f"{k}gram"] = reps

    return {
        "segment_count": len(SEGMENTS),
        "transcribed_tokens": n,
        "distinct_classes": len(cnt),
        "index_of_coincidence": ic,
        "token_counts": dict(sorted(cnt.items())),
        "repeated_6gram_count": len(repeats.get("6gram", {})),
        "repeated_4gram_count": len(repeats.get("4gram", {})),
        "repeated_3gram_count": len(repeats.get("3gram", {})),
        "repeated_2gram_count": len(repeats.get("2gram", {})),
        "repeats": repeats,
    }


def sa_solve(segs: list[str], bdict: dict[str, int], seed: int, restarts: int = 20) -> dict:
    bgl = {
        a + b: math.log(bdict.get(a + b, 0.2))
        for a in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        for b in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    }
    uniq = sorted(set("".join(segs)))
    rng = random.Random(seed)

    def score(mp: dict[str, str]) -> float:
        return sum(bgl[mp[sg[i]] + mp[sg[i + 1]]] for sg in segs for i in range(len(sg) - 1))

    best_sc = -1e9
    best_mp: dict[str, str] = {}
    for _ in range(restarts):
        avail = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        rng.shuffle(avail)
        mp = {u: avail[i] for i, u in enumerate(uniq)}
        unused = avail[len(uniq):]
        cur = score(mp)
        T = 4.0
        for _ in range(2500):
            u = rng.choice(uniq)
            if rng.random() < 0.5 and unused:
                v = rng.choice(unused)
                old = mp[u]
                mp[u] = v
                sc = score(mp)
                if sc > cur or rng.random() < math.exp((sc - cur) / max(T, 0.01)):
                    unused.remove(v)
                    unused.append(old)
                    cur = sc
                else:
                    mp[u] = old
            else:
                u2 = rng.choice(uniq)
                if u2 == u:
                    continue
                mp[u], mp[u2] = mp[u2], mp[u]
                sc = score(mp)
                if sc > cur or rng.random() < math.exp((sc - cur) / max(T, 0.01)):
                    cur = sc
                else:
                    mp[u], mp[u2] = mp[u2], mp[u]
            T *= 0.999
        if cur > best_sc:
            best_sc = cur
            best_mp = dict(mp)

    return {
        "score": round(best_sc, 2),
        "decoded_segments": ["".join(best_mp[c] for c in sg) for sg in segs],
        "mapping": dict(sorted(best_mp.items())),
    }


def main() -> int:
    raw_segs = [s for _, _, s in SEGMENTS]
    p_split = [p for sg in raw_segs for p in sg.split("P") if len(p) >= 2]
    result = {
        "catalogue_id": 11656,
        "hcportal_id": 1493,
        "code": "pc_hcp_174",
        "verdict": "TRAFFIC_CARD_ONLY",
        "statistics": run_stats(),
        "negative_result_battery": {
            "german_p_letter_sa": sa_solve(raw_segs, DE_BIG, seed=7, restarts=20),
            "german_p_space_sa": sa_solve(p_split, DE_BIG, seed=13, restarts=20),
            "croatian_p_letter_sa": sa_solve(raw_segs, HR_BIG, seed=19, restarts=20),
            "croatian_p_space_sa": sa_solve(p_split, HR_BIG, seed=23, restarts=20),
        },
    }
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
