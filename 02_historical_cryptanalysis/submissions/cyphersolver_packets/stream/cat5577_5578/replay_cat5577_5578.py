#!/usr/bin/env python3
"""Stdlib-only replay script for Le Figaro L. C. 15 (#5577, #5578) and 14 early-key siblings."""

import hashlib
import json
import math
import os
from collections import Counter

SORTIE = os.path.dirname(os.path.abspath(__file__))

# Upstream key table from dbourdeau/cyphersolver targets/figaro1879lc15/key.tsv
UPSTREAM_KEY = {
    "0": "s", "o": "s",
    "2": "l",
    "3": "a",
    "4": "f",
    "5": "m", "y": "m",
    "6": "r",
    "7": "i",
    "8": "p",
    "9": "t",
    "a": "q",
    "b": "g",
    "d": "u",
    "g": "n",
    "h": "c",
    "m": "e",
    "p": "d",
    "q": "x",
    "r": "h",
    "s": "b",
    "t": "o",
    "u": "j",
}

# Print-exact transcriptions visually verified against Didier Muller's Gallica crops
EARLY_LC15_NOTICES = [
    {"id": 5846, "date": "1879-08-09", "file": "siblings/18790809-LC15.jpg", "in_upstream_figaro1879lc15": False,
     "print": "96709mo3go5iogiui6082do37ymmy72s370"},
    {"id": 5859, "date": "1879-09-17", "file": None, "in_upstream_figaro1879lc15": True,
     "print": "2d2m996mym6h7537096mos7mg93pt6m"},
    {"id": 5861, "date": "1879-09-24", "file": None, "in_upstream_figaro1879lc15": True,
     "print": "Smg702m99mohtgot2mg95370s7mg93pt6m"},
    {"id": 5865, "date": "1879-10-07", "file": "siblings/18791007-LC15.jpg", "in_upstream_figaro1879lc15": True,
     "print": "6mhd2m996momqad70m0g378dmh676m5370s7mg6m5mgd8367093pt6ms37umdgm096709my"},
    {"id": 5866, "date": "1879-10-15", "file": "siblings/18791015-LC15.jpg", "in_upstream_figaro1879lc15": False,
     "print": "Tgh2myt690d700l2mh675mn5370s7mgys"},
    {"id": 5868, "date": "1879-10-21", "file": "siblings/18791021-LC15.jpg", "in_upstream_figaro1879lc15": False,
     "print": "Ym6hhrm63pt6adstgr6m54y6m5mgy72s"},
    {"id": 5568, "date": "1880-08-28", "file": "siblings/18800828-LC15.jpg", "in_upstream_figaro1879lc15": True,
     "print": "96709m5io3p9iu5spmogi5y9mgs37"},
    {"id": 5569, "date": "1880-09-05", "file": "siblings/18800905-LC15.jpg", "in_upstream_figaro1879lc15": True,
     "print": "6mh2m9609msmg93p5sys6m5s7mg9836"},
    {"id": 5570, "date": "1880-09-12", "file": "siblings/18800912-LC15.jpg", "in_upstream_figaro1879lc15": True,
     "print": "Mh67583686355mgp93p5sys6mh2m9"},
    {"id": 5571, "date": "1880-09-19", "file": "siblings/18800919-LC15.jpg", "in_upstream_figaro1879lc15": True,
     "print": "83692dgph637bg83omh693p5sys"},
    {"id": 5572, "date": "1880-09-26", "file": "siblings/18800926-LC15.jpg", "in_upstream_figaro1879lc15": True,
     "print": "6mh2m9gd2hr3oo8mgoa9t793p4t25sys"},
    {"id": 5573, "date": "1880-10-03", "file": "siblings/18801003-LC15.jpg", "in_upstream_figaro1879lc15": True,
     "print": "Ym6h2m93y73pt66mg962dgp8365sys"},
    {"id": 5574, "date": "1880-10-10", "file": "siblings/18801010-LC15.jpg", "in_upstream_figaro1879lc15": True,
     "print": "6m58365ssy32ro5ioyss9mgp93p9iu"},
    {"id": 5577, "date": "1880-10-19", "file": "18801019-LC15.jpg", "in_upstream_figaro1879lc15": True,
     "print": "Mghpl92tgbomy93p4i6mh2m995sys"},
    {"id": 5578, "date": "1880-10-26", "file": "18801026-LC15.jpg", "in_upstream_figaro1879lc15": True,
     "print": "3y3pt693997y839adut76mh2m95sys"},
    {"id": 5683, "date": "1881-04-24", "file": "siblings/18810424-LC15.jpg", "in_upstream_figaro1879lc15": False,
     "print": "9iuoi44hm8y7imo982dgppmot293pys"},
]

# Compact French letter bigram table used to compare open-sign candidates (i, l)
FR_BIGRAMS = {
    "es": 3.1, "le": 2.4, "en": 2.3, "de": 2.2, "re": 2.1, "nt": 1.9, "on": 1.9,
    "er": 1.8, "te": 1.7, "el": 1.7, "an": 1.7, "se": 1.6, "et": 1.6, "la": 1.5,
    "ai": 1.5, "it": 1.4, "me": 1.4, "ou": 1.4, "em": 1.3, "ie": 1.3, "un": 1.3,
    "is": 1.3, "ar": 1.2, "ur": 1.2, "st": 1.2, "ti": 1.2, "ns": 1.1, "ce": 1.1,
    "ue": 1.1, "ne": 1.1, "qu": 1.1, "eu": 1.0, "ec": 1.0, "oi": 1.0, "tr": 1.0,
    "co": 1.0, "pa": 1.0, "to": 0.9, "ra": 0.9, "ro": 0.9, "si": 0.9, "il": 0.9,
    "au": 0.9, "mo": 0.9, "no": 0.9, "or": 0.9, "us": 0.9, "ma": 0.8, "ri": 0.8,
    "sa": 0.8, "ta": 0.8, "di": 0.8, "du": 0.8, "so": 0.8, "po": 0.8, "pr": 0.8,
    "io": 0.6, "jo": 0.6, "oj": 0.5, "om": 0.7, "os": 0.7, "of": 0.4, "fo": 0.6,
    "ni": 0.7, "mi": 0.8, "li": 0.8, "ui": 0.8, "ch": 0.9, "nd": 0.7, "ul": 0.6,
    "ol": 0.6, "al": 0.8, "na": 0.7, "da": 0.6, "fa": 0.6, "ga": 0.5, "ha": 0.5,
    "je": 0.7, "ju": 0.5, "ja": 0.5, "lo": 0.6, "lu": 0.5, "pe": 0.7, "pi": 0.5,
    "pl": 0.6, "tu": 0.6, "ut": 0.6, "vo": 0.6, "va": 0.5, "vi": 0.5, "ve": 0.6,
    "fr": 0.6, "fi": 0.4, "fe": 0.5, "fu": 0.4, "ot": 0.5, "od": 0.4, "oc": 0.5,
    "su": 0.7, "ss": 0.7, "sl": 0.2, "sd": 0.2, "sc": 0.4, "sp": 0.4, "sm": 0.2,
    "sn": 0.1, "sf": 0.1, "sj": 0.05, "mj": 0.05, "nj": 0.05, "tj": 0.05,
    "dt": 0.1, "dp": 0.05, "dm": 0.2, "dl": 0.1, "ds": 0.2, "dn": 0.1,
    "eo": 0.3, "oe": 0.4, "ea": 0.3, "ae": 0.1, "ao": 0.1, "oa": 0.1,
    "ia": 0.5, "iu": 0.3, "ua": 0.3, "uo": 0.2, "uu": 0.05, "ii": 0.05,
    "aa": 0.05, "oo": 0.1, "ee": 0.6, "ff": 0.5, "ll": 0.8, "mm": 0.5,
    "nn": 0.6, "pp": 0.5, "rr": 0.7, "tt": 0.7, "bb": 0.1, "cc": 0.3,
    "gi": 0.4, "gu": 0.4, "ge": 0.6, "go": 0.4, "gn": 0.5, "gr": 0.5,
    "be": 0.5, "bi": 0.5, "bo": 0.5, "bu": 0.4, "bl": 0.5, "br": 0.5,
    "ca": 0.6, "cl": 0.4, "cr": 0.5, "cu": 0.4, "do": 0.6, "dr": 0.4,
    "am": 0.6, "ac": 0.6, "ad": 0.6, "ab": 0.5, "ap": 0.6, "as": 0.7,
    "at": 0.8, "av": 0.6, "ay": 0.3, "ba": 0.5, "if": 0.4, "ig": 0.4,
    "im": 0.6, "in": 0.9, "ip": 0.4, "ir": 0.8, "iv": 0.5, "ix": 0.3,
    "id": 0.5, "ic": 0.5, "ib": 0.4, "ef": 0.4, "eg": 0.4, "ei": 0.6,
    "ep": 0.5, "eq": 0.3, "ev": 0.5, "ex": 0.4, "ed": 0.5, "eb": 0.2,
    "ej": 0.2, "ny": 0.1, "nu": 0.5, "nc": 0.6, "nm": 0.1, "nr": 0.2,
    "ms": 0.3, "mt": 0.2, "mu": 0.4, "my": 0.1, "na": 0.7, "nf": 0.4,
    "ng": 0.4, "nh": 0.2, "np": 0.2, "nq": 0.2, "nv": 0.3, "op": 0.5,
    "ob": 0.4, "og": 0.3, "oh": 0.2, "oq": 0.2, "ov": 0.3, "ub": 0.3,
    "uc": 0.4, "ud": 0.4, "uf": 0.4, "ug": 0.3, "uj": 0.3, "um": 0.4,
    "up": 0.4, "uv": 0.4, "sb": 0.1, "sg": 0.1, "sh": 0.2, "sq": 0.2,
    "sr": 0.1, "sv": 0.1, "tc": 0.1, "td": 0.1, "tf": 0.1, "tg": 0.1,
    "th": 0.3, "tl": 0.1, "tm": 0.1, "tn": 0.1, "tp": 0.1, "ts": 0.4,
    "tv": 0.1, "ty": 0.2, "ji": 0.1, "jn": 0.05, "js": 0.1, "jt": 0.05,
    "jf": 0.05, "ft": 0.1, "fs": 0.1, "fm": 0.05, "fn": 0.05, "fa": 0.6,
    "fl": 0.4, "fg": 0.05, "fh": 0.05, "fj": 0.05, "fp": 0.05, "fq": 0.05,
    "fv": 0.05, "gm": 0.05, "gs": 0.2, "gt": 0.1, "gj": 0.05, "mg": 0.05,
    "dg": 0.05, "dh": 0.05, "ht": 0.1, "hm": 0.1, "hl": 0.1, "hn": 0.1,
}


def decode(ct, key=UPSTREAM_KEY):
    return "".join(key.get(c.lower(), "?") for c in ct)


def sha256_file(rel_path):
    p = os.path.join(SORTIE, rel_path)
    if not os.path.exists(p):
        return None
    with open(p, "rb") as f:
        b = f.read()
    return {"bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}


def score_sign(ch, val):
    total = 0.0
    for rec in EARLY_LC15_NOTICES:
        c = rec["print"].lower()
        for idx, x in enumerate(c):
            if x != ch:
                continue
            left = UPSTREAM_KEY.get(c[idx - 1], "") if idx > 0 else ""
            right = UPSTREAM_KEY.get(c[idx + 1], "") if idx + 1 < len(c) else ""
            seg = left + val + right
            for a, b in zip(seg, seg[1:]):
                total += math.log(FR_BIGRAMS.get(a + b, 0.02))
    return round(total, 2)


def run_replay():
    out = {
        "notices": [],
        "open_sign_counts": {},
        "i_candidate_scores": {},
        "l_candidate_scores": {},
        "r_as_h_witnesses": [
            {"id": 5572, "cipher": "hr3oo", "literal": "chass"},
            {"id": 5574, "cipher": "y32ro", "literal": "malhs"},
            {"id": 5868, "cipher": "hrm6", "literal": "cher"},
            {"id": 5868, "cipher": "stgr", "literal": "bonh"},
        ],
    }
    cnt = Counter()
    for rec in EARLY_LC15_NOTICES:
        c = rec["print"].lower()
        cnt.update(c)
        item = {
            "id": rec["id"],
            "date": rec["date"],
            "len": len(rec["print"]),
            "in_upstream_figaro1879lc15": rec["in_upstream_figaro1879lc15"],
            "print": rec["print"],
            "literal_upstream_key": decode(rec["print"]),
            "file_info": sha256_file(rec["file"]) if rec["file"] else None,
        }
        out["notices"].append(item)

    for ch in ("i", "l", "n", "r", "q"):
        out["open_sign_counts"][ch] = cnt[ch]

    for cand in ("e", "o", "u", "i", "a", "g", "ou", "eu", "oi"):
        out["i_candidate_scores"][cand] = score_sign("i", cand)
    for cand in ("e", "i", "a", "u", "o", "h", "oi", "ou", "eu"):
        out["l_candidate_scores"][cand] = score_sign("l", cand)

    return out


def main():
    res = run_replay()
    print("=== LE FIGARO L. C. 15 EARLY-KEY REPLAY (16 NOTICES, 1879-1881) ===")
    for n in res["notices"]:
        tag = "UP" if n["in_upstream_figaro1879lc15"] else "NEW"
        print(f"[{tag:3s}] #{n['id']} {n['date']} ({n['len']:2d}): {n['print']} -> {n['literal_upstream_key']}")
    print("\n=== OPEN / RARE SIGN COUNTS ===")
    print(json.dumps(res["open_sign_counts"]))
    print("\n=== BIGRAM SCORES: 'i' (12x) ===")
    for k, v in sorted(res["i_candidate_scores"].items(), key=lambda x: -x[1]):
        print(f"  i={k:2s}: {v:7.2f}")
    print("\n=== BIGRAM SCORES: 'l' (2x) ===")
    for k, v in sorted(res["l_candidate_scores"].items(), key=lambda x: -x[1]):
        print(f"  l={k:2s}: {v:7.2f}")


if __name__ == "__main__":
    main()
